#!/usr/bin/env python3
"""Check that a marketing brief carries every decision a maker and a reviewer need.

Objective of this check: a brief should make the maker aim at the right audience
change and give reviewers an agreed yardstick. The check fails a brief that
leaves out a decision the sources on briefing treat as essential: why the work
is needed, the strategy it serves, linked objectives, the audience and its
problem, one message with proof, the desired response, success criteria locked
before drafting, boundaries, brand and previous learning, and sign-off.

Usage:
  python3 check_marketing_brief.py BRIEF.md [--first-draft-at "YYYY-MM-DD HH:MM"]
                                  [--require-cascade] [--strategy-lock LOCK] [--pfm-lock LOCK]
                                  [--cascade-waiver OVERLAY_WAIVER] [--json]

Exit codes: 0 PASS, 1 FAIL (each problem named), 2 the file could not be read, 3 HOLD: Research Required (missing or undated audience evidence).

The brief is Markdown with one heading per section. Headings may be numbered
("## 3. Objectives, linked") and may be written in English or Japanese; the
section table in SKILL.md lists the accepted headings. Fields inside a section
are written as "Label: value" lines.

Standard library only (Python 3.8+).
"""
import argparse
import datetime as dt
import json
import re
from pathlib import Path
import sys

VERSION = "1.2.1"

# key, English heading, accepted heading patterns, objective the section serves
SECTIONS = [
    ("why", "Why this brief exists",
     [r"why this brief exists", r"background", r"problem or opportunity", r"背景", r"課題", r"なぜこのブリーフ"]),
    ("strategy", "Upstream strategy this brief serves",
     [r"upstream strategy", r"strategy this brief serves", r"戦略"]),
    ("objectives", "Objectives, linked",
     [r"^objectives", r"linked objectives", r"目的"]),
    ("audience", "Audience",
     [r"^audience", r"target audience", r"ターゲット", r"対象読者", r"誰に"]),
    ("insight", "Audience problem or insight",
     [r"insight", r"audience problem", r"インサイト"]),
    ("message", "Single-minded message and proof",
     [r"single-minded", r"single minded", r"^message", r"proposition", r"メッセージ", r"伝えること"]),
    ("response", "Desired response",
     [r"desired response", r"takeout", r"take-out", r"反応", r"してほしいこと"]),
    ("criteria", "Success criteria, locked before drafting",
     [r"success criteria", r"evaluation", r"成功基準", r"評価基準", r"判定基準"]),
    ("boundaries", "Boundaries and mandatories",
     [r"boundaries", r"mandatories", r"constraints", r"制約", r"必須事項", r"条件"]),
    ("brand", "Brand and previous learning",
     [r"^brand", r"previous learning", r"ブランド", r"過去の学び", r"前回の学び"]),
    ("signoff", "Sign-off and acceptance",
     [r"sign-off", r"sign off", r"approval", r"acceptance", r"承認", r"合意"]),
]

MATCH_ORDER = ["insight", "response", "criteria", "signoff", "strategy", "why", "objectives", "message", "boundaries", "brand", "audience"]

PLACEHOLDER = re.compile(
    r"^\s*(?:[-*]\s*)?(?:<[^>]*>|tbd|todo|tba|\.\.\.|…|xxx+|n/?a|-|\u2014|未定|未記入|要記入|\[[^\]]*\])\s*$",
    re.I,
)
EVERYONE = re.compile(
    r"^\s*(?:everyone|anybody|anyone|the general public|general public|all people|all consumers|"
    r"everyone interested|all|誰でも|みんな|全員|一般消費者|一般の人|すべての人|全ての人|どなたでも)\s*[.。]?\s*$",
    re.I,
)
DEMOGRAPHIC_ONLY = re.compile(
    r"^\s*(?:\d{1,2}\s*(?:-|–|to|〜|～)\s*\d{1,2}\s*(?:year[- ]olds?|歳|代)?|"
    r"(?:male|female|men|women|男性|女性)(?:\s*[,、/]\s*(?:\d{1,2}\s*(?:-|–|to|〜|～)\s*\d{1,2}))?|"
    r"millennials|gen[- ]?z|ミレニアル|会社員|business people)\s*[.。]?\s*$",
    re.I,
)
PRESCRIBES = re.compile(
    r"(?:\buse (?:a |an )?(?:photo|image|picture|video|illustration|colou?r|font)\b|"
    r"\bshow (?:a |an )?(?:photo|image|picture)\b|\bthe headline (?:should|must) be\b|"
    r"写真を使|画像を使|動画で見せ|見出しは「)",
    re.I,
)
CASCADE_STAGES = [
    ("strategy", [r"strategy", r"戦略"]),
    ("canonical_quadrant", [r"canonical quadrant", r"カノニカル"]),
    ("brand_holotype", [r"brand holotype", r"ホロタイプ"]),
    ("perception_flow", [r"perception flow", r"パーセプションフロー"]),
]

