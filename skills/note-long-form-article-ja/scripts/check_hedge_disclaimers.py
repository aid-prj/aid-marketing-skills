#!/usr/bin/env python3
"""Find hedge and knowledge-disclaimer lines in a public Japanese Note draft.

Objective: public Japanese drafts speak directly to the reader without narrating
the limits of the article's own knowledge.
Usage: python3 check_hedge_disclaimers.py <public-draft.md>
"""
import re
import sys
from pathlib import Path

PATTERNS = (
    "見つかっていません",
    "現時点では",
    "時点では",
    "分かりません",
    "確認できていません",
    "かどうかは不明",
)
PATTERN_RE = re.compile("|".join(PATTERNS))

# Whole-line allowlist for legally required disclosures. A disclosure on its own
# line does not exempt neighbouring lines or text written after an inline label.
LABEL = r"(?:【広告】|\[広告\]|（広告）|\(広告\)|広告)"
DISCLOSURE_RE = re.compile(
    "(?:" + "|".join((
        LABEL,
        r"(?:広告|広告開示|アフィリエイト開示)[：:].+",
        r"(?:この記事|本記事|このページ)には(?:アフィリエイト)?広告(?:リンク)?が含まれ(?:ています|ます)。?",
        r"アソシエイト開示[：:].+",
        r"[^。、\n]{1,40}のアソシエイトとして、[^。\n]*(?:収入|報酬)を得ています。?",
        r"(?:献本|献本開示)(?:[：:].+)?",
        r"[^。、\n]{1,40}(?:から|より)献本を受け(?:ました|ています)。?",
    )) + ")"
)
INLINE_AD_LABEL_RE = re.compile(r"^(?:【広告】|\[広告\]|（広告）|\(広告\))\s*")
QUOTED_RE = re.compile(r"「[^」]*」|『[^』]*』|“[^”]*”|\"[^\"\n]*\"")


def is_disclosure(line: str) -> bool:
    s = line.strip()
    if len(s) > 4 and s.startswith("**") and s.endswith("**"):
        s = s[2:-2].strip()
    return bool(DISCLOSURE_RE.fullmatch(s))


def check(text: str):
    findings = []
    for number, raw in enumerate(text.splitlines(), 1):
        if is_disclosure(raw):
            continue
        line = raw.strip()
        line = INLINE_AD_LABEL_RE.sub("", line)
        # 分かりません is a hedge when it is the author's own voice. Quoted dialogue,
        # quoted citations and Markdown blockquotes carry someone else's words.
        # Any remaining occurrence counts, because Japanese often omits the subject.
        quoted = set()
        if line.startswith(">"):
            quoted = set(range(len(line)))
        else:
            for q in QUOTED_RE.finditer(line):
                quoted.update(range(q.start(), q.end()))
        for m in PATTERN_RE.finditer(line):
            if m.group(0) == "分かりません" and m.start() in quoted:
                continue
            findings.append((number, m.group(0), raw.strip()))
    return findings


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: python3 check_hedge_disclaimers.py <public-draft.md>", file=sys.stderr)
        return 2
    try:
        text = Path(args[0]).read_text(encoding="utf-8")
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    findings = check(text)
    for number, phrase, line in findings:
        print(f"[HEDGE_DISCLAIMER_FOUND] line {number}: {phrase}: {line}")
    if findings:
        return 1
    print("PASS: no hedge disclaimers found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
