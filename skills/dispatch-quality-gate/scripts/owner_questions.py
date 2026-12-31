#!/usr/bin/env python3
"""Classify planned questions to the owner before a brief or approval packet moves on.

The client chooses among complete, reviewed works. A structured choice is
separate from tactical decisions, payments and external approvals. Review
tactics against the locked criteria with target readers and a non-maker.
"""
import re
from pathlib import Path

FIX = ("Resolve it without asking the owner: run a target-reader test against the locked STAC criteria, "
       "then get a check from someone who did not make the work.")

QUESTION_KEYS = {
    "owner_questions", "questions_for_owner", "questions_to_owner",
    "planned_owner_questions", "owner_decisions", "questions_for_the_owner",
    "pending_owner_questions", "open_questions", "approval_questions",
}
PACKET_KEYS = {"approval_packet", "approval_packets", "owner_packet", "owner_packets", "packet", "packets"}

CREATIVE = [
    r"\btag[ -]?lines?\b", r"\bslogans?\b", r"\bsub[ -]?lines?\b", r"\bsubtitles?\b",
    r"\bsub[ -]?heads?\b", r"\bheadlines?\b", r"\bsupporting line\b", r"\bsecondary line\b",
    r"\bbanner (?:content|copy|text|design|image|layout)\b", r"\blayouts?\b",
    r"\bcolou?rs?\b", r"\bpalettes?\b", r"\bfonts?\b", r"\btypefaces?\b",
    r"\btypography\b", r"\bvisual style\b", r"\bdesign options?\b", r"\bwhich design\b",
    r"\bthumbnails?\b", r"\bwording\b", r"\bcopy options?\b", r"\bwhich copy\b",
    r"\bwhich (?:image|illustration|photo|visual|version of the header)\b",
    r"\bcreative (?:options?|choices?|direction|decisions?)\b", r"\bwhat should (?:the |this )?(?:\w+ )?banner (?:say|contain|show|include)\b",
    r"\b(?:header|banner|cover)\b.*\b(?:say|contain|include|show|drop|look)\b",
    r"\btone of voice\b", r"\bwhich title\b", r"\bwhich hook\b", r"\bwhich variant\b",
    r"タグライン", r"キャッチコピー", r"スローガン", r"サブコピー", r"サブタイトル",
    r"見出し", r"レイアウト", r"配色", r"フォント", r"デザイン案", r"バナーの(?:内容|文言)",
]
# Genuine rights questions can mention a creative asset without asking the owner to choose it.
LEGAL_STRONG = [
    r"\bcopyright", r"\btrademarks?\b", r"\blicen[cs](?:e|es|ing)\b", r"\blegal\b",
    r"\blawsuits?\b", r"\bcontracts?\b", r"\bliabilit", r"\bprivacy\b", r"\bpersonal data\b",
    r"\bdefamation\b", r"\bregulat", r"\bcompliance\b", r"\binfringe", r"\bconsent form\b",
    r"著作権", r"商標", r"契約", r"法的", r"法律", r"プライバシー", r"個人情報",
]
IRREVERSIBLE = [
    r"\birreversibl", r"\bpermanently\b", r"\bcannot be undone\b", r"\bcan.t be undone\b",
    r"\bdelete (?:the |this |our )?(?:account|repository|database|archive|all)\b",
    r"\bclose (?:the |our )?account\b", r"\bmerge (?:the |this )?(?:pull request|branch)\b",
    r"元に戻せ", r"永久", r"取り消せ",
]
MONEY = [
    r"\bbudget", r"\bspend", r"\bpurchas", r"\bpay(?:ment|ments|ing|s)?\b", r"\bprices?\b",
    r"\bpricing\b", r"\bcosts?\b", r"\brefunds?\b", r"\bsubscriptions?\b", r"\binvoices?\b",
    r"\bdiscount", r"\bbuy\b", r"予算", r"価格", r"料金", r"購入", r"支払", r"費用",
]
STRATEGY = [
    r"\bstrateg", r"\bpositioning\b", r"\bmission\b", r"\btarget (?:market|audience|segment|customers?)\b",
    r"\bwhich (?:market|segment|customer segment)\b", r"\bbusiness model\b", r"\boffer(?:ing)?\b",
    r"\bpartnership\b", r"\bpriorit(?:y|ies|ize|ise)\b", r"\blaunch (?:date|market)\b",
    r"\bnew product\b", r"\benter (?:a |the )?new market\b", r"\bbusiness goal",
    r"戦略", r"ポジショニング", r"ミッション", r"ターゲット市場",
]
ALLOWED = ("strategy", "money", "legal", "irreversible")

