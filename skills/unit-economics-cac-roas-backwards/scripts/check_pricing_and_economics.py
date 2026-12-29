#!/usr/bin/env python3
"""Mechanical validator for unit economics (CAC/ROAS), bundle pricing, and tiered lineups."""
import argparse
import json
import sys
from pathlib import Path


def validate_economics(data: dict) -> list[str]:
    errors = []
    gm = float(data.get("gross_margin", 0))
    if gm <= 0 or gm >= 1:
        errors.append(f"Invalid gross_margin {gm} (must be strictly between 0 and 1).")
        return errors
    be_roas = 1.0 / gm
    target_roas = float(data.get("target_roas", be_roas))
    if target_roas < be_roas - 1e-6:
        errors.append(f"Target ROAS {target_roas:.2f}x is below Break-Even ROAS {be_roas:.2f}x (money-losing).")
    ltv_gm = float(data.get("ltv_gross_margin", 0))
    max_cac = float(data.get("max_cac", 0))
    min_ratio = float(data.get("target_ltv_cac_ratio", 3.0))
    if ltv_gm > 0 and max_cac > 0 and (ltv_gm / max_cac) < min_ratio - 1e-6:
        errors.append(f"LTV:CAC ratio {ltv_gm/max_cac:.2f} below target floor {min_ratio:.2f}.")
    return errors


def validate_bundle(data: dict) -> list[str]:
    errors = []
    items = data.get("items", [])
    if not items:
        errors.append("No standalone items supplied.")
        return errors
    sum_price = 0.0
    sum_cost = 0.0
    for item in items:
        p = float(item.get("price", 0))
        c = float(item.get("variable_cost", -1))
        if c < 0:
            errors.append(f"Item '{item.get('name', '?')}': missing variable_cost.")
            continue
        if p - c <= 0:
            errors.append(f"Item '{item.get('name', '?')}': non-positive contribution margin ({p - c}).")
        sum_price += p
        sum_cost += c
    b_price = float(data.get("bundle_price", 0))
    if b_price >= sum_price:
        errors.append(f"Bundle surcharge violation: bundle_price {b_price} >= standalone sum {sum_price}.")
    if b_price - sum_cost <= 0:
        errors.append(f"Bundle has non-positive contribution margin ({b_price - sum_cost}).")
    return errors


def validate_tiered(data: dict) -> list[str]:
    errors = []
    tiers = data.get("tiers", [])
    if len(tiers) < 2:
        errors.append("Tiered lineup requires at least 2 tiers (Core + Flagship).")
        return errors
    prev_p = -1.0
    for i, t in enumerate(tiers, 1):
        p = float(t.get("price", 0))
        c = float(t.get("variable_cost", -1))
        if c < 0 or p - c <= 0:
            errors.append(f"Tier {i} ({t.get('name', '?')}): invalid cost or non-positive contribution margin.")
        if p <= prev_p:
            errors.append(f"Tier {i}: price {p} must be strictly higher than previous tier {prev_p}.")
        prev_p = p
        if i > 1 and not str(t.get("price_fence", "")).strip():
            errors.append(f"Tier {i} ({t.get('name', '?')}): missing enforceable Nagle price_fence.")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("economics", "bundle", "tiered"), required=True)
    ap.add_argument("path", type=Path)
    args = ap.parse_args()
    data = json.loads(args.path.read_text(encoding="utf-8"))
    if args.mode == "economics":
        errors = validate_economics(data)
    elif args.mode == "bundle":
        errors = validate_bundle(data)
    else:
        errors = validate_tiered(data)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
