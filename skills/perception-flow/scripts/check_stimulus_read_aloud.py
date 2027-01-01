#!/usr/bin/env python3
"""Check the free-text read-aloud test record for Perception Flow Model stimuli.

Usage:
  check_stimulus_read_aloud.py RECORD.json [SHEET-DATA.json] [--panel PANEL.json] [--voc VOC.csv] [--reaction-panel RPANEL.json] [--lock LOCK.json] [--prior-record PRIOR.json] [--blind-pretest BLIND.json] [--key-terms TERMS.json] [--brand-terms BRAND-TERMS.json]
  check_stimulus_read_aloud.py --pair MAKER.json NONMAKER.json [SHEET-DATA.json] [--panel PANEL.json]
  check_stimulus_read_aloud.py --form SHEET-DATA.json [--capability-patterns PATTERNS.json]
  check_stimulus_read_aloud.py --show RECORD.json [SHEET-DATA.json] [--panel PANEL.json]
  check_stimulus_read_aloud.py --blind-only BLIND.json [--reaction-panel RP.json] [--lock LOCK.json] [--transitions T.md] [--candidates C.json]

Exit 0 when all seven stimuli have ten distinct simulated readers from a
schema v2 panel, every box meets the calibrated floors, and the sequence covers
every named skeptic. Exit 1 on a failed or incomplete record, 2 on bad usage, 4 on PANEL_REVIEW_REQUIRED (any reader with 0 reactions across two builds).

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
import contextlib
import contextvars
import copy
import csv
import functools
import inspect
import datetime
import hashlib
import json
import unicodedata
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
REACTION_MIN = 6  # v0.2.29: 60% screened-panel benchmark (CleverX 60%+ good/strong; mTab 52%-63% leading)
VOC_MIN_STATEMENTS = 30
REACTION_PANEL_SIZE = 10
EXIT_PANEL_REVIEW = 4

JP_STOPWORDS = {
    "こと", "もの", "ため", "よう", "それ", "これ", "あれ", "どれ", "とき", "まま",
    "ところ", "自分", "相手", "場合", "状態", "方法", "内容", "結果", "理由", "意味",
    "必要", "可能", "最初", "最後", "今回", "毎回", "今日", "明日", "昨日", "今週",
    "来週", "先週", "毎日", "一度", "一つ", "二つ", "三つ", "少し", "全部", "本当",
}
EN_STOPWORDS = {
    "this", "that", "with", "from", "have", "your", "they", "them", "then", "when",
    "what", "into", "about", "after", "before", "their", "there", "where", "which",
    "while", "would", "could", "should", "just", "only", "more", "some", "each",
    "once", "same", "every", "very", "also", "been", "were", "will", "does", "done",
    "make", "made", "take", "took", "give", "gave", "keep", "kept", "next", "last",
    "first", "still", "even", "much", "many", "most", "other", "than", "then", "here",
}
JP_KANJI_RE = re.compile(r"[一-鿿]{2,}")
JP_KATA_RE = re.compile(r"[ァ-ヶー]{2,}")
EN_WORD_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{3,}")
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
DATE_RE = re.compile(r"\b\d{4}(?:-\d{2}(?:-\d{2})?)?\b")

# v0.2.30 constants
JP_PHRASE_MIN_CHARS = 8
EN_PHRASE_MIN_WORDS = 4

# v0.2.32 REQUIRED_EVIDENCE_RESTATES_TARGET backstop.
# Objective: required_evidence names the observable cause that produces the
# 'to' perception. When the evidence restates the act or end state in 'to',
# every candidate reads as a report of that end state, and readers it does
# not apply to have nothing to react to.
DEFAULT_RESTATE_THRESHOLD = 0.5
DEFAULT_RESTATE_JP_NGRAM = 2
EN_RESTATE_STOPWORDS = EN_STOPWORDS | {
    "the", "and", "for", "are", "was", "not", "but", "you", "your", "our",
    "reader", "want", "wants", "need", "needs", "this", "that",
}
JP_RESTATE_STOPWORDS = JP_STOPWORDS | {
    "これ", "それ", "あれ", "この", "その", "ここ", "そこ",
}
JP_PARTICLES = set("はがをにのへとでもや")
EN_VERBISH = re.compile(
    r"(?:ing|ed|es|s|en)$|^(?:teach|taught|pass|passed|hand|handed|show|shown|check|checked)$"
)
JP_VERB_ENDINGS = (
    "たい", "ます", "ました", "ません", "ない", "った", "って", "んで",
    "いて", "して", "て", "た", "る", "う", "く", "ぐ", "す", "つ", "ぬ", "ぶ", "む",
)

DEFAULT_NARRATION_PATTERNS = [
    ("past_tense_anecdote_tara_ta", r"(?:したら|んだら|ったら|いたら|せたら|見たら|頼んだら|見せたら).{1,60}(?:した|んだ|った|いた|きた|済んだ|使った|進んだ|戻った|変わった)(?:。|$)"),
    ("this_time_anecdote", r"今回は"),
    ("quoted_inner_monologue", r"「[^」]{2,60}」[。、]?(?:そう思っ|と思っ|と感じ|と考え)"),
    ("hook_question", r"(?:ませんか|でしょうか)[。？?]|(?:[？?])$"),
    ("before_after_claim", r"(?:がなくなった|はなくなった|ゼロになった|いらなくなった)"),
    ("en_past_anecdote", r"(?i)\b(?:last week|this time|yesterday|when i tried)\b"),
    ("past_tense_ending", r"(?:た|でした|ました)(?=[。！!]|\s*$)"),
    ("en_first_person_past", r"(?i)\b(?:i|we)\s+(?:asked|wrote|tried|did|was|were|had|saw|got|made|sent|checked|fixed|ended)\b"),
]
EMP_COUNT_RE = re.compile(r"(?:従業員\s*(\d{1,6})\s*名|(\d{1,6})\s*(?:employees|staff|people))", re.I)
EMP_RANGE_RE = re.compile(r"(\d{1,6})\s*(?:to|-|~|〜)\s*(\d{1,6})\s*(?:employees|名)", re.I)
JP_CHUNK_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]{2,}")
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
# availability is a likely flat ending. The primary method is a checkable present-tense statement.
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



def reader_id_of(reader):
    if not isinstance(reader, dict):
        return ""
    for key in ("reader_id", "id"):
        v = reader.get(key)
        if filled(v):
            return str(v).strip().split()[0]
    p = reader.get("persona")
    if filled(p):
        return str(p).strip().split()[0]
    return ""


def load_voc_file(path):
    p = Path(path)
    if p.suffix.lower() == ".csv":
        rows = []
        with p.open("r", encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            for row in reader:
                rows.append({(k or "").strip().lower(): (v or "").strip() for k, v in row.items()})
        return rows
    data = json.loads(p.read_text(encoding="utf-8"))
    if isinstance(data, dict) and isinstance(data.get("statements"), list):
        return data["statements"]
    if isinstance(data, list):
        return data
    raise ValueError("VOC file must be a CSV or a JSON list/object with 'statements'")


def _voc_field(row, names):
    if not isinstance(row, dict):
        return ""
    low = {str(k).strip().lower(): v for k, v in row.items()}
    for n in names:
        v = low.get(n)
        if filled(v):
            return str(v).strip()
    return ""


def _extract_key_terms(text, configured_terms=None):
    if not isinstance(text, str) or not text.strip():
        return []
    if configured_terms is not None:
        return [t for t in configured_terms if t and t in text]
    found = []
    seen = set()
    for pat in (JP_KANJI_RE, JP_KATA_RE):
        for m in pat.finditer(text):
            tok = m.group(0)
            if tok not in JP_STOPWORDS and tok not in seen:
                seen.add(tok)
                found.append(tok)
    for m in EN_WORD_RE.finditer(text):
        tok = m.group(0).lower()
        if tok not in EN_STOPWORDS and tok not in seen:
            seen.add(tok)
            found.append(tok)
    return found


FINAL_CTA_BOX = 7
CHECKABLE_STATEMENT = "checkable_statement"
LEGACY_FORM_FIELDS = ("form", "stimulus_form", "writing_form", "writing_method")


def _documented(v):
    if not filled(v):
        return False
    t = v.strip()
    return t.lower() not in ("todo", "tbd", "placeholder", "none", "n/a", "unknown") and not (t.startswith("<") and t.endswith(">"))


def _contains_term(text, term):
    if term.isascii():
        return bool(re.search(r"(?<![A-Za-z0-9_-])" + re.escape(term) + r"(?![A-Za-z0-9_-])", text, re.I))
    return term in text


def resolve_brand_terms(record, sheet, brand_terms):
    """Validate a documented brand-term exemption list. Only the final CTA box may use it."""
    errors, valid, listed = [], [], []
    raw = brand_terms
    if raw is None:
        for src in (record, sheet):
            if isinstance(src, dict) and src.get("brand_terms") is not None:
                raw = src.get("brand_terms")
                break
    if raw is None:
        return valid, listed, errors
    if isinstance(raw, dict):
        raw = raw.get("brand_terms")
    if not isinstance(raw, list):
        return valid, listed, ["BRAND_TERM_EXEMPTION_INVALID [backstop]: brand terms must be a JSON list of entries with term, objective, and source or date"]
    for i, entry in enumerate(raw, 1):
        if not isinstance(entry, dict):
            if filled(entry):
                listed.append(entry.strip())
            errors.append(f"BRAND_TERM_EXEMPTION_INVALID [backstop]: brand term entry {i} is undocumented; record term, objective, and source or date")
            continue
        term = entry.get("term")
        if _documented(term):
            listed.append(term.strip())
        missing = []
        if not _documented(term):
            missing.append("term")
        if not _documented(entry.get("objective")):
            missing.append("objective")
        source = entry.get("source")
        date = entry.get("date")
        valid_date = False
        if _documented(date):
            try:
                datetime.date.fromisoformat(date.strip())
                valid_date = True
            except ValueError:
                valid_date = False
        if not _documented(source) and not valid_date:
            missing.append("source or date")
        if missing:
            errors.append(f"BRAND_TERM_EXEMPTION_INVALID [backstop]: brand term entry {i} ({term if isinstance(term, str) else 'no term'}) is missing: {', '.join(missing)}")
        else:
            valid.append(term.strip())
    return valid, listed, errors


def _legacy_declarations(obj, label):
    errors = []
    if not isinstance(obj, dict):
        return errors
    for key in LEGACY_FORM_FIELDS:
        if key in obj:
            val = obj.get(key)
            if val not in KNOWN_FORMS:
                errors.append(f"{label}: STIMULUS_NARRATION [backstop]: legacy field {key} declares {val!r}; only checkable_statement or witnessed_event is accepted; the retired lived-moment and past-anecdote forms are refused")
    return errors


def check_statement_declarations(record, sheet, candidates=None):
    """Objective: the reader recognises themselves by checking the statement against their own work, not by being told a story."""
    errors = []
    rec_items = record.get("stimuli") if isinstance(record, dict) and isinstance(record.get("stimuli"), list) else []
    sheet_items = sheet.get("stimuli") if isinstance(sheet, dict) and isinstance(sheet.get("stimuli"), list) else []
    for label, top in (("record", record), ("sheet", sheet)):
        if not isinstance(top, dict):
            continue
        for key in ("statement_form", "stimulus_form", "writing_form", "writing_method"):
            if key in top and top.get(key) not in KNOWN_FORMS:
                errors.append(f"{label}: STIMULUS_NARRATION [backstop]: {key} declares {top.get(key)!r}; only checkable_statement or witnessed_event is accepted")
        if label == "record" and filled(top.get("method")):
            m = top["method"].strip().lower().replace("-", "_").replace(" ", "_")
            if m in ("lived_moment", "lived_or_witnessed_moment", "present_tense_lived_moment", "past_anecdote", "anecdote", "narration"):
                errors.append(f"record: STIMULUS_NARRATION [backstop]: method declares retired form {top['method']!r}")
    for n in range(1, 8):
        ri = next((x for x in rec_items if isinstance(x, dict) and x.get("id") == n), None)
        si = sheet_items[n - 1] if len(sheet_items) >= n and isinstance(sheet_items[n - 1], dict) else None
        errors.extend(declaration_errors(n, [ri, si]))
    pool = candidates
    if pool is None and isinstance(record, dict):
        pool = record.get("candidates") or record.get("candidate_pool")
    if isinstance(pool, dict):
        pool = pool.get("boxes") or pool.get("stimuli") or pool.get("candidates")
    if isinstance(pool, list):
        for idx, box in enumerate(pool, 1):
            if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                for ci, c in enumerate(box["candidates"], 1):
                    if not isinstance(c, dict):
                        continue
                    label = f"stimulus {box.get('id', idx)} candidate {ci}"
                    errors.extend(_legacy_declarations(c, label))
                    if "statement_form" in c and c.get("statement_form") not in KNOWN_FORMS:
                        errors.append(f"{label}: STIMULUS_NARRATION [backstop]: statement_form declares {c.get('statement_form')!r}; only checkable_statement is accepted")
                    mech = c.get("mechanism")
                    if filled(mech) and re.search(r"(?i)lived[ _-]*moment|witnessed[ _-]*moment|anecdote|past[ _-]*tense", mech):
                        errors.append(f"{label}: STIMULUS_NARRATION [backstop]: mechanism {mech!r} is a retired narration form")
    return errors


def declaration_errors(n, sources):
    errors = []
    declarations = []
    reads = []
    for src in sources:
        if not isinstance(src, dict):
            continue
        errors.extend(_legacy_declarations(src, f"stimulus {n}"))
        if "statement_form" in src:
            declarations.append(("statement_form", src.get("statement_form")))
        else:
            for key in LEGACY_FORM_FIELDS:
                if src.get(key) in KNOWN_FORMS:
                    declarations.append((key, src.get(key)))
        if "reader_check" in src:
            reads.append(src.get("reader_check"))
    if not declarations:
        errors.append(f"stimulus {n}: STIMULUS_NARRATION [backstop]: statement_form is missing; declare checkable_statement")
    for key, val in declarations:
        if val not in KNOWN_FORMS:
            errors.append(f"stimulus {n}: STIMULUS_NARRATION [backstop]: {key} declares {val!r}; only checkable_statement or witnessed_event is accepted; the retired lived-moment and past-anecdote forms are refused")
    if any(val == CHECKABLE_STATEMENT for _, val in declarations) and (not reads or not all(_documented(x) for x in reads)):
        errors.append(f"stimulus {n}: STIMULUS_NARRATION [backstop]: reader_check must state what the reader can verify as true or false about their own work")
    return errors


# ---------------------------------------------------------------------------
# v0.2.31 witnessed-event form, intended-shift scoring, upstream terms, evidence
# ---------------------------------------------------------------------------
WITNESSED_EVENT = "witnessed_event"
DEFAULT_FORM_POLICY = {
    "1": ["checkable_statement", "witnessed_event"],
    "2": ["checkable_statement", "witnessed_event"],
    "3": ["witnessed_event"],
    "4": ["witnessed_event"],
    "5": ["witnessed_event"],
    "6": ["witnessed_event"],
    "7": ["witnessed_event"],
}
KNOWN_FORMS = ("checkable_statement", "witnessed_event")
# Backstop patterns. Objective: a later box shows an event or result the reader can
# watch; a general claim, capability statement or comparison gives nothing to watch.
DEFAULT_CLAIM_PATTERNS = [
    ("comparison", r"より[、,]?.{0,40}(?:ほうが|方が)|(?:ほうが|方が)[、,]"),
    ("comparison_cases", r"場合と.{0,40}場合では"),
    ("capability", r"(?:使える|頼める|できる|できます|出せる)(?:形|仕事|よう)?(?:で|に)?(?:残る|なる|近づく)?[。．]?$"),
    ("general_change", r"(?:量が変わる|が変わる|ことになる)[。．]?$"),
    ("conditional_claim", r"(?:なら|れば|すれば)[、,].{0,40}(?:なる|減る|進む|近づく|使える)[。．]?$"),
    ("en_comparison", r"(?i)\b(?:more|less|better|worse)\b.{0,40}\bthan\b|\bthan\b"),
    ("en_capability", r"(?i)\b(?:can|could|is able to)\b.{0,40}[.!]?$"),
]
# Backstop patterns. Objective: the event must stand on what is shown, not on hiding
# who the company is.
DEFAULT_COMPANY_HIDING_PATTERNS = [
    ("company_name_hidden", r"社名を伏せ|社名を隠|社名なし|匿名の会社"),
    ("placeholder_company", r"某社|[A-ZＡ-Ｚ]社(?![員会])|X社"),
    ("en_anonymised_company", r"(?i)\b(?:company|client)\s+(?:name\s+)?(?:hidden|anonymi[sz]ed|withheld)\b|\bcompany\s+[A-Z]\b"),
]
EVENT_RELAXED_NARRATION = ("past_tense_ending", "past_tense_anecdote_tara_ta")
DEFAULT_PAIR_BOXES = (6, 7)
DEFAULT_PAIR_PARTS = {
    "request": ["頼む", "頼み", "依頼", "指示", "request", "ask"],
    "verify": ["確かめ", "確認", "検証", "照合", "verify", "check"],
}
DEFAULT_SOLO_ACTOR_PATTERNS = [
    r"上司", r"チーム", r"レビュー担当", r"レビュアー", r"同じ部署",
    r"(?i)\b(?:boss|manager|team|reviewer|supervisor)\b",
]
REACTION_TYPES = ("intended_shift", "recognition_only", "none")
RECOGNITION_WORDS = ("まさにうち", "自分のこと", "心当たり", "うちも同じ", "自分のやり方", "that's me", "that is me", "rings a bell")
UPSTREAM_KINDS = ("strategy", "brand holotype model", "approved bio", "banner", "sheet purpose", "locked state")


def _norm(t):
    return re.sub(r"\s+", "", str(t)).strip("。．.、,")


def load_form_policy(raw):
    policy = {k: list(v) for k, v in DEFAULT_FORM_POLICY.items()}
    errors = []
    if raw is None:
        return policy, errors
    if isinstance(raw, dict) and isinstance(raw.get("form_policy"), dict):
        raw = raw["form_policy"]
    if not isinstance(raw, dict):
        return policy, ["FORM_POLICY_INVALID: form policy must be an object mapping box 1 to 7 to allowed statement forms"]
    for k, v in raw.items():
        key = str(k).strip()
        if key not in policy:
            errors.append(f"FORM_POLICY_INVALID: unknown box {k!r}")
            continue
        if isinstance(v, str):
            v = [v]
        if not isinstance(v, list) or not v or not all(x in KNOWN_FORMS for x in v):
            errors.append(f"FORM_POLICY_INVALID: box {key} must list one or more of {', '.join(KNOWN_FORMS)}")
            continue
        policy[key] = list(v)
    return policy, errors


def _pattern_list(raw, default, key):
    if raw is None:
        return list(default)
    if isinstance(raw, dict):
        raw = raw.get(key, raw)
    if isinstance(raw, dict):
        return list(raw.items())
    if isinstance(raw, list):
        out = []
        for i, x in enumerate(raw, 1):
            if isinstance(x, dict) and filled(x.get("pattern")):
                out.append((str(x.get("label") or f"custom_{i}"), x["pattern"]))
            elif filled(x):
                out.append((f"custom_{i}", x))
        return out
    return list(default)


def _items_by_box(container):
    out = {}
    items = container.get("stimuli") if isinstance(container, dict) and isinstance(container.get("stimuli"), list) else []
    for i, x in enumerate(items, 1):
        if isinstance(x, dict):
            n = x.get("id") if isinstance(x.get("id"), int) and not isinstance(x.get("id"), bool) else i
            if n in range(1, 8) and n not in out:
                out[n] = x
    return out


def _field(n, key, *sources):
    for src in sources:
        if isinstance(src, dict) and src.get(key) is not None:
            return src.get(key)
    return None


def box_forms(record, sheet, policy):
    rec, sh = _items_by_box(record), _items_by_box(sheet)
    forms = {}
    for n in range(1, 8):
        f = _field(n, "statement_form", rec.get(n), sh.get(n))
        forms[n] = f if isinstance(f, str) else None
    return forms


def _claim_hits(text, claim_patterns):
    hits = []
    for label, rx in claim_patterns:
        m = re.search(rx, text.strip())
        if m:
            hits.append((label, m.group(0)))
    return hits


def check_event_forms(record, sheet, lines, policy=None, claim_patterns=None, company_patterns=None, candidates=None):
    """v0.2.31 form policy. Objective: later shifts happen when the reader watches an event or result."""
    errors = []
    policy = policy or {k: list(v) for k, v in DEFAULT_FORM_POLICY.items()}
    claims = claim_patterns if claim_patterns is not None else DEFAULT_CLAIM_PATTERNS
    hides = company_patterns if company_patterns is not None else DEFAULT_COMPANY_HIDING_PATTERNS
    rec, sh = _items_by_box(record), _items_by_box(sheet)
    forms = box_forms(record, sheet, policy)
    for n in range(1, 8):
        allowed = policy.get(str(n), [])
        form = forms[n]
        text = _field(n, "stimulus", rec.get(n), sh.get(n))
        text = text if isinstance(text, str) else ""
        if form is not None and form not in allowed:
            if form == CHECKABLE_STATEMENT:
                errors.append(f"stimulus {n}: GENERAL_CLAIM_IN_EVENT_BOX [backstop]: statement_form checkable_statement is not allowed for this box; allowed: {', '.join(allowed)}")
            else:
                errors.append(f"stimulus {n}: STIMULUS_NARRATION [backstop]: statement_form {form!r} is not allowed for this box; allowed: {', '.join(allowed)}")
        if form == WITNESSED_EVENT:
            ev = _field(n, "observed_event", rec.get(n), sh.get(n))
            if not _documented(ev):
                errors.append(f"stimulus {n}: OBSERVED_EVENT_MISSING: witnessed_event box must declare observed_event, the event or result the reader observes")
            elif text and _norm(ev) not in _norm(text):
                errors.append(f"stimulus {n}: OBSERVED_EVENT_MISSING: observed_event {ev!r} is not part of the box text")
        event_box = form == WITNESSED_EVENT or allowed == [WITNESSED_EVENT]
        if event_box and text:
            for label, hit in _claim_hits(text, claims):
                errors.append(f"stimulus {n}: GENERAL_CLAIM_IN_EVENT_BOX [backstop]: box reads as a general claim, capability statement or comparison ({label}: {hit!r}); show an observable event or result")
            flag = capability_ending(text)
            if flag and not any(label == "capability" for label, _ in _claim_hits(text, claims)):
                errors.append(f"stimulus {n}: GENERAL_CLAIM_IN_EVENT_BOX [backstop]: box ends on a capability statement ({flag})")
        if text:
            for label, rx in hides:
                m = re.search(rx, text)
                if m:
                    errors.append(f"stimulus {n}: COMPANY_NAME_HIDDEN [backstop]: box relies on an anonymised or hidden company name ({label}: {m.group(0)!r})")
    # Candidates that declare a form must follow the same policy.
    pool = candidates
    if pool is None and isinstance(record, dict):
        pool = record.get("candidates") or record.get("candidate_pool")
    if isinstance(pool, dict):
        pool = pool.get("boxes") or pool.get("stimuli") or pool.get("candidates")
    if isinstance(pool, list):
        for idx, box in enumerate(pool, 1):
            if not isinstance(box, dict) or not isinstance(box.get("candidates"), list):
                continue
            bid = box.get("id") if isinstance(box.get("id"), int) else box.get("box", idx)
            if bid not in range(1, 8):
                continue
            for ci, c in enumerate(box["candidates"], 1):
                if isinstance(c, dict) and "statement_form" in c and c.get("statement_form") not in policy.get(str(bid), []):
                    code = "GENERAL_CLAIM_IN_EVENT_BOX" if c.get("statement_form") == CHECKABLE_STATEMENT else "STIMULUS_NARRATION"
                    errors.append(f"stimulus {bid} candidate {ci}: {code} [backstop]: statement_form {c.get('statement_form')!r} is not allowed for this box")
    return errors


def narration_for_forms(texts, forms, narration_patterns=None):
    """Run the narration backstops; event boxes skip only the past-tense and tara-ta patterns."""
    errors = []
    for n, text in enumerate(texts, 1):
        pats = narration_patterns
        base = DEFAULT_NARRATION_PATTERNS
        if pats is not None:
            if isinstance(pats, dict):
                base = list(pats.items())
            elif isinstance(pats, list):
                base = [(f"custom_{i+1}", pat) for i, pat in enumerate(pats)]
        if forms.get(n) == WITNESSED_EVENT:
            base = [(l, r) for l, r in base if l not in EVENT_RELAXED_NARRATION]
        errors.extend(check_statement_form_narration([text], narration_patterns=dict(base) if base else {"none": r"(?!x)x"}))
    # renumber: check_statement_form_narration numbers from 1 for each single text
    fixed = []
    idx = 0
    for e in errors:
        fixed.append(e)
    out = []
    # Re-run per box to attach the right box number.
    out = []
    for n, text in enumerate(texts, 1):
        pats = narration_patterns
        base = DEFAULT_NARRATION_PATTERNS
        if pats is not None:
            if isinstance(pats, dict):
                base = list(pats.items())
            elif isinstance(pats, list):
                base = [(f"custom_{i+1}", pat) for i, pat in enumerate(pats)]
        if forms.get(n) == WITNESSED_EVENT:
            base = [(l, r) for l, r in base if l not in EVENT_RELAXED_NARRATION]
        for e in check_statement_form_narration([text], narration_patterns=dict(base) if base else {"none": r"(?!x)x"}):
            out.append(e.replace("stimulus 1:", f"stimulus {n}:", 1))
    return out


def _transitions_list(record, sheet, transitions):
    tr = transitions
    if tr is None and isinstance(record, dict):
        blind = record.get("blind_reaction_pretest")
        if isinstance(blind, dict) and blind.get("transitions") is not None:
            tr = blind.get("transitions")
        elif record.get("transitions") is not None:
            tr = record.get("transitions")
    if isinstance(tr, dict):
        tr = tr.get("transitions")
    return tr


def _box_id(item):
    if not isinstance(item, dict):
        return None
    for k in ("id", "box", "stimulus_id"):
        v = item.get(k)
        if isinstance(v, int) and not isinstance(v, bool):
            return v
    return None


def _pool_boxes(pool):
    if isinstance(pool, dict):
        pool = pool.get("boxes") or pool.get("stimuli") or pool.get("candidates")
    out = {}
    if isinstance(pool, list):
        for i, box in enumerate(pool, 1):
            if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                n = _box_id(box)
                out[n if n is not None else i] = box["candidates"]
    return out


def _item_text(item):
    if not isinstance(item, dict):
        return ""
    for k in ("text", "stimulus", "selected_text"):
        v = item.get(k)
        if isinstance(v, str) and v.strip():
            return v
    return ""


def _verify_span(label, decl, text, ids):
    errors = []
    span = decl.get("evidence_span") if isinstance(decl, dict) else None
    eid = decl.get("evidence_id") if isinstance(decl, dict) else None
    if not isinstance(span, str) or not span.strip():
        errors.append(f"{label}EVIDENCE_SPAN_MISSING: declare evidence_span, the exact substring of this item's own text that shows the required evidence")
    elif not isinstance(text, str) or span not in text:
        errors.append(f"{label}EVIDENCE_SPAN_NOT_FOUND: evidence_span {span!r} does not occur literally in this item's text")
    if not isinstance(eid, str) or not eid.strip():
        errors.append(f"{label}EVIDENCE_ID_MISSING: declare evidence_id matching a required_evidence id of this box's transition")
    elif eid not in ids:
        errors.append(f"{label}EVIDENCE_ID_UNKNOWN: evidence_id {eid!r} is not a required_evidence id of this box's transition")
    return errors


def _judgement_errors(n, judgements, eid, span):
    if not judgements:
        return [f"stimulus {n}: EVIDENCE_JUDGEMENT_MISSING: selected or locked box needs evidence_judgement from the blind verifier in the blind selection record or the lock"]
    errors = []
    for j in judgements:
        if not isinstance(j, dict):
            errors.append(f"stimulus {n}: EVIDENCE_JUDGEMENT_MISSING: evidence_judgement must be an object with evidence_id, verdict and verifier_role")
            continue
        verdict = j.get("verdict")
        if not isinstance(verdict, str) or verdict.strip().upper() != "PASS":
            errors.append(f"stimulus {n}: EVIDENCE_JUDGEMENT_NEGATIVE: blind verifier verdict is {verdict!r}; only PASS allows this box to be selected or locked")
        r = str(j.get("verifier_role") or "").strip().lower()
        if not r or r == "maker" or not any(w in r for w in ("blind", "non-maker", "nonmaker", "verifier")):
            errors.append(f"stimulus {n}: EVIDENCE_JUDGEMENT_MISSING: evidence_judgement needs a blind or non-maker verifier_role")
        if j.get("evidence_id") != eid:
            errors.append(f"stimulus {n}: EVIDENCE_JUDGEMENT_MISMATCH: evidence_judgement evidence_id {j.get('evidence_id')!r} differs from the selected evidence_id {eid!r}")
        if "evidence_span" in j and j.get("evidence_span") != span:
            errors.append(f"stimulus {n}: EVIDENCE_JUDGEMENT_MISMATCH: evidence_judgement refers to a different evidence_span")
    return errors


def _collect_judgements(container, n):
    out = []
    if not isinstance(container, dict):
        return out
    for key in ("evidence_judgement", "evidence_judgment", "evidence_judgements"):
        val = container.get(key)
        if isinstance(val, list):
            out.extend(j for j in val if isinstance(j, dict) and _box_id(j) == n)
        elif isinstance(val, dict) and str(n) in val:
            out.append(val[str(n)])
    return out


EN_IRREGULAR_STEMS = {
    "taught": "teach", "shown": "show", "passed": "pass", "handed": "hand",
    "made": "make", "done": "do", "gone": "go", "seen": "see",
}


def _en_stem(word):
    w = word.lower()
    if w in EN_IRREGULAR_STEMS:
        return EN_IRREGULAR_STEMS[w]
    for suf in ("ingly", "edly", "ing", "ies", "ied", "es", "ed", "s"):
        if len(w) > len(suf) + 2 and w.endswith(suf):
            return w[: -len(suf)]
    return w


def _has_japanese(text):
    return bool(re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", text or ""))


def _en_tokens(text, stopwords):
    out = []
    seen = set()
    for m in re.finditer(r"[A-Za-z][A-Za-z0-9_-]*", text or ""):
        raw = m.group(0).lower()
        if raw in stopwords or len(raw) < 3:
            continue
        stem = _en_stem(raw)
        if stem in stopwords or stem in seen:
            continue
        seen.add(stem)
        out.append((raw, stem))
    return out


def _jp_chunks(text, stopwords):
    cleaned = text or ""
    for sw in sorted(stopwords, key=len, reverse=True):
        cleaned = cleaned.replace(sw, " ")
    parts = re.split(r"[はがをにのへとでもや\s。、．，・「」『』（）()\[\]]+", cleaned)
    return [p for p in parts if p and p not in stopwords]


def _jp_stem_chunk(tok):
    stem = tok
    for end in JP_VERB_ENDINGS:
        if stem.endswith(end) and len(stem) - len(end) >= 1:
            stem = stem[: -len(end)]
            break
    if len(stem) >= 2 and stem[-1] in "しきぎちにびみりい":
        stem = stem[:-1]
    return stem or tok


def _jp_strip_stops(text, stopwords):
    return "".join(_jp_stem_chunk(p) for p in _jp_chunks(text, stopwords))


def _jp_verb_stems(text, stopwords):
    stems = set()
    for tok in _jp_chunks(text, stopwords):
        pieces = re.findall(r"[一-龥]+[ぁ-ん]*|[ァ-ヶー]+|[ぁ-ん]{2,}", tok) or [tok]
        for piece in pieces:
            stem = _jp_stem_chunk(piece)
            if stem and stem not in stopwords:
                stems.add(stem)
    return stems


def _jp_ngrams(text, n, stopwords):
    chars = _jp_strip_stops(text, stopwords)
    if len(chars) < n:
        return {chars} if chars else set()
    return {chars[i:i + n] for i in range(len(chars) - n + 1)}


def evidence_restates_target(description, to_text, threshold=None, stopwords=None, jp_ngram=None):
    """Backstop: return a short reason if description mirrors the to clause, else None.

    English uses normalized token or stem overlap. Japanese uses character
    n-gram or verb-stem overlap. Threshold and stopwords are configurable.
    """
    if not isinstance(description, str) or not isinstance(to_text, str):
        return None
    if not description.strip() or not to_text.strip():
        return None
    threshold = DEFAULT_RESTATE_THRESHOLD if threshold is None else float(threshold)
    jp_ngram = DEFAULT_RESTATE_JP_NGRAM if jp_ngram is None else int(jp_ngram)
    extra = set()
    if isinstance(stopwords, dict):
        extra.update(str(x).lower() for x in (stopwords.get("en") or []) if x)
        extra.update(str(x) for x in (stopwords.get("jp") or stopwords.get("ja") or []) if x)
    elif isinstance(stopwords, (list, tuple, set)):
        extra.update(str(x) for x in stopwords if x)
        extra.update(str(x).lower() for x in stopwords if x)
    en_stops = EN_RESTATE_STOPWORDS | {s.lower() for s in extra}
    jp_stops = JP_RESTATE_STOPWORDS | extra

    reasons = []
    to_en = _en_tokens(to_text, en_stops)
    ev_en = _en_tokens(description, en_stops)
    if to_en and ev_en:
        to_stems = {s for _, s in to_en}
        ev_stems = {s for _, s in ev_en}
        shared = to_stems & ev_stems
        verbs = {s for raw, s in to_en if EN_VERBISH.search(raw) or EN_VERBISH.search(s)}
        if shared & verbs:
            reasons.append("English verb stem " + ", ".join(sorted(shared & verbs)))
        elif to_stems:
            ratio = len(shared) / len(to_stems)
            if shared and ratio >= threshold:
                reasons.append(f"English token overlap {ratio:.2f}")

    if _has_japanese(to_text) or _has_japanese(description):
        to_stems = _jp_verb_stems(to_text, jp_stops)
        ev_stems = _jp_verb_stems(description, jp_stops)
        shared_stems = {s for s in (to_stems & ev_stems) if len(s) >= 1}
        # Prefer stems of length >= 2, but a one-kanji verb stem still counts
        # when it came from a longer conjugated form.
        if shared_stems:
            reasons.append("Japanese verb stem " + ", ".join(sorted(shared_stems)))
        to_grams = _jp_ngrams(to_text, jp_ngram, jp_stops)
        ev_grams = _jp_ngrams(description, jp_ngram, jp_stops)
        if to_grams and ev_grams:
            shared_g = to_grams & ev_grams
            ratio = len(shared_g) / len(to_grams)
            if shared_g and ratio >= threshold:
                reasons.append(f"Japanese n-gram overlap {ratio:.2f}")
    return "; ".join(reasons) if reasons else None


def check_required_evidence(record, sheet, transitions, lines, pair_boxes=None, pair_parts=None, solo_patterns=None,
                            candidates=None, selection=None, lock=None, blind_only=False,
                            restate_threshold=None, restate_stopwords=None, restate_jp_ngram=None):
    """v0.2.32. Objective: prove each event box shows its required evidence.

    The checker verifies literal spans and stable ids only. The blind verifier judges meaning.
    REQUIRED_EVIDENCE_RESTATES_TARGET is a backstop traced to the cause-naming objective.
    """
    errors = []
    tr = _transitions_list(record, sheet, transitions)
    if not isinstance(tr, list):
        return errors  # BLIND_TRANSITIONS_MISSING already reports a missing transition record
    rec, sh = _items_by_box(record), _items_by_box(sheet)
    by_box = {}
    for item in tr:
        if isinstance(item, dict):
            bid = _box_id(item)
            if bid in range(1, 8):
                by_box[bid] = item
    recd = record if isinstance(record, dict) else {}
    blind = recd.get("blind_reaction_pretest") if isinstance(recd.get("blind_reaction_pretest"), dict) else {}
    if candidates is None:
        candidates = recd.get("candidates") or recd.get("candidate_pool")
    pools = _pool_boxes(candidates)
    sel = selection
    if sel is None:
        sel = blind.get("candidate_selection") or blind.get("selected_candidates") or recd.get("candidate_selection")
    winners = {}
    if isinstance(sel, dict):
        ws = sel.get("winners") or sel.get("selected") or sel.get("selections")
        if isinstance(ws, list):
            for w in ws:
                if isinstance(w, dict):
                    n = _box_id(w)
                    if n is None and isinstance(w.get("stimulus"), int):
                        n = w.get("stimulus")
                    if n in range(1, 8):
                        winners[n] = w

    for n in range(1, 8):
        item = by_box.get(n)
        if item is None:
            continue
        entries = item.get("required_evidence")
        if isinstance(entries, dict):
            entries = [entries]
        if not isinstance(entries, list) or not entries:
            errors.append(f"stimulus {n}: REQUIRED_EVIDENCE_MISSING: transition must list required_evidence entries, each with a stable id and a description")
            continue
        ids = set()
        for e in entries:
            if not isinstance(e, dict) or not _documented(e.get("id")) or not _documented(e.get("description")):
                errors.append(f"stimulus {n}: REQUIRED_EVIDENCE_MISSING: each required_evidence entry needs a stable string id and a description")
                continue
            if e["id"] in ids:
                errors.append(f"stimulus {n}: EVIDENCE_ID_DUPLICATE: required_evidence id {e['id']!r} appears more than once")
            ids.add(e["id"])
            hit = evidence_restates_target(
                e.get("description"), item.get("to"),
                threshold=restate_threshold, stopwords=restate_stopwords, jp_ngram=restate_jp_ngram,
            )
            if hit:
                errors.append(
                    f"stimulus {n}: REQUIRED_EVIDENCE_RESTATES_TARGET [backstop]: "
                    f"required_evidence {e['id']!r} mirrors the to clause ({hit}); "
                    f"name the observable cause that produces the to perception, not the act or end state"
                )

        box_cands = pools.get(n, [])
        for ci, c in enumerate(box_cands, 1):
            if isinstance(c, dict) and c.get("control") is not True:
                errors.extend(_verify_span(f"stimulus {n} candidate {ci}: ", c, _item_text(c), ids))

        ri, si, w = rec.get(n), sh.get(n), winners.get(n)
        text = _field(n, "stimulus", ri, si)
        if not (isinstance(text, str) and text.strip()) and w is not None:
            text = _item_text(w)
        if blind_only and not (isinstance(text, str) and text.strip()):
            continue

        decl = None
        for src in (ri, si, w):
            if isinstance(src, dict) and ("evidence_id" in src or "evidence_span" in src):
                decl = src
                break
        matching = [c for c in box_cands if isinstance(c, dict) and c.get("control") is not True
                    and _item_text(c).strip() == str(text or "").strip()]
        if decl is None and matching:
            decl = matching[0]
        errors.extend(_verify_span(f"stimulus {n}: ", decl, text, ids))

        if w is not None and w is not decl and ("evidence_id" in w or "evidence_span" in w):
            errors.extend(_verify_span(f"stimulus {n} winner: ", w, _item_text(w) or text, ids))
        if decl is not None and matching:
            if not any(c.get("evidence_id") == decl.get("evidence_id") and c.get("evidence_span") == decl.get("evidence_span") for c in matching):
                errors.append(f"stimulus {n}: EVIDENCE_SELECTION_MISMATCH: selected box evidence differs from the evidence declared by its candidate")

        eid = decl.get("evidence_id") if isinstance(decl, dict) else None
        span = decl.get("evidence_span") if isinstance(decl, dict) else None
        judgements = []
        if isinstance(w, dict):
            for key in ("evidence_judgement", "evidence_judgment"):
                if key in w:
                    judgements.append(w[key])
        judgements.extend(_collect_judgements(sel, n))
        judgements.extend(_collect_judgements(lock, n))
        if isinstance(lock, dict):
            for key in ("stimuli", "locked_stimuli", "boxes"):
                if isinstance(lock.get(key), list):
                    for li in lock[key]:
                        if isinstance(li, dict) and _box_id(li) == n:
                            for jk in ("evidence_judgement", "evidence_judgment"):
                                if jk in li:
                                    judgements.append(li[jk])
        errors.extend(_judgement_errors(n, judgements, eid, span))

    # Request-and-verify pair
    boxes = tuple(pair_boxes or DEFAULT_PAIR_BOXES)
    parts = pair_parts or DEFAULT_PAIR_PARTS
    covered = set()
    texts = []
    for n in boxes:
        item = by_box.get(n, {})
        declared = item.get("evidence_parts") if isinstance(item, dict) else None
        if declared is None:
            declared = _field(n, "evidence_parts", rec.get(n), sh.get(n))
        if isinstance(declared, str):
            declared = [declared]
        if isinstance(declared, list):
            covered.update(str(x).strip().lower() for x in declared)
        texts.append(str(_field(n, "stimulus", rec.get(n), sh.get(n)) or "") + " " + str(_field(n, "observed_event", rec.get(n), sh.get(n)) or ""))
    joined = " ".join(texts).lower()
    missing = []
    for part, words in parts.items():
        if part.lower() in covered or any(str(w).lower() in joined for w in words):
            continue
        missing.append(part)
    if missing:
        errors.append(f"REQUEST_VERIFY_PAIR_MISSING: boxes {' and '.join(str(b) for b in boxes)} together must cover the request-and-verify pair; missing: {', '.join(missing)}")
    # Solo viability of the final box
    n = 7
    solo = _field(n, "solo_viable", rec.get(n), sh.get(n), by_box.get(n))
    why = _field(n, "solo_rationale", rec.get(n), sh.get(n), by_box.get(n))
    text7_present = bool(str(_field(n, "stimulus", rec.get(n), sh.get(n)) or "").strip())
    if text7_present and (solo is not True or not _documented(why)):
        errors.append("stimulus 7: SOLO_NOT_VIABLE: final box must declare solo_viable true and a solo_rationale showing it works for a solo practitioner")
    text7 = str(_field(n, "stimulus", rec.get(n), sh.get(n)) or "")
    for rx in (solo_patterns or DEFAULT_SOLO_ACTOR_PATTERNS):
        m = re.search(rx, text7)
        if m:
            errors.append(f"stimulus 7: SOLO_NOT_VIABLE [backstop]: final box names {m.group(0)!r} as an actor; it must work for a solo practitioner")
            break
    return errors


def _reader_list(item):
    if not isinstance(item, dict):
        return []
    r = item.get("readers")
    if not isinstance(r, list):
        r = item.get("responses")
    return r if isinstance(r, list) else []


def classify_reaction(reader):
    """Return intended_shift, recognition_only, none, or None when undeclared and not inferable."""
    t = reader.get("reaction_type")
    if isinstance(t, str) and t.strip() in REACTION_TYPES:
        return t.strip()
    if t is not None:
        return "invalid"
    words = str(reader.get("reaction_words") or reader.get("quote") or "")
    low = words.lower()
    if reader.get("reacted") is True and any(w.lower() in low for w in RECOGNITION_WORDS):
        return "recognition_only"
    if reader.get("reacted") is False:
        return "none"
    return None


def intended_shift_counts(items, label, errors, lines):
    """Count intended_shift per box. Returns ({(box, reader_id): is_shift}, ok) or (None, False)."""
    out = {}
    if not isinstance(items, list) or len(items) != 7:
        return None
    for item in items:
        if not isinstance(item, dict):
            continue
        n = next((item.get(k) for k in ("id", "box", "stimulus_id") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None)
        if n not in range(1, 8):
            continue
        if item.get("_control_final_box"):
            continue
        counts = {"intended_shift": 0, "recognition_only": 0, "none": 0}
        missing, invalid = [], []
        for reader in _reader_list(item):
            if not isinstance(reader, dict):
                continue
            rid = reader_id_of(reader)
            kind = classify_reaction(reader)
            who = rid or "?"
            if kind is None:
                missing.append(who)
                kind = "none"
            elif kind == "invalid":
                invalid.append(f"{who}={reader.get('reaction_type')!r}")
                kind = "none"
            counts[kind] += 1
            if rid:
                out[(n, rid)] = kind == "intended_shift"
            if kind == "recognition_only" and reader.get("counted_as_shift") is True:
                errors.append(f"stimulus {n}: RECOGNITION_ONLY_NOT_SHIFT: {label} reader {who} is recognition_only but marked as a shift")
        if missing:
            errors.append(f"stimulus {n}: REACTION_TYPE_MISSING: {label} reader(s) {', '.join(missing)} lack reaction_type (intended_shift, recognition_only or none)")
        if invalid:
            errors.append(f"stimulus {n}: {label} invalid reaction_type: {', '.join(invalid)}")
        lines.append(f"stimulus {n}: {label} intended_shift {counts['intended_shift']}/10, recognition_only {counts['recognition_only']}/10 (logged separately)")
        item["_shift_count"] = counts["intended_shift"]
        item["_recognition_count"] = counts["recognition_only"]
    return out


def _box_counts(items, n):
    for item in items or []:
        if isinstance(item, dict) and item.get("id", item.get("box")) == n:
            return item.get("_shift_count", 0), item.get("_recognition_count", 0)
    return 0, 0


def check_intended_shift(record, lines, floor, blind_override=None):
    """v0.2.31. Objective: the score counts readers moved to the box's next state, not recognition."""
    errors = []
    blind = record.get("blind_reaction_pretest") if isinstance(record, dict) else None
    if blind_override is not None:
        blind = blind_override
    if not isinstance(blind, dict):
        return errors
    bitems = blind.get("busy_one_read")
    bmap = intended_shift_counts(bitems, "blind reaction pretest", errors, lines)
    if bmap is not None:
        control_boxes = {x.get("id") for x in bitems if isinstance(x, dict) and x.get("_control_final_box")}
        for n in range(1, 8):
            if n in control_boxes:
                continue
            got, rec_only = _box_counts(bitems, n)
            if got < floor:
                errors.append(f"stimulus {n}: intended_shift {got}/10, needs at least {floor}/10 (locked floor, counted on intended_shift only)")
                if n >= 2 and rec_only and got + rec_only >= floor:
                    errors.append(f"stimulus {n}: RECOGNITION_ONLY_NOT_SHIFT: {rec_only} reader(s) only recognised the box; recognition_only never counts toward the floor for boxes 2 to 7")
    if blind_override is None and isinstance(record, dict):
        mitems = record.get("busy_one_read")
        mmap = intended_shift_counts(mitems, "record", errors, lines)
        if bmap is not None and mmap is not None:
            keys = sorted(set(bmap) & set(mmap))
            if keys:
                same = sum(1 for k in keys if bmap[k] == mmap[k])
                pct = same / len(keys)
                lines.append(f"maker vs blind intended_shift agreement {same}/{len(keys)} ({pct:.0%}) {'PASS' if pct >= AGREEMENT_MIN else 'FAIL'}")
                if pct < AGREEMENT_MIN:
                    errors.append(f"maker vs blind intended_shift agreement {same}/{len(keys)} ({pct:.0%}), needs at least 80%")
    sa = blind.get("standalone_read")
    if sa is None and isinstance(record, dict):
        sa = record.get("standalone_read")
    if isinstance(sa, list):
        for item in sa:
            if not isinstance(item, dict) or item.get("_control_final_box"):
                continue
            n = item.get("id")
            shifted = rec_only = 0
            missing = []
            for reader in _reader_list(item):
                if not isinstance(reader, dict):
                    continue
                kind = classify_reaction(reader)
                if kind is None or kind == "invalid":
                    missing.append(reader_id_of(reader) or "?")
                elif kind == "intended_shift":
                    shifted += 1
                elif kind == "recognition_only":
                    rec_only += 1
            if missing:
                errors.append(f"stimulus {n}: REACTION_TYPE_MISSING: standalone read reader(s) {', '.join(missing)} lack a valid reaction_type")
            if isinstance(n, int):
                lines.append(f"stimulus {n}: standalone intended_shift {shifted}/10, recognition_only {rec_only}/10")
                if shifted < floor:
                    errors.append(f"stimulus {n}: STANDALONE_READ_FAILED: standalone intended_shift {shifted}/10, needs at least {floor}/10")
                    if n >= 2 and rec_only and shifted + rec_only >= floor:
                        errors.append(f"stimulus {n}: RECOGNITION_ONLY_NOT_SHIFT: standalone recognition_only never counts toward the floor for boxes 2 to 7")
    return errors


