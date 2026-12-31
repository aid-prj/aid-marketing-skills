#!/usr/bin/env python3
"""Find a creative decision and re-locate its source line in the checked-out file."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs" / "creative-decisions.csv"


def entries():
    with CATALOG.open(encoding="utf-8", newline="") as src:
        yield from csv.DictReader(src)


def lookup(term="", output=""):
    """Match identifiers exactly or search the decision and actual operation."""
    for row in entries():
        if output and output not in row["output"]:
            continue
        if (not term or row["id"] == term.upper() or term in row["decision"]
                or term in row["operation"]):
            yield row


def locate(row, marketer=None):
    """Return a 1-based line number, or None for an unavailable sibling checkout."""
    path = row["source"]
    root = ROOT
    if path.startswith("marketer:"):
        if marketer is None:
            return None
        root = Path(marketer).resolve()
        path = path.split(":", 1)[1]
    file = (root / path).resolve()
    if root not in file.parents:
        raise ValueError("Source must be inside the indicated repository")
    hits = [i for i, line in enumerate(file.read_text(encoding="utf-8").splitlines(), 1)
            if hashlib.sha256(line.strip().encode("utf-8")).hexdigest()[:16] == row["line_key"]]
    if len(hits) != 1:
        raise ValueError(f"Recheck the source and operation for {row['id']} in {path}")
    return hits[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("term", nargs="?", default="", help="Exact ID or part of decision/operation")
    parser.add_argument("--output", default="", help="Part of the output label")
    parser.add_argument("--marketer", type=Path, help="Directory of the matching front-door checkout")
    args = parser.parse_args()
    for row in lookup(args.term, args.output):
        print(json.dumps(dict(row, line=locate(row, args.marketer)), ensure_ascii=False))


if __name__ == "__main__":
    main()
