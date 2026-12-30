"""Recovery must preserve scope, earlier outputs and the release boundary."""
from copy import deepcopy
import sys
from pathlib import Path
import unittest
from test_creative_dispatch import CombinedGate as _Fixture
from scripts.recover_creative import redraw_sheets, recover_board
from scripts.check_creative import check
from scripts.check_preflight import check_preflight

setup = _Fixture.make_board
del _Fixture


class Recovery(unittest.TestCase):
    def setUp(self):
        setup(self)
        self.data["preflight"]["rounds"] = []
        self.c.pop("choice")

    def test_bad_capture_then_reflow_with_another_inspected_board(self):
        board = self.c["board"]
        lost = deepcopy(board)
        lost["examples"][0]["picture"] = "missing.png"
        moved = deepcopy(board)
        moved["brand"] += "2"
        emitted = []
        new, evidence = recover_board(self.data, self.folder, [lost, moved, board], emitted.append)
        self.assertEqual(len(emitted), 1)
        self.assertTrue(emitted[0].is_file())
        self.assertNotEqual(new["creative"]["image"], self.c["image"])
        self.assertNotIn("choice", new["creative"])
        self.assertEqual(evidence["receipt"], check(new, self.folder, "board")["receipt"])
        with self.assertRaises(ValueError):
            check(new, self.folder, "choose")
        self.c["choice"] = {"shown": True}
        with self.assertRaises(ValueError):
            recover_board(self.data, self.folder, [board], emitted.append)

    def test_redraw_only_failed_inputs_and_preserve_remaining_images(self):
        src = dict(title="F", fields=[["1", "未確認"], ["2", "AB" * 135]], source="S",
                   reason="R", rejected="X", impact="I",
                   theme=dict(bg="#ffffff", ink="#ffffff", reason="R"))
        emitted = []
        import subprocess
        if not subprocess.check_output(["fc-list", ":lang=ja"]).strip():
            # A machine without Japanese fonts must fail visibly rather than
            # emit unreadable glyphs. Exercise the same reflow in its own script.
            bad, errors = redraw_sheets(self.data, self.folder, {"F":src}, emitted.append)
            self.assertNotIn("F", bad["pictures"])
            self.assertIn("Missing glyph", " ".join(errors["F"]))
            self.assertEqual(emitted, [])
            src = dict(src, fields=[["1", "unconfirmed"], ["2", "AB" * 135]])
        new, issues = redraw_sheets(self.data, self.folder, {"F":src}, emitted.append)
        self.assertFalse(issues)
        self.assertEqual(len(emitted), 1)
        self.assertEqual(new["pictures"]["G"], "b.png")
        self.assertNotEqual(new["pictures"]["F"], "a.png")
        self.assertTrue((self.folder / "a.png").is_file())
        self.assertIn("theme", src)
        partial, issues = redraw_sheets(self.data, self.folder, {"G":{}, "F":src}, emitted.append)
        self.assertNotIn("G", partial["pictures"])
        self.assertIn("G", issues)
        self.assertEqual(len(emitted), 2)

    def test_a_correctable_failure_cannot_be_finalized_after_two_attempts(self):
        from test_check_preflight import record, row
        obj = record()
        p = obj["preflight"]
        p.update(fixable=True, selected=None, preferred="E", hold="H")
        p["rounds"].append([row(i) for i in "DEF"])
        with self.assertRaisesRegex(ValueError, "Rebuild"):
            check_preflight(obj)
