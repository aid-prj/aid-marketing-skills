#!/usr/bin/env python3
"""Check the free-text read-aloud test record for Perception Flow Model stimuli.

Usage:
  check_stimulus_read_aloud.py RECORD.json [SHEET-DATA.json] [--panel PANEL.json]
  check_stimulus_read_aloud.py --pair MAKER.json NONMAKER.json [SHEET-DATA.json] [--panel PANEL.json]
  check_stimulus_read_aloud.py --form SHEET-DATA.json [--capability-patterns PATTERNS.json]
  check_stimulus_read_aloud.py --show RECORD.json [SHEET-DATA.json] [--panel PANEL.json]

Exit 0 when all seven stimuli have ten distinct simulated readers from a
schema v2 panel, every box meets the calibrated floors, and the sequence covers
every named skeptic. Exit 1 on a failed or incomplete record, 2 on bad usage.

Per box, all three must hold:
  non-skeptics: at least 4 of 5 reached
  whole panel: at least 6 of 10 reached, and at least 7 of 10 reached or softened
  named skeptics: at least 2 of 5 reached or softened

Sequence: every named skeptic either reaches at least 1 box designed to answer
that objection, or reaches or softens at least 3 boxes including a stage designed
to answer that objection.

Reaction gate (v0.2.27), recorded before panel scoring with the fresh busy readers:
every busy_one_read reader also records reaction_words and reacted true or false,
and at least 8 of 10 must react on each box. adjacent_distinctness records, for
each box 2 to 7, what each busy reader found new versus the box before it, and at
least 7 of 10 must report something new. Stimulus 7 records action_result, the
part of the box that shows the result the action causes. A response judged
reached on stimulus 7 records reached_basis box_result, or invitation_only, which
does not count as reached. A skeptic judged reached or softened records
moves_when_evidence, the reader's words that meet the cited moves_when.

Blind reaction pretest (v0.2.28): the reaction that gates the build is scored by
a separate blind pretester, recorded in blind_reaction_pretest with
pretester_role, a blindness_attestation whose inputs_given is "final boxes only",
and busy_one_read for stimuli 1 to 7. Every reaction reader records
reaction_level 0 to 3. Levels 2 and 3 count as reacted. The record's own
busy_one_read reaction is advisory. maker_blind_agreement is computed per reader
per box and must be at least 80 percent. --show also requires
real_reader_reaction, one real reader's reaction read by a non-maker, with quotes.

The record is the free-text format documented in references/writing-stimuli.md,
with the locked panel and rubric in references/reader-panel-and-rubric.md:

    {
      "method": "who or what simulated the readers, and the date",
      "panel_id": "id of the locked reader panel",
      "role": "maker or non-maker",
      "stimuli": [
        {
          "id": 1,
          "from": "starting perception",
          "to": "next perception",
          "stimulus": "exact box text",
          "responses": [
            {"persona": "R01 reader 1", "answer": "reader's own words", "judgment": "reached", "pass": true, "evidence": "part of the stimulus that caused it"}
          ]
        }
      ]
    }

Each response is one reader's free-text answer. A record that stores choices,
scores or a pending status instead of these responses is not a read-aloud record.
Each response persona starts with its panel persona id, such as R01.
judgment is one of reached, softened, restated, other. pass is true only for reached.
"""
import json
import sys
from pathlib import Path

JUDGMENTS = ("reached", "softened", "restated", "other")
NON_SKEPTIC_REACH = 4
PANEL_REACH = 6
PANEL_SHIFT = 7
SKEPTIC_SHIFT = 2
DESIGNED_STAGES = {
    "blames the AI tool": {1, 2},
    "suspects cherry-picked numbers": {2, 3, 5},
    "one run proves nothing": {6, 7},
    "reads a scene as a procedure": {1, 4, 7},
    "doubts second-hand words": {4, 5, 7},
}
UNFALSIFIABLE = ("never moves", "cannot move", "unfalsifiable", "always refuses", "動かない", "決して")
ROLES = ("maker", "non-maker")
FORMAT = "the documented free-text format: each stimulus needs a responses list of {persona, answer, judgment, pass, evidence}"


# Secondary mechanical backstop (v0.2.25). The primary test is outcome-based:
# after one read, does the reader move from the before perception to the after
# perception, and can the reader restate the statement? These form checks only
# catch likely narration or wording that is hard to take in on one read.
import re

MAX_SENTENCE_CHARS = 52
MAX_COMMAS_PER_SENTENCE = 2
FIRST_READ_MIN = 8

