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
are locked), says whose own writing the words were taken from ("words":
{"reader": who reads this, "source": what of theirs was read, or that none was
found, "found": what was changed or kept}), and says who read them for
disclaimers, and says what earlier
decisions the work came from: "register": {"file": "decision-register.json",
"entries": [...]} (scripts/decision_register.py; every named entry must be
current, and no text may still carry replaced wording), or {"none": why} when
nothing shown was made from an earlier decision. "none" is refused while a
register lies beside the record or the texts. It also scans the texts for the usual marks
of a disclaimer. It cannot prove that a pass was done well, or done at all, and
it cannot recognise a disclaimer put in other words.

Give it the pictures and files too, not only their words: every page, sheet,
slide deck, board, PDF, drawing or video the person will open, exported where it
lives behind a link. Any page taller than wide fails (scripts/landscape.py), and
so does one it cannot measure. "pages" in the record names each of them with the
approved template page it sits on, or why none applies; with none to give, say
why under "pages": {"none": ...}. Only when the person asked, in their own words,
for a tall picture or video, quote those words under "tall_asked": {"<file>": ...}.
A document, deck or PDF is never tall.

No wording is written before the person picked from a board of real examples.
"new_wording" says which of the texts hold a line newly written for an audience:
{"<file>": {"board": "<the board shown>", "picked": "<their words picking from it>"}},
or "my_guess" in place of "picked" with why nobody could be asked, or
{"none": "<why no new line is in these files>"}. A text that opens like a message
(a greeting to a stranger, a mail subject) needs the board and the pick.

Types stay wide and styles stay narrow. "range" says what was chosen:
{"types": {"kept": ["..."], "dropped": [{"type": "...", "because": "..."}]},
"style": {"kept": ["...", "..."], "tone": "<the locked tone it matches>"}}, with
at most two styles; while the shown thing is the style choice itself,
"style": {"asking": "<what the person was asked>"}. Or {"none": why nothing shown
has a type or style to choose}, which a newly written line cannot use.

