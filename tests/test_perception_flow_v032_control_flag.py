"""Regression tests: only the documented boolean control flag is accepted.

Objective: a control item can never be laundered through another flag key or a non-boolean value.
Generic invented data only.
"""
import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"
RENDER = ROOT / "skills/perception-flow-model/template/render_sheet.py"
sys.path.insert(0, str(ROOT / "tests"))
from test_perception_flow_v030 import build_v030_fixture, run_full  # noqa: E402


class ControlFlagTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v032_control_flag_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.count = 0

    def fixture(self):
        self.count += 1
        d = self.tmp / str(self.count)
        d.mkdir()
        return build_v030_fixture(d), d

    def run_both(self, fx, d):
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        fx["lock_path"].write_text(json.dumps(fx["lock"], ensure_ascii=False), encoding="utf-8")
        c = run_full(fx)
        sheet = d / "sheet.json"
        sheet.write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        # The read-aloud record holds evidence keys the drawing schema does
        # not take. Only project the complete, valid-flag case for drawing.
        # Invalid flag tests still pass the original input through unchanged.
        if getattr(self, "draw_full_sheet", False):
            rendered = json.loads((RENDER.parent / "sheet-data.example.json").read_text(encoding="utf-8"))
            rendered.update(lang="ja", date=fx["rpanel"]["locked_at"].split()[0])
            for row in [rendered["frame"], *rendered["states"], *rendered["stimuli"]]:
                row.update({k: k for k in row})
            for row, original in zip(rendered["stimuli"], fx["sheet"]["stimuli"], strict=True):
                row["stimulus"] = original["stimulus"]
            sheet.write_text(json.dumps(rendered, ensure_ascii=False), encoding="utf-8")
        render = subprocess.run(
            [sys.executable, str(RENDER), str(sheet), str(d / "never.png"),
             "--candidates", str(fx["cand_path"]), "--record", str(fx["rec_path"]),
             "--lock", str(fx["lock_path"])],
            capture_output=True, text=True)
        return c.returncode, c.stdout + c.stderr, render.returncode, render.stdout + render.stderr

    def add_copy(self, fx, flags):
        pool = fx["candidates_pool"][2]["candidates"]
        item = copy.deepcopy(pool[1])
        item["id"] = "ctl_3"
        item.update(flags)
        pool.append(item)
        return item

    def assert_invalid(self, fx, d):
        code, out, rcode, rout = self.run_both(fx, d)
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_FLAG_INVALID", out)
        self.assertEqual(rcode, 1, rout)
        self.assertIn("CONTROL_FLAG_INVALID", rout)
        self.assertFalse((d / "never.png").exists())

    def test_s5_shaped_string_flag_fails(self):
        fx, d = self.fixture()
        item = self.add_copy(fx, {"control": "True"})
        winner = fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner.update({"candidate_id": "ctl_3", "text": item["text"]})
        fx["record"]["stimuli"][2]["stimulus"] = item["text"]
        fx["sheet"]["stimuli"][2]["stimulus"] = item["text"]
        self.assert_invalid(fx, d)

    def test_s6_shaped_alternative_key_fails(self):
        fx, d = self.fixture()
        self.add_copy(fx, {"is_control": True})
        winner = fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner["candidate_id"] = "ctl_3"
        self.assert_invalid(fx, d)

    def test_other_invalid_flags_fail_in_every_location(self):
        flags = [
            {"isControl": True}, {"control_item": True}, {"Control": True},
            {"is_control": False}, {"control": "false"}, {"control": 1},
            {"control": 0}, {"control": None}, {"control": []}, {"control": {}},
        ]
        for flag in flags:
            with self.subTest(flag=flag):
                fx, d = self.fixture()
                self.add_copy(fx, flag)
                self.assert_invalid(fx, d)
        for location in ("record", "sheet", "winner", "lock", "blind"):
            with self.subTest(location=location):
                fx, d = self.fixture()
                target = {
                    "record": fx["record"]["stimuli"][2],
                    "sheet": fx["sheet"]["stimuli"][2],
                    "winner": fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2],
                    "lock": fx["lock"],
                    "blind": fx["record"]["blind_reaction_pretest"]["busy_one_read"][2],
                }[location]
                target["control_item"] = True
                self.assert_invalid(fx, d)

    def test_dedicated_control_list_requires_explicit_true(self):
        fx, d = self.fixture()
        item = copy.deepcopy(fx["candidates_pool"][2]["candidates"][1])
        item["id"] = "ctl_3"
        fx["sheet"]["controls"] = [item]
        self.assert_invalid(fx, d)

    def test_form_check_rejects_invalid_flag(self):
        fx, d = self.fixture()
        fx["sheet"]["stimuli"][2]["is_control"] = True
        p = d / "form.json"
        p.write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(CHECKER), "--form", str(p)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("CONTROL_FLAG_INVALID", r.stdout + r.stderr)

    def test_true_and_false_boolean_flags_still_work(self):
        self.draw_full_sheet = True
        fx, d = self.fixture()
        ctl = copy.deepcopy(fx["candidates_pool"][2]["candidates"][1])
        ctl.update({"id": "ctl_3", "control": True, "text": "別の校正用の文。"})
        fx["candidates_pool"][2]["candidates"].append(ctl)
        winner_candidate = fx["candidates_pool"][2]["candidates"][0]
        winner_candidate["control"] = False
        fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]["candidate_id"] = winner_candidate["id"]
        fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": winner_candidate["id"]}]
        code, out, rcode, rout = self.run_both(fx, d)
        self.assertEqual(code, 0, out)
        self.assertNotIn("CONTROL_FLAG_INVALID", out + rout)
        self.assertNotIn("CONTROL_ITEM_SELECTED", out + rout)
        self.assertEqual(rcode, 2 if "No module named 'playwright'" in rout else 0, rout)

        if rcode == 0:
            self.assertTrue((d / "never.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
            (d / "never.png").rename(d / "accepted.png")
        fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": "ctl_3"}]
        code, out, rcode, rout = self.run_both(fx, d)
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)
        self.assertEqual(rcode, 1, rout)
        self.assertIn("CONTROL_ITEM_SELECTED", rout)
        self.assertFalse((d / "never.png").exists())


if __name__ == "__main__":
    unittest.main()
