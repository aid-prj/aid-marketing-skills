"""Regression tests for the Unicode-category control key and unique candidate ids.

Objective: a control can't win under any punctuation, spacing, case, symbol or invisible-character edit.
Generic invented data only.
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_perception_flow_v032_control_flag as flags  # noqa: E402


class ControlKeyTests(unittest.TestCase):
    setUp = flags.ControlFlagTests.setUp
    fixture = flags.ControlFlagTests.fixture
    run_both = flags.ControlFlagTests.run_both

    def select(self, control, edited, derived=None):
        fx, d = self.fixture()
        pool = fx["candidates_pool"][2]["candidates"]
        ctl = copy.deepcopy(pool[0])
        ctl.update({"id": "ctl_3", "control": True, "text": control})
        ren = copy.deepcopy(pool[0])
        ren.update({"id": "c3_9", "text": edited})
        if derived:
            ren["derived_from"] = derived
        pool.extend([ctl, ren])
        winner = fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]
        winner.update({"candidate_id": "c3_9", "text": edited})
        fx["record"]["stimuli"][2]["stimulus"] = edited
        fx["sheet"]["stimuli"][2]["stimulus"] = edited
        fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": "c3_9", "text": edited}]
        return self.run_both(fx, d)

    def base(self):
        fx, _ = self.fixture()
        return fx["candidates_pool"][2]["candidates"][0]["text"]

    def assert_refused(self, control, edited, derived=None):
        code, out, rcode, rout = self.select(control, edited, derived)
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)
        self.assertEqual(rcode, 1, rout)
        self.assertIn("CONTROL_ITEM_SELECTED", rout)

    def test_internal_comma_removed(self):
        b = self.base()
        self.assertIn("、", b)
        self.assert_refused(b, b.replace("、", "", 1))

    def test_internal_comma_changed(self):
        b = self.base()
        self.assert_refused(b, b.replace("、", "，", 1))

    def test_text_split_across_lines(self):
        b = self.base()
        self.assert_refused(b, b[:8] + "\n" + b[8:])

    def test_internal_space_inserted(self):
        b = self.base()
        self.assert_refused(b, b[:8] + " " + b[8:])

    def test_latin_case_changed(self):
        b = self.base()
        self.assert_refused(b.replace("入力", "AI入力", 1), b.replace("入力", "ai入力", 1))

    def test_trailing_emoji_added(self):
        b = self.base()
        self.assert_refused(b, b + "🙂")

    def test_zero_width_character_inserted(self):
        b = self.base()
        self.assert_refused(b, b[:4] + "\u200b" + b[4:])

    def test_duplicate_candidate_ids_fail(self):
        for mode in ("same box", "other box", "control", "selected"):
            with self.subTest(mode=mode):
                fx, d = self.fixture()
                pool = fx["candidates_pool"][2]["candidates"]
                dup = copy.deepcopy(pool[1])
                dup["id"] = pool[0]["id"]
                if mode == "control":
                    dup["control"] = True
                if mode == "other box":
                    fx["candidates_pool"][3]["candidates"].append(dup)
                else:
                    pool.append(dup)
                if mode == "selected":
                    fx["record"]["blind_reaction_pretest"]["candidate_selection"]["winners"][2]["candidate_id"] = dup["id"]
                code, out, rcode, rout = self.run_both(fx, d)
                self.assertEqual(code, 1, out)
                self.assertIn("CANDIDATE_ID_DUPLICATE", out)
                self.assertEqual(rcode, 1, rout)
                self.assertIn("CANDIDATE_ID_DUPLICATE", rout)

    def test_distinct_candidates_and_reworded_text_pass(self):
        fx, d = self.fixture()
        code, out, _, rout = self.run_both(fx, d)
        self.assertEqual(code, 0, out)
        self.assertNotIn("CANDIDATE_ID_DUPLICATE", out + rout)

        b = self.base()
        reworded = b.replace("を", "が", 1)
        self.assertNotEqual(b, reworded)

        # With a separate control present, a reworded text remains a new candidate.
        fx, d = self.fixture()
        pool = fx["candidates_pool"][2]["candidates"]
        ctl = copy.deepcopy(pool[1])
        ctl.update({"id": "ctl_3", "control": True, "text": "別の校正用の文。"})
        pool.append(ctl)
        code, out, _, rout = self.run_both(fx, d)
        self.assertEqual(code, 0, out)
        self.assertNotIn("CONTROL_ITEM_SELECTED", out + rout)

        code, out, _, rout = self.select(b, reworded)
        self.assertNotIn("CONTROL_ITEM_SELECTED", out + rout)
        self.assert_refused(b, reworded, derived="ctl_3")


if __name__ == "__main__":
    unittest.main()
