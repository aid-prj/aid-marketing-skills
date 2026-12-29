#!/usr/bin/env python3
"""Structural validator for STAC Objective Records.

Usage:
    python3 validate_stac_objective.py RECORD.md [RECORD.md ...]

Exit codes:
    0  every record passes the structural checks
    1  at least one record fails (each problem is printed)
    2  usage error, or a file could not be read

The validator checks structure only: required fields, anchored levels,
evidence rules, the consistency trace, and the lock statement. It does not
judge whether the objective is a good one; that stays with the reviewer.
Standard library only. Python 3.8 or later.
"""
import re
import sys

LAYERS = [
    "Strategy",
    "Canonical Quadrant",
    "Brand Holotype Model",
    "Perception Flow Model",
    "Brief",
]
PLACEHOLDER = re.compile(r"<[^\n]+>")
MISSING_VALUES = {"", "not stated", "not supplied", "tbd", "none", "-", "n/a"}


def field(text, label):
    """Return the value after '- <label>:' or '<label>:' on a line, or None."""
    pattern = r"^[ \t]*(?:[-*][ \t]*)?" + re.escape(label) + r"[ \t]*:[ \t]*(.*)$"
    m = re.search(pattern, text, re.M)
    return m.group(1).strip() if m else None


def is_missing(value):
    if value is None:
        return True
    v = value.strip().replace("\x60", "").lower()
    return v in MISSING_VALUES or bool(PLACEHOLDER.search(value))


def section(text, heading_pattern):
    """Body of the first heading matching heading_pattern, up to the next heading of the same or higher level."""
    m = re.search(r"^(#{2,3})[ \t]*" + heading_pattern + r".*$", text, re.M)
    if not m:
        return None
    level = len(m.group(1))
    rest = text[m.end():]
    nxt = re.search(r"^#{1," + str(level) + r"}[ \t]", rest, re.M)
    return rest[: nxt.start()] if nxt else rest


def split_ctas(value):
    parts = re.split(r",|、| and |;", value)
    return [p for p in (x.strip() for x in parts) if p]


