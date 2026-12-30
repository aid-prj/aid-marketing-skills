"""Regression tests for perception-flow-model v0.2.32 control items.

Objective: a known past item calibrates the panel without becoming a candidate.
Generic invented data only.
"""
import copy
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

PAST_TEXT = "某社では、今回は私は新しい量子化用語を使うことができる。なぜでしょうか?"
CLAIM_TEXT = "Could a hidden company name appear here?"


def reactions(count, kind="intended_shift"):
    out = []
    for k in range(1, 11):
        yes = k <= count
        out.append({
            "persona": f"S{k:02d} screened reader",
            "paraphrase": "A known earlier item.",
            "understood": True,
            "reaction_words": "That earlier item moved me." if yes else "Clear enough.",
            "quote": "A known earlier item.",
            "reacted": yes,
            "reaction_level": 3 if yes else 0,
            "reaction_type": kind if yes else "none",
        })
    return out


class ControlItemTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v032_control_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.fx = build_v030_fixture(self.tmp)

    @property
    def blind(self):
        return self.fx["record"]["blind_reaction_pretest"]

    def add_control(self):
        c = {
            "id": "ctl_3",
            "control": True,
            "mechanism": "past anecdote",
            "statement_form": "checkable_statement",
            "text": PAST_TEXT,
        }
        self.fx["candidates_pool"][2]["candidates"].append(copy.deepcopy(c))
        self.blind["busy_one_read"].append({
            "id": 3,
            "control": True,
            "control_id": "ctl_3",
            "stimulus": PAST_TEXT,
            "statement_form": "checkable_statement",
            "readers": reactions(9),
        })
        return c

    def save(self):
        fx = self.fx
        fx["rec_path"].write_text(json.dumps(fx["record"], ensure_ascii=False), encoding="utf-8")
        fx["sheet_path"].write_text(json.dumps(fx["sheet"], ensure_ascii=False), encoding="utf-8")
        fx["cand_path"].write_text(json.dumps({"boxes": fx["candidates_pool"]}, ensure_ascii=False), encoding="utf-8")
        fx["lock_path"].write_text(json.dumps(fx["lock"], ensure_ascii=False), encoding="utf-8")
        fx["blind_only_path"].write_text(json.dumps({"blind_reaction_pretest": self.blind}, ensure_ascii=False), encoding="utf-8")

    def run_check(self):
        self.save()
        r = run_full(self.fx)
        return r.returncode, r.stdout + r.stderr

    def test_control_candidate_and_extra_boxes_skip_lints(self):
        c = self.add_control()
        box = {"id": "ctl_box", "control": True, "stimulus": PAST_TEXT,
               "statement_form": "checkable_statement", "responses": reactions(2)}
        self.fx["record"]["stimuli"].append(copy.deepcopy(box))
        self.fx["sheet"]["stimuli"].append({"control": True, "stimulus": PAST_TEXT})
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        for lint in ("STIMULUS_NARRATION", "GENERAL_CLAIM_IN_EVENT_BOX", "COMPANY_NAME_HIDDEN", "LEXICON_BACKSTOP"):
            self.assertNotIn(lint, out)

        # An unflagged item with different text still runs the ordinary lints.
        self.fx["candidates_pool"][2]["candidates"][-1]["control"] = False
        self.fx["candidates_pool"][2]["candidates"][-1]["text"] = PAST_TEXT + "また別の話です。"
        self.fx["candidates_pool"][2]["candidates"][-1]["id"] = "c3_8"
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("STIMULUS_NARRATION", out)
        self.assertTrue(c["control"])

    def test_control_in_form_check_skips_lints(self):
        items = copy.deepcopy(self.fx["sheet"]["stimuli"])
        items.append({"control": True, "id": "ctl_box", "stimulus": PAST_TEXT,
                      "statement_form": "checkable_statement"})
        path = self.tmp / "form.json"
        path.write_text(json.dumps({"stimuli": items}, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(CHECKER), "--form", str(path)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        items[-1]["control"] = False
        items[-1]["id"] = 3
        path.write_text(json.dumps({"stimuli": items}, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run([sys.executable, str(CHECKER), "--form", str(path)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_final_control_box_skips_lints_but_cannot_be_used(self):
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        x = self.fx["record"]["stimuli"][2]
        x.update({"control": True, "id": 3, "stimulus": PAST_TEXT, "statement_form": "checkable_statement"})
        self.fx["sheet"]["stimuli"][2].update({"control": True, "stimulus": PAST_TEXT,
                                              "statement_form": "checkable_statement"})
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        box_lines = "\n".join(l for l in out.splitlines() if "stimulus 3:" in l)
        for lint in ("STIMULUS_NARRATION", "GENERAL_CLAIM_IN_EVENT_BOX", "COMPANY_NAME_HIDDEN", "LEXICON_BACKSTOP", "stimulus 3: form:"):
            self.assertNotIn(lint, box_lines)
        self.assertIn("CONTROL_ITEM_SELECTED", out)

    def test_selected_control_fails(self):
        self.add_control()
        original = copy.deepcopy(self.blind["candidate_selection"]["winners"][2])
        self.blind["candidate_selection"]["winners"][2] = {"id": 3, "candidate_id": "ctl_3",
                                                           "text": original["text"],
                                                           **{k: v for k, v in original.items() if k != "text"}}
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)

        self.blind["candidate_selection"]["winners"][2] = {"id": 3, "text": PAST_TEXT}
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)

    def test_locked_control_fails(self):
        self.add_control()
        self.fx["lock"]["locked_stimuli"] = [{"id": 3, "candidate_id": "ctl_3"}]
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("CONTROL_ITEM_SELECTED", out)
        self.save()
        r = subprocess.run([sys.executable, str(CHECKER), "--blind-only", str(self.fx["blind_only_path"]),
                            "--lock", str(self.fx["lock_path"]), "--candidates", str(self.fx["cand_path"])],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("CONTROL_ITEM_SELECTED", r.stdout + r.stderr)

    def test_control_reactions_reported_as_panel_calibration(self):
        self.add_control()
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("panel calibration:", out)
        cal = "\n".join(l for l in out.splitlines() if l.startswith("panel calibration:"))
        self.assertIn("ctl_3", cal)
        self.assertIn("intended_shift 9", cal)
        self.assertIn("stimulus 3: blind reaction pretest intended_shift 6/10", out)
        self.save()
        r = subprocess.run([sys.executable, str(CHECKER), "--blind-only", str(self.fx["blind_only_path"]),
                            "--candidates", str(self.fx["cand_path"])], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("panel calibration:", r.stdout)

    def test_control_reactions_do_not_count_toward_floor(self):
        self.add_control()
        item = self.blind["busy_one_read"][2]
        # Five genuine shifts plus one control reaction cannot meet the floor of six.
        item["readers"][5] = dict(item["readers"][5], control_id="ctl_3")
        self.assertEqual(item["readers"][5]["reaction_type"], "intended_shift")
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("stimulus 3: intended_shift 5/10", out)
        self.assertIn("panel calibration:", out)

    def test_control_reactions_do_not_count_toward_agreement(self):
        self.add_control()
        clean_code, clean = self.run_check()
        self.assertEqual(clean_code, 0, clean)
        extra = dict(reactions(10)[0], control=True, control_id="ctl_3", reaction_type="none",
                     reacted=False, reaction_level=0)
        self.blind["busy_one_read"][2]["readers"].append(extra)
        code, out = self.run_check()
        self.assertEqual(code, 0, out)
        self.assertIn("maker vs blind intended_shift agreement 70/70 (100%)", out)
        self.assertIn("maker vs blind reaction agreement 70/70 (100%)", out)

    def test_controls_do_not_fill_candidate_pool(self):
        self.add_control()
        pool = self.fx["candidates_pool"][2]["candidates"]
        pool[:] = [c for c in pool if c.get("control")]
        code, out = self.run_check()
        self.assertEqual(code, 1, out)
        self.assertIn("CANDIDATE_POOL_MISSING", out)


if __name__ == "__main__":
    unittest.main()
