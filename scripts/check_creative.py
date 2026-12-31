#!/usr/bin/env python3
"""Check a reference turn, scoped selection and provenance. No external actions.

Validates artifacts and declarations, not human choices, real visibility or rights.
"""
import argparse
from datetime import date
from hashlib import sha256
import json
from pathlib import Path
import re
import unicodedata
if __package__:
    from .creative_evidence import assess, finish
    from .render_reference_board import _source
    from .chat_reply import picture_lines, check_claims
    from .check_preflight import filled, key, require
    from .render_reference_board import verify
else:
    from creative_evidence import assess, finish
    from render_reference_board import _source
    from chat_reply import picture_lines, check_claims
    from check_preflight import filled, key, require
    from render_reference_board import verify


def plain(value):
    s = filled(value, "decision evidence")
    require(not re.search(r"[\n\r|｜\x60]|(?:https?://|sandbox:|www\.|!\[)", s, re.I),
            "Use plain text and named sources")
    return s


def quantities(text):
    """Require the same numbers and percent units in the original observation."""
    normalized = unicodedata.normalize("NFKC", text)
    normalized = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", normalized)
    return set(re.findall(r"[+-]?\d+(?:[.,]\d+)?[%‰]?", re.sub(r"\s+(?=[%‰])", "", normalized)))


def recheck_source(card, folder):
    """Bind the second inspection to the work and, separately, its outcome.

    All artifacts remain local. A consistency check cannot certify a tool call,
    permission, a match in meaning or the authenticity of a supplied source.
    """
    read = card.get("recheck")
    require(isinstance(read, dict), "Reopen the original or find another relevant source")
    first = filled(read.get("first"), "first source observation")
    second = filled(read.get("second"), "independent source observation")
    require(first != second and card["url"] not in (first, second),
            "Record two distinct inspections, not just the link")
    require(read.get("url") == card["url"] and read.get("location") == card["location"],
            "Recheck the actual piece and passage")
    require(date.fromisoformat(filled(read.get("accessed"), "recheck date")) >=
            date.fromisoformat(card["accessed"]), "Recheck after opening the original")
    # verify() has already validated the local basename, size and image/text.
    path = Path(folder) / card["picture"]
    require(read.get("digest") == sha256(path.read_bytes()).hexdigest(),
            "Reinspect the actual picture or text used on the board")
    if "excerpt" in card:
        require(card["excerpt"] in filled(read.get("passage"), "reopened passage"),
                "Find the exact excerpt in the second reading")
    if card["result"] == "unknown":
        require("outcome" not in read, "Remove unsupported outcomes from unknown results")
        return None
    outcome = read.get("outcome")
    require(isinstance(outcome, dict) and outcome.get("work") == card["url"],
            "Reopen evidence for this piece or mark the outcome unknown")
    filled(outcome.get("location"), "response location")
    signal = filled(outcome.get("observation"), "observed response in the original")
    require(outcome.get("evidence") == card["evidence"] and
            quantities(card["evidence"]) <= quantities(signal),
            "Use only the response supported by the observation or mark it unknown")
    if outcome.get("url") != card["url"]:
        # Reuse the renderer's URL validation and named-link escaping rules.
        return _source(dict(id=card["id"], label=filled(outcome.get("label"), "response source"),
                            url=filled(outcome.get("url"), "response source URL")))
    return None