FIRST_PERSON = ("私は", "私が", "私の", "私も", "僕は", "僕が", "俺は", "自分が", "自分は", "自分も", "自分の使った")
INNER_STATE = (
    "疑っている", "疑った", "疑う", "分かった", "わかった", "気づいた", "気付いた", "気がついた",
    "と感じ", "と思った", "と思っている", "と思い", "実感した", "納得した", "腑に落ち",
)
NARRATION_ENDINGS = ("ている", "でいる", "ていた", "でいた")


CAUSAL_MARKERS = ("ので", "だから", "そのため", "したがって", "ゆえに")
EXAMPLE_MARKERS = ("たとえば", "例えば")
BUSY_READ_MIN = 8

# Reaction gate (v0.2.27). Objective: each box is a statement that creates the
# perception shift for its stage in a busy reader on one read, so the reader
# reacts, not just understands. The counts are backstops for that objective.
# The reaction review fixed its bar before reading: 7 of 10 or below fails, so
# the floor is 8 of 10.
REACTION_MIN = 8
DISTINCT_MIN = 7

# Blind reaction pretest (v0.2.28). Objective: a box makes a busy reader react on
# one read, through recognition, surprise or tension, and the pretest that gates
# the build must predict blind readers' reaction.
# Reaction levels: 0 flat, 1 understanding, agreement, reassurance or intention
# to try, 2 recognition, 3 surprise or tension. Only 2 and 3 count as reacted.
REACTED_LEVELS = (2, 3)
AGREEMENT_MIN = 0.80
BLIND_ROLE_WORDS = ("blind", "non-maker", "nonmaker")
FINAL_BOXES_ONLY = "final boxes only"
# Quote anchors. A quote that matches only a non-reaction anchor is not a reaction.
NON_REACTION_ANCHORS = (
    "納得", "安心", "試してみたい", "試そう", "試してみよう", "分かる", "わかる", "理解",
    "そのとおり", "正しいと思う", "makes sense", "reassur", "understand", "agree", "want to try", "would try",
)
REACTION_ANCHORS = (
    "まさにうち", "自分のこと", "心当たり", "耳が痛い", "驚", "意外", "刺さっ", "うちも", "あるある", "自分も",
    "that's exactly us", "that's me", "that is me", "surpris", "recognis", "recogniz", "sting",
)
# Backstop only. A final clause that states a capability, permission or
# availability is a likely flat ending. The primary method is a lived moment.
CAPABILITY_ENDINGS = (
    "できます", "試せます", "出せます", "不要です", "戻りました", "使えます", "頼めます",
    "you can", "can try", "is available", "not needed", "no need",
)


def causal_connectors(text):
    return [m for m in CAUSAL_MARKERS if m in text]


def marked_as_example(text):
    return any(m in text for m in EXAMPLE_MARKERS)


def sentences(text):
    parts = re.split(r"(?<=[。？！?!])", text.strip())
    return [s.strip() for s in parts if s.strip()]


def stimulus_form_errors(text):
    """Return the form problems of one stimulus text. Empty list means the form passes."""
    problems = []
    if not isinstance(text, str) or not text.strip():
        return ["stimulus text is empty"]
    for marker in FIRST_PERSON:
        if marker in text:
            problems.append(f"first-person marker {marker}")
    for marker in INNER_STATE:
        if marker in text:
            problems.append(f"inner-state marker {marker}")
    for s in sentences(text):
        body = s.rstrip("。？！?!")
        core = len(re.sub(r"\s", "", s))
        if core > MAX_SENTENCE_CHARS:
            problems.append(f"sentence over {MAX_SENTENCE_CHARS} characters ({core}): {s}")
        if s.count("、") > MAX_COMMAS_PER_SENTENCE:
            problems.append(f"stacked clauses ({s.count('、')} commas in one sentence): {s}")
        if s.endswith("。") and body.endswith(NARRATION_ENDINGS):
            problems.append(f"sentence-final narration ending: {s}")
    return problems


def filled(v):
    return isinstance(v, str) and bool(v.strip())


def persona_id(name):
    return name.strip().split()[0] if filled(name) else ""


