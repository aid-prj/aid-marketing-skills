#!/usr/bin/env python3
"""Mechanical validator for Note articles, Threads organic posts, and plain-language translations."""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

URL_RE = re.compile(r"https?://\S+")
HASHTAG_RE = re.compile(r"(?:^|\s)#[^\s#]+")
HYGIENE_RE = re.compile(r"[\u2013\u2014\u2015]")
GENERIC_H2 = {"はじめに", "まとめ", "おわりに", "概要", "introduction", "conclusion", "summary"}
CODE_JARGON = re.compile(r"(?i)\b(idempotent|orthogonal|tail-latency|schema drift|kubernetes|microservice|polymorphic)\b")


def validate_note(data: dict) -> list[str]:
    errors = []
    title = str(data.get("title", "")).strip()
    if not title:
        errors.append("Missing Note article title.")
    elif len(title) > 40:
        errors.append(f"Note title length {len(title)} exceeds 40 Japanese characters.")
    if HYGIENE_RE.search(title):
        errors.append("Note title contains forbidden em/en dash or horizontal bar.")
    for idx, h2 in enumerate(data.get("h2_headings", []), 1):
        if str(h2).strip().lower() in GENERIC_H2:
            errors.append(f"H2 #{idx} '{h2}' is a generic label (takeaway heading required).")
    if not data.get("has_friction_seed", True):
        errors.append("HOLD: Missing Friction Seed / approved brief.")
    return errors


def validate_threads(data: dict) -> list[str]:
    errors = []
    text = str(data.get("text", "")).strip()
    if not text:
        errors.append("Empty Threads post.")
        return errors
    if len(text) > 500:
        errors.append(f"Threads post length {len(text)} exceeds 500 characters.")
    if HYGIENE_RE.search(text):
        errors.append("Threads post contains forbidden em/en dash or horizontal bar.")
    tags = data.get("topic_tags", [])
    hashtags = HASHTAG_RE.findall(text)
    if len(tags) > 1 or len(hashtags) > 1:
        errors.append(f"Topic tag/hashtag count exceeds 1 (tags={len(tags)}, hashtags={len(hashtags)}).")
    if not data.get("allow_opener_url", False) and URL_RE.search(text):
        errors.append("Bare external URL forbidden in Threads opener.")
    x_source = str(data.get("x_source_text", "")).strip()
    if x_source:
        sim = difflib.SequenceMatcher(None, x_source, text).ratio()
        if sim >= 0.85:
            errors.append(f"Verbatim X cross-post refused (similarity {sim:.2f} >= 0.85).")
    return errors


def validate_plain(data: dict) -> list[str]:
    errors = []
    for key in ("conclusion", "why", "next_action", "team_brief"):
        val = str(data.get(key, "")).strip()
        if not val:
            errors.append(f"Missing required plain-language block: {key}.")
        elif CODE_JARGON.search(val):
            errors.append(f"Untranslated technical jargon found in '{key}'.")
    if data.get("source_had_caveat", False) and not data.get("caveat_preserved", False):
        errors.append("Material caveat from source analysis was dropped.")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("note-article", "threads", "plain-language"), required=True)
    ap.add_argument("path", type=Path)
    args = ap.parse_args()
    data = json.loads(args.path.read_text(encoding="utf-8"))
    if args.mode == "note-article":
        errors = validate_note(data)
    elif args.mode == "threads":
        errors = validate_threads(data)
    else:
        errors = validate_plain(data)
    if errors:
        for e in errors:
            print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
