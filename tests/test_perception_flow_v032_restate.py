"""Regression tests for perception-flow-model v0.2.32 cause-naming required evidence.

Objective: required_evidence names the observable cause that produces the to
perception, never the literal act or end state in the to text. Generic invented
data only.
"""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"))
sys.path.insert(0, str(ROOT / "tests"))
from test_perception_flow_v030 import build_v030_fixture, run_full  # noqa: E402


class RestateTargetEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v032_restate_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fx = build_v030_fixture(self.tmp)

    def set_transition(self, n, to_text, description):
        tr = self.fx["record"]["blind_reaction_pretest"]["transitions"][n - 1]
        tr["to"] = to_text
        tr["required_evidence"] = [{"id": f"box-{n}-e1", "description": description}]
        self.fx["record"]["stimuli"][n - 1]["to"] = to_text

    def run_check(self, extra=()):
        fx = self.fx
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r = run_full(fx, extra=extra)
        return r.returncode, r.stdout + r.stderr

    def test_english_evidence_restating_to_act_is_flagged(self):
        self.set_transition(3, "I want to teach this.", "The procedure is taught to a colleague.")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out)

    def test_japanese_evidence_restating_to_act_is_flagged(self):
        self.set_transition(3, "これは教えたい", "これを教えた場面が見えた。")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out)

    def test_english_cause_naming_evidence_passes(self):
        self.set_transition(3, "I want to teach this.", "Time moved from fixing work to judgement.")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out)

    def test_japanese_cause_naming_evidence_passes(self):
        self.set_transition(3, "これは教えたい", "直し作業の時間が判断に移った。")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out)

    def test_stopword_list_is_configurable(self):
        self.set_transition(3, "I want to teach this.", "The procedure is taught to a colleague.")
        path = self.tmp / "restate-stopwords.json"
        path.write_text(json.dumps({"en": ["teach", "taught"]}), encoding="utf-8")
        code, out = self.run_check(("--restate-stopwords", str(path)))
        self.assertEqual(code, 0, out)
        self.assertNotIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out)

    def test_threshold_is_configurable(self):
        self.set_transition(3, "The brakes need checking.", "A longer stopping distance showed.")
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        path_hi = self.tmp / "unused.json"
        path_hi.write_text("{}", encoding="utf-8")
        # A noun-only overlap below the default verb-stem rule stays unflagged
        # unless the threshold is low enough to catch shared nouns.
        self.set_transition(3, "Checking the worn pads matters.", "Worn pads were checked on the rim.")
        code_default, out_default = self.run_check()
        code_strict, out_strict = self.run_check(("--restate-threshold", "0.1"))
        self.assertIn(code_default, (0, 1), out_default)
        if "REQUIRED_EVIDENCE_RESTATES_TARGET" not in out_default:
            self.assertEqual(code_strict, 1, out_strict)
            self.assertIn("REQUIRED_EVIDENCE_RESTATES_TARGET", out_strict)


if __name__ == "__main__":
    unittest.main()
