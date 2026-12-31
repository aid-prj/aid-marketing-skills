"""Shared chat-only validation and mobile reading view for the two model templates.

The model entry points run their own purpose and control checks first. Preserve
the verified input, all field positions, the supplied theme and the model credit.
"""
from datetime import date
import json
from pathlib import Path
import re


def prepare(here, data):
    """Preserve the full schema. Make blanks explicit only on the working copy."""
    schema = json.loads((here / "sheet-data.example.json").read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Expected a filled model object")
    if "lang" in schema and data.get("lang") not in ("en", "ja"):
        raise ValueError("Choose ja or en")
    if date.fromisoformat(data.get("date", "")).isoformat() != data["date"]:
        raise ValueError("Use YYYY-MM-DD for the creation date")
    if "theme" in data:
        schema["theme"] = {}
    if isinstance(data.get("taigi"), dict) and "purpose" in data["taigi"]:
        schema["taigi"].update(purpose="", purpose_shown_because="")
    unknown = "Unknown" if data.get("lang") == "en" else "未確認"

    def fill(expected, value, path):
        if path == "sheet.theme" and isinstance(value, dict):
            return value
        if isinstance(expected, dict):
            if not isinstance(value, dict) or value.keys() - expected.keys():
                raise ValueError(f"{path}: keep the fields in the original schema")
            return {k: fill(v, value.get(k), f"{path}.{k}") for k, v in expected.items()}
        if isinstance(expected, list):
            if not isinstance(value, list) or len(value) != len(expected):
                raise ValueError(f"{path}: expected {len(expected)} rows")
            return [fill(e, v, f"{path}[{i}]") for i, (e, v) in enumerate(zip(expected, value))]
        if value is None or isinstance(value, str) and not value.strip():
            return unknown
        if not isinstance(value, str) or re.search(r"[〈〉]|\b(?:TBD|TODO)\b|^[\-–.…?？]+$", value.strip(), re.I):
            raise ValueError(f"{path}: enter a value or an explicit unknown")
        return value

    filled = fill(schema, data, "sheet")
    for row in filled.get("stimuli", []):
        stimulus = row["stimulus"].strip()
        if stimulus == row["media"].strip() and not re.fullmatch(
                r"未確認|未判定|不明|未定|unknown|not assessed|unconfirmed", stimulus, re.I):
            raise ValueError("Keep each stimulus distinct from its medium")
    return filled


def reading_fields(data):
    """Return the ordered model fields. Never use internal review notes as content."""
    if "taigi" in data:
        yield ["ブランド名", data["brand"]]
        yield ["作成日", data["date"]]
        for label in ("Purpose", "Vision", "Mission", "Value", "Role"):
            if label.lower() in data["taigi"]:
                yield ["大義 / " + label, data["taigi"][label.lower()]]
        for group, labels in (
            ("market", ("製品カテゴリー市場", "ベネフィット市場")),
            ("target", ("ブランド・ターゲット", "プロモーション・ターゲット")),
        ):
            for label, value in zip(labels, data[group].values()):
                yield [label, value]
        for key, label in (("benefit", "ベネフィット"), ("equity", "エクイティ"),
                           ("personality", "パーソナリティ"), ("icon", "アイコン"),
                           ("function_performance", "機能・性能")):
            yield [label, data[key]]
        return

    en = data["lang"] == "en"
    yield ["Made on" if en else "作成日", data["date"]]
    frame = (("Brand name", "Campaign", "Strategy", "Area", "Purpose", "Objective",
              "Target population", "Learning purpose") if en else
             ("ブランド名", "キャンペーン名", "戦略", "地域", "目的", "目的（数で）", "対象となる人たち", "学習の目的"))
    for label, value in zip(frame, data["frame"].values()):
        yield [label, value]
    states = (("Current state", "Problem recognition", "Interest", "Purchase", "First impression",
               "Usage experience", "Attachment", "Advocacy") if en else
              ("現状", "課題認知", "興味", "購入", "第一印象", "使用体験", "愛着", "発信"))
    labels = (("Behavior", "Perception", "Perceptual stimulus", "KPI", "Out of", "Period", "Media")
              if en else ("行動", "パーセプション（認識）", "知覚刺激", "KPI（確認指標）", "分母", "期間", "メディア／媒体"))
    for i, (name, row) in enumerate(zip(states, data["states"])):
        content = [f"{l}　{v}" for l, v in zip(labels[:2], row.values())]
        yield [f"{i + 1}. {name}", "\n".join(content)]
        if i < len(data["stimuli"]):
            content = [f"{l}　{v}" for l, v in zip(labels[2:], data["stimuli"][i].values())]
            yield [f"{'①②③④⑤⑥⑦'[i]} {name} → {states[i+1]}", "\n".join(content)]


def mobile(data, out, cause):
    from render_chat_sheet import render

    en = data.get("lang") == "en"
    if "taigi" in data:
        title = "ブランド・ホロタイプ・モデル"
        credit = ("Brand Holotype Model：音部大輔 (Daisuke Otobe), Coup Marketing Company　"
                  "『The Art of Marketing マーケティングの技法』（宣伝会議、2021年）に基づく")
    else:
        title = "Perception Flow® Model" if en else "パーセプションフロー・モデル"
        credit = ("Perception Flow® Model (ver. 5.0 standard form): 音部大輔 (Daisuke Otobe), Coup Marketing Company. "
                  "The Art of Branding : beyond Marketing ブランディングの文法 (宣伝会議, 2026), chart 4-1, pp. 166-167" if en else
                  "パーセプションフロー・モデル（ver. 5.0 標準型）：音部大輔 (Daisuke Otobe), Coup Marketing Company　"
                  "『The Art of Branding : beyond Marketing ブランディングの文法』（宣伝会議、2026年）図表4-1、pp. 166-167")
    draft = data.get("reader_test_stamp") or ("Draft" if en else "下書き")
    sheet = dict(title=title + "\n" + draft, credit=credit,
                 fields=list(reading_fields(data)), theme=data.get("theme"),
                 source="Input sheet", reason=cause, rejected="Omitting or shrinking fields",
                 impact="Reading view only. Keep print validation and approvals open.",
                 show_notes=False)
    result = render(sheet, Path(out))
    print(json.dumps(result, ensure_ascii=False))
