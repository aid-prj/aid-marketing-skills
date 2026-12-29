#!/usr/bin/env python3
"""Check the free-text read-aloud test record for Perception Flow Model stimuli.

Usage: check_stimulus_read_aloud.py RECORD.json [SHEET-DATA.json]
Exit 0 when all seven stimuli have ten distinct simulated readers and at least
8 pass for every stimulus. Exit 1 on a failed or incomplete record, 2 on bad usage.

The record is the free-text format documented in references/writing-stimuli.md:

    {
      "method": "who or what simulated the readers, and the date",
      "stimuli": [
        {
          "id": 1,
          "from": "starting perception",
          "to": "next perception",
          "stimulus": "exact box text",
          "responses": [
            {"persona": "reader 1", "answer": "reader's own words", "pass": true, "evidence": "part of the stimulus that caused it"}
          ]
        }
      ]
    }

Each response is one reader's free-text answer. A record that stores choices,
scores or a pending status instead of these responses is not a read-aloud record.
"""
import json
import sys
from pathlib import Path

PASS_BAR = 8
FORMAT = "the documented free-text format: each stimulus needs a responses list of {persona, answer, pass, evidence}"


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def check(record, sheet=None):
    errors, lines = [], []
    if not isinstance(record, dict):
        return ["record must be an object"], lines
    if not filled(record.get("method")):
        errors.append("method is missing")
    if "status" in record and str(record.get("status")).strip().upper() not in ("", "COMPLETE"):
        errors.append(f"record status is {record.get('status')!r}; only a complete free-text record can pass")
    items = record.get("stimuli")
    if not isinstance(items, list):
        return errors + ["stimuli must be a list"], lines
    ids = [x.get("id") if isinstance(x, dict) else None for x in items]
    if len(items) != 7 or any(not isinstance(i, int) or isinstance(i, bool) for i in ids) or sorted(ids) != list(range(1, 8)):
        return errors + ["record must contain stimuli 1 to 7 exactly once each"], lines

    sheet_items = None
    if sheet is not None:
        sheet_items = sheet.get("stimuli") if isinstance(sheet, dict) else None
        if not isinstance(sheet_items, list) or len(sheet_items) != 7:
            errors.append("sheet data must contain seven stimuli")
            sheet_items = None

    for x in sorted(items, key=lambda v: v["id"]):
        n = x["id"]
        before = len(errors)
        for k in ("from", "to", "stimulus"):
            if not filled(x.get(k)):
                errors.append(f"stimulus {n}: {k} is missing")
        if sheet_items is not None:
            s = sheet_items[n - 1]
            if not isinstance(s, dict) or s.get("stimulus") != x.get("stimulus"):
                errors.append(f"stimulus {n}: tested text differs from the sheet")
        rs = x.get("responses")
        if not isinstance(rs, list):
            others = sorted(k for k in x if k not in ("id", "from", "to", "stimulus"))
            detail = f"; found {', '.join(others)} instead" if others else ""
            errors.append(f"stimulus {n}: responses must be a list in {FORMAT}{detail}")
            lines.append(f"stimulus {n}: no free-text responses FAIL")
            continue
        names = set()
        passed = 0
        for j, r in enumerate(rs, 1):
            if not isinstance(r, dict):
                errors.append(f"stimulus {n}: response {j} must be an object")
                continue
            if "choice" in r and "answer" not in r:
                errors.append(f"stimulus {n}: response {j} stores a choice, not a free-text answer")
            name = r.get("persona")
            if not filled(name):
                errors.append(f"stimulus {n}: response {j} has no persona")
            elif name.strip() in names:
                errors.append(f"stimulus {n}: repeated persona {name.strip()}")
            else:
                names.add(name.strip())
            if not filled(r.get("answer")) or not filled(r.get("evidence")):
                errors.append(f"stimulus {n}: response {j} needs an answer and evidence")
            if not isinstance(r.get("pass"), bool):
                errors.append(f"stimulus {n}: response {j} pass must be true or false")
            elif r["pass"]:
                passed += 1
        if len(rs) != 10 or len(names) != 10:
            errors.append(f"stimulus {n}: needs 10 distinct personas, found {len(names)}")
        if passed < PASS_BAR:
            errors.append(f"stimulus {n}: {passed}/10 passed, needs at least {PASS_BAR}/10")
        lines.append(f"stimulus {n}: {passed}/{len(rs)} " + ("PASS" if len(errors) == before else "FAIL"))
    return errors, lines


def main(argv):
    if len(argv) not in (2, 3):
        print(__doc__, file=sys.stderr)
        return 2
    try:
        record = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
        sheet = json.loads(Path(argv[2]).read_text(encoding="utf-8")) if len(argv) == 3 else None
    except (OSError, ValueError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2
    errors, lines = check(record, sheet)
    print("\n".join(lines + [f"FAIL: {e}" for e in errors]))
    print("RESULT: " + ("FAIL" if errors else "PASS"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
