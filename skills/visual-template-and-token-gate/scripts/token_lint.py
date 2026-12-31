#!/usr/bin/env python3
"""Brand-agnostic design-token linter for HTML and CSS visual templates and outputs.

Part of visual-template-and-token-gate v1.0.0. Standard library only (Python 3.9+).

Checks:
  1. Token import / CSS custom property discipline: visual rules must use var(--...)
     backed by the design_tokens.json file, never raw hard-coded hex/rgb/hsl colors
     or raw font-family stacks outside the generated :root token block.
  2. Palette conformity: every color value (even inside :root or inline styles) must
     belong to the approved token palette for the chosen surface mode
     ("standard", "framework_sheet" or "logo").
  3. Font conformity: every font-family declaration must only reference approved
     font families from design_tokens.json.
  4. Logo asset discipline: elements with class/id containing "logo" must render an
     <img> or <svg> asset rather than typed text pretending to be a logo.

Exit codes: 0 PASS, 1 FAIL, 2 usage error.
"""
import hashlib
import argparse
import json
import os
import re
import sys

HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FUNC_COLOR_RE = re.compile(r"\b(?:rgba?|hsla?|hwb|(?:ok)?l(?:ab|ch)|color)\s*\((?!\s*['\"])[^)]*\)", re.I)
COLOR_DECL_RE = re.compile(
    r"(?:^|[;{\s])(?:color|background|[\w-]+-color|fill|stroke)\s*:\s*([^;}{]+)", re.I
)
FONT_FAM_RE = re.compile(r"(?:^|[;{\s])(font-family|font)\s*:\s*([^;}{]+)", re.I)
CSS_VAR_RE = re.compile(r"var\(\s*--[\w-]+\s*\)", re.I)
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


def neutral_roles(background, mode):
    """Match the sheet templates' grayscale fallback on both light and dark surfaces."""
    dark = False
    if isinstance(background, str) and HEX_RE.fullmatch(background):
        rgb = bytes.fromhex(norm_hex(background)[1:7])
        dark = sum(w * (v / 255) ** 2.2 for w, v in zip((.2126, .7152, .0722), rgb)) < .18
    levels = dict(bg=255, ink=255 if dark else 0, accent=240 if dark else 34)
    if mode == "framework_sheet":
        levels.update(rule=148 if dark else 128, soft_fill=30 if dark else 245,
                      secondary_label=216 if dark else 80, accent_tint=46 if dark else 230)
    return {role: "#" + f"{v:02X}" * 3 for role, v in levels.items()}


def resolve_design(tokens, mode):
    """Resolve only this surface's inputs. Logo design never reads slide tokens."""
    design = (tokens.get("logo_design") or {}) if mode == "logo" else tokens
    pal = design.get("colors", {})
    colors = {**pal.get("core", {}), **pal.get("standard", {})}
    if mode == "framework_sheet":
        colors.update(pal.get("framework_sheet_structural", {}))
    reason = design.get("reason")
    if not isinstance(reason, str) or not reason.strip() or reason.lstrip().startswith("<"):
        reason = ""
    if not colors and not any(design.get(k) for k in ("typography", "type_scale", "spacing")):
        reason = reason or "No visual direction supplied. Use neutral grayscale and device defaults."
    colors = {**neutral_roles(colors.get("bg"), mode), **colors}
    return design, colors, reason.strip()


def allowed_colors_for_mode(tokens, mode):
    _, colors, _ = resolve_design(tokens, mode)
    return {norm_hex(v) for v in colors.values() if isinstance(v, str) and HEX_RE.fullmatch(v)}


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


def font_list(value):
    return [part.strip().strip('"').strip("'").lower() for part in value.split(",")]


def font_roles(design):
    """Extra faces the brand declares, such as one for its logo or tagline, keyed by CSS variable."""
    roles = {}
    for spec in design.get("typography", {}).values():
        if isinstance(spec, dict) and isinstance(spec.get("css_variable"), str) and isinstance(spec.get("stack"), str):
            roles[spec["css_variable"]] = font_list(spec["stack"])
    return roles


