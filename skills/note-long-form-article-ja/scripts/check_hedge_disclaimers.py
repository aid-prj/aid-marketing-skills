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
    "わかりません",
    "確認できていません",
    "かどうかは不明",
)
PATTERN_RE = re.compile("|".join(PATTERNS))

# Exact allowed disclosure texts, compared after trimming surrounding whitespace.
DISCLOSURE_TEXTS = (
    "広告",
    "【広告】",
    "[広告]",
    "（広告）",
    "(広告)",
    "この記事にはアフィリエイト広告が含まれています。",
    "広告開示：この記事にはアフィリエイト広告が含まれています。",
    "出版社から献本を受けました。",
    "献本開示：出版社から献本を受けました。",
)
# Narrow name slots: one word of letters, digits, dots or hyphens, up to 20 characters.
NAME_SLOT = r"[0-9A-Za-zァ-ヶー一-龯々&][0-9A-Za-zァ-ヶー一-龯々&.-]{0,19}"
DISCLOSURE_RE = re.compile(
    NAME_SLOT + r"のアソシエイトとして、" + NAME_SLOT + r"は適格販売により収入を得ています。?"
)

QUOTED_RE = re.compile(r"「[^」]*」|『[^』]*』|“[^”]*”|\"[^\"\n]*\"")


def is_disclosure(line: str) -> bool:
    s = line.strip()
    if s in DISCLOSURE_TEXTS:
        return True
    return bool(DISCLOSURE_RE.fullmatch(s)) and not PATTERN_RE.search(s)


def check(text: str):
    findings = []
    for number, raw in enumerate(text.splitlines(), 1):
        if is_disclosure(raw):
            continue
        line = raw.strip()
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
            if m.group(0) in ("分かりません", "わかりません") and m.start() in quoted:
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
