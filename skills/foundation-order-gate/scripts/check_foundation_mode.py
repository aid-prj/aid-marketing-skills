#!/usr/bin/env python3
"""Check which foundation-order mode a run uses and whether its required record is complete.

Objective: the linear order (Strategy, Canonical Quadrant, Brand Holotype Model,
Perception Flow Model, brief) stays the default for new brands and for strategy-change
cascades, while an existing brand's annual plan can reuse its locked Brand Holotype Model
DNA, and a real 4P breakthrough can send the work back up to review Strategy and the
Brand Holotype Model instead of rewriting the target or benefit to fit the 4P.
Source: 音部大輔『ブランディングの文法 意味と市場の創造』(宣伝会議, 2026), pp. 141-143, 146, 154.

Usage:
  python3 check_foundation_mode.py mode-record.json

Exit codes: 0 the mode and its record are valid; 1 a mode or record fault (codes printed);
2 usage error or unreadable JSON.
"""
import json
import sys

MODES = ("linear", "annual_plan", "upward_discovery")
FRESH = ("Fresh", "Possibly Stale", "HOLD: Research Required")


def filled(v):
    return isinstance(v, str) and v.strip() != ""


def check(rec):
    faults = []

    def bad(code, msg):
        faults.append(f"{code}: {msg}")

    if not isinstance(rec, dict):
        return ["MODE_RECORD_INVALID: the record must be one JSON object"]
    mode = rec.get("mode", "linear")
    if mode not in MODES:
        bad("MODE_UNKNOWN", f"mode must be one of {', '.join(MODES)}")
        return faults
    brand = rec.get("brand_status")
    cascade = rec.get("strategy_change_cascade") is True

    if mode == "linear":
        return faults

    if mode == "annual_plan":
        # Entry condition: an existing brand, an annual or periodic plan, no strategy change,
        # and a locked Brand Holotype Model that a freshness check found Fresh.
        if brand != "existing":
            bad("ANNUAL_PLAN_MODE_NOT_ELIGIBLE", "Annual Plan Mode needs an existing brand; a new brand follows the linear order")
        if cascade:
            bad("ANNUAL_PLAN_MODE_NOT_ELIGIBLE", "a strategy-change cascade follows the linear order")
        if rec.get("plan_cycle") not in ("annual", "half_year", "periodic"):
            bad("ANNUAL_PLAN_MODE_NOT_ELIGIBLE", "plan_cycle must be annual, half_year or periodic")
        r = rec.get("annual_plan_record")
        if not isinstance(r, dict):
            bad("ANNUAL_PLAN_RECORD_MISSING", "Annual Plan Mode needs annual_plan_record")
            return faults
        for k in ("locked_brand_holotype_model", "locked_version_or_date", "freshness_check", "freshness_result", "dna_reuse_statement"):
            if not filled(r.get(k)):
                bad("ANNUAL_PLAN_RECORD_MISSING", f"annual_plan_record.{k} is required")
        fr = r.get("freshness_result")
        if filled(fr) and fr not in FRESH:
            bad("ANNUAL_PLAN_RECORD_MISSING", "freshness_result must be Fresh, Possibly Stale or HOLD: Research Required")
        if filled(fr) and fr != "Fresh":
            bad("ANNUAL_PLAN_DNA_NOT_FRESH", "the locked Brand Holotype Model is not Fresh; leave Annual Plan Mode and review it in the linear order")
        if r.get("dna_rewritten") is True:
            bad("ANNUAL_PLAN_DNA_REWRITTEN", "Annual Plan Mode reuses the locked target and benefit; a DNA change is a strategy-change cascade in the linear order")
        return faults

    # upward_discovery
    b = rec.get("breakthrough")
    if not isinstance(b, dict) or not filled(b.get("description")) or b.get("four_p_element") not in ("product", "price", "place", "promotion"):
        bad("UPWARD_DISCOVERY_NO_BREAKTHROUGH", "Upward Discovery Mode needs breakthrough.description and breakthrough.four_p_element (product, price, place or promotion)")
    elif b.get("evidence_backed") is not True:
        bad("UPWARD_DISCOVERY_NO_BREAKTHROUGH", "the breakthrough must be backed by evidence (breakthrough.evidence_backed true), not a wish")
    r = rec.get("upward_review_record")
    if not isinstance(r, dict):
        bad("UPWARD_REVIEW_RECORD_MISSING", "Upward Discovery Mode needs upward_review_record")
        return faults
    for k in ("strategy_review", "brand_holotype_model_review", "return_step", "decision"):
        if not filled(r.get(k)):
            bad("UPWARD_REVIEW_RECORD_MISSING", f"upward_review_record.{k} is required")
    if r.get("return_step") not in (None, "") and r.get("return_step") not in ("objective_reinterpretation", "resource_search"):
        bad("UPWARD_REVIEW_RECORD_MISSING", "return_step must be objective_reinterpretation or resource_search")
    if r.get("target_or_benefit_changed_to_fit_4p") is True:
        bad("DNA_CHANGED_TO_FIT_4P", "the target or benefit must not be changed afterwards to fit the 4P idea")
    if r.get("decision") not in (None, "") and r.get("decision") not in ("adopt_after_upstream_review", "reject", "separate_brand_or_portfolio_move", "owner_decision_required"):
        bad("UPWARD_REVIEW_RECORD_MISSING", "decision must be adopt_after_upstream_review, reject, separate_brand_or_portfolio_move or owner_decision_required")
    return faults


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    try:
        rec = json.load(open(argv[0], encoding="utf-8"))
    except (OSError, ValueError) as e:
        print(f"cannot read {argv[0]}: {e}")
        return 2
    faults = check(rec)
    mode = rec.get("mode", "linear") if isinstance(rec, dict) else "?"
    if faults:
        print("\n".join(faults))
        return 1
    print(f"OK mode={mode}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
