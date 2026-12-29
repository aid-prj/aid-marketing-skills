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
                                  [--require-cascade] [--json]

Exit codes: 0 PASS, 1 FAIL (each problem named), 2 the file could not be read.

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
import sys

VERSION = "1.0.0"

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
}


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


def check(text, first_draft_at=None, require_cascade=False):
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

    # 2. upstream strategy named
    if "strategy" in found and meaningful_lines(found["strategy"]):
        body = found["strategy"]
        if not re.search(r"\d{4}-\d{2}-\d{2}|v\d+(?:\.\d+)*|version|版|バージョン", body, re.I):
            problems.append("STRATEGY_UNDATED: the upstream strategy is named without a version or date, so nobody can tell whether it is current.")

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
            if not filled(get_field(body, name)):
                problems.append("SIGNOFF_MISSING: '%s' is missing. A brief counts as agreed only when the issuer, the approver and the receiver are recorded." % label)
        accepted_at = parse_ts(get_field(body, "accepted_at"))
        if accepted_at is None:
            problems.append("SIGNOFF_MISSING: 'Accepted at' is missing or has no date.")
        elif fd and not accepted_at < fd:
            problems.append("ACCEPTED_AFTER_DRAFT: the receiver accepted the brief at %s, not before the first draft at %s." % (accepted_at.strftime("%Y-%m-%d %H:%M"), fd.strftime("%Y-%m-%d %H:%M")))

    # status
    status = None
    for label, value in fields(preamble):
        if label in ("status", "状態", "ステータス"):
            status = norm(value)
    if status in ("draft", "issued", "下書き", "発行済み"):
        problems.append("NOT_ACCEPTED: the brief status is '%s'. Work starts only after the receiver accepts the brief." % status)

    # cascade (project overlays set --require-cascade)
    if require_cascade:
        casc = None
        for h, b in secs:
            if re.search(r"cascade|カスケード|つながり", norm(h)):
                casc = b
        if casc is None:
            problems.append("CASCADE_MISSING: the objective cascade section is missing.")
        else:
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
    ap.add_argument("--require-cascade", action="store_true", help="Require the objective cascade section (used by project overlays)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--version", action="version", version=VERSION)
    a = ap.parse_args(argv)
    try:
        with open(a.brief, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print("ERROR: cannot read %s: %s" % (a.brief, e), file=sys.stderr)
        return 2
    problems, warnings = check(text, a.first_draft_at, a.require_cascade)
    ok = not problems
    if a.json:
        print(json.dumps({"result": "PASS" if ok else "FAIL", "brief": a.brief, "problems": problems, "warnings": warnings, "checker_version": VERSION}, ensure_ascii=False, indent=2))
    else:
        print("%s: %s" % ("PASS" if ok else "FAIL", a.brief))
        for i, p in enumerate(problems, 1):
            print("  %d. %s" % (i, p))
        for w in warnings:
            print("  warning: " + w)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
