#!/usr/bin/env python3
"""Brand-agnostic design-token linter for HTML and CSS visual templates and outputs.

Part of visual-template-and-token-gate v1.0.0. Standard library only (Python 3.9+).

Checks:
  1. Token import / CSS custom property discipline: visual rules must use var(--...)
     backed by the design_tokens.json file, never raw hard-coded hex/rgb/hsl colors
     or raw font-family stacks outside the generated :root token block.
  2. Palette conformity: every color value (even inside :root or inline styles) must
     belong to the approved token palette for the chosen surface mode
     ("standard" or "framework_sheet").
  3. Font conformity: every font-family declaration must only reference approved
     font families from design_tokens.json.
  4. Logo asset discipline: elements with class/id containing "logo" must render an
     <img> or <svg> asset rather than typed text pretending to be a logo.

Exit codes: 0 PASS, 1 FAIL, 2 usage error.
"""
import argparse
import json
import os
import re
import sys

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
RGB_RE = re.compile(r"\b(?:rgba?|hsla?)\s*\([^)]*\)", re.IGNORECASE)
FONT_FAM_RE = re.compile(r"font-family\s*:\s*([^;}{]+)", re.IGNORECASE)
TOKEN_MARKER_RE = re.compile(r"data-design-tokens\s*=|var\(--[a-z0-9-]+\)", re.IGNORECASE)
ROOT_BLOCK_RE = re.compile(r":root\s*\{[^}]*\}", re.DOTALL | re.IGNORECASE)
LOGO_EL_RE = re.compile(
    r'<([a-z0-9]+)[^>]*\b(?:class|id)\s*=\s*[\x22\x27][^\x22\x27]*logo[^\x22\x27]*[\x22\x27][^>]*>(.*?)</\1>',
    re.IGNORECASE | re.DOTALL,
)


def norm_hex(h):
    h = h.upper()
    if len(h) == 4:
        return "#" + "".join(c * 2 for c in h[1:])
    return h


def load_tokens(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def allowed_colors_for_mode(tokens, mode):
    cols = set()
    pal = tokens.get("colors", {})
    for group in ("core", "standard"):
        for v in pal.get(group, {}).values():
            if isinstance(v, str) and v.startswith("#"):
                cols.add(norm_hex(v))
    if mode == "framework_sheet":
        for v in pal.get("framework_sheet_structural", {}).values():
            if isinstance(v, str) and v.startswith("#"):
                cols.add(norm_hex(v))
    return cols


def allowed_fonts(tokens):
    fams = set()
    typo = tokens.get("typography", {})
    for stack in typo.get("allowed_font_families", []):
        fams.add(stack.strip().strip('"').strip("'").lower())
    for k in ("primary_stack", "fallback_stack"):
        val = typo.get(k, "")
        if isinstance(val, str):
            for part in val.split(","):
                fams.add(part.strip().strip('"').strip("'").lower())
        elif isinstance(val, list):
            for part in val:
                fams.add(str(part).strip().strip('"').strip("'").lower())
    fams.discard("")
    return fams


def lint_file(path, tokens, mode="standard"):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    violations = []
    allowed_cols = allowed_colors_for_mode(tokens, mode)
    allowed_fams = allowed_fonts(tokens)

    has_token_usage = bool(TOKEN_MARKER_RE.search(text))
    if not has_token_usage:
        violations.append({
            "code": "NO_TOKEN_IMPORT",
            "message": "File does not import design tokens or use CSS custom properties var(--...).",
        })

    # Strip generated :root token block when checking for hard-coded values in rules
    rules_only = ROOT_BLOCK_RE.sub("", text)

    # Check hard-coded hex colors outside :root
    hardcoded_hex = sorted(set(norm_hex(m.group(0)) for m in HEX_RE.finditer(rules_only)))
    if hardcoded_hex:
        violations.append({
            "code": "HARDCODED_COLOR",
            "values": hardcoded_hex,
            "message": "Hard-coded hex color(s) found outside :root token block: " + ", ".join(hardcoded_hex),
        })

    # Check rgb/rgba/hsl outside :root
    hardcoded_rgb = sorted(set(m.group(0) for m in RGB_RE.finditer(rules_only)))
    if hardcoded_rgb:
        violations.append({
            "code": "HARDCODED_FUNC_COLOR",
            "values": hardcoded_rgb,
            "message": "Hard-coded rgb/rgba/hsl color(s) found outside :root: " + ", ".join(hardcoded_rgb),
        })

    # Check ALL hex colors anywhere in file against approved palette
    all_hex = sorted(set(norm_hex(m.group(0)) for m in HEX_RE.finditer(text)))
    off_palette = [c for c in all_hex if c not in allowed_cols]
    if off_palette:
        violations.append({
            "code": "OFF_PALETTE_COLOR",
            "values": off_palette,
            "message": f"Color(s) outside approved {mode} token palette: " + ", ".join(off_palette),
        })

    # Check font-family declarations outside :root
    for m in FONT_FAM_RE.finditer(rules_only):
        raw = m.group(1).strip()
        if raw.startswith("var(--"):
            continue
        violations.append({
            "code": "HARDCODED_FONT_FAMILY",
            "value": raw,
            "message": f"Hard-coded font-family outside :root token block: {raw}",
        })
        for part in raw.split(","):
            clean = part.strip().strip('"').strip("'").lower()
            if clean and clean not in allowed_fams:
                violations.append({
                    "code": "UNAPPROVED_FONT_FAMILY",
                    "value": clean,
                    "message": f"Font family not in approved tokens: {clean}",
                })

    # Check fake text-based logo
    for m in LOGO_EL_RE.finditer(text):
        inner = m.group(2)
        if "<img" not in inner.lower() and "<svg" not in inner.lower():
            violations.append({
                "code": "TEXT_LOGO_FORBIDDEN",
                "message": "Logo element uses typed text instead of an approved logo image/SVG asset from design tokens.",
            })

    return {
        "file": path,
        "surface_mode": mode,
        "tokens_version": tokens.get("version", "unknown"),
        "pass": len(violations) == 0,
        "violation_count": len(violations),
        "violations": violations,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint HTML/CSS visuals against design_tokens.json.")
    ap.add_argument("files", nargs="+", help="HTML or CSS files to lint")
    ap.add_argument("--tokens", required=True, help="Path to design_tokens.json")
    ap.add_argument("--mode", choices=["standard", "framework_sheet"], default="standard")
    ap.add_argument("--json", action="store_true", help="Print JSON output")
    ap.add_argument("--report", help="Write JSON report to this path")
    args = ap.parse_args(argv)

    if not os.path.isfile(args.tokens):
        sys.stderr.write(f"ERROR: tokens file not found: {args.tokens}\n")
        return 2

    tokens = load_tokens(args.tokens)
    results = []
    all_pass = True
    for fp in args.files:
        if not os.path.isfile(fp):
            sys.stderr.write(f"ERROR: file not found: {fp}\n")
            return 2
        res = lint_file(fp, tokens, mode=args.mode)
        results.append(res)
        if not res["pass"]:
            all_pass = False

    summary = {"pass": all_pass, "tokens": args.tokens, "results": results}
    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
    else:
        for r in results:
            status = "PASS" if r["pass"] else "FAIL"
            print(f"[{status}] {r['file']} ({r['violation_count']} violation(s))")
            for v in r["violations"]:
                print(f"  - [{v['code']}] {v['message']}")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
