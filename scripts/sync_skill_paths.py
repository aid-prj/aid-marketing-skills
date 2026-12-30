#!/usr/bin/env python3
"""Check or refresh the complete files behind previously published URLs."""
import argparse
import csv
import json
from pathlib import Path
import re
import subprocess
from skill_catalog import compatibility_names

ROOT = Path(__file__).resolve().parents[1]


def read_index(root):
    aliases = compatibility_names(root)
    rows = json.loads((root / "skills-index.json").read_text(encoding="utf-8"))["skills"]
    names = {r["name"]: r for r in rows}
    targets = {}
    for r in rows:
        name = r["name"]
        dest = r.get("redirect_to", name)
        if dest not in names or "redirect_to" in names[dest]:
            raise ValueError(f"Invalid or chained redirect from {name}")
        if r["path"] != f"skills/{name}/SKILL.md":
            raise ValueError(f"Incorrect path for {name}")
        source = root / r["path"]
        if source.is_symlink() or source.parent.is_symlink():
            raise ValueError(f"Expected a regular skill at {source}")
        header = source.read_text(encoding="utf-8").split("\n---\n", 1)[0]
        if not re.search(r"^name: " + re.escape(name) + "$", header, re.M):
            raise ValueError(f"Incorrect name at {source}")
        for code in r["legacy_ids"]:
            if not re.fullmatch(r"[A-Z0-9]+(?:-[A-Z0-9]+)+", code) or not re.search(
                    r"^(?:legacy_id|aliases): [^\n]*(?<![A-Z0-9-])" + re.escape(code) + r"(?![A-Z0-9-])", header, re.M):
                raise ValueError(f"Missing legacy ID {code} in {name}")
        for key in (name, r["previous_name"], *r["legacy_ids"]):
            if targets.setdefault(key, dest) != dest:
                raise ValueError(f"Ambiguous lookup for {key}")
    codes = {code for row in rows for code in row["legacy_ids"]}
    with (root / "LEGACY_ID_MAP.csv").open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            code = row["legacy_id"]
            target = targets[code]
            if row["new_slug"] != target or row["new_path"] != names[target]["path"]:
                raise ValueError(f"Wrong CSV destination for {code}")
            codes.discard(code)
    if codes:
        raise ValueError(f"Missing CSV lookups: {sorted(codes)}")
    return rows, aliases, targets


def directory(rows):
    text = ["# Skill directory", "",
            "Find a skill by current name, former name or legacy code. Only the current entry is listed. "
            "The existing redirect points directly to its destination.", "",
            "| Skill | Previous name | Legacy codes |",
            "| --- | --- | --- |"]
    for row in sorted(rows, key=lambda r: r["name"]):
        name = row["name"]
        previous = row["previous_name"] if row["previous_name"] != name else ""
        display = f"[{name}]({row['path']})"
        if "redirect_to" in row:
            dest = row["redirect_to"]
            display += f" → [{dest}](skills/{dest}/SKILL.md)"
        text.append(f"| {display} | {previous} | {', '.join(row['legacy_ids'])} |")
    return ("\n".join(text) + "\n").encode("utf-8")


def check(root, write=False):
    rows, aliases, _ = read_index(root)
    paths = subprocess.check_output(["git", "ls-files", "-z", "--", "skills", "evals"],
                                    cwd=root).decode("utf-8").split("\0")
    tracked = {Path(p) for p in paths if p}
    entries = {p.parts[1] for p in tracked if p.match("skills/*/SKILL.md") and p.parts[1] not in aliases}
    if entries != {r["name"] for r in rows}:
        raise ValueError("Reconcile tracked skill directories with skills-index.json")
    errors = []

    def verify(path, expected):
        dest = root / path
        if dest.is_symlink() or any(d.is_symlink() for d in dest.parents if d != root):
            raise ValueError(f"Refusing linked path {path}")
        if not dest.is_file() or dest.read_bytes() != expected:
            if not write:
                errors.append(str(path))
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(expected)

    verify(Path("DIRECTORY.md"), directory(rows))
    back = {new: old for old, new in aliases.items()}
    mirrors = 0
    for path in sorted(tracked):
        section, folder, *rest = path.parts
        if folder in back:
            dest = Path(section, back[folder], *rest)
            source = root / path
            if source.is_symlink() or any(parent.is_symlink() for parent in source.parents if parent != root):
                raise ValueError(f"Refusing linked source {path}")
            verify(dest, source.read_bytes())
            if dest not in tracked and not write:
                errors.append(f"not staged: {dest}")
            mirrors += 1
        elif folder in aliases and Path(section, aliases[folder], *rest) not in tracked:
            errors.append(f"missing source for {path}")
    if errors:
        raise ValueError("Check these paths before committing:\n" + "\n".join(errors))
    return len(rows), len(aliases), mirrors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group()
    choices.add_argument("--write", action="store_true", help="refresh generated copies and directory")
    choices.add_argument("--lookup", help="print the skill path for a name or legacy code")
    args = parser.parse_args()
    if args.lookup:
        _, _, targets = read_index(ROOT)
        target = targets.get(args.lookup.strip())
        if not target:
            parser.error("Unknown skill or code")
        print(f"skills/{target}/SKILL.md")
    else:
        print("entries=%d previous_paths=%d mirror_files=%d" % check(ROOT, args.write))


if __name__ == "__main__":
    main()
