#!/usr/bin/env python3
"""Unified dispatch quality gate (dispatch-quality-gate v2.0.3).

Checks one run manifest (aid-run-manifest.yaml) at two points:
  --stage dispatch   before a delegation brief is sent to a worker
  --stage show       before a deliverable is shown to the owner or published

Also unifies:
  - One-off visual receipt verification (--receipt <ONEOFF_VISUAL_RECEIPT.md> or
    manifest field one_off_visual_receipt)
  - Visual design gate plug-in interface (manifest section visual_design and
    optional --visual-gate-script <path>)
  - Append-only failure logging (--failure-log <path>) and step-miss summary
    (--summarize-failures <path>)

Exit 0: PASS. Exit 1: FAIL (lists every missing or invalid item in plain language).
Exit 2: usage or unreadable file error.
Standard library only (Python 3.8+).
"""

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

VERSION = "2.5.9"
JST = dt.timezone(dt.timedelta(hours=9))
HEX64_RE = re.compile(r"^[0-9a-fA-F]{64}$")

# ---------------------------------------------------------------- minimal YAML

class YamlError(Exception):
    pass


def _strip_comment(s):
    q = None
    for i, ch in enumerate(s):
        if q:
            if ch == q and (i == 0 or s[i - 1] != "\\"):
                q = None
        elif ch in ("'", '"'):
            q = ch
        elif ch == "#" and (i == 0 or s[i - 1].isspace()):
            return s[:i].rstrip()
    return s.rstrip()


def _split_flow(s):
    out, buf, depth, q = [], [], 0, None
    for i, ch in enumerate(s):
        if q:
            buf.append(ch)
            if ch == q and (i == 0 or s[i - 1] != "\\"):
                q = None
        elif ch in ("'", '"'):
            q = ch
            buf.append(ch)
        elif ch in "[{":
            depth += 1
            buf.append(ch)
        elif ch in "]}":
            depth -= 1
            buf.append(ch)
        elif ch == "," and depth == 0:
            out.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        out.append(tail)
    return out


def _scalar(v):
    v = v.strip()
    if not v or v in ("null", "Null", "NULL", "~"):
        return None
    if v in ("true", "True", "TRUE"):
        return True
    if v in ("false", "False", "FALSE"):
        return False
    if len(v) >= 2 and v[0] == v[-1] and v[0] in ("'", '"'):
        return v[1:-1]
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [] if not inner else [_scalar(x) for x in _split_flow(inner)]
    if v.startswith("{") and v.endswith("}"):
        inner = v[1:-1].strip()
        if not inner:
            return {}
        d = {}
        for part in _split_flow(inner):
            k, val = _key_split(part)
            d[k] = _scalar(val)
        return d
    if re.fullmatch(r"-?\d+", v):
        return int(v)
    if re.fullmatch(r"-?\d+\.\d+", v):
        return float(v)
    return v


def _key_split(s):
    q = None
    for i, ch in enumerate(s):
        if q:
            if ch == q and (i == 0 or s[i - 1] != "\\"):
                q = None
        elif ch in ("'", '"'):
            q = ch
        elif ch == ":" and (i + 1 == len(s) or s[i + 1].isspace()):
            return s[:i].strip().strip("'\""), s[i + 1:].strip()
    raise YamlError("expected 'key: value', got: %r" % s)


def parse_yaml(text):
    raw = []
    for lineno, line in enumerate(text.splitlines(), 1):
        clean = _strip_comment(line)
        if not clean.strip():
            continue
        indent = len(line) - len(line.lstrip(" "))
        if "\t" in line[:indent]:
            raise YamlError("line %d: tabs are not allowed for indentation" % lineno)
        raw.append((indent, clean.strip(), lineno))
    if not raw:
        return {}
    val, idx = _parse_block(raw, 0, raw[0][0])
    if idx != len(raw):
        raise YamlError("line %d: unexpected indentation" % raw[idx][2])
    return val


def _parse_block(lines, i, indent):
    if lines[i][1].startswith("- ") or lines[i][1] == "-":
        return _parse_list(lines, i, indent)
    return _parse_map(lines, i, indent)


def _parse_list(lines, i, indent):
    out = []
    while i < len(lines) and lines[i][0] == indent and (lines[i][1].startswith("- ") or lines[i][1] == "-"):
        body = lines[i][1][2:].strip() if lines[i][1].startswith("- ") else ""
        i += 1
        if not body:
            if i < len(lines) and lines[i][0] > indent:
                item, i = _parse_block(lines, i, lines[i][0])
            else:
                item = None
            out.append(item)
            continue
        if (body[0] not in "[{'\"" and ":" in body
                and (body.endswith(":") or ": " in body)):
            k, v = _key_split(body)
            d = {}
            if v:
                d[k] = _scalar(v)
            elif i < len(lines) and lines[i][0] > indent + 2:
                d[k], i = _parse_block(lines, i, lines[i][0])
            else:
                d[k] = None
            if i < len(lines) and lines[i][0] > indent:
                extra, i = _parse_map(lines, i, lines[i][0])
                d.update(extra)
            out.append(d)
        else:
            out.append(_scalar(body))
    return out, i


def _parse_map(lines, i, indent):
    out = {}
    while i < len(lines) and lines[i][0] == indent and not (lines[i][1].startswith("- ") or lines[i][1] == "-"):
        k, v = _key_split(lines[i][1])
        i += 1
        if v:
            out[k] = _scalar(v)
        elif i < len(lines) and lines[i][0] > indent:
            out[k], i = _parse_block(lines, i, lines[i][0])
        else:
            out[k] = None
    return out, i

# ---------------------------------------------------------------- timestamps

TS_RE = re.compile(
    r"^(\d{4}-\d{2}-\d{2})(?:[ T](\d{2}:\d{2})(?::(\d{2}))?)?"
    r"(?:\s*(Z|UTC|JST|[+-]\d{2}:?\d{2}))?$"
)


def parse_ts(value):
    """Return (aware datetime, has_time) or None."""
    if value is None:
        return None
    s = str(value).strip().strip('"').strip("'")
    m = TS_RE.match(s)
    if not m:
        return None
    d_part, t_part, sec_part, tz_part = m.groups()
    y, mo, d = (int(x) for x in d_part.split("-"))
    has_time = t_part is not None
    hh, mm = (int(x) for x in t_part.split(":")) if has_time else (0, 0)
    ss = int(sec_part) if sec_part else 0
    try:
        dt.datetime(y, mo, d, hh, mm, ss)
    except ValueError:
        return None
    if not tz_part or tz_part == "JST":
        tz = JST
    elif tz_part in ("Z", "UTC"):
        tz = dt.timezone.utc
    else:
        sign = 1 if tz_part[0] == "+" else -1
        digits = tz_part[1:].replace(":", "")
        if int(digits[:2]) >= 24 or int(digits[2:]) >= 60:
            return None
        tz = dt.timezone(dt.timedelta(hours=sign * int(digits[:2]), minutes=sign * int(digits[2:])))
    return dt.datetime(y, mo, d, hh, mm, ss, tzinfo=tz), has_time


def mtime_of(path):
    return dt.datetime.fromtimestamp(os.path.getmtime(path), tz=JST)


def strictly_before(a, b):
    """True when timestamp a is provably earlier than timestamp b."""
    dt_a, ta = a
    dt_b, tb = b
    if ta and tb:
        return dt_a < dt_b
    return dt_a.astimezone(JST).date() < dt_b.astimezone(JST).date()

# ---------------------------------------------------------------- schema rules

TYPES = {
    "profile_visual": {"visual_or_profile": True, "creative": True, "visual": True},
    "visual_identity": {"visual_or_profile": True, "creative": True, "visual": True},
    "visual": {"visual_or_profile": True, "creative": True, "visual": True},
    "carousel": {"visual_or_profile": True, "creative": True, "visual": True},
    "profile_text": {"visual_or_profile": True, "creative": True, "visual": False},
    "social_post": {"visual_or_profile": False, "creative": True, "visual": False},
    "article": {"visual_or_profile": False, "creative": True, "visual": False},
    "brief": {"visual_or_profile": False, "creative": False, "visual": False},
    "internal_research": {"visual_or_profile": False, "creative": False, "visual": False},
    "skill_change": {"visual_or_profile": False, "creative": False, "visual": False},
}

NA_ALLOWED = {
    "foundation": {
        "not_reader_facing": {"internal_research", "skill_change"},
    },
    "stac_objective": {
        "not_a_creative_output": {"internal_research", "skill_change"},
    },
    "scoring_criteria": {
        "not_a_creative_output": {"internal_research", "skill_change"},
        "criteria_inside_stac_record": set(TYPES),
    },
    "research": {
        "research_is_the_deliverable": {"internal_research"},
    },
    "reuse_freshness": {
        "nothing_from_the_past_reused": set(TYPES),
    },
    "reviewer": {
        "not_shown_to_owner_or_public": set(TYPES),
    },
    "live_surface": {
        "not_a_visual_or_profile_item": {t for t, v in TYPES.items() if not v["visual_or_profile"]},
        "internal_only_not_for_a_platform": {"visual", "carousel"},
    },
    "visual_design": {
        "not_a_visual_deliverable": {t for t, v in TYPES.items() if not v["visual"]},
    },
    "score_ledger": {
        "brief_not_scored": {"brief"},
        "internal_research_not_scored": {"internal_research"},
        "skill_change_not_scored": {"skill_change"},
    },
}

FIELD_LABEL = {
    "deliverable": "deliverable type and public-facing flag",
    "foundation": "foundation-order-gate result",
    "stac_objective": "locked STAC objective",
    "scoring_criteria": "scoring criteria",
    "research": "research step",
    "skills_loaded": "skills loaded with versions and sha256",
    "reuse_freshness": "reuse-freshness check",
    "reviewer": "non-maker reviewer and review file",
    "live_surface": "live-surface verification",
    "visual_design": "visual design standard check",
    "one_off_visual_receipt": "one-off visual receipt",
    "score_ledger": "score ledger row",
    "drafts": "draft files",
    "owner_questions": "questions planned for the owner",
    "output_type": "registered output-type template and exemplar",
    "objective_cascade": "objective cascade and parent links",
    "marketing_brief": "marketing brief with its required sections",
    "SKILLS_USED": "skills that shaped the content brief",
    "seo_lock": "SEO lock for a Japanese Note article",
    "title_gate": "title gate for a Japanese Note article",
    "fix_record": "fix record objective and missed stage",
    "visual_identity": "visual-identity option-generation packet",
    "perception_flow_packet": "Perception Flow Model show packet",
}

FIELD_TO_SKILL = {
    "foundation": "foundation-order-gate",
    "stac_objective": "stac-objective-setting",
    "scoring_criteria": "stac-objective-setting",
    "research": "research-skills-before-iterating-output",
    "skills_loaded": "pre-flight-skill-discovery / delegation-contract-enforcer",
    "reuse_freshness": "reuse-freshness-gate",
    "reviewer": "generated-asset-acceptance-check / publishing-qa",
    "live_surface": "generated-asset-acceptance-check / visual-copy-conciseness",
    "visual_design": "brand-visual-lock-and-series-consistency",
    "one_off_visual_receipt": "dispatch-quality-gate",
    "score_ledger": "output-score-ledger",
    "drafts": "dispatch-quality-gate",
    "objective_cascade": "dispatch-quality-gate / stac-objective-setting",
    "fix_record": "root-cause-before-action / feedback-to-system-loop",
    "visual_identity": "visual-identity-option-generation",
    "perception_flow_packet": "perception-flow",
    "owner_questions": "delegation-contract-enforcer",
    "output_type": "output-type-onboarding",
    "deliverable": "front-door-triage",
}

LAYERS = [
    ("strategy", "Strategy"),
    ("canonical_quadrant", "Canonical Quadrant"),
    ("brand_holotype", "Brand Holotype Model"),
    ("perception_flow", "Perception Flow Model"),
]

VERSION_RE = re.compile(r"^v?(\d+\.\d+\.\d+)$")
PLACEHOLDER_RE = re.compile(
    r"^\s*(|<.*>|none|n/?a|tbd|missing|not run|not supplied|-|none recorded)\s*$",
    re.IGNORECASE,
)


def norm_version(v):
    if v is None:
        return None
    m = VERSION_RE.match(str(v).strip().strip('"'))
    return m.group(1) if m else None


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    with open(path, "rb") as f:
        return sha256_bytes(f.read())


def skill_version_from_text(text):
    m = re.search(r'^version:\s*["\']?v?(\d+\.\d+\.\d+)', text, re.M)
    if m:
        return m.group(1)
    m = re.search(r"Skill version:\s*\**v?(\d+\.\d+\.\d+)", text)
    if m:
        return m.group(1)
    head = "\n".join(text.splitlines()[:20])
    m = re.search(r"^\s*[-*]?\s*\**Version:?\**\s*[:：]?\s*\**v?(\d+\.\d+\.\d+)", head, re.M)
    if m:
        return m.group(1)
    m = re.search(r"^#\s.*\bv(\d+\.\d+\.\d+)", head, re.M)
    return m.group(1) if m else None


def _explicit_lock_parser():
    import importlib.util
    source = Path(__file__).resolve().parent / "aid_lock_status.py"
    spec = importlib.util.spec_from_file_location("aid_lock_status", source)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def lock_status_from_text(text):
    """Read the lock status stated in a foundation record. Returns locked / partial / unlocked / unknown."""
    state, detail = _explicit_lock_parser().parse_lock_status(text)
    if state == "LOCKED":
        return "locked", detail
    if state == "PARTIAL LOCK":
        return "partial", detail
    if state == "UNKNOWN":
        return "unknown", detail
    return "unlocked", detail


def required_skills_for(dtype, manifest):
    """Return the required skill slugs for a deliverable type."""
    reqs = []
    if not is_na(manifest.get("foundation")):
        reqs.append("foundation-order-gate")
    if not is_na(manifest.get("stac_objective")):
        reqs.append("stac-objective-setting")
    if dtype == "brief":
        reqs.extend(["pre-flight-skill-discovery", "delegation-contract-enforcer"])
    info = TYPES.get(dtype) or {}
    if info.get("creative") and not is_na(manifest.get("research")):
        reqs.append("research-skills-before-iterating-output")
    if info.get("visual"):
        reqs.extend([
            "generated-asset-acceptance-check",
            "brand-visual-lock-and-series-consistency",
        ])
    if dtype == "carousel":
        reqs.append("carousel-and-diagram-sequence-brief")
    if dtype == "visual_identity":
        reqs.append("visual-identity-option-generation")
    seen, out = set(), []
    for r in reqs:
        if r not in seen:
            seen.add(r)
            out.append(r)
    return out


# ---------------------------------------------------------------- one-off visual receipt sub-check

RECEIPT_NAME = "ONEOFF_VISUAL_RECEIPT.md"
RECEIPT_SECTION_ALIASES = {
    "foundation": ("foundation order record", "foundation-order-gate", "foundation gate"),
    "research": ("research record", "research-skills-before-iterating-output", "pre-design research"),
    "final": ("non-maker final check", "non-maker visual check", "generated-asset-acceptance-check", "final check"),
    "visible": ("live visible-area measurement", "live visible area measurement", "visible-area measurement", "visible area measurement"),
    "render": ("live-render verification", "live render verification", "live page verification"),
}
RECEIPT_UNLOCKED_RE = re.compile(
    r"\b(PARTIAL\s+LOCK|UNLOCKED|NOT\s+LOCKED|HOLD\s*:|DRAFT|PROVISIONAL|PENDING|UNFILLED|STALE)\b",
    re.IGNORECASE,
)
RECEIPT_LOCKED_RE = re.compile(r"\bLOCKED\b", re.IGNORECASE)


def _r_parse_dt(value):
    if not value:
        return None
    s = value.strip()
    m = re.search(r"(\d{4}-\d{2}-\d{2})(?:[T ](\d{2}:\d{2})(?::(\d{2}))?)?", s)
    if not m:
        return None
    d, hm, sec = m.group(1), m.group(2), m.group(3)
    iso = f"{d}T{hm}:{sec or '00'}" if hm else f"{d}T00:00:00"
    try:
        return dt.datetime.fromisoformat(iso)
    except ValueError:
        return None


def _r_split_sections(text):
    sections = {"_head": []}
    cur = "_head"
    for line in text.splitlines():
        m = re.match(r"^\s*#{1,4}\s+(.+?)\s*$", line)
        if m:
            heading = re.sub(r"^\d+[\.)]\s*", "", m.group(1)).strip().lower()
            cur = f"_other:{heading}"
            for key, aliases in RECEIPT_SECTION_ALIASES.items():
                if any(a in heading for a in aliases):
                    cur = key
                    break
            sections.setdefault(cur, [])
        else:
            sections.setdefault(cur, []).append(line)
    return {k: "\n".join(v) for k, v in sections.items()}


def _r_field(text, *names):
    for name in names:
        pat = rf"^\s*(?:[-*]\s*)?(?:\*\*)?{re.escape(name)}(?:\*\*)?\s*[:：]\s*(.+?)\s*$"
        m = re.search(pat, text, re.IGNORECASE | re.MULTILINE)
        if m:
            val = m.group(1).strip().strip(chr(96)).strip("*").strip()
            if val:
                return val
    return None


