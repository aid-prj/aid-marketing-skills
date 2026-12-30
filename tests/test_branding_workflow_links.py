"""Check the live templates and the handoff between planning and creative work."""
import json
from pathlib import Path
import re
from runpy import run_path
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
FLOW = SKILLS / "perception-flow-model"
BRIEF = SKILLS / "marketing-brief"


class BrandingWorkflow(unittest.TestCase):
    def test_market_and_target_rows(self):
        directory = SKILLS / "brand-holotype-model/template"
        for name in ("brand-holotype-sheet.html", "chat-sheet.html"):
            html = (directory / name).read_text(encoding="utf-8")
            for field in ("category_market", "benefit_market", "brand_target", "promotion_target"):
                self.assertIn("." + field, html, (name, field))

    def test_flow_and_transition_order(self):
        data = json.loads((FLOW / "template/sheet-data.example.json").read_text(encoding="utf-8"))
        self.assertEqual(len(data["states"]), 8)
        self.assertEqual(len(data["stimuli"]), 7)
        self.assertEqual(set(data["frame"]), {
            "brand", "campaign", "strategy", "area", "purpose", "objective", "target", "learning"})
        labels = ["現状", "課題認知", "興味", "購入", "第一印象", "使用体験", "愛着", "発信"]
        for name in ("perception-flow-sheet.html", "chat-sheet.html"):
            html = (FLOW / "template" / name).read_text(encoding="utf-8")
            self.assertIn(",".join(json.dumps(s, ensure_ascii=False) for s in labels), html)
            for field in ("ID／版", "期間", "学習の目的", "知覚刺激", "メディア／媒体", "KPI"):
                self.assertIn(field, html, (name, field))
        changes = (FLOW / "references/writing-stimuli.md").read_text(encoding="utf-8")
        for n, a, b in zip("①②③④⑤⑥⑦", labels, labels[1:]):
            self.assertIn(f"| {n} {a} → {b} |", changes)

    def test_companion_as_distributed(self):
        check = run_path(str(BRIEF / "scripts/check_creative_brief_v4.py"))["check"]
        text = (BRIEF / "assets/creative-brief-template.md").read_text(encoding="utf-8")
        values = {
            "Status": "draft", "Flow version": "v1", "Stimulus number": "⑦",
            "Perception Flow Model transition": "g→h", "Final approval date": "planned: pending",
            "Launch date": "planned: pending",
        }
        for party in ("Agency", "Client"):
            values[party + " lead signature"] = values[party + " signed at"] = "pending"
        for label, value in values.items():
            text, count = re.subn("^" + re.escape(label) + r": <.*>$",
                                  label + ": " + value, text, flags=re.M)
            self.assertEqual(count, 1, label)
        serials = iter(range(100))
        draft = re.sub(r"<[^>\n]+>", lambda _: f"field-{next(serials)}", text)
        self.assertEqual(check(draft), ("DRAFT (approval pending)", []))
        self.assertTrue(check(draft, require_approved=True)[1])
        self.assertTrue(check(draft.replace("g→h", "a→b"))[1])