def load_panel(panel):
    errors = []
    if not isinstance(panel, dict):
        return None, ["panel must be an object"]
    if not filled(panel.get("panel_id")):
        errors.append("panel_id is missing from the panel file")
    personas = panel.get("personas")
    if not isinstance(personas, list) or len(personas) != 10:
        return None, errors + ["panel must list exactly ten personas"]
    ids = []
    skeptics = set()
    skeptical_personas = 0
    skeptic_ids = {}
    nonskeptic_ids = set()
    designed = {}
    moves = {}
    for j, p in enumerate(personas, 1):
        if not isinstance(p, dict):
            errors.append(f"panel persona {j} must be an object")
            continue
        for k in ("id", "industry", "role", "ai_stance"):
            if not filled(p.get(k)):
                errors.append(f"panel persona {j}: {k} is missing")
        pid = p.get("id", "").strip() if filled(p.get("id")) else ""
        if pid in ids:
            errors.append(f"panel repeats persona id {pid}")
        ids.append(pid)
        st = p.get("skeptic_type")
        if filled(st) and st.strip().lower() != "none":
            skeptics.add(st.strip())
            skeptical_personas += 1
            skeptic_ids[pid] = st.strip()
            mw = p.get("moves_when")
            if filled(mw):
                moves[pid] = mw.strip()
            if not filled(mw):
                errors.append(f"panel persona {pid or j}: skeptic has no moves_when falsification condition")
            elif any(flag in mw.lower() for flag in UNFALSIFIABLE):
                errors.append(f"panel persona {pid or j}: moves_when is unfalsifiable")
            stages = p.get("designed_stages")
            if isinstance(stages, list) and stages and all(isinstance(x, int) and not isinstance(x, bool) and 1 <= x <= 7 for x in stages):
                designed[pid] = set(stages)
            elif st.strip() in DESIGNED_STAGES:
                designed[pid] = set(DESIGNED_STAGES[st.strip()])
            else:
                errors.append(f"panel persona {pid or j}: no designed stage is known for skeptic type {st.strip()!r}")
        else:
            nonskeptic_ids.add(pid)
    if len(skeptics) < 3 or skeptical_personas < 3:
        errors.append(f"panel needs at least 3 named skeptic types on at least 3 personas, found {len(skeptics)} types on {skeptical_personas} personas")
    version = panel.get("schema_version")
    if version != 2:
        errors.append("panel schema_version must be 2; every skeptic needs a moves_when falsification condition")
    return {
        "panel_id": panel.get("panel_id", "").strip() if filled(panel.get("panel_id")) else "",
        "ids": ids,
        "skeptics": skeptic_ids,
        "nonskeptics": nonskeptic_ids,
        "designed": designed,
        "moves": moves,
    }, errors