FIELD_LABELS = {
    "business": [r"business objective", r"commercial objective", r"事業目標", r"ビジネス目標", r"経営目標"],
    "behaviour": [r"behaviou?r(?:al)? objective", r"marketing objective", r"行動目標", r"行動の目標"],
    "communication": [r"communication objective", r"communications objective", r"attitudinal objective", r"コミュニケーション目標", r"伝達目標"],
    "from": [r"from", r"current (?:state|perception|belief)", r"現在", r"今の認識", r"変化前"],
    "to": [r"to", r"intended (?:state|perception|belief)", r"目指す認識", r"変化後"],
    "audience_who": [r"who", r"audience", r"誰", r"対象"],
    "message": [r"(?:key |single[- ]minded )?message", r"proposition", r"メッセージ", r"伝えること"],
    "proof": [r"proof(?: points?)?", r"reason(?:s)? to believe", r"根拠", r"裏付け"],
    "think": [r"think", r"思う", r"理解"],
    "feel": [r"feel", r"感じる", r"気持ち"],
    "do": [r"do", r"action", r"target cta", r"行動", r"してほしい行動"],
    "locked_at": [r"(?:criteria )?locked(?: at)?", r"lock time", r"ロック日時", r"確定日時"],
    "later_measure": [r"later measure", r"in-market measure", r"benchmark", r"事後測定", r"効果測定"],
    "issued_by": [r"issued by", r"written by", r"作成者", r"発行者"],
    "approved_by": [r"approved by", r"approver", r"承認者"],
    "accepted_by": [r"accepted by", r"receiver accepted", r"受領者", r"受け手の合意"],
    "accepted_at": [r"accepted at", r"acceptance time", r"合意日時"],
    "serves": [r"serves", r"strategy record", r"upstream", r"上位", r"参照"],
    "pfm_lock": [r"perception flow model lock", r"perception flow lock", r"パーセプションフロー(?:・モデル)?(?:の)?ロック"],
    "transition": [r"perception flow model transition", r"transition", r"transition row", r"パーセプションフロー(?:・モデル)?(?:の)?遷移", r"遷移"],
    "before_perception": [r"before perception", r"perception before", r"事前のパーセプション", r"接触前のパーセプション"],
    "after_perception": [r"after perception", r"perception after", r"事後のパーセプション", r"接触後のパーセプション"],
    "personality_tone": [r"personality tone", r"brand holotype model personality tone", r"tone and manner", r"トーン(?:＆|&|と)マナー", r"パーソナリティ(?:の)?トーン"],
    "action_standards": [r"action standards?", r"action standards? ?/ ?kpis?", r"アクション(?:・)?スタンダード(?:[/／]kpi)?"],
    "client_signoff": [r"client sign-?off", r"client lead", r"クライアント責任者", r"クライアント承認"],
    "client_signed_at": [r"client signed at", r"client sign-?off date", r"クライアント承認日", r"クライアント署名日"],
    "agency_signoff": [r"agency sign-?off", r"agency lead", r"代理店責任者", r"広告会社責任者", r"代理店承認"],
    "agency_signed_at": [r"agency signed at", r"agency sign-?off date", r"代理店承認日", r"代理店署名日"],
    "unbriefed_rework": [r"unbriefed rework", r"no[- ]unbriefed[- ]rework rule", r"ブリーフ外の(?:追加)?要求", r"ブリーフにない要求"],
    "brief_contract": [r"brief contract", r"ブリーフ契約"],
    "audience_evidence": [r"audience evidence", r"starting[- ]point evidence", r"evidence", r"読者根拠", r"顧客根拠", r"ターゲット根拠", r"根拠データ"],
}

STALE_LOCK_RE = re.compile(r"(?:\bsuperseded\b|\bstale\b|\bretired\b|\boutdated\b|旧版|失効)", re.I)
ASSUMPTION_ONLY_RE = re.compile(r"^(?:assumed|assumption|guess|guessed|unknown|none|unverified|no evidence|未確認|推測|仮説のみ|なし)\b", re.I)
DATE_RE = re.compile(r"(?:\d{4}[-/]\d{2}[-/]\d{2}|\d{4}年\d{1,2}月)")
VER_RE = re.compile(r"\bv\d+(?:\.\d+)*\b", re.I)