Every board of real examples is screened against what is locked before it hangs.
"board" holds {"rules": [{"id": ..., "rule": "<a locked line as a yes-or-no
question>", "from": "<where it is locked>"}], "pieces": [{"name": ..., "link":
..., "checks": {"<rule id>": {"fits": true, "seen": "<the words or place on the
opened piece that show it>"}}}], "other_links": {"<url>": "<why it is not a
piece>"}}, or {"none": why no board of examples is shown}. Every rule is
answered for every piece and one that does not fit fails. Every outside link in
a deck or page given to the check is a screened piece or is listed under
other_links.

Work stays in the order of its plan. "step" holds {"plan": "<path to
work-plan.json, from the record's folder>", "task": "<the id or name this
belongs to>", "next": "<the plan's next open step>", "said": "<the words in a
shown text that name that next step>"}, or {"none": why there is no plan}, which
is refused while a work-plan.json lies beside the record or the texts. The plan
is {"tasks": [{"id", "name", "state": "open" | "done" | "skipped", "needs_ok",
"their_words"}]} in order; a step that needed the owner's yes, or was skipped,
is closed only with their words. Anything after the first open step fails,
unless "out_of_order": {"their_words": <them asking for that step>, "told":
<what you told them is still open before it, naming the first open step>}.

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
import zipfile
import html

sys.path.insert(0, str(Path(__file__).resolve().parent))
import decision_register  # noqa: E402
import landscape  # noqa: E402

# Same six as "Six checks in every pass" in skills/ja-en-anti-slop/SKILL.md.
CHECKS = ["leftovers", "referents", "pairs", "claims", "crowding", "conduct"]
READ = ["ja-en-anti-slop/SKILL.md"]
READ_JA = ["references/japanese-review.md", "references/rules.md"]
PLAN = "work-plan.json"
STATES = {"open", "done", "skipped"}
MARKS = [
    r"【要確認】", r"[（(](案|仮|仮説|推定|未定)[）)]", r"未確認", r"未検証", r"未判定",
    r"下書きです|下書きで、", r"まだ[^。\n]{0,20}(ません|ない|途中)", r"確定していません", r"※",
    r"(?i)\bnot (yet )?(assessed|checked|verified|tested|proven|there|ready)\b", r"(?i)\b(unverified|unproven|disclaimer|work in progress)\b",
]
EMPTY = {"", "ok", "done", "none", "n/a", "na", "yes", "ran", "checked", "pass", "問題なし", "なし"}
KANA = re.compile(r"[぀-ヿ]")
OPENERS = re.compile(r"^[\s>「\"]*(はじめまして|初めまして|突然のご連絡|件名[：:]|Subject:|Dear\s|(?:Hi|Hello|Hey)[ ,!])", re.M)
NOT_A_REASON = re.compile(r"(?i)too many|too much work|more work|favou?rite|多すぎ|手間がかか|好みだから")
DOCUMENTS = {".pdf", ".pptx", ".ppsx", ".potx", ".docx", ".dotx", ".xlsx", ".key", ".odp", ".odt"}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def written(value):
    text = str(value or "").strip()
    return len(text) >= 12 and text.lower().rstrip(".。") not in EMPTY


def has_pages(path):
    """True for a picture or file with a shape, measurable or not."""
    try:
        return landscape.pages(path) is not None
    except (OSError, landscape.Unmeasurable):
        return True


def template(files):
    shaped = [Path(f).name for f in files if has_pages(f)]
    return {"shown": [{"file": Path(f).name, "sha256": digest(f)} for f in files],
            "pages": {name: "" for name in shaped} or {"none": ""},
            "new_wording": {"none": ""},
            "range": {"types": {"kept": [], "dropped": []}, "style": {"kept": [], "tone": ""}, "none": ""},
            "board": {"none": ""},
            "step": {"plan": "", "task": "", "next": "", "said": "", "none": ""},
            "finish": {"read": [], "checks": {c: "" for c in CHECKS}},
            "voice": {"source": "", "found": ""},
            "words": {"reader": "", "source": "", "found": ""},
            "disclaimers": {"reader": "", "found": "", "kept": []},
            "register": {"file": "", "entries": [], "none": ""}}


def registers_near(files, base, filename=None):
    """Register files (or plans) in the working folder, the record's folder, the texts' folders and above them."""
    seen, found = set(), []
    for start in [Path.cwd(), Path(base)] + [Path(f).resolve().parent for f in files]:
        for folder in [start.resolve(), *start.resolve().parents]:
            if folder not in seen:
                seen.add(folder)
                path = folder / (filename or decision_register.REGISTER)
                if path.is_file():
                    found.append(path)
    return found


def check_register(record, files, base):
    field = record.get("register") if isinstance(record.get("register"), dict) else {}
    entries = [str(e) for e in field.get("entries") or []]
    name, why = str(field.get("file") or "").strip(), written(field.get("none"))
    if not name:
        if not why:
            return ["register: name the decision register and the entries shown, "
                    'or write {"none": why nothing here comes from an earlier decision}']
        near = registers_near(files, base)
        if near:
            return [f"register: 'none' cannot be used, there is a register at {near[0]}; name it and the entries shown"]
        return []
    path = Path(name)
    if not path.is_absolute():
        path = Path(base) / path if (Path(base) / path).is_file() else path
    if not entries and not why:
        return ["register: list the entries that are shown (or write 'none': why this shows no recorded piece)"]
    return decision_register.show_problems(path, entries, [f for f in files if Path(f).is_file()])


def check(record, files, base="."):
    problems = []
    if not files:
        return ["name the text files that are about to be shown"]
    if not isinstance(record, dict):
        return ["the record is not a JSON object"]
    finish = record.get("finish") if isinstance(record.get("finish"), dict) else {}
    disclaimers = record.get("disclaimers") if isinstance(record.get("disclaimers"), dict) else {}
    recorded = {e.get("sha256") for e in record.get("shown") or [] if isinstance(e, dict)}
    texts, shaped = {}, {}
    for f in files:
        if not Path(f).is_file():
            problems.append(f"{f}: no such file")
            continue
        if has_pages(f):
            shaped[Path(f).name] = f
        else:
            texts[f] = Path(f).read_text(encoding="utf-8")
        if digest(f) not in recorded:
            problems.append(f"{f}: not the {'version' if Path(f).name in shaped else 'text'} on record; "
                            "run the pass on this version and record it")
    problems += check_pages(record, shaped) + check_wording(record, texts) + check_range(record)
    problems += check_board(record, files)
    problems += check_step(record, files, base)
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
    words = record.get("words") if isinstance(record.get("words"), dict) else {}
    for field in ("reader", "source", "found"):
        if not written(words.get(field)):
            problems.append(f"words.{field}: say who reads this, what of their own writing was read for the words "
                            "they use (or that none was found), and what was changed or kept")
    for field in ("reader", "found"):
        if not written(disclaimers.get(field)):
            problems.append(f"disclaimers.{field}: say who read the texts for disclaimers and what they found")
    kept = [k for k in disclaimers.get("kept") or []
            if isinstance(k, dict) and str(k.get("text", "")).strip() and written(k.get("because"))]
    problems += check_register(record, files, base)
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


def check_pages(record, shaped):
    """Nothing tall is shown, and each page with a shape is on record."""
    problems = []
    named = record.get("pages") if isinstance(record.get("pages"), dict) else {}
    asked = record.get("tall_asked") if isinstance(record.get("tall_asked"), dict) else {}
    if not shaped and not written(named.get("none")):
        problems.append("pages: give this check every picture, sheet, slide deck or PDF the person will open; "
                        'if there is none, write why under pages: {"none": ...}')
    for name in named:
        if name != "none" and name not in shaped:
            problems.append(f"pages.{name}: on record but not given to the check")
    for name, path in shaped.items():
        if not written(named.get(name)):
            problems.append(f"pages.{name}: write which approved template page it is on, or why none applies")
        try:
            found = landscape.tall(path)
        except (OSError, landscape.Unmeasurable) as error:
            problems.append(f"{path}: cannot be measured, so it cannot be shown: {error}")
            continue
        if found and not (Path(path).suffix.lower() not in DOCUMENTS and written(asked.get(name))):
            label, width, height = found[0]
            problems.append(f"{path}: {label} is taller than wide ({width:g} x {height:g}); "
                            "remake it landscape, on the approved template")
    return problems


def check_wording(record, texts):
    """No newly written line without the person's pick from real examples."""
    problems = []
    wording = record.get("new_wording") if isinstance(record.get("new_wording"), dict) else {}
    if not wording:
        return ['new_wording: say which texts hold a newly written line, with the board and the pick, '
                'or {"none": "<why not>"}']
    entries = {name: entry for name, entry in wording.items() if name != "none"}
    if not entries and not written(wording.get("none")):
        problems.append("new_wording.none: write why no newly written line is in these files")
    for name, entry in entries.items():
        entry = entry if isinstance(entry, dict) else {}
        if not written(entry.get("board")):
            problems.append(f"new_wording.{name}.board: name the board of real examples the person saw; "
                            "without one the line is not written yet")
        if not (str(entry.get("picked", "")).strip() or written(entry.get("my_guess"))):
            problems.append(f"new_wording.{name}.picked: quote their pick (or my_guess, with why nobody could be asked)")
    for f, text in texts.items():
        if OPENERS.search(text) and Path(f).name not in entries:
            problems.append(f"{f}: reads as a newly written message; it needs the board and their pick "
                            "under new_wording")
    return problems


def check_range(record):
    """Types stay wide and styles stay narrow."""
    chosen = record.get("range") if isinstance(record.get("range"), dict) else {}
    types = chosen.get("types") if isinstance(chosen.get("types"), dict) else {}
    style = chosen.get("style") if isinstance(chosen.get("style"), dict) else {}
    kept = [str(t).strip() for t in types.get("kept") or [] if str(t).strip()]
    if not kept and written(chosen.get("none")):
        wording = record.get("new_wording") if isinstance(record.get("new_wording"), dict) else {}
        if [name for name in wording if name != "none"]:
            return ["range: a newly written line has a type and a style; record both instead of 'none'"]
        return []
    if not kept:
        return ["range: write the types kept, each type dropped with why it does not apply, and the style; "
                'or {"none": "<why nothing shown has a type or style to choose>"}']
    problems = []
    dropped = types.get("dropped") or []
    if len(kept) == 1 and not dropped:
        problems.append("range.types: one type alone needs the others that were looked at, "
                        "each with why it does not apply")
    reasons = []
    for entry in dropped:
        entry = entry if isinstance(entry, dict) else {}
        name, why = str(entry.get("type", "")).strip(), str(entry.get("because", "")).strip()
        if not name or not written(why):
            problems.append(f"range.types.dropped.{name or '?'}: name the type and write why it does not apply here")
        elif NOT_A_REASON.search(why):
            problems.append(f"range.types.dropped.{name}: that does not make a type not apply; "
                            "keep it and order it later")
        reasons.append(why)
    if len([r for r in reasons if r]) != len(set(r for r in reasons if r)):
        problems.append("range.types.dropped: each type needs its own reason, not one reason for several")
    if written(style.get("asking")):
        return problems
    styles = [str(t).strip() for t in style.get("kept") or [] if str(t).strip()]
    if not 1 <= len(styles) <= 2:
        problems.append("range.style.kept: narrow to one or two styles that match the locked tone "
                        "(or, while the person is choosing the style, write what they were asked under style.asking)")
    if not written(style.get("tone")):
        problems.append("range.style.tone: write the locked tone and manner the styles were read against")
    return problems


def outside_links(path):
    """Outside links a person can open from a deck or a web page."""
    suffix = Path(path).suffix.lower()
    found = []
    if suffix in {".pptx", ".ppsx", ".potx"}:
        try:
            with zipfile.ZipFile(path) as deck:
                for name in deck.namelist():
                    if name.startswith("ppt/slides/_rels/") and name.endswith(".rels"):
                        for tag in re.findall(r"<Relationship\b[^>]*>", deck.read(name).decode("utf-8", "replace")):
                            target = re.search(r'Target="(https?://[^"]+)"', tag)
                            if target and 'TargetMode="External"' in tag:
                                found.append(html.unescape(target.group(1)))
        except (OSError, zipfile.BadZipFile):
            return []
    elif suffix in {".html", ".htm"}:
        text = Path(path).read_text(encoding="utf-8", errors="replace")
        found = [html.unescape(u) for u in re.findall(r'<a\b[^>]*?href="(https?://[^"]+)"', text)]
    return sorted(set(found))


def check_board(record, files):
    """No piece hangs on a board unless every locked rule was answered for it and fits."""
    board = record.get("board") if isinstance(record.get("board"), dict) else {}
    if not board:
        return ['board: screen every example shown against what is locked, '
                'or write {"none": "<why no board of examples is shown>"}']
    problems = []
    pieces = board.get("pieces") or []
    rules = board.get("rules") or []
    other = board.get("other_links") if isinstance(board.get("other_links"), dict) else {}
    known = {str(url) for url, why in other.items() if written(why)}
    if not pieces and not written(board.get("none")):
        problems.append("board: list the rules and the pieces shown, or write under 'none' why no board is shown")
    if pieces:
        ids = []
        for rule in rules:
            rule = rule if isinstance(rule, dict) else {}
            name = str(rule.get("id", "")).strip()
            if not name or not written(rule.get("rule")) or not str(rule.get("from", "")).strip():
                problems.append(f"board.rules.{name or '?'}: give an id, the locked line as a question, "
                                "and where it is locked")
            else:
                ids.append(name)
        if not ids:
            problems.append("board.rules: write the screen before the pieces; with nothing locked, "
                            "screen against the reader and the job")
        for number, piece in enumerate(pieces, 1):
            piece = piece if isinstance(piece, dict) else {}
            label = str(piece.get("name") or number)
            link = str(piece.get("link", "")).strip()
            if not link:
                problems.append(f"board.pieces.{label}: give the link that was opened")
            known.add(link)
            checks = piece.get("checks") if isinstance(piece.get("checks"), dict) else {}
            for name in ids:
                answer = checks.get(name) if isinstance(checks.get(name), dict) else {}
                if answer.get("fits") is not True:
                    problems.append(f"board.pieces.{label}: does not fit or was not answered on {name!r}; "
                                    "it is not hung, search for another")
                elif len(str(answer.get("seen", "")).strip()) < 6:
                    problems.append(f"board.pieces.{label}.{name}: quote or point at what on the opened piece shows it")
    for f in files:
        if Path(f).is_file():
            for url in outside_links(f):
                if url not in known:
                    problems.append(f"{f}: link {url} is neither a screened piece nor listed under board.other_links")
    return problems


def read_plan(path):
    """The plan's steps, their ids and what is wrong with it. The stop check uses it too."""
    try:
        plan = json.loads(path.read_text(encoding="utf-8"))
        tasks = [t for t in plan["tasks"] if isinstance(t, dict)]
        assert tasks
    except (OSError, ValueError, KeyError, TypeError, AssertionError) as error:
        return [], [], [f"step.plan: cannot read the plan at {path}: {error!r}"]
    problems, keys = [], []
    for number, task in enumerate(tasks, 1):
        key = str(task.get("id") or task.get("name") or "").strip()
        label = key or f"number {number}"
        if not key or key in keys:
            problems.append(f"plan.{label}: every step needs its own id or name")
        keys.append(key)
        state = task.get("state")
        if state not in STATES:
            problems.append(f"plan.{label}: state is 'open', 'done' or 'skipped'")
        elif state == "skipped" or (state == "done" and task.get("needs_ok")):
            if len(str(task.get("their_words", "")).strip()) < 2:
                problems.append(f"plan.{label}: closed without the owner's words; it is still open")
    return tasks, keys, problems


def check_step(record, files, base):
    """Nothing is shown for a step while an earlier step of the plan is open."""
    field = record.get("step") if isinstance(record.get("step"), dict) else {}
    if not field:
        return ['step: name the plan step this belongs to, or write {"none": "<why there is no plan>"}']
    if not str(field.get("plan", "")).strip():
        near = registers_near(files, base, PLAN)
        if near:
            return [f"step: a plan lies at {near[0]}; name the step this belongs to, 'none' is not accepted"]
        return [] if written(field.get("none")) else ["step.none: write why there is no plan"]
    path = Path(str(field["plan"]))
    tasks, keys, problems = read_plan(path if path.is_absolute() else Path(base) / path)
    if problems:
        return problems

    def find(value):
        value = str(value or "").strip()
        hits = [i for i, t in enumerate(tasks) if value and value in (str(t.get("id", "")), str(t.get("name", "")))]
        return hits[0] if len(hits) == 1 else None

    open_steps = [i for i, t in enumerate(tasks) if t["state"] == "open"]
    here = find(field.get("task"))
    if here is None:
        return [f"step.task: {field.get('task')!r} is not a step in the plan"]
    earlier = [i for i in open_steps if i < here]
    if earlier:
        first = keys[earlier[0]]
        asked = field.get("out_of_order") if isinstance(field.get("out_of_order"), dict) else {}
        if not written(asked.get("their_words")) or first not in str(asked.get("told", "")):
            problems.append(f"step: {keys[here]} is out of order, {first} is still open ({len(earlier)} open before it). "
                            f"Do {first}. Only the owner moves the order: their words asking for this step, "
                            "and what you told them is still open")
    after = [i for i in open_steps if i != here]
    if after:
        if find(field.get("next")) != after[0]:
            problems.append(f"step.next: the plan's next open step is {keys[after[0]]}")
        said = str(field.get("said", "")).strip()
        texts = [Path(f).read_text(encoding="utf-8") for f in files if Path(f).is_file() and not has_pages(f)]
        if len(said) < 6 or not any(said in text for text in texts):
            problems.append("step.said: the words you hand over must name the next step; quote them here")
    return problems


def check_task(record, plan, name):
    tasks = [t for t in (plan.get("tasks") or []) if isinstance(t, dict) and name in (t.get("name"), t.get("id"))] if isinstance(plan, dict) else []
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
    problems = check(record, argv[1:], Path(argv[0]).resolve().parent)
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
