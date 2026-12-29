#!/usr/bin/env python3
"""Mechanical rule-preservation check for additive skill hardening (v2).

Extracts every normative line (including normative contract lines inside fenced
code blocks), modal/obligation verbs, negation polarity, numeric thresholds
(both unit-bearing and bare integers), field/contract tokens, hold rules,
handoffs, and cross-references from a skill's base version (SKILL.md +
references/*.md) and verifies each is mapped in the ACTIVE new version
(excluding Changelog, HISTORY, and Legacy/Optional/Do-Not-Enforce sections),
unless explicitly retired in Changelog with an objective-traced reason.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from typing import Dict, List, Set, Tuple

FENCE = chr(96) * 3
BT = chr(96)

# Normative signal patterns (English + Japanese)
NORMATIVE_RE = re.compile(
    r"(?:"
    r"\b(?:must not|must|never|always|required|mandatory|shall not|shall|hard rule|gate|hold|refuse|"
    r"fail|block|pass|floor|ceiling|cap|limit|at least|at most|no more than|"
    r"minimum|maximum|do not|don't|cannot|can't|banned|forbid|forbidden|prohibited|exempt|"
    r"handoff|hand off|route to|pass to|invoke|verify|threshold|contract|"
    r"every|each|all|only|min_[a-z0-9_]+|max_[a-z0-9_]+|must_include[a-z0-9_]*|require_[a-z0-9_]+|"
    r"mode\s*\d+|arc\s+[a-z]|stage\s*\d+|tier\s*\d+|f[1-9]\b)\b"
    r"|(?:必須|禁止|必ず|絶対|不可|以上|以下|未満|以内|まで|全角|半角|保留|停止|拒否|"
    r"引き継|渡す|検証|出力|ルール|ゲート|厳守|前提|上限|下限|基準|原則|例外)"
    r"|(?:>=|<=|!=|==)"
    r")",
    re.IGNORECASE,
)

# Frequency / scope quantifiers. Strong forms (always, never, every, each, all) are obligations of
# coverage; weakening them (always -> usually, never -> rarely, every -> most, all -> some) is a
# softening and must be caught. Each quantifier is tracked by its own count inside the matched window.
QUANTIFIER_RE = re.compile(
    r"\b(?:always|never|every|each|all|usually|rarely|sometimes|occasionally|often|mostly|most|some|seldom)\b"
    r"|(?:必ず|常に|絶対|すべて|全て|通常|まれに)",
    re.IGNORECASE,
)
STRONG_QUANTIFIERS = {"always", "never", "every", "each", "all", "必ず", "常に", "絶対", "すべて", "全て"}

# Modal & negation tokens that must never be silently softened or flipped
MODAL_NEGATION_RE = re.compile(
    r"(?:"
    r"\b(?:must\s+not|shall\s+not|do\s+not|don't|cannot|can't|never|must|shall|required|mandatory|"
    r"forbidden|prohibited|banned|not|without)\b"
    r"|(?:必須|禁止|必ず|絶対|不可|厳守)"
    r")",
    re.IGNORECASE,
)

# Unit-bearing / operator / range numeric tokens
NUMBER_TOKEN_RE = re.compile(
    r"(?:"
    r"(?:>=|<=|>|<|==|!=)\s*\d+(?:\.\d+)?(?:\s*/\s*\d+(?:\.\d+)?)?(?:\s*%)?"
    r"|\b\d+(?:\.\d+)?\s*/\s*\d+(?:\.\d+)?\b"
    r"|\b\d+(?:\.\d+)?\s*[-\u2013\u2014~〜]\s*\d+(?:\.\d+)?(?:\s*(?:%|px|pt|KB|MB|B|chars?|characters?|words?|lines?|items?|steps?|days?|hours?|minutes?|seconds?|文字|全角|半角|点|枚|行|件|回|倍))?"
    r"|\b\d+(?:\.\d+)?\s*(?:%|px|pt|em|rem|KB|MB|B|chars?|characters?|words?|lines?|items?|steps?|days?|hours?|minutes?|seconds?|文字|全角|半角|点|枚|行|件|回|倍)"
    r"|\b\d+:\d+\b"
    r"|\b\d+x\d+\b"
    r")",
    re.IGNORECASE,
)

# Bare integers / decimals in normalized normative lines (after list markers are stripped)
BARE_NUMBER_RE = re.compile(r"(?<![A-Za-z0-9_.-])\d+(?:\.\d+)?(?![A-Za-z0-9_.-])")

# Backticked identifiers, fields, slugs, scripts, modes
BACKTICK_TOKEN_RE = re.compile(BT + r"([^" + BT + r"]{2,80})" + BT)

# Explicit cross-references to skills, scripts, or reference files
XREF_RE = re.compile(
    r"(?:skills/[a-z0-9][a-z0-9_-]*|scripts/[a-z0-9_.-]+\.py|references/[a-z0-9_.-]+\.md)",
    re.IGNORECASE,
)

# Kebab-case skill-like slugs (at least two hyphens)
SLUG_RE = re.compile(r"\b[a-z][a-z0-9]*(?:-[a-z0-9]+){2,}\b")

# Explicit retirement syntax in Changelog:
#   - RETIRED: <rule or token> | Reason: <objective-traced reason>
RETIRED_LINE_RE = re.compile(
    r"^\s*[-*]\s*(?:\*\*)?RETIRED(?:\*\*)?\s*:\s*(.+?)\s*(?:\||\u2014|--|;)\s*(?:\*\*)?(?:Objective\s+)?Reason(?:\*\*)?\s*:\s*(.+)$",
    re.IGNORECASE,
)

TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{2,}:?\s*\|)+\s*:?-{2,}:?\s*\|?\s*$")
HR_RE = re.compile(r"^\s*(?:---+|\*\*\*+|___+)\s*$")
HEADING_RE = re.compile(r"^\s*#{1,6}\s+")
CHANGELOG_HEADING_RE = re.compile(r"^\s*#{1,3}\s+.*(?:changelog|history|version\s+history|改訂履歴|変更履歴)", re.IGNORECASE)
NON_ENFORCED_HEADING_RE = re.compile(
    r"^\s*#{1,6}\s+.*(?:legacy|deprecated|ignored|do\s+not\s+enforce|not\s+enforced|"
    r"optional\s*/\s*do\s+not\s+enforce|obsolete|retired\s+rules|archive\b)",
    re.IGNORECASE,
)


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :])
    return text


def normalize_line(line: str) -> str:
    s = line.strip()
    s = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+|>\s+)", "", s)
    s = s.replace("**", "").replace("__", "")
    s = re.sub(r"Skill version:\s*v?\d+\.\d+\.\d+", "Skill version: <VER>", s, flags=re.IGNORECASE)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def normalize_corpus(texts: Dict[str, str]) -> str:
    parts = []
    for path in sorted(texts.keys()):
        body = strip_frontmatter(texts[path])
        in_excluded = os.path.basename(path).upper() == "HISTORY.MD"
        for line in body.splitlines():
            if HEADING_RE.match(line):
                in_excluded = (
                    bool(CHANGELOG_HEADING_RE.match(line))
                    or bool(NON_ENFORCED_HEADING_RE.match(line))
                    or os.path.basename(path).upper() == "HISTORY.MD"
                )
                continue
            if in_excluded:
                continue
            if line.strip().startswith(FENCE):
                continue
            n = normalize_line(line)
            if n:
                parts.append(n)
    return "\n".join(parts)


def extract_modal_tokens(norm_line: str) -> Set[str]:
    tokens: Set[str] = set()
    for m in MODAL_NEGATION_RE.finditer(norm_line):
        tok = re.sub(r"\s+", " ", m.group(0).strip().lower())
        tokens.add(tok)
    return tokens


def extract_tokens(raw_line: str) -> Set[str]:
    norm = normalize_line(raw_line)
    tokens: Set[str] = set()
    for m in NUMBER_TOKEN_RE.finditer(norm):
        tok = re.sub(r"\s+", "", m.group(0)).lower()
        tokens.add(tok)
    for m in BARE_NUMBER_RE.finditer(norm):
        tokens.add(m.group(0))
    for m in BACKTICK_TOKEN_RE.finditer(raw_line):
        tok = m.group(1).strip()
        if len(tok) >= 2 and not tok.startswith("http"):
            tokens.add(tok)
    for m in XREF_RE.finditer(raw_line):
        tokens.add(m.group(0))
    for m in SLUG_RE.finditer(raw_line):
        tokens.add(m.group(0))
    return tokens


def content_words(text: str) -> Set[str]:
    # Note: 'not', 'no', 'never', 'must', 'shall' are NEVER stopwords!
    words = re.findall(r"[a-zA-Z0-9_-]{2,}|[\u3040-\u30ff\u4e00-\u9fff]{2,}", text.lower())
    stop = {
        "the", "and", "for", "with", "that", "this", "from", "are", "you",
        "your", "can", "will", "have", "has", "was", "were", "but", "into", "when",
        "before", "after", "only", "each", "every", "all", "any", "use", "using",
        "to", "of", "in", "on", "at", "by", "as", "is", "be", "or", "an", "it",
    }
    return {w for w in words if w not in stop}


def extract_retirements(new_texts: Dict[str, str]) -> List[Tuple[str, str]]:
    retirements: List[Tuple[str, str]] = []
    for path, text in new_texts.items():
        in_changelog = os.path.basename(path).upper() == "HISTORY.MD"
        for line in strip_frontmatter(text).splitlines():
            if HEADING_RE.match(line):
                in_changelog = bool(CHANGELOG_HEADING_RE.match(line)) or os.path.basename(path).upper() == "HISTORY.MD"
                continue
            if in_changelog:
                m = RETIRED_LINE_RE.match(line)
                if m:
                    target = normalize_line(m.group(1))
                    reason = normalize_line(m.group(2))
                    if target and len(reason) >= 10:
                        retirements.append((target, reason))
    return retirements


def is_normative_line(raw_line: str) -> bool:
    s = raw_line.strip()
    if not s or TABLE_SEP_RE.match(s) or HR_RE.match(s) or HEADING_RE.match(s):
        return False
    if s.startswith(FENCE):
        return False
    if len(normalize_line(s)) < 8:
        return False
    if NORMATIVE_RE.search(s):
        return True
    if NUMBER_TOKEN_RE.search(s):
        return True
    if XREF_RE.search(s) or SLUG_RE.search(s):
        return True
    return False


def extract_normative_items(base_texts: Dict[str, str]) -> List[Dict[str, object]]:
    items: List[Dict[str, object]] = []
    seen_norm: Set[str] = set()
    for path in sorted(base_texts.keys()):
        body = strip_frontmatter(base_texts[path])
        in_excluded = os.path.basename(path).upper() == "HISTORY.MD"
        for lineno, raw in enumerate(body.splitlines(), start=1):
            if raw.strip().startswith(FENCE):
                continue
            if HEADING_RE.match(raw):
                in_excluded = (
                    bool(CHANGELOG_HEADING_RE.match(raw))
                    or bool(NON_ENFORCED_HEADING_RE.match(raw))
                    or os.path.basename(path).upper() == "HISTORY.MD"
                )
                continue
            if in_excluded:
                continue
            if not is_normative_line(raw):
                continue
            norm = normalize_line(raw)
            if norm in seen_norm:
                continue
            seen_norm.add(norm)
            items.append({
                "file": path,
                "line": lineno,
                "raw": raw.strip(),
                "norm": norm,
                "tokens": sorted(extract_tokens(raw)),
                "modals": sorted(extract_modal_tokens(norm)),
            })
    return items


def line_matches_retired(item: Dict[str, object], retirements: List[Tuple[str, str]]) -> Tuple[bool, str]:
    norm = str(item["norm"]).lower()
    tokens = [t.lower() for t in item["tokens"]]  # type: ignore[index]
    for target, reason in retirements:
        t_low = target.lower()
        if t_low in norm or norm in t_low:
            return True, f"{target} ({reason})"
        if any(len(tok) >= 4 and tok in t_low for tok in tokens):
            t_words = content_words(t_low)
            n_words = content_words(norm)
            if t_words and len(t_words & n_words) / len(t_words) >= 0.5:
                return True, f"{target} ({reason})"
    return False, ""


def token_in_text(tok: str, text_lower: str, text_compact: str) -> bool:
    tl = tok.lower()
    if re.fullmatch(r"\d+(?:\.\d+)?", tl):
        # Match bare number on numeric boundary so '1' does not match '10' or '15'
        return bool(re.search(r"(?<![0-9.])" + re.escape(tl) + r"(?![0-9.])", text_lower))
    return re.sub(r"\s+", "", tl) in text_compact


def quantifier_counts(text: str) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for m in QUANTIFIER_RE.finditer(text):
        tok = m.group(0).lower()
        counts[tok] = counts.get(tok, 0) + 1
    return counts


def quantifiers_preserved(base_norm: str, win_lower: str) -> bool:
    """Every strong quantifier in the base rule must still appear at least as often in the window."""
    base_q = quantifier_counts(base_norm)
    win_q = quantifier_counts(win_lower)
    for tok in STRONG_QUANTIFIERS:
        if base_q.get(tok, 0) > win_q.get(tok, 0):
            return False
    return True


def modals_preserved(base_modals: List[str], win_lower: str) -> bool:
    if not base_modals:
        return True
    win_modals = extract_modal_tokens(win_lower)
    for m in base_modals:
        if m not in win_modals:
            return False
    # Guard against polarity flip: if base has no negation modal, window shouldn't inject 'must not'/'never' etc., and vice versa
    neg_set = {"must not", "shall not", "do not", "don't", "cannot", "can't", "never", "not", "without", "禁止", "不可"}
    base_has_neg = any(m in neg_set for m in base_modals)
    win_has_neg = any(m in neg_set for m in win_modals)
    if base_has_neg != win_has_neg:
        return False
    return True


def check_skill_preservation(
    skill: str,
    base_texts: Dict[str, str],
    new_texts: Dict[str, str],
) -> Dict[str, object]:
    items = extract_normative_items(base_texts)
    retirements = extract_retirements(new_texts)

    new_norm_corpus = normalize_corpus(new_texts)
    new_norm_corpus_lower = new_norm_corpus.lower()
    new_norm_corpus_compact = re.sub(r"\s+", "", new_norm_corpus_lower)
    new_lines = new_norm_corpus.splitlines()
    new_lines_lower = [l.lower() for l in new_lines]

    mapped = 0
    retired = 0
    unmapped_items: List[Dict[str, object]] = []
    retired_items: List[Dict[str, object]] = []

    for item in items:
        norm = str(item["norm"])
        tokens: List[str] = list(item["tokens"])  # type: ignore[arg-type]
        modals: List[str] = list(item["modals"])  # type: ignore[arg-type]

        # 1. Exact normalized substring match in active new corpus
        if norm in new_norm_corpus:
            mapped += 1
            continue

        # 2. Token + modal/polarity + high-overlap line/window match
        norm_words = content_words(norm)
        tokens_ok = all(token_in_text(tok, new_norm_corpus_lower, new_norm_corpus_compact) for tok in tokens)
        matched_fuzzy = False
        if tokens_ok and norm_words:
            for idx in range(len(new_lines_lower)):
                win = new_lines_lower[idx]
                win2 = win + " " + new_lines_lower[idx + 1] if idx + 1 < len(new_lines_lower) else win
                win_compact = re.sub(r"\s+", "", win2)
                if not all(token_in_text(tok, win2, win_compact) for tok in tokens):
                    continue
                if not modals_preserved(modals, win2):
                    continue
                if not quantifiers_preserved(norm, win2):
                    continue
                w_words = content_words(win2)
                overlap = len(norm_words & w_words) / len(norm_words)
                if overlap >= 0.85:
                    matched_fuzzy = True
                    break
        if matched_fuzzy:
            mapped += 1
            continue

        # 3. Check explicit retirement in Changelog with objective-traced reason
        is_ret, ret_desc = line_matches_retired(item, retirements)
        if is_ret:
            retired += 1
            retired_items.append({
                "file": item["file"],
                "line": item["line"],
                "rule": norm,
                "retirement": ret_desc,
            })
            continue

        # 4. Unmapped
        missing_tokens = [
            tok for tok in tokens
            if not token_in_text(tok, new_norm_corpus_lower, new_norm_corpus_compact)
        ]
        unmapped_items.append({
            "file": item["file"],
            "line": item["line"],
            "rule": norm,
            "missing_tokens": missing_tokens,
        })

    return {
        "skill": skill,
        "total_base_rules": len(items),
        "mapped": mapped,
        "retired": retired,
        "unmapped": len(unmapped_items),
        "status": "PASS" if len(unmapped_items) == 0 else "FAIL",
        "retired_items": retired_items,
        "unmapped_items": unmapped_items,
    }


def git_run(repo: str, args: List[str]) -> str:
    res = subprocess.run(
        ["git", "-C", repo] + args,
        capture_output=True,
        text=True,
        check=True,
    )
    return res.stdout


def load_git_skill_texts(repo: str, ref: str, skill: str) -> Dict[str, str]:
    prefix = f"skills/{skill}/"
    try:
        out = git_run(repo, ["ls-tree", "-r", "--name-only", ref, prefix])
    except subprocess.CalledProcessError:
        return {}
    texts: Dict[str, str] = {}
    for rel in out.splitlines():
        if rel.endswith(".md"):
            texts[rel] = git_run(repo, ["show", f"{ref}:{rel}"])
    return texts


def load_dir_skill_texts(base_dir: str, prefix: str = "") -> Dict[str, str]:
    texts: Dict[str, str] = {}
    if not os.path.isdir(base_dir):
        return texts
    for root, _, files in os.walk(base_dir):
        for f in sorted(files):
            if f.endswith(".md"):
                full = os.path.join(root, f)
                rel = os.path.relpath(full, base_dir)
                key = os.path.join(prefix, rel) if prefix else rel
                with open(full, "r", encoding="utf-8") as fh:
                    texts[key] = fh.read()
    return texts


def detect_changed_skills(repo: str, base: str, head: str | None) -> List[str]:
    diff_args = ["diff", "--name-only", base] if head is None else ["diff", "--name-only", f"{base}...{head}"]
    out = git_run(repo, diff_args)
    skills: Set[str] = set()
    for line in out.splitlines():
        m = re.match(r"^skills/([^/]+)/.*\.md$", line.strip())
        if m:
            skills.add(m.group(1))
    return sorted(skills)


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify rule preservation for hardened skills.")
    ap.add_argument("--repo", default=".", help="Path to git repository")
    ap.add_argument("--base", default="origin/main", help="Base git ref to compare against")
    ap.add_argument("--head", default=None, help="Optional head git ref (default: working tree)")
    ap.add_argument("--skills", nargs="*", help="Explicit skill slugs to check")
    ap.add_argument("--base-dir", help="Compare a directory directly instead of git ref")
    ap.add_argument("--new-dir", help="New skill directory when using --base-dir")
    ap.add_argument("--skill", help="Skill slug label when using --base-dir/--new-dir")
    ap.add_argument("--json", action="store_true", help="Emit JSON report")
    args = ap.parse_args()

    reports: List[Dict[str, object]] = []
    if args.base_dir and args.new_dir:
        slug = args.skill or os.path.basename(os.path.abspath(args.new_dir))
        base_texts = load_dir_skill_texts(args.base_dir)
        new_texts = load_dir_skill_texts(args.new_dir)
        reports.append(check_skill_preservation(slug, base_texts, new_texts))
    else:
        skills = args.skills if args.skills else detect_changed_skills(args.repo, args.base, args.head)
        for slug in skills:
            base_texts = load_git_skill_texts(args.repo, args.base, slug)
            if not base_texts:
                reports.append({
                    "skill": slug,
                    "total_base_rules": 0,
                    "mapped": 0,
                    "retired": 0,
                    "unmapped": 0,
                    "status": "PASS",
                    "retired_items": [],
                    "unmapped_items": [],
                })
                continue
            if args.head:
                new_texts = load_git_skill_texts(args.repo, args.head, slug)
            else:
                new_texts = load_dir_skill_texts(os.path.join(args.repo, "skills", slug), f"skills/{slug}")
            reports.append(check_skill_preservation(slug, base_texts, new_texts))

    total_mapped = sum(int(r["mapped"]) for r in reports)
    total_retired = sum(int(r["retired"]) for r in reports)
    total_unmapped = sum(int(r["unmapped"]) for r in reports)
    overall = "PASS" if total_unmapped == 0 else "FAIL"

    if args.json:
        print(json.dumps({
            "skills": reports,
            "total_mapped": total_mapped,
            "total_retired": total_retired,
            "total_unmapped": total_unmapped,
            "result": overall,
        }, indent=2, ensure_ascii=False))
    else:
        for r in reports:
            print(
                f"skill={r['skill']} base_rules={r['total_base_rules']} "
                f"mapped={r['mapped']} retired={r['retired']} unmapped={r['unmapped']} status={r['status']}"
            )
            for u in r["unmapped_items"][:10]:  # type: ignore[index]
                tok_str = f" missing_tokens={u['missing_tokens']}" if u["missing_tokens"] else ""
                print(f"  UNMAPPED {u['file']}:{u['line']}: {u['rule'][:120]}{tok_str}")
            if len(r["unmapped_items"]) > 10:  # type: ignore[arg-type]
                print(f"  ... and {len(r['unmapped_items']) - 10} more unmapped rules")  # type: ignore[arg-type]
        print(
            f"TOTAL skills={len(reports)} mapped={total_mapped} "
            f"retired={total_retired} unmapped={total_unmapped} RESULT={overall}"
        )
    return 0 if overall == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