# An option is a whole deliverable or complete concept. These production
# details stay with the team even when a question has a strategic label.
TACTICS = [
    r"\b(?:layouts?|colou?rs?|palettes?|fonts?|typefaces?|typography|timing|"
    r"length|duration|references?|examples?|inspiration|aspect ratio|type size)\b",
    r"レイアウト|配色|色味|色使い|何色|どの色|フォント|書体|文字サイズ|文字数|長さ|"
    r"何秒|尺を|タイミング|投稿時刻|参考例|実例|見本|参考資料",
]
ACTION = [
    r"\b(?:publish\w*|release|send\w*|posting|pay\w*|spend\w*|charg\w*|buy|approve\w*)\b",
    r"\b(?:we|you|to|and|or) post\b",
    r"公開|入稿|配信|送信|支払|決済|出稿|課金|承認|購入|発注",
]


def _present(value):
    return isinstance(value, str) and value.strip() and value.strip().lower() not in {
        "?", "tbd", "none", "unknown", "n/a", "未定", "不明",
    }


def finished_choice(item, question, where):
    """Check one client invitation. Only the full show gate binds it to the actual works."""
    ids = item.get("options")
    if (has(question, TACTICS + ACTION + MONEY + IRREVERSIBLE + LEGAL_STRONG)
            or not has(question, [r"\b(?:which|choose|pick|select|prefer|choice)\b", r"どれ|どちら|どの|選|何案|いずれ"])
            or len(re.findall(r"[?？]", question)) > 1 or "\n" in question):
        raise ValueError("Ask once about complete alternatives only. Separate approvals and tactics.")
    if (not isinstance(ids, list) or len(ids) < 2
            or not all(_present(i) and i == i.strip() for i in ids)
            or len(set(ids)) != len(ids)):
        raise ValueError("Supply distinct finished option IDs from the same comparison.")
    if not all(_present(item.get(k)) for k in ("stage", "reason")) or item.get("recommendation") not in ids:
        raise ValueError("Identify the stage, recommend one listed option and explain why.")
    if item.get("status") not in ("supported", "unproven"):
        raise ValueError("Disclose the evidence status. Never imply approval.")
    if any(k in item for k in ("approved", "payment", "publish", "send", "consent", "authorization")):
        raise ValueError("A creative choice cannot grant consent or authorize an external action.")
    return dict(field=where, question=question, category="finished_creative",
                stage=item["stage"], options=ids, options_key=item.get("options_key"),
                recommendation=item["recommendation"],
                reason=item["reason"], status=item["status"])


def bind_choice(question, record, evidence):
    """Bind to the finish check's last batch, never to a rejected draft or reference."""
    creative = record["creative"]
    p = record.get("preflight")
    if p:
        rows = p["rounds"][-1] if p["rounds"] else []
        recommended = p["selected"] or p.get("preferred")
    else:
        rows = creative["options"]
        recommended = creative["preferred"]
    if (question["stage"] != creative["stage"]
            or set(question["options"]) != {r["id"] for r in rows}
            or recommended != question["recommendation"]):
        raise ValueError("Use the checked final comparison, its complete set and its recommendation.")
    if (not _present(question["options_key"]) or evidence.get("options_key") != question["options_key"]
            or evidence.get("status") != question["status"] or evidence.get("choice") != "pending"):
        raise ValueError("Match the evidence and ask only for an outstanding finished choice.")