def check(record, sheet=None, panel=None):
    errors, lines = [], []
    if not isinstance(record, dict):
        return ["record must be an object"], lines
    if not filled(record.get("method")):
        errors.append("method is missing")
    if "status" in record and str(record.get("status")).strip().upper() not in ("", "COMPLETE"):
        errors.append(f"record status is {record.get('status')!r}; only a complete free-text record can pass")
    if not filled(record.get("panel_id")):
        errors.append("panel_id is missing; the record must name the locked reader panel")
    role = record.get("role")
    if role not in ROLES:
        errors.append("role must be maker or non-maker")
    panel_info = None
    if panel is None:
        errors.append("a schema v2 panel file is required; pass --panel PANEL.json")
    else:
        panel_info, perr = load_panel(panel)
        errors.extend(perr)
        if panel_info and filled(record.get("panel_id")) and record["panel_id"].strip() != panel_info["panel_id"]:
            errors.append(f"record panel_id {record['panel_id'].strip()!r} differs from the locked panel {panel_info['panel_id']!r}")
    items = record.get("stimuli")
    if not isinstance(items, list):
        return errors + ["stimuli must be a list"], lines
    ids = [x.get("id") if isinstance(x, dict) else None for x in items]
    if len(items) != 7 or any(not isinstance(i, int) or isinstance(i, bool) for i in ids) or sorted(ids) != list(range(1, 8)):
        return errors + ["record must contain stimuli 1 to 7 exactly once each"], lines

    sheet_items = None
    if sheet is not None:
        sheet_items = sheet.get("stimuli") if isinstance(sheet, dict) else None
        if not isinstance(sheet_items, list) or len(sheet_items) != 7:
            errors.append("sheet data must contain seven stimuli")
            sheet_items = None

    total = 0
    restated = 0
    first_read = {}
    history = {}
    for x in sorted(items, key=lambda v: v["id"]):
        n = x["id"]
        before = len(errors)
        if filled(x.get("stimulus")):
            for problem in stimulus_form_errors(x["stimulus"]):
                errors.append(f"stimulus {n}: form: {problem}")
            flag = capability_ending(x["stimulus"])
            if flag:
                errors.append(f"stimulus {n}: capability-ending backstop: final clause ends with {flag}; write the box as a lived or witnessed moment in the reader's own work")
        if filled(x.get("stimulus")) and causal_connectors(x["stimulus"]) and not marked_as_example(x["stimulus"]):
            support = x.get("causal_support")
            evidence = x.get("causal_evidence")
            if support != "supported_in_statement" or not filled(evidence) or evidence.strip() not in x["stimulus"]:
                errors.append(f"stimulus {n}: causation: a so/therefore claim must be supported inside the statement or marked as an example")
        if n == 7:
            result = x.get("action_result")
            if not filled(result) or not filled(x.get("stimulus")) or result.strip() not in x["stimulus"]:
                errors.append("stimulus 7: action box must show the result the action causes, recorded as action_result quoted from the box; asking without a reason does not lead the reader to (h)")
        for k in ("from", "to", "stimulus"):
            if not filled(x.get(k)):
                errors.append(f"stimulus {n}: {k} is missing")
        if sheet_items is not None:
            s = sheet_items[n - 1]
            if not isinstance(s, dict) or s.get("stimulus") != x.get("stimulus"):
                errors.append(f"stimulus {n}: tested text differs from the sheet")
        rs = x.get("responses")
        if not isinstance(rs, list):
            others = sorted(k for k in x if k not in ("id", "from", "to", "stimulus"))
            detail = f"; found {', '.join(others)} instead" if others else ""
            errors.append(f"stimulus {n}: responses must be a list in {FORMAT}{detail}")
            lines.append(f"stimulus {n}: no free-text responses FAIL")
            continue
        names = set()
        pids = set()
        passed = 0
        by_pid = {}
        invalid = set()
        for j, r in enumerate(rs, 1):
            if not isinstance(r, dict):
                errors.append(f"stimulus {n}: response {j} must be an object")
                continue
            if "choice" in r and "answer" not in r:
                errors.append(f"stimulus {n}: response {j} stores a choice, not a free-text answer")
            name = r.get("persona")
            if not filled(name):
                errors.append(f"stimulus {n}: response {j} has no persona")
            elif name.strip() in names:
                errors.append(f"stimulus {n}: repeated persona {name.strip()}")
            else:
                names.add(name.strip())
                pid = persona_id(name)
                pids.add(pid)
                by_pid[pid] = r.get("judgment") if isinstance(r.get("judgment"), str) else ""
            if not filled(r.get("answer")) or not filled(r.get("evidence")):
                errors.append(f"stimulus {n}: response {j} needs an answer and evidence")
            if not isinstance(r.get("understood"), bool) or not filled(r.get("restatement")):
                errors.append(f"stimulus {n}: response {j} needs first-read comprehension: understood true or false, and the reader's restatement")
            elif r.get("understood") is True:
                first_read[n] = first_read.get(n, 0) + 1
            judgment = r.get("judgment")
            pid_now = persona_id(name) if filled(name) else ""
            if panel_info and pid_now in panel_info.get("skeptics", {}) and judgment in ("reached", "softened"):
                cited = r.get("moves_when_cited")
                expected = panel_info.get("moves", {}).get(pid_now, "")
                if r.get("moves_when_met") is not True or not filled(cited) or (expected and expected not in cited and cited.strip() not in expected):
                    errors.append(f"stimulus {n}: {pid_now} is judged {judgment} without applying that skeptic's moves_when literally")
                    invalid.add(pid_now)
                evidence = r.get("moves_when_evidence")
                if not filled(evidence) or not filled(r.get("answer")) or evidence.strip() not in r["answer"]:
                    errors.append(f"stimulus {n}: {pid_now} is judged {judgment} without moves_when_evidence quoted from that reader's answer; moves_when is applied strictly")
                    invalid.add(pid_now)
            if n == 7 and judgment == "reached":
                basis = r.get("reached_basis")
                if basis == "invitation_only":
                    errors.append(f"stimulus 7: {pid_now or j} is judged reached, but the answer only restates the invitation, which does not count as reached")
                    invalid.add(pid_now)
                elif basis != "box_result":
                    errors.append(f"stimulus 7: {pid_now or j} is judged reached without reached_basis box_result or invitation_only")
                    invalid.add(pid_now)
            total += 1
            if judgment not in JUDGMENTS:
                errors.append(f"stimulus {n}: response {j} needs a judgment of reached, softened, restated or other")
            elif judgment == "restated":
                restated += 1
            if not isinstance(r.get("pass"), bool):
                errors.append(f"stimulus {n}: response {j} pass must be true or false")
            else:
                if judgment in JUDGMENTS and r["pass"] != (judgment == "reached"):
                    errors.append(f"stimulus {n}: response {j} pass disagrees with judgment {judgment}")
                if r["pass"]:
                    passed += 1
        if len(rs) != 10 or len(names) != 10:
            errors.append(f"stimulus {n}: needs 10 distinct personas, found {len(names)}")
        if panel_info and panel_info["ids"] and pids != set(panel_info["ids"]):
            errors.append(f"stimulus {n}: personas are not the locked panel")
        if panel_info and panel_info.get("skeptics") is not None and pids == set(panel_info["ids"]):
            nons = panel_info["nonskeptics"]
            sk = panel_info["skeptics"]
            non_reached = sum(1 for pid in nons if by_pid.get(pid) == "reached")
            panel_reached = sum(1 for pid in pids if by_pid.get(pid) == "reached")
            panel_shift = sum(1 for pid in pids if by_pid.get(pid) in ("reached", "softened"))
            sk_shift = sum(1 for pid in sk if by_pid.get(pid) in ("reached", "softened"))
            for pid, judgment in by_pid.items():
                if judgment == "softened" and pid not in sk:
                    errors.append(f"stimulus {n}: {pid} is not a named skeptic, so softened is not a valid judgment")
                history.setdefault(pid, {})[n] = "other" if pid in invalid else judgment
            if len(nons) != 5 or len(sk) != 5:
                errors.append(f"panel must have 5 non-skeptics and 5 named skeptics, found {len(nons)} and {len(sk)}")
            if non_reached < NON_SKEPTIC_REACH:
                errors.append(f"stimulus {n}: non-skeptics reached {non_reached}/{len(nons)}, needs at least {NON_SKEPTIC_REACH}/5")
            if panel_reached < PANEL_REACH:
                errors.append(f"stimulus {n}: panel reached {panel_reached}/10, needs at least {PANEL_REACH}/10")
            if panel_shift < PANEL_SHIFT:
                errors.append(f"stimulus {n}: panel reached or softened {panel_shift}/10, needs at least {PANEL_SHIFT}/10")
            if sk_shift < SKEPTIC_SHIFT:
                errors.append(f"stimulus {n}: named skeptics reached or softened {sk_shift}/{len(sk)}, needs at least {SKEPTIC_SHIFT}/5")
            lines.append(
                f"stimulus {n}: reached {panel_reached}/10, reached or softened {panel_shift}/10, "
                f"non-skeptics reached {non_reached}/{len(nons)}, skeptics reached or softened {sk_shift}/{len(sk)} "
                + ("PASS" if len(errors) == before else "FAIL")
            )
        else:
            lines.append(f"stimulus {n}: reached {passed}/{len(rs)} FAIL")
    for n in range(1, 8):
        got = first_read.get(n, 0)
        if got < FIRST_READ_MIN:
            errors.append(f"stimulus {n}: first-read comprehension {got}/10, needs at least {FIRST_READ_MIN}/10")
            lines.append(f"stimulus {n}: first-read comprehension {got}/10 FAIL")
        else:
            lines.append(f"stimulus {n}: first-read comprehension {got}/10 PASS")
    busy = record.get("busy_one_read")
    if not isinstance(busy, list) or len(busy) != 7:
        errors.append("busy-reader one-read test is missing: record busy_one_read for stimuli 1 to 7, with 10 fresh busy readers each")
    else:
        seen = set()
        for item in busy:
            if not isinstance(item, dict) or item.get("id") not in range(1, 8):
                errors.append("busy-reader one-read test has a stimulus without id 1 to 7")
                continue
            n = item["id"]
            seen.add(n)
            readers = item.get("readers")
            if not isinstance(readers, list) or len(readers) != 10:
                errors.append(f"stimulus {n}: busy-reader one-read test needs 10 fresh readers")
                continue
            ids = []
            got = 0
            reacted = 0
            reaction_missing = False
            for reader in readers:
                if not isinstance(reader, dict) or not filled(reader.get("persona")) or not filled(reader.get("paraphrase")) or not isinstance(reader.get("understood"), bool):
                    errors.append(f"stimulus {n}: each busy reader needs a persona, a paraphrase, and understood true or false")
                    continue
                ids.append(reader["persona"].strip().split()[0])
                if reader.get("understood") is True:
                    got += 1
                if isinstance(reader, dict):
                    if not isinstance(reader.get("reacted"), bool) or not filled(reader.get("reaction_words")):
                        reaction_missing = True
                    elif reader.get("reacted") is True:
                        reacted += 1
            if reaction_missing:
                errors.append(f"stimulus {n}: reaction test is missing: each busy reader needs reaction_words, the reader's quoted reaction, and reacted true or false")
            else:
                lines.append(f"stimulus {n}: record reaction {reacted}/10 advisory only; the blind reaction pretest decides")
            if not reaction_missing:
                errors.extend(reaction_definition_errors(n, readers, "record"))
            if any(i.startswith("R") for i in ids):
                errors.append(f"stimulus {n}: busy-reader one-read test must use fresh readers, not the locked panel")
            if len(set(ids)) != 10:
                errors.append(f"stimulus {n}: busy-reader one-read test needs 10 distinct readers")
            if got < BUSY_READ_MIN:
                errors.append(f"stimulus {n}: busy-reader one-read comprehension {got}/10, needs at least {BUSY_READ_MIN}/10")
                lines.append(f"stimulus {n}: busy-reader one-read {got}/10 FAIL")
            else:
                lines.append(f"stimulus {n}: busy-reader one-read {got}/10 PASS")
        if seen != set(range(1, 8)):
            errors.append("busy-reader one-read test must cover stimuli 1 to 7")
    errors.extend(check_distinctness(record, lines))
    errors.extend(check_blind_reaction(record, lines))
    if role == "maker" and total and restated * 2 > total:
        errors.append(f"maker pretest is invalid: {restated} of {total} answers are judged restated, more than half")
    if panel_info and panel_info.get("skeptics"):
        seq_before = len(errors)
        for pid, stype in sorted(panel_info["skeptics"].items()):
            judgments = history.get(pid, {})
            reached_boxes = [n for n, j in judgments.items() if j == "reached"]
            shift_boxes = [n for n, j in judgments.items() if j in ("reached", "softened")]
            designed = panel_info["designed"].get(pid, set())
            designed_hit = any(n in designed for n in shift_boxes)
            designed_reached = any(n in designed for n in reached_boxes)
            ok = (len(reached_boxes) >= 1 and designed_reached) or (len(shift_boxes) >= 3 and designed_hit)
            mark = "PASS" if ok else "FAIL"
            lines.append(
                f"sequence {pid} ({stype}): reached {len(reached_boxes)}, reached or softened {len(shift_boxes)}, "
                f"designed stage covered {'yes' if designed_hit else 'no'} {mark}"
            )
            if not ok:
                errors.append(
                    f"sequence {pid}: needs at least 1 reached box designed for this objection, or at least 3 reached or softened boxes including a stage designed for this objection"
                )
        if len(errors) == seq_before:
            lines.append("sequence: PASS")
        else:
            lines.append("sequence: FAIL")
    return errors, lines


