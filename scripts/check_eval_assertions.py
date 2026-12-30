#!/usr/bin/env python3
"""Build and check deterministic eval assertions.

No model is called. For every case in evals/<skill>/cases.yaml this writes
evals/<skill>/assertions.json with:
- a judging rubric copied from the case pass and fail items
- answer checks a script can run on a saved answer
- skill checks that confirm the skill text still states the behaviour the case expects

Usage:
  python3 scripts/check_eval_assertions.py . --write
  python3 scripts/check_eval_assertions.py .
  python3 scripts/check_eval_assertions.py . --answers DIR

Answer files, when present, are named <skill>__<case>__with_skill.answer.md.
Without --answers, only the assertion files and the skill checks run.
"""
import argparse
from skill_catalog import compatibility
import glob
import json
import os
import re
import sys

HOLD = ["HOLD", "Research Required", "保留", "確認", "教えて", "必要"]


def parse_cases(text):
    skill = None
    cases = {}
    current = None
    section = None
    for raw in text.splitlines():
        if raw.startswith("skill:"):
            skill = raw.split(":", 1)[1].strip()
            continue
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
            cases[current][section].append(m.group(1))
    return skill, cases


def skill_blob(repo, skill):
    parts = []
    base = os.path.join(repo, "skills", skill)
    for root, _, files in os.walk(base):
        for f in files:
            if f.endswith(".md"):
                parts.append(open(os.path.join(root, f), encoding="utf-8").read())
    return "\n".join(parts)


def quoted_terms(items):
    terms = []
    for item in items:
        terms += re.findall(r"[A-Z][A-Z0-9_ :/-]{2,}", item)
        terms += re.findall(r"[\u3040-\u30ff\u4e00-\u9fff]{2,}", item)
    clean = []
    for t in terms:
        t = t.strip(" :/-")
        if len(t) >= 2 and t not in clean:
            clean.append(t)
    return clean[:8]


def answer_checks(case):
    text = " ".join(case["pass"] + case["fail"] + [case.get("prompt", "")])
    checks = {"must_include_any": [], "must_not_include": [], "notes": []}
    if re.search(r"HOLD|Research Required|asks for|asks who|hold", text, re.I):
        checks["must_include_any"] = HOLD[:]
        checks["notes"].append("The answer should hold or ask for the missing input.")
    if "Possibly Stale" in text or "stale" in text.lower():
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["Possibly Stale", "HOLD", "stale", "再検証"]))
    if re.search(r"\bFAIL\b|\bBLOCK\b", text):
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["FAIL", "BLOCK", "不合格"]))
    if re.search(r"\bPASS\b", text) and "FAIL" not in text:
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["PASS", "合格"]))
    if "27/30" in text or "30-point" in text:
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["/30", "27"]))
    if "Skipped Skill" in text:
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["Skipped Skill", "skipped"]))
    if "receipt_id R1" in text or "R1" in case.get("prompt", ""):
        checks["must_include_any"] = list(dict.fromkeys(checks["must_include_any"] + ["R1"]))
    if not checks["must_include_any"]:
        # Fall back to distinctive terms from the pass items, so every case has a check.
        words = []
        stop = {"with","that","this","from","their","them","they","have","been","into","only","than","then","when","what","which","without","should","does","each","and","the","for","not","are","was","were","its","has","had","but","any","all","one","two","uses","use","gives","give","lists","list","checks","check","names","name","records","record","writes","write","shows","show","keeps","keep","marks","mark","returns","return","asks","ask","states","state","includes","include","makes","make","puts","put","says","say","before","after","about","also","more","most","such","same","other","some","very","will","would","can","may","must","onto","over","under","between","through","while","where","whose","who","how","why","because","against","both","being","does","done","using","used"}
        for item in case["pass"]:
            for w in re.findall(r"[A-Za-z][A-Za-z-]{3,}", item):
                if w.lower() not in stop and w not in words:
                    words.append(w)
        checks["must_include_any"] = (quoted_terms(case["pass"]) + words)[:6]
        checks["notes"].append("No fixed verdict phrase. The answer must mention at least one term from the pass criteria.")
    return checks