def documented_paraphrases(n, sources, errors):
    """v0.2.31: a deliberate paraphrase is accepted only with its upstream source recorded."""
    ok = set()
    for src in sources:
        if not isinstance(src, dict) or not isinstance(src.get("deliberate_paraphrase"), list):
            continue
        for i, entry in enumerate(src["deliberate_paraphrase"], 1):
            if not isinstance(entry, dict):
                errors.append(f"stimulus {n}: DELIBERATE_PARAPHRASE_UNDOCUMENTED [backstop]: deliberate_paraphrase entry {i} ({entry!r}) must record term, source_record, lock_version or lock_date, and source_text")
                continue
            term = entry.get("term")
            missing = []
            if not _documented(term):
                missing.append("term")
            if not (_documented(entry.get("source_record")) or _documented(entry.get("source_file")) or _documented(entry.get("source_id"))):
                missing.append("source_record")
            if not (_documented(entry.get("lock_version")) or _documented(entry.get("lock_date")) or _documented(entry.get("version")) or _documented(entry.get("date"))):
                missing.append("lock_version or lock_date")
            st = entry.get("source_text")
            if not _documented(st):
                missing.append("source_text")
            elif _documented(term) and not _contains_term(st, term.strip()) and term.strip() not in st:
                missing.append("source_text citing the term")
            if missing:
                errors.append(f"stimulus {n}: DELIBERATE_PARAPHRASE_UNDOCUMENTED [backstop]: deliberate_paraphrase entry {i} is missing: {', '.join(missing)}")
            else:
                ok.add(term.strip())
    return ok