def check_distinctness(record, lines):
    """Adjacent-box distinctness. Objective: each box gives the reader a new shift for its own stage."""
    errors = []
    items = record.get("adjacent_distinctness")
    if not isinstance(items, list):
        return ["adjacent-box distinctness test is missing: record adjacent_distinctness for boxes 2 to 7, with 10 fresh busy readers each"]
    seen = set()
    for item in items:
        if not isinstance(item, dict) or item.get("id") not in range(2, 8):
            errors.append("adjacent-box distinctness test has a box without id 2 to 7")
            continue
        n = item["id"]
        seen.add(n)
        readers = item.get("readers")
        if not isinstance(readers, list) or len(readers) != 10:
            errors.append(f"stimulus {n}: adjacent-box distinctness test needs 10 fresh busy readers")
            continue
        ids = []
        new = 0
        bad = False
        for reader in readers:
            if not isinstance(reader, dict) or not filled(reader.get("persona")) or not filled(reader.get("answer")) or not isinstance(reader.get("new_shift"), bool):
                bad = True
                continue
            ids.append(reader["persona"].strip().split()[0])
            if reader["new_shift"] is True:
                new += 1
        if bad:
            errors.append(f"stimulus {n}: each distinctness reader needs a persona, an answer, and new_shift true or false")
        if any(i.startswith("R") for i in ids):
            errors.append(f"stimulus {n}: adjacent-box distinctness test must use fresh readers, not the locked panel")
        if len(set(ids)) != 10:
            errors.append(f"stimulus {n}: adjacent-box distinctness test needs 10 distinct readers")
        if new < DISTINCT_MIN:
            errors.append(f"stimulus {n}: adjacent-box distinctness {new}/10 found something new versus stimulus {n - 1}, needs at least {DISTINCT_MIN}/10; a box that only changes the scene fails")
            lines.append(f"stimulus {n}: adjacent-box distinctness {new}/10 FAIL")
        else:
            lines.append(f"stimulus {n}: adjacent-box distinctness {new}/10 PASS")
    if seen != set(range(2, 8)):
        errors.append("adjacent-box distinctness test must cover stimuli 2 to 7")
    return errors