def extract_lock_refs(text):
    """Extract declared version tokens and dates from a lock file's header/preamble."""
    head = []
    for ln in text.splitlines()[:30]:
        if re.match(r"^\s*##\s+", ln):
            break
        head.append(ln)
    block = "\n".join(head)
    vers = []
    for m in re.finditer(r"(?:version|版|バージョン)\s*[:：]?\s*(v?\d+(?:\.\d+)*)", block, re.I):
        v = m.group(1).lower()
        vers.append(v if v.startswith("v") else "v" + v)
    for m in VER_RE.finditer(block):
        v = m.group(0).lower()
        if v not in vers:
            vers.append(v)
    dates = list(dict.fromkeys(re.findall(r"\d{4}-\d{2}-\d{2}", block)))
    return vers, dates


def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower())


def split_sections(text):
    """Return (preamble, [(heading, body)]) for level 2+ headings."""
    lines = text.splitlines()
    preamble, sections = [], []
    cur = None
    for ln in lines:
        m = re.match(r"^\s{0,3}#{2,4}\s+(.*?)\s*#*\s*$", ln)
        if m:
            cur = [m.group(1), []]
            sections.append(cur)
        elif cur is None:
            preamble.append(ln)
        else:
            cur[1].append(ln)
    return "\n".join(preamble), [(h, "\n".join(b)) for h, b in sections]


def heading_key(heading):
    h = norm(re.sub(r"^\d+[a-z]?[.)、:：]?\s*", "", heading))
    h = h.strip("*_ ")
    # Most specific headings first: "Audience problem or insight" must not be read as "Audience".
    for key in MATCH_ORDER:
        pats = next(pats for k, _en, pats in SECTIONS if k == key)
        for p in pats:
            if re.search(p, h):
                return key
    return None


def fields(body):
    """Parse 'Label: value' lines, including '- **Label:** value'."""
    out = []
    for ln in body.splitlines():
        s = ln.strip()
        s = re.sub(r"^[-*+]\s+", "", s)
        s = s.replace("**", "").replace("__", "")
        m = re.match(r"^([^:：]{1,60})[:：]\s*(.*)$", s)
        if m:
            out.append((norm(m.group(1)), m.group(2).strip()))
    return out


def get_field(body, name):
    pats = FIELD_LABELS[name]
    for label, value in fields(body):
        for p in pats:
            if re.fullmatch(p, label):
                return value
    return None


def filled(value):
    return value is not None and value.strip() != "" and not PLACEHOLDER.match(value)


# An accepted header and a date describe the brief, not who signed it.
# A role is sufficient under both contracts. This checks the record only.
OPEN_SIGNOFF = re.compile(
    r"\b(?:deferred|pending|unsigned|unapproved|awaiting|not (?:yet )?(?:signed|approved|accepted))\b"
    r"|未承認|未署名|未受領|承認待ち|保留|承認予定|承認は後", re.I)
SIGNOFF_METADATA = re.compile(
    r"\b(?:accepted|approved|signed|confirmed|draft|unknown|none|tbd|yes|ok|jst|utc)\b"
    r"|承認済み?|合意済み?|署名済み?|受領済み?|\d{4}年\d{1,2}月\d{1,2}日", re.I)


def signoff_actor_problem(bodies, name, label):
    """Inspect all aliases, including a later deferral after a named signer."""
    for body in bodies:
        for key, value in fields(body or ""):
            if not any(re.fullmatch(p, key) for p in FIELD_LABELS[name]):
                continue
            if not filled(value):
                continue  # The existing missing-field check owns empty values.
            record = norm(re.sub(r"<!--.*?-->", "", value))
            if OPEN_SIGNOFF.search(record):
                return ("SIGNOFF_DEFERRED: '%s' is still open. Keep the brief as a draft "
                        "until the signer confirms it." % label)
            actor = SIGNOFF_METADATA.sub("", record)
            if not any(c.isalpha() for c in actor):
                return "SIGNOFF_ACTOR_MISSING: '%s' needs a person or role." % label
    return None


def meaningful_lines(body):
    out = []
    for ln in body.splitlines():
        s = ln.strip()
        if not s or s.startswith("<!--") or s.startswith(">"):
            continue
        if PLACEHOLDER.match(s):
            continue
        # a label with no value is not content
        m = re.match(r"^(?:[-*+]\s+)?(?:\*\*)?[^:：]{1,60}(?:\*\*)?[:：]\s*(.*)$", s)
        if m and not filled(m.group(1)):
            continue
        out.append(s)
    return out


def parse_ts(s):
    if not s:
        return None
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})(?:[ T](\d{1,2}):(\d{2}))?", str(s))
    if not m:
        return None
    y, mo, d, hh, mm = m.groups()
    try:
        return dt.datetime(int(y), int(mo), int(d), int(hh or 0), int(mm or 0))
    except ValueError:
        return None


STRATEGY_LINE_LABELS = [r"strategy record", r"strategy lock", r"upstream strategy", r"strategy", r"戦略レコード", r"戦略"]


