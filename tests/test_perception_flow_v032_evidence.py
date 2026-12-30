"""Regression tests for perception-flow-model v0.2.32 evidence ids and transitions files.

Objective: prove each event box shows its required evidence, and read every
transitions file that exists or fail loudly. Generic invented data only.
"""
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
from test_perception_flow_v030 import build_v030_fixture, run_full  # noqa: E402

FENCE = chr(96) * 3


class EvidenceAndTransitionsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v032_evidence_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fx = build_v030_fixture(self.tmp)

    def clear_box(self, n=3):
        for item in (self.fx["record"]["stimuli"][n - 1], self.fx["sheet"]["stimuli"][n - 1],
                     self.fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][n - 1]):
            item.pop("evidence_id", None)
            item.pop("evidence_span", None)

    def set_box(self, field, value, n=3, candidate_only=False):
        targets = [self.fx["candidates_pool"][n - 1]["candidates"][0]]
        if not candidate_only:
            targets += [self.fx["record"]["stimuli"][n - 1], self.fx["sheet"]["stimuli"][n - 1],
                        self.fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][n - 1]]
        for item in targets:
            if value is None:
                item.pop(field, None)
            else:
                item[field] = value

    def run_check(self, extra=()):
        fx = self.fx
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        r = run_full(fx, extra=extra)
        return r.returncode, r.stdout + r.stderr

    def winner(self, n=3):
        return self.fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][n - 1]

    def test_japanese_text_with_english_description_passes(self):
        tr = self.fx["record"]["blind_reaction_pretest"]["transitions"][2]
        self.assertEqual(tr["required_evidence"][0]["id"], "box-3-e1")
        self.assertTrue(tr["required_evidence"][0]["description"].isascii())
        code, out = self.run_check()
        self.assertEqual(code, 0, out)

    def test_missing_span_fails(self):
        self.set_box("evidence_span", None)
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("EVIDENCE_SPAN_MISSING", out)

    def test_unselected_candidate_missing_span_fails(self):
        self.fx["candidates_pool"][2]["candidates"][1].pop("evidence_span", None)
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("stimulus 3 candidate 2: EVIDENCE_SPAN_MISSING", out)

    def test_span_not_in_text_fails(self):
        self.set_box("evidence_span", "この文は本文にない")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("EVIDENCE_SPAN_NOT_FOUND", out)

    def test_unknown_evidence_id_fails(self):
        self.set_box("evidence_id", "box-4-e1")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("EVIDENCE_ID_UNKNOWN", out)

    def test_selected_candidate_without_judgement_fails(self):
        self.winner().pop("evidence_judgement", None)
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("EVIDENCE_JUDGEMENT_MISSING", out)

    def test_negative_judgement_fails(self):
        self.winner()["evidence_judgement"]["verdict"] = "FAIL"
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("EVIDENCE_JUDGEMENT_NEGATIVE", out)

    def test_description_substring_is_not_a_substitute(self):
        x = self.fx["record"]["stimuli"][2]
        self.fx["record"]["blind_reaction_pretest"]["transitions"][2]["required_evidence"] = x["observed_event"]
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("REQUIRED_EVIDENCE_MISSING", out)

    def transitions_file(self, content):
        path = self.tmp / "transitions.md"
        path.write_text(content, encoding="utf-8")
        return path

    def test_fenced_json_transitions_parse(self):
        tr = self.fx["record"]["blind_reaction_pretest"].pop("transitions")
        body = json.dumps({"transitions": tr}, ensure_ascii=False, indent=2)
        path = self.transitions_file("# Transitions\n\n" + FENCE + "json\n" + body + "\n" + FENCE + "\n")
        code, out = self.run_check(("--transitions", str(path)))
        self.assertEqual(code, 0, out)

    def test_unparseable_transitions_file_fails_loudly(self):
        self.fx["record"]["blind_reaction_pretest"].pop("transitions")
        for content in ("# Transitions\n\nNo transition entries here.\n",
                        FENCE + "json\n{not valid json}\n" + FENCE + "\n",
                        FENCE + "json\n{\"transitions\": []}\n" + FENCE + "\n"):
            with self.subTest(content=content):
                path = self.transitions_file(content)
                code, out = self.run_check(("--transitions", str(path)))
                self.assertNotEqual(code, 0, out)
                self.assertIn("TRANSITIONS_UNPARSED", out)

    def test_legacy_numbered_and_table_transitions_still_read(self):
        tr = self.fx["record"]["blind_reaction_pretest"]["transitions"]
        body = json.dumps(tr, ensure_ascii=False)
        path = self.transitions_file(FENCE + "json\n" + body + "\n" + FENCE + "\n")
        code, out = self.run_check(("--transitions", str(path)))
        self.assertEqual(code, 0, out)
        lines = "\n".join(f"{t['id']}. {t['from']} -> {t['to']}" for t in tr)
        path = self.transitions_file(lines + "\n")
        code, out = self.run_check(("--transitions", str(path)))
        self.assertNotIn("TRANSITIONS_UNPARSED", out)
        self.assertNotIn("BLIND_TRANSITIONS_MISSING", out)
        self.assertIn("REQUIRED_EVIDENCE_MISSING", out)


if __name__ == "__main__":
    unittest.main()
