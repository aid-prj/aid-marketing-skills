#!/usr/bin/env python3
"""Check a dynamic positioning record used as the tie-breaker against a mature category leader.

Objective: when a brand faces a mature category leader, the tie is broken by asking whether
the evaluation axes can be moved (market creation) before the brand itself is moved, because
moving a brand across quadrants risks its DNA and loyal users and tends to produce only a
well-made second place. Source: 音部大輔『ブランディングの文法 意味と市場の創造』
(宣伝会議, 2026), pp. 92-93, 147-148, 157-162.

Usage:
  python3 check_dynamic_positioning.py record.json

The record applies only when mature_category_leader is true and the collision is about
moving the brand toward the leader versus changing the axes. Otherwise the script reports
NOT_APPLICABLE and exits 0, and the existing four-tier tie-break stands.

Exit codes: 0 pass or not applicable; 1 a protocol fault (codes printed); 2 usage or JSON error.
"""
import json
import sys

MOVES = ("move_axes", "move_brand")


def filled(v):
    return isinstance(v, str) and v.strip() != ""


def check(rec):
    faults = []

    def bad(code, msg):
        faults.append(f"{code}: {msg}")

    if not isinstance(rec, dict):
        return ["DYNAMIC_POSITIONING_RECORD_INVALID: the record must be one JSON object"], True
    if rec.get("mature_category_leader") is not True or rec.get("collision") != "move_brand_vs_move_axes":
        return [], False
    for k in ("brands_placed_first", "axes_discovered_after_placement"):
        if rec.get(k) is not True:
            bad("DYNAMIC_POSITIONING_ORDER", f"{k} must be true: place the brands first, then discover the axes that explain the layout")
    quads = rec.get("quadrants_attractive")
    if not isinstance(quads, list) or len(quads) != 4 or not all(filled(q) for q in quads):
        bad("QUADRANT_NOT_ATTRACTIVE", "record four axis ends, each attractive to some consumers")
    chosen = rec.get("chosen_move")
    if chosen not in MOVES:
        bad("DYNAMIC_POSITIONING_MOVE_MISSING", "chosen_move must be move_axes or move_brand")
    if chosen == "move_brand":
        if rec.get("existential_turnaround") is not True:
            bad("BRAND_MOVED_WITHOUT_TURNAROUND", "moving the brand across quadrants is allowed only in an existential turnaround; otherwise move the axes")
        if not filled(rec.get("dna_and_loyalist_risk")):
            bad("BRAND_MOVED_WITHOUT_TURNAROUND", "a brand move records the risk to the brand DNA and loyal users")
    if chosen == "move_axes" and not filled(rec.get("axis_to_raise")):
        bad("AXIS_TO_RAISE_MISSING", "moving the axes names the attribute or meaning whose importance is raised")
    if not filled(rec.get("resource_advantage_reason")):
        bad("RESOURCE_ADVANTAGE_REASON_MISSING", "the chosen move states why it builds resource advantage")
    return faults, True


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        rec = json.load(open(argv[0], encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"cannot read {argv[0]}: {e}")
        return 2
    faults, applies = check(rec)
    if faults:
        print("\n".join(faults))
        return 1
    print("OK dynamic positioning" if applies else "NOT_APPLICABLE: existing tie-break stands")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