def check_voc_and_lexicon(record, sheet, voc, lines, key_terms=None, brand_terms=None):
    """Rules 1 & 2 (v0.2.29): sourced VOC >= 30 rows, per-box voc_refs, and customer-language lexicon backstop."""
    errors = []
    rows = voc
    if rows is None:
        if isinstance(record, dict) and record.get("voc") is not None:
            raw = record.get("voc")
            rows = raw.get("statements") if isinstance(raw, dict) else raw
        elif isinstance(sheet, dict) and sheet.get("voc") is not None:
            raw = sheet.get("voc")
            rows = raw.get("statements") if isinstance(raw, dict) else raw
    exempt_brands, listed_brands, brand_errors = resolve_brand_terms(record, sheet, brand_terms)
    errors.extend(brand_errors)
    if not isinstance(rows, list) or not rows:
        errors.append(
            f"VOC_MISSING: sourced voice-of-customer file is missing; collect at least {VOC_MIN_STATEMENTS} sourced statements before drafting"
        )
        return errors
    if len(rows) < VOC_MIN_STATEMENTS:
        errors.append(
            f"VOC_TOO_FEW: voice-of-customer file has {len(rows)} statements, needs at least {VOC_MIN_STATEMENTS}"
        )
    valid_ids = {}
    all_quotes = []
    bad_rows = 0
    for idx, row in enumerate(rows, 1):
        vid = _voc_field(row, ("id", "voc_id", "statement_id"))
        url = _voc_field(row, ("url", "source_url", "link"))
        date = _voc_field(row, ("date", "posted_at", "published_at"))
        quote = _voc_field(row, ("quote", "exact_quote", "text", "statement"))
        closeness = _voc_field(row, ("closeness", "speaker_fit", "target_closeness", "fit"))
        state = _voc_field(row, ("pfm_state", "state", "perception_flow_state", "stage"))
        missing = []
        if not vid:
            missing.append("id")
        if not url or not (url.startswith("http://") or url.startswith("https://")):
            missing.append("url")
        if not date or not DATE_RE.search(date):
            missing.append("date")
        if not quote:
            missing.append("quote")
        if not closeness:
            missing.append("closeness")
        if not state:
            missing.append("pfm_state")
        if missing:
            bad_rows += 1
            if bad_rows <= 5:
                errors.append(f"VOC_ROW_INCOMPLETE: VOC row {idx} ({vid or 'no-id'}) is missing: {', '.join(missing)}")
        else:
            valid_ids[vid] = quote
            all_quotes.append(quote)
    if bad_rows > 5:
        errors.append(f"VOC_ROW_INCOMPLETE: {bad_rows} total VOC rows are missing required fields")
    lines.append(f"VOC statements: {len(rows)} total, {len(valid_ids)} valid")

    # Per-box voc_refs + lexicon backstop
    rec_items = record.get("stimuli") if isinstance(record, dict) and isinstance(record.get("stimuli"), list) else []
    sheet_items = sheet.get("stimuli") if isinstance(sheet, dict) and isinstance(sheet.get("stimuli"), list) else []
    corpus = "\n".join(all_quotes)
    corpus_lower = corpus.lower()

    for n in range(1, 8):
        ritem = next((x for x in rec_items if isinstance(x, dict) and x.get("id") == n), None)
        sitem = sheet_items[n - 1] if len(sheet_items) >= n and isinstance(sheet_items[n - 1], dict) else None
        refs = None
        if ritem and ritem.get("voc_refs") is not None:
            refs = ritem.get("voc_refs")
        elif sitem and sitem.get("voc_refs") is not None:
            refs = sitem.get("voc_refs")
        if not isinstance(refs, list) or not refs or not all(filled(r) for r in refs):
            errors.append(f"stimulus {n}: VOC_REFS_MISSING: box must cite at least one valid voice-of-customer statement ID in voc_refs before scoring")
        else:
            unknown = [str(r).strip() for r in refs if str(r).strip() not in valid_ids]
            if unknown:
                errors.append(f"stimulus {n}: VOC_REF_UNKNOWN: voc_refs cites unknown statement ID(s): {', '.join(unknown)}")

        # Lexicon backstop (Rule 2)
        text = (ritem.get("stimulus") if ritem else None) or (sitem.get("stimulus") if sitem else None)
        paraphrases = documented_paraphrases(n, (ritem, sitem), errors)
        if isinstance(text, str) and text.strip() and all_quotes:
            lex_text = text
            if n == FINAL_CTA_BOX:
                for bt in sorted(exempt_brands, key=len, reverse=True):
                    if bt.isascii():
                        lex_text = re.sub(r"(?<![A-Za-z0-9_-])" + re.escape(bt) + r"(?![A-Za-z0-9_-])", " ", lex_text, flags=re.I)
                    else:
                        lex_text = lex_text.replace(bt, " ")
            terms = _extract_key_terms(lex_text, key_terms)
            missing_terms = []
            for tok in terms:
                if tok in paraphrases or tok.lower() in {p.lower() for p in paraphrases}:
                    continue
                if tok.isascii():
                    if tok.lower() not in corpus_lower:
                        missing_terms.append(tok)
                else:
                    if tok not in corpus:
                        missing_terms.append(tok)
            if n != FINAL_CTA_BOX:
                for bt in listed_brands:
                    in_voc = bt.lower() in corpus_lower if bt.isascii() else bt in corpus
                    if not in_voc and _contains_term(text, bt):
                        # A brand-term exemption never applies outside the final CTA box,
                        # even when that box marks the term as a deliberate paraphrase.
                        shown = bt.lower() if bt.isascii() else bt
                        if shown.lower() not in {x.lower() for x in missing_terms}:
                            missing_terms.append(shown)
            if missing_terms:
                errors.append(
                    f"stimulus {n}: LEXICON_BACKSTOP [backstop]: key term(s) not found in any voice-of-customer statement: {', '.join(missing_terms)}"
                )
    return errors


def load_reaction_panel(rpanel):
    """Rule 3 (v0.2.29): validate 10-reader screened reaction panel locked before drafting."""
    errors = []
    if not isinstance(rpanel, dict):
        return None, ["REACTION_PANEL_MISSING: locked 10-reader screened reaction panel is missing"]
    pid = rpanel.get("panel_id")
    if not filled(pid):
        errors.append("REACTION_PANEL_INVALID: reaction panel needs a non-empty panel_id")
    if not filled(rpanel.get("locked_at")):
        errors.append("REACTION_PANEL_INVALID: reaction panel needs locked_at recorded before drafting")
    readers = rpanel.get("personas") if isinstance(rpanel.get("personas"), list) else rpanel.get("readers")
    if not isinstance(readers, list) or len(readers) != REACTION_PANEL_SIZE:
        errors.append(f"REACTION_PANEL_INVALID: reaction panel needs exactly {REACTION_PANEL_SIZE} screened readers")
        return None, errors
    ids = []
    for idx, r in enumerate(readers, 1):
        rid = reader_id_of(r)
        if not rid:
            errors.append(f"REACTION_PANEL_INVALID: reaction reader {idx} needs a non-empty id")
            continue
        ids.append(rid)
        screened = r.get("screened_has_problem")
        if screened is None:
            screened = r.get("has_problem")
        ev = r.get("problem_evidence") or r.get("ai_stance")
        if screened is not True or not filled(ev):
            errors.append(
                f"REACTION_PANEL_UNSCREENED: reaction reader {rid} must be screened as having the target problem (screened_has_problem true + problem_evidence/ai_stance)"
            )
    if len(set(ids)) != REACTION_PANEL_SIZE:
        errors.append(f"REACTION_PANEL_INVALID: reaction panel needs {REACTION_PANEL_SIZE} distinct reader IDs")
    return {"panel_id": str(pid or "").strip(), "ids": set(ids), "floor": rpanel.get("reaction_floor")}, errors


