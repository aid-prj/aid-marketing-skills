#!/usr/bin/env python3
"""Public dead-slug check, v1.0.0. Read-only; standard library only.

Every skill named in the routing documents and the front-door skill must exist
as skills/<slug>/SKILL.md. This is the public, self-contained part of the chain
audit: it needs neither a private repository nor local chain files.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from pathlib import Path

from skill_catalog import compatibility_names, historical_file, historical_section, searchable_lines

VERSION = "1.0.0"

SLUG_TOKEN = re.compile(r"(?<![A-Za-z0-9_./-])([a-z0-9]+(?:-[a-z0-9]+)+)(?![A-Za-z0-9_-])")
BACKTICK = re.compile(r"`([^`\n]+)`")
SKILL_PATH = re.compile(r"skills/([a-z0-9][a-z0-9-]*)")

# Hyphenated tokens that are record or document names, not skill references.
NON_SKILL_TOKENS = {
    "aid-marketing-skills",
    "aid-chain-verifier",
    "keyword-clusters-to-chains",
    "service-to-chain",
    "ab-testing-and-experimentation",  # cited in router history as "not a repository slug"
    "pre-publishing-qa",  # v5 suite usage label, not written as a skill slug
    # canonical living-doc file stems (records, not skills)
    "strategy-and-target-lock", "brand-holotype-lock", "pfm-lock", "brand-voice-lock",
    "cep-map-lock", "evidence-and-customer-bank", "pricing-and-economics-lock", "kpi-and-decision-journal",
}

def skill_dirs(root: Path, aliases=None) -> set[str]:
    d = root / "skills"
    if not d.is_dir():
        raise FileNotFoundError(f"skills directory not found: {d}")
    if aliases is None:
        aliases = compatibility_names(root)
    return {p.name for p in d.iterdir() if p.name not in aliases and (p / "SKILL.md").is_file()}


KNOWN_DEAD_SLUG_REPLACEMENTS = {
    # front-door-triage Rows 10A to 10C name slugs that never existed; replacements are the
    # live slugs used by router v6 Chains 13 to 15 (also the replacements in open PR #36).
    "vision-and-purpose-architecture": "brand-purpose-and-vision-design",
    "inner-outer-brand-alignment-check": "internal-brand-alignment-diagnosis",
    "marketing-organization-blueprint": "marketing-team-operating-model-design",
    "brand-management-system-design": "brand-management-roles-and-annual-plan",
    "team-practice-and-coaching-plan": "marketing-training-exercises-and-feedback",
}


def closest(slug: str, pool: set[str]) -> str:
    mapped = KNOWN_DEAD_SLUG_REPLACEMENTS.get(slug)
    if mapped and mapped in pool:
        return mapped
    want = set(slug.split("-"))
    scored = []
    for cand in pool:
        have = set(cand.split("-"))
        jac = len(want & have) / len(want | have)
        ratio = difflib.SequenceMatcher(None, slug, cand).ratio()
        scored.append((0.6 * jac + 0.4 * ratio, cand))
    scored.sort(reverse=True)
    return scored[0][1] if scored and scored[0][0] >= 0.3 else "none"


def check_document(root, path, known, aliases=None):
    aliases = aliases or {}
    relative = path.relative_to(root).as_posix() if path.is_relative_to(root) else str(path)
    historical = historical_file(relative)
    lines = path.read_text(encoding="utf-8").splitlines()
    searchable = searchable_lines(lines) if path.name == "SKILL.md" else set()
    findings = []
    refs = 0
    candidates_cache = {}
    ordered = sorted(known | aliases.keys())
    for n, line in enumerate(lines, 1):
        if n in searchable:
            continue
        historical = historical_section(relative, line, historical)
        seen = set()
        candidates = []
        for m in BACKTICK.finditer(line):
            t = m.group(1).strip()
            if (t in aliases or t in known or re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)+", t)) and t not in NON_SKILL_TOKENS:
                seen.add(t)
                candidates.append((t, "backticked"))
        for m in SKILL_PATH.finditer(line):
            t = m.group(1)
            if t not in seen and t not in NON_SKILL_TOKENS:
                seen.add(t)
                candidates.append((t, "path"))
        for m in SLUG_TOKEN.finditer(line):
            t = m.group(1)
            if t in seen or t in NON_SKILL_TOKENS:
                continue
            if t in known or t in aliases:
                seen.add(t)
                candidates.append((t, "bare-known"))
            elif len(t.split("-")) >= 3:
                if t not in candidates_cache:
                    candidates_cache[t] = bool(difflib.get_close_matches(t, ordered, n=1, cutoff=0.72))
                if candidates_cache[t]:
                    seen.add(t)
                    candidates.append((t, "bare-near-miss"))
        for slug, how in candidates:
            refs += 1
            if slug not in known and not (historical and slug in aliases):
                findings.append({
                    "code": "DEAD_SLUG",
                    "file": str(path.relative_to(root)) if path.is_relative_to(root) else str(path),
                    "line": n,
                    "slug": slug,
                    "kind": how,
                    "closest": aliases.get(slug) or closest(slug, known),
                })
    return refs, findings


def check_chain(path, known, root):
    data = json.loads(path.read_text(encoding="utf-8"))
    findings = []
    caps = data.get("capability_skills", []) if isinstance(data, dict) else None
    if not isinstance(caps, list):
        raise ValueError("%s: capability_skills must be a list" % path)
    for e in caps:
        slug = e.get("slug") if isinstance(e, dict) else None
        if slug not in known:
            findings.append({
                "code": "DEAD_SLUG", "file": str(path), "line": 0,
                "slug": slug, "kind": "chain", "closest": closest(str(slug or ""), known),
            })
    return len(caps), findings


def main(argv=None):
    ap = argparse.ArgumentParser(description="Fail when routing documents name skills that do not exist.")
    ap.add_argument("root", nargs="?", type=Path, default=Path("."))
    ap.add_argument("--doc", type=Path, action="append", help="Additional Markdown document to check")
    ap.add_argument("--chain", type=Path, action="append", help="Additional chain JSON to check")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    root = a.root.resolve()
    try:
        aliases = compatibility_names(root)
        known = skill_dirs(root, aliases)
        routers = sorted((root / "docs").glob("Marketer_Problem_Spectrum_Chain_Router_v*.md"))
        if not routers:
            raise FileNotFoundError("no router documents found in docs/")
        triage_name = aliases.get("front-door-triage", "marketing-problem-triage")
        if not aliases and triage_name not in known:
            triage_name = "front-door-triage"  # Repositories predating the index.
        triage = root / "skills" / triage_name / "SKILL.md"
        docs = routers + [triage]
        for p in a.doc or []:
            docs.append(p if p.is_absolute() else root / p)
        chains = sorted((root / "chains").glob("*.json")) if (root / "chains").is_dir() else []
        for p in a.chain or []:
            chains.append(p if p.is_absolute() else root / p)
        refs, findings = 0, []
        for p in docs:
            n, f = check_document(root, p, known, aliases)
            refs += n
            findings.extend(f)
        for p in chains:
            n, f = check_chain(p, known, root)
            refs += n
            findings.extend(f)
    except (OSError, ValueError) as e:
        print("ERROR: %s" % e, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps({"version": VERSION, "references": refs, "findings": findings}, indent=2))
    else:
        for f in findings:
            print("[DEAD_SLUG] {file}:{line}: '{slug}' ({kind}) is not a skill; closest live slug: {closest}".format(**f))
        print("%s: checked %d skill references in %d files; %d dead slug(s)." % (
            "FAIL" if findings else "PASS", refs, len(docs) + len(chains), len(findings)))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
