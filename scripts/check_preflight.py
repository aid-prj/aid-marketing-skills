#!/usr/bin/env python3
"""Validate a private pre-publication comparison. Never approves publication.

Use the existing offer and ordered events in record.json. The preflight object
carries one reader, objective, channel, action (or null with skip_action), hub
boolean, samples (opened=true, source/date/signal/fit), insight, cuts, original score row,
rounds of candidate rows, selected id (or null, preferred id and a precise hold).
An early hold with verified facts and a known channel must identify the
missing evidence in gap and state it verbatim in hold. Record count_reason
when the final set departs from three. Scores are ordered as
in each stage rubric. Keep the separate evidence and review records.

Rows have id, text, line, reader, votes, blocks and, on X or Threads, hook,
feed and feed_votes. Add hub scores when repurposing. After preceding gates
pass, record cta for action work. Votes encode each individual y/m/n in order
(binary y/n for cta). Put every unresolved hard stop, major, fatal or cap in
blocks. Set discovery=false on failed discovery and keep the six reader
scores at or below 26 in total. For an action pass, bind an exact text span
to a verified cta use in original events or the candidate proof.
Candidates add angle and proof entries with verbatim quote, feature
and replaces (the original cuts supported by that replacement). Use surface
cta for invitations, and absence/scope for negative claims as in chat_reply.

This checks declared evidence, distinctness, sums and thresholds. A reviewer
must verify sources, comparability, factual scope, reader evidence and that
the angles genuinely differ. Success here never approves publication.
"""
import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
import unicodedata


def require(condition, message):
    if not condition:
        raise ValueError(message)


def filled(value, field):
    require(isinstance(value, str) and value.strip().casefold() not in {
        "", "?", "unknown", "unverified", "tbd", "todo", "not supplied",
        "未確認", "不明", "未入力",
    }, f"Missing {field}")
    return value.strip()


def key(text):
    return "".join(c for c in unicodedata.normalize("NFKC", text).casefold() if c.isalnum())


def votes_pass(value, field):
    require(isinstance(value, str) and re.fullmatch(r"[ymn]{4}", value),
            f"{field} needs four individual y/m/n verdicts")
    return value.count("y") >= 3 and "n" not in value


def score(row, social, hub, action, action_proven):
    """Calculate each gate independently. Never average one test into another."""
    stages = ["line", "reader"]
    if social:
        stages.extend(["hook", "feed"])
    if hub:
        stages.append("hub")
    totals = {}
    passed = True
    for stage in stages:
        axes = row[stage]
        floor = 0 if stage in ("reader", "feed") else 1
        require(isinstance(axes, list) and len(axes) == 6 and
                all(type(n) is int and floor <= n <= 5 for n in axes),
                f"{stage} needs its six ordered scores in {floor}..5")
        totals[stage] = sum(axes)
        # At least three fives and trial intent >=4 follow from these floors.
        passed &= totals[stage] >= 27 and min(axes) >= 4
    discovery = row.get("discovery", True)
    require(type(discovery) is bool, "Use a boolean discovery result")
    require(discovery or totals["reader"] <= 26, "Failed discovery caps the reader score at 26")
    if "total" in row:
        require(type(row["total"]) is int and row["total"] == totals["reader"],
                "Wrong reader total")
    passed &= votes_pass(row["votes"], "votes")
    if social:
        passed &= votes_pass(row["feed_votes"], "feed_votes")
    require(isinstance(row["blocks"], list), "Record unresolved blocks as a list")
    for issue in row["blocks"]:
        filled(issue, "block reason")
    passed &= not row["blocks"]
    if action is not None:
        passed &= action_proven
    if action is not None and (passed or "cta" in row):
        require(isinstance(row.get("cta"), str) and re.fullmatch(r"[yn]{10}", row["cta"]),
                "Record ten individual cold CTA decisions")
        totals["cta"] = row["cta"].count("y")
        passed &= totals["cta"] >= 9
    elif action is None:
        require("cta" not in row, "CTA results conflict with skip_action")
    return dict(totals, passed=passed)


def quantitative_scope(text):
    """Conservative digit and unit check. Semantic scope still needs a cold read."""
    text = unicodedata.normalize("NFKC", text).casefold()
    return set(re.findall(r"[¥$€£]?[-+]?\d+(?:[,.]\d+)*(?:[%‰]|[一-鿿]|[ \t]*[a-z]+)?", text))