def approval_request(item, question, where):
    """Check the scope of a request, never grant permission."""
    action = item.get("action")
    actions = {"pay": [r"\b(?:spend|pay|charge|cost|payment|budget)\b", r"費用|支払|課金|予算|決済"],
               "publish": [r"\b(?:post|publish|release)\w*\b", r"公開|投稿|入稿|出稿"],
               "send": [r"\bsend\w*\b", r"送信|送付|配信"]}
    # A scoped verb may accompany a noun naming the work. Do not infer
    # publication authority from the mere mention of a post in a send request.
    verbs = {"pay": [r"\b(?:spend|pay|charge|payment)\w*\b", r"支払|課金|決済"],
             "publish": [r"\b(?:publish\w*|release|and post|or post)\b", r"公開|入稿|出稿"],
             "send": actions["send"]}
    if (not isinstance(action, str) or action not in actions or not has(question, actions[action])
            or any(has(question, words) for name, words in verbs.items() if name != action)
            or not all(_present(item.get(k)) for k in ("scope", "destination"))
            or has(question, TACTICS + [r"\b(?:which|choose|pick|select|prefer)\b", r"どれ|どちら|どの|選"])
            or item.get("options") or len(re.findall(r"[?？]", question)) > 1
            or any(k in item for k in ("approved", "consent", "authorization"))):
        raise ValueError("Request a separate decision for one specific action and destination.")
    if action == "pay":
        import math
        cost, cap = item.get("estimate"), item.get("cap")
        if (not _present(item.get("currency")) or not all(
                type(n) in (int, float) and n > 0 and (type(n) is int or math.isfinite(n))
                for n in (cost, cap)) or cost > cap):
            raise ValueError("Show the expected cost, spending limit and currency before asking.")
    return dict(field=where, question=question, category="final_approval", action=action)


def has(text, patterns):
    return any(re.search(p, text, re.I) for p in patterns)


# Objective: only an exact per-post publication approval passes as irreversible.
PUBLICATION_APPROVAL = [
    re.compile(r"^Post\s+\d+\s*[:：]\s*APPROVE\s*/\s*EDIT\s*/\s*HOLD$"),
    re.compile(r"^投稿\d+\s*[:：]\s*承認\s*[／/]\s*修正\s*[／/]\s*保留$"),
]


