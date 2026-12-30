"""Regression tests: a control item never becomes a winner, selection or lock.

Objective: a control item can never become a winner, selection or lock, whatever it is renamed or re-punctuated to.
Generic invented data only.
"""
import copy
import importlib.util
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
RENDER = CHECKER.parents[1] / "template" / "render_sheet.py"
sys.path.insert(0, str(ROOT / "tests"))
from test_perception_flow_v030 import build_v030_fixture, run_full  # noqa: E402


class NormalisedControlTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v032_normalised_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.original = build_v030_fixture(self.tmp / self._fresh())["record"]["stimuli"][2]["stimulus"]

    def _fresh(self):
        self.count = getattr(self, "count", 0) + 1
        d = self.tmp / str(self.count)
        d.mkdir()
        return d

    def fixture(self):
        d = self._fresh()
        fx = build_v030_fixture(d)
        return fx, d

    def save(self, fx):
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        fx["lock_path"].write_text(json.dumps(fx["lock"], ensure_ascii=False), encoding="utf-8")

    def add_control(self, fx, text):
        pool = fx["candidates_pool"][2]["candidates"]
        ctl = copy.deepcopy(pool[0])
        ctl.update({"id": "ctl_3", "control": True, "text": text})
        pool.append(ctl)

    def select_copy(self, fx, text):
        pool = fx["candidates_pool"][2]["candidates"]
        ren = copy.deepcopy(pool[0])
        ren.update({"id": "c3_9", "text": text})
        ren.pop("control", None)
        pool.append(ren)
        w = fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        w["candidate_id"] = "c3_9"
        w["text"] = text
        fx["record"]["stimuli"][2]["stimulus"] = text
        fx["sheet"]["stimuli"][2]["stimulus"] = text

    def render(self, d, sheet, siblings=False):
        # A standalone directory proves the renderer reads controls embedded in the sheet.
        target = d if siblings else d / "standalone"
        target.mkdir(exist_ok=True)
        path = target / "render_input.json"
        path.write_text(json.dumps(sheet, ensure_ascii=False), encoding="utf-8")
        return subprocess.run([sys.executable, str(RENDER), str(path), str(target / "never.png")],
                              capture_output=True, text=True)

    def assert_control_refused(self, fx, d, control_text):
        self.save(fx)
        r = run_full(fx)
        out = r.stdout + r.stderr
        self.assertEqual(r.returncode, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)
        sheet = copy.deepcopy(fx["sheet"])
        sheet["controls"] = [{"id": "ctl_3", "control": True, "text": control_text}]
        rr = self.render(d, sheet)
        self.assertEqual(rr.returncode, 1, rr.stdout + rr.stderr)
        self.assertIn("CONTROL_ITEM_SELECTED", rr.stdout + rr.stderr)
        sibling = self.render(d, fx["sheet"], siblings=True)
        self.assertEqual(sibling.returncode, 1, sibling.stdout + sibling.stderr)
        self.assertIn("CONTROL_ITEM_SELECTED", sibling.stdout + sibling.stderr)
        self.assertFalse((d / "never.png").exists())

    def test_renamed_control_same_text_is_refused(self):
        fx, d = self.fixture()
        text = fx["record"]["stimuli"][2]["stimulus"]
        self.add_control(fx, text)
        self.select_copy(fx, text)
        self.assert_control_refused(fx, d, text)

    def test_punctuation_width_and_space_edits_are_refused(self):
        base = self.original
        self.assertTrue(base.endswith("。"))
        cases = [
            ("trailing punctuation removed", base, base[:-1]),
            ("surrounding punctuation added", base, "「" + base + "」"),
            ("full width to half width", base.replace("入力", "ＡＩ入力"), base.replace("入力", "AI入力")),
            ("half width to full width", base.replace("入力", "AI入力"), base.replace("入力", "ＡＩ入力")),
            ("spaces added", base, "　 " + base + "  "),
            ("internal spaces collapsed", base.replace("、", "、 "), base.replace("、", "、  　 ")),
            ("quotes normalised", "先に“条件”を入力した。" + base, "先に'条件'を入力した。" + base[:-1]),
            ("brackets normalised", "公開（条件）" + base, "公開(条件)" + base),
        ]
        for name, control, edited in cases:
            with self.subTest(name=name):
                fx, d = self.fixture()
                self.add_control(fx, control)
                self.select_copy(fx, edited)
                self.assert_control_refused(fx, d, control)

    def test_brackets_are_normalised(self):
        fx, d = self.fixture()
        control = "公開「条件」を入力した。" + self.original
        edited = "公開（条件）を入力した。" + self.original
        self.add_control(fx, control)
        self.select_copy(fx, edited)
        self.assert_control_refused(fx, d, control)

    def assert_id_only_control(self, fx, location):
        pool = fx["candidates_pool"][2]["candidates"]
        ctl = copy.deepcopy(pool[1])
        ctl.update({"id": "ctl_3", "control": True})
        ren = copy.deepcopy(pool[1])
        ren["id"] = "c3_9"
        pool.extend([ctl, ren])
        if location == "lock":
            fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": "c3_9"}]
        elif location == "winner":
            fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]["candidate_id"] = "c3_9"
        elif location == "final record":
            fx["record"]["stimuli"][2]["candidate_id"] = "c3_9"
        elif location == "final sheet":
            fx["sheet"]["stimuli"][2]["candidate_id"] = "c3_9"

    def test_lock_winner_and_final_ids_resolve_to_control_text(self):
        for location in ("lock", "winner", "final record", "final sheet"):
            with self.subTest(location=location):
                fx, d = self.fixture()
                self.assert_id_only_control(fx, location)
                self.save(fx)
                r = run_full(fx)
                out = r.stdout + r.stderr
                self.assertEqual(r.returncode, 1, out)
                self.assertIn("CONTROL_ITEM_SELECTED", out)
                rr = self.render(d, fx["sheet"], siblings=True)
                self.assertEqual(rr.returncode, 1, rr.stdout + rr.stderr)
                self.assertIn("CONTROL_ITEM_SELECTED", rr.stdout + rr.stderr)

    def test_external_selection_id_resolves_to_control_text(self):
        fx, d = self.fixture()
        self.assert_id_only_control(fx, "winner")
        self.save(fx)
        sel = d / "selection.json"
        sel.write_text(json.dumps({"winners": [{"id": 3, "candidate_id": "c3_9"}]}), encoding="utf-8")
        r = run_full(fx, extra=("--selection", str(sel)))
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("CONTROL_ITEM_SELECTED: selection", r.stdout + r.stderr)

    def test_unresolved_candidate_id_fails(self):
        for with_control in (False, True):
            for location in ("lock", "winner", "record", "sheet"):
                with self.subTest(with_control=with_control, location=location):
                    fx, d = self.fixture()
                    if with_control:
                        self.add_control(fx, "別の校正用の文。")
                    if location == "lock":
                        fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": "missing_candidate"}]
                    elif location == "winner":
                        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]["candidate_id"] = "missing_candidate"
                    elif location == "record":
                        fx["record"]["stimuli"][2]["candidate_id"] = "missing_candidate"
                    else:
                        fx["sheet"]["stimuli"][2]["candidate_id"] = "missing_candidate"
                    self.save(fx)
                    r = run_full(fx)
                    out = r.stdout + r.stderr
                    self.assertEqual(r.returncode, 1, out)
                    self.assertIn("CANDIDATE_ID_UNRESOLVED", out)
                    self.assertIn("missing_candidate", out)

    def test_resolved_noncontrol_ids_and_distinct_text_pass(self):
        fx, d = self.fixture()
        pool = fx["candidates_pool"][2]["candidates"]
        self.add_control(fx, "別の校正用の文。")
        cid = pool[0]["id"]
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]["candidate_id"] = cid
        fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": cid}]
        self.save(fx)
        r = run_full(fx)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        rr = self.render(d, fx["sheet"], siblings=True)
        self.assertNotIn("CONTROL_ITEM_SELECTED", rr.stdout + rr.stderr)
        self.assertNotIn("CANDIDATE_ID_UNRESOLVED", rr.stdout + rr.stderr)

    def test_checker_and_renderer_share_one_normalisation(self):
        renderer = RENDER.read_text(encoding="utf-8")
        self.assertIn("check_stimulus_read_aloud.py", renderer)
        self.assertIn("prepare_controls", renderer)
        spec = importlib.util.spec_from_file_location("pf_normalise_test", str(CHECKER))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        norm = mod.normalise_control_text
        self.assertEqual(norm("  「ＡＢＣ   テスト。」  "), "abcテスト")
        self.assertEqual(norm("a［b］‘c’"), norm("a(b)\"c\""))
        self.assertNotEqual(norm("同じ文。"), norm("少し違う文。"))


if __name__ == "__main__":
    unittest.main()