def check_reviewed_spans(record, evidence):
    """A rewritten claim cannot vouch for itself merely by repeating its feature id."""
    observations, reviewed = {}, {}
    for event in record["events"]:
        feature = event["feature"]
        if event["kind"] == "withdraw":
            observations.pop(feature, None)
            reviewed.pop(feature, None)
        elif event["kind"] in ("supplied", "opened"):
            if event["offer"] == record["offer"] and event.get("verified") is True:
                observations.setdefault(feature, []).append(filled(event["observation"], "observation"))
        elif event["kind"] == "use" and event.get("text"):
            reviewed.setdefault(feature, set()).add((event["surface"], event["text"].strip()))
    for item in evidence:
        quote, feature = item["text"], item["feature"]
        require(any(quote in source for source in observations.get(feature, ())) or
                (item["surface"], quote) in reviewed.get(feature, ()),
                "Check each paraphrase against its observation before scoring the exact span")


def check_quantities(record, row, evidence):
    numbers = quantitative_scope(row["text"])
    if not numbers:
        return
    observed = {}
    for event in record["events"]:
        feature = event["feature"]
        if event["kind"] == "withdraw":
            observed.pop(feature, None)
        elif (event["kind"] in ("opened", "supplied") and event["offer"] == record["offer"]
              and event.get("verified") is True):
            observed.setdefault(feature, set()).update(quantitative_scope(event["observation"]))
    supported = set()
    for use in evidence:
        supported.update(quantitative_scope(use["text"]) & observed.get(use["feature"], set()))
    require(numbers <= supported, "Verify every number and unit in the full candidate against its own source")


def proof_uses(row, cuts):
    require(isinstance(row["proof"], list) and row["proof"], "Missing supported payoff")
    replaced = set()
    uses = []
    for item in row["proof"]:
        quote = filled(item["quote"], "proof quote")
        require(quote in row["text"], "Replacement absent from scored text")
        spans = item.get("replaces", [])
        require(isinstance(spans, list), "Identify the replaced spans")
        replaced.update(spans)
        use = dict(kind="use", surface=item.get("surface", "copy"), text=quote,
                   feature=item["feature"])
        for field in ("absence", "scope"):
            if field in item:
                use[field] = item[field]
        uses.append(use)
    require(replaced == cuts, "Each withdrawn span needs a supported replacement")
    require(all(span not in row["text"] for span in cuts), "Withdrawn claim remains")
    return uses


def writing_issues(row, totals):
    """Keep the original rubric and votes. Routing and CTA cannot fix weak text."""
    failures = [name for name in ("line", "reader", "hook", "feed", "hub")
                if name in totals and (totals[name] < 27 or min(row[name]) < 4)]
    if not votes_pass(row["votes"], "votes"):
        failures.append("votes")
    if "feed" in totals and not votes_pass(row["feed_votes"], "feed_votes"):
        failures.append("feed_votes")
    if row.get("discovery") is False:
        failures.append("discovery")
    if row["blocks"]:
        failures.append("blocks")
    return failures