def reaction_definition_errors(n, readers, label):
    """Objective: reacted means recognition, surprise or tension, not understanding."""
    errors = []
    for reader in readers:
        if not isinstance(reader, dict):
            continue
        level = reader.get("reaction_level")
        who = reader.get("persona", "?")
        if not isinstance(level, int) or isinstance(level, bool) or level not in (0, 1, 2, 3):
            errors.append(f"stimulus {n}: {label} reader {who} needs reaction_level 0, 1, 2 or 3")
            continue
        counts = level in REACTED_LEVELS
        if isinstance(reader.get("reacted"), bool) and reader["reacted"] != counts:
            errors.append(f"stimulus {n}: {label} reader {who} has reacted {str(reader['reacted']).lower()} but reaction_level {level}; only levels 2 and 3 count as reacted")
        words = reader.get("reaction_words")
        if reader.get("reacted") is True and filled(words):
            low = words.lower()
            non = [a for a in NON_REACTION_ANCHORS if a.lower() in low]
            hit = [a for a in REACTION_ANCHORS if a.lower() in low]
            if non and not hit:
                errors.append(f"stimulus {n}: {label} reader {who} is counted as reacted, but reaction_words matches only a non-reaction category ({non[0]}): understanding, agreement, reassurance or intention to try")
    return errors