# A later field on the same physical line: whitespace, then a short label, then a colon.
NEXT_FIELD_LABEL_RE = re.compile(
    r"\s+(?:serves|served|objective(?: of this section)?|perception flow(?: model)? lock|"
    r"audience evidence|note|notes|source|参照|目的|根拠)\s*[:：]",
    re.I,
)


def strategy_line(body):
    """Return only the brief's own strategy record line(s) from section 2.

    Other lines in section 2 (the Perception Flow Model lock line, the objective line,
    the Serves line) never stand in for the strategy record. The value stops at the next
    field label on the same line (for example " Serves:"), so a version written in a
    later clause cannot satisfy the strategy lock. When no labelled strategy line
    exists, return None; the caller fails UPSTREAM_LOCK_UNVERSIONED instead of
    falling back to other lines.
    """
    picked = []
    for label, value in fields(body):
        if any(re.fullmatch(p, label) for p in STRATEGY_LINE_LABELS):
            picked.append(value)
    if not picked:
        return None
    cut = []
    for value in picked:
        m = NEXT_FIELD_LABEL_RE.search(value)
        cut.append(value[:m.start()] if m else value)
    return "\n".join(cut)


def waiver_problem(waiver_text, run_date=None):
    """A cascade opt-out is valid only with a dated overlay waiver that cites its objective."""
    if waiver_text is None:
        return ("CASCADE_WAIVER_UNDOCUMENTED: require_cascade is false, but no overlay cascade waiver was given. "
                "The opt-out is valid only when an overlay carries a dated, documented waiver that cites its objective.")
    missing = []
    if not re.search(r"overlay|オーバーレイ", waiver_text, re.I):
        missing.append("the overlay that carries it")
    if not re.search(r"\d{4}-\d{2}-\d{2}", waiver_text):
        missing.append("a date (YYYY-MM-DD)")
    obj = None
    for label, value in fields(waiver_text):
        if re.fullmatch(r"(?:waiver )?objective|目的", label):
            obj = value
            break
    if not filled(obj):
        missing.append("the objective it cites ('Objective: ...')")
    if not re.search(r"waive|waiver|免除", waiver_text, re.I):
        missing.append("the waiver statement")
    if missing:
        return "CASCADE_WAIVER_UNDOCUMENTED: the cascade waiver is not a documented overlay waiver; missing %s." % ", ".join(missing)
    # A waiver cannot be dated after the run that relies on it.
    waiver_dates = []
    for label, value in fields(waiver_text):
        if re.fullmatch(r"(?:waiver )?date|dated|日付", label):
            waiver_dates += re.findall(r"\d{4}-\d{2}-\d{2}", value)
    if not waiver_dates:
        waiver_dates = re.findall(r"\d{4}-\d{2}-\d{2}", waiver_text)
    limit = run_date or dt.date.today().isoformat()
    later = [d for d in waiver_dates if d > limit]
    if later:
        return ("CASCADE_WAIVER_FUTURE_DATED: the cascade waiver is dated %s, after the run date %s. "
                "A waiver must be dated on or before the run that relies on it." % (", ".join(later), limit))
    return None



# ---------------------------------------------------------------- transition contract (v1.2.0)
#
# Objective: a brief for one Perception Flow Model transition tells the maker which
# perception the audience holds before the stimulus and which it should hold after it,
# keeps the tone tied to the Brand Holotype Model personality, fixes the go or no-go
# standard before the work is judged, and is signed by both the client and the agency,
# so later requests that were never briefed cannot quietly restart the work
# (book figure 6-2 and its notes, pp. 289 to 293).
#
# Compatibility: a brief written under marketing-brief 1.1.x carries none of these
# fields and no contract declaration. It stays under the 1.1 contract and passes or
# fails exactly as before. A brief enters the transition contract when its header
# declares "Brief contract: transition 1.2" (or 1.2), or when it records
# any transition field. Once it enters, every transition field is required.

TRANSITION_SECTION_PATTERNS = [r"perception flow model transition", r"transition row", r"パーセプションフロー(?:・モデル)?(?:の)?遷移"]

TRANSITION_FIELDS = [
    ("transition", "Perception Flow Model transition", "TRANSITION_MISSING",
     "the brief must name the one transition row it serves, so the maker knows which step of the flow the work moves."),
    ("before_perception", "Before perception", "BEFORE_PERCEPTION_MISSING",
     "the maker needs the audience's perception and behaviour before contact as the starting point of the change."),
    ("after_perception", "After perception", "AFTER_PERCEPTION_MISSING",
     "the maker needs the perception and behaviour the stimulus must produce, so the work is judged by the change it causes."),
    ("personality_tone", "Personality tone", "PERSONALITY_TONE_MISSING",
     "the tone must come from the Brand Holotype Model personality, so expression stays consistent across touchpoints."),
    ("action_standards", "Action standards", "ACTION_STANDARDS_MISSING",
     "the go or no-go standard must be agreed before the work is judged, so the decision after presentation follows the brief."),
    ("client_signoff", "Client sign-off", "DUAL_SIGNOFF_MISSING",
     "the brief takes effect only when the client lead has signed it."),
    ("agency_signoff", "Agency sign-off", "DUAL_SIGNOFF_MISSING",
     "the brief takes effect only when the agency lead has signed it."),
    ("unbriefed_rework", "Unbriefed rework", "UNBRIEFED_REWORK_RULE_MISSING",
     "the brief must state that requests not written in it are not added after the proposal, so the agreed brief stays the reference."),
]

