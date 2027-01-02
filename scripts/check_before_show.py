#!/usr/bin/env python3
"""Check the record of the last pass before anything is shown.

Usage: python3 scripts/check_before_show.py <record.json> <shown text file>...
       python3 scripts/check_before_show.py <record.json> <shown text file>... --plan <plan.json> --task <name>
       python3 scripts/check_before_show.py --template <shown text file>...

Give it every piece of writing the person is about to see, as text files: the
words of a page, sheet, slide, picture, caption, draft or comparison, and the
message that hands them over when it is more than a line or two. It passes only
when the record names exactly these texts (by hash, so a later edit makes the
record stale), says what each of the anti-slop Finish checks found on them, and
says which locked voice and tone rules the lines were read against (or that none
are locked), and says who read them for disclaimers. It also scans the texts for the usual marks
of a disclaimer. It cannot prove that a pass was done well, or done at all, and
it cannot recognise a disclaimer put in other words.

With --plan it also holds the record against the plan: {"tasks": [{"name": ...,
"skills": [...], "sources": [...]}]}. Every skill the task names must be on record
under "task": {"skills": {"<skill>": {"status": "run", "found": ...}}}, or
"blocked" with what is missing and what was tried, and every source must be under
"task": {"sources": {"<source>": "<what was checked against it>"}}.
No external actions.
"""
import hashlib
import json
from pathlib import Path
import re
import sys

# Same six as "Six checks in every pass" in skills/ja-en-anti-slop/SKILL.md.
CHECKS = ["leftovers", "referents", "pairs", "claims", "crowding", "conduct"]
READ = ["ja-en-anti-slop/SKILL.md"]
READ_JA = ["references/japanese-review.md", "references/rules.md"]
MARKS = [
    r"【要確認】", r"[（(](案|仮|仮説|推定|未定)[）)]", r"未確認", r"未検証", r"未判定",
    r"下書きです|下書きで、", r"まだ[^。\n]{0,20}(ません|ない|途中)", r"確定していません", r"※",
    r"(?i)\bnot (yet )?(assessed|checked|verified|tested|proven|there|ready)\b", r"(?i)\b(unverified|unproven|disclaimer|work in progress)\b",
]
EMPTY = {"", "ok", "done", "none", "n/a", "na", "yes", "ran", "checked", "pass", "問題なし", "なし"}
KANA = re.compile(r"[぀-ヿ]")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def written(value):
    text = str(value or "").strip()
    return len(text) >= 12 and text.lower().rstrip(".。") not in EMPTY


def template(files):
    return {"shown": [{"file": Path(f).name, "sha256": digest(f)} for f in files],
            "finish": {"read": [], "checks": {c: "" for c in CHECKS}},
            "voice": {"source": "", "found": ""},
            "disclaimers": {"reader": "", "found": "", "kept": []}}


def check(record, files):
    problems = []
    if not files:
        return ["name the text files that are about to be shown"]
    if not isinstance(record, dict):
        return ["the record is not a JSON object"]
    finish = record.get("finish") if isinstance(record.get("finish"), dict) else {}
    disclaimers = record.get("disclaimers") if isinstance(record.get("disclaimers"), dict) else {}
    recorded = {e.get("sha256") for e in record.get("shown") or [] if isinstance(e, dict)}
    texts = {}
    for f in files:
        if not Path(f).is_file():
            problems.append(f"{f}: no such file")
            continue
        texts[f] = Path(f).read_text(encoding="utf-8")
        if digest(f) not in recorded:
            problems.append(f"{f}: not the text on record; run the pass on this version and record it")
    read = [str(r) for r in finish.get("read") or []]
    need = READ + (READ_JA if any(KANA.search(t) for t in texts.values()) else [])
    for wanted in need:
        if not any(r.endswith(wanted) for r in read):
            problems.append(f"finish.read: {wanted} was not read; a heading search is not a read")
    found = finish.get("checks") if isinstance(finish.get("checks"), dict) else {}
    for name in CHECKS:
        if not written(found.get(name)):
            problems.append(f"finish.checks.{name}: write what was looked at and what it found")
    voice = record.get("voice") if isinstance(record.get("voice"), dict) else {}
    for field in ("source", "found"):
        if not written(voice.get(field)):
            problems.append(f"voice.{field}: open the locked voice and tone and manner, read each line against them, "
                            "and write which were read and what was found (or that none are locked)")
    for field in ("reader", "found"):
        if not written(disclaimers.get(field)):
            problems.append(f"disclaimers.{field}: say who read the texts for disclaimers and what they found")
    kept = [k for k in disclaimers.get("kept") or []
            if isinstance(k, dict) and str(k.get("text", "")).strip() and written(k.get("because"))]
    for f, text in texts.items():
        for number, line in enumerate(text.splitlines(), 1):
            rest = line
            for k in kept:
                rest = rest.replace(str(k["text"]), "")
            for mark in MARKS:
                hit = re.search(mark, rest)
                if hit:
                    problems.append(f"{f}:{number}: disclaimer mark {hit.group(0)!r}; take it out of what is shown "
                                    "(or list the exact words under disclaimers.kept with why they stay)")
                    break
    return problems


def check_task(record, plan, name):
    tasks = [t for t in (plan.get("tasks") or []) if isinstance(t, dict) and t.get("name") == name] if isinstance(plan, dict) else []
    if len(tasks) != 1:
        return [f"plan: one task named {name!r} is needed, found {len(tasks)}"]
    skills = tasks[0].get("skills") or []
    if not skills:
        return [f"plan: {name!r} names no skills"]
    task = record.get("task") if isinstance(record, dict) and isinstance(record.get("task"), dict) else {}
    ran = task.get("skills") if isinstance(task.get("skills"), dict) else {}
    seen = task.get("sources") if isinstance(task.get("sources"), dict) else {}
    problems = []
    for skill in skills:
        event = ran.get(skill) if isinstance(ran.get(skill), dict) else {}
        need = {"run": ["found"], "blocked": ["missing", "tried"]}.get(event.get("status"))
        if need is None:
            problems.append(f"task.skills.{skill}: not on record as run (or blocked, with what is missing)")
        else:
            problems += [f"task.skills.{skill}: write '{f}'" for f in need if not written(event.get(f))]
    for source in tasks[0].get("sources") or []:
        if not written(seen.get(source)):
            problems.append(f"task.sources.{source}: reopen it and write what was checked against it")
    return problems


def main(argv):
    if len(argv) >= 2 and argv[0] == "--template":
        print(json.dumps(template(argv[1:]), ensure_ascii=False, indent=2))
        return 0
    plan_path = task_name = None
    for flag in ("--plan", "--task"):
        if flag in argv:
            i = argv.index(flag)
            if i + 1 >= len(argv):
                print(f"FAIL: {flag} needs a value")
                return 2
            value = argv[i + 1]
            argv = argv[:i] + argv[i + 2:]
            if flag == "--plan":
                plan_path = value
            else:
                task_name = value
    if bool(plan_path) != bool(task_name):
        print("FAIL: --plan and --task go together")
        return 2
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        record = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        print(f"FAIL: cannot read the record: {error}")
        return 1
    problems = check(record, argv[1:])
    if plan_path:
        try:
            plan = json.loads(Path(plan_path).read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            print(f"FAIL: cannot read the plan: {error}")
            return 1
        problems += check_task(record, plan, task_name)
    for p in problems:
        print("FAIL:", p)
    if not problems:
        print("OK: the record covers these texts. It does not prove the pass was done well.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
