#!/usr/bin/env python3
"""Check that every step a skill names was run, in order, on record.

Usage: python3 scripts/check_step_record.py <skill folder> <record.json>
       python3 scripts/check_step_record.py --chain <record.json>

In a chain, a step that gets a new output after later steps were made from it
leaves those steps out of date, and the record fails until each is begun again
(or recorded "holds" with why). A change made outside a step is written as
{"step": "change", "name": <step>, "quote": <the person's words>}. A plan step
may list the earlier steps it is made from under "uses"; without it, every
earlier step. "touches" on a change names earlier steps it also changes.

Reads the "Skills this step runs" table of the skill's SKILL.md and a record of
events written while the work was done. It checks the record against the table.
It cannot prove that a step was done well, or done at all: it stops a step from
being left out, run too late or explained away without anybody seeing.
No external actions.
"""
import json
from pathlib import Path
import re
import sys

LINK = re.compile(r"\[([a-z0-9-]+)\]\(\.\./([a-z0-9-]+)/SKILL\.md\)")
EMPTY = {"", "ok", "done", "none", "n/a", "na", "yes", "ran", "checked", "not run", "skipped"}


def table_rows(text):
    """Yield (when, cell) for each row of the step table."""
    section = re.search(r"^## Skills this step runs$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not section:
        return
    for line in section.group(1).splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and LINK.search(cells[1]):
            yield cells[0], cells[1]


def required(cell):
    """Groups of skills; one skill of each group must be on record."""
    groups = []
    for part in re.split(r",? and (?=\[)", cell):
        names = [m.group(2) for m in LINK.finditer(part)]
        if not names:
            continue
        if re.search(r"\) or \[", part):
            groups.append(names)
        else:
            groups.extend([n] for n in names)
    return groups


def said(event, field):
    value = str(event.get(field, "")).strip()
    return len(value) >= 12 and value.lower().rstrip(".") not in EMPTY


def entry_problems(name, event, conditional):
    status = event.get("status")
    need = {"run": ["found"], "owner_skipped": ["quote"],
            "blocked": ["missing", "tried"], "not_applicable": ["because"]}
    if status not in need:
        return [f"{name}: status must be run, owner_skipped, blocked or not_applicable, not {status!r}"]
    if status == "not_applicable" and not conditional:
        return [f"{name}: this row has no condition, so it cannot be not_applicable"]
    return [f"{name}: {status} needs '{f}' written out" for f in need[status] if not said(event, f)]


def check_chain(record):
    """A run of several steps: list first, reread before each, nothing early."""
    plan = record.get("plan") if isinstance(record, dict) else None
    events = record.get("events") if isinstance(record, dict) else None
    if not isinstance(plan, list) or not plan or not all(isinstance(p, dict) for p in plan):
        return ["no 'plan' list: at the start, list every step, its skill and where the person answers"]
    problems = [f"plan step {i + 1}: needs a 'name' and a 'skill'"
                for i, p in enumerate(plan) if not (p.get("name") and p.get("skill"))]
    if problems:
        return problems
    if not isinstance(events, list) or not all(isinstance(e, dict) for e in events):
        return ["the record needs an 'events' list, written in the order things happened"]
    names = [p["name"] for p in plan]
    if len(set(names)) != len(names):
        return ["two steps in the plan have the same name"]
    made, answered, left_out, begun, last = set(), set(), set(), set(), None
    stale = {}  # step -> the earlier change it was made before

    def changed(source, touched=()):
        """Mark every step made from `source` (and from those) as out of date."""
        spread = [source]
        for step in touched:
            if step in made and step != source:
                stale[step] = source
                spread.append(step)
        for item in spread:
            for later in plan[names.index(item) + 1:]:
                step = later["name"]
                uses = later.get("uses")
                if step in made and step != source and step not in spread and (not uses or item in uses):
                    stale[step] = source
                    spread.append(step)

    for event in events:
        kind, name = event.get("step"), event.get("name")
        if kind == "recap":
            last = event
            continue
        if kind in ("begin", "output", "answer", "leave_out", "change", "holds") and name not in names:
            problems.append(f"{name}: not on the list made at the start; add it to the plan first")
        elif kind == "begin":
            if not last or last.get("now") != name:
                problems.append(f"{name}: begun without rereading the list and saying it is the step now")
            else:
                for field in ("done", "skill", "next"):
                    if field not in last:
                        problems.append(f"{name}: the reread before it leaves out '{field}'")
            for earlier in plan[: names.index(name)]:
                before = earlier["name"]
                if before in left_out:
                    continue
                if before not in made:
                    problems.append(f"{name}: begun before '{before}' had its output")
                elif before in stale and (not plan[names.index(name)].get("uses")
                                         or before in plan[names.index(name)]["uses"]):
                    problems.append(f"{name}: begun while '{before}' is out of date since '{stale[before]}' changed; "
                                    "redo that one first")
                elif earlier.get("answer") and before not in answered:
                    problems.append(f"{name}: begun before the person's answer on '{before}'")
            begun.add(name)
            last = None
        elif kind == "output":
            if name not in begun:
                problems.append(f"{name}: output recorded for a step that was never begun")
            if said(event, "output"):
                # a new result after the chain moved on, or a redo: the old yes was for the old one,
                # and what was built on it is out of date
                if name in made and (name in stale or any(l in made for l in names[names.index(name) + 1:])):
                    answered.discard(name)
                    changed(name)
                made.add(name)
                stale.pop(name, None)
            else:
                problems.append(f"{name}: 'output' needs what was made, written out")
        elif kind == "answer":
            if name not in made:
                problems.append(f"{name}: an answer recorded before there was anything to answer")
            elif str(event.get("quote", "")).strip() or event.get("guess") is True:
                answered.add(name)
            else:
                problems.append(f"{name}: 'answer' needs the person's words, or a marked guess")
        elif kind == "change":
            if name not in made:
                continue
            if not str(event.get("quote", "")).strip() and not said(event, "because"):
                problems.append(f"{name}: 'change' needs the person's words ('quote') or why ('because')")
            answered.discard(name)
            stale[name] = name
            touched = event.get("touches") or []
            unknown = [t for t in touched if t not in names]
            problems += [f"{t}: named in 'touches' but not on the list" for t in unknown]
            changed(name, [t for t in touched if t in names])
        elif kind == "holds":
            if name not in stale:
                problems.append(f"{name}: 'holds' on a step that nothing changed under")
            elif not said(event, "because"):
                problems.append(f"{name}: 'holds' needs 'because': why it is still right")
            elif any(b in stale for b in (plan[names.index(name)].get("uses") or names[: names.index(name)])):
                problems.append(f"{name}: redo or re-check the earlier steps first")
            else:
                stale.pop(name)
        elif kind == "leave_out":
            found = entry_problems(name, event, True)
            problems += found
            if not found:
                left_out.add(name)
    for step in names:
        if step in stale:
            why = "its result was changed and not made again" if stale[step] == step else \
                f"made before '{stale[step]}' changed"
            problems.append(f"{step}: out of date, {why}; begin it again, or record 'holds' with why")
    return problems


def check(skill_dir, record):
    skill_dir = Path(skill_dir)
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    rows = list(table_rows(text))
    if not rows:
        return ["no 'Skills this step runs' table found"]
    events = record.get("events") if isinstance(record, dict) else None
    if not isinstance(events, list) or not all(isinstance(e, dict) for e in events):
        return ["the record needs an 'events' list, written in the order things happened"]
    problems = []
    drafts = [i for i, e in enumerate(events) if e.get("step") == "first_draft"]
    if not drafts:
        return ["no 'first_draft' event: mark when the first line or draft was written"]
    first = drafts[0]
    if re.search(r"^## Pick real ", text, re.M):
        picks = [i for i, e in enumerate(events)
                 if e.get("step") == "picks" and (e.get("picks") or e.get("guess"))]
        if not picks or picks[0] > first:
            problems.append("picks: the person's picks (or 'guess') must be on record before the first draft")
    for when, cell in rows:
        early = when.lower().startswith("before drafting")
        conditional = " when " in cell
        for group in required(cell):
            name = " or ".join(group)
            found = [(i, e) for i, e in enumerate(events) if e.get("skill") in group]
            if not found:
                problems.append(f"{name}: not on record ({when})")
                continue
            index, event = found[0]
            problems += entry_problems(name, event, conditional)
            if early and index > first:
                problems.append(f"{name}: recorded after the first draft; run it and write again")
            if not early and index < first:
                problems.append(f"{name}: recorded before there was anything to check ({when})")
        if "post-QA check" in cell:
            after = [e for e in events[first:] if e.get("step") == "post_qa_check"]
            if not after:
                problems.append("post_qa_check: not on record after the first draft")
            else:
                problems += entry_problems("post_qa_check", after[-1], False)
    if any("research-skills-before-iterating-output" in cell for _, cell in rows):
        if not list((skill_dir / "research-receipts").glob("RECEIPT_*.md")):
            problems.append("research receipt: none for this skill, so the pre-draft check must run a refresh first")
    return problems


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip())
        return 2
    try:
        record = json.loads(Path(argv[2]).read_text(encoding="utf-8"))
        problems = check_chain(record) if argv[1] == "--chain" else check(argv[1], record)
    except (OSError, ValueError) as error:
        problems = [str(error)]
    for problem in problems:
        print("STEP MISSING:", problem)
    print("FAIL: do not show the result" if problems else "PASS: every named step is on record in order")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