def _r_table_rows(text):
    lines = [ln.strip() for ln in text.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 3:
        return []
    headers = [c.strip().lower() for c in lines[0].strip("|").split("|")]
    rows = []
    for ln in lines[2:]:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if len(cells) < len(headers):
            cells += [""] * (len(headers) - len(cells))
        if all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        rows.append(dict(zip(headers, cells)))
    return rows


def _r_col(row, *needles):
    for k, v in row.items():
        if all(n in k for n in needles):
            return v.strip().strip(chr(96))
    return ""


def _r_is_blank(v):
    return v is None or bool(PLACEHOLDER_RE.match(v))


def _r_norm_id(v):
    return re.sub(r"[^a-z0-9]+", "", (v or "").lower())


def _r_resolve_path(p, base):
    raw = Path(p.strip().strip(chr(96)))
    return raw if raw.is_absolute() else (base / raw)


def _r_status_of_record(path):
    return _explicit_lock_parser().status_of_record(path)


def _r_run_cascade(cascade_script, target, bc_dir, graph, lock):
    if not cascade_script or not Path(cascade_script).is_file():
        return 0, "cascade checker not present"
    cmd = [sys.executable, str(cascade_script), "--check", "--target", target]
    if bc_dir:
        cmd += ["--brand-context-dir", str(bc_dir)]
    if graph:
        cmd += ["--graph", str(graph)]
    if lock:
        cmd += ["--lock-file", str(lock)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def _r_platforms(sec):
    out = {}
    for r in _r_table_rows(sec):
        p = _r_col(r, "platform")
        if p and not _r_is_blank(p):
            out[p.strip().lower()] = r
    return out


def evaluate_oneoff_receipt(deliverable_dir, receipt_path, bc_dir=None, cascade_opts=None):
    """Evaluate ONEOFF_VISUAL_RECEIPT.md. Returns (errors, notes)."""
    errors, notes = [], []
    cascade_opts = cascade_opts or {}
    if receipt_path is None and deliverable_dir is not None:
        receipt_path = Path(deliverable_dir) / RECEIPT_NAME
    elif receipt_path is not None:
        receipt_path = Path(receipt_path)
    if receipt_path is None or not receipt_path.is_file():
        errors.append(f"ONEOFF_VISUAL_RECEIPT_MISSING: no receipt at {receipt_path}; a one-off or visual deliverable without the receipt fails closed")
        return errors, notes

    text = receipt_path.read_text(encoding="utf-8", errors="replace")
    sections = _r_split_sections(text)
    head = "\n".join(v for k, v in sections.items() if k == "_head" or k.startswith("_other:"))
    receipt_dir = receipt_path.parent

    # 1. Foundation
    sec = sections.get("foundation")
    if sec is None or not sec.strip():
        errors.append("FOUNDATION_RECORD_MISSING: receipt has no Foundation Order Record (foundation-order-gate) section")
    else:
        verdict = _r_field(sec, "verdict", "foundation verdict", "gate verdict", "status")
        if _r_is_blank(verdict) or not re.match(r"^GO\b", verdict, re.IGNORECASE):
            errors.append(f"FOUNDATION_NOT_PASS: foundation-order-gate verdict must start with GO, got {verdict!r}")
        if re.search(r"\binferred\b", verdict or "", re.IGNORECASE):
            errors.append("FOUNDATION_PFM_INFERRED: inferred Perception Flow Model stage does not pass one-off visual gate; every foundation layer must be LOCKED")
        rows = _r_table_rows(sec)
        required_layers = [
            ("strategy", "Strategy"),
            ("quadrant", "Canonical Quadrant"),
            ("holotype", "Brand Holotype Model"),
            ("perception", "Perception Flow Model"),
        ]
        found_layers = {}
        for row in rows:
            lname = (_r_col(row, "layer") or _r_col(row, "artifact") or _r_col(row, "foundation")).lower()
            for key, _ in required_layers:
                if key in lname or (key == "perception" and "pfm" in lname):
                    found_layers[key] = row
        for key, label in required_layers:
            if key not in found_layers:
                errors.append(f"FOUNDATION_LAYER_MISSING: foundation table is missing required layer '{label}'")
                continue
            row = found_layers[key]
            claimed = _r_col(row, "status") or _r_col(row, "lock")
            rec_path_s = _r_col(row, "path") or _r_col(row, "record") or _r_col(row, "file")
            if _r_is_blank(claimed) or RECEIPT_UNLOCKED_RE.search(claimed) or not RECEIPT_LOCKED_RE.search(claimed):
                errors.append(f"FOUNDATION_LAYER_UNLOCKED: {label} status in receipt is {claimed!r}; must be LOCKED")
            if _r_is_blank(rec_path_s):
                errors.append(f"FOUNDATION_LAYER_PATH_MISSING: {label} has no record file path in receipt")
            else:
                rp = _r_resolve_path(rec_path_s, receipt_dir)
                if not rp.is_file() and bc_dir is not None:
                    alt = Path(bc_dir) / Path(rec_path_s).name
                    if alt.is_file():
                        rp = alt
                disk_status = _r_status_of_record(rp)
                if disk_status == "MISSING":
                    errors.append(f"FOUNDATION_LAYER_FILE_NOT_FOUND: {label} record does not exist at {rp}")
                elif disk_status != "LOCKED":
                    errors.append(f"FOUNDATION_LAYER_UNLOCKED: {label} record on disk ({rp}) is {disk_status}, not LOCKED")
                else:
                    notes.append(f"foundation ok: {label} LOCKED ({rp.name})")
        if not cascade_opts.get("skip_cascade"):
            target = cascade_opts.get("target") or "one-off-visual"
            rc, out = _r_run_cascade(
                cascade_opts.get("cascade_script"),
                target,
                bc_dir,
                cascade_opts.get("graph"),
                cascade_opts.get("lock"),
            )
            if rc != 0:
                errors.append("STALE_UPSTREAM_DEPENDENCY: " + (out.splitlines()[0] if out else f"cascade stale for {target}"))
            else:
                notes.append(out.splitlines()[0] if out else f"cascade clean for target '{target}'")

    # 2. Research
    rsec = sections.get("research")
    if rsec is None:
        errors.append("RESEARCH_RECORD_MISSING: receipt has no Research Record (research-skills-before-iterating-output) from before the first design iteration")
    else:
        if "research-skills-before-iterating-output" not in rsec.lower():
            errors.append("RESEARCH_RECORD_MISSING: Research Record does not name research-skills-before-iterating-output")
        first = _r_parse_dt(_r_field(head + "\n" + rsec, "first_design_iteration_at", "first design iteration", "first_design_iteration"))
        if first is None:
            errors.append("RESEARCH_ORDER_UNPROVEN: first design iteration timestamp is missing, so research cannot be shown to precede design")
        rdate = _r_parse_dt(_r_field(rsec, "research_date", "research date", "researched_at", "receipt date"))
        if rdate is None:
            errors.append("RESEARCH_DATE_MISSING: Research Record has no research date")
        elif first is not None and rdate >= first:
            errors.append(f"RESEARCH_AFTER_DESIGN: research date {rdate:%Y-%m-%d %H:%M} is not before first design iteration {first:%Y-%m-%d %H:%M}")
        sources = []
        for r in _r_table_rows(rsec):
            src = _r_col(r, "url") or _r_col(r, "source") or _r_col(r, "title")
            if src and not _r_is_blank(src):
                sources.append(r)
        if not sources:
            errors.append("RESEARCH_SOURCES_MISSING: Research Record cites no source (sources table with URL or publication)")
        for r in sources:
            d = _r_parse_dt(_r_col(r, "date") or _r_col(r, "accessed") or "")
            label = (_r_col(r, "url") or _r_col(r, "source") or _r_col(r, "title") or "")[:80]
            if d is None:
                errors.append(f"RESEARCH_SOURCE_UNDATED: cited source '{label}' has no date")
            elif first is not None and d > first:
                errors.append(f"RESEARCH_SOURCE_AFTER_DESIGN: cited source '{label}' dated {d:%Y-%m-%d %H:%M} is after first design iteration {first:%Y-%m-%d %H:%M}")
        if sources:
            notes.append(f"research sources cited: {len(sources)}")

    # 3. Non-maker final check
    fsec = sections.get("final")
    if fsec is None:
        errors.append("NON_MAKER_CHECK_MISSING: receipt has no Non-Maker Final Check record")
    else:
        maker = _r_field(fsec, "maker_id", "maker") or _r_field(head, "maker_id", "maker")
        reviewer = _r_field(fsec, "reviewer_id", "reviewer", "final checker", "checker")
        if _r_is_blank(maker):
            errors.append("MAKER_ID_MISSING: maker identity is not recorded")
        if _r_is_blank(reviewer):
            errors.append("NON_MAKER_CHECK_MISSING: no independent reviewer identity is recorded; a maker self-score never counts as the final check")
        elif not _r_is_blank(maker) and _r_norm_id(maker) == _r_norm_id(reviewer):
            errors.append(f"SELF_SCORE_NOT_FINAL: reviewer identity '{reviewer}' equals maker identity '{maker}'")
        verdict = _r_field(fsec, "verdict", "final verdict", "result")
        if _r_is_blank(verdict):
            errors.append("FINAL_VERDICT_MISSING: Non-Maker Final Check has no verdict")
        elif not verdict.strip().upper().startswith("PASS"):
            errors.append(f"FINAL_CHECK_NOT_PASS: non-maker final check verdict is '{verdict}'")
        if _r_parse_dt(_r_field(fsec, "review_date", "checked_at", "date")) is None:
            errors.append("FINAL_CHECK_UNDATED: Non-Maker Final Check has no review date")

    # 4. Live visible-area measurement
    vsec = sections.get("visible")
    measured = set()
    if vsec is None:
        errors.append("LIVE_VISIBLE_AREA_MISSING: receipt has no Live Visible-Area Measurement record (live page, desktop and mobile widths, per platform)")
    else:
        plats = _r_platforms(vsec)
        if not plats:
            errors.append("LIVE_VISIBLE_AREA_MISSING: Live Visible-Area Measurement has no per-platform rows")
        for p, r in plats.items():
            for label, needles in (
                ("desktop visible width", ("desktop", "width")),
                ("desktop visible height", ("desktop", "height")),
                ("mobile visible width", ("mobile", "width")),
                ("mobile visible height", ("mobile", "height")),
            ):
                v = _r_col(r, *needles)
                if _r_is_blank(v) or not re.search(r"\d", v or ""):
                    errors.append(f"LIVE_VISIBLE_AREA_INCOMPLETE: platform '{p}' lacks {label}")
            if _r_parse_dt(_r_col(r, "measured")) is None:
                errors.append(f"LIVE_VISIBLE_AREA_INCOMPLETE: platform '{p}' lacks a measured date")
            url = _r_col(r, "url")
            if _r_is_blank(url) or not re.match(r"https?://", url or ""):
                errors.append(f"LIVE_VISIBLE_AREA_INCOMPLETE: platform '{p}' lacks the live source URL")
            shot = _r_col(r, "screenshot") or _r_col(r, "evidence")
            if _r_is_blank(shot):
                errors.append(f"LIVE_VISIBLE_AREA_INCOMPLETE: platform '{p}' lacks a measurement screenshot path")
            else:
                for s in re.split(r"[;,]\s*", shot):
                    if s.strip() and not _r_resolve_path(s, receipt_dir).is_file():
                        errors.append(f"LIVE_VISIBLE_AREA_EVIDENCE_NOT_FOUND: platform '{p}' screenshot not on disk: {s.strip()}")
        measured = set(plats)

    # 5. Live-render verification
    lsec = sections.get("render")
    if lsec is None:
        errors.append("LIVE_RENDER_VERIFICATION_MISSING: receipt has no Live-Render Verification record (final asset on the live page, desktop and mobile)")
    else:
        plats = _r_platforms(lsec)
        if not plats:
            errors.append("LIVE_RENDER_VERIFICATION_MISSING: Live-Render Verification has no per-platform rows")
        for p in sorted(measured - set(plats)):
            errors.append(f"LIVE_RENDER_VERIFICATION_MISSING: platform '{p}' was measured but has no live-render verification row")
        for p, r in plats.items():
            for label in ("desktop", "mobile"):
                shot = _r_col(r, label, "screenshot") or _r_col(r, label)
                if _r_is_blank(shot):
                    errors.append(f"LIVE_RENDER_VERIFICATION_INCOMPLETE: platform '{p}' lacks the {label} live-render screenshot")
                    continue
                for s in re.split(r"[;,]\s*", shot):
                    if s.strip() and not _r_resolve_path(s, receipt_dir).is_file():
                        errors.append(f"LIVE_RENDER_EVIDENCE_NOT_FOUND: platform '{p}' {label} screenshot not on disk: {s.strip()}")
            if _r_parse_dt(_r_col(r, "verified") or _r_col(r, "date")) is None:
                errors.append(f"LIVE_RENDER_VERIFICATION_INCOMPLETE: platform '{p}' lacks a verification date")

    return errors, notes


# ---------------------------------------------------------------- failure log

def append_failure_log(log_path, run_id, manifest_path, dtype, stage, rep):
    if not log_path or not rep.missing:
        return
    p = Path(log_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    ts = dt.datetime.now(JST).strftime("%Y-%m-%d %H:%M:%S JST")
    with open(p, "a", encoding="utf-8") as fh:
        for field, msg in rep.missing:
            entry = {
                "timestamp": ts,
                "run_id": run_id or "",
                "manifest": str(manifest_path),
                "deliverable_type": dtype or "",
                "stage": stage,
                "field": field,
                "skill_to_fix": FIELD_TO_SKILL.get(field, "dispatch-quality-gate"),
                "message": msg,
            }
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")


def summarize_failure_log(log_path):
    p = Path(log_path)
    if not p.is_file():
        return f"No failure log found at {log_path}."
    counts = {}
    total = 0
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        field = row.get("field", "unknown")
        counts[field] = counts.get(field, 0) + 1
        total += 1
    out = [f"Gate failure summary ({total} recorded misses in {log_path}):"]
    for field, cnt in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])):
        out.append(f"  - {field} ({FIELD_LABEL.get(field, field)}): {cnt} -> inspect {FIELD_TO_SKILL.get(field, 'dispatch-quality-gate')}")
    return "\n".join(out)


# ---------------------------------------------------------------- gate

def creative_arguments(parser):
    parser.add_argument("--creative-record", help="Checked stage decision JSON")
    parser.add_argument("--creative-images", help="Inspected images for that decision")


def check_board_scope(rep, opts, manifest, stage, dtype):
    """Keep historical manifest diagnostics separate from a creative handoff."""
    record = getattr(opts, "creative_record", None)
    images = getattr(opts, "creative_images", None)
    if not (record or images or dtype == "brief" or TYPES.get(dtype, {}).get("creative")):
        return
    rep.choice = "HOLD"
    if not record and not images:
        return
    if not record or not images:
        rep.fail("research", "Supply both the creative record and its image directory.")
        return
    # Use this checkout. A standalone copy without the verifier cannot clear work.
    scripts = Path(__file__).resolve().parents[3] / "scripts"
    sys.path.insert(0, str(scripts))
    try:
        if not (scripts / "check_creative.py").is_file():
            raise ValueError("Use the complete creative decision verifier")
        from check_creative import check
        from check_preflight import check_preflight
        obj = json.loads(Path(record).read_text(encoding="utf-8"))
        creative = obj["creative"]
        d = manifest["deliverable"]
        scope = dict(run_id=manifest["run_id"], id=d["id"], type=d["type"], platform=d["platform"])
        if (creative["manifest"] != Path(rep.manifest).name or creative["manifest_scope"] != scope):
            raise ValueError("The choice must match this run and deliverable")
        checked = check(obj, Path(images), "choose" if stage == "dispatch" else "finish")
        if stage == "show":
            rep.finish_check = (obj, checked.get("evidence", {}))
            if checked.get("evidence", {}).get("status") != "supported":
                rep.warn("Example evidence is unproven or legacy. Keep this work provisional.")
        if stage == "show" and (creative.get("provisional") or
                ("preflight" in obj and check_preflight(obj)["selected"] is None)):
            raise ValueError("Return the provisional comparison only")
        rep.choice = "CHECKED"
        rep.choice_receipt = checked["receipt"]
    except (OSError, ImportError, ValueError, KeyError, TypeError, AttributeError) as error:
        rep.fail("research", f"Creative evidence incomplete: {error}")
    finally:
        sys.path.pop(0)


class Report:
    def __init__(self, manifest):
        self.manifest = manifest
        self.missing = []   # (field, message)
        self.warnings = []

    def fail(self, field, msg):
        self.missing.append((field, msg))

    def warn(self, msg):
        self.warnings.append(msg)


def is_na(value):
    if isinstance(value, str) and value.strip().upper() in ("N/A", "NA"):
        return True
    if isinstance(value, dict) and (value.get("na") is True or str(value.get("status", "")).strip().upper() in ("N/A", "NA")):
        return True
    return False


def na_reason(value, parent, field):
    if isinstance(value, dict) and value.get("na_reason"):
        return str(value.get("na_reason")).strip()
    if isinstance(parent, dict) and parent.get(field + "_na_reason"):
        return str(parent.get(field + "_na_reason")).strip()
    return None


# ---------------------------------------------------------------- owner questions and output types

def load_helper(name):
    import importlib.util
    here = Path(__file__).resolve().parent
    candidates = [here / (name + ".py")]
    if name == "output_type_registry":
        candidates += [
            here.parent.parent / "output-type-onboarding" / "scripts" / (name + ".py"),
        ]
    for c in candidates:
        if c.is_file():
            spec = importlib.util.spec_from_file_location("dispatch_helper_" + name, str(c))
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    raise FileNotFoundError("Required gate helper %s.py is not installed." % name)


OBJECTIVE_STAGES = (
    "strategy",
    "canonical_quadrant",
    "brand_holotype",
    "perception_flow",
    "brief",
    "output",
)
OBJECTIVE_STAGE_INDEX = {name: idx for idx, name in enumerate(OBJECTIVE_STAGES)}

REFUSAL_CODES = (
    "OBJ_CASCADE_MISSING_OBJECTIVE",
    "OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE",
    "OBJ_CASCADE_MISSING_TEST",
    "OBJ_CASCADE_BROKEN_PARENT",
    "OBJ_CASCADE_STALE_PARENT",
    "OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE",
    "OBJ_CASCADE_UNLABELLED_BACKSTOP",
)


def _has_text(val):
    return isinstance(val, str) and bool(val.strip())


