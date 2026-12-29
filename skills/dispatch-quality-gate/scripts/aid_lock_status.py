#!/usr/bin/env python3
"""Foundation record lock state, read only from the explicit document Status field."""
from __future__ import annotations

import re
from pathlib import Path

# Document status lives in front matter or in the preamble before the first subsection.
# Status fields inside later sections describe those sections, not the whole record.
FIELD_RE = re.compile(
    r"^ {0,3}(?:[-*+][ \t]+)?(?:"
    r"\*\*status(?:\*\*[ \t]*[:：]|[ \t]*[:：]\*\*)"
    r"|__status(?:__[ \t]*[:：]|[ \t]*[:：]__)"
    r"|\*status(?:\*[ \t]*[:：]|[ \t]*[:：]\*)"
    r"|status[ \t]*[:：]"
    r")[ \t]*(.*?)[ \t]*$",
    re.IGNORECASE,
)
YAML_RE = re.compile(r"""^(?:status|"status"|'status')[ \t]*:[ \t]*(.*?)[ \t]*$""", re.IGNORECASE)
HEADING_RE = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+|$)")
FENCE_RE = re.compile(r"^ {0,3}([" + chr(96) + r"]{3,}|~{3,})")

DATE = r"\d{4}-\d{2}-\d{2}(?:[ T]\d{2}:\d{2}(?::\d{2})?(?:[ \t]*JST|Z|[+-]\d{2}:?\d{2})?)?"
VER = r"(?:version[ \t]*:?[ \t]*)?v?\d+(?:\.\d+)*"
META = r"(?:(?:on|at|as of|dated)[ \t]+)?(?:%s|%s)" % (DATE, VER)
META_LIST = r"%s(?:(?:[ \t]*,[ \t]*|[ \t]+)%s)*" % (META, META)
METADATA_RE = re.compile(
    r"^(?:[ \t]*[:,]?[ \t]+)(?:%s|\(%s\)|\[%s\])\.?$" % (META_LIST, META_LIST, META_LIST),
    re.IGNORECASE,
)


STATES = [
    ("PARTIAL LOCK", r"PARTIAL(?:LY)?(?:[\s_-]+LOCK(?:ED)?)?"),
    ("NOT LOCKED", r"NOT[\s_-]+LOCKED"),
    ("UNLOCKED", r"UNLOCKED"),
    ("DRAFT", r"DRAFT"),
    ("HOLD", r"(?:ON[\s_-]+)?HOLD"),
    ("STALE", r"STALE"),
    ("PROVISIONAL", r"PROVISIONAL"),
    ("PENDING", r"PENDING"),
    ("UNFILLED", r"UNFILLED"),
]


def _clean(value):
    v = value.strip()
    for mark in ("**", "__", '"', "'", chr(96), "*"):
        if len(v) >= 2 * len(mark) and v.startswith(mark) and v.endswith(mark):
            return v[len(mark):-len(mark)].strip()
        if v.startswith(mark):
            end = v.find(mark, len(mark))
            if end > len(mark):
                inner = v[len(mark):end]
                if re.fullmatch(r"[A-Za-z][A-Za-z _-]*", inner):
                    return (inner + v[end + len(mark):]).strip()
            break
    return v


