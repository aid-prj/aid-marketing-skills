#!/usr/bin/env python3
"""Structural check of assets/creative-brief-template.md. No signature authentication."""
import argparse
from datetime import date
from pathlib import Path
import re


SECTIONS = ("Purpose and role", "Before perception", "After perception", "Insight",
            "Appeal content", "Tone and manner", "Considerations", "Action standard and KPI",
            "Schedule", "Approval", "No unbriefed rework")
PENDING = re.compile(r"\b(?:pending|deferred|unsigned|unapproved|unknown|tbd|tba|todo|n/?a|none|"
                     r"not (?:signed|approved)|xxx+)\b|未定|未署名|未承認|未記入|未確認|保留|承認待ち", re.I)
PLANNED = re.compile(r"planned(?:\s*:\s*pending)?|予定(?:\s*:\s*未定)?", re.I)


def filled(value):
    return (bool(re.search(r"\w", value.strip("_"))) and not PENDING.search(value)
            and not re.search(r"<[^>]*>|^\[.*\]$|^\{.*\}$", value))


def check(text, require_approved=False):
    errors, sections = [], {"": []}
    current = ""
    for line in re.sub(r"<!--.*?-->", "", text, flags=re.S).splitlines():
        line = re.sub(r"^[-*+]\s+", "", line.strip()).replace("**", "").replace("：", ":")
        heading = re.match(r"^##\s+(?:\d+\.\s+)?(.+)$", line)
        if heading:
            current = heading[1]
            if current in sections and current in SECTIONS:
                errors.append("Duplicate section: " + current)
            sections.setdefault(current, [])
        elif line and not line.startswith(("#", "Objective of this ", "<", ">")):
            sections[current].append(line)

    def field(section, label, optional=False):
        matches = [s.partition(":")[2].strip() for s in sections.get(section, [])
                   if s.startswith(label + ":")]
        if len(matches) != 1 or matches[0].casefold() == label.casefold() or (not optional and not filled(matches[0])):
            errors.append("Expected one " + label + (" field" if optional else " value"))
            return ""
        return matches[0]

    def parse_date(label, value):
        try:
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                return date.fromisoformat(value)
        except ValueError:
            pass
        errors.append(label + " needs a calendar date (YYYY-MM-DD)")

    for label in ("Project name", "Project ID", "Brief author"):
        field("", label)
    status = field("", "Status").lower()
    approved = status in ("accepted", "approved")
    if not approved and (require_approved or status not in ("draft", "issued")):
        errors.append("Expected accepted/approved status" if require_approved else "Invalid status")

    content = {}
    for name in SECTIONS[:8]:
        decisions = []
        for line in sections.get(name, []):
            if line.startswith(("Stimulus number:", "Perception Flow Model transition:", "Flow version:", "KPI:")):
                continue
            value = re.sub(r"^[^:]{1,60}:\s*", "", line).strip()
            if filled(value) and value.casefold() not in {s.casefold() for s in SECTIONS}:
                decisions.append(value)
        content[name] = " ".join(" ".join(decisions).casefold().split())
        if not content[name]:
            errors.append("Missing decision: " + name)
    if content["Before perception"] == content["After perception"]:
        errors.append("Perceptions must differ")

    number = field(SECTIONS[0], "Stimulus number")
    pair = field(SECTIONS[0], "Perception Flow Model transition")
    field(SECTIONS[0], "Flow version")
    for label in ("Stimulus number:", "Perception Flow Model transition:"):
        if any(s.startswith(label) for name, lines in sections.items() if name != SECTIONS[0] for s in lines):
            errors.append("Misplaced field: " + label)
    if not re.fullmatch(r"[1-7①-⑦]", number):
        errors.append("Expected one stimulus number in 1–7")
    else:
        i = "1234567①②③④⑤⑥⑦".index(number) % 7
        if re.sub(r"\s+", "", pair.lower()).replace("->", "→") != "→".join("abcdefgh"[i:i + 2]):
            errors.append("Transition must match the stimulus number")
    field(SECTIONS[7], "KPI")

    dates = []
    for label in ("Final approval date", "Launch date"):
        value = field("Schedule", label, optional=True)
        dates.append(None if not approved and PLANNED.fullmatch(value) else parse_date(label, value))
    if all(dates) and dates[0] > dates[1]:
        errors.append("Final approval date is after launch")
    for party in ("Client", "Agency"):
        signature = field("Approval", party + " lead signature", optional=True)
        stamp = field("Approval", party + " signed at", optional=True)
        if not approved and not filled(signature) and not filled(stamp):
            continue
        if not filled(signature):
            errors.append("Missing signature: " + party)
        signed = parse_date(party + " signed at", stamp)
        if signed and signed > date.today():
            errors.append("Future signature date: " + party)
    rule = " ".join(s for s in sections.get("No unbriefed rework", []) if filled(s) and not s.endswith(":"))
    if not re.search(r"not added|not (?:required|owed|accepted)|no unbriefed rework|"
                     r"追加しない|義務は(?:ない|ありません)|対象外|反映する必要は(?:ない|ありません)", rule, re.I):
        errors.append("Missing no-unbriefed-rework rule")
    return ("APPROVAL RECORDED" if approved else status.upper() + " (approval pending)"), errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path)
    parser.add_argument("--require-approved", action="store_true")
    args = parser.parse_args()
    try:
        outcome, problems = check(args.brief.read_text(encoding="utf-8-sig"), args.require_approved)
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if problems:
        print("FAIL", *problems, sep="\n")
        raise SystemExit(1)
    print(outcome, "(structure only, signatures unauthenticated)")