def prepare(record, folder):
    folder = Path(folder)
    check_claims(record["offer"], record["events"])
    c = record.get("creative")
    require(isinstance(c, dict), "A creative stage requires an opened reference board")
    board = c["board"]
    require(isinstance(c.get("placement"), str) and c["placement"].strip(),
            "Supply the placement, marking an unresolved one explicitly")
    for field in ("stage", "reader", "exclude"):
        plain(c[field])
    sheets, files = record["frameworks"], record["pictures"]
    names = [c["strategy"], c["brand"]]
    require(len(set(names)) == 2 and set(names) <= set(sheets),
            "Draft and render strategy and brand before research")
    title = board["title"]
    require(title not in sheets and c["image"] not in files.values(),
            "An example board is separate from the filled sheets")
    lines = picture_lines([*sheets, title], {**files, title: c["image"]}, folder)
    info = verify(board, folder, folder / c["image"])
    outcome_links = {}
    for card in board["examples"]:
        date.fromisoformat(card["accessed"])
        for field in ("location", "limits", "exclude"):
            plain(card[field])
        link = recheck_source(card, folder)
        if link:
            outcome_links[card["id"]] = link
    refs = {v["id"]: v for v in board["examples"]}
    assessment = assess(c)
    if "evidence" in c:
        c.setdefault("mode", "agency")
    mode = c["mode"]
    if mode == "agency":
        # Reuse the automatic presentation branch without attributing a
        # delegation or a tactical question to the person. Preserve the
        # agency identity on the record and in the scoped fingerprint.
        mode = "delegated"
        c = dict(c, delegation=board["reason"], automatic_note=board["reason"])
    require(mode in ("interactive", "delegated", "unattended"), "Select an explicit mode")
    if mode == "interactive":
        question = plain(c["question"])
        require(len(re.findall(r"[?？]", question)) == 1 and question.endswith(("?", "？")),
                "One question for the whole board")
        require(not c.get("delegation"), "Conflicting decision modes")
    else:
        plain(c["delegation"])
        require(not c.get("question"), "Do not ask on an authorized automatic choice")
    notes = [plain(c["exclude"]), lines[-1]]
    for v, link in zip(board["examples"], info["links"]):
        if v["id"] in outcome_links:
            link += "  " + outcome_links[v["id"]]
        notes.append(link + "  " + plain(v["exclude"]) + "  " + plain(v["limits"]))
    notes.append(plain(c["question"] if mode == "interactive" else c["automatic_note"]))
    parts = [*lines[:-1], *notes]
    scope = {k: c[k] for k in ("stage", "reader", "placement", "exclude", "strategy",
                               "brand", "mode", "board", "image")}
    if "evidence" in c:
        scope["evidence"] = c["evidence"]
    if "manifest" in c or "manifest_scope" in c:
        plain(c.get("manifest"))
        identity = c.get("manifest_scope")
        require(isinstance(identity, dict) and set(identity) == {"run_id", "id", "type", "platform"},
                "Bind the board to one manifest run and deliverable")
        scope["manifest_scope"] = {k: plain(v) for k, v in identity.items()}
    data = [record["offer"], c.get("manifest"), scope, parts, c.get("delegation"),
            [sha256((folder / name).read_bytes()).hexdigest()
             for name in [*(files[k] for k in sheets), c["image"]]]]
    receipt = sha256(json.dumps(data, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return dict(receipt=receipt, message="\n\n".join(parts), refs=refs,
                evidence=assessment,
                notes=notes, info=info, sheets=lines[:-1])


def choose(c, prepared):
    event = c.get("choice")
    require(isinstance(event, dict) and event.get("receipt") == prepared["receipt"],
            "Missing or stale board choice. Stop before drafting")
    require(event.get("shown") is True, "Show actual linked pictures before selection")
    picks = event["selected"]
    require(isinstance(picks, list) and picks and len(set(picks)) == len(picks)
            and set(picks) <= set(prepared["refs"]), "Choose only opened references")
    if c["mode"] == "interactive":
        if event["source"] == "delegated":
            require(picks == c["board"]["recommended"], "Use the recommended selection")
            plain(event["automatic_note"])
        else:
            require(event["source"] == "user", "Wait for a response to this board")
        plain(event["response"])
    else:
        require(event["source"] == c["mode"] and picks == c["board"]["recommended"],
                "Use and disclose the recommendation in automatic mode")
    require(not prepared["info"]["diagrams"], "Find displayable originals for restricted examples")
    covered = {d for i in picks for d in prepared["refs"][i]["decisions"]}
    require(covered == set(c["board"]["decisions"]), "Unresolved creative decision")
    return picks


def trace_options(record, prepared, picks, folder):
    """Check all rows including those discarded on a retry."""
    c = record["creative"]
    refs = prepared["refs"]
    p = record.get("preflight")
    if p:
        require(c["reader"] == p["reader"] and c["placement"] == p["channel"]
                and c["board"]["goal"] == p["objective"], "Changed comparison scope")
        require(p["samples"] and {r["source"] for r in p["samples"] if r["opened"] is True} ==
                {v["url"] for v in refs.values()}, "Score against the opened pieces")
        samples = {s["source"]: s for s in p["samples"]}
        require(len(p["samples"]) == len(refs) and all(
            (samples[v["url"]]["date"], samples[v["url"]]["signal"], samples[v["url"]]["fit"])
            == (v["accessed"], v["evidence"], v["fit"]) for v in refs.values()),
            "Score against the same dated observation and fit shown on the board")
        batches = p["rounds"]
    else:
        batches = [c["options"]]
        require(batches[0], "Missing creative options")
    observed = {d for i in picks if refs[i]["result"] == "observed" for d in refs[i]["decisions"]}
    # N is tested on our own variations. The original's business result
    # cannot be used as evidence that its design caused growth.
    references_only = {name for name, spec in prepared["evidence"]["decisions"].items()
                       if spec["method"] == "N"}
    observed.update(references_only)
    if observed != set(c["board"]["decisions"]):
        plain(c["provisional"])
        if p:
            require(p["selected"] is None and c["provisional"] in p["hold"],
                    "Unknown effectiveness must remain on hold")
    links = dict(zip(refs, prepared["info"]["links"]))
    winner = (p["selected"] or p.get("preferred")) if p else c["preferred"]
    public, seen = {}, set()
    for batch in batches:
        if len(batch) != 3:
            plain((p or c).get("count_reason"))
        angles = set()
        for row in batch:
            ident = plain(row["id"])
            require(ident not in public, "Repeated option ID")
            angle = key(plain(row["angle"]))
            require(angle and angle not in angles, "Repeated option strategy")
            angles.add(angle)
            if "file" in row:
                require(not p and re.fullmatch(r"[\w.-]+", row["file"]), "Unsafe option filename")
                f = Path(folder) / row["file"]
                require(f.is_file() and not f.is_symlink() and f.stat().st_size, "Missing option")
                sig = sha256(f.read_bytes()).hexdigest()
                require(sig == row["digest"] and all(
                    sig != sha256((Path(folder) / v["picture"]).read_bytes()).hexdigest()
                    for v in refs.values()), "Changed option or copied asset")
            else:
                sig = key(filled(row["text"], "exact option text"))
                for ref in prepared["info"].get("excerpts", []):
                    excerpt = key(refs[ref]["excerpt"])
                    require(excerpt and excerpt not in sig, "Do not copy a reference passage into the work")
            require(sig and sig not in seen, "Duplicate or superficial variant")
            seen.add(sig)
            trace = row["trace"]
            require(set(trace) == set(c["board"]["decisions"]), "Trace each decision in each option")
            parts = []
            for decision, source in trace.items():
                ref = source["ref"]
                require(ref in picks and decision in refs[ref]["decisions"],
                        "Unchosen source or wrong decision")
                if decision in references_only:
                    require(source.get("original") is True, "Check independence from the original")
                    parts.append(links[ref] + "  " + plain(source["change"]))
                    continue
                # A different source on the same board cannot lend its outcome
                # to the one actually used for this decision in the chosen work.
                if ident == winner and refs[ref]["result"] != "observed":
                    reason = plain(c.get("provisional"))
                    if p:
                        require(p["selected"] is None and reason in p["hold"],
                                "The preferred option relies on an unverified result")
                require(source.get("original") is True, "Check independence from the original")
                parts.append(links[ref] + "  " + plain(source["change"]))
            public[ident] = "\n".join(parts)
    if not p:
        require(c["preferred"] in public, "Recommend one current option")
    return public


def check(record, folder, stage="finish"):
    try:
        result = prepare(record, folder)
        c = record["creative"]
        if stage == "board":
            require(not c.get("choice") and not c.get("options") and
                    not record.get("preflight", {}).get("rounds"),
                    "Present one choice before generating options")
        elif stage in ("choose", "finish"):
            picks = choose(c, result)
            if c["mode"] == "interactive" and c["choice"]["source"] == "delegated":
                result["notes"].insert(-1, plain(c["choice"]["automatic_note"]))
            if stage == "finish":
                result["sources"] = trace_options(record, result, picks, folder)
                notice = finish(c, record.get("preflight"), result["evidence"], result["sources"])
                if notice:
                    result["notes"].insert(-1, notice)
        else:
            raise ValueError("Unknown decision stage")
        return result
    except (KeyError, TypeError, IndexError, AttributeError) as exc:
        raise ValueError(f"Missing or malformed creative evidence: {exc}") from exc


def present_foundations(record, folder):
    """Show filled sheets before research, without issuing a choice receipt."""
    if __package__:
        from .chat_reply import available_lines
        from .render_chat_sheet import display_sheet
    else:
        from chat_reply import available_lines
        from render_chat_sheet import display_sheet
    check_claims(record["offer"], record["events"])
    lines, errors = available_lines(record["frameworks"], record["pictures"], Path(folder))
    shown = []
    for line in lines:
        try:
            display_sheet(Path(line.rsplit("](sandbox:", 1)[1][:-1]))
            shown.append(line)
        except Exception as error:
            errors.append(str(error))
    if errors:
        # Preserve usable attachment paragraphs even with a missing sibling.
        print("\n\n".join(shown))
        raise ValueError("\n".join(errors))
    return shown


def present_board(record, folder, reply=None):
    """Display the full choice turn from actual files, without granting consent.

    Run inside a visible notebook. Check the returned lines in the actual
    final response. A partial preview must not yield a success receipt.
    """
    if __package__:
        from .chat_reply import available_lines
        from .render_chat_sheet import display_sheet
    else:
        from chat_reply import available_lines
        from render_chat_sheet import display_sheet
    folder = Path(folder)
    check_claims(record["offer"], record["events"])
    c = record["creative"]
    title = c["board"]["title"]
    names = [*record["frameworks"], title]
    lines, errors = available_lines(names, {**record["pictures"], title: c["image"]}, folder)
    # Validate the reference board before showing it. Still emit sound
    # worksheets if an original is missing or the board has changed.
    try:
        prepared = check(record, folder, "board")
    except (ValueError, OSError) as error:
        prepared = None
        errors.append(str(error))
    for line in lines:
        path = Path(line.rsplit("](sandbox:", 1)[1][:-1])
        if path.name == c["image"] and prepared is None:
            continue
        try:
            display_sheet(path)
        except Exception as error:
            errors.append(f"{path.name}: {error}")
    if errors:
        raise ValueError("\n".join(errors))
    if reply is not None:
        require(reply.strip() == prepared["message"],
                "Keep each opened source, actual image, recommendation and decision prompt")
    return prepared


def check_draft(record, folder, draft, reply=None):
    result = check(record, folder)
    c = record["creative"]
    require("preflight" not in record, "Use the scored review path")
    require(draft.strip() == "\n\n".join(r["text"].strip() for r in c["options"]),
            "Only deliver the exact traced texts")
    notes = result["notes"][:-1] if c["mode"] == "interactive" else result["notes"]
    if c.get("provisional"):
        notes = [*notes, plain(c["provisional"])]
    parts = result["sheets"] + notes + [plain(c["recommendation"])]
    for row in sorted(c["options"], key=lambda r: r["id"] != c["preferred"]):
        parts += [row["text"], result["sources"][row["id"]]]
    out = "\n\n".join(parts + [plain(c["next"])])
    require(reply is None or reply.strip() == out, "Recheck the exact final reply")
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    parser.add_argument("--images", type=Path, required=True)
    parser.add_argument("--stage", choices=["board", "choose", "finish"], required=True)
    parser.add_argument("--receipt", type=Path, help="Fresh private board receipt path")
    parser.add_argument("--evidence-out", type=Path, help="Fresh private finish evidence file")
    args = parser.parse_args()
    try:
        obj = json.loads(args.record.read_text(encoding="utf-8"))
        result = check(obj, args.images, args.stage)
        if args.stage == "board":
            if args.receipt:
                with args.receipt.open("x", encoding="utf-8") as handle:
                    handle.write(result["receipt"] + "\n")
            print(result["message"])
        elif args.stage == "finish":
            if result["evidence"]["status"] != "supported":
                import sys
                print("Unproven evidence. Draft comparison only.", file=sys.stderr)
            if args.evidence_out:
                with args.evidence_out.open("x", encoding="utf-8") as handle:
                    json.dump(result["evidence"], handle, ensure_ascii=False)
            print(json.dumps(result["sources"], ensure_ascii=False))
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.error(str(error))