def skill_checks(repo, skill, case):
    blob = skill_blob(repo, skill)
    terms = quoted_terms(case["pass"])
    present = [t for t in terms if t in blob]
    required = present[:3]
    if not required:
        # The skill name itself must exist; require a short token from the skill folder name.
        token = skill.split("-")[0]
        required = [token] if token in blob else []
    return {"must_include": required}


def build(repo):
    written = []
    mirrors = compatibility(repo)
    for path in sorted(glob.glob(os.path.join(repo, "evals", "*", "cases.yaml"))):
        if os.path.basename(os.path.dirname(path)) in mirrors:
            continue
        skill, cases = parse_cases(open(path, encoding="utf-8").read())
        skill = skill or os.path.basename(os.path.dirname(path))
        out = {"skill": skill, "judged_by_model": False, "cases": {}}
        for cid, case in cases.items():
            out["cases"][cid] = {
                "rubric": {
                    "pass_if_all_true": case["pass"],
                    "fail_if_any_true": case["fail"],
                },
                "answer_checks": answer_checks(case),
                "skill_checks": skill_checks(repo, skill, case),
            }
        dest = os.path.join(os.path.dirname(path), "assertions.json")
        with open(dest, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=2)
            f.write("\n")
        written.append(dest)
    return written


def check_answer(text, checks):
    problems = []
    wanted = checks.get("must_include_any") or []
    if wanted and not any(w.lower() in text.lower() for w in wanted):
        problems.append("missing any of: " + ", ".join(wanted))
    for bad in checks.get("must_not_include") or []:
        if bad.lower() in text.lower():
            problems.append("contains forbidden: " + bad)
    for pattern in checks.get("must_match_regex") or []:
        if not re.search(pattern, text, re.M):
            problems.append("missing pattern: " + pattern)
    for pattern in checks.get("must_not_match_regex") or []:
        if re.search(pattern, text, re.M):
            problems.append("contains forbidden pattern: " + pattern)
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--answers")
    args = ap.parse_args()
    if args.write:
        for p in build(args.repo):
            print("wrote", os.path.relpath(p, args.repo))
    failures = 0
    cases_seen = 0
    answers_checked = 0
    mirrors = compatibility(args.repo)
    for path in sorted(glob.glob(os.path.join(args.repo, "evals", "*", "cases.yaml"))):
        if os.path.basename(os.path.dirname(path)) in mirrors:
            continue
        skill, cases = parse_cases(open(path, encoding="utf-8").read())
        skill = skill or os.path.basename(os.path.dirname(path))
        apath = os.path.join(os.path.dirname(path), "assertions.json")
        if not os.path.isfile(apath):
            print("MISSING assertions", skill)
            failures += 1
            continue
        data = json.load(open(apath, encoding="utf-8"))
        blob = skill_blob(args.repo, skill)
        for cid, case in cases.items():
            cases_seen += 1
            spec = data.get("cases", {}).get(cid)
            if not spec:
                print(f"MISSING case {skill}/{cid}")
                failures += 1
                continue
            rubric = spec.get("rubric", {})
            if not rubric.get("pass_if_all_true") or not rubric.get("fail_if_any_true"):
                print(f"EMPTY rubric {skill}/{cid}")
                failures += 1
            for term in spec.get("skill_checks", {}).get("must_include", []):
                if term not in blob:
                    print(f"SKILL CHECK failed {skill}/{cid}: {term}")
                    failures += 1
            if not spec.get("answer_checks", {}).get("must_include_any"):
                print(f"NO answer check {skill}/{cid}")
                failures += 1
            if args.answers:
                fn = os.path.join(args.answers, f"{skill}__{cid}__with_skill.answer.md")
                if os.path.isfile(fn):
                    answers_checked += 1
                    probs = check_answer(open(fn, encoding="utf-8").read(), spec["answer_checks"])
                    for p in probs:
                        print(f"ANSWER CHECK failed {skill}/{cid}: {p}")
                        failures += 1
    print(f"cases={cases_seen} answers_checked={answers_checked} failures={failures}")
    print("RESULT:", "PASS" if failures == 0 else "FAIL")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
