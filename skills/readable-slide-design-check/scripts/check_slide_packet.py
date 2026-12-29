#!/usr/bin/env python3
"""Mechanical validator for slide blueprints, readability checks, and visual copy budgets."""
import argparse
import json
import sys
from pathlib import Path

TOPIC_LABELS = {
    "overview", "market", "product", "numbers", "next steps", "summary", "agenda",
    "はじめに", "概要", "市場環境", "現状分析", "提案", "まとめ", "背景", "目次",
}


def hex_to_rgb(hex_color: str) -> tuple[float, float, float]:
    h = hex_color.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return lin(r), lin(g), lin(b)


def contrast_ratio(fg: str, bg: str) -> float:
    r1, g1, b1 = hex_to_rgb(fg)
    r2, g2, b2 = hex_to_rgb(bg)
    l1 = 0.2126 * r1 + 0.7152 * g1 + 0.0722 * b1
    l2 = 0.2126 * r2 + 0.7152 * g2 + 0.0722 * b2
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def validate_deck(data: dict) -> list[str]:
    errors = []
    if data.get("require_renders", False) and not data.get("rendered_images"):
        errors.append("HOLD: Rendered images required for Layer 3 visual QA.")
    slides = data.get("slides", [])
    if not slides:
        errors.append("HOLD: No inspectable slides supplied.")
        return errors
    mode = str(data.get("reading_mode", "projected")).lower()
    min_pt = 14.0 if mode == "projected" else 10.5
    for idx, s in enumerate(slides, 1):
        title = str(s.get("title", "")).strip()
        if not title or title.lower() in TOPIC_LABELS:
            errors.append(f"Slide {idx}: generic or missing topic-label title '{title}' (action title required).")
        body_pt = float(s.get("body_font_pt", min_pt))
        if body_pt < min_pt:
            errors.append(f"Slide {idx}: body font {body_pt}pt below {min_pt}pt floor for {mode} mode.")
        fg = s.get("fg_hex", "#111111")
        bg = s.get("bg_hex", "#FFFFFF")
        cr = contrast_ratio(fg, bg)
        if cr < 4.5:
            errors.append(f"Slide {idx}: WCAG 2.1 AA contrast failure ({fg} on {bg} = {cr:.2f}:1 < 4.5:1).")
        if s.get("has_clipping_or_overlap", False):
            errors.append(f"Slide {idx}: P0 clipping or box overlap defect.")
        subhead = str(s.get("subhead", "")).strip()
        if subhead and subhead == title:
            errors.append(f"Slide {idx}: Sweller redundancy violation (subhead duplicates headline).")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("path", type=Path)
    args = ap.parse_args()
    data = json.loads(args.path.read_text(encoding="utf-8"))
    errors = validate_deck(data)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
