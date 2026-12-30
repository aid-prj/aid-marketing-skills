#!/usr/bin/env python3
"""Brand-agnostic mechanical visual quality gate.

Part of visual-template-and-brand-style-check v1.0.0. Standard library only (Python 3.9+).
Matches the CLI and JSON contract of delegation-and-release-quality-check (aid_dispatch_gate.py):
  python3 visual_gate.py MANIFEST --stage dispatch|show --registry REG --tokens TOK [--json]

Required visual manifest fields checked:
  - template_id          Must exist in template_registry.json and not be blocked/deprecated.
  - exemplars_compared   At show stage: nonempty set of registered approved exemplars + existing side-by-side sheet.
  - token_lint_pass      At show stage: true, backed by an existing JSON lint report with pass: true.
  - safe_zone_evidence   At show stage: desktop & mobile measured visible areas (not unmeasured),
                         crop overlay preview file(s) existing, all_important_content_inside_safe_zone: true,
                         and mobile_min_text_px_pass: true.
  - non_maker_review     At show stage: reviewer != maker, is_maker != true, verdict starts with PASS.

Exit codes: 0 PASS, 1 FAIL, 2 usage/unreadable input.
"""
import argparse
import hashlib
import json
import os
import re
import sys

VERSION = "1.0.0"


def _strip_comment(s):
    out, q = [], None
    for i, ch in enumerate(s):
        if q:
            out.append(ch)
            if ch == q:
                q = None
        elif ch in ("'", '"'):
            q = ch
            out.append(ch)
        elif ch == "#" and (i == 0 or s[i - 1] in " 	"):
            break
        else:
            out.append(ch)
    return "".join(out).rstrip()


def _parse_scalar(v):
    v = v.strip()
    if v in ("", "null", "Null", "NULL", "~"):
        return None
    if v in ("true", "True", "TRUE"):
        return True
    if v in ("false", "False", "FALSE"):
        return False
    if (v.startswith('"') and v.endswith('"')) or (v.startswith("'") and v.endswith("'")):
        return v[1:-1]
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        if not inner:
            return []
        return [_parse_scalar(p) for p in inner.split(",")]
    try:
        return int(v)
    except ValueError:
        pass
    try:
        return float(v)
    except ValueError:
        pass
    return v


def load_manifest(path):
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    stripped = raw.lstrip()
    if stripped.startswith("{"):
        return json.loads(raw)
    # Minimal indented YAML subset parser (dicts, lists, scalars)
    lines = []
    for line in raw.splitlines():
        clean = _strip_comment(line)
        if clean.strip():
            indent = len(clean) - len(clean.lstrip(" "))
            lines.append((indent, clean.strip()))

    def parse_block(idx, min_indent):
        if idx >= len(lines):
            return None, idx
        if lines[idx][1].startswith("- "):
            arr = []
            while idx < len(lines) and lines[idx][0] >= min_indent and lines[idx][1].startswith("- "):
                ind = lines[idx][0]
                item_str = lines[idx][1][2:].strip()
                idx += 1
                if ":" in item_str and not (item_str.startswith('"') or item_str.startswith("'")):
                    k, _, v = item_str.partition(":")
                    obj = {k.strip(): _parse_scalar(v)}
                    while idx < len(lines) and lines[idx][0] > ind:
                        sub_k, _, sub_v = lines[idx][1].partition(":")
                        if sub_v.strip():
                            obj[sub_k.strip()] = _parse_scalar(sub_v)
                            idx += 1
                        else:
                            sub_val, idx = parse_block(idx + 1, lines[idx][0] + 1)
                            obj[sub_k.strip()] = sub_val
                    arr.append(obj)
                else:
                    arr.append(_parse_scalar(item_str))
            return arr, idx
        obj = {}
        while idx < len(lines) and lines[idx][0] >= min_indent:
            ind, txt = lines[idx]
            if txt.startswith("- "):
                break
            k, _, v = txt.partition(":")
            k = k.strip()
            v = v.strip()
            idx += 1
            if v:
                obj[k] = _parse_scalar(v)
            else:
                if idx < len(lines) and lines[idx][0] > ind:
                    sub, idx = parse_block(idx, lines[idx][0])
                    obj[k] = sub
                else:
                    obj[k] = None
        return obj, idx

    data, _ = parse_block(0, 0)
    return data if isinstance(data, dict) else {}


def resolve_path(p, root):
    if not p:
        return None
    if os.path.isabs(p):
        return p
    return os.path.normpath(os.path.join(root, p))


