import contextlib
import copy
import importlib.util
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


pf = load("gate_gaps_perception_fixtures", ROOT / "tests" / "test_perception_flow_stimuli.py")
gate = load("gate_gaps_dispatch", ROOT / "skills" / "delegation-and-release-quality-check" / "scripts" / "aid_dispatch_gate.py")


class PerceptionFlowGateGapsTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        # Four skeptical readers and no other reader are moved by box 3 only in part:
        # six readers in total are reached or softened.
        self.record, self.sheet = pf.record(judgments={3: {j: "other" for j in (5, 7, 8, 9)}})
        self.record["maker"] = "sheet-maker"
        self.record["risk_tier"] = "B"
        (self.dir / "judgement.md").write_text("Independent judgement: 8/10.\n", encoding="utf-8")
        (self.dir / "reader.md").write_text("I would check the brakes.\n", encoding="utf-8")
        x = self.record["stimuli"][2]
        self.record["panel_overrides"] = [{
            "box": 3,
            "stimulus": x["stimulus"],
            "target": x["to"],
            "original_score": 6,
            "floor": 7,
            "reason": "The original panel judged a previous target.",
            "independent_judgement": {
                "reviewer": "independent-reviewer",
                "reviewer_role": "non-maker",
                "file": "judgement.md",
                "score": 8,
            },
            "reader_read": {
                "reader_kind": "ai_proxy_fresh_context",
                "read_by_role": "non-maker",
                "file": "reader.md",
                "quotes": ["I would check the brakes."],
            },
        }]

    def run_all(self, public=False):
        values = {
            "record.json": self.record,
            "sheet.json": self.sheet,
            "panel.json": pf.panel(),
        }
        for name, value in values.items():
            (self.dir / name).write_text(json.dumps(value), encoding="utf-8")
        args = [str(self.dir / "record.json"), str(self.dir / "sheet.json"), "--panel", str(self.dir / "panel.json")]
        outputs = {}
        for name, prefix in (("default", []), ("show", ["--show"])):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = pf.mod.main(["checker"] + prefix + args)
            outputs[name] = (code, out.getvalue())
        rep = gate.Report("manifest")
        manifest = {
            "deliverable": {"type": "brief", "public_facing": public, "maker": "sheet-maker"},
            "perception_flow_packet": {
                "record_path": "record.json",
                "sheet_path": "sheet.json",
                "panel_path": "panel.json",
            },
        }
        gate.check_perception_flow_show(rep, manifest, str(self.dir), "show", lambda p, root: os.path.join(root, p))
        outputs["dispatch"] = (1 if rep.missing else 0, "\n".join([m for _, m in rep.missing] + rep.warnings))
        return outputs

    def assert_all(self, ok, text=None):
        for name, (code, output) in self.run_all().items():
            with self.subTest(mode=name):
                self.assertEqual(code, 0 if ok else 1, output)
                if text:
                    self.assertIn(text, output)

    def test_one_point_miss_overridden_with_both_records(self):
        original = copy.deepcopy(self.record["stimuli"][2]["responses"])
        self.assert_all(True, "OVERRIDDEN panel score 6/10")
        self.assertEqual(self.record["stimuli"][2]["responses"], original)

    def test_override_refused_for_larger_miss_or_missing_evidence(self):
        base = copy.deepcopy(self.record)
        for missing in ("independent_judgement", "reader_read"):
            with self.subTest(missing=missing):
                self.record = copy.deepcopy(base)
                del self.record["panel_overrides"][0][missing]
                self.assert_all(False, "PANEL_OVERRIDE_REFUSED")
        self.record = copy.deepcopy(base)
        response = self.record["stimuli"][2]["responses"][0]
        response.update(judgment="other", **{"pass": False})
        self.record["panel_overrides"][0]["original_score"] = 5
        self.assert_all(False, "only a miss of 1 point or less")

    def test_override_refused_when_record_maker_is_missing(self):
        del self.record["maker"]
        self.assert_all(False, "PANEL_OVERRIDE_REFUSED")
        self.assert_all(False, "record.maker is required")

    def set_proxy(self):
        self.record["real_reader_reaction"]["reader_kind"] = "ai_proxy_fresh_context"

    def test_fresh_context_proxy_accepted_for_internal_work(self):
        self.set_proxy()
        self.assert_all(True)

    def test_fresh_context_proxy_refused_for_public_tier_a(self):
        self.set_proxy()
        self.record["risk_tier"] = "A"
        result = self.run_all()
        for mode in ("show", "dispatch"):
            self.assertEqual(result[mode][0], 1, result)
            self.assertIn("AI_PROXY_TIER_A_REFUSED", result[mode][1])
        # The dispatch manifest decides that the work is public even if the record says internal.
        self.record["risk_tier"] = "B"
        code, output = self.run_all(public=True)["dispatch"]
        self.assertEqual(code, 1, output)
        self.assertIn("[AI_PROXY_TIER_A_REFUSED]", output)

    def test_foundation_sheets_need_no_marketing_brief(self):
        def brief_errors(deliverable):
            rep = gate.Report("manifest")
            manifest = {"deliverable": deliverable}
            gate.check_marketing_brief(
                rep, manifest, deliverable["type"], str(self.dir), "show",
                lambda p, root: os.path.join(root, p), required_flag=True,
            )
            return "\n".join(m for _, m in rep.missing)

        for sheet in ("perception-flow-model", "brand-holotype-model"):
            with self.subTest(sheet=sheet):
                self.assertEqual(brief_errors({"type": "brief", "public_facing": False, "foundation_sheet": sheet}), "")
        for deliverable in (
            {"type": "article", "public_facing": True},
            {"type": "article", "public_facing": False, "foundation_sheet": "perception-flow-model"},
            {"type": "brief", "public_facing": False},
        ):
            with self.subTest(deliverable=deliverable):
                self.assertIn("MARKETING_BRIEF_MISSING", brief_errors(deliverable))


if __name__ == "__main__":
    unittest.main()