def check_record(text):
    problems = []
    verdict = field(text, "Verdict") or ""
    if verdict.upper().startswith("HOLD"):
        # A hold record locks nothing; it only has to name its verdict.
        return problems, "HOLD"

    anchor = field(text, "Objective anchor")
    if anchor is None:
        problems.append("missing 'Objective anchor: declared | inferred (reason)'")
    else:
        a = anchor.lower()
        if a.startswith("inferred"):
            reason = re.search(r"\((.+)\)", anchor)
            if not reason or is_missing(reason.group(1)):
                problems.append("anchor is 'inferred' but gives no reason")
        elif not a.startswith("declared"):
            problems.append("Objective anchor must be 'declared' or 'inferred (reason)'")

    for label in ["Target Reader", "Perception Flow Model stage", "Perception change", "Target CTA"]:
        if is_missing(field(text, label)):
            problems.append("missing or unfilled field: " + label)

    reader = field(text, "Target Reader")
    if reader and reader.strip().lower() in {"marketers", "everyone", "business owners", "general audience"}:
        problems.append("Target Reader is generic")

    change = field(text, "Perception change")
    if change and not is_missing(change):
        if not (re.search(r"\bfrom\b", change, re.I) and re.search(r"\bto\b", change, re.I)):
            problems.append("Perception change is not written as a from-state and a to-state")

    cta = field(text, "Target CTA")
    if cta and not is_missing(cta) and len(split_ctas(cta)) > 1:
        problems.append("more than one Target CTA")

    for letter, name in [("S", "Specific"), ("T", "Testable"), ("A", "Achievable"), ("C", "Consistent")]:
        body = section(text, re.escape(letter) + r"[ \t]*:[ \t]*" + name)
        if body is None:
            problems.append("missing section: " + letter + ": " + name)
            continue
        chk = re.search(r"^" + letter + r" check[ \t]*:[ \t]*(PASS|FAIL)", body, re.M)
        if not chk:
            problems.append("missing '" + letter + " check: PASS | FAIL'")
        elif chk.group(1) == "FAIL":
            problems.append(letter + " (" + name + ") check is FAIL")

    t_body = section(text, r"T[ \t]*:[ \t]*Testable") or ""
    for label in ["Test method", "Reader evidence of success", "Pass bar"]:
        if is_missing(field(t_body, label)):
            problems.append("Testable: missing or unfilled '" + label + "'")
    tm = field(t_body, "Test method") or ""
    if re.search(r"after (publishing|release|launch)|post[- ]release", tm, re.I):
        problems.append("Testable: test method runs only after release; the test must be the gate before release")

    c_body = section(text, r"C[ \t]*:[ \t]*Consistent") or ""
    positions = []
    for layer in LAYERS:
        row_re = re.compile(r"\|[ \t]*" + re.escape(layer) + r"[ \t]*\|")
        rows = [ln for ln in c_body.splitlines() if ln.strip().startswith("|") and row_re.search(ln)]
        if not rows:
            problems.append("Consistent: trace is missing layer '" + layer + "'")
            continue
        positions.append(c_body.find(rows[0]))
        cells = [c.strip() for c in rows[0].strip().strip("|").split("|")]
        if len(cells) < 5 or is_missing(cells[2]) or is_missing(cells[3]):
            problems.append("Consistent: layer '" + layer + "' lacks what it says, or its source and date")
        elif cells[-1].lower().startswith("no"):
            problems.append("Consistent: layer '" + layer + "' is marked not consistent")
    if positions != sorted(positions):
        problems.append("Consistent: layers are not in bottom-up order (Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, Brief)")

    r_body = section(text, r"Locked scoring rubric")
    if r_body is None:
        problems.append("missing section: Locked scoring rubric")
    else:
        dims = list(re.finditer(r"^###[ \t]+(D\d+)[ \t]*:[ \t]*(.*)$", r_body, re.M))
        if not dims:
            problems.append("rubric has no dimensions (expected headings like '### D1: ...')")
        for i, d in enumerate(dims):
            end = dims[i + 1].start() if i + 1 < len(dims) else len(r_body)
            body = r_body[d.start():end]
            name = d.group(1)
            if is_missing(field(body, "Observable reader evidence")):
                problems.append("rubric " + name + ": missing observable reader evidence")
            for lvl in range(1, 6):
                m = re.search(r"^[ \t]*[-*][ \t]*" + str(lvl) + r"[ \t]*:[ \t]*(.*)$", body, re.M)
                if not m or is_missing(m.group(1)):
                    problems.append("rubric " + name + ": missing anchored level " + str(lvl))
            if is_missing(field(body, "Evidence requirement")):
                problems.append("rubric " + name + ": missing evidence requirement")
        if not re.search(r"[Nn]o evidence means 0", r_body):
            problems.append("rubric rules: missing 'No evidence means 0'")

    lock = field(text, "Locked before drafting")
    if lock is None or not lock.lower().startswith("yes"):
        problems.append("record is not locked before drafting")
    if is_missing(field(text, "Lock date and time")):
        problems.append("missing lock date and time")

    if not verdict:
        problems.append("missing 'Verdict'")
    elif not verdict.upper().startswith("LOCKED"):
        problems.append("verdict is '" + verdict + "', not LOCKED")
    if verdict.upper().startswith("LOCKED") and anchor and anchor.lower().startswith("inferred") and "inferred" not in verdict.lower():
        problems.append("anchor is inferred but verdict is not 'LOCKED (inferred)'")
    return problems, verdict


def main(argv):
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        print(__doc__)
        return 2 if len(argv) < 2 else 0
    failed = False
    for path in argv[1:]:
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except (OSError, UnicodeDecodeError) as exc:
            print("ERROR " + path + ": cannot read file (" + str(exc) + ")")
            return 2
        problems, verdict = check_record(text)
        if problems:
            failed = True
            print("FAIL " + path)
            for p in problems:
                print("  - " + p)
        else:
            print("PASS " + path + (" (hold record)" if verdict == "HOLD" else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
