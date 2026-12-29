#!/usr/bin/env python3
"""Lint for seller-side value labels before a handoff to the Brand Holotype Model or the Perception Flow Model.

Objective: the consumer must be able to perceive the benefit. A label of the form
"<modifier>価値" (for example a functional, emotional or experiential value label) names what
the seller thinks matters and often hides what the buyer gets. Such a phrase is rewritten as a
benefit seen from the consumer's side before it enters the Brand Holotype Model or the
Perception Flow Model. Source: 音部大輔『ブランディングの文法 意味と市場の創造』
(宣伝会議, 2026), pp. 115-116.

Usage:
  python3 check_value_language.py FILE [FILE ...]
  python3 check_value_language.py --json FILE

Exit codes: 0 no flagged phrase; 1 at least one flagged phrase (VALUE_LANGUAGE_LABEL);
2 usage error or unreadable file.

Mechanical backstop: the lint only finds the label form. Whether a rewrite is a real
consumer-side benefit is judged by the skill's own benefit rules, not by this script.
A line that quotes a label only to discuss it can be marked with the token
value-language-lint: quoted-example, and is then skipped.
"""
import json
import re
import sys
import unicodedata

# Modifier + 価値, where the modifier is one or more Japanese or Latin word characters.
# 価値観 (a person's values) is not a value label and is excluded.
LABEL = re.compile(r"([一-龥ぁ-んァ-ヶーA-Za-z0-9０-９]{1,10}?)価値(?!観)")
SKIP_MARK = "value-language-lint: quoted-example"
# Bare 価値 with no modifier is not the "<modifier>価値" form.
CODE = "VALUE_LANGUAGE_LABEL"


def scan_text(text):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        if SKIP_MARK in line:
            continue
        norm = unicodedata.normalize("NFKC", line)
        for m in LABEL.finditer(norm):
            hits.append({"line": n, "phrase": m.group(0), "code": CODE})
    return hits


def main(argv):
    args = [a for a in argv if a != "--json"]
    as_json = "--json" in argv
    if not args:
        print(__doc__)
        return 2
    results = []
    for path in args:
        try:
            text = open(path, encoding="utf-8").read()
        except (OSError, UnicodeDecodeError) as e:
            print(f"cannot read {path}: {e}")
            return 2
        for h in scan_text(text):
            h["file"] = path
            results.append(h)
    if as_json:
        print(json.dumps({"hits": results, "count": len(results)}, ensure_ascii=False, indent=1))
    else:
        for h in results:
            print(f"{h['code']} {h['file']}:{h['line']}: {h['phrase']} -> rewrite as a consumer-side benefit before the Brand Holotype Model or the Perception Flow Model")
        print(f"flagged={len(results)}")
    return 1 if results else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