def _extract_observable_test(block):
    if not isinstance(block, dict):
        return ""
    if _has_text(block.get("observable_test")):
        return block["observable_test"].strip()
    stac = block.get("stac_objective")
    if isinstance(stac, dict) and _has_text(stac.get("testable")):
        return stac["testable"].strip()
    return ""


def _validate_stac_block(block, resolve_fn, root):
    stac = block.get("stac_objective")
    if isinstance(stac, str):
        return bool(stac.strip())
    if isinstance(stac, dict):
        if stac.get("path"):
            p = resolve_fn(stac.get("path"), root)
            if not p or not os.path.isfile(p):
                return False
            with open(p, encoding="utf-8", errors="replace") as fh:
                return bool(re.search(r"\bSTAC\b", fh.read()))
        return all(_has_text(stac.get(k)) for k in ("specific", "testable", "achievable", "consistent"))
    return False


def _check_backstop_rules(rep, field, container):
    if not isinstance(container, dict):
        return
    for bad_key in ("rules", "bans", "mechanical_rules"):
        if container.get(bad_key):
            rep.fail(
                field,
                "[OBJ_CASCADE_UNLABELLED_BACKSTOP] Mechanical rules or bans under '%s' must be moved to 'backstop_rules' and explicitly labelled as backstops subordinate to the objective."
                % bad_key,
            )
    backstops = container.get("backstop_rules")
    if backstops is not None:
        if not isinstance(backstops, list):
            rep.fail(field, "[OBJ_CASCADE_UNLABELLED_BACKSTOP] backstop_rules must be a list of labelled backstop entries.")
            return
        for idx, item in enumerate(backstops, 1):
            if not isinstance(item, dict) or str(item.get("label", "")).strip().lower() != "backstop" or not _has_text(item.get("rule")):
                rep.fail(
                    field,
                    "[OBJ_CASCADE_UNLABELLED_BACKSTOP] backstop_rules item %d must be a mapping with label: backstop and a rule description." % idx,
                )


def check_objective_cascade(rep, m, dtype, root, stage, resolve_fn):
    """Enforce objective cascade links and lead-with-objective rules (manifest v2.1+ or explicit blocks)."""
    mver = str(m.get("manifest_version") or "1.0").strip()
    is_v21 = False
    if "." in mver:
        parts = mver.split(".")
        try:
            is_v21 = (int(parts[0]), int(parts[1])) >= (2, 1)
        except ValueError:
            is_v21 = False

    oc = m.get("objective_cascade")
    fx = m.get("fix_record")
    active = is_v21 or (oc is not None) or (fx is not None)
    if not active:
        return

    is_fix = fx is not None or (is_v21 and dtype == "skill_change" and str((m.get("deliverable") or {}).get("work_kind", "")).strip().lower() == "fix")
    if is_fix:
        if not isinstance(fx, dict):
            rep.fail("fix_record", "[OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE] Fix work requires a fix_record block naming the missed objective, missed stage, objective served, and observable test.")
        else:
            has_rules_only = bool(fx.get("leads_with_rules")) or bool(fx.get("rules")) or bool(fx.get("bans"))
            has_obj = bool(fx.get("serves_objective_ref")) or bool(fx.get("parent_objective_ref")) or _has_text(fx.get("objective_id")) or _validate_stac_block(fx, resolve_fn, root)
            if has_rules_only and not has_obj:
                rep.fail("fix_record", "[OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE] Fix record leads with rules or bans without declaring an objective.")
            elif not has_obj:
                rep.fail("fix_record", "[OBJ_CASCADE_MISSING_OBJECTIVE] Fix record does not declare the objective it serves.")
            if not _extract_observable_test(fx):
                rep.fail("fix_record", "[OBJ_CASCADE_MISSING_TEST] Fix record has no observable_test showing how the objective is verified.")
            missed_obj = fx.get("missed_objective_id") or fx.get("missed_objective")
            missed_stage = str(fx.get("missed_stage") or "").strip().lower()
            if not _has_text(missed_obj):
                rep.fail("fix_record", "[OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE] Fix record must name missed_objective_id (or missed_objective) for the failed output.")
            if missed_stage not in OBJECTIVE_STAGE_INDEX:
                rep.fail(
                    "fix_record",
                    "[OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE] Fix record must name a valid missed_stage (%s); got %r."
                    % (", ".join(OBJECTIVE_STAGES), fx.get("missed_stage")),
                )
            if has_obj:
                _check_backstop_rules(rep, "fix_record", fx)

    if oc is None:
        if is_v21 and (dtype == "brief" or (dtype in TYPES and TYPES[dtype]["creative"])):
            rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] Manifest v2.1+ requires an objective_cascade block linking this %s to its upstream objective." % dtype)
        return

    if not isinstance(oc, dict):
        rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] objective_cascade must be a mapping.")
        return

    chain_raw = oc.get("chain")
    has_rules_only = bool(oc.get("leads_with_rules")) or bool(oc.get("rules")) or bool(oc.get("bans"))
    if has_rules_only and not chain_raw and not _has_text(oc.get("objective_id")):
        rep.fail("objective_cascade", "[OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE] Brief or deliverable leads with rules or bans and has no declared objective.")
        return
    if not chain_raw:
        if dtype == "brief" or (dtype in TYPES and TYPES[dtype]["creative"]):
            rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] objective_cascade.chain is missing or empty; every stage must declare an objective block.")
        return

    stages = {}
    if isinstance(chain_raw, dict):
        for k, v in chain_raw.items():
            if isinstance(v, dict):
                st = str(v.get("stage") or k).strip().lower()
                stages[st] = v
    elif isinstance(chain_raw, list):
        for item in chain_raw:
            if isinstance(item, dict) and _has_text(item.get("stage")):
                stages[item["stage"].strip().lower()] = item
    else:
        rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] objective_cascade.chain must be a mapping or list of stage objective blocks.")
        return

    _check_backstop_rules(rep, "objective_cascade", oc)

    if dtype == "brief" and "brief" not in stages:
        rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] Brief manifest has no 'brief' objective block in objective_cascade.chain.")
    if dtype in TYPES and TYPES[dtype]["creative"] and "output" not in stages:
        rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] Creative output manifest has no 'output' objective block in objective_cascade.chain.")

    stage_meta = {}
    for st_name, blk in stages.items():
        if st_name not in OBJECTIVE_STAGE_INDEX:
            rep.fail("objective_cascade", "[OBJ_CASCADE_BROKEN_PARENT] Unknown chain stage %r in objective_cascade.chain." % st_name)
            continue
        blk_rules_only = bool(blk.get("leads_with_rules")) or bool(blk.get("rules")) or bool(blk.get("bans"))
        has_stac = _validate_stac_block(blk, resolve_fn, root)
        if blk_rules_only and not has_stac:
            rep.fail("objective_cascade", "[OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE] Stage '%s' leads with rules or bans and has no STAC objective." % st_name)
        elif not _has_text(blk.get("objective_id")) or not has_stac:
            rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] Stage '%s' must declare both objective_id and a valid stac_objective." % st_name)
        if not _extract_observable_test(blk):
            rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_TEST] Stage '%s' must declare an observable_test (or stac_objective.testable)." % st_name)
        if has_stac:
            _check_backstop_rules(rep, "objective_cascade", blk)

        actual_lock = str(blk.get("lock_status") or "").strip().lower()
        actual_sha = str(blk.get("sha256") or "").strip().lower()
        if blk.get("path"):
            p = resolve_fn(blk.get("path"), root)
            if not p or not os.path.isfile(p):
                actual_lock = "missing"
            else:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    file_lock, _ = lock_status_from_text(fh.read())
                actual_lock = file_lock
                actual_sha = sha256_file(p).lower()
        stage_meta[st_name] = {
            "objective_id": str(blk.get("objective_id") or "").strip(),
            "version": str(blk.get("version") or "").strip(),
            "sha256": actual_sha,
            "lock_status": actual_lock,
            "locked_at": parse_ts(blk.get("locked_at") or blk.get("created_at")),
            "raw_locked_at": blk.get("locked_at") or blk.get("created_at"),
        }

    for st_name in OBJECTIVE_STAGES:
        if st_name not in stages or st_name == "strategy":
            continue
        blk = stages[st_name]
        idx = OBJECTIVE_STAGE_INDEX[st_name]
        expected_parent_stage = OBJECTIVE_STAGES[idx - 1]
        pref = blk.get("parent_objective_ref")
        serves = blk.get("serves_parent")
        if not _has_text(serves):
            rep.fail("objective_cascade", "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' is missing serves_parent explaining how it serves its parent objective." % st_name)
        if not isinstance(pref, dict) or not _has_text(pref.get("objective_id")):
            rep.fail("objective_cascade", "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' is missing parent_objective_ref.objective_id." % st_name)
            continue
        if not _has_text(pref.get("version")) and not _has_text(pref.get("sha256")):
            rep.fail("objective_cascade", "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' parent_objective_ref must include a parent version or sha256." % st_name)

        parent_meta = stage_meta.get(expected_parent_stage)
        if not parent_meta:
            rep.fail(
                "objective_cascade",
                "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' requires locked upstream stage '%s' in objective_cascade.chain."
                % (st_name, expected_parent_stage),
            )
            continue
        if parent_meta["lock_status"] != "locked":
            rep.fail(
                "objective_cascade",
                "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' links to upstream stage '%s', which is not locked (status: %r)."
                % (st_name, expected_parent_stage, parent_meta["lock_status"]),
            )
            continue
        if pref["objective_id"].strip() != parent_meta["objective_id"]:
            rep.fail(
                "objective_cascade",
                "[OBJ_CASCADE_BROKEN_PARENT] Stage '%s' parent_objective_ref.objective_id (%r) does not match '%s' objective_id (%r)."
                % (st_name, pref["objective_id"], expected_parent_stage, parent_meta["objective_id"]),
            )
            continue

        if _has_text(pref.get("version")) and parent_meta["version"]:
            if norm_version(pref["version"]) != norm_version(parent_meta["version"]):
                rep.fail(
                    "objective_cascade",
                    "[OBJ_CASCADE_STALE_PARENT] Stage '%s' references '%s' version %s, but current locked parent is version %s. Run reuse-freshness-gate and cascade updates top-down."
                    % (st_name, expected_parent_stage, pref["version"], parent_meta["version"]),
                )
        if _has_text(pref.get("sha256")) and parent_meta["sha256"]:
            if pref["sha256"].strip().lower() != parent_meta["sha256"].lower():
                rep.fail(
                    "objective_cascade",
                    "[OBJ_CASCADE_STALE_PARENT] Stage '%s' references '%s' sha256 %s, but current locked parent sha256 is %s. Run reuse-freshness-gate and cascade updates top-down."
                    % (st_name, expected_parent_stage, pref["sha256"][:12], parent_meta["sha256"][:12]),
                )
        child_meta = stage_meta.get(st_name) or {}
        if parent_meta["locked_at"] and child_meta.get("locked_at"):
            if strictly_before(child_meta["locked_at"], parent_meta["locked_at"]):
                rep.fail(
                    "objective_cascade",
                    "[OBJ_CASCADE_STALE_PARENT] Stage '%s' was locked at %s, before its parent '%s' was locked at %s. Re-lock downstream stages after upstream changes."
                    % (st_name, child_meta["raw_locked_at"], expected_parent_stage, parent_meta["raw_locked_at"]),
                )



CODE_RENDER_RE = re.compile(r"code[ _-]?render", re.I)
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


def _single_design_problems(vi, root, resolve_fn, run_day=None):
    """Return refusal messages for visual_identity.mode single_design.

    Objective: when the owner has decided on one design, the show packet proves
    that decision with a dated owner record, shows exactly one design, and renders
    exact type by code, while the full-brief and complete-lockup checks still hold.
    Only the stylistic-range check is waived.
    """
    problems = []

    def _file_ok(path_val):
        if not path_val or not isinstance(path_val, str):
            return False
        rp = resolve_fn(path_val, root)
        return os.path.isfile(rp) and os.path.getsize(rp) > 0

    # 1. Dated owner record.
    owner = vi.get("owner_record")
    if isinstance(owner, str):
        owner = {"path": owner}
    if not isinstance(owner, dict) or not _file_ok(owner.get("path")):
        problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode requires a dated owner record on disk (visual_identity.owner_record.path).")
    else:
        text = Path(resolve_fn(owner.get("path"), root)).read_text(encoding="utf-8", errors="replace")
        declared = str(owner.get("date") or "").strip()
        found = DATE_RE.findall(declared) if declared else DATE_RE.findall(text)
        valid = []
        for d in found:
            try:
                valid.append(dt.date.fromisoformat(d))
            except ValueError:
                pass
        if not valid:
            problems.append("[VI_SINGLE_DESIGN_INVALID] single_design owner record must carry a date (YYYY-MM-DD) in visual_identity.owner_record.date or in the record file.")
        else:
            limit = run_day or dt.datetime.now(JST).date()
            late = [d for d in valid if d > limit]
            if late:
                problems.append("[VI_SINGLE_DESIGN_INVALID] single_design owner record is dated %s, after the run date %s." % (late[0].isoformat(), limit.isoformat()))
            if declared and declared not in text:
                problems.append("[VI_SINGLE_DESIGN_INVALID] visual_identity.owner_record.date (%s) is not written in the owner record file." % declared)

    # 2. Exactly one design.
    count = vi.get("design_count")
    designs = vi.get("designs")
    n = None
    if count is not None:
        try:
            n = int(count)
        except (TypeError, ValueError):
            n = None
        if isinstance(count, bool):
            n = None
    elif isinstance(designs, list):
        n = len(designs)
    if n != 1:
        problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode requires exactly one design (visual_identity.design_count: 1, or a designs list with one entry; got %r)." % (count if count is not None else designs))
    elif isinstance(designs, list) and len(designs) != 1:
        problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode lists %d designs; exactly one is required." % len(designs))

    # 3. Exact type rendered by code.
    rt = vi.get("routing") if isinstance(vi.get("routing"), dict) else {}
    img_cls = rt.get("image_class").strip() if isinstance(rt.get("image_class"), str) else ""
    if img_cls != "exact_type":
        problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode requires visual_identity.routing.image_class exact_type (got %r)." % img_cls)
    else:
        cfg_path = rt.get("routing_config_path")
        tool = ""
        if _file_ok(cfg_path):
            try:
                cfg = json.loads(Path(resolve_fn(cfg_path, root)).read_text(encoding="utf-8"))
                entry = (cfg.get("routes") or {}).get("exact_type") if isinstance(cfg, dict) else None
                if isinstance(entry, dict) and isinstance(entry.get("tool"), str):
                    tool = entry.get("tool").strip()
            except (OSError, UnicodeError, ValueError):
                tool = ""
        if tool and not CODE_RENDER_RE.search(tool):
            problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode requires the exact_type route to be code rendering (routing config tool is %r)." % tool)
        rendering = rt.get("rendering")
        if rendering is not None and not CODE_RENDER_RE.search(str(rendering)):
            problems.append("[VI_SINGLE_DESIGN_INVALID] single_design mode requires code rendering (visual_identity.routing.rendering is %r)." % rendering)
    return problems