def check_restarts(p, writing):
    """Two local attempts per decision. A new decision keeps the full history."""
    rounds = p["rounds"]
    resets = p.get("restarts", [])
    require(isinstance(resets, list) and len(resets) == max(0, (len(rounds) - 1) // 2),
            "Rebuild upstream after two misses and keep prior attempts")
    changes = set()
    for after, reset in enumerate(resets, 1):
        boundary = 2 * after
        require(type(reset["after"]) is int and reset["after"] == boundary,
                "Bind each approach change to its two local attempts")
        previous = {row["id"] for row in rounds[boundary - 1]}
        require(reset["row"] in previous and reset["test"] in writing[reset["row"]],
                "Use an actual failed writing test from the last batch")
        change = key(filled(reset["change"], "changed upstream decision"))
        require(change and change not in changes, "Do not repeat a failed approach")
        changes.add(change)
        old = {key(row["angle"]) for batch in rounds[:boundary] for row in batch}
        require(all(key(row["angle"]) not in old for row in rounds[boundary]),
                "Replace the failed angle when starting a new comparison")


def check_writing_hold(record, writing, final):
    """A release-only gap never justifies an unexamined writing failure."""
    p = record["preflight"]
    gap = filled(p.get("gap"), "decision-changing fact")
    require(gap in p["hold"], "State the missing fact in the reason")
    if not final:
        final = [p["original"]]
    preferred = p["preferred"] if p["rounds"] else p["original"]["id"]
    if any(not writing[r["id"]] for r in final) and (p["rounds"] or not p["cuts"]):
        require(not writing[preferred], "Prefer a writing pass even when release is held")
        return
    barrier = p.get("barrier")
    require(p.get("fixable") is False and isinstance(barrier, dict),
            "Rebuild and rescore. A missing route alone cannot explain a writing miss")
    require(barrier["row"] == preferred and barrier["test"] in writing[preferred],
            "Bind the unavailable fact to a failed test on the preferred text")
    require(barrier["kind"] in ("offer", "rights", "reader_test"),
            "Release conditions alone cannot end a rewrite")
    checked = filled(barrier["checked"], "source already checked for that constraint")
    active = set()
    for event in record["events"]:
        if event["kind"] == "withdraw":
            active.discard(event["feature"])
        elif (event["kind"] in ("supplied", "opened") and event["offer"] == record["offer"]
              and event["source"] == checked and event.get("verified") is True):
            active.add(event["feature"])
    require(active or
            any(s["source"] == checked for s in p["samples"]),
            "Check the evidence gap against an actual recorded source")
    impact = key(filled(barrier["impact"], "why another structural change cannot resolve this"))
    require(impact and impact not in (key(gap), key(p["hold"])),
            "Explain why the missing fact prevents a writing fix")


def _check(record, draft, reply):
    # Import here so chat_reply can call this module without a startup cycle.
    if __package__:
        from .chat_reply import check_claims
    else:
        from chat_reply import check_claims

    p = record["preflight"]
    for field in ("reader", "objective"):
        filled(p[field], field)
    channel = key(p["channel"])
    require(channel and type(p["hub"]) is bool, "Identify channel and hub scope")
    social = (channel == "x" or
              channel.startswith(("twitter", "threads", "xpost", "xsingle", "xthread",
                                  "x投稿", "xスレッド", "x旧twitter", "xtwitter", "xformerlytwitter",
                                  "x単発", "スレッズ", "旧twitter")))
    if p["action"] is None:
        filled(p["skip_action"], "reason no action is intended")
    else:
        filled(p["action"], "intended action")
        require(not p.get("skip_action"), "Conflicting action scope")

    unknown = channel in {"unknown", "未確認", "不明", "未指定"}
    selected = p["selected"]
    if selected is None:
        filled(p["hold"], "specific missing fact or blocker")
    else:
        filled(selected, "selected id")
        require(not p.get("hold") and not p.get("gap") and not unknown,
                "Clear missing evidence and identify the channel before passing")
        require(p["samples"], "Need evidence of comparable success before passing")
    require(isinstance(p["samples"], list), "Record opened comparables")
    for sample in p["samples"]:
        for field in ("source", "signal", "fit"):
            filled(sample[field], field)
        require(sample.get("opened") is True, "Exclude unopened samples")
        date.fromisoformat(sample["date"])
    if p["samples"]:
        filled(p["insight"], "reader discovery")

    original = p["original"]
    cuts = p["cuts"]
    require(isinstance(cuts, list) and all(filled(s, "withdrawn span") in original["text"]
                                            for s in cuts), "Cuts must match the original")
    remainder = original["text"]
    for span in sorted(cuts, key=len, reverse=True):
        remainder = remainder.replace(span, "")
    rounds = p["rounds"]
    if isinstance(rounds, list) and len(rounds) > 2 and p.get("restarts"):
        # Apply the local pass limit to the current decision. Check every
        # boundary below, after rescoring the entire retained comparison.
        rounds = rounds[2 * len(p["restarts"]):]
    require(isinstance(rounds, list) and len(rounds) <= 2, "At most two rebuild rounds")
    rounds = p["rounds"]
    if rounds and len(rounds[-1]) != 3:
        filled(p.get("count_reason"), "reason for candidate count")
    if selected is not None and not rounds:
        require(not cuts, "A withdrawn claim requires a rebuild")

    results, texts, uses = {}, set(), []
    for n, batch in enumerate([[original], *rounds]):
        require(isinstance(batch, list) and batch, "Empty score round")
        angles = set()
        for row in batch:
            for field in ("objective", "channel", "action"):
                require(row.get(field, p[field]) == p[field], f"Changed {field} within a comparison")
            ident = filled(row["id"], "id")
            require(ident == row["id"] and ident not in results, "Invalid or reused score id")
            text = key(filled(row["text"], "scored text"))
            require(text and text not in texts, "Repeated text or cosmetic change")
            texts.add(text)
            if n:
                require(text != key(remainder), "A deletion alone is not a rebuild")
                angle = key(filled(row["angle"], "angle"))
                require(angle and angle not in angles, "Repeated angle")
                angles.add(angle)
                evidence = proof_uses(row, set(cuts))
                check_quantities(record, row, evidence)
                check_reviewed_spans(record, evidence)
                uses.extend(evidence)
            else:
                evidence = record["events"]
            invitations = [e for e in evidence if e["kind"] == "use"
                           and e["surface"].strip().casefold() == "cta"
                           and isinstance(e.get("text"), str) and e["text"].strip()
                           and e["text"].strip() in row["text"]]
            if not n and selected == ident and p["action"] is not None:
                # Recheck even a previously verified original against later withdrawals.
                uses.extend(invitations)
            results[ident] = score(row, social, p["hub"], p["action"], bool(invitations))
    check_claims(record["offer"], record["events"] + uses)
    writing = {r["id"]: writing_issues(r, results[r["id"]])
               for batch in [[original], *rounds] for r in batch}
    check_restarts(p, writing)
    if selected is None and p.get("fixable") is True:
        raise ValueError("Rebuild from the failed decision before returning a hold")
    if len(rounds) == 1 and selected is None:
        require(p.get("fixable") is False,
                "Correctable writing needs a second scored rebuild before a hold")
        gap = filled(p.get("gap"), "specific evidence preventing further improvement")
        require(gap in p["hold"], "State what prevents a second rebuild")
    if selected is None and len(rounds) < 2 and not unknown:
        facts = set()
        for event in record["events"]:
            if event["kind"] == "withdraw":
                facts.discard(event["feature"])
            elif (event["kind"] in ("supplied", "opened") and
                  event["offer"] == record["offer"] and event.get("verified") is True):
                facts.add(event["feature"])
        if facts:
            gap = filled(p.get("gap"), "evidence gap preventing another rebuild")
            require(gap in p["hold"], "Explain the missing evidence in the hold")
    final = rounds[-1] if rounds else []
    ids = {row["id"] for row in final}
    if selected is not None:
        require(selected in (ids or {original["id"]}) and
                results[selected]["passed"], "Selected text fails or is stale")
        require(p.get("preferred", selected) == selected, "Conflicting recommendations")
    elif final:
        require(p["preferred"] in ids, "Choose a provisional direction from the last round")
    # Keep historical diagnosis possible. Every real delivery, including a
    # creative record before assembly, must resolve the writing decision.
    if selected is None and ("creative" in record or draft is not None or reply is not None):
        check_writing_hold(record, writing, final)
    for row in final:
        for surface in (draft, reply):
            if surface is not None:
                require(row["text"].strip() in surface, "Missing or changed scored copy")
    if reply is not None:
        if selected is None:
            require(p["hold"].strip() in reply, "Missing reason for hold")
        public = Counter(map(int, re.findall(r"(?<!\d)(\d+)\s*[/／]\s*30(?!\d)", reply)))
        expected = Counter(results[r["id"]]["reader"] for r in [original, *final])
        require(not (expected - public), "Show original and final reader scores out of 30")
    return {"scores": results, "selected": selected, "preferred": p.get("preferred"),
            "writing_issues": writing,
            "hold": p.get("hold")}


def check_preflight(record, draft=None, reply=None):
    try:
        return _check(record, draft, reply)
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError(f"Missing or malformed preflight field: {exc}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--draft", type=Path)
    parser.add_argument("--reply", type=Path)
    parser.add_argument("--images", type=Path, help="Current stage artifacts for creative delivery")
    args = parser.parse_args()
    try:
        # Scoring alone is diagnostic. A proposed draft or reply must carry
        # the actual choice and opened examples even on a release hold.
        if args.draft or args.reply:
            if not args.images:
                raise ValueError("Supply --images for creative delivery")
            if __package__:
                from .check_creative import check
            else:
                from check_creative import check
            check(json.loads(args.record.read_text(encoding="utf-8")), args.images)
        report = check_preflight(json.loads(args.record.read_text(encoding="utf-8")),
                                  args.draft and args.draft.read_text(encoding="utf-8"),
                                  args.reply and args.reply.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False))
