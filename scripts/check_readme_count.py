#!/usr/bin/env python3
"""Check that the skill count in README.md matches the skills folder.

  python3 scripts/check_readme_count.py          check, exit 1 on a mismatch
  python3 scripts/check_readme_count.py --fix    rewrite the count in README.md

Count folders under skills/ containing SKILL.md, excluding generated compatibility copies.
README.md must contain exactly one "<number> skill files" phrase.
"""
import argparse
import os
import re
import sys

from skill_catalog import compatibility

PHRASE = re.compile(r"\b(\d+) skill files\b")


def count_skills(root):
    skills = os.path.join(root, "skills")
    aliases = compatibility(root)
    return sum(
        1 for d in os.listdir(skills)
        if d not in aliases and os.path.isfile(os.path.join(skills, d, "SKILL.md"))
    )


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check the README skill count.")
    ap.add_argument("root", nargs="?", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--fix", action="store_true", help="rewrite the count in README.md")
    a = ap.parse_args(argv)
    readme = os.path.join(a.root, "README.md")
    try:
        text = open(readme, encoding="utf-8").read()
        actual = count_skills(a.root)
    except (OSError, ValueError) as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    found = PHRASE.findall(text)
    if len(found) != 1:
        print(f"FAIL: README.md has {len(found)} '<number> skill files' phrases; expected exactly one.")
        return 1
    stated = int(found[0])
    if stated == actual:
        print(f"OK: README.md says {stated} skill files, and skills/ holds {actual}.")
        return 0
    if a.fix:
        text = PHRASE.sub(f"{actual} skill files", text, count=1)
        open(readme, "w", encoding="utf-8").write(text)
        print(f"FIXED: README.md count {stated} -> {actual}.")
        return 0
    print(f"FAIL: README.md says {stated} skill files, but skills/ holds {actual}. Run with --fix.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