def check_reaction_panel_lock(record, rpanel, rpanel_bytes, lock, lines):
    """Rule 3 & Rule 5 lock checks: reaction panel SHA-256, exact panel in blind packet, locked reaction floor."""
    errors = []
    rp = rpanel
    if rp is None and isinstance(record, dict):
        rp = record.get("reaction_panel")
    if rp is None and isinstance(record, dict) and isinstance(record.get("blind_reaction_pretest"), dict):
        rp = record["blind_reaction_pretest"].get("reaction_panel")
    rp_info, rp_errs = load_reaction_panel(rp)
    errors.extend(rp_errs)
    errors.extend(check_panel_screening_mechanical(rp))

    # Lock metadata (file + SHA-256 + locked reaction_floor)
    lk = lock if isinstance(lock, dict) else (record.get("reaction_panel_lock") or record.get("lock") if isinstance(record, dict) else None)
    locked_floor = REACTION_MIN
    if isinstance(lk, dict):
        if not filled(lk.get("reaction_panel_file")):
            errors.append("REACTION_PANEL_LOCK_INCOMPLETE: lock must record reaction_panel_file")
        sha = lk.get("reaction_panel_sha256")
        if not isinstance(sha, str) or not SHA256_RE.match(sha.strip()):
            errors.append("REACTION_PANEL_LOCK_INCOMPLETE: lock must record a 64-hex reaction_panel_sha256")
        elif rpanel_bytes is not None:
            actual = hashlib.sha256(rpanel_bytes).hexdigest()
            if actual.lower() != sha.strip().lower():
                errors.append(f"REACTION_PANEL_SHA256_MISMATCH: reaction panel SHA-256 {actual} does not match lock {sha.strip()}")
        if lk.get("reaction_floor") is not None:
            lf = lk.get("reaction_floor")
            if isinstance(lf, (int, float)) and not isinstance(lf, bool):
                locked_floor = int(round(lf * 10)) if 0 < lf <= 1 else int(lf)
    elif rp_info is not None:
        errors.append("REACTION_PANEL_LOCK_INCOMPLETE: record reaction_panel_lock (reaction_panel_file, reaction_panel_sha256, reaction_floor) before drafting")

    if rp_info is not None and rp_info.get("floor") is not None:
        rf = rp_info["floor"]
        rf_n = int(round(rf * 10)) if isinstance(rf, float) and 0 < rf <= 1 else int(rf)
        if rf_n != locked_floor:
            errors.append(f"REACTION_FLOOR_DRIFT: reaction panel floor {rf_n}/10 differs from locked floor {locked_floor}/10")

    # Check declared floors on record and blind_reaction_pretest against locked floor (Rule 5)
    for label, obj in (
        ("record", record if isinstance(record, dict) else {}),
        ("blind reaction pretest", record.get("blind_reaction_pretest") if isinstance(record, dict) and isinstance(record.get("blind_reaction_pretest"), dict) else {}),
    ):
        dec = obj.get("reaction_floor")
        if dec is not None and isinstance(dec, (int, float)) and not isinstance(dec, bool):
            dec_n = int(round(dec * 10)) if 0 < dec <= 1 else int(dec)
            if dec_n != locked_floor:
                errors.append(f"REACTION_FLOOR_DRIFT: {label} reaction_floor {dec_n}/10 differs from locked floor {locked_floor}/10")

    # Verify blind packet contains the exact locked reaction panel (Rule 3)
    blind = record.get("blind_reaction_pretest") if isinstance(record, dict) else None
    if isinstance(blind, dict) and rp_info is not None:
        brp = blind.get("reaction_panel")
        if isinstance(brp, dict):
            brp_info, brp_errs = load_reaction_panel(brp)
            if brp_errs:
                errors.extend("blind packet: " + e for e in brp_errs)
            elif brp_info["panel_id"] != rp_info["panel_id"] or brp_info["ids"] != rp_info["ids"]:
                errors.append(
                    f"BLIND_PANEL_MISMATCH: blind packet reaction_panel ({brp_info['panel_id']}, {sorted(brp_info['ids'])}) does not match locked reaction panel ({rp_info['panel_id']}, {sorted(rp_info['ids'])})"
                )
        else:
            errors.append("BLIND_PANEL_MISSING: blind_reaction_pretest must embed the exact locked reaction_panel")

        # Verify both maker busy_one_read and blind busy_one_read use the exact locked panel ID set
        for label, items in (("record", record.get("busy_one_read")), ("blind reaction pretest", blind.get("busy_one_read"))):
            if isinstance(items, list):
                for item in items:
                    if isinstance(item, dict) and item.get("id") in range(1, 8) and isinstance(item.get("readers"), list):
                        got_ids = {reader_id_of(r) for r in item["readers"] if reader_id_of(r)}
                        if got_ids != rp_info["ids"]:
                            errors.append(
                                f"stimulus {item['id']}: REACTION_PANEL_ID_MISMATCH: {label} reader IDs {sorted(got_ids)} do not match locked reaction panel {sorted(rp_info['ids'])}"
                            )
    return rp_info, locked_floor, errors


def check_non_reactor_audit(record, prior_record, lines):
    """Rule 4 (v0.2.29): any reader with 0 reactions across all 7 boxes in two builds routes to panel review."""
    prior = prior_record
    if prior is None and isinstance(record, dict):
        prior = record.get("prior_build_reaction")
    if prior is None:
        return []
    def totals(src):
        items = None
        if isinstance(src, dict):
            if isinstance(src.get("blind_reaction_pretest"), dict) and isinstance(src["blind_reaction_pretest"].get("busy_one_read"), list):
                items = src["blind_reaction_pretest"]["busy_one_read"]
            elif isinstance(src.get("busy_one_read"), list):
                items = src["busy_one_read"]
        elif isinstance(src, list):
            items = src
        if not isinstance(items, list):
            return {}
        counts = {}
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("readers"), list):
                continue
            if item.get("_control_final_box"):
                continue
            for r in item["readers"]:
                rid = reader_id_of(r)
                if not rid:
                    continue
                counts.setdefault(rid, 0)
                level = r.get("reaction_level")
                if r.get("reacted") is True and (level is None or level in REACTED_LEVELS):
                    counts[rid] += 1
        return counts

    cur_counts = totals(record)
    prev_counts = totals(prior)
    common = sorted(set(cur_counts) & set(prev_counts))
    zero_both = [rid for rid in common if cur_counts[rid] == 0 and prev_counts[rid] == 0]
    if zero_both:
        lines.append(f"PANEL_REVIEW_REQUIRED: reader(s) reacted to 0 boxes across two builds: {', '.join(zero_both)}")
    return zero_both


def check_standalone_read(record, rp_info, locked_floor, lines):
    """Rule 6 (v0.2.29): each box must be understood and recognised when shown alone, without earlier boxes."""
    errors = []
    sa = None
    if isinstance(record, dict):
        brp = record.get("blind_reaction_pretest")
        if isinstance(brp, dict) and brp.get("standalone_read") is not None:
            sa = brp.get("standalone_read")
        else:
            sa = record.get("standalone_read")
    if not isinstance(sa, list) or len(sa) != 7:
        return ["STANDALONE_READ_MISSING: per-box standalone_read for stimuli 1 to 7 (shown alone, without earlier boxes) is missing"]
    seen = set()
    for item in sa:
        item_id = next((item.get(k) for k in ("id", "box", "stimulus_id", "stimulus") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None) if isinstance(item, dict) else None
        if not isinstance(item, dict) or item_id not in range(1, 8):
            errors.append("STANDALONE_READ_INVALID: standalone_read item without id 1 to 7")
            continue
        n = item_id
        seen.add(n)
        if item.get("shown_alone") is not True:
            errors.append(f"stimulus {n}: STANDALONE_READ_INVALID: standalone_read must record shown_alone true")
        readers = item.get("readers")
        if not isinstance(readers, list) or len(readers) != REACTION_PANEL_SIZE:
            errors.append(f"stimulus {n}: STANDALONE_READ_INVALID: standalone_read needs {REACTION_PANEL_SIZE} readers")
            continue
        ids = []
        understood = 0
        reacted = 0
        for r in readers:
            rid = reader_id_of(r)
            quote = r.get("quote") or r.get("reaction_words") if isinstance(r, dict) else None
            if not isinstance(r, dict) or not rid or not isinstance(r.get("understood"), bool) or not isinstance(r.get("reacted"), bool) or not filled(quote):
                errors.append(f"stimulus {n}: STANDALONE_READ_INVALID: each standalone reader needs persona/reader_id, understood bool, reacted bool, and a quote")
                continue
            ids.append(rid)
            if r["understood"] is True:
                understood += 1
            level = r.get("reaction_level")
            if r["reacted"] is True and (level is None or level in REACTED_LEVELS):
                reacted += 1
        if rp_info is not None and set(ids) != rp_info["ids"]:
            errors.append(f"stimulus {n}: STANDALONE_READ_PANEL_MISMATCH: standalone_read reader IDs {sorted(set(ids))} do not match locked reaction panel")
        if understood < BUSY_READ_MIN:
            errors.append(f"stimulus {n}: STANDALONE_READ_FAILED: standalone understood {understood}/10, needs at least {BUSY_READ_MIN}/10")
        if reacted < locked_floor:
            errors.append(f"stimulus {n}: STANDALONE_READ_FAILED: standalone reacted {reacted}/10, needs at least {locked_floor}/10")
        else:
            lines.append(f"stimulus {n}: standalone read understood {understood}/10, reacted {reacted}/10 PASS")
    if seen != set(range(1, 8)):
        errors.append("STANDALONE_READ_MISSING: standalone_read must cover stimuli 1 to 7")
    return errors



def load_transitions_file(path):
    """Parse transitions from JSON or Markdown (transitions.md).

    Markdown may contain a fenced json block holding {"transitions": [...]} or a list,
    numbered lines "1. from -> to", or table rows "| 1 | from | to |".
    """
    p = Path(path)
    txt = p.read_text(encoding="utf-8")

    def from_json(data, where):
        val = data.get("transitions") if isinstance(data, dict) else data
        if not isinstance(val, list):
            raise ValueError(f"TRANSITIONS_UNPARSED: {where} must hold a transitions list or a JSON list")
        return val

    out = []
    if p.suffix.lower() == ".json":
        try:
            data = json.loads(txt)
        except ValueError as e:
            raise ValueError(f"TRANSITIONS_UNPARSED: {p.name} is not valid JSON: {e}")
        out = from_json(data, p.name)
    else:
        fence = re.compile(r"(?ms)^[ \t]*([`]{3,}|~{3,})[ \t]*json[ \t]*\r?\n(.*?)^[ \t]*\1[ \t]*$")
        blocks = list(fence.finditer(txt))
        for i, m in enumerate(blocks, 1):
            try:
                data = json.loads(m.group(2))
            except ValueError as e:
                raise ValueError(f"TRANSITIONS_UNPARSED: {p.name} fenced json block {i} is not valid JSON: {e}")
            out.extend(from_json(data, f"{p.name} fenced json block {i}"))
        if not blocks:
            plain = re.sub(r"(?ms)^[ \t]*([`]{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", "", txt)
            # Match lines like "1. from -> to" or "| 1 | from | to |"
            for m in re.finditer(r"(?m)^\s*(?:\|\s*)?(?:box\s*|stimulus\s*)?([1-7])(?:\.|\s*\|)\s*([^|\n]+?)(?:\s*(?:->|→|\|)\s*)([^|\n]+?)(?:\s*\|)?\s*$", plain, re.I):
                out.append({"id": int(m.group(1)), "from": m.group(2).strip(), "to": m.group(3).strip()})
    if not out or any(not isinstance(x, dict) for x in out):
        raise ValueError(f"TRANSITIONS_UNPARSED: {p.name} exists but no usable transitions were parsed; use a fenced json block, numbered lines, or a table")
    return out


def check_candidate_tournament(record, sheet, candidates, selection, lines):
    """Rule 1 (v0.2.30): evidence-led candidate pool per box, blind-selected only."""
    errors = []
    pool_raw = candidates
    if pool_raw is None and isinstance(record, dict):
        pool_raw = record.get("candidates") or record.get("candidate_pool")
    if isinstance(pool_raw, dict):
        pool_list = pool_raw.get("boxes") or pool_raw.get("stimuli") or pool_raw.get("candidates")
    else:
        pool_list = pool_raw
    if not isinstance(pool_list, list) or len(pool_list) != 7:
        errors.append("CANDIDATE_POOL_MISSING: candidates.json with plausible candidates and declared mechanisms for each of boxes 1 to 7 is missing")
        return errors

    by_box = {}
    for item in pool_list:
        if not isinstance(item, dict):
            continue
        bid = next((item.get(k) for k in ("id", "box", "stimulus", "stimulus_id") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None)
        if bid not in range(1, 8):
            continue
        cands = item.get("candidates")
        if not isinstance(cands, list) or not cands:
            errors.append(f"stimulus {bid}: CANDIDATE_POOL_MISSING: empty or missing candidate pool")
            continue
        mechs = set()
        texts = set()
        for ci, c in enumerate(cands, 1):
            if not isinstance(c, dict):
                errors.append(f"stimulus {bid}: CANDIDATE_POOL_MISSING: candidate {ci} must be an object")
                continue
            ctext = c.get("text") or c.get("stimulus")
            mech = c.get("mechanism")
            if not filled(ctext) or not filled(mech):
                errors.append(f"stimulus {bid}: CANDIDATE_POOL_MISSING: candidate {ci} must declare text and mechanism")
                continue
            texts.add(str(ctext).strip())
            mechs.add(str(mech).strip().lower())
            # Maker never scores or selects candidates
            for forbidden in ("maker_score", "maker_rank", "maker_selected", "maker_pick", "maker_reaction"):
                if c.get(forbidden) is not None:
                    errors.append(f"stimulus {bid}: MAKER_SELECTED: candidate {ci} carries forbidden maker field {forbidden}; the maker never scores or selects lines")
        if not mechs:
            errors.append(f"stimulus {bid}: CANDIDATE_POOL_MISSING: no mechanism declared for the box")
        by_box[bid] = texts
    if set(by_box) != set(range(1, 8)):
        errors.append("CANDIDATE_POOL_MISSING: candidate pool must cover boxes 1 to 7")

    # Blind selection record
    sel = selection
    if sel is None and isinstance(record, dict):
        blind = record.get("blind_reaction_pretest") if isinstance(record.get("blind_reaction_pretest"), dict) else {}
        sel = blind.get("candidate_selection") or blind.get("selected_candidates") or record.get("candidate_selection")
    if not isinstance(sel, dict):
        errors.append("MAKER_SELECTED: blind candidate_selection record is missing; a blind panel, not the maker, must choose winning lines")
        return errors
    srole = sel.get("selector_role") or sel.get("pretester_role") or sel.get("role")
    if not filled(srole) or "maker" == str(srole).strip().lower() or not any(w in str(srole).lower() for w in BLIND_ROLE_WORDS):
        errors.append(f"MAKER_SELECTED: candidate selection role {srole!r} is not a blind/non-maker role")
    winners = sel.get("winners") or sel.get("selected") or sel.get("selections")
    if not isinstance(winners, list) or len(winners) != 7:
        errors.append("MAKER_SELECTED: blind candidate_selection must record 7 winning lines (boxes 1 to 7)")
        return errors

    win_by_box = {}
    for w in winners:
        if not isinstance(w, dict):
            continue
        bid = next((w.get(k) for k in ("id", "box", "stimulus", "stimulus_id") if isinstance(w.get(k), int) and not isinstance(w.get(k), bool)), None)
        wtext = w.get("text") or w.get("stimulus") or w.get("selected_text")
        if bid in range(1, 8) and filled(wtext):
            win_by_box[bid] = str(wtext).strip()
            if bid in by_box and win_by_box[bid] not in by_box[bid]:
                errors.append(f"stimulus {bid}: MAKER_SELECTED: selected line is not in the box's candidate pool")
    if set(win_by_box) != set(range(1, 8)):
        errors.append("MAKER_SELECTED: blind candidate_selection must name a winning line for each box 1 to 7")

    # Verify final stimuli in record/sheet match the blind winners
    rec_items = record.get("stimuli") if isinstance(record, dict) and isinstance(record.get("stimuli"), list) else []
    sheet_items = sheet.get("stimuli") if isinstance(sheet, dict) and isinstance(sheet.get("stimuli"), list) else []
    for n in range(1, 8):
        if n not in win_by_box:
            continue
        ritem = next((x for x in rec_items if isinstance(x, dict) and x.get("id") == n), None)
        sitem = sheet_items[n - 1] if len(sheet_items) >= n and isinstance(sheet_items[n - 1], dict) else None
        final_text = (ritem.get("stimulus") if ritem else None) or (sitem.get("stimulus") if sitem else None)
        if filled(final_text) and str(final_text).strip() != win_by_box[n]:
            errors.append(f"stimulus {n}: MAKER_SELECTED: final stimulus does not match the blind panel's selected winner")
    if not errors:
        lines.append("candidate tournament: 7 boxes with declared mechanisms, blind-selected PASS")
    return errors


def check_statement_form_narration(texts, narration_patterns=None):
    """Rule 2 (v0.2.30, backstop): flag past-tense anecdotes, quoted inner monologue, hook questions, before/after claims."""
    errors = []
    pats = DEFAULT_NARRATION_PATTERNS
    if narration_patterns is not None:
        if isinstance(narration_patterns, dict):
            pats = list(narration_patterns.items())
        elif isinstance(narration_patterns, list):
            pats = [(f"custom_{i+1}", pat) for i, pat in enumerate(narration_patterns)]
    for n, text in enumerate(texts, 1):
        if not isinstance(text, str) or not text.strip():
            continue
        t = text.strip()
        for label, rx in pats:
            m = re.search(rx, t)
            if m:
                errors.append(
                    f"stimulus {n}: STIMULUS_NARRATION [backstop]: statement uses narration/question form ({label}: {m.group(0)!r}); stimuli must be present-tense statements that create the shift, not narration"
                )
    return errors


def check_panel_screening_mechanical(rpanel):
    """Rule 3 (v0.2.30, backstop): mechanically check company size, role, AI use, and redo-evidence against screening_criteria."""
    errors = []
    if not isinstance(rpanel, dict):
        return errors
    crit = rpanel.get("screening_criteria")
    if not isinstance(crit, dict):
        return errors
    readers = rpanel.get("personas") if isinstance(rpanel.get("personas"), list) else rpanel.get("readers")
    if not isinstance(readers, list):
        return errors

    # Determine numeric company size range if declared or stated in source/icp
    cmin = crit.get("company_size_min")
    cmax = crit.get("company_size_max")
    crange = crit.get("company_size_range")
    if isinstance(crange, (list, tuple)) and len(crange) == 2:
        cmin, cmax = crange[0], crange[1]
    if cmin is None and cmax is None:
        for k in ("source", "icp"):
            if isinstance(crit.get(k), str):
                rm = EMP_RANGE_RE.search(crit[k])
                if rm:
                    cmin, cmax = int(rm.group(1)), int(rm.group(2))
                    break

    allowed_roles = crit.get("allowed_roles") if isinstance(crit.get("allowed_roles"), list) else None
    excluded_roles = crit.get("excluded_roles") if isinstance(crit.get("excluded_roles"), list) else None
    allowed_ai_use = crit.get("allowed_ai_use") if isinstance(crit.get("allowed_ai_use"), list) else None
    redo_keywords = crit.get("redo_keywords") if isinstance(crit.get("redo_keywords"), list) else None
    req_redo = crit.get("require_redo_evidence", True)

    for r in readers:
        if not isinstance(r, dict):
            continue
        rid = reader_id_of(r) or "unknown"
        # 1. Company size numeric check
        if cmin is not None or cmax is not None:
            size = r.get("company_size")
            if size is None:
                ind = str(r.get("industry") or "")
                em = EMP_COUNT_RE.search(ind)
                if em:
                    size = int(em.group(1) or em.group(2))
            if size is None or isinstance(size, bool) or not isinstance(size, (int, float)):
                if crit.get("company_size_min") is not None or crit.get("company_size_max") is not None or crit.get("company_size_range") is not None:
                    errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} is missing numeric company_size for declared range [{cmin}, {cmax}]")
            else:
                if (cmin is not None and size < cmin) or (cmax is not None and size > cmax):
                    errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} company_size {size} is outside declared range [{cmin}, {cmax}]")

        # 2. Role enumeration check
        role_txt = (str(r.get("role_category") or "") + " " + str(r.get("role") or "")).strip().lower()
        if allowed_roles:
            if not any(str(ar).lower() in role_txt for ar in allowed_roles):
                errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} role {r.get('role')!r} does not match allowed_roles {allowed_roles}")
        if excluded_roles:
            for ex in excluded_roles:
                if str(ex).lower() in role_txt:
                    errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} role {r.get('role')!r} matches excluded role {ex!r}")

        # 3. AI use enumeration check
        if allowed_ai_use:
            ai_txt = (str(r.get("ai_use") or "") + " " + str(r.get("ai_stance") or "")).strip().lower()
            if not any(str(au).lower() in ai_txt for au in allowed_ai_use):
                errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} AI use does not match allowed_ai_use {allowed_ai_use}")

        # 4. Redo evidence check
        redo_txt = str(r.get("redo_evidence") or r.get("problem_evidence") or "").strip()
        if req_redo and not redo_txt:
            errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} is missing redo_evidence/problem_evidence")
        elif redo_keywords and not any(str(kw).lower() in redo_txt.lower() for kw in redo_keywords):
            errors.append(f"PANEL_SCREEN_FAIL [backstop]: reader {rid} redo_evidence does not match required redo_keywords {redo_keywords}")
    return errors


