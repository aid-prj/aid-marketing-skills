#!/usr/bin/env python3
"""Fail while any page still says a rule that has been replaced.

Usage: python3 scripts/check_replaced_rules.py [repo ...]

Reads docs/replaced-rules.json: [{"old": "the replaced wording", "now": "where the
rule lives now", "since": "date"}]. Give more folders (such as a front door's
checkout) to check them against the same list. Records that no run reads
(HISTORY, CHANGELOG, not_read_by_runs) keep the old words. No external actions.
"""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
LIST = ROOT / "docs" / "replaced-rules.json"
KEPT = ("HISTORY", "CHANGELOG", "not_read_by_runs", "not-read-by-runs", "replaced-rules.json")


def squash(text):
    return "".join(text.split()).lower()


def check(repo, rules):
    problems = []
    for path in sorted(Path(repo).rglob("*")):
        rel = path.relative_to(repo).as_posix()
        if path.suffix.lower() not in {".md", ".html"} or any(k in rel for k in KEPT) or rel.startswith(("tests/", ".git/")):
            continue
        text = squash(path.read_text(encoding="utf-8", errors="replace"))
        for rule in rules:
            if squash(rule["old"]) in text:
                problems.append(f"{rel}: still says the replaced rule '{rule['old']}'; it now lives in {rule['now']}")
    return problems


def main(argv):
    rules = json.loads(LIST.read_text(encoding="utf-8"))
    problems = [p for repo in (argv or [ROOT]) for p in check(repo, rules)]
    for p in problems:
        print("FAIL:", p)
    if not problems:
        print(f"OK: no page says any of the {len(rules)} replaced rules.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
