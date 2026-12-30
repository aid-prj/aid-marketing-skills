"""Regression tests: default and show paths reject undeclared 2021 state labels.

Generic invented fixtures only.
"""
import copy
import importlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"))
sys.path.insert(0, str(ROOT / "tests"))
from test_perception_flow_v030 import build_v030_fixture  # noqa: E402
from test_perception_flow_v03_0 import valid_v5_record  # noqa: E402

OLD = ["現状", "認知", "興味", "購入", "試用", "満足", "再購入", "発信"]
NEW = ["現状", "課題認知", "興味", "購入", "第一印象", "使用体験", "愛着", "発信"]
CODE = "LEGACY_LABELS_UNDECLARED"


class TestLegacyLabels(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_legacy_labels_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fx = build_v030_fixture(self.tmp)

    def run_check(self, record_changes=None, sheet_changes=None, show=False):
        fx = self.fx
        record = copy.deepcopy(fx["record"])
        sheet = copy.deepcopy(fx["sheet"])
        record.update(copy.deepcopy(record_changes or {}))
        sheet.update(copy.deepcopy(sheet_changes or {}))
        fx["rec_path"].write_text(json.dumps(record, ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(sheet, ensure_ascii=False), encoding="utf-8")
        cmd = [
            sys.executable, str(CHECKER), *(["--show"] if show else []),
            str(fx["rec_path"]), str(fx["sheet_path"]),
            "--panel", str(fx["panel_path"]),
            "--voc", str(fx["voc_path"]),
            "--reaction-panel", str(fx["rpanel_path"]),
            "--lock", str(fx["lock_path"]),
            "--candidates", str(fx["cand_path"]),
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def cases(self):
        states = [{"name": n} for n in OLD]
        stimuli = copy.deepcopy(self.fx["record"]["stimuli"])
        for i, st in enumerate(stimuli):
            st["from_stage"] = OLD[i]
            st["to_stage"] = OLD[i + 1]
        return [
            ("record states", {"states": states}, None),
            ("sheet states", None, {"states": states}),
            ("state labels", {"state_labels": OLD}, None),
            ("stimulus stages", {"stimuli": stimuli}, None),
            ("older version", {"pfm_version": "0.2.32", "states": states}, None),
            ("false declaration", {"legacy_variant": False, "states": states}, None),
            ("string declaration", {"legacy_variant": "true", "states": states}, None),
        ]

    def test_default_path_rejects_undeclared_legacy_labels(self):
        for name, rec, sheet in self.cases():
            with self.subTest(name=name):
                code, out = self.run_check(rec, sheet)
                self.assertEqual(code, 1, out)
                self.assertIn(CODE, out)

    def test_show_checker_rejects_undeclared_legacy_labels(self):
        for name, rec, sheet in self.cases():
            with self.subTest(name=name):
                code, out = self.run_check(rec, sheet, show=True)
                self.assertEqual(code, 1, out)
                self.assertIn(CODE, out)

    def test_declared_legacy_variant_passes(self):
        states = [{"name": n} for n in OLD]
        full = valid_v5_record()
        full["v5_states"] = OLD
        full["build_order"] = {
            "step2_anchors": ["現状", "興味", "購入", "再購入"],
            "step3_bridges": ["満足", "発信", "試用", "認知"],
        }
        cases = [
            ({"states": states, "legacy_variant": True}, None),
            (None, {"states": states, "legacy_variant": True}),
            ({**full, "legacy_variant": True}, None),
        ]
        for i, (rec, sheet) in enumerate(cases):
            for show in (False, True):
                with self.subTest(case=i, show=show):
                    code, out = self.run_check(rec, sheet, show=show)
                    self.assertEqual(code, 0, out)
                    self.assertNotIn(CODE, out)

    def test_current_labels_and_consumer_prose_pass(self):
        stimuli = copy.deepcopy(self.fx["record"]["stimuli"])
        for i, st in enumerate(stimuli):
            st["from_stage"] = NEW[i]
            st["to_stage"] = NEW[i + 1]
        states = [{"name": n, "perception": "購入後の満足を感じて、また試用したい"} for n in NEW]
        for show in (False, True):
            with self.subTest(show=show):
                code, out = self.run_check({"states": states, "stimuli": stimuli}, show=show)
                self.assertEqual(code, 0, out)


class TestLegacyLabelsShowGate(unittest.TestCase):
    def setUp(self):
        gate_tests = ROOT / "skills/delegation-and-release-quality-check/tests"
        for p in (gate_tests, gate_tests.parent / "scripts"):
            if str(p) not in sys.path:
                sys.path.insert(0, str(p))
        module = importlib.import_module("test_perception_flow_show_gate")
        self.gate = module.PerceptionFlowShowGateTests(methodName="test_valid_perception_flow_packet_passes")
        self.gate.setUp()
        self.addCleanup(self.gate.doCleanups)

    def show(self):
        self.gate.attach()
        return self.gate.show()

    def test_show_gate_rejects_undeclared_legacy_labels(self):
        self.gate.record["states"] = [{"name": n} for n in OLD]
        self.gate.sheet["state_labels"] = list(OLD)
        rep = self.show()
        messages = "\n".join(msg for _, msg in rep.missing)
        self.assertIn("[PF_CHECK_FAILED]", messages.replace("PF_CHECK_FAILED", "[PF_CHECK_FAILED]"), rep.missing)
        self.assertIn(CODE + ": record.states", messages, rep.missing)
        self.assertIn(CODE + ": sheet.state_labels", messages, rep.missing)

    def test_show_gate_accepts_declared_legacy_variant(self):
        self.gate.record["states"] = [{"name": n} for n in OLD]
        self.gate.sheet["state_labels"] = list(OLD)
        self.gate.record["legacy_variant"] = True
        rep = self.show()
        self.assertEqual(rep.missing, [])

    def test_show_gate_accepts_current_labels(self):
        self.gate.record["states"] = [{"name": n} for n in NEW]
        rep = self.show()
        self.assertEqual(rep.missing, [])


if __name__ == "__main__":
    unittest.main()
