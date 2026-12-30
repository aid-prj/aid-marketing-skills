#!/usr/bin/env python3
"""Neutralize bare project-name mentions in the public skills library (dry run by default).

Version 1.1.0 (2026-12-29).

  python3 scripts/neutralize_brand_mentions.py ROOT --report REPORT.md [--apply]
      [--skills a,b | --exclude-skills a,b] [--non-skill-files]

The project name is written here as B so this script does not itself contain it.
Only whole-word, case-sensitive B is touched. Lowercase repository names such as
aid-prj/... are left alone. Replacements are phrase-level and ordered, so each phrase
gets neutral wording that keeps the sentence's meaning:

  [B]                      -> [Local]          (evidence label: a local design choice)
  B-Marketer               -> the front door skill
  B Project                -> the library maintainers
  B's                      -> the library's
  B Design Specification   -> Design Specification
  B visual hierarchy       -> the current brand’s visual hierarchy
  B design tokens          -> design tokens
  B palette                -> palette derived for this brand
  B N-framework            -> N-framework
  B template               -> slide template
  B Skills Map             -> Skills Map
  Credit: B / Signed: B    -> Credit: Library maintainers / Signed: Library maintainers
  Japanese credit labels   -> the same neutral credit in Japanese
  B-original / B original  -> library original
  B-38, B-39               -> draft 38, draft 39 (held worked examples)
  B-internal/-owned/...    -> internal / library-owned / ...
  an B                     -> a library
  remaining B              -> the library

Without --apply nothing is written except the report, which lists every changed line.
Skill steps are not meant to change, but text a skill tells the agent to print (for
example a credit line) does change, so every batch needs a human look.
"""
import argparse
import difflib
import os
import re
import sys

VERSION = "1.1.0"
B = "A" + "ID"
BRAND = re.compile(r"\b" + B + r"\b")
RULES = [
    (r"\[" + B + r"\]", "[Local]"),
    (r"\b" + B + r"-Marketer\b", "the front door skill"),
    (r"\b" + B + r" Project\b", "the library maintainers"),
    (r"\b" + B + r"'s palette\b", "palette derived for this brand"),
    (r"\b" + B + r"'s\b", "the library's"),
    (r"\b" + B + r" Design Specification\b", "Design Specification"),
    (r"\b" + B + r" visual hierarchy\b", "the current brand’s visual hierarchy"),
    (r"\b" + B + r" design tokens\b", "design tokens"),
    (r"\b" + B + r" palette\b", "palette derived for this brand"),
    (r"\b" + B + r" (\d+)-framework\b", r"\1-framework"),
    (r"\b" + B + r" template\b", "slide template"),
    (r"\b" + B + r" Skills Map\b", "Skills Map"),
    (r"Credit: " + B + r"\b", "Credit: Library maintainers"),
    (r"Signed: " + B + r"\b", "Signed: Library maintainers"),
    (r"出典：" + B + r"\b", "出典：ライブラリ管理者"),
    (r"作成：" + B + r"\b", "作成：ライブラリ管理者"),
    (r"提供：" + B + r"\b", "提供：ライブラリ管理者"),
    (r"\b" + B + r"[- ][Oo]riginal\b", "library original"),
    (r"\b" + B + r"-ORIGINAL\b", "LIBRARY ORIGINAL"),
    (r"\b" + B + r"-(\d+)\b", r"draft \1"),
    (r"\b" + B + r"-internal\b", "internal"),
    (r"\b" + B + r"-owned\b", "library-owned"),
    (r"\b" + B + r"-tagged\b", "library-tagged"),
    (r"\b" + B + r"-added\b", "library-added"),
    (r"\ban " + B + r"\b", "a library"),
    (r"\b" + B + r"\b", "the library"),
]
RULES = [(re.compile(a), b) for a, b in RULES]
TEXT_EXT = (".md", ".html", ".yml", ".yaml", ".py", ".json", ".txt")
TEXT_NAMES = {"LICENSE", "NOTICE"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv"}
# Files that record history or map old names; changing them rewrites the record.
SKIP_FILES = {"LEGACY_ID_MAP.csv"}
# The root LICENSE names the copyright holder and is never rewritten.


def neutralize(text):
    counts = {}
    for i, (rx, rep) in enumerate(RULES):
        text, n = rx.subn(rep, text)
        if n:
            counts[i] = n
    return text, counts


def iter_files(root):
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            p = os.path.join(dp, f)
            rp = os.path.relpath(p, root).replace(os.sep, "/")
            if rp == "LICENSE" or rp in SKIP_FILES or not (f.endswith(TEXT_EXT) or f in TEXT_NAMES):
                continue
            yield p, rp


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--report", required=True)
    ap.add_argument("--skills", help="comma-separated skill folders: only these skill folders")
    ap.add_argument("--exclude-skills", default="", help="comma-separated skill folders to leave untouched")
    ap.add_argument("--non-skill-files", action="store_true", help="process only files outside skills/")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--max-diff-lines", type=int, default=20000)
    a = ap.parse_args()
    from skill_catalog import compatibility_names
    aliases = compatibility_names(a.root)
    only = {aliases.get(x, x) for x in a.skills.split(",")} if a.skills else None
    excl = {aliases.get(x, x) for x in a.exclude_skills.split(",") if x}
    changed, rule_tot, diff_lines = [], {}, []
    before_total = after_total = 0
    for p, rp in sorted(iter_files(a.root), key=lambda x: x[1]):
        parts = rp.split("/")
        in_skills = parts[0] == "skills" and len(parts) >= 2
        if parts[0] in ("skills", "evals") and len(parts) >= 2 and parts[1] in aliases:
            continue
        if a.non_skill_files:
            if in_skills:
                continue
        elif not in_skills:
            continue
        if in_skills and ((only is not None and parts[1] not in only) or parts[1] in excl):
            continue
        try:
            text = open(p, encoding="utf-8").read()
        except UnicodeDecodeError:
            continue
        b = len(BRAND.findall(text))
        if not b:
            continue
        new, counts = neutralize(text)
        af = len(BRAND.findall(new))
        before_total += b
        after_total += af
        for k, v in counts.items():
            rule_tot[k] = rule_tot.get(k, 0) + v
        changed.append((rp, b, af))
        diff_lines.extend(difflib.unified_diff(text.splitlines(), new.splitlines(), "a/" + rp, "b/" + rp, lineterm="", n=0))
        if a.apply:
            open(p, "w", encoding="utf-8").write(new)
    out = ["# Brand-mention neutralization " + ("(APPLIED)" if a.apply else "(dry run)"), "",
           f"Files changed: {len(changed)}. Whole-word project-name mentions before: {before_total}. After: {after_total}.", "",
           "## Replacements by rule", "", "| Rule | Replacement | Count |", "|---|---|---|"]
    for i, (rx, rep) in enumerate(RULES):
        if i in rule_tot:
            out.append(f"| {rx.pattern.replace(B, "B")} | {rep} | {rule_tot[i]} |")
    out += ["", "## Files", "", "| File | Before | After |", "|---|---|---|"]
    out += [f"| {rp} | {b} | {af} |" for rp, b, af in changed]
    out += ["", "## Diff", "", "~~~diff"]
    out += diff_lines[: a.max_diff_lines]
    if len(diff_lines) > a.max_diff_lines:
        out.append(f"... {len(diff_lines) - a.max_diff_lines} more diff lines not shown")
    out.append("~~~")
    open(a.report, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(f"files={len(changed)} before={before_total} after={after_total} report={a.report}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
