#!/usr/bin/env python3
"""Check that every step a skill names was run, in order, on record.

Usage: python3 scripts/check_step_record.py <skill folder> <record.json>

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
        problems = check(argv[1], record)
    except (OSError, ValueError) as error:
        problems = [str(error)]
    for problem in problems:
        print("STEP MISSING:", problem)
    print("FAIL: do not show the result" if problems else "PASS: every named step is on record in order")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
