#!/usr/bin/env python3
"""Mechanical validator for X single posts, X long-form launch posts, and A/B social hook tests.

Enforces:
- X weighted character count <= 280 (URL = 23, CJK/wide/emoji = 2, ASCII = 1)
- Zero bare external URLs in main X post or first self-reply (when bare_links_allowed is False)
- Single-variable isolation, pre-registered metric lock, and small-sample cap (n < 30) for hook tests
- House hygiene: zero em/en dashes or horizontal bars
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

URL_RE = re.compile(r"https?://\S+")
HYGIENE_RE = re.compile(r"[\u2013\u2014\u2015]")


def x_weighted_length(text: str) -> int:
    urls = URL_RE.findall(text)
    stripped = URL_RE.sub("", text)
    weight = len(urls) * 23
    for ch in stripped:
        cp = ord(ch)
        if cp <= 0x10FF:
            weight += 1
        elif unicodedata.east_asian_width(ch) in ("W", "F") or cp >= 0x1F000:
            weight += 2
        else:
            weight += 1
    return weight


def validate_x_post(data: dict) -> list[str]:
    errors = []
    posts = data.get("posts", [])
    if not posts:
        errors.append("No posts supplied.")
        return errors
    bare_allowed = data.get("bare_links_allowed", True)
    for i, post in enumerate(posts, 1):
        text = post.get("text", "")
        if not text.strip():
            errors.append(f"Post {i}: empty text.")
            continue
        wlen = x_weighted_length(text)
        if wlen > 280:
            errors.append(f"Post {i}: weighted length {wlen} exceeds 280.")
        if HYGIENE_RE.search(text):
            errors.append(f"Post {i}: contains forbidden em/en dash or horizontal bar.")
        if not bare_allowed and URL_RE.search(text):
            errors.append(f"Post {i}: bare external URL forbidden in main post / first self-reply.")
        if post.get("requires_back_translation") and not str(post.get("back_translation_ja", "")).strip():
            errors.append(f"Post {i}: missing required Japanese back-translation.")
    return errors


def validate_hook_test(data: dict) -> list[str]:
    errors = []
    if not data.get("metric_locked_before_run", False):
        errors.append("Primary metric was not locked before the run (post-hoc HARKing refused).")
    if not str(data.get("primary_metric", "")).strip():
        errors.append("Missing primary_metric.")
    va = data.get("variant_a", {})
    vb = data.get("variant_b", {})
    for field in ("body", "visual", "cta", "platform"):
        if va.get(field) != vb.get(field):
            errors.append(f"Confounded test: '{field}' differs between variant_a and variant_b.")
    if va.get("hook", "").strip() == vb.get("hook", "").strip():
        errors.append("Hooks are identical; nothing is being tested.")
    for label, v in (("variant_a", va), ("variant_b", vb)):
        full = f"{v.get('hook', '')}\n{v.get('body', '')}".strip()
        if v.get("platform", "").lower() == "x" and x_weighted_length(full) > 280:
            errors.append(f"{label}: full X post exceeds 280 weighted characters.")
        if HYGIENE_RE.search(full):
            errors.append(f"{label}: contains forbidden em/en dash or horizontal bar.")
    verdict = str(data.get("verdict", "")).lower()
    if "proven" in verdict or "statistically significant" in verdict:
        ea = int(va.get("events", 0))
        eb = int(vb.get("events", 0))
        if ea < 30 or eb < 30:
            errors.append(f"Small-sample violation: verdict claims statistical proof with events A={ea}, B={eb} (< 30).")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("x-post", "hook-test"), required=True)
    ap.add_argument("path", type=Path)
    args = ap.parse_args()
    data = json.loads(args.path.read_text(encoding="utf-8"))
    errors = validate_x_post(data) if args.mode == "x-post" else validate_hook_test(data)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