def check_visual_identity(rep, m, dtype, root, stage, resolve_fn):
    """Enforce visual-identity option-generation show-packet checks (v2.3.0).

    Objective: every visual-identity or logo-lockup option set reaching the owner
    looks professionally stylish, covers a genuinely different range of styles,
    and is complete with every asset in place, using the project's routed tool.
    """
    if stage != "show":
        return
    vi = m.get("visual_identity")
    required = (dtype == "visual_identity")
    if vi is None or is_na(vi):
        if required:
            rep.fail("visual_identity", "[VI_MISSING_RESEARCH] Visual-identity show packet requires a dated reference research record (visual_identity.research_record).")
            rep.fail("visual_identity", "[VI_FRAGMENT_ONLY] Visual-identity show packet requires a full-brief record with real assets and fragment_only: false (visual_identity.full_brief_record).")
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Visual-identity show packet requires a pre-scoring stylistic-range check (visual_identity.range_check).")
            rep.fail("visual_identity", "[VI_INCOMPLETE_LOCKUP] Visual-identity show packet requires complete-lockup evidence (visual_identity.complete_lockup_evidence).")
            rep.fail("visual_identity", "[VI_UNROUTED_TOOL] Visual-identity show packet requires routed-tool verification (visual_identity.routing).")
        return
    if not isinstance(vi, dict):
        rep.fail("visual_identity", "[VI_MISSING_RESEARCH] visual_identity must be a mapping with research_record, full_brief_record, range_check, complete_lockup_evidence, and routing.")
        return

    def _file_ok(path_val):
        if not path_val or not isinstance(path_val, str):
            return False
        rp = resolve_fn(path_val, root)
        return os.path.isfile(rp) and os.path.getsize(rp) > 0

    # 1. Research record
    rr = vi.get("research_record")
    if isinstance(rr, str):
        rr = {"path": rr}
    if not isinstance(rr, dict) or not _file_ok(rr.get("path")):
        rep.fail("visual_identity", "[VI_MISSING_RESEARCH] Visual-identity show packet is missing a non-empty dated reference research record on disk (visual_identity.research_record.path).")
    else:
        sc = rr.get("sources_count")
        sources = rr.get("sources")
        if sc is not None:
            try:
                if int(sc) < 1:
                    rep.fail("visual_identity", "[VI_MISSING_RESEARCH] visual_identity.research_record.sources_count must be at least 1 dated reference source.")
            except (TypeError, ValueError):
                rep.fail("visual_identity", "[VI_MISSING_RESEARCH] visual_identity.research_record.sources_count must be an integer >= 1.")
        elif isinstance(sources, list) and len(sources) == 0:
            rep.fail("visual_identity", "[VI_MISSING_RESEARCH] visual_identity.research_record.sources must list at least 1 dated reference source.")

    # 2. Full-brief record (no fragment-only generation)
    fb = vi.get("full_brief_record")
    if isinstance(fb, str):
        fb = {"path": fb}
    if not isinstance(fb, dict) or not _file_ok(fb.get("path")):
        rep.fail("visual_identity", "[VI_FRAGMENT_ONLY] Visual-identity show packet is missing a non-empty full-brief record on disk (visual_identity.full_brief_record.path).")
    else:
        if fb.get("fragment_only") is True:
            rep.fail("visual_identity", "[VI_FRAGMENT_ONLY] Fragment-only generation is refused; the routed tool must receive the full brief, full wordmark, real logo asset, and tagline.")
        missing_brief_assets = []
        if fb.get("includes_full_wordmark") is not True:
            missing_brief_assets.append("includes_full_wordmark")
        if fb.get("includes_logo_asset") is not True:
            missing_brief_assets.append("includes_logo_asset")
        if fb.get("includes_tagline") is not True and fb.get("no_tagline_confirmed") is not True:
            missing_brief_assets.append("includes_tagline")
        if missing_brief_assets:
            rep.fail("visual_identity", "[VI_FRAGMENT_ONLY] Full-brief record must confirm real assets were handed to the generator (%s)." % ", ".join(missing_brief_assets))

    # 3. Pre-scoring stylistic-range check.
    # single_design mode waives this check only (see _single_design_problems).
    mode = vi.get("mode")
    mode_text = mode.strip() if isinstance(mode, str) else ("" if mode is None else str(mode))
    single_design = mode_text == "single_design"
    if mode_text and mode_text not in ("single_design", "range"):
        rep.fail("visual_identity", "[VI_SINGLE_DESIGN_INVALID] visual_identity.mode must be 'range' (default) or 'single_design' (got %r)." % mode)
    rc = vi.get("range_check")
    if isinstance(rc, str):
        rc = {"path": rc}
    if single_design:
        pass
    elif not isinstance(rc, dict) or not _file_ok(rc.get("path")):
        rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Visual-identity show packet is missing a non-empty pre-scoring range check record on disk (visual_identity.range_check.path).")
    else:
        if rc.get("checked_before_scoring") is not True:
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Stylistic-range check must run before scoring (checked_before_scoring: true).")
        if str(rc.get("status", "")).strip().upper() != "PASS":
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Stylistic-range check status must be PASS (got %r)." % rc.get("status"))
        # Count what passed. Only the brief may specify a minimum.
        dcount = rc.get("distinct_directions_count")
        min_dirs = rc.get("min_directions", 1)
        if type(dcount) is not int or dcount < 1:
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] distinct_directions_count must be a positive integer.")
        elif type(min_dirs) is not int or min_dirs < 1:
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] An explicit min_directions must be a positive integer.")
        elif dcount < min_dirs:
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Brief requests at least %d genuinely distinct directions (got %d)." % (min_dirs, dcount))
        axes = rc.get("distinct_axes")
        # The brief and research determine which differences matter. Reject padding.
        if (not isinstance(axes, list) or not axes
                or any(not isinstance(a, str) or not a.strip() for a in axes)
                or len({a.strip().casefold() for a in axes}) != len(axes)):
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] distinct_axes must be a nonempty list of unique, nonblank visual differentiation axes.")
        if rc.get("near_duplicate_detected") is True or rc.get("near_duplicates_rejected") is False:
            rep.fail("visual_identity", "[VI_MISSING_RANGE_CHECK] Option pool contains unrejected near-duplicates (e.g. one typeface hand at different weights).")

    # 4. Complete-lockup evidence
    cl = vi.get("complete_lockup_evidence")
    if isinstance(cl, str):
        cl = {"path": cl}
    if not isinstance(cl, dict) or not _file_ok(cl.get("path")):
        rep.fail("visual_identity", "[VI_INCOMPLETE_LOCKUP] Visual-identity show packet is missing non-empty complete-lockup evidence on disk (visual_identity.complete_lockup_evidence.path).")
    else:
        if cl.get("all_options_complete") is not True:
            rep.fail("visual_identity", "[VI_INCOMPLETE_LOCKUP] Complete-lockup evidence must confirm all_options_complete: true (every asset in place).")
        ma = cl.get("missing_assets")
        if isinstance(ma, list) and len(ma) > 0:
            rep.fail("visual_identity", "[VI_INCOMPLETE_LOCKUP] Complete-lockup evidence reports missing assets: %s." % ", ".join(str(x) for x in ma))

    # 5. Routed tool check: the project routing config is the source of truth.
    rt = vi.get("routing")
    if not isinstance(rt, dict):
        rep.fail("visual_identity", "[VI_UNROUTED_TOOL] Visual-identity show packet is missing visual_identity.routing naming routing_config_path, image_class, and tool_used.")
    else:
        def _text(v):
            return v.strip() if isinstance(v, str) else ""

        def _unique(pairs):
            d = {}
            for k, v in pairs:
                if k in d:
                    raise ValueError("duplicate key %r" % k)
                d[k] = v
            return d

        cfg_path = rt.get("routing_config_path")
        img_cls = _text(rt.get("image_class"))
        used = _text(rt.get("tool_used"))
        routed = ""
        if not _file_ok(cfg_path):
            rep.fail("visual_identity", "[VI_UNROUTED_TOOL] visual_identity.routing.routing_config_path must name an existing non-empty JSON routing config: %s." % cfg_path)
        else:
            try:
                with open(resolve_fn(cfg_path, root), encoding="utf-8") as fh:
                    cfg = json.load(fh, object_pairs_hook=_unique)
                routes = cfg.get("routes") if isinstance(cfg, dict) else None
                if not isinstance(routes, dict):
                    raise ValueError("top-level 'routes' mapping is missing")
                if img_cls:
                    entry = routes.get(img_cls)
                    if not isinstance(entry, dict) or not _text(entry.get("tool")):
                        raise ValueError("routes.%s.tool is missing or empty" % img_cls)
                    routed = _text(entry.get("tool"))
            except (OSError, UnicodeError, ValueError) as e:
                rep.fail("visual_identity", "[VI_UNROUTED_TOOL] Cannot read the routed tool from %s: %s." % (cfg_path, e))
        if not img_cls or not used:
            rep.fail("visual_identity", "[VI_UNROUTED_TOOL] visual_identity.routing must declare non-empty image_class and tool_used.")
        if routed:
            if used and used.lower() != routed.lower():
                rep.fail("visual_identity", "[VI_UNROUTED_TOOL] Tool used (%s) does not match the project routing config tool (%s) for image class '%s'." % (used, routed, img_cls))
            if rt.get("routed_tool") is not None and _text(rt.get("routed_tool")).lower() != routed.lower():
                rep.fail("visual_identity", "[VI_UNROUTED_TOOL] Manifest routed_tool (%s) does not match the project routing config tool (%s) for image class '%s'." % (rt.get("routed_tool"), routed, img_cls))

    # 6. single_design mode: dated owner record, exactly one design, exact type by code rendering.
    if single_design:
        run_day = None
        fnd = m.get("foundation")
        if isinstance(fnd, dict) and fnd.get("checked_at"):
            mm = DATE_RE.search(str(fnd.get("checked_at")))
            if mm:
                try:
                    run_day = dt.date.fromisoformat(mm.group(1))
                except ValueError:
                    run_day = None
        for msg in _single_design_problems(vi, root, resolve_fn, run_day):
            rep.fail("visual_identity", msg)


def check_owner_questions(rep, m, root, packets=()):
    try:
        helper = load_helper("owner_questions")
    except FileNotFoundError as e:
        rep.fail("owner_questions", str(e))
        return []
    errs, classified = helper.evaluate(m, root, parse_yaml, packets)
    for q in classified:
        if q["category"] != "finished_creative":
            continue
        try:
            if hasattr(rep, "finish_check"):
                helper.bind_choice(q, *rep.finish_check)
            elif m:
                raise ValueError("Check the finished options and images at show before client selection.")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            errs.append("Finished choice does not match this work: %s" % error)
    for e in errs:
        rep.fail("owner_questions", e)
    return classified


PRIVATE_REPO_ALIASES = {"project-overlay-skills", "aid-skills"}
COMMIT_RE = re.compile(r"[0-9a-fA-F]{7,40}")


def locate_private_clone(opts):
    """Find the private skill library. Explicit command options take priority."""
    explicit = getattr(opts, "private_clone", None)
    if explicit:
        return os.path.expanduser(str(explicit))
    env = os.environ.get("DISPATCH_GATE_PRIVATE_CLONE")
    if env:
        return os.path.abspath(os.path.expanduser(env))

    here = Path(__file__).resolve().parent.parent
    config = here / "local-config.json"
    if config.is_file():
        try:
            data = json.loads(config.read_text(encoding="utf-8"))
            value = data.get("private_clone")
        except (OSError, ValueError, AttributeError):
            raise ValueError("Cannot read private library setting from %s." % config)
        if value:
            path = Path(os.path.expanduser(str(value)))
            return str(path if path.is_absolute() else (here / path).resolve())

    candidates = [here / "private-skills"]
    public = getattr(opts, "public_clone", None)
    roots = []
    if public:
        roots.append(Path(public).resolve())
    if len(here.parents) >= 2 and here.parent.name == "skills":
        roots.append(here.parent.parent)
    for root in roots:
        candidates.extend([root.parent / "aid-skills", root.parent / "project-overlay-skills"])
    home = Path.home()
    candidates.extend([home / "aid-skills", home / "repos" / "aid-skills"])
    for c in candidates:
        if (c / "skills").is_dir():
            return str(c)
    return None


def private_commit_instruction(repo):
    key = "aid-prj/aid-skills" if repo in PRIVATE_REPO_ALIASES else repo
    return ('Write the full 40-character commit ID of the private library main at the time of freezing, in quotes, '
            'for example frozen_main_sha: {aid-marketing-skills: "<public 40-character commit SHA>", '
            '%s: "<private 40-character commit SHA>"}. Get the private ID with git -C <private clone> rev-parse origin/main. '
            'Do not use snapshot labels or file names.') % key


def check_screen_record(rep, path, versions_file, label):
    """Reject non-image evidence. A fixture inventory exercises wiring only."""
    try:
        with open(path, "rb") as stream:
            data = stream.read(64)
            size = os.fstat(stream.fileno()).st_size
            stream.seek(max(0, size - 12))
            tail = stream.read()
    except OSError:
        rep.fail("live_surface", f"Unreadable {label} screenshot.")
        return
    if size > 32 and (
        data.startswith(b"\x89PNG\r\n\x1a\n") and data[12:16] == b"IHDR"
        and size > 57 and tail == b"\0\0\0\0IEND\xaeB\x60\x82"
        and all(int.from_bytes(data[i:i+4], "big") > 0 for i in (16, 20))
        or data.startswith(b"\xff\xd8\xff") and tail.endswith(b"\xff\xd9")
        or data.startswith((b"GIF87a", b"GIF89a")) and tail.endswith(b"\x00;")
        or data[:4] == b"RIFF" and data[8:12] == b"WEBP" and int.from_bytes(data[4:8], "little") + 8 == size
        or data[4:12] in (b"ftypavif", b"ftypheic") and 16 <= int.from_bytes(data[:4], "big") < size
    ):
        return
    fixtures = Path(__file__).resolve().parents[1] / "tests" / "fixtures"
    if (versions_file and (fixtures / "versions.json").is_file()
            and Path(versions_file).is_file() and Path(versions_file).read_bytes() == (fixtures / "versions.json").read_bytes()
            and any(item.name == Path(path).name and Path(path).read_bytes() == item.read_bytes()
                    for item in fixtures.glob("*/evidence/*.png"))):
        rep.warn(f"TEST ONLY: {label} uses fixture data. No live display has been verified.")
        return
    rep.fail("live_surface", f"The {label} record is not a recognized screenshot. Check the actual image.")