def classify(question, declared=None):
    """Classify by the question itself, so a wrong label cannot let a creative choice through."""
    text = str(question or "").strip()
    declared = str(declared or "").strip().lower()
    if declared == "creative":
        return "creative"
    lines = [" ".join(line.split()) for line in text.splitlines()]
    if lines and all(any(p.fullmatch(line) for p in PUBLICATION_APPROVAL) for line in lines):
        return "irreversible"
    if has(text, TACTICS) and has(text, [r"\b(?:which|what|choose|pick|select|prefer|use)\b",
                                          r"どの|どれ|どちら|選|使|何秒|何色"]):
        return "creative"
    if has(text, CREATIVE):
        # A rights, spending, or irreversible decision about an existing asset remains the owner's.
        # A choice between creative options does not become the owner's because it mentions strategy or cost.
        choice = has(text, [r"\bwhich\b", r"\bprefer\b", r"\bchoose\b", r"\bpick\b", r"\boption [a-z0-9]\b",
                            r"\bor\b", r"どちら", r"どれ", r"または"])
        substantive_rights = has(text, LEGAL_STRONG)
        financial_approval = has(text, [r"\bbudget", r"\bspend", r"\bpurchas", r"\bpay\b", r"\bbuy\b", r"予算", r"購入"])
        irreversible = has(text, IRREVERSIBLE)
        # Creative selection questions stay creative even if the writer adds "strategy".
        creative_selection = re.search(
            r"\b(?:which|what|prefer|choose|pick|select)\b.{0,100}\b(?:tag[ -]?lines?|slogans?|sub[ -]?lines?|subtitles?|headlines?|layouts?|colou?rs?|fonts?|designs?|images?|thumbnails?|wording|copy|titles?|hooks?|banner content)\b",
            text, re.I)
        creative_selection = creative_selection or re.search(
            r"\b(?:tag[ -]?lines?|slogans?|sub[ -]?lines?|subtitles?|headlines?|layouts?|colou?rs?|fonts?|banner content)\b.{0,100}\b(?:or|prefer|choose|drop|remove|keep|use)\b",
            text, re.I)
        creative_selection = creative_selection or re.search(
            r"(?:どの|どちらの|どれの).{0,20}(?:見出し|タグライン|キャッチコピー|スローガン|サブコピー|サブタイトル|レイアウト|配色|フォント|デザイン案)",
            text)
        if creative_selection and not substantive_rights:
            return "creative"
        if substantive_rights and not (choice and re.search(r"\b(?:prefer|looks better|do you like)\b", text, re.I)):
            return "legal"
        if financial_approval and not re.search(r"\b(?:prefer|looks better|do you like)\b", text, re.I):
            return "money"
        if irreversible:
            return "irreversible"
        return "creative"
    if has(text, LEGAL_STRONG):
        return "legal"
    if has(text, IRREVERSIBLE):
        return "irreversible"
    if has(text, MONEY):
        return "money"
    if has(text, STRATEGY):
        return "strategy"
    # No recognizable category: fail closed rather than trusting a label alone.
    return "creative"


def markdown_questions(text):
    """Read owner questions from a Markdown approval packet."""
    out = []
    in_section = False
    section_level = 0
    for raw in text.splitlines():
        line = raw.strip()
        h = re.match(r"^(#{1,6})\s+(.*)", line)
        if h:
            level, title = len(h.group(1)), h.group(2)
            is_owner = re.search(r"(?:owner|decision|questions?|approval).*(?:question|decision|approval|owner)|(?:questions?|decisions?|open questions).*(?:owner|approval)|^(?:open questions|questions|decisions needed)", title, re.I)
            if is_owner:
                in_section, section_level = True, level
                continue
            if in_section and level <= section_level:
                in_section = False
        direct = re.match(r"^(?:[-*]\s*)?(?:\*\*)?(?:question (?:for|to) (?:the )?owner|owner question|owner decision|needs owner decision)(?:\*\*)?\s*[:：]\s*(.*)", line, re.I)
        if direct:
            out.append(direct.group(1).strip())
        elif in_section and line and not h:
            item = re.sub(r"^(?:[-*+]|\d+[.)])\s+(?:\[[ xX]\]\s*)?", "", line).strip()
            if item and item.lower() not in ("none", "none.", "n/a", "no questions", "no questions."):
                out.append(item)
    return out