def classify(value):
    """Return (state, detail). Only state LOCKED is locked."""
    v = _clean(value)
    if not v:
        return "UNKNOWN", "empty Status field"
    if re.match(r"LOCKED(?=$|[\s.,:;()\[\]])", v):
        rest = v[len("LOCKED"):]
        if rest in ("", "."):
            return "LOCKED", "Status: LOCKED"
        if METADATA_RE.fullmatch(rest):
            return "LOCKED", "Status: LOCKED"
        # Existing records append a descriptive note or scope to the Status value.
        note = bool(re.match(r"^(?:\.[ \t]+\S.*|[ \t]+(?:as|for)[ \t]+\S.*)$", rest))
        if not note:
            parts = rest.split(". ", 1)
            note = len(parts) == 2 and bool(METADATA_RE.fullmatch(parts[0])) and bool(parts[1].strip())
        if note:
            # A contradiction in the declaration itself fails closed.
            # Later explanatory sentences, such as a previous status, do not change it.
            body = rest[1:] if rest.startswith(".") else rest
            first = re.split(r"[.!?](?:\s|$)", body, maxsplit=1)[0]
            first = re.sub(r"\b(?:previous|former|prior)\s+status\s*[:=].*", "", first, flags=re.IGNORECASE)
            bad = re.search(
                r"\b(PARTIAL(?:LY)?|UNLOCKED|NOT\s+LOCKED|DRAFT|HOLD|STALE|PROVISIONAL|PENDING|UNFILLED)\b",
                first, re.IGNORECASE,
            )
            revoked = re.search(
                r"\b(?:current\s+status|this\s+(?:record|document|file))\s*"
                r"(?:is|:|=|now)*\s*(?:now\s+)?"
                r"(PARTIAL(?:\s+LOCK)?|UNLOCKED|NOT\s+LOCKED|DRAFT|HOLD|ON\s+HOLD|STALE)\b",
                rest, re.IGNORECASE,
            )
            if bad or revoked:
                token = (bad or revoked).group(1).upper()
                if token.startswith("PARTIAL"):
                    token = "PARTIAL LOCK"
                elif token == "ON HOLD":
                    token = "HOLD"
                return token, "Status: %s (contradictory Status value %r)" % (token, v)
            return "LOCKED", "Status: LOCKED"
        return "UNKNOWN", "Status: UNKNOWN (unrecognized value %r)" % v
    for name, pat in STATES:
        if re.match(pat + r"(?=$|[^A-Za-z0-9_])", v, re.IGNORECASE):
            return name, "Status: %s" % name
    return "UNKNOWN", "Status: UNKNOWN (unrecognized value %r)" % v


def parse_lock_status(text):
    """Return (state, detail) for a record. Missing or conflicting status fails closed."""
    text = text.lstrip("\ufeff")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    if "<!--" in text:
        text = text[:text.index("<!--")]
    lines = text.splitlines()
    values = []
    start = 0
    if lines and lines[0].strip() == "---":
        end = None
        for i in range(1, len(lines)):
            if lines[i].strip() in ("---", "..."):
                end = i
                break
        if end is None:
            return "UNKNOWN", "unterminated front matter"
        for line in lines[1:end]:
            m = YAML_RE.match(line)
            if m:
                value = m.group(1)
                q = re.match(r"""^("[^"]*"|'[^']*')(?:[ \t]+#.*)?$""", value)
                if q:
                    value = q.group(1)[1:-1]
                else:
                    value = re.sub(r"(?:^|[ \t]+)#.*$", "", value).strip()
                values.append(value)
        start = end + 1

    fence = None
    seen_title = False
    for line in lines[start:]:
        f = FENCE_RE.match(line)
        if fence:
            if f and f.group(1)[0] == fence[0] and len(f.group(1)) >= len(fence) and not line[f.end():].strip():
                fence = None
            continue
        if f:
            fence = f.group(1)
            continue
        h = HEADING_RE.match(line)
        if h:
            if len(h.group(1)) == 1 and not seen_title:
                seen_title = True
                continue
            break
        m = FIELD_RE.match(line)
        if m:
            values.append(m.group(1))

    if not values:
        return "UNKNOWN", "missing Status field"
    parsed = [classify(v) for v in values]
    states = []
    for state, _ in parsed:
        if state not in states:
            states.append(state)
    if len(states) > 1:
        return "UNKNOWN", "conflicting Status fields: " + ", ".join(states)
    for item in parsed[1:]:
        if item != parsed[0]:
            return "UNKNOWN", "conflicting Status fields: " + "; ".join(d for _, d in parsed)
    return parsed[0]


def status_of_record(path):
    path = Path(path)
    if not path.is_file():
        return "MISSING"
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return "UNKNOWN (unreadable record: %s)" % exc.__class__.__name__
    state, detail = parse_lock_status(text)
    if state == "LOCKED":
        return "LOCKED"
    category = "UNKNOWN" if state == "UNKNOWN" else "UNLOCKED"
    return "%s (%s)" % (category, detail)