def capability_ending(text, patterns=None):
    patterns = CAPABILITY_ENDINGS if patterns is None else patterns
    body = text.strip().rstrip("。．.！!？?」』 ")
    clause = re.split(r"[。．！？!?、,]", body)[-1].strip().lower()
    for pat in patterns:
        q = pat.lower()
        # Japanese capability endings close the clause. English equivalents open it.
        if clause.endswith(q) or (q.isascii() and clause.startswith(q)):
            return pat
    return None


def _reaction_map(items, label, errors):
    """Return {(box, index): reacted} and validate the definition."""
    out = {}
    if not isinstance(items, list) or len(items) != 7:
        errors.append(f"{label}: busy-reader reaction needs stimuli 1 to 7")
        return None
    seen = set()
    for item in items:
        if not isinstance(item, dict) or item.get("id") not in range(1, 8):
            errors.append(f"{label}: stimulus without id 1 to 7")
            continue
        n = item["id"]
        seen.add(n)
        readers = item.get("readers")
        if not isinstance(readers, list) or len(readers) != 10:
            errors.append(f"stimulus {n}: {label} needs 10 readers")
            continue
        errors.extend(reaction_definition_errors(n, readers, label))
        for k, reader in enumerate(readers):
            if isinstance(reader, dict) and isinstance(reader.get("reacted"), bool):
                level = reader.get("reaction_level")
                reacted = reader["reacted"] and level in REACTED_LEVELS
                out[(n, k)] = reacted
    if seen != set(range(1, 8)):
        errors.append(f"{label}: must cover stimuli 1 to 7")
    return out


def check_blind_reaction(record, lines):
    errors = []
    blind = record.get("blind_reaction_pretest")
    if not isinstance(blind, dict):
        return ["blind reaction pretest is missing: a maker-only reaction is advisory and cannot pass the gate; record blind_reaction_pretest from a separate blind pretester"]
    role = blind.get("pretester_role")
    if not filled(role) or not any(w in role.lower() for w in BLIND_ROLE_WORDS):
        errors.append("blind reaction pretest: pretester_role must be a blind or non-maker role, recorded as a role")
    att = blind.get("blindness_attestation")
    if not isinstance(att, dict) or att.get("inputs_given") != FINAL_BOXES_ONLY or att.get("maker_intent_seen") is not False or att.get("draft_history_seen") is not False:
        errors.append("blind reaction pretest: blindness_attestation must state inputs_given \"final boxes only\", maker_intent_seen false and draft_history_seen false")
    blind_map = _reaction_map(blind.get("busy_one_read"), "blind reaction pretest", errors)
    if blind_map is not None:
        for n in range(1, 8):
            got = sum(1 for (b, _), v in blind_map.items() if b == n and v)
            if got < REACTION_MIN:
                errors.append(f"stimulus {n}: blind busy-reader reaction {got}/10, needs at least {REACTION_MIN}/10 (backstop: 7 of 10 or below fails)")
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 FAIL")
            else:
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 PASS")
    maker_errors = []
    maker_map = _reaction_map(record.get("busy_one_read"), "record", maker_errors)
    if blind_map is None or maker_map is None:
        errors.append("maker vs blind reaction agreement cannot be computed")
        return errors
    keys = sorted(set(blind_map) & set(maker_map))
    if len(keys) != 70:
        errors.append(f"maker vs blind reaction agreement cannot be computed for all 70 reader-box slots, found {len(keys)}")
        return errors
    same = sum(1 for k in keys if blind_map[k] == maker_map[k])
    pct = same / len(keys)
    mark = "PASS" if pct >= AGREEMENT_MIN else "FAIL"
    lines.append(f"maker vs blind reaction agreement {same}/{len(keys)} ({pct:.0%}) {mark}")
    if pct < AGREEMENT_MIN:
        errors.append(f"maker vs blind reaction agreement {same}/{len(keys)} ({pct:.0%}), needs at least 80%")
    return errors