CONTRACT_DECLARED_RE = re.compile(r"perception[- ]flow[- ]transition|\b1\.2(?:\.\d+)?\b|遷移", re.I)
REWORK_ALLOWED_RE = re.compile(r"^\s*(?:allowed|permitted|yes|ok|可|許可)\b", re.I)
REWORK_RULE_RE = re.compile(r"not added|no unbriefed|not accepted|not required|refus|reject|re-?brief|only (?:through|by|after) (?:a )?(?:revised|new|updated) brief|追加しない|反映する必要は(?:ない|ありません)|再ブリーフ|差し戻", re.I)


def _transition_section(secs):
    for h, b in secs:
        hh = norm(re.sub(r"^\d+[a-z]?[.)、:：]?\s*", "", h))
        if any(re.search(p, hh) for p in TRANSITION_SECTION_PATTERNS):
            return b
    return None


def _find_anywhere(name, bodies):
    for body in bodies:
        if body is None:
            continue
        v = get_field(body, name)
        if v is not None:
            return v
    return None


def transition_contract_problems(preamble, secs, found):
    """Return (in_contract, problems) for the Perception Flow Model transition fields."""
    tsec = _transition_section(secs)
    bodies = [tsec, preamble] + [b for _h, b in secs if b is not tsec]
    declared = _find_anywhere("brief_contract", [preamble] + [b for _h, b in secs])
    present = [name for name, _l, _c, _w in TRANSITION_FIELDS if _find_anywhere(name, bodies) is not None]
    present += [n for n in ("client_signed_at", "agency_signed_at") if _find_anywhere(n, bodies) is not None]
    in_contract = tsec is not None or bool(present) or (declared is not None and bool(CONTRACT_DECLARED_RE.search(declared)))
    if not in_contract:
        return False, []
    problems = []
    for name, label, code, why in TRANSITION_FIELDS:
        v = _find_anywhere(name, bodies)
        if not filled(v):
            problems.append("%s: '%s' is missing or empty. Objective: %s" % (code, label, why))
    before = _find_anywhere("before_perception", bodies)
    after = _find_anywhere("after_perception", bodies)
    if filled(before) and filled(after) and norm(before) == norm(after):
        problems.append("PERCEPTION_NO_SHIFT: 'Before perception' and 'After perception' are the same, so the transition asks for no change.")
    for who, sign, date in (("Client", "client_signoff", "client_signed_at"), ("Agency", "agency_signoff", "agency_signed_at")):
        issue = signoff_actor_problem(bodies, sign, who + " sign-off")
        if issue:
            problems.append(issue)
        sv = _find_anywhere(sign, bodies)
        dv = _find_anywhere(date, bodies)
        if filled(sv) and parse_ts(dv) is None and parse_ts(sv) is None:
            problems.append("DUAL_SIGNOFF_UNDATED: the %s sign-off has no date ('%s signed at: YYYY-MM-DD')." % (who, who))
    rule = _find_anywhere("unbriefed_rework", bodies)
    if filled(rule) and (REWORK_ALLOWED_RE.match(rule) or not REWORK_RULE_RE.search(rule)):
        problems.append("UNBRIEFED_REWORK_RULE_WEAK: 'Unbriefed rework' must state that requests not written in the brief are not added after the proposal, and that a real change goes through a revised, re-signed brief.")
    return True, problems