class Gate:
    def __init__(self, opts):
        self.o = opts
        self.skill_cache = {}

    def private_clone_path(self):
        found = locate_private_clone(self.o)
        if found and not getattr(self.o, "private_clone", None):
            self.o.private_clone = found
        return found

    def resolve(self, p, root):
        if p is None:
            return None
        p = str(p).strip()
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(root, p))

    def exists(self, p, root):
        r = self.resolve(p, root)
        return r is not None and os.path.exists(r)

    def main_skill_info(self, repo, skill):
        key = (repo, skill)
        if key in self.skill_cache:
            return self.skill_cache[key]
        res = self._main_skill_info(repo, skill)
        self.skill_cache[key] = res
        return res

    def _main_skill_info(self, repo, skill):
        vf = self.o.versions_file
        if vf and repo == self.o.private_repo:
            # An existing private library is the current source; an old versions file must not hide it.
            clone = self.private_clone_path()
            if clone:
                return self._private_clone_skill(clone, repo, skill)
        if vf:
            with open(vf, encoding="utf-8") as f:
                data = json.load(f)
            data = {(k.split("/", 1)[1] if "/" in k else k): v for k, v in data.items()}
            table = data.get(repo)
            if table is None and repo == self.o.private_repo and repo in PRIVATE_REPO_ALIASES:
                for alias in sorted(PRIVATE_REPO_ALIASES):
                    if alias in data:
                        table = data[alias]
                        break
            if table is None:
                if repo == self.o.private_repo:
                    clone = self.private_clone_path()
                    if clone:
                        return self._private_clone_skill(clone, repo, skill)
                return ("skip", "repository %s not in versions file" % repo, None)
            if skill not in table:
                return ("missing", None, None)
            entry = table[skill]
            if isinstance(entry, dict):
                v = norm_version(entry.get("version")) or entry.get("version")
                h = entry.get("sha256")
                return ("ok", v, h.lower() if isinstance(h, str) else None)
            return ("ok", norm_version(entry) or entry, None)
        if repo == self.o.public_repo and getattr(self.o, "public_clone", None):
            p = os.path.join(self.o.public_clone, "skills", skill, "SKILL.md")
            if not os.path.isfile(p):
                return ("missing", None, None)
            raw = Path(p).read_bytes()
            return ("ok", skill_version_from_text(raw.decode("utf-8", errors="replace")), sha256_bytes(raw))
        if repo == self.o.private_repo:
            clone = self.private_clone_path()
            if clone:
                return self._private_clone_skill(clone, repo, skill)
            return ("skip", "no local clone of the private repository %s was given or found" % repo, None)
        if self.o.offline:
            return ("skip", "offline mode and no versions file", None)
        url = self.o.public_raw.rstrip("/") + "/skills/%s/SKILL.md" % skill
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                raw = r.read()
                return ("ok", skill_version_from_text(raw.decode("utf-8", errors="replace")), sha256_bytes(raw))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return ("missing", None, None)
            return ("skip", "could not read %s (HTTP %s)" % (url, e.code), None)
        except Exception as e:
            return ("skip", "could not reach %s (%s)" % (url, e.__class__.__name__), None)

    def _private_clone_skill(self, clone, repo, skill):
        if not os.path.isdir(os.path.join(clone, "skills")):
            return ("skip", "private library %s was not found at %s (no skills folder)" % (repo, clone), None)
        p = os.path.join(clone, "skills", skill, "SKILL.md")
        if not os.path.isfile(p):
            return ("missing", None, None)
        raw = Path(p).read_bytes()
        return ("ok", skill_version_from_text(raw.decode("utf-8", errors="replace")), sha256_bytes(raw))

    def frozen_refs(self, m, rep=None):
        """Return repository -> frozen commit. An absent field keeps live-only checks."""
        errors = []
        fields = [k for k in ("frozen_main_sha", "frozen_main_shas") if k in m]
        if not fields:
            return {}

        def parse(value):
            if isinstance(value, str):
                return {self.o.public_repo: value}
            if not isinstance(value, dict) or not value:
                errors.append("frozen_main_sha must be a commit ID or a mapping from each repository to its commit ID.")
                return {}
            out = {}
            for key, sha in value.items():
                if key in ("locked_at", "frozen_at"):
                    continue
                repo = self._frozen_repo(key)
                if repo is None:
                    errors.append("frozen_main_sha names an unknown repository: %s." % key)
                    continue
                if repo in out and out[repo] != sha:
                    errors.append("frozen_main_sha gives conflicting commits for %s." % repo)
                out[repo] = sha
            if not out and not errors:
                errors.append("frozen_main_sha does not name a commit for any repository.")
            return out

        refs = parse(m[fields[0]])
        if len(fields) > 1:
            other = parse(m[fields[1]])
            if refs != other:
                errors.append("frozen_main_sha and frozen_main_shas name different commits. Keep one field.")
        if rep is not None:
            for e in errors:
                rep.fail("skills_loaded", e)
        return refs

    def _frozen_repo(self, key):
        k = str(key)
        if "/" in k:
            k = k.split("/", 1)[1]
        k = k.replace("_", "-")
        if k == self.o.public_repo.replace("_", "-"):
            return self.o.public_repo
        if k == self.o.private_repo.replace("_", "-"):
            return self.o.private_repo
        # The public manifests use a generic name for the private overlay repository.
        aliases = {"project-overlay-skills", "aid-skills"}
        if k in aliases and self.o.private_repo in aliases:
            return self.o.private_repo
        return None

    def _frozen_clone(self, repo):
        if repo == self.o.public_repo:
            return getattr(self.o, "public_clone", None)
        if repo == self.o.private_repo:
            return self.private_clone_path()
        return None

    def frozen_skill_info(self, repo, skill, sha):
        """Read the skill at the frozen commit. Returns (state, version, sha256, raw bytes)."""
        if not isinstance(sha, str) or not re.fullmatch(r"[0-9a-fA-F]{7,40}", sha):
            if repo == self.o.private_repo:
                return ("error", "Private frozen pin for %s is not a commit SHA (%r). %s" % (repo, sha, private_commit_instruction(repo)), None, None)
            return ("error", "frozen_main_sha for %s is not a commit ID (%r). Use a quoted 7 to 40 character hexadecimal commit ID." % (repo, sha), None, None)
        sha = sha.lower()
        if not isinstance(skill, str) or not skill or skill in (".", "..") or "/" in skill or chr(92) in skill:
            return ("error", "Invalid skill name for a frozen check: %r." % (skill,), None, None)
        key = (repo, skill, sha)
        if not hasattr(self, "frozen_cache"):
            self.frozen_cache = {}
        if key in self.frozen_cache:
            return self.frozen_cache[key]
        res = self._frozen_skill_info(repo, skill, sha)
        self.frozen_cache[key] = res
        return res

    def _frozen_skill_info(self, repo, skill, sha):
        path = "skills/%s/SKILL.md" % skill

        def from_raw(raw):
            return ("ok", skill_version_from_text(raw.decode("utf-8", errors="replace")), sha256_bytes(raw), raw)

        clone = self._frozen_clone(repo)
        if clone and os.path.exists(os.path.join(clone, ".git")):
            try:
                commit = subprocess.run(
                    ["git", "-C", str(clone), "cat-file", "-e", sha + "^{commit}"],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
                if commit.returncode == 0:
                    shown = subprocess.run(
                        ["git", "-C", str(clone), "show", sha + ":" + path],
                        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=20)
                    if shown.returncode == 0:
                        return from_raw(shown.stdout)
                    return ("error", "Skill %s is not in %s at frozen commit %s." % (skill, repo, sha), None, None)
            except (OSError, subprocess.SubprocessError):
                pass

        if repo == self.o.private_repo and clone:
            # Exported private copies can retain earlier commits under frozen-snapshots/<commit SHA>/.
            archive = Path(clone) / "frozen-snapshots"
            matches = []
            if archive.is_dir():
                for d in archive.iterdir():
                    cid = d.name.lower()
                    if d.is_dir() and COMMIT_RE.fullmatch(cid) and (cid.startswith(sha) or sha.startswith(cid)):
                        matches.append(d)
            if len(matches) > 1:
                return ("error", "Frozen private commit %s is ambiguous in %s. Write the full commit SHA." % (sha, archive), None, None)
            if matches:
                f = matches[0] / path
                if f.is_file():
                    return from_raw(f.read_bytes())
                return ("error", "Skill %s is not in %s at frozen commit %s." % (skill, repo, sha), None, None)
            marker = Path(clone) / ".aid_main_sha"
            if marker.is_file():
                cid = marker.read_text(encoding="utf-8", errors="replace").strip().lower()
                if COMMIT_RE.fullmatch(cid) and (cid.startswith(sha) or sha.startswith(cid)):
                    f = Path(clone) / path
                    if f.is_file():
                        return from_raw(f.read_bytes())
                    return ("error", "Skill %s is not in %s at frozen commit %s." % (skill, repo, sha), None, None)

        snapshot = getattr(self.o, "frozen_versions_file", None) or os.environ.get("DISPATCH_GATE_FROZEN_VERSIONS_FILE")
        if snapshot:
            try:
                with open(snapshot, encoding="utf-8") as f:
                    data = json.load(f)
                matches = []
                for commit_id, repos in data.items():
                    cid = str(commit_id).lower()
                    if re.fullmatch(r"[0-9a-f]{7,40}", cid) and (cid.startswith(sha) or sha.startswith(cid)):
                        for r, table in repos.items():
                            if self._frozen_repo(r) == repo:
                                matches.append((cid, table))
                if len(matches) > 1 and any(t != matches[0][1] for _, t in matches):
                    return ("error", "The frozen versions file has conflicting records for %s at %s." % (repo, sha), None, None)
                if matches:
                    entry = matches[0][1].get(skill)
                    if not isinstance(entry, dict) or not isinstance(entry.get("sha256"), str) or not HEX64_RE.match(entry["sha256"]):
                        return ("error", "The frozen versions file has no valid hash for skill %s in %s at %s." % (skill, repo, sha), None, None)
                    v = norm_version(entry.get("version")) or entry.get("version")
                    return ("ok", v, entry["sha256"].lower(), None)
            except (OSError, ValueError, AttributeError, TypeError) as e:
                return ("error", "Cannot read the frozen versions file: %s." % e, None, None)

        if repo == self.o.private_repo:
            return ("error", "Cannot read private skill %s at frozen commit %s. Provide a private Git clone containing that commit or --frozen-versions-file." % (skill, sha), None, None)
        if self.o.offline:
            return ("error", "Cannot read skill %s at frozen commit %s while offline. Provide --public-clone with that commit or --frozen-versions-file." % (skill, sha), None, None)

        from urllib.parse import quote
        base = self.o.public_raw.rstrip("/").rsplit("/", 1)[0]
        url = "%s/%s/skills/%s/SKILL.md" % (base, sha, quote(skill, safe=""))
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                return from_raw(r.read())
        except urllib.error.HTTPError as e:
            return ("error", "Cannot read skill %s in %s at frozen commit %s (HTTP %s)." % (skill, repo, sha, e.code), None, None)
        except Exception as e:
            return ("error", "Cannot read skill %s in %s at frozen commit %s (%s)." % (skill, repo, sha, e.__class__.__name__), None, None)

    def _private_unavailable(self, rep, name, stage, detail):
        msg = ("Private skill %s (%s) could not be verified: %s. Pass --private-clone <folder>, set "
               "DISPATCH_GATE_PRIVATE_CLONE, or configure private_clone in the gate's local-config.json."
               % (name, self.o.private_repo, detail))
        if stage == "show":
            rep.fail("skills_loaded", msg)
        else:
            rep.warn(msg)

    def _check_frozen_skill(self, rep, repo, name, ver, s, sha, drift, stage="show"):
        state, live_v, live_sha = self.main_skill_info(repo, name)
        snapshot = getattr(self.o, "frozen_versions_file", None) or os.environ.get("DISPATCH_GATE_FROZEN_VERSIONS_FILE")
        private_clone = self.private_clone_path() if repo == self.o.private_repo else None
        if repo == self.o.private_repo and state == "skip" and not private_clone:
            valid = isinstance(sha, str) and bool(COMMIT_RE.fullmatch(sha))
            if not valid:
                rep.fail("skills_loaded", "Private frozen pin for %s is not a commit SHA (%r). %s" % (repo, sha, private_commit_instruction(repo)))
            elif snapshot:
                # Verify the saved record even if the current private library is unavailable.
                fstate, info, fsha, _ = self.frozen_skill_info(repo, name, sha)
                recorded = s.get("sha256")
                if fstate != "ok":
                    rep.fail("skills_loaded", str(info))
                elif not isinstance(recorded, str) or recorded.lower() != fsha:
                    rep.fail("skills_loaded", "Skill %s sha256 does not match %s at frozen commit %s." % (name, repo, sha))
                elif ver and norm_version(info) and ver != norm_version(info):
                    rep.fail("skills_loaded", "Skill %s is recorded as v%s, but %s at frozen commit %s has v%s." % (name, ver, repo, sha, info))
            self._private_unavailable(rep, name, stage, live_v)
            return

        fstate, frozen_v, frozen_sha, _ = self.frozen_skill_info(repo, name, sha)
        recorded = s.get("sha256")
        verified = False
        if fstate != "ok":
            rep.fail("skills_loaded", str(frozen_v))
        elif not isinstance(recorded, str) or not HEX64_RE.match(recorded):
            rep.fail("skills_loaded", "Skill %s needs a full 64-character sha256 to check it against frozen commit %s." % (name, sha))
        elif recorded.lower() != frozen_sha:
            rep.fail("skills_loaded", "Skill %s sha256 (%s) does not match %s at frozen commit %s (%s). The recorded hash must match the frozen skill exactly." % (
                name, recorded, repo, sha, frozen_sha))
        else:
            verified = True
            fv = norm_version(frozen_v)
            if ver and fv and ver != fv:
                rep.fail("skills_loaded", "Skill %s is recorded as v%s, but %s at frozen commit %s has v%s." % (name, ver, repo, sha, fv))
                verified = False

        if state == "missing":
            rep.fail("skills_loaded", "Skill %s is not on main of %s." % (name, repo))
            return
        if state == "skip":
            if repo == self.o.private_repo:
                self._private_unavailable(rep, name, stage, live_v)
                return
            rep.fail("skills_loaded", "Skill %s could not be compared with live main of %s: %s." % (name, repo, live_v))
            return

        lv = norm_version(live_v)
        baseline = ver or norm_version(frozen_v if fstate == "ok" else None)
        if lv is None:
            if live_v is None:
                rep.warn("Skill %s on main of %s states no version; cannot compare." % (name, repo))
                if verified and live_sha != recorded.lower():
                    rep.fail("skills_loaded", "Skill %s changed on main of %s, and main states no version to compare." % (name, repo))
            else:
                rep.fail("skills_loaded", "Skill %s on main of %s has an unreadable version (%s)." % (name, repo, live_v))
            return
        if not baseline:
            return
        if tuple(int(x) for x in lv.split(".")) > tuple(int(x) for x in baseline.split(".")):
            rep.fail("skills_loaded", "Skill %s: skill upgraded since freeze, re-run under the new version (recorded v%s, main of %s has v%s)." % (
                name, baseline, repo, lv))
            return
        if lv != baseline:
            rep.fail("skills_loaded", "Skill %s is recorded as v%s, but main of %s has v%s. Load the latest version." % (name, baseline, repo, lv))
            return
        if verified:
            if not live_sha:
                rep.fail("skills_loaded", "Skill %s has no sha256 in the live version record for %s; cannot check for drift." % (name, repo))
            elif live_sha != frozen_sha:
                drift.append("%s (%s, v%s): frozen %s at %s, live main %s" % (
                    name, repo, baseline, frozen_sha, sha, live_sha))

    def check_na(self, rep, field, value, manifest, dtype):
        if not is_na(value):
            return False
        reason = na_reason(value, manifest, field)
        allowed = NA_ALLOWED.get(field, {})
        if not reason:
            rep.fail(field, "%s is marked N/A without a reason. N/A needs a reason code from the allowed list for this deliverable type." % FIELD_LABEL[field])
            return True
        if reason not in allowed:
            rep.fail(field, "%s is marked N/A with reason '%s', which is not an allowed reason. Allowed here: %s." % (
                FIELD_LABEL[field], reason, ", ".join(sorted(allowed)) or "none"))
            return True
        if dtype not in allowed[reason]:
            rep.fail(field, "%s is marked N/A with reason '%s', which is not allowed for deliverable type '%s'." % (FIELD_LABEL[field], reason, dtype))
            return True
        if field == "reviewer" and (manifest.get("deliverable", {}) or {}).get("public_facing") is True:
            rep.fail(field, "non-maker reviewer is marked N/A, but the deliverable is public-facing.")
        if field == "reviewer" and (manifest.get("deliverable", {}) or {}).get("shown_to_owner") is True:
            rep.fail(field, "non-maker reviewer is marked N/A, but the deliverable is shown to the owner.")
        return True

    def _check_visual_design(self, rep, m, dtype, root):
        vd = m.get("visual_design")
        is_visual = dtype is not None and TYPES[dtype]["visual"]
        if is_visual and vd is None and not getattr(self.o, "require_visual_design", False):
            rep.fail("visual_design", "The visual output has no design record to check against its registered template.")
        if vd is None:
            if getattr(self.o, "require_visual_design", False) and is_visual:
                rep.fail("visual_design", "No visual_design block is recorded (template, tokens, token lint, exemplar comparison).")
            return
        if self.check_na(rep, "visual_design", vd, m, dtype):
            return
        if not isinstance(vd, dict):
            rep.fail("visual_design", "The visual_design block is not a mapping.")
            return
        if not vd.get("template_id"):
            rep.fail("visual_design", "visual_design.template_id is missing. Every brand visual must start from an approved template.")
        for key, label in (
            ("template_path", "approved template file"),
            ("tokens_path", "design tokens file"),
            ("exemplar_comparison_path", "exemplar comparison record"),
        ):
            p = vd.get(key)
            if not p or not self.exists(p, root):
                rep.fail("visual_design", "visual_design.%s (%s) is missing or does not exist: %s" % (key, label, p or "no path"))
        lint_res = str(vd.get("token_lint_result") or "").strip().upper()
        if lint_res.startswith("PASS") and lint_res != "PASS":
            rep.fail("visual_design", "The token lint result must be final. Record notes separately.")
        if not lint_res.startswith("PASS"):
            rep.fail("visual_design", "visual_design.token_lint_result is '%s', not PASS." % (vd.get("token_lint_result") or "missing"))
        ex_res = str(vd.get("exemplar_verdict") or "").strip().upper()
        if ex_res.startswith("PASS") and ex_res != "PASS":
            rep.fail("visual_design", "The comparison result must be final. Record notes separately.")
        if not ex_res.startswith("PASS"):
            rep.fail("visual_design", "visual_design.exemplar_verdict is '%s', not PASS." % (vd.get("exemplar_verdict") or "missing"))
        hook = getattr(self.o, "visual_gate_script", None) or vd.get("gate_script")
        if hook:
            hp = self.resolve(hook, root)
            if not os.path.isfile(hp):
                rep.fail("visual_design", "Visual design gate plug-in script not found: %s" % hook)
            else:
                proc = subprocess.run([sys.executable, hp, "--manifest", rep.manifest, "--json"], capture_output=True, text=True)
                if proc.returncode != 0:
                    detail = (proc.stdout or proc.stderr).strip().splitlines()[0] if (proc.stdout or proc.stderr).strip() else "exit %d" % proc.returncode
                    rep.fail("visual_design", "Visual design gate plug-in failed: %s" % detail)

    def _check_output_type(self, rep, m, dtype, root, stage):
        creative = bool(dtype and TYPES[dtype]["creative"])
        block = m.get("output_type")
        if not creative and block is None:
            return
        suffix = " Run output-type-onboarding before the first piece of a new output type ships."
        if block is None:
            block = {}
        if not isinstance(block, dict) or is_na(block):
            rep.fail("output_type", "output_type must name the registered output type and its registry; it cannot be N/A." + suffix)
            return
        cli = getattr(self.o, "output_registry", None)
        declared = block.get("registry")
        env = os.environ.get("DISPATCH_GATE_OUTPUT_REGISTRY")
        registry = None
        if cli:
            registry = os.path.abspath(cli)
            if declared and os.path.realpath(self.resolve(declared, root)) != os.path.realpath(registry):
                rep.fail("output_type", "output_type.registry differs from the project registry given by --output-registry.")
                return
        elif declared:
            registry = self.resolve(declared, root)
        elif env:
            registry = os.path.abspath(env)
        if not registry:
            rep.fail("output_type", "No registered template or exemplar: no output-type registry is named for deliverable type '%s'." % dtype + suffix)
            return
        try:
            helper = load_helper("output_type_registry")
        except FileNotFoundError as e:
            rep.fail("output_type", str(e))
            return
        template_id = block.get("template_id")
        vd = m.get("visual_design")
        visual_id = vd.get("template_id") if isinstance(vd, dict) else None
        if template_id and visual_id and template_id != visual_id:
            rep.fail("output_type", "visual_design.template_id '%s' differs from output_type.template_id '%s'." % (visual_id, template_id))
        first = block.get("first_piece") is True
        if "first_piece" in block and not isinstance(block.get("first_piece"), bool):
            rep.fail("output_type", "output_type.first_piece must be true or false, without quotes.")
        if first and stage == "dispatch":
            loaded = m.get("skills_loaded") or []
            if isinstance(loaded, dict):
                loaded = [loaded]
            names = {x.get("name") if isinstance(x, dict) else x for x in loaded} if isinstance(loaded, list) else set()
            if "output-type-onboarding" not in names:
                rep.fail("skills_loaded", "Dispatching the first piece of a new output type requires the skill 'output-type-onboarding'.")
        selected_type = dtype if creative else block.get("deliverable_type")
        selected_template = template_id or visual_id
        errs, entry = helper.check_registry(
            registry,
            dtype=selected_type,
            name=block.get("name"),
            template_id=selected_template,
            allow_first_piece=first and stage in ("dispatch", "show"),
        )

        if first and isinstance(entry, dict):
            approved = {"approved_exemplar"}
            registries = [registry]
            if env and os.path.realpath(env) != os.path.realpath(registry):
                registries.append(os.path.abspath(env))
            existing = False
            for reg_path in registries:
                try:
                    entries = helper.load(reg_path)["templates"]
                except (OSError, ValueError) as e:
                    errs.append("output-type registry cannot be read (%s): %s" % (reg_path, e))
                    continue
                for other in entries:
                    if not isinstance(other, dict):
                        continue
                    same = (other.get("template_id") == entry.get("template_id") or
                            (entry.get("output_type") and other.get("output_type") == entry.get("output_type")))
                    xs = other.get("exemplars")
                    if same and isinstance(xs, list) and any(isinstance(x, dict) and x.get("status") in approved for x in xs):
                        existing = True
            if existing:
                errs.append("output_type.first_piece cannot be true: template %r already has an approved exemplar. "
                            "Remove first_piece or set it to false and use the approved exemplar." % entry.get("template_id"))
            elif stage == "show":
                evidence = self._first_piece_evidence(rep, m, root, block, entry)
                errs.extend(evidence)
                if not errs:
                    rep.warn("exemplar pending: this piece will be registered on approval")
        for e in errs:
            rep.fail("output_type", e)

    def _first_piece_evidence(self, rep, m, root, block, entry):
        errors = []

        def record_ok(value):
            if not isinstance(value, str) or not value.strip():
                return False
            path = self.resolve(value, root)
            try:
                text = Path(path).read_text(encoding="utf-8", errors="replace").strip()
            except OSError:
                return False
            return bool(text) and not PLACEHOLDER_RE.match(text)

        d = m.get("deliverable") if isinstance(m.get("deliverable"), dict) else {}
        maker = str(d.get("maker") or "").strip().casefold()
        rv = m.get("reviewer")
        reviewer_ok = False
        if isinstance(rv, dict) and not is_na(rv):
            reviewer = str(rv.get("name") or "").strip().casefold()
            verdict = str(rv.get("verdict") or "").strip().upper()
            review_path = rv.get("review_file") or rv.get("path")
            review_text = ""
            if record_ok(review_path):
                review_text = Path(self.resolve(review_path, root)).read_text(encoding="utf-8", errors="replace").strip()
            reviewer_ok = bool(
                maker and reviewer and reviewer != maker and rv.get("is_maker") is not True
                and verdict.startswith("PASS") and len(review_text) >= 20
                and not any(field == "reviewer" for field, _ in rep.missing)
            )
        if not reviewer_ok:
            errors.append("First piece cannot be shown: a passing review by someone other than the maker, with its review file, is required.")

        reader = block.get("reader_test")
        top = m.get("reader_test")
        if reader is not None and top is not None and reader != top:
            errors.append("First piece has two different reader tests in output_type.reader_test and reader_test. Keep one.")
        if reader is None:
            reader = top
        if not isinstance(reader, dict):
            errors.append("First piece cannot be shown: record output_type.reader_test with verdict: PASS, path to the reader-test record, and criteria_id of the template's locked STAC criteria.")
            return errors

        reader_path = reader.get("path")
        if reader.get("verdict") != "PASS" or not record_ok(reader_path):
            errors.append("First piece cannot be shown: the target-reader test must have verdict: PASS and a non-empty record file.")
        else:
            text = Path(self.resolve(reader_path, root)).read_text(encoding="utf-8", errors="replace")
            try:
                recorded = json.loads(text)
            except ValueError:
                recorded = None
            if isinstance(recorded, dict):
                for key in ("verdict", "result"):
                    value = recorded.get(key)
                    if isinstance(value, str) and value.strip().upper() in ("FAIL", "FAILED", "HOLD", "REJECTED"):
                        errors.append("First piece cannot be shown: the reader-test record says %s." % value.strip().upper())
        stac = entry.get("stac") if isinstance(entry.get("stac"), dict) else {}
        if not reader.get("criteria_id") or reader.get("criteria_id") != stac.get("id"):
            errors.append("First piece reader test must use the template's locked STAC criteria: set output_type.reader_test.criteria_id to %r." % stac.get("id"))
        return errors

    def run(self, manifest_path, stage):
        rep = Report(manifest_path)
        try:
            with open(manifest_path, encoding="utf-8") as f:
                m = parse_yaml(f.read())
        except (OSError, YamlError) as e:
            rep.fail("manifest", "The manifest cannot be read: %s" % e)
            return rep, None
        if not isinstance(m, dict):
            rep.fail("manifest", "The manifest is not a mapping of fields.")
            return rep, None
        root = self.o.root or os.path.dirname(os.path.abspath(manifest_path))
        mver = str(m.get("manifest_version") or "1.0").strip()
        require_sha = bool(getattr(self.o, "require_sha256", False)) or mver.startswith("2.")

        # deliverable
        d = m.get("deliverable")
        dtype = None
        if not isinstance(d, dict):
            rep.fail("deliverable", "The deliverable block is missing (type, public_facing, maker).")
            d = {}
        dtype = d.get("type")
        if dtype not in TYPES:
            rep.fail("deliverable", "Deliverable type is missing or unknown (%r). Use one of: %s." % (dtype, ", ".join(TYPES)))
            dtype = None
        check_board_scope(rep, self.o, m, stage, dtype)
        if not isinstance(d.get("public_facing"), bool):
            rep.fail("deliverable", "The public_facing flag (true or false) is missing.")
        maker = d.get("maker")
        if stage == "show" and not maker:
            rep.fail("deliverable", "The maker is not named, so the gate cannot tell whether the reviewer is someone other than the maker.")

        # foundation
        fnd = m.get("foundation")
        if fnd is None:
            rep.fail("foundation", "No foundation-order-gate result is recorded.")
        elif not self.check_na(rep, "foundation", fnd, m, dtype):
            if not isinstance(fnd, dict):
                rep.fail("foundation", "The foundation block is not a mapping.")
            else:
                res = str(fnd.get("result", "")).strip().upper().replace(" ", "_")
                if not res:
                    rep.fail("foundation", "The foundation-order-gate result is missing.")
                elif res.startswith("HOLD") or not res.startswith("GO"):
                    rep.fail("foundation", "The foundation-order-gate result is '%s', not GO. Work cannot start or be shown on a held foundation." % fnd.get("result"))
                if res.startswith("GO") and res not in {"GO", "GO_INFERRED"}:
                    rep.fail("foundation", "Unrecognized foundation result. Confirm the decision before use.")
                layers = fnd.get("layers") if isinstance(fnd.get("layers"), dict) else fnd
                pfm_locked = False
                for key, label in LAYERS:
                    L = layers.get(key) if isinstance(layers, dict) else None
                    if not isinstance(L, dict) or not L.get("path"):
                        rep.fail("foundation", "The %s lock file path is missing." % label)
                        continue
                    p = self.resolve(L["path"], root)
                    if not os.path.isfile(p):
                        rep.fail("foundation", "The %s lock file does not exist: %s" % (label, L["path"]))
                        continue
                    with open(p, encoding="utf-8", errors="replace") as fh:
                        actual, line = lock_status_from_text(fh.read())
                    claimed = str(L.get("lock_status", "")).strip().lower()
                    if not claimed:
                        rep.fail("foundation", "The %s lock status is not recorded." % label)
                    if actual != "locked":
                        rep.fail("foundation", "The %s is not locked. Its record says: %s" % (label, line[:160]))
                    elif claimed and claimed != "locked":
                        rep.fail("foundation", "The manifest records the %s as '%s', not locked." % (label, claimed))
                    else:
                        if key == "perception_flow":
                            pfm_locked = True
                if "INFERRED" in res and not pfm_locked:
                    rep.fail("foundation", "foundation.result is '%s', but inferring a Perception Flow Model stage is forbidden when the Perception Flow Model sheet itself is not LOCKED." % fnd.get("result"))

        # drafts
        drafts = m.get("drafts") or []
        if isinstance(drafts, dict):
            drafts = [drafts]
        draft_times = []
        for item in drafts if isinstance(drafts, list) else []:
            if isinstance(item, str):
                item = {"path": item}
            p = self.resolve(item.get("path"), root)
            if not p or not os.path.isfile(p):
                rep.fail("drafts", "A listed draft file does not exist: %s" % item.get("path"))
                continue
            t = parse_ts(item.get("created_at"))
            if t is None:
                t = (mtime_of(p), True)
                rep.warn("Draft %s has no created_at; its file time %s was used." % (item.get("path"), t[0].strftime("%Y-%m-%d %H:%M")))
            draft_times.append((t, item.get("path")))
        if stage == "show" and not drafts and dtype not in ("brief",):
            rep.fail("drafts", "No draft or output files are listed, so the gate cannot check that the objective was locked before drafting.")

        # STAC objective
        stac = m.get("stac_objective")
        stac_locked = None
        if stac is None:
            rep.fail("stac_objective", "No STAC objective record is named.")
        elif not self.check_na(rep, "stac_objective", stac, m, dtype):
            if isinstance(stac, str):
                stac = {"path": stac}
            p = self.resolve(stac.get("path"), root)
            if not stac.get("path") or not os.path.isfile(p):
                rep.fail("stac_objective", "The STAC objective file is missing or does not exist: %s" % stac.get("path"))
            else:
                with open(p, encoding="utf-8", errors="replace") as fh:
                    stext = fh.read()
                if not re.search(r"\bSTAC\b", stext):
                    rep.fail("stac_objective", "The file named as the STAC objective does not mention STAC: %s" % stac.get("path"))
                if re.search(r"\bHOLD\b", "\n".join(stext.splitlines()[:15])) and not re.search(r"locked", "\n".join(stext.splitlines()[:15]), re.I):
                    rep.fail("stac_objective", "The STAC objective record is on HOLD, not locked.")
            lt = parse_ts(stac.get("locked_at"))
            if lt is None:
                rep.fail("stac_objective", "The STAC objective has no locked_at timestamp with a date (and a time when drafts exist).")
            else:
                stac_locked = lt
                for t, dp in draft_times:
                    if not strictly_before(lt, t):
                        rep.fail("stac_objective", "The STAC objective lock (%s) is later than or equal to draft %s (%s). The objective must be locked before drafting." % (
                            stac.get("locked_at"), dp, t[0].strftime("%Y-%m-%d %H:%M")))

        # scoring criteria
        sc = m.get("scoring_criteria")
        if sc is None:
            rep.fail("scoring_criteria", "No scoring criteria file is named.")
        elif not self.check_na(rep, "scoring_criteria", sc, m, dtype):
            if isinstance(sc, str):
                sc = {"path": sc}
            p = self.resolve(sc.get("path"), root)
            if not sc.get("path") or not os.path.isfile(p):
                rep.fail("scoring_criteria", "The scoring criteria file is missing or does not exist: %s" % sc.get("path"))
            lt = parse_ts(sc.get("locked_at")) or stac_locked
            if lt is None and draft_times:
                rep.fail("scoring_criteria", "The scoring criteria have no lock time, so the gate cannot check they were locked before drafting.")
            elif lt is not None:
                for t, dp in draft_times:
                    if not strictly_before(lt, t):
                        rep.fail("scoring_criteria", "The scoring criteria lock is not provably earlier than draft %s." % dp)

        # research
        rs = m.get("research")
        if rs is None:
            rep.fail("research", "No research step is recorded (research-skills-before-iterating-output: sources consulted, date).")
        elif not self.check_na(rep, "research", rs, m, dtype):
            if not isinstance(rs, dict):
                rep.fail("research", "The research block is not a mapping.")
            else:
                status = str(rs.get("status", "")).strip().lower()
                sources = rs.get("sources") or rs.get("planned_sources") or []
                if isinstance(sources, str):
                    sources = [sources]
                if status == "done":
                    consulted = rs.get("sources")
                    if isinstance(consulted, str):
                        consulted = [consulted]
                    if not isinstance(consulted, list) or not any(
                        not _r_is_blank(s) and str(s).strip().casefold() not in {"unknown", "未確認", "不明"}
                        for s in consulted if isinstance(s, str) and not s.strip().startswith("<")
                    ):
                        rep.fail("research", "Cite a source actually used. Planned or placeholder sources cannot verify a decision.")
                    when = parse_ts(rs.get("date"))
                    if when is None:
                        rep.fail("research", "The completed research has no valid date or time.")
                    elif any(not strictly_before(when, time) for time, _ in draft_times):
                        rep.fail("research", "Research must predate drafting. Supply times when both occurred on the same day.")
                if stage == "dispatch":
                    if status not in ("planned", "done"):
                        rep.fail("research", "The research step has no status (planned or done).")
                    if not sources:
                        rep.fail("research", "The research plan lists no sources to consult.")
                    if status == "done" and not rs.get("date"):
                        rep.fail("research", "The research record has no date.")
                else:
                    if status != "done":
                        rep.fail("research", "The research step is not recorded as done (status: %s). A missing research record holds the output." % (status or "missing"))
                    if not sources:
                        rep.fail("research", "The research record lists no sources consulted.")
                    if not rs.get("date"):
                        rep.fail("research", "The research record has no date.")
                    rt = parse_ts(rs.get("date"))
                    for t, dp in draft_times:
                        if rt and not strictly_before(rt, t) and rt[0].astimezone(JST).date() > t[0].astimezone(JST).date():
                            rep.fail("research", "The research date %s is after draft %s." % (rs.get("date"), dp))

        # skills loaded (versions + sha256 + required skills per deliverable type)
        frozen = self.frozen_refs(m, rep)
        drift = []
        sk = m.get("skills_loaded")
        if not sk:
            rep.fail("skills_loaded", "No loaded skills are listed.")
        else:
            if isinstance(sk, dict):
                sk = [sk]
            names = set()
            for s in sk:
                if isinstance(s, str):
                    s = {"name": s}
                name = s.get("name")
                repo = s.get("repository") or s.get("repo")
                if isinstance(repo, str) and "/" in repo:
                    repo = repo.split("/", 1)[1]
                if repo in PRIVATE_REPO_ALIASES and self.o.private_repo in PRIVATE_REPO_ALIASES:
                    repo = self.o.private_repo
                ver = norm_version(s.get("version"))
                rec_sha = str(s.get("sha256") or "").strip().lower() or None
                names.add(name)
                if not name:
                    rep.fail("skills_loaded", "A skills_loaded entry has no name.")
                    continue
                if not ver:
                    rep.fail("skills_loaded", "Skill %s has no version in MAJOR.MINOR.PATCH form." % name)
                if require_sha and (not rec_sha or not HEX64_RE.match(rec_sha)):
                    rep.fail("skills_loaded", "Skill %s has no valid 64-character sha256 of the SKILL.md file read." % name)
                if repo not in (self.o.public_repo, self.o.private_repo):
                    rep.fail("skills_loaded", "Skill %s does not name its repository (%s or %s); its version cannot be checked against main." % (name, self.o.public_repo, self.o.private_repo))
                    continue
                if repo in frozen:
                    self._check_frozen_skill(rep, repo, name, ver, s, frozen[repo], drift, stage=stage)
                    continue
                if repo == self.o.private_repo:
                    if frozen and self.o.private_repo not in frozen:
                        rep.fail("skills_loaded", "Frozen manifest has no private commit for skill %s. %s" % (name, private_commit_instruction(repo)))
                    if stage == "show":
                        state, live_v, live_sha = self.main_skill_info(repo, name)
                        if state == "skip":
                            self._private_unavailable(rep, name, stage, live_v)
                            continue
                        if state == "ok" and (not rec_sha or not HEX64_RE.match(rec_sha)):
                            rep.fail("skills_loaded", "Private skill %s needs the full 64-character sha256 of its SKILL.md before showing." % name)
                        if state == "ok" and (not live_sha or not norm_version(live_v)):
                            rep.fail("skills_loaded", "Private skill %s cannot be verified: the current %s record has no readable version or sha256." % (name, repo))
                state, mainv, main_sha = self.main_skill_info(repo, name)
                if state == "missing":
                    rep.fail("skills_loaded", "Skill %s is not on main of %s." % (name, repo))
                elif state == "skip":
                    rep.warn("Version of %s (%s) not checked against main: %s." % (name, repo, mainv))
                else:
                    if ver and mainv and ver != mainv:
                        rep.fail("skills_loaded", "Skill %s is recorded as v%s, but main of %s has v%s. Load the latest version." % (name, ver, repo, mainv))
                    elif mainv is None:
                        rep.warn("Skill %s on main of %s states no version; cannot compare." % (name, repo))
                    if rec_sha and main_sha and rec_sha != main_sha:
                        rep.fail("skills_loaded", "Skill %s sha256 (%s...) does not match main of %s (%s...). Re-read the current SKILL.md." % (
                            name, rec_sha[:12], repo, main_sha[:12]))
            for req in required_skills_for(dtype, m):
                if req not in names:
                    rep.fail("skills_loaded", "The required skill '%s' for deliverable type '%s' is not in skills_loaded." % (req, dtype or "unknown"))

        seen_private = set()
        unique = []
        for field, msg in rep.missing:
            if field == "skills_loaded" and (msg.startswith("Private frozen pin for ") or "Frozen manifest has no private commit" in msg):
                key = msg
                if msg.startswith("Frozen manifest has no private commit"):
                    key = msg.split(". Write the full", 1)[-1]
                if key in seen_private:
                    continue
                seen_private.add(key)
            unique.append((field, msg))
        rep.missing[:] = unique

        if drift:
            rep.warn("WARNING: Skill files differ from the frozen commit, but their versions are unchanged: " + "; ".join(drift))

        # reuse freshness
        rf = m.get("reuse_freshness")
        if rf is None:
            rep.fail("reuse_freshness", "No reuse-freshness check result is recorded.")
        elif not self.check_na(rep, "reuse_freshness", rf, m, dtype):
            res = rf.get("result") if isinstance(rf, dict) else rf
            r = str(res or "").strip().lower()
            if r.startswith("fresh") and r != "fresh":
                rep.fail("reuse_freshness", "Use a confirmed freshness result, with any notes in a separate field.")
            if not r:
                rep.fail("reuse_freshness", "The reuse-freshness result is empty.")
            elif not r.startswith("fresh") and r not in ("revalidated", "current"):
                rep.fail("reuse_freshness", "The reuse-freshness result is '%s', not Fresh. Stale or held items must be revalidated first." % res)

        if stage == "show":
            # reviewer (requires reviewer-written review file)
            rv = m.get("reviewer")
            if rv is None:
                rep.fail("reviewer", "No non-maker reviewer is recorded.")
            elif not self.check_na(rep, "reviewer", rv, m, dtype):
                if isinstance(rv, str):
                    rv = {"name": rv}
                name = str(rv.get("name") or "").strip()
                verdict = str(rv.get("verdict") or "").strip()
                if not name:
                    rep.fail("reviewer", "The reviewer has no name.")
                if maker and name and name.lower() == str(maker).strip().lower():
                    rep.fail("reviewer", "The reviewer '%s' is the maker. The final check must be done by someone else." % name)
                if rv.get("is_maker") is True:
                    rep.fail("reviewer", "The reviewer is marked as the maker.")
                if verdict.upper().startswith("PASS") and verdict.upper() != "PASS":
                    rep.fail("reviewer", "A partial or pending verdict cannot authorize delivery.")
                if not verdict:
                    rep.fail("reviewer", "The reviewer verdict is missing.")
                elif not verdict.upper().startswith("PASS"):
                    rep.fail("reviewer", "The reviewer verdict is '%s', not PASS." % verdict)
                rfile = rv.get("review_file") or rv.get("path")
                if not rfile:
                    rep.fail("reviewer", "No reviewer-written review file (reviewer.review_file) is attached. A name and PASS alone are not enough.")
                else:
                    rp = self.resolve(rfile, root)
                    if not os.path.isfile(rp):
                        rep.fail("reviewer", "The reviewer-written review file does not exist: %s" % rfile)
                    else:
                        rtext = Path(rp).read_text(encoding="utf-8", errors="replace").strip()
                        # Accept plain text, Markdown labels and Japanese equivalents.
                        labels = re.findall(
                            r"(?im)^[ \t>*#|+-]*(reviewer|確認者|審査者|verdict|decision|判定|最終判定)[* \t]*[:：|]([^\r\n]*)",
                            rtext.replace("**", "").replace("__", "").replace("`", ""))
                        for key, recorded in labels:
                            recorded = recorded.strip(" \t*|")
                            if key.lower() in ("reviewer", "確認者", "審査者"):
                                if (recorded.casefold() != name.casefold()
                                    and not any(k == "reviewer" for k, _ in rep.missing)):
                                    rep.fail("reviewer", "The review file identifies a different reviewer than the manifest.")
                            elif not re.fullmatch(r"(?:PASS|合格|承認)(?:\s*[(（]\d+(?:\.\d+)?\s*/\s*\d+(?:\.\d+)?[)）])?", recorded, re.I):
                                rep.fail("reviewer", "The attached review does not confirm the declared pass.")
                        if len(rtext) < 20 or PLACEHOLDER_RE.match(rtext):
                            rep.fail("reviewer", "The reviewer-written review file is empty or a placeholder: %s" % rfile)

            # live surface
            ls = m.get("live_surface")
            needs_live = dtype is not None and TYPES[dtype]["visual_or_profile"]
            if ls is None:
                if needs_live:
                    rep.fail("live_surface", "No live-surface verification is recorded for this visual or profile item.")
            elif self.check_na(rep, "live_surface", ls, m, dtype):
                pass
            else:
                items = ls.get("items") if isinstance(ls, dict) else ls
                if isinstance(items, dict):
                    items = [items]
                if not items:
                    if needs_live:
                        rep.fail("live_surface", "The live-surface block lists no platform checks.")
                for it in items or []:
                    plat = it.get("platform", "?")
                    src = str(it.get("evidence_source", "")).strip().lower()
                    if src != "live_platform_page":
                        rep.fail("live_surface", "%s: evidence_source is '%s', not live_platform_page. Mocks and crops made from the upload file do not show what the platform displays." % (plat, src or "missing"))
                    for k, label in (("desktop_screenshot", "desktop"), ("mobile_screenshot", "mobile")):
                        sp = it.get(k)
                        if not sp or not self.exists(sp, root):
                            rep.fail("live_surface", "%s: the %s screenshot of the real platform page is missing (%s)." % (plat, label, sp or "no path"))
                        elif re.search(r"mock|crop|preview|simulat", os.path.basename(str(sp)), re.I):
                            rep.fail("live_surface", "%s: the %s image '%s' looks like a mock, crop or preview, not a screenshot of the live page." % (plat, label, sp))
                        else:
                            check_screen_record(rep, self.resolve(sp, root), self.o.versions_file, label)
                    area = it.get("measured_visible_area")
                    if not isinstance(area, dict) or not area.get("desktop") or not area.get("mobile"):
                        rep.fail("live_surface", "%s: the measured visible area (desktop and mobile) is missing." % plat)
                    else:
                        for k in ("desktop", "mobile"):
                            dims = re.fullmatch(r"\s*(\d+)\s*[x×]\s*(\d+)\s*(?:px)?\s*", str(area.get(k)), re.I)
                            if not dims or not all(n.strip("0") for n in dims.groups()):
                                rep.fail("live_surface", f"{k} visible area requires a positive measured width and height.")
                            if not re.search(r"\d+\s*[x×]\s*\d+", str(area.get(k))):
                                rep.fail("live_surface", "%s: the measured %s visible area '%s' has no width x height in pixels." % (plat, k, area.get(k)))
                    if it.get("content_inside_visible_area") is not True:
                        rep.fail("live_surface", "%s: it is not confirmed that all important content sits inside the measured visible area." % plat)

            # visual design plug-in sub-check
            self._check_visual_design(rep, m, dtype, root)

            # one-off visual receipt sub-check (when referenced in manifest)
            ov = m.get("one_off_visual_receipt")
            if ov and not is_na(ov):
                rp = self.resolve(ov.get("path") if isinstance(ov, dict) else ov, root)
                bc = self.resolve(ov.get("brand_context_dir"), root) if isinstance(ov, dict) and ov.get("brand_context_dir") else None
                errs, _ = evaluate_oneoff_receipt(os.path.dirname(rp), rp, bc_dir=bc, cascade_opts={"skip_cascade": True})
                for e in errs:
                    rep.fail("one_off_visual_receipt", e)

            # ledger
            lg = m.get("score_ledger")
            if lg is None:
                rep.fail("score_ledger", "No score ledger row is referenced.")
            elif not self.check_na(rep, "score_ledger", lg, m, dtype):
                if isinstance(lg, str):
                    lg = {"path": lg}
                p = self.resolve(lg.get("path"), root)
                if not lg.get("path") or not os.path.isfile(p):
                    rep.fail("score_ledger", "The score ledger file does not exist: %s" % lg.get("path"))
                else:
                    row = lg.get("row_ref")
                    if not row:
                        rep.fail("score_ledger", "The ledger row reference (row_ref) is missing.")
                    else:
                        with open(p, encoding="utf-8", errors="replace") as fh:
                            if str(row) not in fh.read():
                                rep.fail("score_ledger", "The ledger has no row matching '%s'." % row)

        packets = getattr(self.o, "packet", None) or []
        rep.owner_questions = check_owner_questions(rep, m, root, packets)
        self._check_output_type(rep, m, dtype, root, stage)
        if getattr(self.o, "require_objective_cascade", False) and m.get("objective_cascade") is None and m.get("fix_record") is None:
            rep.fail("objective_cascade", "[OBJ_CASCADE_MISSING_OBJECTIVE] --require-objective-cascade is set, but manifest has no objective_cascade or fix_record block.")
        check_objective_cascade(rep, m, dtype, root, stage, self.resolve)
        check_marketing_brief(rep, m, dtype, root, stage, self.resolve, getattr(self.o, "require_marketing_brief", False), getattr(self.o, "marketing_brief_checker", None))
        check_content_skills(rep, m, dtype, stage)
        if getattr(self.o, "require_visual_identity", False) and stage == "show" and m.get("visual_identity") is None:
            rep.fail("visual_identity", "[VI_MISSING_RESEARCH] --require-visual-identity is set, but manifest has no visual_identity block.")
        check_visual_identity(rep, m, dtype, root, stage, self.resolve)
        check_perception_flow_show(rep, m, root, stage, self.resolve)

        log_path = getattr(self.o, "failure_log", None) or os.environ.get("DISPATCH_GATE_FAILURE_LOG")
        if log_path and rep.missing:
            append_failure_log(log_path, m.get("run_id"), manifest_path, dtype, stage, rep)
        return rep, m


# ---------------------------------------------------------------- content skills record (v2.5.7)

CONTENT_TYPES = {"article", "social_post", "carousel", "brief"}
CONTENT_OUTPUT_RE = re.compile(r"(?:^|[-_ ])(article|note|slides?|slide[-_ ]deck|post|carousel)(?:$|[-_ ])", re.I)

CONTENT_OUTPUT_JA_RE = re.compile(
    r"スライド|プレゼン|資料|記事|コラム|投稿|ポスト|スレッド|カルーセル|連続画像|ノート記事|ノート投稿"
)
# ISO 639-1 codes other than Japanese. Only these, alone or as the primary subtag
# of a BCP 47 tag, opt a Note article out of the Japanese Note checks.
NON_JA_LANGUAGES = set("""aa ab ae af ak am an ar as av ay az ba be bg bh bi bm bn bo br bs ca ce ch co cr cs cu cv cy da de dv dz ee el en eo es et eu fa ff fi fj fo fr fy ga gd gl gn gu gv ha he hi ho hr ht hu hy hz ia id ie ig ii ik io is it iu jv ka kg ki kj kk kl km kn ko kr ks ku kv kw ky la lb lg li ln lo lt lu lv mg mh mi mk ml mn mr ms mt my na nb nd ne ng nl nn no nr nv ny oc oj om or os pa pi pl ps pt qu rm rn ro ru rw sa sc sd se sg si sk sl sm sn so sq sr ss st su sv sw ta te tg th ti tk tl tn to tr ts tt tw ty ug uk ur uz ve vi vo wa wo xh yi yo za zh zu""".split())
BCP47_RE = re.compile(r"([a-z]{2})(?:-[a-z]{4})?(?:-(?:[a-z]{2}|[0-9]{3}))?(?:-(?:[a-z0-9]{5,8}|[0-9][a-z0-9]{3}))*")

def _recorded(v):
    if v is None or isinstance(v, (bool, dict, list)):
        return False
    t = str(v).strip()
    return bool(t) and not re.fullmatch(r"<[^>]*>", t)


def _platforms(m):
    d = m.get("deliverable") if isinstance(m.get("deliverable"), dict) else {}
    platforms = [d.get("platform")]
    ls = m.get("live_surface")
    if isinstance(ls, dict):
        items = ls.get("items") or []
        if isinstance(items, dict):
            items = [items]
        platforms += [it.get("platform") for it in items if isinstance(it, dict)]
    return [x for x in platforms if _recorded(x)]


def _content_language(d):
    """Objective: Note checks fail closed. Return ja, other (recognized non-Japanese), or unknown."""
    v = d.get("language")
    if v is None or (isinstance(v, str) and not v.strip()):
        return "ja"  # An undeclared language does not skip the Japanese Note checks.
    if not isinstance(v, str):
        return "unknown"
    lang = v.strip().lower().replace("_", "-")
    if lang in ("ja", "jpn", "日本語") or re.fullmatch(r"(?:ja|jpn)(?:-[a-z0-9]+)+", lang):
        return "ja"
    match = BCP47_RE.fullmatch(lang)
    if match and match.group(1) in NON_JA_LANGUAGES:
        return "other"
    return "unknown"


def _is_japanese_note_article(m, dtype):
    """Detect a Japanese Note article from deliverable.platform and deliverable.language,
    the existing live_surface platform, or a Japanese Note output type."""
    d = m.get("deliverable") if isinstance(m.get("deliverable"), dict) else {}
    out = m.get("output_type") if isinstance(m.get("output_type"), dict) else {}
    target = dtype
    if dtype == "brief" and out.get("deliverable_type"):
        target = out.get("deliverable_type")
    if target not in ("article", "brief"):
        return False

    platforms = _platforms(m)
    on_note = any(str(x or "").strip().lower() in ("note", "note.com") for x in platforms)

    out_name = str(out.get("name") or "").strip().lower()
    japanese_note_output = (bool(re.search(r"(?:^|[-_ ])note(?:$|[-_ ])", out_name)) and bool(
        re.search(r"(?:^|[-_ ])ja(?:$|[-_ ])", out_name))) or bool(re.search(r"(?:note|ノート)記事", out_name))

    # Only a recognized non-Japanese language code opts out.
    if _content_language(d) == "other":
        return False
    return on_note or japanese_note_output


def check_content_skills(rep, m, dtype, stage):
    """Objective: a content brief records which skills shaped it, and a Japanese Note
    article passes the SEO and title gates before it is dispatched or shown."""
    if stage not in ("dispatch", "show"):
        return
    d = m.get("deliverable") if isinstance(m.get("deliverable"), dict) else {}
    if d.get("foundation_sheet") in ("perception-flow", "brand-holotype") and d.get("public_facing") is False \
            and not (dtype in TYPES and TYPES[dtype]["creative"]):
        return
    out = m.get("output_type") if isinstance(m.get("output_type"), dict) else {}
    content = dtype in CONTENT_TYPES
    if not content and dtype in TYPES and TYPES[dtype]["creative"]:
        name = str(out.get("name") or "")
        content = bool(CONTENT_OUTPUT_RE.search(name) or CONTENT_OUTPUT_JA_RE.search(name))

    if content:
        if not _platforms(m):
            rep.fail("deliverable", "[CONTENT_PLATFORM_MISSING] A content deliverable needs deliverable.platform (or live_surface.items[].platform).")
        if _content_language(d) == "unknown":
            rep.fail("deliverable", "[CONTENT_LANGUAGE_UNKNOWN] deliverable.language is not a recognized language code. Use ja, ja-JP, ja_JP, jpn, 日本語, or a recognized non-Japanese code such as en, en-US or zh-Hans.")
        used = m.get("SKILLS_USED")
        if not isinstance(used, list) or not used:
            rep.fail("SKILLS_USED", "[SKILLS_USED_MISSING] A content brief needs a SKILLS_USED list of {slug, version, step} recording the skills that shaped it. Run pre-flight skill discovery and record each skill.")
        else:
            for i, entry in enumerate(used, 1):
                missing = [k for k in ("slug", "version", "step") if not isinstance(entry, dict) or not _recorded(entry.get(k))]
                if missing:
                    rep.fail("SKILLS_USED", "[SKILLS_USED_MISSING] SKILLS_USED entry %d lacks %s." % (i, ", ".join(missing)))

    if _is_japanese_note_article(m, dtype):
        seo = m.get("seo_lock")
        seo_ok = False
        if isinstance(seo, dict):
            seo_ok = seo.get("slug") == "seo-writing-ja" and _recorded(seo.get("version")) and (
                _recorded(seo.get("lock_id")) or _recorded(seo.get("path")))
        elif isinstance(seo, str):
            ns = re.fullmatch(r"not supplied:\s*(.+)", seo.strip(), re.S)
            seo_ok = bool(ns and _recorded(ns.group(1)))
        if not seo_ok:
            rep.fail("seo_lock", "[SEO_LOCK_MISSING] A Japanese Note article needs seo_lock with slug seo-writing-ja, its version, and a lock_id or path, or \"not supplied: <reason>\" with a reason.")
        title = m.get("title_gate")
        if not (isinstance(title, dict) and _recorded(title.get("version"))
                and str(title.get("result") or "").strip().lower() == "pass"):
            rep.fail("title_gate", "[TITLE_GATE_MISSING] A Japanese Note article needs title_gate with the japanese-note-channel version and result PASS, showing the title was checked against its Field 2 gate (title length and front-loading).")


# ---------------------------------------------------------------- marketing brief (v2.2.0)

MARKETING_BRIEF_CHECKER_CANDIDATES = [
    # Beside this script, for installed copies of the gate.
    Path(__file__).resolve().parent / "check_marketing_brief.py",
    # In the repository layout, next to this skill.
    Path(__file__).resolve().parent.parent.parent / "marketing-brief" / "scripts" / "check_marketing_brief.py",
]


def _find_marketing_brief_checker(checker_path=None):
    if checker_path:
        return Path(checker_path)
    for c in MARKETING_BRIEF_CHECKER_CANDIDATES:
        if c.is_file():
            return c
    return MARKETING_BRIEF_CHECKER_CANDIDATES[0]


def _mb_version_at_least(mver, major, minor):
    try:
        parts = str(mver).split(".")
        return (int(parts[0]), int(parts[1])) >= (major, minor)
    except (ValueError, IndexError):
        return False


def check_marketing_brief(rep, m, dtype, root, stage, resolve_fn, required_flag=False, checker_path=None):
    """Check the marketing brief's required sections (dispatch-quality-gate v2.2.0).

    Objective: the maker starts from a brief that states the audience change the work
    must cause and how it will be judged, so the work aims at the right outcome and is
    judged against the brief. The gate runs marketing-brief's checker on the brief named
    in marketing_brief.path. The brief is required for reader-facing creative work and
    for deliverable type brief, unless the manifest records marketing_brief as
    N/A, which is allowed only for internal_research and skill_change.
    """
    mb = m.get("marketing_brief")
    d = m.get("deliverable")
    # Objective: foundation sheets are completed before the marketing brief is written.
    if isinstance(d, dict) and d.get("foundation_sheet") in ("perception-flow", "brand-holotype") \
            and d.get("public_facing") is False and not (dtype in TYPES and TYPES[dtype]["creative"]):
        return
    mver = str(m.get("manifest_version") or "1.0").strip()
    creative = bool(dtype in TYPES and TYPES[dtype]["creative"]) or dtype == "brief"
    required = bool(required_flag) or creative
    if mb is None:
        if required:
            rep.fail("marketing_brief", "[MARKETING_BRIEF_MISSING] No marketing brief is named (marketing_brief.path). Reader-facing work needs a brief that states the audience change and the success criteria before drafting.")
        return
    if is_na(mb):
        reason = mb.get("na_reason") if isinstance(mb, dict) else None
        if creative or reason != "not_reader_facing" or dtype not in ("internal_research", "skill_change"):
            rep.fail("marketing_brief", "[MARKETING_BRIEF_MISSING] marketing_brief cannot be N/A for this deliverable.")
        return
    if isinstance(mb, str):
        mb = {"path": mb}
    if not isinstance(mb, dict) or not mb.get("path"):
        rep.fail("marketing_brief", "[MARKETING_BRIEF_MISSING] marketing_brief must name the brief file in path.")
        return
    p = resolve_fn(mb.get("path"), root)
    if not os.path.isfile(p):
        rep.fail("marketing_brief", "[MARKETING_BRIEF_MISSING] The marketing brief file does not exist: %s" % mb.get("path"))
        return
    checker = _find_marketing_brief_checker(checker_path)
    if not checker.is_file():
        rep.fail("marketing_brief", "[MARKETING_BRIEF_CHECKER_MISSING] The brief checker is not installed: %s" % checker)
        return
    import subprocess
    cmd = [sys.executable, str(checker), p]
    first = None
    for item in (m.get("drafts") or []):
        if isinstance(item, dict) and item.get("created_at"):
            t = parse_ts(item.get("created_at"))
            if t is not None and (first is None or t < first[0]):
                first = (t, item.get("created_at"))
    if first is not None:
        cmd += ["--first-draft-at", str(first[1])]
    # v2.5.0 (P1-003): require objective cascade by default for reader-facing briefs unless explicitly opted out
    req_cascade = mb.get("require_cascade")
    # v2.5.1 (PR180-013): require_cascade false (boolean or the string "false") is an opt-out.
    # The opt-out holds only when the manifest names an overlay waiver that is dated,
    # documented, and cites its objective; otherwise the checker fails CASCADE_WAIVER_UNDOCUMENTED.
    opted_out = req_cascade is False or (isinstance(req_cascade, str) and req_cascade.strip().strip('"').strip("'").lower() == "false")
    if opted_out:
        waiver = mb.get("cascade_waiver")
        if isinstance(waiver, dict):
            waiver = waiver.get("path")
        if isinstance(waiver, str) and waiver.strip():
            cmd += ["--cascade-waiver", resolve_fn(waiver.strip(), root)]
        else:
            cmd += ["--cascade-waiver", resolve_fn("cascade-waiver-not-named", root)]
        # The run date is the manifest's foundation checked_at date when recorded, else today.
        run_day = None
        fnd = m.get("foundation")
        if isinstance(fnd, dict) and fnd.get("checked_at"):
            mm = re.search(r"\d{4}-\d{2}-\d{2}", str(fnd.get("checked_at")))
            if mm:
                run_day = mm.group(0)
        if run_day:
            cmd += ["--run-date", run_day]
    elif req_cascade is True or (req_cascade is None and creative):
        cmd.append("--require-cascade")
    # v2.5.0 (P1-003): pass locked strategy and Perception Flow Model paths when present on disk
    layers = (m.get("foundation") or {}).get("layers") if isinstance(m.get("foundation"), dict) else None
    if isinstance(layers, dict):
        for layer_key, flag in (("strategy", "--strategy-lock"), ("perception_flow", "--pfm-lock")):
            lobj = layers.get(layer_key)
            if isinstance(lobj, dict) and lobj.get("path"):
                lp = resolve_fn(lobj.get("path"), root)
                if os.path.isfile(lp):
                    cmd += [flag, lp]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 0:
        for ln in r.stdout.splitlines():
            if ln.strip().startswith("warning:"):
                rep.warn("marketing brief: " + ln.strip()[len("warning:"):].strip())
        return
    if r.returncode == 2:
        rep.fail("marketing_brief", "[MARKETING_BRIEF_UNREADABLE] The marketing brief could not be read: %s" % (r.stderr.strip() or p))
        return
    probs = [ln.strip() for ln in r.stdout.splitlines() if re.match(r"^\d+\.\s", ln.strip())]
    if not probs:
        probs = [r.stdout.strip() or r.stderr.strip()]
    # v2.5.0 (P1-005): HOLD_RESEARCH_REQUIRED (exit code 3) maps to distinct HOLD refusal code
    emitted_hold = False
    for pr in probs:
        clean_pr = re.sub(r"^\d+\.\s*", "", pr)
        if "HOLD_RESEARCH_REQUIRED" in clean_pr:
            rep.fail("marketing_brief", "[MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED] " + clean_pr)
            emitted_hold = True
        else:
            rep.fail("marketing_brief", "[MARKETING_BRIEF_INCOMPLETE] " + clean_pr)
    if r.returncode == 3 and not emitted_hold:
        rep.fail("marketing_brief", "[MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED] HOLD: Research Required (audience evidence with source and date is missing).")


# ---------------------------------------------------------------- perception-flow show (v2.4.0)

PERCEPTION_FLOW_CHECKER_CANDIDATES = [
    # In the repository layout, next to this skill.
    Path(__file__).resolve().parent.parent.parent / "perception-flow" / "scripts" / "check_stimulus_read_aloud.py",
    # Beside this script, for installed copies of the gate.
    Path(__file__).resolve().parent / "check_stimulus_read_aloud.py",
]


def _perception_flow_output(path, lock_path):
    """Return whether a shown file is itself a Perception Flow Model lock or stimulus record."""
    if not path:
        return None
    p = Path(path)
    if lock_path and os.path.realpath(str(p)) == os.path.realpath(str(lock_path)):
        return "lock"
    name = p.name.lower()
    if name in ("pfm-lock.md", "perception-flow-lock.md"):
        return "lock"
    if name.startswith("stimulus_read_aloud") and name.endswith(".json"):
        return "record"
    if p.suffix.lower() == ".json" and p.is_file():
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        if isinstance(data, dict):
            items = data.get("stimuli")
            if any(k in data for k in ("busy_one_read", "blind_reaction_pretest", "real_reader_reaction")):
                return "record"
            if isinstance(items, list) and any(isinstance(x, dict) and "stimulus" in x for x in items):
                return "sheet"
    return None


def check_perception_flow_show(rep, m, root, stage, resolve_fn):
    """Enforce the perception-flow checker before a lock or stimulus record reaches the owner.

    Objective: no Perception Flow Model lock reaches the owner without a recorded
    real-reader reaction read by a non-maker. Reuses the perception-flow checker so
    the gate cannot pass a record that the checker refuses.
    """
    if stage != "show":
        return
    field = "perception_flow_packet"
    foundation = m.get("foundation")
    lock_path = None
    if isinstance(foundation, dict):
        layers = foundation.get("layers") if isinstance(foundation.get("layers"), dict) else foundation
        layer = layers.get("perception_flow") if isinstance(layers, dict) else None
        if isinstance(layer, dict) and layer.get("path"):
            lock_path = resolve_fn(layer.get("path"), root)

    shown = []
    drafts = m.get("drafts") or []
    if isinstance(drafts, (dict, str)):
        drafts = [drafts]
    if isinstance(drafts, list):
        for item in drafts:
            path = item.get("path") if isinstance(item, dict) else item
            if isinstance(path, str) and path.strip():
                shown.append(resolve_fn(path, root))
    approval = m.get("approval_packet")
    if isinstance(approval, str) and approval.strip():
        shown.append(resolve_fn(approval, root))
    elif isinstance(approval, dict) and isinstance(approval.get("path"), str) and approval.get("path").strip():
        shown.append(resolve_fn(approval.get("path"), root))

    detected = []
    for p in shown:
        kind = _perception_flow_output(p, lock_path)
        if kind:
            detected.append((kind, p))
    if field not in m and not detected:
        return

    def refuse(code, msg):
        # Objective: the refusal names the actual cause, so a selected control is not reported as a missing reader read.
        if "AI_PROXY_TIER_A_REFUSED:" in str(msg):
            code = "AI_PROXY_TIER_A_REFUSED"
        elif "AI_PROXY_NOT_INTERNAL:" in str(msg):
            code = "AI_PROXY_NOT_INTERNAL"
        elif "PANEL_OVERRIDE_REFUSED:" in str(msg):
            code = "PANEL_OVERRIDE_REFUSED"
        elif "CONTROL_ITEM_SELECTED:" in str(msg):
            code = "PF_CONTROL_SELECTED"
        elif "CANDIDATE_ID_UNRESOLVED:" in str(msg):
            code = "PF_CHECK_FAILED"
        rep.fail(field, "[%s] %s" % (code, msg))

    block = m.get(field)
    if field not in m:
        block = {}
        records = [p for kind, p in detected if kind == "record"]
        if len(records) == 1:
            block = {"record_path": records[0]}
    if not isinstance(block, dict):
        refuse("PF_MISSING_REAL_READER_READ", "perception_flow_packet must be a mapping with record_path, sheet_path and panel_path.")
        refuse("PF_MISSING_BLIND_PRETEST", "No blind reaction pretest can be read from perception_flow_packet.")
        return

    checker = next((c for c in PERCEPTION_FLOW_CHECKER_CANDIDATES if c.is_file()), None)
    if checker is None:
        refuse("PF_CHECKER_UNAVAILABLE", "The perception-flow checker check_stimulus_read_aloud.py is not installed.")
        return
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("dispatch_perception_flow_checker", str(checker))
        mod = importlib.util.module_from_spec(spec)
        previous = sys.dont_write_bytecode
        sys.dont_write_bytecode = True
        try:
            spec.loader.exec_module(mod)
        finally:
            sys.dont_write_bytecode = previous
        if not all(hasattr(mod, n) for n in ("check", "check_show", "check_blind_reaction")):
            raise AttributeError("the installed checker predates the blind reaction pretest and show check")
    except Exception as exc:
        refuse("PF_CHECKER_UNAVAILABLE", "The perception-flow checker could not be loaded: %s" % exc)
        return

    def load(key):
        value = block.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError("perception_flow_packet.%s is missing" % key)
        p = resolve_fn(value, root)
        try:
            return mod.read_json(p), p
        except (OSError, ValueError) as exc:
            raise ValueError("perception_flow_packet.%s cannot be read: %s" % (key, exc))

    try:
        record, record_path = load("record_path")
        if not isinstance(record, dict):
            raise ValueError("perception_flow_packet.record_path must name a JSON object")
    except ValueError as exc:
        refuse("PF_MISSING_REAL_READER_READ", str(exc))
        refuse("PF_MISSING_BLIND_PRETEST", str(exc))
        return

    deliverable = m.get("deliverable") if isinstance(m.get("deliverable"), dict) else {}
    public_flag = deliverable.get("public_facing")

    def in_context(path, fn, *args):
        if hasattr(mod, "evidence_context"):
            with mod.evidence_context(path, public=public_flag is not False, maker=deliverable.get("maker")):
                return fn(*args)
        return fn(*args)

    def note_overrides(lines):
        for line in lines:
            if ": OVERRIDDEN panel score " in line:
                rep.warn("perception-flow: " + line)

    try:
        for e in in_context(record_path, mod.check_show, record):
            refuse("PF_MISSING_REAL_READER_READ", e)
        blind_errors = list(mod.check_blind_reaction(record, []))
        for e in blind_errors:
            code = "PF_MISSING_BLIND_PRETEST" if not isinstance(record.get("blind_reaction_pretest"), dict) else "PF_FAILED_BLIND_PRETEST"
            refuse(code, e)

        data = {}
        for key in ("sheet_path", "panel_path"):
            try:
                data[key], _ = load(key)
            except ValueError as exc:
                refuse("PF_CHECK_FAILED", str(exc))
        if len(data) < 2:
            return
        for kind, p in detected:
            if kind == "record" and os.path.realpath(p) != os.path.realpath(record_path):
                other = mod.read_json(p)
                if not isinstance(other, dict):
                    refuse("PF_CHECK_FAILED", "A shown stimulus record is not a JSON object: %s" % p)
                    continue
                for e in in_context(p, mod.check_show, other):
                    refuse("PF_MISSING_REAL_READER_READ", e)
                other_errors, other_lines = in_context(p, mod.check, other, data["sheet_path"], data["panel_path"])
                note_overrides(other_lines)
                for e in other_errors:
                    refuse("PF_CHECK_FAILED", e)
            elif kind == "sheet":
                other = mod.read_json(p)
                if other != data["sheet_path"]:
                    refuse("PF_CHECK_FAILED", "A shown sheet differs from perception_flow_packet.sheet_path: %s" % p)
        errors, lines = in_context(record_path, mod.check, record, data["sheet_path"], data["panel_path"])
        note_overrides(lines)
        remaining = list(blind_errors)
        for e in errors:
            if e in remaining:
                remaining.remove(e)
                continue
            refuse("PF_CHECK_FAILED", e)
    except Exception as exc:
        refuse("PF_CHECK_FAILED", "The perception-flow check could not complete: %s: %s" % (exc.__class__.__name__, exc))


def format_text(path, stage, rep):
    ok = not rep.missing
    out = ["%s: %s (stage: %s)" % ("PASS" if ok else "FAIL", path, stage)]
    if getattr(rep, "choice", None) == "HOLD":
        out.append("  Manifest diagnostics only. CREATIVE HOLD. No dispatch or showing without a checked choice.")
    elif getattr(rep, "choice", None) == "CHECKED":
        out.append("  Creative choice checked against this manifest. Release requires separate authority.")
    if not ok:
        out.append("Missing or wrong (%d):" % len(rep.missing))
        for i, (field, msg) in enumerate(rep.missing, 1):
            out.append("  %d. [%s] %s" % (i, FIELD_LABEL.get(field, field), msg))
    for w in rep.warnings:
        out.append("  warning: " + w)
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a run manifest before dispatch or before showing.")
    creative_arguments(ap)
    ap.add_argument("manifests", nargs="*")
    ap.add_argument("--stage", choices=["dispatch", "show"])
    ap.add_argument("--receipt", help="Check a standalone ONEOFF_VISUAL_RECEIPT.md file directly")
    ap.add_argument("--brand-context-dir", help="Brand context directory for --receipt mode")
    ap.add_argument("--cascade-script", help="Optional cascade checker script for --receipt mode")
    ap.add_argument("--cascade-graph", help="Optional cascade graph JSON for --receipt mode")
    ap.add_argument("--cascade-lock", help="Optional cascade lock JSON for --receipt mode")
    ap.add_argument("--cascade-target", default="one-off-visual")
    ap.add_argument("--skip-cascade", action="store_true")
    ap.add_argument("--root")
    ap.add_argument("--versions-file")
    ap.add_argument("--frozen-versions-file", help="JSON records of skill versions and hashes at frozen commits")
    ap.add_argument("--public-clone")
    ap.add_argument("--private-clone")
    ap.add_argument("--public-repo", default="aid-marketing-skills")
    ap.add_argument("--private-repo", default="project-overlay-skills")
    ap.add_argument("--public-raw", default="https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main")
    ap.add_argument("--require-sha256", action="store_true")
    ap.add_argument("--require-objective-cascade", action="store_true")
    ap.add_argument("--require-visual-identity", action="store_true")
    ap.add_argument("--require-visual-design", action="store_true")
    ap.add_argument("--visual-gate-script", help="Optional external visual design gate script")
    ap.add_argument("--failure-log", help="Append failed check rows to this JSONL file")
    ap.add_argument("--summarize-failures", help="Print a summary of repeated misses from a failure log and exit")
    ap.add_argument("--output-registry", help="Project output-type registry (JSON) of templates and approved exemplars")
    ap.add_argument("--packet", action="append", help="Also check an approval packet (YAML, JSON, or Markdown) for owner questions")
    ap.add_argument("--owner-packet", action="store_true", help="Check the listed files as standalone approval packets and exit")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--require-marketing-brief", action="store_true", help="Require a passing marketing brief for reader-facing work, whatever the manifest version")
    ap.add_argument("--marketing-brief-checker", help="Path to marketing-brief/scripts/check_marketing_brief.py if it is not beside this skill")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--version", action="version", version=VERSION)
    a = ap.parse_args(argv)

    if a.summarize_failures:
        print(summarize_failure_log(a.summarize_failures))
        return 0

    if a.owner_packet:
        packets = list(a.manifests) + list(a.packet or [])
        if not packets:
            ap.error("--owner-packet needs at least one packet file")
        rep = Report(", ".join(packets))
        # An internal comparison can be inspected while release is still on
        # hold. This branch never issues a dispatch, show or release receipt.
        if a.creative_record or a.creative_images:
            if not a.creative_record or not a.creative_images:
                ap.error("Supply both --creative-record and --creative-images")
            scripts = Path(__file__).resolve().parents[3] / "scripts"
            sys.path.insert(0, str(scripts))
            try:
                if not (scripts / "check_creative.py").is_file():
                    raise ValueError("Use the complete creative decision verifier")
                from check_creative import check
                from check_preflight import check_preflight
                record = json.loads(Path(a.creative_record).read_text(encoding="utf-8"))
                result = check(record, Path(a.creative_images), "finish")
                if "preflight" in record:
                    check_preflight(record)
                rep.finish_check = (record, result.get("evidence", {}))
            except (OSError, ImportError, ValueError, KeyError, TypeError, AttributeError) as error:
                rep.fail("research", "Comparison evidence incomplete: %s" % error)
            finally:
                sys.path.pop(0)
        classified = check_owner_questions(rep, {}, a.root or os.getcwd(), packets)
        if a.json:
            print(json.dumps({"result": "FAIL" if rep.missing else "PASS", "owner_questions": classified,
                              "missing": [{"field": f, "message": msg} for f, msg in rep.missing]}, ensure_ascii=False, indent=2))
        else:
            print(format_text(rep.manifest, "owner-packet", rep))
            for q in classified:
                print("  %s: %s" % (q["category"], q["question"]))
        return 1 if rep.missing else 0

    if a.receipt:
        rp = Path(a.receipt)
        errs, notes = evaluate_oneoff_receipt(
            rp.parent,
            rp,
            bc_dir=Path(a.brand_context_dir) if a.brand_context_dir else None,
            cascade_opts={
                "skip_cascade": a.skip_cascade,
                "cascade_script": a.cascade_script,
                "target": a.cascade_target,
                "graph": a.cascade_graph,
                "lock": a.cascade_lock,
            },
        )
        verdict = "PASS" if not errs else "FAIL"
        if a.json:
            print(json.dumps({"receipt": str(rp), "verdict": verdict, "errors": errs, "notes": notes}, ensure_ascii=False, indent=2))
        else:
            print(f"{verdict}: {rp} (one-off visual receipt)")
            for e in errs:
                print(f"  [ERROR] {e}")
            for n in notes:
                print(f"  [NOTE] {n}")
        return 0 if not errs else 1

    if not a.manifests or not a.stage:
        ap.error("provide one or more manifests with --stage {dispatch,show}, or use --receipt / --summarize-failures")

    gate = Gate(a)
    results, worst = [], 0
    for mp in a.manifests:
        if not os.path.isfile(mp):
            print("ERROR: manifest not found: %s" % mp, file=sys.stderr)
            worst = 2
            continue
        rep, _ = gate.run(mp, a.stage)
        code = 1 if rep.missing else 0
        worst = max(worst, code)
        results.append({
            "creative_choice": getattr(rep, "choice", "not_applicable"),
            "manifest": mp,
            "stage": a.stage,
            "result": "FAIL" if code else "PASS",
            "missing": [{"field": f, "message": msg} for f, msg in rep.missing],
            "warnings": rep.warnings,
                "owner_questions": getattr(rep, "owner_questions", []),
        })
        if not a.json:
            print(format_text(mp, a.stage, rep))
    if a.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return worst


if __name__ == "__main__":
    sys.exit(main())