def check_blind_transitions(blind, transitions_ext=None):
    """Rule 4 (v0.2.30): blind packet must include from-to transitions for all 7 boxes."""
    tr = transitions_ext
    if tr is None and isinstance(blind, dict):
        tr = blind.get("transitions")
    if not isinstance(tr, list) or len(tr) != 7:
        return ["BLIND_TRANSITIONS_MISSING: blind packet must include from-to transitions for boxes 1 to 7 (transitions field or --transitions transitions.md)"]
    seen = set()
    errors = []
    for item in tr:
        if not isinstance(item, dict):
            continue
        bid = next((item.get(k) for k in ("id", "box", "stimulus", "stimulus_id") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None)
        if bid not in range(1, 8):
            continue
        seen.add(bid)
        if not filled(item.get("from")) or not filled(item.get("to")):
            errors.append(f"stimulus {bid}: BLIND_TRANSITIONS_MISSING: transition must record non-empty from and to states")
    if seen != set(range(1, 8)):
        errors.append("BLIND_TRANSITIONS_MISSING: blind packet transitions must cover boxes 1 to 7")
    return errors


def check_adjacent_phrase_reuse(texts, jp_min=JP_PHRASE_MIN_CHARS, en_min=EN_PHRASE_MIN_WORDS):
    """Rule 6 (v0.2.30, backstop): flag shared sentences or shared key phrases across boxes."""
    errors = []
    if not texts or len(texts) < 2:
        return errors

    def box_sentences(t):
        return {s.strip() for s in sentences(t) if len(s.strip()) >= 6}

    def box_jp_ngrams(t):
        out = set()
        for chunk in JP_CHUNK_RE.findall(t):
            if len(chunk) >= jp_min:
                for i in range(0, len(chunk) - jp_min + 1):
                    g = chunk[i:i + jp_min]
                    if g not in JP_STOPWORDS:
                        out.add(g)
        return out

    def box_en_ngrams(t):
        words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z0-9'-]*", t)]
        out = set()
        if len(words) >= en_min:
            for i in range(0, len(words) - en_min + 1):
                gram = words[i:i + en_min]
                if any(w not in EN_STOPWORDS for w in gram):
                    out.add(" ".join(gram))
        return out

    sents = [box_sentences(t) if isinstance(t, str) else set() for t in texts]
    jps = [box_jp_ngrams(t) if isinstance(t, str) else set() for t in texts]
    ens = [box_en_ngrams(t) if isinstance(t, str) else set() for t in texts]

    for i in range(len(texts)):
        for j in range(i + 1, len(texts)):
            shared_s = sorted(sents[i] & sents[j])
            if shared_s:
                errors.append(
                    f"ADJACENT_PHRASE_REUSE [backstop]: boxes {i+1} and {j+1} share sentence {shared_s[0]!r}"
                )
                continue
            shared_jp = sorted(jps[i] & jps[j], key=len, reverse=True)
            if shared_jp:
                errors.append(
                    f"ADJACENT_PHRASE_REUSE [backstop]: boxes {i+1} and {j+1} share key phrase {shared_jp[0]!r} (>= {jp_min} JP chars)"
                )
                continue
            shared_en = sorted(ens[i] & ens[j])
            if shared_en:
                errors.append(
                    f"ADJACENT_PHRASE_REUSE [backstop]: boxes {i+1} and {j+1} share key phrase {shared_en[0]!r} (>= {en_min} EN words)"
                )
    return errors


def check_blind_only(data, reaction_panel=None, reaction_panel_bytes=None, lock=None, transitions=None, candidates=None, form_policy=None, claim_patterns=None, company_patterns=None, solo_patterns=None, restate_threshold=None, restate_stopwords=None, restate_jp_ngram=None):
    """Rule 5 (v0.2.30): validate a standalone blind pretest JSON file without requiring the full maker record."""
    errors, lines = [], []
    if not isinstance(data, dict):
        return ["blind file must be a JSON object"], lines
    blind = data.get("blind_reaction_pretest") if isinstance(data.get("blind_reaction_pretest"), dict) else data
    role = blind.get("pretester_role")
    if not filled(role) or not any(w in str(role).lower() for w in BLIND_ROLE_WORDS):
        errors.append("blind reaction pretest: pretester_role must be a blind or non-maker role, recorded as a role")
    att = blind.get("blindness_attestation")
    if not isinstance(att, dict) or att.get("inputs_given") != FINAL_BOXES_ONLY or att.get("maker_intent_seen") is not False or att.get("draft_history_seen") is not False:
        errors.append("blind reaction pretest: blindness_attestation must state inputs_given \"final boxes only\", maker_intent_seen false and draft_history_seen false")

    rp = reaction_panel or blind.get("reaction_panel") or data.get("reaction_panel")
    rp_info, rp_errs = load_reaction_panel(rp)
    errors.extend(rp_errs)
    errors.extend(check_panel_screening_mechanical(rp))

    # Locked floor
    floor = REACTION_MIN
    if isinstance(lock, dict) and isinstance(lock.get("reaction_floor"), (int, float)) and not isinstance(lock.get("reaction_floor"), bool):
        lf = lock["reaction_floor"]
        floor = int(round(lf * 10)) if 0 < lf <= 1 else int(lf)
        sha = lock.get("reaction_panel_sha256")
        if isinstance(sha, str) and SHA256_RE.match(sha.strip()) and reaction_panel_bytes is not None:
            actual = hashlib.sha256(reaction_panel_bytes).hexdigest()
            if actual.lower() != sha.strip().lower():
                errors.append(f"REACTION_PANEL_SHA256_MISMATCH: reaction panel SHA-256 {actual} does not match lock {sha.strip()}")
    dec = blind.get("reaction_floor") if blind.get("reaction_floor") is not None else data.get("reaction_floor")
    if dec is not None and isinstance(dec, (int, float)) and not isinstance(dec, bool):
        dec_n = int(round(dec * 10)) if 0 < dec <= 1 else int(dec)
        if dec_n != floor:
            errors.append(f"REACTION_FLOOR_DRIFT: blind reaction pretest reaction_floor {dec_n}/10 differs from locked floor {floor}/10")

    # Rule 4: transitions in blind packet
    errors.extend(check_blind_transitions(blind, transitions_ext=transitions))

    # Reaction floor + panel ID match on blind busy_one_read
    blind_map = _reaction_map(blind.get("busy_one_read"), "blind reaction pretest", errors)
    if blind_map is not None:
        for n in range(1, 8):
            if any(isinstance(x, dict) and x.get("id") == n and x.get("_control_final_box") for x in blind.get("busy_one_read") or []):
                continue
            got = sum(1 for (b, _), v in blind_map.items() if b == n and v)
            if got < floor:
                errors.append(f"stimulus {n}: blind busy-reader reaction {got}/10, needs at least {floor}/10 (locked 60% screened-panel floor)")
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 FAIL")
            else:
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 PASS")
        if rp_info is not None:
            for item in (blind.get("busy_one_read") or []):
                if isinstance(item, dict) and isinstance(item.get("readers"), list):
                    bid = next((item.get(k) for k in ("id", "box", "stimulus", "stimulus_id") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None)
                    got_ids = {reader_id_of(r) for r in item["readers"] if reader_id_of(r)}
                    if bid in range(1, 8) and got_ids != rp_info["ids"]:
                        errors.append(f"stimulus {bid}: REACTION_PANEL_ID_MISMATCH: blind reader IDs {sorted(got_ids)} do not match locked reaction panel")

    # Rule 5/6: standalone_read inside blind_reaction_pretest OR top-level
    synth = {"blind_reaction_pretest": blind, "standalone_read": data.get("standalone_read")}
    errors.extend(check_standalone_read(synth, rp_info, floor, lines))

    # Optional Rule 1 check when --candidates is supplied
    if candidates is not None:
        errors.extend(check_candidate_tournament({"blind_reaction_pretest": blind}, None, candidates, None, lines))
    # v0.2.31: intended-shift scoring, event form of the blind boxes, required evidence
    errors.extend(check_intended_shift({"blind_reaction_pretest": blind, "standalone_read": data.get("standalone_read")}, lines, floor, blind_override=blind))
    policy, policy_errors = load_form_policy(form_policy if form_policy is not None else data.get("form_policy"))
    errors.extend(policy_errors)
    blind_sheet = {"stimuli": []}
    src_items = blind.get("busy_one_read") if isinstance(blind.get("busy_one_read"), list) else []
    for item in src_items:
        if isinstance(item, dict):
            blind_sheet["stimuli"].append(item)
    synth_record = {"stimuli": blind_sheet["stimuli"], "blind_reaction_pretest": blind}
    if any(isinstance(x, dict) and x.get("stimulus") for x in blind_sheet["stimuli"]):
        texts = []
        for n in range(1, 8):
            it = next((x for x in blind_sheet["stimuli"] if isinstance(x, dict) and x.get("id") == n), {})
            texts.append(it.get("stimulus") or "")
        forms = box_forms(synth_record, None, policy)
        errors.extend(narration_for_forms(texts, forms))
        errors.extend(check_event_forms(synth_record, None, lines, policy=policy, claim_patterns=claim_patterns, company_patterns=company_patterns))
    errors.extend(check_required_evidence(synth_record, None, transitions, lines, solo_patterns=solo_patterns, candidates=candidates, selection=blind.get("candidate_selection") or blind.get("selected_candidates") or data.get("candidate_selection"), lock=lock, blind_only=True, restate_threshold=restate_threshold, restate_stopwords=restate_stopwords, restate_jp_ngram=restate_jp_ngram))
    return errors, lines


# ---------------------------------------------------------------- recorded panel overrides and reader kinds (v0.3.2)

_EVIDENCE_CONTEXT = contextvars.ContextVar("perception_flow_evidence_context", default=None)


@contextlib.contextmanager
def evidence_context(record_path=None, public=None, maker=None):
    """Objective: evidence files are found beside their record, and the manifest decides whether work is public."""
    ctx = {
        "base": Path(record_path).resolve().parent if record_path else Path.cwd(),
        "public": public,
        "maker": maker,
    }
    token = _EVIDENCE_CONTEXT.set(ctx)
    try:
        yield
    finally:
        _EVIDENCE_CONTEXT.reset(token)


def _evidence_ctx():
    return _EVIDENCE_CONTEXT.get() or {"base": Path.cwd(), "public": None, "maker": None}


def _is_score(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and 0 <= v <= 10


def reader_kind_error(record, reader):
    """Objective: internal work can use a declared fresh-context proxy, while public work hears from a human reader."""
    kind = reader.get("reader_kind")
    if kind == "real":
        return None
    if kind != "ai_proxy_fresh_context":
        return "show refused: real_reader_reaction.reader_kind must be real or ai_proxy_fresh_context"
    ctx = _evidence_ctx()
    tier = record.get("risk_tier")
    if ctx["public"] is True or tier == "A" or record.get("public_facing") is True:
        return "AI_PROXY_TIER_A_REFUSED: Tier A public work requires a human reader; reader_kind must be real"
    if tier not in ("B", "C") and ctx["public"] is not False:
        return "AI_PROXY_NOT_INTERNAL: ai_proxy_fresh_context is accepted only for declared internal work (risk_tier B or C)"
    return None


def _evidence_file(entry):
    if not isinstance(entry, dict) or not filled(entry.get("file")):
        return None
    path = Path(entry["file"])
    if not path.is_absolute():
        path = _evidence_ctx()["base"] / path
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return None
    return text if text.strip() else None


def _made_by_maker(record, name):
    if not filled(name):
        return False
    makers = [record.get("maker"), _evidence_ctx()["maker"]]
    return any(filled(m) and m.strip().casefold() == name.strip().casefold() for m in makers)


def apply_panel_override(record, x, sheet_item, count, floor, failure):
    """Return (accepted, errors, line). The original panel responses are never changed."""
    n = x["id"]
    overrides = record.get("panel_overrides")
    if not isinstance(overrides, list):
        return False, [], None
    matches = [o for o in overrides if isinstance(o, dict) and o.get("box") == n]
    if not matches:
        return False, [], None
    exact = [o for o in matches if o.get("floor") == floor]
    if not exact:
        # An override written for the other whole-panel metric does not apply here.
        other_floors = {PANEL_REACH, PANEL_SHIFT} - {floor}
        if all(o.get("floor") in other_floors for o in matches):
            return False, [], None
        exact = matches
    o = exact[0]

    def refuse(why):
        return False, [failure, f"stimulus {n}: PANEL_OVERRIDE_REFUSED: {why}"], None

    if not filled(record.get("maker")):
        return refuse("record.maker is required so the reviewer-is-maker check can run")
    if floor - count > 1:
        return refuse(f"the panel missed by {floor - count} points; only a miss of 1 point or less can be overridden")
    if o.get("original_score") != count or o.get("floor") != floor:
        return refuse(f"original_score and floor must record the panel result {count}/10 against floor {floor}/10")
    if o.get("stimulus") != x.get("stimulus") or (isinstance(sheet_item, dict) and sheet_item.get("stimulus") != o.get("stimulus")):
        return refuse("the stimulus differs from the reviewed version")
    if not filled(o.get("target")) or o.get("target") != x.get("to"):
        return refuse("the target differs from the current target")

    judge = o.get("independent_judgement")
    judge_text = _evidence_file(judge)
    if judge_text is None:
        return refuse("independent_judgement and its evidence file are required")
    if judge.get("reviewer_role") != "non-maker" or not filled(judge.get("reviewer")) or _made_by_maker(record, judge.get("reviewer")):
        return refuse("the independent judgement must come from a named non-maker reviewer")
    score = judge.get("score")
    if not _is_score(score) or score < floor:
        return refuse(f"the independent judgement must score at least {floor}/10")
    if f"{score}/10" not in judge_text:
        return refuse("the independent judgement file does not contain the recorded score")

    reader = o.get("reader_read")
    reader_text = _evidence_file(reader)
    if reader_text is None:
        return refuse("reader_read and its evidence file are required")
    if reader.get("read_by_role") != "non-maker" or _made_by_maker(record, reader.get("reader")):
        return refuse("the reader read must be read by a non-maker")
    problem = reader_kind_error(record, reader)
    if problem:
        return refuse(problem)
    quotes = reader.get("quotes")
    rscore = reader.get("score")
    if isinstance(quotes, list) and quotes and all(filled(q) and q in reader_text for q in quotes):
        pass
    elif quotes is None and _is_score(rscore) and rscore >= floor and f"{rscore}/10" in reader_text:
        pass
    else:
        return refuse("reader_read needs quotes contained in its evidence file, or a passing score contained in that file")
    if not filled(o.get("reason")):
        return refuse("a reason for the override is required")
    line = (
        f"stimulus {n}: OVERRIDDEN panel score {count}/10 (floor {floor}/10); "
        f"independent judgement {score}/10; reader_kind {reader.get('reader_kind')}; reason: {o['reason']}"
    )
    return True, [], line


def check(record, sheet=None, panel=None, voc=None, reaction_panel=None, reaction_panel_bytes=None, lock=None, prior_record=None, key_terms=None, candidates=None, selection=None, transitions=None, narration_patterns=None, jp_phrase_min=JP_PHRASE_MIN_CHARS, en_phrase_min=EN_PHRASE_MIN_WORDS, brand_terms=None, form_policy=None, claim_patterns=None, company_patterns=None, solo_patterns=None, restate_threshold=None, restate_stopwords=None, restate_jp_ngram=None):
    errors, lines = [], []
    if not isinstance(record, dict):
        return ["record must be a JSON object"], lines
    policy, policy_errors = load_form_policy(form_policy if form_policy is not None else (record.get("form_policy") if isinstance(record, dict) else None))
    errors.extend(policy_errors)
    # Rules 1 & 2 (v0.2.29): VOC file >= 30 rows, per-box voc_refs, and customer-language lexicon backstop BEFORE scoring
    errors.extend(check_voc_and_lexicon(record, sheet, voc, lines, key_terms=key_terms, brand_terms=brand_terms))
    # Rules 3 & 5 lock checks: locked 10-reader screened reaction panel + SHA-256 + locked reaction floor
    rp_info, locked_floor, rp_errors = check_reaction_panel_lock(record, reaction_panel, reaction_panel_bytes, lock, lines)
    errors.extend(rp_errors)
    # Rule 4: non-reactor audit across two builds
    non_reactors = check_non_reactor_audit(record, prior_record, lines)
    if non_reactors:
        errors.append(f"PANEL_REVIEW_REQUIRED: reader(s) reacted to 0 boxes across two builds ({', '.join(non_reactors)}); route to panel review, not another rewrite")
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
    for x in sorted(items, key=lambda x: x["id"]):
        told = stimulus_states_answer(x.get("stimulus"), x.get("to"))
        if told:
            errors.append(f"stimulus {x['id']}: STIMULUS_STATES_ANSWER: {told}")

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
                errors.append(f"stimulus {n}: capability-ending backstop: final clause ends with {flag}; write the box as a present-tense statement about the reader's work that the reader can check as true or false")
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
            override_lines = []
            if non_reached < NON_SKEPTIC_REACH:
                errors.append(f"stimulus {n}: non-skeptics reached {non_reached}/{len(nons)}, needs at least {NON_SKEPTIC_REACH}/5")
            for label, count, floor in (
                ("panel reached", panel_reached, PANEL_REACH),
                ("panel reached or softened", panel_shift, PANEL_SHIFT),
            ):
                if count < floor:
                    failure = f"stimulus {n}: {label} {count}/10, needs at least {floor}/10"
                    sheet_item = sheet_items[n - 1] if sheet_items is not None else None
                    accepted, override_errors, override_line = apply_panel_override(record, x, sheet_item, count, floor, failure)
                    if accepted:
                        override_lines.append(override_line)
                    else:
                        errors.extend(override_errors or [failure])
            if sk_shift < SKEPTIC_SHIFT:
                errors.append(f"stimulus {n}: named skeptics reached or softened {sk_shift}/{len(sk)}, needs at least {SKEPTIC_SHIFT}/5")
            lines.append(
                f"stimulus {n}: reached {panel_reached}/10, reached or softened {panel_shift}/10, "
                f"non-skeptics reached {non_reached}/{len(nons)}, skeptics reached or softened {sk_shift}/{len(sk)} "
                + (("OVERRIDDEN" if override_lines else "PASS") if len(errors) == before else "FAIL")
            )
            lines.extend(override_lines)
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
    # v0.2.30 Rule 1: candidate tournament (pool + blind selection)
    errors.extend(check_candidate_tournament(record, sheet, candidates, selection, lines))
    # v0.2.30 Rules 2 & 6: statement-form narration lint + cross-box phrase reuse lint
    stim_texts = []
    rec_items_for_lint = record.get("stimuli") if isinstance(record.get("stimuli"), list) else []
    sheet_items_for_lint = sheet.get("stimuli") if isinstance(sheet, dict) and isinstance(sheet.get("stimuli"), list) else []
    for n in range(1, 8):
        ri = next((x for x in rec_items_for_lint if isinstance(x, dict) and x.get("id") == n), None)
        si = sheet_items_for_lint[n - 1] if len(sheet_items_for_lint) >= n and isinstance(sheet_items_for_lint[n - 1], dict) else None
        stim_texts.append((ri.get("stimulus") if ri else None) or (si.get("stimulus") if si else None) or "")
    forms = box_forms(record, sheet, policy)
    errors.extend(narration_for_forms(stim_texts, forms, narration_patterns=narration_patterns))
    errors.extend(check_statement_declarations(record, sheet, candidates=candidates))
    errors.extend(check_event_forms(record, sheet, lines, policy=policy, claim_patterns=claim_patterns, company_patterns=company_patterns, candidates=candidates))
    errors.extend(check_required_evidence(record, sheet, transitions, lines, solo_patterns=solo_patterns, candidates=candidates, selection=selection, lock=lock, restate_threshold=restate_threshold, restate_stopwords=restate_stopwords, restate_jp_ngram=restate_jp_ngram))
    errors.extend(check_intended_shift(record, lines, locked_floor))
    errors.extend(check_adjacent_phrase_reuse(stim_texts, jp_min=jp_phrase_min, en_min=en_phrase_min))
    errors.extend(check_blind_reaction(record, lines, reaction_floor=locked_floor, transitions=transitions))
    errors.extend(check_standalone_read(record, rp_info, locked_floor, lines))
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
    errors.extend(check_legacy_labels(record, sheet, transitions))
    # v0.3.0 Perception Flow Model v5.0 structural checks when v5.0 is declared or v5 keys are present
    v5_src = {}
    if isinstance(sheet, dict):
        for k in V5_STRUCTURAL_KEYS:
            if k in sheet:
                v5_src[k] = sheet[k]
    if isinstance(record, dict):
        for k in V5_STRUCTURAL_KEYS:
            if k in record:
                v5_src[k] = record[k]
    if v5_src:
        strict_v5 = str(v5_src.get("pfm_version") or "").strip() == "5.0"
        if any(isinstance(d, dict) and d.get("legacy_variant") is True for d in (record, sheet)):
            v5_src["legacy_variant"] = True
        v5_errs, v5_lines = check_v5_structure(v5_src, strict=strict_v5)
        errors.extend(v5_errs)
        lines.extend(v5_lines)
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
    """Return {(box, reader_id): reacted} paired by reader ID (v0.2.29) and validate the definition."""
    out = {}
    if not isinstance(items, list) or len(items) != 7:
        errors.append(f"{label}: busy-reader reaction needs stimuli 1 to 7")
        return None
    seen = set()
    for item in items:
        item_id = item.get("id") if isinstance(item, dict) else None
        if item_id is None and isinstance(item, dict):
            item_id = next((item.get(k) for k in ("box", "stimulus_id", "stimulus") if isinstance(item.get(k), int) and not isinstance(item.get(k), bool)), None)
        if not isinstance(item, dict) or item_id not in range(1, 8):
            errors.append(f"{label}: stimulus without id 1 to 7")
            continue
        n = item_id
        seen.add(n)
        if item.get("_control_final_box"):
            continue
        readers = item.get("readers")
        if not isinstance(readers, list) or len(readers) != 10:
            errors.append(f"stimulus {n}: {label} needs 10 readers")
            continue
        errors.extend(reaction_definition_errors(n, readers, label))
        box_ids = set()
        for reader in readers:
            rid = reader_id_of(reader)
            if not rid:
                errors.append(f"stimulus {n}: {label} reader is missing reader_id/persona ID")
                continue
            box_ids.add(rid)
            if isinstance(reader, dict) and isinstance(reader.get("reacted"), bool):
                level = reader.get("reaction_level")
                reacted = reader["reacted"] and level in REACTED_LEVELS
                out[(n, rid)] = reacted
        if len(box_ids) != 10:
            errors.append(f"stimulus {n}: {label} needs 10 distinct reader IDs")
    if seen != set(range(1, 8)):
        errors.append(f"{label}: must cover stimuli 1 to 7")
    return out


def check_blind_reaction(record, lines, reaction_floor=None, transitions=None):
    errors = []
    floor = REACTION_MIN if reaction_floor is None else reaction_floor
    blind = record.get("blind_reaction_pretest")
    if not isinstance(blind, dict):
        return ["blind reaction pretest is missing: a maker-only reaction is advisory and cannot pass the gate; record blind_reaction_pretest from a separate blind pretester"]
    role = blind.get("pretester_role")
    if not filled(role) or not any(w in role.lower() for w in BLIND_ROLE_WORDS):
        errors.append("blind reaction pretest: pretester_role must be a blind or non-maker role, recorded as a role")
    att = blind.get("blindness_attestation")
    if not isinstance(att, dict) or att.get("inputs_given") != FINAL_BOXES_ONLY or att.get("maker_intent_seen") is not False or att.get("draft_history_seen") is not False:
        errors.append("blind reaction pretest: blindness_attestation must state inputs_given \"final boxes only\", maker_intent_seen false and draft_history_seen false")
    errors.extend(check_blind_transitions(blind, transitions_ext=transitions))
    blind_map = _reaction_map(blind.get("busy_one_read"), "blind reaction pretest", errors)
    if blind_map is not None:
        for n in range(1, 8):
            if any(isinstance(x, dict) and x.get("id") == n and x.get("_control_final_box") for x in blind.get("busy_one_read") or []):
                continue
            got = sum(1 for (b, _), v in blind_map.items() if b == n and v)
            if got < floor:
                errors.append(f"stimulus {n}: blind busy-reader reaction {got}/10, needs at least {floor}/10 (locked 60% screened-panel floor)")
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 FAIL")
            else:
                lines.append(f"stimulus {n}: blind busy-reader reaction {got}/10 PASS")
    maker_errors = []
    maker_map = _reaction_map(record.get("busy_one_read"), "record", maker_errors)
    if blind_map is None or maker_map is None:
        errors.append("maker vs blind reaction agreement cannot be computed")
        return errors
    blind_ids = {rid for (_, rid) in blind_map}
    maker_ids = {rid for (_, rid) in maker_map}
    if blind_ids != maker_ids:
        errors.append(
            f"READER_ID_MISMATCH: maker reaction reader IDs {sorted(maker_ids)} do not match blind reaction reader IDs {sorted(blind_ids)}; both must score the same locked reaction panel"
        )
        return errors
    keys = sorted(set(blind_map) & set(maker_map))
    excluded = {x.get("id") for seq in (blind.get("busy_one_read"), record.get("busy_one_read")) if isinstance(seq, list)
                for x in seq if isinstance(x, dict) and x.get("_control_final_box")}
    expected_slots = 70 - 10 * len(excluded)
    if len(keys) != expected_slots:
        errors.append(f"maker vs blind reaction agreement cannot be computed for all {expected_slots} reader-box slots, found {len(keys)}")
        return errors
    if not keys:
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
    kind_error = reader_kind_error(record, real)
    if kind_error:
        errors.append(kind_error)
    if real.get("read_by_role") != "non-maker":
        errors.append("show refused: the real-reader reaction must be read by a non-maker")
    quotes = real.get("quotes")
    if not isinstance(quotes, list) or not quotes or not all(filled(q) for q in quotes):
        errors.append("show refused: real_reader_reaction needs the real reader's quotes")
    return errors

def check_pair(maker, nonmaker, sheet=None, panel=None, **kwargs):
    errors, lines = [], []
    for label, rec in (("maker", maker), ("non-maker", nonmaker)):
        e, l = check(rec, sheet, panel, **kwargs)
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


# ---------------------------------------------------------------------------
# v0.2.32 control items
# Objective: a known past item calibrates the panel without becoming a candidate.
# ---------------------------------------------------------------------------
CONTROL_ITEM_LISTS = ("stimuli", "busy_one_read", "standalone_read", "adjacent_distinctness")
CONTROL_RESPONSE_LISTS = ("readers", "responses", "reactions", "blind_reactions")
CONTROL_DEDICATED_LISTS = ("controls", "control_items")
SELECTION_KEYS = (
    "candidate_selection", "selected_candidates", "winners", "winner", "selected",
    "selected_candidate", "selected_id", "selected_text", "selections", "selection",
    "locked_stimuli", "locked_candidates", "locked_items",
)


def normalise_control_text(value):
    """Shared comparison key for checker and renderer.

    Objective: a control can't win under any punctuation, spacing, case, symbol or invisible-character edit.
    """
    if not isinstance(value, str):
        return ""
    s = unicodedata.normalize("NFKC", value).casefold()
    out = []
    for ch in s:
        cat = unicodedata.category(ch)
        if cat[0] in ("P", "Z", "S") or cat == "Cf" or ch.isspace():
            continue
        out.append(ch)
    return "".join(out)


REFERENCE_KEYS = ("candidate_id", "selected_id", "selected_candidate_id", "winner_id",
                  "chosen_candidate_id", "locked_candidate_id")
DERIVED_KEYS = ("derived_from", "derived_from_id", "source_control_id", "copied_from", "control_ref")


def _ref_key(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return str(v)
    if isinstance(v, str):
        return v.strip()
    return None


def _control_texts(item):
    if not isinstance(item, dict):
        return []
    return [item[k] for k in ("text", "stimulus", "selected_text")
            if isinstance(item.get(k), str) and item[k].strip()]


def _is_control(x):
    return isinstance(x, dict) and x.get("control") is True


def _containers(label, obj):
    out = []
    if isinstance(obj, dict):
        out.append((label, obj))
        b = obj.get("blind_reaction_pretest")
        if isinstance(b, dict):
            out.append((label + " blind reaction pretest" if label != "blind" else "blind reaction pretest", b))
    return out


def _control_ids(c):
    ids = []
    for k in ("control_id", "candidate_id", "id"):
        v = c.get(k)
        if isinstance(v, str) and v.strip():
            ids.append(v.strip())
    return ids


def _reaction_refers_control(r, ids):
    if not isinstance(r, dict):
        return False
    if r.get("control") is True:
        return True
    for k in ("control_id", "candidate_id", "control_ref"):
        v = r.get(k)
        if isinstance(v, str) and v.strip() in ids:
            return True
    return False


def _list_box(x, i=None):
    if not isinstance(x, dict):
        return None
    v = x.get("id")
    if isinstance(v, int) and not isinstance(v, bool):
        return v
    for k in ("box", "stimulus_id"):
        v = x.get(k)
        if isinstance(v, int) and not isinstance(v, bool):
            return v
    return None


def _pool_list(pool):
    if isinstance(pool, dict):
        return pool.get("boxes") or pool.get("stimuli") or pool.get("candidates")
    return pool


def _calibration_lines(entries):
    if not entries:
        return []
    lines = ["panel calibration: control items only; excluded from box floors and agreement"]
    seen = set()
    for label, cid, readers in entries:
        counts = {"intended_shift": 0, "recognition_only": 0, "none": 0}
        total = 0
        for r in readers:
            if not isinstance(r, dict):
                continue
            total += 1
            kind = classify_reaction(r)
            counts[kind if kind in counts else "none"] += 1
        line = (f"panel calibration: {cid} ({label}): readers {total}, "
                f"intended_shift {counts['intended_shift']}, recognition_only {counts['recognition_only']}, "
                f"none {counts['none']}")
        if line not in seen:
            seen.add(line)
            lines.append(line)
    return lines


def _looks_like_control_flag(key):
    k = unicodedata.normalize("NFKC", str(key))
    k = "".join(ch for ch in k if unicodedata.category(ch) != "Cf")
    folded = k.casefold()
    compact = "".join(ch for ch in folded if ch.isalnum())
    if any(t in compact for t in ("control", "ctrl", "contrl", "kontol", "kontrol", "calibrat", "対照", "コントロール", "校正")):
        return True
    return bool(re.search(r"(^|[^a-z])ctl", folded) or re.fullmatch(r"(is|as|use|has)?ctl(item|flag)?", compact))


def control_flag_errors(data):
    """Reject every control declaration outside the documented schema.

    Objective: a control item can never be laundered through a misspelt flag key or a non-boolean flag.
    Shared by the checker and the renderer.
    """
    errors = []

    def add(where):
        msg = (f"CONTROL_FLAG_INVALID: {where}; declare a control only with the key control "
               f"and the boolean value true or false")
        if msg not in errors:
            errors.append(msg)

    def walk(v, where):
        if isinstance(v, list):
            for i, child in enumerate(v):
                walk(child, f"{where}[{i}]")
        elif isinstance(v, dict):
            for key, child in v.items():
                here = f"{where}.{key}"
                if key == "control":
                    if not isinstance(child, bool):
                        add(f"{here} has a non-boolean value {child!r}")
                elif key in CONTROL_DEDICATED_LISTS:
                    if not isinstance(child, list):
                        add(f"{here} must be a list of items marked control: true")
                    else:
                        for i, item in enumerate(child):
                            if not (isinstance(item, dict) and item.get("control") is True):
                                add(f"{here}[{i}] is not an item marked control: true")
                elif key in ("control_id", "control_ref", "source_control_id"):
                    pass  # Existing references to a control item, not flag declarations.
                elif key == "_control_final_box" and _CONTROL_CONTEXT.get():
                    pass  # Internal marker written by the outer check for nested checks.
                elif _looks_like_control_flag(key):
                    add(f"{here} is not an accepted control key")
                walk(child, here)

    for name, value in data.items():
        walk(value, name)
    return errors


def duplicate_candidate_id_errors(data):
    """Reject duplicate candidate ids, so every selected id resolves to one candidate."""
    own = []
    for source in [data] + list(_CONTROL_CONTEXT.get()):
        if source.get("candidates") is not None:
            own.append(source["candidates"])
        for key in ("record", "sheet", "blind_data"):
            for _, c in _containers(key, source.get(key)):
                for pk in ("candidates", "candidate_pool"):
                    if c.get(pk) is not None:
                        own.append(c[pk])

    errors = []
    seen = {}
    checked = []
    for pool in own:
        # The same pool may be supplied both as a file and inside the record.
        if any(pool == prev for prev in checked):
            continue
        checked.append(pool)
        pool_no = len(checked)
        pl = _pool_list(pool)
        entries = []
        if isinstance(pl, list):
            for bi, box in enumerate(pl, 1):
                if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                    entries.extend((f"box {bi}", c) for c in box["candidates"])
        if isinstance(pool, dict):
            for dk in CONTROL_DEDICATED_LISTS:
                if isinstance(pool.get(dk), list):
                    entries.extend((dk, c) for c in pool[dk])
        for where, c in entries:
            if not isinstance(c, dict):
                continue
            keys = []
            for field in ("id", "candidate_id"):
                k = _ref_key(c.get(field))
                if k and k not in keys:
                    keys.append(k)
            for k in keys:
                first = seen.get(k)
                if first is None:
                    seen[k] = (pool_no, where, c)
                    continue
                if first[0] != pool_no and first[2] == c:
                    continue
                msg = (f"CANDIDATE_ID_DUPLICATE: candidate id {k!r} appears more than once "
                       f"in the candidate pool ({first[1]} and {where}); every candidate id must be unique")
                if msg not in errors:
                    errors.append(msg)
    return errors


def prepare_controls(data):
    """Separate control items from active items.

    data maps argument names to JSON values. Returns cleaned copies, errors, calibration lines,
    and the set of final boxes that themselves hold a control.
    """
    pools = []
    if data.get("candidates") is not None:
        pools.append(("candidates", data["candidates"]))
    conts = []
    for key in ("record", "sheet", "blind_data"):
        if data.get(key) is not None:
            conts.extend(_containers(key, data[key]))
    for label, c in list(conts):
        for pk in ("candidates", "candidate_pool"):
            if c.get(pk) is not None:
                pools.append((label + " candidates", c[pk]))

    # Nested checks receive only part of the outer check's inputs.
    for outer in _CONTROL_CONTEXT.get():
        inherited = []
        if outer.get("candidates") is not None:
            inherited.append(outer["candidates"])
        for key in ("record", "sheet", "blind_data"):
            for _, c in _containers(key, outer.get(key)):
                for pk in ("candidates", "candidate_pool"):
                    if c.get(pk) is not None:
                        inherited.append(c[pk])
                extra = []
                for dk in CONTROL_DEDICATED_LISTS + CONTROL_ITEM_LISTS:
                    if isinstance(c.get(dk), list):
                        extra.extend(x for x in c[dk] if _is_control(x))
                if extra:
                    inherited.append({"controls": extra})
        for pool in inherited:
            if not any(pool is existing for _, existing in pools):
                pools.append(("candidates", pool))

    controls = []

    def add(c, label, blind=False):
        if isinstance(c, dict) and not any(c is x[0] for x in controls):
            controls.append((c, label, blind))

    for label, pool in pools:
        pl = _pool_list(pool)
        if isinstance(pl, list):
            for box in pl:
                if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                    for c in box["candidates"]:
                        if _is_control(c):
                            add(c, label)
        if isinstance(pool, dict):
            for dk in CONTROL_DEDICATED_LISTS:
                for c in pool.get(dk) or []:
                    if _is_control(c):
                        add(c, label)

    for label, c in conts:
        blind = "blind" in label
        for dk in CONTROL_DEDICATED_LISTS:
            if isinstance(c.get(dk), list):
                for x in c[dk]:
                    if _is_control(x):
                        add(x, label, blind)
        for lk in CONTROL_ITEM_LISTS:
            if isinstance(c.get(lk), list):
                for x in c[lk]:
                    if _is_control(x):
                        add(x, label + " " + lk, blind)

    ids = set()
    texts = set()
    control_text_names = {}
    for i, (c, _, _) in enumerate(controls, 1):
        ids.update(_control_ids(c))
        got = _control_ids(c)
        for tx in _control_texts(c):
            norm = normalise_control_text(tx)
            if norm:
                texts.add(norm)
                control_text_names.setdefault(norm, got[0] if got else f"control {i}")

    # Index every candidate, including controls, by the id used to select it.
    pool_candidates = []
    for _, pool in pools:
        pl = _pool_list(pool)
        if isinstance(pl, list):
            for box in pl:
                if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                    pool_candidates.extend(c for c in box["candidates"] if isinstance(c, dict))
        if isinstance(pool, dict):
            for dk in CONTROL_DEDICATED_LISTS:
                if isinstance(pool.get(dk), list):
                    pool_candidates.extend(c for c in pool[dk] if isinstance(c, dict))

    index = {}

    def index_item(c, control=False):
        keys = ("id", "candidate_id", "control_id") if control else ("id", "candidate_id")
        for key in keys:
            k = _ref_key(c.get(key))
            if k:
                bucket = index.setdefault(k, [])
                if not any(c is old for old in bucket):
                    bucket.append(c)

    for c in pool_candidates:
        index_item(c, _is_control(c))
    for c, _, _ in controls:
        index_item(c, True)

    def text_control(v):
        norm = normalise_control_text(v)
        return control_text_names.get(norm) if norm else None

    alias_ids = set()

    def direct_control(c):
        if not isinstance(c, dict):
            return None
        if _is_control(c):
            got = _control_ids(c)
            return got[0] if got else "control"
        for tx in _control_texts(c):
            hit = text_control(tx)
            if hit:
                return hit
        for k in DERIVED_KEYS:
            v = _ref_key(c.get(k))
            if v and (v in ids or v in alias_ids):
                return v
        return None

    changed = bool(controls)
    while changed:
        changed = False
        for c in pool_candidates:
            if _is_control(c):
                continue
            if direct_control(c):
                k = _ref_key(c.get("id") if c.get("id") is not None else c.get("candidate_id"))
                if k and k not in ids and k not in alias_ids:
                    alias_ids.add(k)
                    changed = True
    ids.update(alias_ids)

    def resolves(v):
        k = _ref_key(v)
        return index.get(k, []) if k else []

    resolution_errors = []

    def resolve_check(v, where, key):
        """Resolve selected candidate references. Returns a matched control name or None."""
        hit = None
        for one in (v if isinstance(v, list) else [v]):
            k = _ref_key(one)
            found = resolves(one)
            if k and k in ids:
                hit = hit or k
            for c in found:
                dc = direct_control(c)
                if dc:
                    hit = hit or dc
            usable = [c for c in found if any(normalise_control_text(t) for t in _control_texts(c))]
            if not usable:
                msg = (f"CANDIDATE_ID_UNRESOLVED: {where} {key} {one!r} does not resolve to a candidate text "
                       f"in the candidate pool")
                if msg not in resolution_errors:
                    resolution_errors.append(msg)
        return hit

    def final_refs(x, where, final=False):
        hit = None
        for k in REFERENCE_KEYS + ("candidate_ids", "selected_ids"):
            if k in x and x[k] is not None:
                h = resolve_check(x[k], where, k)
                hit = hit or h
        if x.get("control_id") is not None:
            h = resolve_check(x["control_id"], where, "control_id")
            hit = hit or h
        # Integer ids name boxes. A string id in a selection or lock can name a candidate.
        if not final and isinstance(x.get("id"), str):
            sid = x["id"].strip()
            if sid in index or sid in ids or not _control_texts(x):
                h = resolve_check(sid, where, "id")
                hit = hit or h
        return hit

    # Individual reactions that mark themselves as control reactions.
    nested = False
    for label, c in conts:
        for lk in CONTROL_ITEM_LISTS:
            for x in c.get(lk) or [] if isinstance(c.get(lk), list) else []:
                if isinstance(x, dict):
                    for rk in CONTROL_RESPONSE_LISTS:
                        if isinstance(x.get(rk), list) and any(_reaction_refers_control(r, ids) for r in x[rk]):
                            nested = True

    lock = data.get("lock")
    lock_controls = []

    def scan_lock_controls(v):
        if isinstance(v, dict):
            if _is_control(v):
                lock_controls.append(v)
            for child in v.values():
                scan_lock_controls(child)
        elif isinstance(v, list):
            for child in v:
                scan_lock_controls(child)

    scan_lock_controls(lock)
    reference_hits = []

    def inspect_references(v, where, container=False):
        if isinstance(v, list):
            for child in v:
                inspect_references(child, where)
        elif isinstance(v, dict):
            hit = final_refs(v, where)
            if not hit and controls:
                hit = direct_control(v)
            if hit:
                reference_hits.append((where, hit))
            for k, child in v.items():
                if k in ("evidence_judgement", "evidence_judgment", "evidence_judgements",
                         "readers", "responses", "reactions", "blind_reactions"):
                    continue
                if isinstance(child, (dict, list)):
                    inspect_references(child, where)
                elif isinstance(child, str) and k in ("winner", "selected", "selected_candidate", "candidate") + SELECTION_KEYS:
                    inspect_references(child, where)
        elif isinstance(v, str):
            k = v.strip()
            if k and (k in index or k in ids):
                hit = resolve_check(k, where, "id")
                if hit:
                    reference_hits.append((where, hit))

    for label, c in conts:
        for k in SELECTION_KEYS:
            if c.get(k) is not None and not isinstance(c.get(k), bool):
                inspect_references(c[k], f"{label} {k}")
        for k in ("lock", "locked"):
            if isinstance(c.get(k), (dict, list)):
                inspect_references(c[k], f"{label} {k}")
    if data.get("selection") is not None:
        inspect_references(data["selection"], "selection")
    if lock is not None:
        inspect_references(lock, "lock")

    final_reference_hits = []
    for label in ("record", "sheet"):
        obj = data.get(label)
        if isinstance(obj, dict) and isinstance(obj.get("stimuli"), list):
            for i, x in enumerate(obj["stimuli"], 1):
                if isinstance(x, dict) and not _is_control(x):
                    n = _list_box(x) or i
                    where = f"{label} stimulus {n}"
                    hit = final_refs(x, where, final=True)
                    if hit:
                        final_reference_hits.append((label, i - 1, n, hit))

    flag_errors = control_flag_errors(data) + duplicate_candidate_id_errors(data)
    if not controls and not nested and not lock_controls:
        return data, flag_errors + resolution_errors, [], set()

    errors = []

    def name_of(c, i=1):
        got = _control_ids(c) if isinstance(c, dict) else []
        return got[0] if got else f"control {i}"

    control_name = {}
    for i, (c, _, _) in enumerate(controls, 1):
        for x in _control_ids(c):
            control_name[x] = x
        tx = _item_text(c)
        if tx:
            control_name[tx.strip()] = name_of(c, i)

    def fail(where, what):
        msg = f"CONTROL_ITEM_SELECTED: {where} refers to control item {what}; a control calibrates the panel and can never be selected or locked"
        if msg not in errors:
            errors.append(msg)

    # Determine which control items occupy one of the seven final boxes.
    final_boxes = set()

    def extra_indices(items, positional=False):
        """Return indices of extra control items, distinct from final boxes holding a control."""
        extra = set()
        if not isinstance(items, list):
            return extra
        for i, x in enumerate(items):
            if not isinstance(x, dict):
                continue
            if not _is_control(x):
                ref = x.get("control_id")
                if isinstance(ref, str) and ref in ids:
                    extra.add(i)
                continue
            n = _list_box(x)
            if n is None and positional:
                # Sheet items may omit ids. Controls are extra unless the sheet has exactly seven items.
                noncontrol = [y for y in items if not _is_control(y)]
                if len(items) > 7:
                    extra.add(i)
                elif len(noncontrol) < len(items):
                    final_boxes.add(i + 1)
                continue
            if n not in range(1, 8):
                extra.add(i)
                continue
            others = [y for j, y in enumerate(items) if j != i and isinstance(y, dict) and not _is_control(y) and _list_box(y) == n]
            if others:
                extra.add(i)
            else:
                final_boxes.add(n)
        return extra

    # A reaction list may contain only a control entry for no active reason.
    removals = []
    for label, c in conts:
        for dk in CONTROL_DEDICATED_LISTS:
            if dk in c:
                removals.append((c, dk))
        for lk in CONTROL_ITEM_LISTS:
            if isinstance(c.get(lk), list):
                positional = label == "sheet" and lk == "stimuli"
                ex = extra_indices(c[lk], positional=positional)
                removals.append((c, lk, ex))

    # Final boxes: collect all boxes whose final record or sheet text is a control.
    def check_final(label, container):
        if not isinstance(container, dict) or not isinstance(container.get("stimuli"), list):
            return
        items = container["stimuli"]
        ex = set()
        for rem in removals:
            if rem[0] is container and rem[1] == "stimuli" and len(rem) == 3:
                ex = rem[2]
        for orig_i, x in enumerate(items):
            if orig_i in ex or not isinstance(x, dict):
                continue
            kept_pos = sum(1 for j in range(orig_i) if j not in ex) + 1
            n = _list_box(x) or kept_pos
            hit = direct_control(x)
            for l, oi, _, h in final_reference_hits:
                if l == label and oi == orig_i:
                    hit = hit or h
            if hit:
                final_boxes.add(n)
                fail(f"{label} stimulus {n}", hit)

    check_final("record", data.get("record"))
    check_final("sheet", data.get("sheet"))

    def scan_selection(v, where, top=False):
        if isinstance(v, str):
            st = v.strip()
            if st in ids:
                fail(where, control_name.get(st, st))
            elif text_control(st):
                fail(where, text_control(st))
        elif isinstance(v, list):
            for child in v:
                scan_selection(child, where)
        elif isinstance(v, dict):
            hit = direct_control(v)
            if hit:
                fail(where, name_of(v) if _is_control(v) else hit)
            for k, child in v.items():
                if k in ("evidence_judgement", "evidence_judgment", "evidence_judgements"):
                    continue
                scan_selection(child, where)

    def find_selections(obj, label):
        if not isinstance(obj, dict):
            return
        for k in SELECTION_KEYS:
            if k in obj and obj[k] is not None and not isinstance(obj[k], bool):
                scan_selection(obj[k], f"{label} {k}")

    for label, c in conts:
        find_selections(c, label)
    if data.get("selection") is not None:
        scan_selection(data["selection"], "selection")

    if lock is not None:
        scan_selection(lock, "lock")
    for label, c in conts:
        for k in ("lock", "locked"):
            if isinstance(c.get(k), (dict, list)):
                scan_selection(c[k], f"{label} {k}")

    for where, hit in reference_hits:
        fail(where, control_name.get(hit, hit))

    status_items = [(c, label) for c, label, _ in controls]
    status_items += [(c, "candidates") for c in pool_candidates
                     if not _is_control(c) and direct_control(c)]
    for c, label in status_items:
        status = str(c.get("status") or "").strip().lower()
        if any(c.get(k) is True for k in ("selected", "winner", "locked", "chosen")) or status in ("selected", "winner", "locked", "chosen"):
            fail(label, name_of(c))

    # Blind calibration reports.
    reports = []
    for i, (c, label, blind) in enumerate(controls, 1):
        cid = name_of(c, i)
        if isinstance(c.get("blind_reactions"), list):
            reports.append(("blind reactions", cid, c["blind_reactions"]))
        if blind:
            for rk in ("readers", "responses", "reactions"):
                if isinstance(c.get(rk), list):
                    reports.append((label.replace("record ", ""), cid, c[rk]))

    # Blind reaction entries may refer to a control by control_id without repeating control: true.
    for label, c in conts:
        if "blind" not in label:
            continue
        for lk in CONTROL_ITEM_LISTS:
            for x in c.get(lk) or [] if isinstance(c.get(lk), list) else []:
                if not isinstance(x, dict):
                    continue
                if not _is_control(x) and isinstance(x.get("control_id"), str) and x.get("control_id") in ids:
                    reports.append((label.replace("record ", ""), x["control_id"], x.get("readers") or x.get("responses") or []))
                    continue
                if _is_control(x):
                    continue
                n = _list_box(x)
                if n in final_boxes:
                    reports.append((label.replace("record ", ""), f"stimulus {n}", x.get("readers") or x.get("responses") or []))
                    continue
                for rk in CONTROL_RESPONSE_LISTS:
                    rs = [r for r in x.get(rk) or [] if _reaction_refers_control(r, ids)] if isinstance(x.get(rk), list) else []
                    groups = {}
                    for r in rs:
                        cid = next((r.get(k) for k in ("control_id", "candidate_id", "control_ref") if isinstance(r.get(k), str)), f"stimulus {n}")
                        groups.setdefault(cid, []).append(r)
                    for cid, group in groups.items():
                        reports.append((label.replace("record ", ""), cid, group))

    # Build a cleaned copy, preserving shared references among the inputs.
    bundle = copy.deepcopy(data)

    # Map original containers to copies by walking parallel structures is unnecessary:
    # apply the same removal plan using recorded paths.
    paths = []

    def record_paths(root, name):
        if not isinstance(root, dict):
            return []
        res = [((name,), root)]
        if isinstance(root.get("blind_reaction_pretest"), dict):
            res.append(((name, "blind_reaction_pretest"), root["blind_reaction_pretest"]))
        return res

    def get(path):
        v = bundle
        for k in path:
            v = v[k]
        return v

    for name in ("record", "sheet", "blind_data"):
        for path, orig in record_paths(data.get(name), name):
            cp = get(path)
            for rem in removals:
                if rem[0] is not orig:
                    continue
                if len(rem) == 2:
                    cp.pop(rem[1], None)
                    continue
                lk, ex = rem[1], rem[2]
                kept = []
                for i, x in enumerate(cp[lk]):
                    if i in ex:
                        continue
                    if isinstance(x, dict):
                        n = _list_box(x)
                        if n is None and name == "sheet" and lk == "stimuli":
                            n = len(kept) + 1
                        for rk in CONTROL_RESPONSE_LISTS:
                            if isinstance(x.get(rk), list):
                                x[rk] = [r for r in x[rk] if not _reaction_refers_control(r, ids)]
                        if n in final_boxes:
                            x["_control_final_box"] = True
                    kept.append(x)
                cp[lk] = kept

    def strip_pool(pool):
        pl = _pool_list(pool)
        if isinstance(pl, list):
            for box in pl:
                if isinstance(box, dict) and isinstance(box.get("candidates"), list):
                    box["candidates"] = [c for c in box["candidates"] if not _is_control(c) and not direct_control(c)]
        if isinstance(pool, dict):
            for dk in CONTROL_DEDICATED_LISTS:
                pool.pop(dk, None)

    if "candidates" in bundle:
        strip_pool(bundle["candidates"])
    for name in ("record", "sheet", "blind_data"):
        v = bundle.get(name)
        if isinstance(v, dict):
            for c in [v] + ([v["blind_reaction_pretest"]] if isinstance(v.get("blind_reaction_pretest"), dict) else []):
                for pk in ("candidates", "candidate_pool"):
                    if c.get(pk) is not None:
                        strip_pool(c[pk])

    # Ensure corresponding final boxes in every collection carry the marker.
    for name in ("record", "sheet", "blind_data"):
        v = bundle.get(name)
        if not isinstance(v, dict):
            continue
        for c in [v] + ([v["blind_reaction_pretest"]] if isinstance(v.get("blind_reaction_pretest"), dict) else []):
            for lk in CONTROL_ITEM_LISTS:
                if isinstance(c.get(lk), list):
                    for i, x in enumerate(c[lk], 1):
                        if isinstance(x, dict):
                            n = _list_box(x)
                            if n is None and name == "sheet" and lk == "stimuli":
                                n = i
                            if n in final_boxes:
                                x["_control_final_box"] = True

    for e in resolution_errors:
        if e not in errors:
            errors.append(e)
    errors = flag_errors + [e for e in errors if e not in flag_errors]
    return bundle, errors, _calibration_lines(reports), final_boxes


_CONTROL_CONTEXT = contextvars.ContextVar("perception_flow_control_context", default=())


def _control_wrapper(fn, first):
    sig = inspect.signature(fn)

    @functools.wraps(fn)
    def wrapped(*args, **kwargs):
        bound = sig.bind(*args, **kwargs)
        bound.apply_defaults()
        a = bound.arguments
        data = {first if first != "data" else "blind_data": a.get(first)}
        keymap = {first if first != "data" else "blind_data": first}
        for k in ("sheet", "candidates", "selection", "lock"):
            if k in a:
                data[k] = a[k]
                keymap[k] = k
        cleaned, cerrors, creport, final_boxes = prepare_controls(data)
        if cleaned is not data:
            for k, arg in keymap.items():
                a[arg] = cleaned[k]
        token = _CONTROL_CONTEXT.set(_CONTROL_CONTEXT.get() + (data,))
        try:
            result = fn(*bound.args, **bound.kwargs)
        finally:
            _CONTROL_CONTEXT.reset(token)
        if cleaned is data:
            if cerrors:
                if isinstance(result, tuple):
                    errors, lines = result
                    return cerrors + [e for e in errors if e not in cerrors], lines
                return cerrors + [e for e in result if e not in cerrors]
            return result

        def keep(msg):
            if not final_boxes or not isinstance(msg, str):
                return True
            m = re.match(r"^stimulus (\d+): ", msg)
            if m and int(m.group(1)) in final_boxes:
                return False
            m = re.match(r"^ADJACENT_PHRASE_REUSE \[backstop\]: boxes (\d+) and (\d+)", msg)
            if m and (int(m.group(1)) in final_boxes or int(m.group(2)) in final_boxes):
                return False
            return True

        if isinstance(result, tuple):
            errors, lines = result
            return cerrors + [e for e in errors if keep(e)], [l for l in lines if keep(l)] + creport
        return cerrors + [e for e in result if keep(e)]

    return wrapped



check = _control_wrapper(check, "record")
check_blind_only = _control_wrapper(check_blind_only, "data")
check_blind_reaction = _control_wrapper(check_blind_reaction, "record")
check_show = _control_wrapper(check_show, "record")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))



# ---------------------------------------------------------------------------
# v0.3.0 Perception Flow Model v5.0 structural checks (book pp. 166-298)
# ---------------------------------------------------------------------------
V5_STATES_JA = ("現状", "課題認知", "興味", "購入", "第一印象", "使用体験", "愛着", "発信")
V5_STATES_EN = (
    "current state",
    "problem recognition",
    "interest",
    "purchase",
    "first impression",
    "usage experience",
    "attachment",
    "advocacy",
)
V5_READ_ALOUD_ORDER = (
    "a", "1", "①",
    "b", "2", "②",
    "c", "3", "③",
    "d", "4", "④",
    "e", "5", "⑤",
    "f", "6", "⑥",
    "g", "7", "⑦",
    "h", "8",
)
V5_KPI_TYPES = ("perception_behavior_shift", "stimulus_quality", "stimulus_volume_reach")
V5_STEP4_CHECKLIST_KEYS = (
    "no_tactic_first",
    "no_crammed_duplicates",
    "no_wishful_story",
    "consumer_evidence_basis",
    "optimal_media_match",
)
V5_ADVOCACY_CRITERIA_KEYS = (
    "known_topic",
    "unknown_worthwhile_story",
    "self_image_consistent",
    "simple_four_beat_arc",
)
V5_PLANE_CHECK_KEYS = (
    "diagnoses_stage_failure",
    "detects_competitor_moves",
    "third_party_or_executive_review",
)
V5_STEP2_ANCHORS_JA = ("現状", "興味", "購入", "愛着")
V5_STEP2_ANCHORS_EN = ("current state", "interest", "purchase", "attachment")
V5_STEP3_BRIDGES_JA = ("使用体験", "発信", "第一印象", "課題認知")
V5_STEP3_BRIDGES_EN = ("usage experience", "advocacy", "first impression", "problem recognition")
V5_STRUCTURAL_KEYS = (
    "pfm_version",
    "v5_states",
    "read_aloud_order",
    "kpis",
    "kpi_types",
    "kpi_objective_rollup",
    "plane_check",
    "step4_checklist",
    "advocacy_criteria",
    "target_exclusion",
    "build_order",
)


def _v5_norm_state(entry):
    if isinstance(entry, dict):
        val = entry.get("name") or entry.get("state") or entry.get("label") or ""
    else:
        val = entry or ""
    return re.sub(r"\s+", " ", str(val)).strip()


def _v5_norm_token(tok):
    return str(tok).strip().rstrip(".").lower()


def _v5_item_passed(val):
    if val is True:
        return True
    if isinstance(val, str) and val.strip():
        return True
    if isinstance(val, dict) and val.get("passed") is True:
        return True
    return False


LEGACY_STATE_LABELS = {"認知": "課題認知", "試用": "第一印象", "満足": "使用体験", "再購入": "愛着"}
LEGACY_STATES_JA = ("現状", "認知", "興味", "購入", "試用", "満足", "再購入", "発信")


def _legacy_state_label(value):
    """Return a superseded label only when the value itself names a state, not when prose mentions the word."""
    if not isinstance(value, str):
        return None
    v = unicodedata.normalize("NFKC", value).strip()
    v = v.strip("【】[]").strip()
    v = re.sub(r"^[1-8](?:[.)]\s*|\s+)", "", v).strip()
    head = re.split(r"\s*/\s*", v, maxsplit=1)[0].strip()
    head = head.strip("【】[]").strip()
    if head in LEGACY_STATE_LABELS:
        return head
    return None


def check_legacy_labels(record, sheet=None, transitions=None):
    """Objective: every normal check uses v5.0 state names unless the record explicitly declares a legacy variant."""
    declared = any(isinstance(d, dict) and d.get("legacy_variant") is True for d in (record, sheet))
    if declared:
        return []
    errors = []
    label_fields = ("name", "state", "label", "state_label", "state_name", "stage",
                    "stage_name", "from_stage", "to_stage", "from_state", "to_state")

    def scan(value, path):
        if isinstance(value, list):
            for i, x in enumerate(value):
                scan(x, f"{path}[{i}]")
        elif isinstance(value, dict):
            for k, x in value.items():
                # A mapping keyed by state name also records that state.
                if k in LEGACY_STATE_LABELS:
                    scan(k, f"{path}[{k}]")
                if k in label_fields:
                    scan(x, f"{path}.{k}")
        else:
            old = _legacy_state_label(value)
            if old:
                errors.append(
                    f"LEGACY_LABELS_UNDECLARED: {path} uses the 2021 label {old}; use {LEGACY_STATE_LABELS[old]}, "
                    "or set legacy_variant to true to declare a legacy variant"
                )

    def scan_steps(items, path):
        if not isinstance(items, list):
            return
        for i, item in enumerate(items):
            if isinstance(item, dict):
                for k in (*label_fields, "from", "to", "states", "state_labels"):
                    if k in item:
                        scan(item[k], f"{path}[{i}].{k}")

    for name, data in (("record", record), ("sheet", sheet)):
        if not isinstance(data, dict):
            continue
        for k in ("states", "state_labels", "v5_states", "stages", "stage_labels", "stage_names",
                  "state", "stage", "from_stage", "to_stage"):
            if k in data:
                scan(data[k], f"{name}.{k}")
        for k in ("stimuli", "transitions", "kpis"):
            scan_steps(data.get(k), f"{name}.{k}")
        bo = data.get("build_order")
        if isinstance(bo, dict):
            for k in ("step2_anchors", "step3_bridges"):
                if k in bo:
                    scan(bo[k], f"{name}.build_order.{k}")
    if isinstance(transitions, dict):
        transitions = transitions.get("transitions")
    scan_steps(transitions, "transitions")
    return errors


def check_v5_structure(data, strict=True):
    """v0.3.0 Perception Flow Model v5.0 structural checks (book pp. 166-298).

    Objective: verify that a Perception Flow Model v5.0 record uses the canonical
    eight-state split, Elevator Model target exclusion, two-pass build order,
    Step 4 five-item checklist, pp. 283-284 read-aloud flow order, three KPI types
    with objective roll-up and plane check, and Transition 7 four advocacy criteria.
    """
    errors, lines = [], []
    if not isinstance(data, dict):
        return ["PFM_V5_INVALID: v5 check input must be a JSON object"], lines

    # 1. Canonical v5.0 stage split (book pp. 166-167, 177-178)
    raw_states = data.get("v5_states") if data.get("v5_states") is not None else data.get("states")
    if strict or raw_states is not None:
        if data.get("variant_declared") is True and filled(data.get("variant_rationale")):
            lines.append("v5 states: declared project variant PASS")
        elif not isinstance(raw_states, list) or len(raw_states) != 8:
            errors.append("PFM_V5_STAGE_INVALID: v5.0 requires 8 states in canonical order (book pp. 166-167, 177-178)")
        else:
            norm_ja = tuple(_v5_norm_state(x) for x in raw_states)
            norm_en = tuple(s.lower() for s in norm_ja)
            if norm_ja == V5_STATES_JA or norm_en == V5_STATES_EN:
                lines.append("v5 states: canonical 8-state v5.0 split PASS")
            elif data.get("legacy_variant") is True and norm_ja == LEGACY_STATES_JA:
                lines.append("v5 states: declared legacy 2021 variant PASS")
            else:
                errors.append(
                    f"PFM_V5_STAGE_INVALID: states {list(norm_ja)} do not match canonical v5.0 split "
                    f"{list(V5_STATES_JA)} (book pp. 166-167, 177-178)"
                )

    # 2. Elevator Model target exclusion (book p. 174)
    tex = data.get("target_exclusion")
    if strict or "target_exclusion" in data:
        ok_tex = (isinstance(tex, str) and bool(tex.strip())) or (
            isinstance(tex, list) and bool(tex) and all(isinstance(x, str) and x.strip() for x in tex)
        )
        if ok_tex:
            lines.append("target_exclusion: PASS")
        else:
            errors.append(
                "TARGET_EXCLUSION_MISSING: Elevator Model requires target_exclusion naming who to avoid acquiring "
                "at upper stages (book p. 174)"
            )

    # 3. Two-pass build order (book pp. 251-269)
    bo = data.get("build_order")
    if strict or bo is not None:
        if not isinstance(bo, dict):
            errors.append(
                "BUILD_ORDER_INVALID: build_order must record step2_anchors and step3_bridges (book pp. 251-269)"
            )
        else:
            a = tuple(_v5_norm_state(x) for x in (bo.get("step2_anchors") or []))
            b = tuple(_v5_norm_state(x) for x in (bo.get("step3_bridges") or []))
            if data.get("legacy_variant") is True:
                a = tuple(LEGACY_STATE_LABELS.get(x, x) for x in a)
                b = tuple(LEGACY_STATE_LABELS.get(x, x) for x in b)
            a_ok = a == V5_STEP2_ANCHORS_JA or tuple(x.lower() for x in a) == V5_STEP2_ANCHORS_EN
            b_ok = b == V5_STEP3_BRIDGES_JA or tuple(x.lower() for x in b) == V5_STEP3_BRIDGES_EN
            if a_ok and b_ok:
                lines.append("build_order: Step 2 anchors -> Step 3 bridges PASS")
            else:
                errors.append(
                    "BUILD_ORDER_INVALID: step2_anchors must be 現状->興味->購入->愛着 and "
                    "step3_bridges must be 使用体験->発信->第一印象->課題認知 (book pp. 251-269)"
                )

    # 4. Step 4 five-item diagnostic checklist (book p. 280)
    chk = data.get("step4_checklist")
    if strict or chk is not None:
        if not isinstance(chk, dict):
            errors.append("STEP4_CHECKLIST_INCOMPLETE: step4_checklist must be an object with all 5 items (book p. 280)")
        else:
            missing = [k for k in V5_STEP4_CHECKLIST_KEYS if not _v5_item_passed(chk.get(k))]
            if missing:
                errors.append(
                    f"STEP4_CHECKLIST_INCOMPLETE: Step 4 checklist failed or missing items: {', '.join(missing)} (book p. 280)"
                )
            else:
                lines.append("step4_checklist: 5/5 PASS")

    # 5. Read-aloud flow order (book pp. 283-284)
    order = data.get("read_aloud_order")
    if strict or order is not None:
        if not isinstance(order, list):
            errors.append(
                "READ_ALOUD_ORDER_INVALID: read_aloud_order must list the 23-step alternating trace "
                "a->1->①->...->h->8 (book pp. 283-284)"
            )
        else:
            got = tuple(_v5_norm_token(x) for x in order)
            if got == V5_READ_ALOUD_ORDER:
                lines.append("read_aloud_order: a->1->①->...->h->8 PASS")
            else:
                errors.append(
                    f"READ_ALOUD_ORDER_INVALID: read_aloud_order has {len(got)} tokens and does not match "
                    "exact pp. 283-284 sequence a->1->①->b->2->②->...->h->8 (book pp. 283-284)"
                )

    # 6. Three KPI types, objective roll-up, and plane check (book pp. 284-288)
    kpis_raw = data.get("kpis") if data.get("kpis") is not None else data.get("kpi_types")
    if strict or kpis_raw is not None:
        types_found = []
        if isinstance(kpis_raw, list) and len(kpis_raw) == 7:
            for i, entry in enumerate(kpis_raw, 1):
                kt = entry.get("kpi_type") or entry.get("type") if isinstance(entry, dict) else entry
                if not isinstance(kt, str) or kt.strip() not in V5_KPI_TYPES:
                    errors.append(
                        f"KPI_TYPE_INVALID: KPI {i} has invalid type {kt!r}; must be one of {', '.join(V5_KPI_TYPES)} (book p. 284)"
                    )
                else:
                    types_found.append(kt.strip())
        else:
            errors.append(
                f"KPI_TYPE_INVALID: kpis/kpi_types must supply 7 entries tagged with {', '.join(V5_KPI_TYPES)} (book p. 284)"
            )
        if types_found and "perception_behavior_shift" not in types_found:
            errors.append(
                "KPI_TYPE_INVALID: at least one KPI must be perception_behavior_shift, the primary KPI type (book p. 284)"
            )
        elif len(types_found) == 7:
            lines.append("kpi_types: 7/7 tagged PASS")

    if strict or "kpi_objective_rollup" in data:
        if data.get("kpi_objective_rollup") is True:
            lines.append("kpi_objective_rollup: PASS")
        else:
            errors.append(
                "KPI_OBJECTIVE_ROLLUP_MISSING: confirm kpi_objective_rollup true so all 7 KPIs logically imply "
                "the top-right objective (book p. 284)"
            )

    pc = data.get("plane_check")
    if strict or pc is not None:
        if not isinstance(pc, dict):
            errors.append(
                "KPI_PLANE_CHECK_MISSING: plane_check must verify stage-failure diagnosis, competitor-move detection, "
                "and third-party or executive review (book pp. 287-288)"
            )
        else:
            missing = [k for k in V5_PLANE_CHECK_KEYS if not _v5_item_passed(pc.get(k))]
            if missing:
                errors.append(
                    f"KPI_PLANE_CHECK_MISSING: plane_check missing or false: {', '.join(missing)} (book pp. 287-288)"
                )
            else:
                lines.append("plane_check: 3/3 PASS")

    # 7. Transition 7 four advocacy ("gossip") criteria (book p. 279)
    adv = data.get("advocacy_criteria")
    if strict or adv is not None:
        if not isinstance(adv, dict):
            errors.append(
                "ADVOCACY_CRITERIA_INCOMPLETE: advocacy_criteria must score all 4 advocacy criteria for Transition 7 (book p. 279)"
            )
        else:
            missing = [k for k in V5_ADVOCACY_CRITERIA_KEYS if not _v5_item_passed(adv.get(k))]
            if missing:
                errors.append(
                    f"ADVOCACY_CRITERIA_INCOMPLETE: Transition 7 missing advocacy criteria: {', '.join(missing)} (book p. 279)"
                )
            else:
                lines.append("advocacy_criteria: 4/4 PASS")

    return errors, lines


def stimulus_states_answer(stimulus, to_text, threshold=0.5):
    """Backstop for the click: a box that mostly repeats the next perception states the answer.

    Measures how much of the to-perception's wording already sits in the box.
    It catches copied answers only. A paraphrased answer is for the scorer.
    """
    if not isinstance(stimulus, str) or not isinstance(to_text, str):
        return None
    if not stimulus.strip() or not to_text.strip():
        return None
    if _has_japanese(to_text):
        n = DEFAULT_RESTATE_JP_NGRAM + 1
        want = _jp_ngrams(_norm(to_text), n, JP_RESTATE_STOPWORDS)
        have = _jp_ngrams(_norm(stimulus), n, JP_RESTATE_STOPWORDS)
    else:
        want = {s for _, s in _en_tokens(to_text, EN_RESTATE_STOPWORDS)}
        have = {s for _, s in _en_tokens(stimulus, EN_RESTATE_STOPWORDS)}
    if len(want) < 3:
        return None
    ratio = len(want & have) / len(want)
    if ratio >= threshold:
        return f"the box already holds {ratio:.0%} of the next perception's wording"
    return None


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
    if args and args[0] == "--v5-check":
        if len(args) != 2:
            print("usage: check_stimulus_read_aloud.py --v5-check RECORD-OR-SHEET.json", file=sys.stderr)
            return 2
        try:
            data = read_json(args[1])
        except (OSError, ValueError) as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 2
        errs, v5_lines = check_v5_structure(data, strict=True)
        errs = check_legacy_labels(data) + errs
        for line in v5_lines:
            print(line)
        for e in errs:
            print("FAIL: " + e)
        print("V5 RESULT: " + ("FAIL" if errs else "PASS"))
        return 1 if errs else 0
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
        for e in control_flag_errors({"sheet": data}):
            print("FAIL: " + e)
            bad += 1
        if isinstance(data, dict):
            for key in ("statement_form", "stimulus_form", "writing_form", "writing_method"):
                if key in data and data.get(key) not in KNOWN_FORMS:
                    print(f"STIMULUS_NARRATION [backstop]: {key} declares {data.get(key)!r}; only checkable_statement or witnessed_event is accepted")
                    bad += 1
        policy, policy_errors = load_form_policy(data.get("form_policy") if isinstance(data, dict) else None)
        for e in policy_errors:
            print(e)
            bad += 1
        form_controls = [item for item in items if _is_control(item)]
        items = [item for item in items if not _is_control(item)]
        norm_items = []
        for i, item in enumerate(items, 1):
            if isinstance(item, dict):
                d = dict(item)
                if not isinstance(d.get("id"), int):
                    d["id"] = i
                norm_items.append(d)
            else:
                norm_items.append({"id": i, "stimulus": item})
        synth = {"stimuli": norm_items}
        forms = box_forms(synth, None, policy)
        extra = check_event_forms(synth, None, [], policy=policy)
        for i, item in enumerate(norm_items, 1):
            n = item.get("id") if item.get("id") in range(1, 8) else i
            text = item.get("stimulus")
            problems = stimulus_form_errors(text)
            if isinstance(text, str) and text.strip():
                problems = problems + [x.split(": ", 1)[1] for x in narration_for_forms([""] * (n - 1) + [text], {n: forms.get(n)})]
            problems = problems + [x.split(": ", 1)[1] for x in declaration_errors(n, [item])]
            problems = problems + [x.split(": ", 1)[1] for x in extra if x.startswith(f"stimulus {n}:")]
            flag = capability_ending(text, patterns) if isinstance(text, str) else None
            if flag and forms.get(n) != WITNESSED_EVENT:
                problems = problems + [f"capability-ending backstop: final clause ends with {flag}"]
            states = data.get("states") if isinstance(data, dict) else None
            if isinstance(states, list) and len(states) == 8 and isinstance(states[n], dict):
                told = stimulus_states_answer(text, states[n].get("perception"))
                if told:
                    problems = problems + [f"STIMULUS_STATES_ANSWER: {told}"]
            print(f"stimulus {n}: form " + ("PASS" if not problems else "FAIL"))
            for problem in problems:
                print(f"  {problem}")
            bad += bool(problems)
        for i, c in enumerate(form_controls, 1):
            print(f"control {(_control_ids(c) or [str(i)])[0]}: form and lexicon lints skipped; panel calibration only")
            status = str(c.get("status") or "").strip().lower()
            if any(c.get(k) is True for k in ("selected", "winner", "locked", "chosen")) or status in ("selected", "winner", "locked", "chosen"):
                print("FAIL: CONTROL_ITEM_SELECTED: a control calibrates the panel and can never be selected or locked")
                bad += 1
        print("FORM RESULT: " + ("FAIL" if bad else "PASS"))
        return 1 if bad else 0
    show = False
    blind_only = False
    while args and args[0] in ("--show", "--blind-only"):
        if args[0] == "--show":
            show = True
        elif args[0] == "--blind-only":
            blind_only = True
        args = args[1:]
    def pop_opt(flag):
        if flag in args:
            i = args.index(flag)
            if i + 1 >= len(args):
                raise ValueError(f"missing argument for {flag}")
            val = args[i + 1]
            del args[i:i + 2]
            return val
        return None

    try:
        panel_path = pop_opt("--panel")
        voc_path = pop_opt("--voc")
        rpanel_path = pop_opt("--reaction-panel")
        lock_path = pop_opt("--lock")
        prior_path = pop_opt("--prior-record")
        blind_path = pop_opt("--blind-pretest")
        key_terms_path = pop_opt("--key-terms")
        candidates_path = pop_opt("--candidates")
        selection_path = pop_opt("--selection")
        transitions_path = pop_opt("--transitions")
        narration_path = pop_opt("--narration-patterns")
        jp_min_str = pop_opt("--phrase-min-jp")
        en_min_str = pop_opt("--phrase-min-en")
        brand_terms_path = pop_opt("--brand-terms")
        form_policy_path = pop_opt("--form-policy")
        claim_patterns_path = pop_opt("--claim-patterns")
        company_patterns_path = pop_opt("--company-hiding-patterns")
        solo_patterns_path = pop_opt("--solo-actor-patterns")
        restate_threshold_str = pop_opt("--restate-threshold")
        restate_stopwords_path = pop_opt("--restate-stopwords")
        restate_jp_ngram_str = pop_opt("--restate-jp-ngram")
    except ValueError as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2

    try:
        panel = read_json(panel_path) if panel_path else None
        voc = load_voc_file(voc_path) if voc_path else None
        rpanel_bytes = Path(rpanel_path).read_bytes() if rpanel_path else None
        rpanel = json.loads(rpanel_bytes.decode("utf-8")) if rpanel_bytes is not None else None
        lock = read_json(lock_path) if lock_path else None
        prior = read_json(prior_path) if prior_path else None
        key_terms = read_json(key_terms_path) if key_terms_path else None
        blind_ext = read_json(blind_path) if blind_path else None
        candidates = read_json(candidates_path) if candidates_path else None
        selection = read_json(selection_path) if selection_path else None
        transitions = load_transitions_file(transitions_path) if transitions_path else None
        narration_patterns = read_json(narration_path) if narration_path else None
        jp_phrase_min = int(jp_min_str) if jp_min_str else JP_PHRASE_MIN_CHARS
        en_phrase_min = int(en_min_str) if en_min_str else EN_PHRASE_MIN_WORDS
        brand_terms = read_json(brand_terms_path) if brand_terms_path else None
        form_policy = read_json(form_policy_path) if form_policy_path else None
        claim_patterns = _pattern_list(read_json(claim_patterns_path), DEFAULT_CLAIM_PATTERNS, "claim_patterns") if claim_patterns_path else None
        company_patterns = _pattern_list(read_json(company_patterns_path), DEFAULT_COMPANY_HIDING_PATTERNS, "company_hiding_patterns") if company_patterns_path else None
        solo_patterns = read_json(solo_patterns_path) if solo_patterns_path else None
        if solo_patterns is not None and isinstance(solo_patterns, dict):
            solo_patterns = solo_patterns.get("solo_actor_patterns")
        restate_threshold = float(restate_threshold_str) if restate_threshold_str else None
        restate_stopwords = read_json(restate_stopwords_path) if restate_stopwords_path else None
        restate_jp_ngram = int(restate_jp_ngram_str) if restate_jp_ngram_str else None
        if brand_terms_path and not isinstance(brand_terms, (list, dict)):
            raise ValueError(f"{brand_terms_path}: BRAND_TERM_EXEMPTION_INVALID: brand terms must be a JSON list")
        kw = dict(
            brand_terms=brand_terms,
            form_policy=form_policy, claim_patterns=claim_patterns,
            company_patterns=company_patterns, solo_patterns=solo_patterns,
            restate_threshold=restate_threshold, restate_stopwords=restate_stopwords,
            restate_jp_ngram=restate_jp_ngram,
            voc=voc, reaction_panel=rpanel, reaction_panel_bytes=rpanel_bytes, lock=lock,
            prior_record=prior, key_terms=key_terms, candidates=candidates, selection=selection,
            transitions=transitions, narration_patterns=narration_patterns,
            jp_phrase_min=jp_phrase_min, en_phrase_min=en_phrase_min,
        )
        if blind_only:
            if len(args) != 1:
                print("usage: check_stimulus_read_aloud.py --blind-only BLIND.json [--reaction-panel RP.json] [--lock LOCK.json] [--transitions T.md] [--candidates C.json]", file=sys.stderr)
                return 2
            blind_data = read_json(args[0])
            errors, lines = check_blind_only(
                blind_data, reaction_panel=rpanel, reaction_panel_bytes=rpanel_bytes,
                lock=lock, transitions=transitions, candidates=candidates,
                form_policy=form_policy, claim_patterns=claim_patterns,
                company_patterns=company_patterns, solo_patterns=solo_patterns,
                restate_threshold=restate_threshold, restate_stopwords=restate_stopwords,
                restate_jp_ngram=restate_jp_ngram,
            )
        elif args and args[0] == "--pair":
            if len(args) not in (3, 4):
                print(__doc__, file=sys.stderr)
                return 2
            maker, nonmaker = read_json(args[1]), read_json(args[2])
            sheet = read_json(args[3]) if len(args) == 4 else None
            errors, lines = check_pair(maker, nonmaker, sheet, panel, **kw)
        else:
            if len(args) not in (1, 2):
                print(__doc__, file=sys.stderr)
                return 2
            record = read_json(args[0])
            if isinstance(record, dict) and isinstance(blind_ext, dict) and "blind_reaction_pretest" not in record:
                record["blind_reaction_pretest"] = blind_ext.get("blind_reaction_pretest", blind_ext)
            sheet = read_json(args[1]) if len(args) == 2 else None
            with evidence_context(args[0]):
                errors, lines = check(record, sheet, panel, **kw)
                if show:
                    errors = errors + check_show(record)
    except (OSError, ValueError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 2
    print("\n".join(lines + [f"FAIL: {e}" for e in errors]))
    if any("PANEL_REVIEW_REQUIRED" in e for e in errors):
        print("RESULT: PANEL_REVIEW_REQUIRED")
        return EXIT_PANEL_REVIEW
    print("RESULT: " + ("FAIL" if errors else "PASS"))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
