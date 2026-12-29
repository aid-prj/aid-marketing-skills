#!/usr/bin/env python3
"""Mechanical validator for 30-point reader scorecards and 10-persona binary CTA tests."""
import argparse
import json
import sys
from pathlib import Path


def validate_30pt(data: dict) -> list[str]:
    errors = []
    if not str(data.get("objective", "")).strip():
        errors.append("HOLD: Missing locked or inferred objective.")
    dims = data.get("dimensions", [])
    if len(dims) != 6:
        errors.append(f"Expected 6 dimensions, got {len(dims)}.")
        return errors
    total = 0
    fives = 0
    for i, d in enumerate(dims, 1):
        sc = int(d.get("score", 0))
        if sc < 1 or sc > 5:
            errors.append(f"Dimension {i}: score {sc} out of range 1..5.")
        total += sc
        if sc == 5:
            fives += 1
        if sc < 4:
            errors.append(f"Dimension {i} ({d.get('name', '')}): score {sc} below floor of 4/5.")
        if not str(d.get("evidence_quote", "")).strip():
            errors.append(f"Dimension {i}: missing verbatim evidence_quote (zero-inflation gate).")
    if total < 27:
        errors.append(f"Total score {total}/30 below passing floor of 27/30.")
    if data.get("require_three_fives", False) and fives < 3:
        errors.append(f"Only {fives} dimensions scored 5/5 (requires >= 3).")
    if int(data.get("fatal_dunk_vectors", 0)) > 0:
        errors.append("Unresolved Fatal Dunk Vectors present.")
    personas = data.get("personas", [])
    if len(personas) != 4:
        errors.append(f"Expected 4 personas, got {len(personas)}.")
    else:
        yes_n = sum(1 for p in personas if str(p.get("verdict", "")).strip() in ("試す", "YES", "Yes"))
        no_n = sum(1 for p in personas if str(p.get("verdict", "")).strip() in ("試さない", "NO", "No"))
        if yes_n < 3:
            errors.append(f"Persona Try floor missed: {yes_n}/4 (requires >= 3/4).")
        if no_n > 0:
            errors.append(f"Persona No-Try veto triggered: {no_n} persona(s) answered No.")
    return errors


def validate_cta_10(data: dict) -> list[str]:
    errors = []
    if not str(data.get("target_reader", "")).strip():
        errors.append("HOLD: Missing target_reader.")
    if not str(data.get("locked_cta", "")).strip():
        errors.append("HOLD: Missing locked_cta.")
    personas = data.get("personas", [])
    if len(personas) != 10:
        errors.append(f"Expected 10 personas, got {len(personas)}.")
        return errors
    valid_yes = 0
    for i, p in enumerate(personas, 1):
        v = str(p.get("verdict", "")).strip().upper()
        if v == "YES":
            if p.get("invitation_only", False):
                errors.append(f"Persona {i}: YES scored on invitation_only basis (refused).")
            elif not str(p.get("evidence_quote", "")).strip():
                errors.append(f"Persona {i}: YES missing quoted draft trigger.")
            else:
                valid_yes += 1
        elif v == "NO":
            if str(p.get("fogg_gap", "")).strip().upper() not in ("M", "A", "P", "MOTIVATION", "ABILITY", "PROMPT"):
                errors.append(f"Persona {i}: NO verdict must tag Fogg B=MAP friction (M, A, or P).")
        else:
            errors.append(f"Persona {i}: invalid binary verdict '{v}' (must be YES or NO).")
    if valid_yes < 9:
        errors.append(f"CTA Achievement Gate FAIL: {valid_yes}/10 valid YES (requires >= 9/10).")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("30pt", "cta-10"), required=True)
    ap.add_argument("path", type=Path)
    args = ap.parse_args()
    data = json.loads(args.path.read_text(encoding="utf-8"))
    errors = validate_30pt(data) if args.mode == "30pt" else validate_cta_10(data)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