def check(text, first_draft_at=None, require_cascade=False, strategy_lock=None, pfm_lock=None,
          cascade_waiver=None, cascade_waiver_given=False, run_date=None):
    problems, warnings = [], []
    preamble, secs = split_sections(text)
    found = {}
    for h, b in secs:
        k = heading_key(h)
        if k and k not in found:
            found[k] = b

    # 1. required sections present and filled
    for key, en, _ in SECTIONS:
        if key not in found:
            problems.append("MISSING_SECTION: section '%s' is missing. It is required because %s" % (en, WHY[key]))
        elif not meaningful_lines(found[key]):
            problems.append("EMPTY_SECTION: section '%s' has no decision written in it." % en)

    # 2. upstream strategy and Perception Flow Model lock named and current
    if "strategy" in found and meaningful_lines(found["strategy"]):
        body = found["strategy"]
        if not re.search(r"\d{4}-\d{2}-\d{2}|v\d+(?:\.\d+)*|version|版|バージョン", body, re.I):
            problems.append("STRATEGY_UNDATED: the upstream strategy is named without a version or date, so nobody can tell whether it is current.")
        if STALE_LOCK_RE.search(body):
            problems.append("UPSTREAM_LOCK_STALE: section 2 cites a superseded or stale upstream lock. Reconcile from the current lock before drafting.")
        if require_cascade:
            pfm_val = get_field(body, "pfm_lock")
            has_pfm_ref = filled(pfm_val) and bool(re.search(r"\d{4}-\d{2}-\d{2}|v\d+(?:\.\d+)*|version|版|バージョン", pfm_val, re.I))
            if not has_pfm_ref:
                problems.append("PFM_LOCK_MISSING: section 2 must name the Perception Flow Model lock with its version or date.")
        for label, lock_text, field_key in (
            ("Strategy", strategy_lock, "serves"),
            ("Perception Flow Model", pfm_lock, "pfm_lock"),
        ):
            if not lock_text:
                continue
            lock_vers, lock_dates = extract_lock_refs(lock_text)
            if field_key == "pfm_lock":
                target = get_field(body, "pfm_lock") or ""
            else:
                target = strategy_line(body)
                if target is None:
                    problems.append("UPSTREAM_LOCK_UNVERSIONED: section 2 has no labelled strategy record line ('Strategy record: ...'), so the brief cannot be compared with the current %s lock." % label)
                    continue
            if not lock_vers and not lock_dates:
                problems.append("UPSTREAM_LOCK_UNVERSIONED: the current %s lock header has no comparable version or date, so nobody can tell whether the brief is current against it." % label)
                continue
            if lock_vers:
                cited_vers = [v.lower() for v in VER_RE.findall(target)]
                if not any(v in cited_vers for v in lock_vers):
                    problems.append("UPSTREAM_LOCK_MISMATCH: the brief does not match the current %s lock version (%s)." % (label, ", ".join(lock_vers)))
            elif lock_dates:
                cited_dates = re.findall(r"\d{4}-\d{2}-\d{2}", target)
                if not any(d in cited_dates for d in lock_dates):
                    problems.append("UPSTREAM_LOCK_MISMATCH: the brief does not match the current %s lock date (%s)." % (label, ", ".join(lock_dates)))

    # 3. linked objectives
    if "objectives" in found and meaningful_lines(found["objectives"]):
        body = found["objectives"]
        for name, label in (("business", "business objective"), ("behaviour", "behaviour objective"), ("communication", "communication objective")):
            if not filled(get_field(body, name)):
                problems.append("OBJECTIVE_LEVEL_MISSING: the %s is missing. The three levels must be written separately and linked." % label)
        frm, to = get_field(body, "from"), get_field(body, "to")
        comm = get_field(body, "communication") or ""
        joined = comm + " " + body
        arrow = re.search(r"(?:->|→|=>)", joined) or re.search(r"から.{1,120}?へ", joined)
        if not ((filled(frm) and filled(to)) or arrow):
            problems.append("COMMUNICATION_OBJECTIVE_NO_SHIFT: the communication objective does not state the shift from the audience's current state to the intended state.")
        if filled(frm) and filled(to) and norm(frm) == norm(to):
            problems.append("COMMUNICATION_OBJECTIVE_NO_SHIFT: the from-state and to-state are the same, so no change is asked for.")

    # 4. audience
    if "audience" in found and meaningful_lines(found["audience"]):
        body = found["audience"]
        who = get_field(body, "audience_who")
        cand = who if who is not None else " ".join(meaningful_lines(body))
        if who is not None and not filled(who):
            problems.append("AUDIENCE_EMPTY: the audience is not named.")
        elif EVERYONE.match(cand or ""):
            problems.append("AUDIENCE_EVERYONE: the audience is '%s'. Name who it is for specifically enough to tell who it is not for." % cand.strip())
        elif DEMOGRAPHIC_ONLY.match(cand or ""):
            problems.append("AUDIENCE_DEMOGRAPHIC_ONLY: the audience '%s' is only a demographic. Add the attitude, need or behaviour that matters for this objective." % cand.strip())

    # 4b. audience evidence with source and date (HOLD: Research Required if missing)
    if "audience" in found:
        ev = None
        for sec_key in ("audience", "objectives"):
            if sec_key in found:
                v = get_field(found[sec_key], "audience_evidence")
                if v is not None:
                    ev = v
                    break
        if not filled(ev) or ASSUMPTION_ONLY_RE.match(ev.strip()):
            problems.append("HOLD_RESEARCH_REQUIRED: audience evidence with source and date is missing (HOLD: Research Required). Do not substitute an assumption for what the audience currently thinks, feels and does.")
        else:
            has_date = bool(DATE_RE.search(ev))
            non_date = DATE_RE.sub("", ev).strip(" ,;:-()[]（）「」.")
            if not has_date or len(non_date) < 4:
                problems.append("HOLD_RESEARCH_REQUIRED: audience evidence must name both a source and a date (YYYY-MM-DD) (HOLD: Research Required).")

    # 6. one message with proof
    if "message" in found and meaningful_lines(found["message"]):
        body = found["message"]
        msgs = [v for label, v in fields(body) if any(re.fullmatch(p, label) for p in FIELD_LABELS["message"])]
        msgs = [m for m in msgs if filled(m)]
        if not msgs:
            problems.append("MESSAGE_MISSING: no single-minded message is written (use 'Message: ...').")
        elif len(msgs) > 1:
            problems.append("MESSAGE_NOT_SINGLE: %d key messages are listed. A single-minded brief carries one message; split the others into separate briefs." % len(msgs))
        if msgs and not filled(get_field(body, "proof")):
            problems.append("PROOF_MISSING: the message has no proof point behind it.")
        for m in msgs:
            if PRESCRIBES.search(m):
                warnings.append("MESSAGE_MAY_PRESCRIBE_EXECUTION: the message '%s' looks like an execution instruction. The message should say what to convey, not how to show it." % m)

    # 7. desired response
    if "response" in found and meaningful_lines(found["response"]):
        body = found["response"]
        if not (filled(get_field(body, "think")) or filled(get_field(body, "feel"))):
            problems.append("RESPONSE_NO_THINK_FEEL: the desired response does not say what the audience should think or feel.")
        do = get_field(body, "do")
        if not filled(do):
            problems.append("RESPONSE_NO_ACTION: the desired response does not say what the audience should do (the one target action).")
        elif len(re.findall(r"[;；]", do)) >= 2:
            warnings.append("RESPONSE_MANY_ACTIONS: the action lists several actions. One target action keeps the brief single-minded.")

    # 8. success criteria locked before drafting
    crit_locked = None
    if "criteria" in found and meaningful_lines(found["criteria"]):
        body = found["criteria"]
        lt = get_field(body, "locked_at")
        crit_locked = parse_ts(lt)
        if crit_locked is None:
            problems.append("CRITERIA_NOT_LOCKED: the success criteria have no lock time ('Locked at: YYYY-MM-DD HH:MM'), so nobody can tell they were fixed before drafting.")
        if not filled(get_field(body, "later_measure")):
            warnings.append("NO_LATER_MEASURE: no later measure or benchmark is recorded. The reader test before release predicts; a later measure confirms.")
    fd = parse_ts(first_draft_at)
    if fd and crit_locked and not crit_locked < fd:
        problems.append("CRITERIA_LOCKED_AFTER_DRAFT: the success criteria were locked at %s, not before the first draft at %s." % (crit_locked.strftime("%Y-%m-%d %H:%M"), fd.strftime("%Y-%m-%d %H:%M")))

    # 11. sign-off and acceptance
    accepted_at = None
    if "signoff" in found and meaningful_lines(found["signoff"]):
        body = found["signoff"]
        for name, label in (("issued_by", "Issued by"), ("approved_by", "Approved by"), ("accepted_by", "Accepted by")):
            issue = signoff_actor_problem([body], name, label)
            if issue:
                problems.append(issue)
            if not filled(get_field(body, name)):
                problems.append("SIGNOFF_MISSING: '%s' is missing. A brief counts as agreed only when the issuer, the approver and the receiver are recorded." % label)
        accepted_at = parse_ts(get_field(body, "accepted_at"))
        if accepted_at is None:
            problems.append("SIGNOFF_MISSING: 'Accepted at' is missing or has no date.")
        elif fd and not accepted_at < fd:
            problems.append("ACCEPTED_AFTER_DRAFT: the receiver accepted the brief at %s, not before the first draft at %s." % (accepted_at.strftime("%Y-%m-%d %H:%M"), fd.strftime("%Y-%m-%d %H:%M")))

    # status (must be explicitly accepted)
    status = None
    for label, value in fields(preamble):
        if label in ("status", "状態", "ステータス"):
            status = norm(value)
    if not status:
        problems.append("STATUS_MISSING: the brief has no 'Status: accepted' line in the header. Work starts only after the receiver accepts the brief.")
    elif status not in ("accepted", "合意済み", "受領済み"):
        problems.append("NOT_ACCEPTED: the brief status is '%s'. Work starts only after the receiver accepts the brief." % status)

    # transition contract (v1.2.0): enforced only for briefs that declare it or use its fields
    _in_transition, tprobs = transition_contract_problems(preamble, secs, found)
    problems.extend(tprobs)

    # cascade opt-out: valid only with a dated, documented overlay waiver that cites its objective
    if cascade_waiver_given:
        wp = waiver_problem(cascade_waiver, run_date)
        if wp:
            problems.append(wp)

    # cascade (project overlays set --require-cascade)
    if require_cascade:
        casc = None
        for h, b in secs:
            if re.search(r"cascade|カスケード|つながり", norm(h)):
                casc = b
        if casc is None:
            problems.append("CASCADE_MISSING: the objective cascade section is missing.")
        else:
            if STALE_LOCK_RE.search(casc):
                problems.append("UPSTREAM_LOCK_STALE: the objective cascade cites a superseded or stale lock.")
            pos = -1
            low = casc.lower()
            for stage, pats in CASCADE_STAGES:
                idx = min([low.find(re.search(p, low).group(0)) for p in pats if re.search(p, low)] or [-1])
                if idx < 0:
                    problems.append("CASCADE_STAGE_MISSING: the cascade does not name the %s stage." % stage.replace("_", " "))
                elif idx < pos:
                    problems.append("CASCADE_OUT_OF_ORDER: the %s stage appears out of order in the cascade." % stage.replace("_", " "))
                else:
                    pos = idx
    return problems, warnings