def collect(data, root, parse_yaml, errors):
    """Collect (source, question, declared category) from a manifest or packet."""
    found = []
    visited = set()

    def add_questions(value, source):
        if value is None or value == []:
            return
        if isinstance(value, (str, dict)):
            value = [value]
        if not isinstance(value, list):
            errors.append("%s must be a list of questions." % source)
            return
        for i, item in enumerate(value, 1):
            where = "%s[%d]" % (source, i)
            if isinstance(item, str) and item.strip():
                found.append((where, item.strip(), None))
            elif isinstance(item, dict):
                # A nested mapping is supported as category -> questions? Keep one question per item.
                text = item.get("question") or item.get("text") or item.get("prompt")
                if isinstance(text, str) and text.strip():
                    if item.get("category") in ("finished_creative", "final_approval"):
                        found.append((where, text.strip(), item))
                        continue
                    if item.get("category") == "strategy" and "stage" in item and not all(
                            _present(item.get(k)) for k in ("stage", "recommendation", "reason")):
                        errors.append("%s needs a strategic recommendation and reason." % where)
                        continue
                    if isinstance(item.get("category"), dict):
                        errors.append("%s has a malformed category." % where)
                        continue
                    opts = item.get("options")
                    if isinstance(opts, list) and opts:
                        text = text + " Options: " + " | ".join(str(o) for o in opts)
                    found.append((where, text.strip(), item.get("category")))
                else:
                    errors.append("%s has no readable question." % where)
            else:
                errors.append("%s is not a readable question." % where)

    def read_packet(p, source):
        if isinstance(p, dict):
            if p.get("path"):
                p = p["path"]
            else:
                walk(p, source)
                return
        if isinstance(p, list):
            for x in p:
                read_packet(x, source)
            return
        if not isinstance(p, str) or not p.strip():
            errors.append("%s does not name a packet." % source)
            return
        path = Path(p)
        if not path.is_absolute():
            path = Path(root) / path
        try:
            key = str(path.resolve())
            if key in visited:
                return
            visited.add(key)
            text = path.read_text(encoding="utf-8")
        except OSError as e:
            errors.append("Cannot read approval packet %s: %s" % (p, e))
            return
        try:
            if path.suffix.lower() in (".md", ".markdown", ".txt"):
                add_questions(markdown_questions(text), str(p))
            else:
                import json
                parsed = json.loads(text) if path.suffix.lower() == ".json" else parse_yaml(text)
                walk(parsed, str(p))
        except Exception as e:
            errors.append("Cannot parse approval packet %s: %s" % (p, e))

    def walk(node, source):
        if isinstance(node, dict):
            for k, v in node.items():
                where = "%s.%s" % (source, k) if source else str(k)
                if k in QUESTION_KEYS:
                    add_questions(v, where)
                elif k in PACKET_KEYS:
                    if v is not None:
                        read_packet(v, where)
                elif isinstance(v, (dict, list)):
                    walk(v, where)
        elif isinstance(node, list):
            for i, v in enumerate(node):
                if isinstance(v, (dict, list)):
                    walk(v, "%s[%d]" % (source, i))

    walk(data, "")
    return found, read_packet


def evaluate(data, root, parse_yaml, packets=()):
    errors, classified = [], []
    found, read_packet = collect(data, root, parse_yaml, errors)
    # Standalone packets are read through a synthetic manifest.
    for p in packets or ():
        extra = evaluate({"approval_packet": str(Path(p).resolve())}, root, parse_yaml)
        classified.extend(extra[1])
        errors.extend(extra[0])
    for where, question, declared in found:
        if isinstance(declared, dict):
            try:
                validator = finished_choice if declared["category"] == "finished_creative" else approval_request
                classified.append(validator(declared, question, where))
            except ValueError as error:
                errors.append("%s: %s" % (where, error))
            continue
        if declared is not None and str(declared).strip().lower() not in ALLOWED + ("creative",):
            errors.append("%s has unknown category %r. Use strategy, money, legal, irreversible, or creative." % (where, declared))
            continue
        category = classify(question, declared)
        classified.append({"field": where, "question": question, "category": category})
        if category == "creative":
            errors.append("%s is a creative question for the owner: %s. %s" % (where, question, FIX))
    stages = [q["stage"].strip().casefold() for q in classified if q["category"] == "finished_creative"]
    if len(set(stages)) != len(stages):
        errors.append("Combine all finished alternatives for each stage in one choice, including attached packets.")
    actions = [q["action"] for q in classified if q["category"] == "final_approval"]
    if "pay" in actions and actions.count("pay") > 1:
        errors.append("Group the total estimated spend and limit in one request.")
    if stages and (actions or any(q["category"] in ("money", "irreversible") for q in classified)):
        errors.append("Keep the finished choice separate from a later request to act.")
    return errors, classified