def lint_file(path, tokens, mode="standard"):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    violations = []
    design, colors, reason = resolve_design(tokens, mode)
    allowed_cols = allowed_colors_for_mode(tokens, mode)
    allowed_fams = allowed_fonts(design)
    roles = font_roles(design)
    if not reason:
        violations.append({
            "code": "MISSING_DESIGN_REASON",
            "message": "Explain each visual choice using the brand strategy, existing identity or user input.",
        })
    if any(not isinstance(v, str) or not HEX_RE.fullmatch(v) for v in colors.values()):
        violations.append({
            "code": "INVALID_COLOR_TOKEN",
            "message": "Fill each color role with an approved hex value for this run.",
        })
    for stack in re.findall(r"--font-primary\s*:\s*([^;}{]+)", text):
        for family in stack.split(","):
            name = family.strip().strip('"').strip("'").lower()
            if name not in allowed_fams or name.startswith("<"):
                violations.append({
                    "code": "UNAPPROVED_FONT_FAMILY",
                    "value": name,
                    "message": f"Primary font family not in approved {mode} tokens: {name}",
                })

    # Roles in the generated block must match the run, even through aliases.
    palette = {"--color-" + key.replace("_", "-"): value for key, value in colors.items()}
    for block in ROOT_BLOCK_RE.findall(text):
        for key, val in re.findall(r"(--[\w-]+)\s*:\s*([^;{}]+)", block):
            if key.startswith("--color-") and (
                    not HEX_RE.fullmatch(val.strip()) or not isinstance(palette.get(key), str)
                    or norm_hex(val.strip()) != norm_hex(palette[key])):
                violations.append({"code": "COLOR_ROLE_MISMATCH", "message": f"Confirm {key} against the selected surface tokens."})
    # A later declaration in another selector cannot validate an earlier override.
    declarations = {}
    for key, val in re.findall(r"(--[\w-]+)\s*:\s*([^;{}]+)", text):
        declarations.setdefault(key, []).append(val.strip())
    def check_binding(value, kind, trail):
        use = re.fullmatch(r"var\(\s*(--[\w-]+)\s*\)", value.strip())
        if not use:
            return False
        key = use[1]
        if key in trail:
            return False
        if kind == "font" and key == "--font-primary":
            return True  # Device default when no brand font is supplied.
        if kind == "font" and key in roles:
            return key in declarations and all(font_list(val) == roles[key] for val in declarations[key])
        if kind == "color" and key in palette:
            return all(isinstance(palette[key], str) and HEX_RE.fullmatch(val)
                       and norm_hex(val) == norm_hex(palette[key]) for val in declarations.get(key, []))
        return key in declarations and all(check_binding(val, kind, trail | {key}) for val in declarations[key])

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

    # Check CSS color functions and direct named colors, including inline styles.
    hardcoded_rgb = sorted(set(m.group(0) for m in FUNC_COLOR_RE.finditer(rules_only)))
    if hardcoded_rgb:
        violations.append({
            "code": "HARDCODED_FUNC_COLOR",
            "values": hardcoded_rgb,
            "message": "Hard-coded color function(s) outside :root: " + ", ".join(hardcoded_rgb),
        })
    css = re.sub(r"<script\b.*?</script>", "", rules_only, flags=re.S | re.I)
    css = re.sub(r"""style\s*=\s*(["'])(.*?)\1""", r"{\2}", css, flags=re.S | re.I)
    for kind, pattern in (("color", COLOR_DECL_RE), ("font", FONT_FAM_RE)):
        for item in pattern.finditer(css):
            value = item[item.lastindex]
            if kind == "font" and item[1].lower() == "font":
                value = re.sub(r"^.*?\b\d+(?:\.\d+)?(?:px|pt|em|rem|%)(?:/[^\s]+)?\s+", "", value)
            for ref in CSS_VAR_RE.findall(value):
                if not check_binding(ref, kind, set()):
                    violations.append({"code": "UNRESOLVED_TOKEN", "message": f"Resolve {ref} to the current {kind} role."})
    for border in re.findall(r"(?:^|[;{\s])(?:border(?:-(?:top|bottom|right|left))?|outline)\s*:\s*([^;}]+)", css, re.I):
        for ref in CSS_VAR_RE.findall(border):
            key = re.search(r"--[\w-]+", ref)[0]
            # Border width and style are legitimate non-color variables.
            if (not check_binding(ref, "color", set()) and not (
                    key in declarations and all(re.fullmatch(
                        r"0|(?:\d*\.)?\d+(?:px|rem|em|pt|vw|vh)|none|hidden|solid|dashed|dotted|double|groove|ridge|inset|outset|thin|medium|thick",
                        val, re.I) for val in declarations[key]))):
                violations.append({"code": "UNRESOLVED_TOKEN", "message": f"Check the border or outline token {ref}."})
        value = CSS_VAR_RE.sub("", border)
        words = re.findall(r"(?<![\w-])[a-z]+\b", value.lower())
        if any(word not in {"none","hidden","solid","dashed","dotted","double","groove","ridge","inset","outset",
                            "transparent","currentcolor","inherit","unset","initial","medium","thick","thin","important",
                            "auto","calc","rem","px","em","pt"} for word in words):
            violations.append({"code": "HARDCODED_COLOR", "message": "Resolve border and outline colors from the supplied tokens."})
    for match in COLOR_DECL_RE.finditer(css):
        value = re.sub(r"\s*!important\s*$", "", match[1].strip(), flags=re.I)
        if value.lower() in {"none", "inherit", "transparent", "currentcolor", "unset", "initial"}:
            continue
        if re.fullmatch(r"(?:var\(\s*--[\w-]+\s*,\s*)?[a-z]+\)?", value, re.I):
            violations.append({
                "code": "HARDCODED_COLOR", "values": [value],
                "message": f"Use a color token instead of {value}.",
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

    # Include font shorthand and ensure a literal family cannot hide in a fallback.
    for m in FONT_FAM_RE.finditer(css):
        raw = re.sub(r"\s*!important\s*$", "", m[2].strip(), flags=re.I)
        if raw.lower() in {"inherit", "unset", "initial"}:
            continue
        if m[1].lower() == "font":
            raw = re.sub(r"^.*?\b\d+(?:\.\d+)?(?:px|pt|em|rem|%)(?:/[^\s]+)?\s+", "", raw)
        if all(CSS_VAR_RE.fullmatch(part.strip()) for part in raw.split(",")):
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
        "input_digest": hashlib.sha256(json.dumps([text, tokens, mode], sort_keys=True).encode()).hexdigest(),
        "file": path,
        "surface_mode": mode,
        "reason": reason,
        "tokens_version": tokens.get("version", "unknown"),
        "pass": len(violations) == 0,
        "violation_count": len(violations),
        "violations": violations,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Lint HTML/CSS visuals against design_tokens.json.")
    ap.add_argument("files", nargs="+", help="HTML or CSS files to lint")
    ap.add_argument("--tokens", required=True, help="Path to design_tokens.json")
    ap.add_argument("--mode", choices=["standard", "framework_sheet", "logo"], default="standard")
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