def check_show(record):
    """Objective: before a lock goes to the owner, one real reader has reacted, read by a non-maker."""
    errors = []
    real = record.get("real_reader_reaction") if isinstance(record, dict) else None
    if not isinstance(real, dict):
        return ["show refused: real-reader reaction read is missing; one real reader's reaction, read by a non-maker, must be recorded with quotes"]
    if real.get("reader_kind") != "real":
        errors.append("show refused: real_reader_reaction.reader_kind must be real")
    if real.get("read_by_role") != "non-maker":
        errors.append("show refused: the real-reader reaction must be read by a non-maker")
    quotes = real.get("quotes")
    if not isinstance(quotes, list) or not quotes or not all(filled(q) for q in quotes):
        errors.append("show refused: real_reader_reaction needs the real reader's quotes")
    return errors

def check_pair(maker, nonmaker, sheet=None, panel=None):
    errors, lines = [], []
    for label, rec in (("maker", maker), ("non-maker", nonmaker)):
        e, l = check(rec, sheet, panel)
        lines.append(f"[{label}]")
        lines.extend(l)
        errors.extend(f"{label}: {x}" for x in e)
        if isinstance(rec, dict) and rec.get("role") not in (None, label):
            errors.append(f"{label}: record role is {rec.get('role')!r}")
    a = maker.get("panel_id") if isinstance(maker, dict) else None
    b = nonmaker.get("panel_id") if isinstance(nonmaker, dict) else None
    if not filled(a) or not filled(b) or a.strip() != b.strip():
        errors.append(f"maker and non-maker records must use the same locked panel: maker panel_id {a!r}, non-maker panel_id {b!r}")
    else:
        lines.append(f"panel_id match: {a.strip()}")
    return errors, lines


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv):
    args = list(argv[1:])
    patterns = None
    if "--capability-patterns" in args:
        i = args.index("--capability-patterns")
        if i + 1 >= len(args):
            print(__doc__, file=sys.stderr)
            return 2
        try:
            patterns = read_json(args[i + 1])
        except (OSError, ValueError) as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 2
        if not isinstance(patterns, list) or not all(isinstance(x, str) for x in patterns):
            print("FAIL: capability patterns must be a JSON list of strings", file=sys.stderr)
            return 2
        del args[i:i + 2]
    if args and args[0] == "--form":
        if len(args) != 2:
            print("usage: check_stimulus_read_aloud.py --form SHEET-DATA.json [--capability-patterns PATTERNS.json]", file=sys.stderr)
            return 2
        try:
            data = read_json(args[1])
        except (OSError, ValueError) as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 2
        items = data.get("stimuli") if isinstance(data, dict) else data
        if not isinstance(items, list):
            print("FAIL: expected a stimuli list")
            return 1
        bad = 0
        for i, item in enumerate(items, 1):
            text = item.get("stimulus") if isinstance(item, dict) else item
            problems = stimulus_form_errors(text)
            flag = capability_ending(text, patterns) if isinstance(text, str) else None
            if flag:
                problems = problems + [f"capability-ending backstop: final clause ends with {flag}"]
            print(f"stimulus {i}: form " + ("PASS" if not problems else "FAIL"))
            for problem in problems:
                print(f"  {problem}")
            bad += bool(problems)
        print("FORM RESULT: " + ("FAIL" if bad else "PASS"))
        return 1 if bad else 0
    show = False
    if args and args[0] == "--show":
        show = True
        args = args[1:]
    panel_path = None
    if "--panel" in args:
        i = args.index("--panel")
        if i + 1 >= len(args):
            print(__doc__, file=sys.stderr)
            return 2
        panel_path = args[i + 1]
        del args[i:i + 2]
    try:
        panel = read_json(panel_path) if panel_path else None
        if args and args[0] == "--pair":
            if len(args) not in (3, 4):
                print(__doc__, file=sys.stderr)
                return 2
            maker, nonmaker = read_json(args[1]), read_json(args[2])
            sheet = read_json(args[3]) if len(args) == 4 else None
            errors, lines = check_pair(maker, nonmaker, sheet, panel)
        else:
            if len(args) not in (1, 2):
                print(__doc__, file=sys.stderr)
                return 2
            record = read_json(args[0])
            sheet = read_json(args[1]) if len(args) == 2 else None
            errors, lines = check(record, sheet, panel)
            if show:
                errors = errors + check_show(record)
    except (OSError, ValueError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2
    print("\n".join(lines + [f"FAIL: {e}" for e in errors]))
    print("RESULT: " + ("FAIL" if errors else "PASS"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