def _image_record(path):
    """Fingerprint the file after basic container and truncation checks."""
    if not path or not os.path.isfile(path):
        return None
    try:
        with open(path, "rb") as stream:
            size = os.fstat(stream.fileno()).st_size
            head = stream.read(32)
            stream.seek(max(0, size - 12))
            tail = stream.read()
            if not _image_container(head, tail, size):
                return None
            stream.seek(0)
            digest = hashlib.sha256()
            for chunk in iter(lambda: stream.read(65536), b""):
                digest.update(chunk)
            return digest.digest()
    except OSError:
        return None


def _image_container(head, tail, size):
    return size > 32 and (
        head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR"
        and size > 57 and tail == b"\0\0\0\0IEND\xaeB\x60\x82"
        and all(int.from_bytes(head[i:i+4], "big") > 0 for i in (16, 20))
        or head.startswith(b"\xff\xd8\xff") and tail.endswith(b"\xff\xd9")
        or head.startswith((b"GIF87a", b"GIF89a")) and tail.endswith(b"\x00;")
        or head[:4] == b"RIFF" and head[8:12] == b"WEBP" and int.from_bytes(head[4:8], "little") + 8 == size
    )


def _recheck_lint(report, tokens, root, entry, registry_root, report_path, vg):
    """Replay the saved checks against the current source and current token set."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("token_lint", os.path.join(os.path.dirname(__file__), "token_lint.py"))
    lint = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(lint)
    results = report.get("results")
    if not isinstance(results, list) or not results:
        raise ValueError("No checked file in the token report.")
    template = resolve_path(entry.get("template_path"), registry_root)
    if not template or not os.path.isfile(template):
        raise ValueError("No source file for this registered template.")
    expected = template
    # template_render.py emits a sibling report for the populated HTML.
    suffix = "_token_lint.json"
    if report_path.endswith(suffix):
        stem = report_path[:-len(suffix)]
        render_report = stem + "_render_report.json"
        if os.path.isfile(render_report):
            with open(render_report, encoding="utf-8") as stream:
                rendered = json.load(stream)
            expected = stem + ".rendered.html"
            if (rendered.get("pass") is not True or rendered.get("template_id") != entry.get("template_id")
                    or not os.path.samefile(resolve_path(rendered["token_lint_report"], root), report_path)
                    or not os.path.samefile(resolve_path(rendered["rendered_html"], root), expected)
                    or not os.path.samefile(resolve_path(rendered["exemplar_comparison_sheet"], root),
                                            resolve_path(vg["exemplars_compared"]["comparison_sheet_path"], root))):
                raise ValueError("The rendering record does not match the selected template and comparison.")
            if "exemplars_used" in rendered:
                ids = vg["exemplars_compared"]["exemplar_ids"]
                claimed = {os.path.realpath(resolve_path(ex["path"], registry_root))
                           for ex in entry.get("exemplars", []) if ex.get("id") in ids}
                used = {os.path.realpath(resolve_path(p, root)) for p in rendered["exemplars_used"]}
                if claimed != used:
                    raise ValueError("The compared images differ from the render report.")
            for surface, path in rendered.get("safe_zone_crop_previews", {}).items():
                preview = vg["safe_zone_evidence"][surface]["crop_preview_path"]
                if not os.path.samefile(resolve_path(path, root), resolve_path(preview, root)):
                    raise ValueError("The preview differs from the render report.")
    expected_mode = entry.get("surface_mode", "standard")
    # Match template_render.py's automatic selection of independent logo tokens.
    if any(re.search(r"(?:^|[^a-z])(?:logo(?:type|mark)?|wordmark)(?:$|[^a-z])|ロゴ", str(value), re.I)
           for value in (entry.get("template_id"), entry.get("deliverable_type"), expected_mode)):
        expected_mode = "logo"
    matched = False
    for row in results:
        mode = row.get("surface_mode")
        if mode not in ("standard", "framework_sheet", "logo") or mode != expected_mode:
            raise ValueError("The report does not match the registered surface mode.")
        source = resolve_path(row.get("file"), root)
        if not source or not os.path.isfile(source) or row.get("pass") is not True:
            raise ValueError("No passing record for this source.")
        matched = matched or os.path.samefile(source, expected)
        live = lint.lint_file(source, tokens, mode=mode)
        if not live["pass"] or live["input_digest"] != row.get("input_digest"):
            raise ValueError("Recheck the current output and its design tokens.")
    if not matched:
        raise ValueError("The checked source does not match the registered template or its rendered output.")


def check_visual_manifest(manifest, stage, registry, tokens, root):
    failures = []
    warnings = []

    def fail(field, msg):
        failures.append({"field": field, "message": msg})

    def warn(field, msg):
        warnings.append({"field": field, "message": msg})

    # Support either top-level visual fields or nested under "visual_gate"
    vg = manifest.get("visual_gate") if isinstance(manifest.get("visual_gate"), dict) else manifest

    # 1. template_id (required at BOTH dispatch and show)
    tid = vg.get("template_id")
    templates = {t["template_id"]: t for t in registry.get("templates", [])}
    t_entry = None
    if not tid:
        fail("template_id", "Missing required field template_id. Freehand visuals without a registered template are refused.")
    elif tid not in templates:
        fail("template_id", f"template_id '{tid}' is not registered in template_registry.json.")
    else:
        t_entry = templates[tid]
        if t_entry.get("status") not in ("active", "registered", "deprecated", "blocked"):
            fail("template_id", "The template is not confirmed as active or registered.")
        if t_entry.get("status") in ("deprecated", "blocked"):
            fail("template_id", f"template_id '{tid}' has status '{t_entry.get('status')}' and cannot be used.")
        if t_entry.get("open_conflicts"):
            warn("template_id", f"template_id '{tid}' has open design conflicts requiring owner decision: {t_entry['open_conflicts']}")

    if stage == "dispatch":
        return {"pass": len(failures) == 0, "stage": stage, "failures": failures, "warnings": warnings}

    # --- SHOW STAGE CHECKS ---

    # 2. exemplars_compared
    ex = vg.get("exemplars_compared")
    selected = set()
    if not isinstance(ex, dict):
        fail("exemplars_compared", "Missing exemplars_compared block. Every visual must be compared side-by-side against approved exemplars.")
    else:
        ids = ex.get("exemplar_ids") or []
        sheet = resolve_path(ex.get("comparison_sheet_path"), root)
        if not isinstance(ids, list) or not ids:
            fail("exemplars_compared", "List the approved reference images actually compared. An empty comparison cannot pass.")
        approved = {e.get("id"): e for e in (t_entry or {}).get("exemplars", [])
                    if isinstance(e, dict) and e.get("status") in ("approved_reference", "approved_exemplar")}
        for key in ids if isinstance(ids, list) else []:
            record = approved.get(key) if isinstance(key, str) and key.strip() else None
            asset = resolve_path((record or {}).get("path"), registry.get("_base", root))
            fingerprint = _image_record(asset)
            if not fingerprint or fingerprint in selected:
                fail("exemplars_compared", "Each comparison must refer to a different approved reference image in this template.")
            else:
                selected.add(fingerprint)
        if sheet and os.path.isfile(sheet):
            comparison = _image_record(sheet)
            if not comparison or comparison in selected:
                fail("exemplars_compared", "Provide a comparison image distinct from the reference images.")
            selected.add(comparison)
        if not sheet or not os.path.isfile(sheet):
            fail("exemplars_compared", f"Side-by-side exemplar comparison sheet does not exist: {ex.get('comparison_sheet_path')}")

    # 3. token_lint_pass
    tl = vg.get("token_lint_pass")
    tl_report = vg.get("token_lint_report_path")
    if tl is not True:
        fail("token_lint_pass", "token_lint_pass is not true. Run token_lint.py against design_tokens.json and fix all violations.")
    if not tl_report:
        fail("token_lint_pass", "token_lint_report_path is missing; pass cannot be self-asserted without a JSON lint report.")
    else:
        rp = resolve_path(tl_report, root)
        if not os.path.isfile(rp):
            fail("token_lint_pass", f"Token lint report file not found: {tl_report}")
        else:
            try:
                with open(rp, "r", encoding="utf-8") as f:
                    rep = json.load(f)
                if rep.get("pass") is True:
                    _recheck_lint(rep, tokens, root, t_entry or {}, registry.get("_base", root), rp, vg)
                if rep.get("pass") is not True:
                    fail("token_lint_pass", f"Token lint report {tl_report} records pass=false.")
            except Exception as e:
                fail("token_lint_pass", f"Token lint report unreadable: {e}")

    # 4. safe_zone_evidence
    sz = vg.get("safe_zone_evidence")
    if not isinstance(sz, dict):
        fail("safe_zone_evidence", "Missing safe_zone_evidence block.")
    else:
        for surface in ("desktop", "mobile"):
            sdata = sz.get(surface)
            if not isinstance(sdata, dict):
                fail("safe_zone_evidence", f"Missing {surface} safe-zone measurement.")
                continue
            status = str(sdata.get("measurement_status") or "").lower()
            if status != "measured":
                fail("safe_zone_evidence", f"{surface} safe zone is '{status or 'missing'}' (not measured on live platform page).")
            vis = str(sdata.get("visible_area_px") or "")
            if not re.search(r"\d+\s*x\s*\d+", vis, re.IGNORECASE):
                fail("safe_zone_evidence", f"{surface} visible_area_px '{vis}' lacks width x height in pixels.")
            dims = re.fullmatch(r"\s*(\d+)\s*x\s*(\d+)\s*(?:px)?\s*", vis, re.I)
            if not dims or not all(n.strip("0") for n in dims.groups()):
                fail("safe_zone_evidence", f"{surface} needs positive measured screen dimensions.")
            ov = resolve_path(sdata.get("crop_preview_path"), root)
            if ov and os.path.isfile(ov):
                preview = _image_record(ov)
                if not preview or preview in selected:
                    fail("safe_zone_evidence", f"Provide a {surface} preview distinct from the comparison and references.")
            if not ov or not os.path.isfile(ov):
                fail("safe_zone_evidence", f"{surface} safe-zone crop preview image is missing: {sdata.get('crop_preview_path')}")
        if sz.get("all_important_content_inside_safe_zone") is not True:
            fail("safe_zone_evidence", "all_important_content_inside_safe_zone is not true; text or logo is clipped.")
        if sz.get("mobile_min_text_px_pass") is not True:
            fail("safe_zone_evidence", "mobile_min_text_px_pass is not true; text is too small at mobile display width.")

    # 5. non_maker_review
    nm = vg.get("non_maker_review")
    maker = str(manifest.get("maker") or (manifest.get("deliverable") or {}).get("maker") or vg.get("maker") or "").strip()
    if not isinstance(nm, dict):
        fail("non_maker_review", "Missing non_maker_review block. Self-scored visuals are refused.")
    else:
        reviewer = str(nm.get("reviewer") or "").strip()
        verdict = str(nm.get("verdict") or "").strip()
        if not maker:
            fail("non_maker_review", "Identify the maker so review independence can be checked.")
        if verdict.upper().startswith("PASS") and verdict.upper() != "PASS":
            fail("non_maker_review", "Record a final verdict separately from review notes.")
        if not reviewer:
            fail("non_maker_review", "non_maker_review.reviewer is missing.")
        if nm.get("is_maker") is True or (maker and reviewer and maker.lower() == reviewer.lower()):
            fail("non_maker_review", f"Reviewer '{reviewer}' is the maker. An independent reviewer must check the visual.")
        if not verdict.upper().startswith("PASS"):
            fail("non_maker_review", f"non_maker_review.verdict is '{verdict or 'missing'}', not PASS.")

    return {"pass": len(failures) == 0, "stage": stage, "failures": failures, "warnings": warnings}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Mechanical visual quality gate.")
    ap.add_argument("manifest", help="Path to YAML or JSON run manifest")
    ap.add_argument("--stage", choices=["dispatch", "show"], required=True)
    ap.add_argument("--registry", required=True, help="Path to template_registry.json")
    ap.add_argument("--tokens", required=True, help="Path to design_tokens.json")
    ap.add_argument("--root", help="Base directory for relative paths (default: manifest directory)")
    ap.add_argument("--json", action="store_true", help="Print JSON result")
    args = ap.parse_args(argv)

    for p, label in ((args.manifest, "manifest"), (args.registry, "registry"), (args.tokens, "tokens")):
        if not os.path.isfile(p):
            sys.stderr.write(f"ERROR: {label} not found: {p}\n")
            return 2

    manifest = load_manifest(args.manifest)
    with open(args.registry, "r", encoding="utf-8") as f:
        registry = json.load(f)
    with open(args.tokens, "r", encoding="utf-8") as f:
        tokens = json.load(f)

    root = args.root or os.path.dirname(os.path.abspath(args.manifest))
    registry["_base"] = os.path.dirname(os.path.abspath(args.registry))
    res = check_visual_manifest(manifest, args.stage, registry, tokens, root)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"[{'PASS' if res['pass'] else 'FAIL'}] {args.manifest} (stage={args.stage})")
        for f in res["failures"]:
            print(f"  FAIL [{f['field']}]: {f['message']}")
        for w in res["warnings"]:
            print(f"  WARN [{w['field']}]: {w['message']}")
    return 0 if res["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