WHY = {
    "why": "the maker needs to know the problem or opportunity the work must solve.",
    "strategy": "the brief must inherit direction from the strategy instead of inventing it.",
    "objectives": "objectives define success, and the business, behaviour and communication levels must be linked.",
    "audience": "the work must speak to someone specific.",
    "insight": "the message needs a reason to work for this audience.",
    "message": "the work needs one job, backed by proof.",
    "response": "the maker needs to know what the audience should think, feel and do.",
    "criteria": "the work must be judged by a yardstick agreed before drafting.",
    "boundaries": "constraints must be known without dictating the solution.",
    "brand": "the work must fit the brand and learn from earlier work.",
    "signoff": "the brief must be agreed by issuer, approver and receiver before work starts.",
}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a marketing brief for its required decisions.")
    ap.add_argument("brief")
    ap.add_argument("--first-draft-at", help="Time of the first draft, to check criteria and acceptance came first")
    ap.add_argument("--require-cascade", action="store_true", help="Require the objective cascade section and Perception Flow Model lock")
    ap.add_argument("--strategy-lock", help="Path to current strategy lock file to verify version/date match")
    ap.add_argument("--pfm-lock", help="Path to current Perception Flow Model lock file to verify version/date match")
    ap.add_argument("--cascade-waiver", help="Overlay waiver file that documents a cascade opt-out (dated, names the overlay, cites its objective); without a valid waiver the check fails CASCADE_WAIVER_UNDOCUMENTED")
    ap.add_argument("--run-date", help="Run date (YYYY-MM-DD) used to reject a cascade waiver dated after it; defaults to today")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--version", action="version", version=VERSION)
    a = ap.parse_args(argv)
    try:
        with open(a.brief, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("ERROR: cannot read %s: %s" % (a.brief, e), file=sys.stderr)
        return 2
    strat_text, pfm_text, waiver_text = None, None, None
    try:
        if a.strategy_lock:
            strat_text = Path(a.strategy_lock).read_text(encoding="utf-8")
        if a.pfm_lock:
            pfm_text = Path(a.pfm_lock).read_text(encoding="utf-8")
    except OSError as e:
        print("ERROR: cannot read lock file: %s" % e, file=sys.stderr)
        return 2
    if a.cascade_waiver:
        try:
            waiver_text = Path(a.cascade_waiver).read_text(encoding="utf-8")
        except OSError:
            waiver_text = None  # an unreadable waiver is an undocumented waiver
    problems, warnings = check(text, a.first_draft_at, a.require_cascade, strategy_lock=strat_text, pfm_lock=pfm_text,
                             cascade_waiver=waiver_text, cascade_waiver_given=bool(a.cascade_waiver),
                             run_date=a.run_date)
    ok = not problems
    is_hold = any(pr.startswith("HOLD_RESEARCH_REQUIRED:") for pr in problems)
    result = "PASS" if ok else ("HOLD: Research Required" if is_hold else "FAIL")
    if a.json:
        payload = {"result": result, "brief": a.brief, "problems": problems, "warnings": warnings, "checker_version": VERSION}
        if is_hold:
            payload["hold_code"] = "HOLD_RESEARCH_REQUIRED"
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("%s: %s" % (result, a.brief))
        for i, p in enumerate(problems, 1):
            print("  %d. %s" % (i, p))
        for w in warnings:
            print("  warning: " + w)
    if ok:
        return 0
    return 3 if is_hold else 1


if __name__ == "__main__":
    sys.exit(main())
