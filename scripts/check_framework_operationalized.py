#!/usr/bin/env python3
"""Mechanical check that every cited Primary Framework is operationalized in the skill body and tested in evals.

For each checked skill:
1. Parses every numbered framework citation under '## Primary Frameworks' (ignoring 'When Not to Use').
2. Verifies the operational body (outside STAC, Primary Frameworks, and Changelog) contains a numbered
   gate or procedure step that:
   - names the framework or cited author surname,
   - states a concrete check/action, AND
   - specifies an explicit PASS and FAIL (or HOLD) condition with a numeric threshold or observable criterion.
3. Verifies evals/<slug>/cases.yaml has at least one eval case referencing that framework/gate with a
   missing-step failure check, AND evals/<slug>/assertions.json has non-generic domain assertions.

Usage:
  python3 scripts/check_framework_operationalized.py --repo . [--skills slug1 slug2 ...] [--json]
  python3 scripts/check_framework_operationalized.py --skill-dir DIR --eval-dir EDIR --skill SLUG [--json]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from typing import Dict, List, Set, Tuple

HEADING_RE = re.compile(r"^\s*(#{1,6})\s+(.*)$")
CITATION_ITEM_RE = re.compile(r"^\s*(\d+)\.\s+\*\*([^*]+)\*\*\s*(?:[-:])\s*(.+)$")
PASS_COND_RE = re.compile(r"\bPASS\b|合格", re.IGNORECASE)
FAIL_COND_RE = re.compile(r"\b(?:FAIL|HOLD|BLOCK|REFUSE)\b|不合格|差し戻し|要修正|保留", re.IGNORECASE)
THRESHOLD_OR_CRITERION_RE = re.compile(
    r"(?:>=|<=|>|<|==|\d+\s*/\s*\d+|\d+\s*(?:%|px|pt|chars?|words?|lines?|items?|points?|steps?|months?|hours?|x|:1|文字|点|つ|個|件|案|行|倍)|\b\d+\b|"
    r"\b(?:zero|none|every|all|exact|explicit|verified|observable|binary|quoted|dated|separate|named)\b)",
    re.IGNORECASE,
)

# Generic words that must NOT be the sole answer_checks.must_include_any tokens
GENERIC_FILLER = {
    "explicit", "justified", "outputs", "output", "includes", "include", "gives", "give",
    "provides", "provide", "states", "state", "checks", "check", "returns", "return",
    "shows", "show", "uses", "use", "concrete", "clear", "valid", "proper", "complete",
    "full", "good", "better", "strong", "honest", "specific", "real", "true", "false",
}


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :])
    return text


def extract_author_and_keywords(title: str, citation_rest: str) -> List[str]:
    """Return distinctive framework/author match terms (case-insensitive)."""
    terms: Set[str] = set()
    # Clean title words (>= 4 chars, excluding common words)
    stop = {
        "with", "from", "that", "this", "when", "into", "over", "under", "primary",
        "method", "model", "framework", "principles", "principle", "rules", "rule",
        "design", "check", "checks", "discipline", "system", "guide", "context",
        "boundary", "supporting", "exclusive", "based", "level", "long", "term",
        "short", "first", "stage", "stages", "five", "three", "four", "six", "ten",
        "and", "for", "the", "of", "in", "on", "to", "vs",
    }
    for w in re.findall(r"[A-Za-z][A-Za-z0-9_-]{2,}", title):
        wl = w.lower()
        if wl not in stop and len(wl) >= 3:
            terms.add(wl)
    # Extract author surnames from before the first italic *Title* or quote "..."
    author_part = re.split(r'[*",]', citation_rest)[0]
    # Also grab capitalized words right before a comma or year
    for m in re.finditer(r"\b([A-Z][a-zA-Z\u00c0-\u024f]{2,})\b", author_part):
        wl = m.group(1).lower()
        if wl not in {"the", "and", "for", "with", "plain", "action", "information", "network", "federal", "world", "wide", "web", "consortium"}:
            terms.add(wl)
    # Also check for W3C / WCAG / PLAIN / MECE / SCQA / EVE / CEP / PKM / ELM / MAP / POP / POD / LTV / CAC / ROAS
    for m in re.finditer(r"\b(WCAG|W3C|PLAIN|MECE|SCQA|EVE|CEP|CEPs|PKM|ELM|B=MAP|SUCCESs|POP|POD|LTV|CAC|ROAS|CM2|OEM|OE)\b", title + " " + citation_rest):
        terms.add(m.group(1).lower())
    return sorted(terms)


def parse_primary_frameworks(skill_md: str) -> List[Dict[str, object]]:
    body = strip_frontmatter(skill_md)
    in_pf = False
    frameworks: List[Dict[str, object]] = []
    for line in body.splitlines():
        hm = HEADING_RE.match(line)
        if hm:
            title = hm.group(2).strip().lower()
            in_pf = title.startswith("primary frameworks")
            continue
        if not in_pf:
            continue
        cm = CITATION_ITEM_RE.match(line)
        if cm:
            num = int(cm.group(1))
            name = cm.group(2).strip()
            rest = cm.group(3).strip()
            if name.lower().startswith("when not to use"):
                continue
            frameworks.append({
                "index": num,
                "name": name,
                "citation": rest,
                "match_terms": extract_author_and_keywords(name, rest),
            })
    return frameworks


def extract_operational_blocks(skill_texts: Dict[str, str]) -> List[str]:
    """Extract numbered steps / gate blocks from operational sections (excluding STAC, Primary Frameworks, Changelog)."""
    blocks: List[str] = []
    excluded_headings = ("objective and test", "primary frameworks", "changelog", "version note", "history")
    for path in sorted(skill_texts.keys()):
        if os.path.basename(path).upper() == "HISTORY.MD":
            continue
        body = strip_frontmatter(skill_texts[path])
        in_excluded = False
        current_block: List[str] = []
        for line in body.splitlines():
            hm = HEADING_RE.match(line)
            if hm:
                if current_block:
                    blocks.append("\n".join(current_block))
                    current_block = []
                ht = hm.group(2).strip().lower()
                in_excluded = any(ht.startswith(ex) for ex in excluded_headings)
                if not in_excluded:
                    current_block.append(line)
                continue
            if in_excluded:
                continue
            # Start a new block on numbered step or bullet gate header
            if re.match(r"^\s*(?:\d+\.|[-*]\s+\*\*(?:Gate|Step|FW-|Check))", line, re.IGNORECASE):
                if current_block:
                    blocks.append("\n".join(current_block))
                current_block = [line]
            elif line.strip():
                current_block.append(line)
            else:
                if current_block:
                    blocks.append("\n".join(current_block))
                    current_block = []
        if current_block:
            blocks.append("\n".join(current_block))
    return blocks


def parse_eval_cases(cases_yaml: str) -> Dict[str, Dict[str, object]]:
    cases: Dict[str, Dict[str, object]] = {}
    current = None
    section = None
    for raw in cases_yaml.splitlines():
        m = re.match(r"^  ([A-Za-z0-9_-]+):\s*$", raw)
        if m:
            current = m.group(1)
            cases[current] = {"prompt": "", "pass": [], "fail": []}
            section = None
            continue
        if current is None:
            continue
        m = re.match(r"^    (prompt|pass|fail|with_vs_without_skill):\s*(.*)$", raw)
        if m:
            section = m.group(1)
            if section == "prompt":
                cases[current]["prompt"] = m.group(2).strip().strip('"')
            continue
        m = re.match(r'^      - "(.*)"\s*$', raw)
        if m and section in ("pass", "fail"):
            cases[current][section].append(m.group(1))  # type: ignore[union-attr]
    return cases


def check_skill_operationalized(
    skill: str,
    skill_texts: Dict[str, str],
    cases_yaml: str | None,
    assertions_json: Dict[str, object] | None,
) -> Dict[str, object]:
    skill_md = None
    for k, v in skill_texts.items():
        if os.path.basename(k) == "SKILL.md":
            skill_md = v
            break
    if skill_md is None:
        return {"skill": skill, "status": "FAIL", "error": "SKILL.md not found", "cited": 0, "operationalized": 0, "failures": ["SKILL.md missing"]}

    frameworks = parse_primary_frameworks(skill_md)
    if not frameworks:
        return {"skill": skill, "status": "FAIL", "cited": 0, "operationalized": 0, "failures": ["No Primary Frameworks found"]}

    op_blocks = extract_operational_blocks(skill_texts)
    cases = parse_eval_cases(cases_yaml) if cases_yaml else {}
    assert_cases = (assertions_json.get("cases", {}) if isinstance(assertions_json, dict) else {}) or {}

    failures: List[str] = []
    operationalized = 0
    matched_steps: List[Dict[str, str]] = []

    for fw in frameworks:
        fw_name = str(fw["name"])
        terms: List[str] = list(fw["match_terms"])  # type: ignore[arg-type]

        # 1. Find matching operational body block with explicit PASS and FAIL/HOLD + threshold/criterion
        step_match = None
        for blk in op_blocks:
            blk_low = blk.lower()
            if not any(t in blk_low for t in terms):
                continue
            if PASS_COND_RE.search(blk) and FAIL_COND_RE.search(blk) and THRESHOLD_OR_CRITERION_RE.search(blk):
                step_match = blk.splitlines()[0].strip()[:140]
                break
        if not step_match:
            failures.append(f"Framework '{fw_name}' has no operational body step with explicit PASS/FAIL condition and threshold/criterion")

        # 2. Find matching eval case referencing this framework + non-generic assertions
        eval_match = None
        for cid, cdata in cases.items():
            blob = (cid + " " + str(cdata["prompt"]) + " " + " ".join(cdata["pass"]) + " " + " ".join(cdata["fail"])).lower()  # type: ignore[arg-type]
            if any(t in blob for t in terms):
                # Must have at least one fail criterion or refusal check
                if cdata["fail"]:
                    eval_match = cid
                    break
        if not eval_match:
            failures.append(f"Framework '{fw_name}' has no eval case in cases.yaml testing that step")

        if step_match and eval_match:
            operationalized += 1
            matched_steps.append({"framework": fw_name, "step": step_match, "eval_case": eval_match})

    # 3. Check assertions.json has domain-specific non-generic tokens for every case
    if not assertions_json:
        failures.append("Missing assertions.json")
    else:
        for cid in cases:
            ac = assert_cases.get(cid, {}).get("answer_checks", {}) if isinstance(assert_cases, dict) else {}
            must_any = ac.get("must_include_any", []) if isinstance(ac, dict) else []
            non_generic = [t for t in must_any if str(t).strip().lower() not in GENERIC_FILLER]
            if not non_generic:
                failures.append(f"Eval case '{cid}' has only generic filler in assertions.json must_include_any: {must_any}")

    return {
        "skill": skill,
        "cited": len(frameworks),
        "operationalized": operationalized,
        "status": "PASS" if not failures else "FAIL",
        "matched_steps": matched_steps,
        "failures": failures,
    }


def load_dir_md(base_dir: str) -> Dict[str, str]:
    texts: Dict[str, str] = {}
    if not os.path.isdir(base_dir):
        return texts
    for root, _, files in os.walk(base_dir):
        for f in sorted(files):
            if f.endswith(".md"):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, base_dir)
                with open(full, "r", encoding="utf-8") as fh:
                    texts[rel] = fh.read()
    return texts


def detect_changed_skills(repo: str, base: str) -> List[str]:
    res = subprocess.run(["git", "-C", repo, "diff", "--name-only", base], capture_output=True, text=True, check=True)
    skills: Set[str] = set()
    for line in res.stdout.splitlines():
        m = re.match(r"^skills/([^/]+)/.*\.md$", line.strip())
        if m:
            skills.add(m.group(1))
    return sorted(skills)


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Primary Frameworks are operationalized in body and evals.")
    ap.add_argument("--repo", default=".", help="Path to git repository")
    ap.add_argument("--base", default="origin/main", help="Base git ref to detect changed skills")
    ap.add_argument("--skills", nargs="*", help="Explicit skill slugs to check")
    ap.add_argument("--skill-dir", help="Check a single skill directory directly")
    ap.add_argument("--eval-dir", help="Eval directory when using --skill-dir")
    ap.add_argument("--skill", help="Skill slug label when using --skill-dir")
    ap.add_argument("--json", action="store_true", help="Emit JSON report")
    args = ap.parse_args()

    reports: List[Dict[str, object]] = []
    if args.skill_dir:
        slug = args.skill or os.path.basename(os.path.abspath(args.skill_dir))
        texts = load_dir_md(args.skill_dir)
        cpath = os.path.join(args.eval_dir, "cases.yaml") if args.eval_dir else ""
        apath = os.path.join(args.eval_dir, "assertions.json") if args.eval_dir else ""
        cy = open(cpath, encoding="utf-8").read() if cpath and os.path.isfile(cpath) else None
        aj = json.load(open(apath, encoding="utf-8")) if apath and os.path.isfile(apath) else None
        reports.append(check_skill_operationalized(slug, texts, cy, aj))
    else:
        skills = args.skills if args.skills else detect_changed_skills(args.repo, args.base)
        for slug in skills:
            sdir = os.path.join(args.repo, "skills", slug)
            edir = os.path.join(args.repo, "evals", slug)
            texts = load_dir_md(sdir)
            cpath = os.path.join(edir, "cases.yaml")
            apath = os.path.join(edir, "assertions.json")
            cy = open(cpath, encoding="utf-8").read() if os.path.isfile(cpath) else None
            aj = json.load(open(apath, encoding="utf-8")) if os.path.isfile(apath) else None
            reports.append(check_skill_operationalized(slug, texts, cy, aj))

    total_cited = sum(int(r["cited"]) for r in reports)
    total_op = sum(int(r["operationalized"]) for r in reports)
    failing = sum(1 for r in reports if r["status"] != "PASS")
    overall = "PASS" if failing == 0 else "FAIL"

    if args.json:
        print(json.dumps({
            "skills": reports,
            "total_cited": total_cited,
            "total_operationalized": total_op,
            "failing": failing,
            "result": overall,
        }, indent=2, ensure_ascii=False))
    else:
        for r in reports:
            print(f"skill={r['skill']} cited={r['cited']} operationalized={r['operationalized']} status={r['status']}")
            for f in r["failures"]:  # type: ignore[index]
                print(f"  FAIL: {f}")
        print(f"TOTAL skills={len(reports)} cited={total_cited} operationalized={total_op} failing={failing} RESULT={overall}")
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
