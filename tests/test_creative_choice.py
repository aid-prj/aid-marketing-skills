"""Exercise entry, wait, scoped delegation and fail-closed final delivery."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from PIL import Image
from creative_fixture import attach_comparison, check
from test_check_preflight import record
from scripts.check_creative import check_draft
from scripts.render_reference_board import render

ROOT = Path(__file__).resolve().parents[1]


class Creative(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.data = record()
        self.data.update(frameworks=["F", "G"], pictures={"F":"a.png", "G":"b.png"})
        for i, f in enumerate(self.data["pictures"].values()):
            img = Image.new("RGB", (40, 40), "white")
            img.putpixel((1, 1 + i), (4, 5, 6))
            img.save(self.dir / f)
        self.c = attach_comparison(self.data, self.dir)

    def check(self, stage="finish"):
        return check(self.data, self.dir, stage)

    def test_missing_records_can_never_reach_a_draft(self):
        for name in ("board", "strategy", "brand", "image", "reader", "placement", "choice"):
            val = self.c.pop(name)
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.check()
            self.c[name] = val
        del self.data["creative"]
        for extra in (["--preflight"], ["--available"], []):
            (self.dir/"r").write_text(json.dumps(self.data))
            (self.dir/"d").write_text("INPUT")
            run = subprocess.run([sys.executable, ROOT/"scripts/chat_reply.py", "r",
                                  "--images", ".", "--draft", "d", *extra],
                                 text=True, capture_output=True, cwd=self.dir)
            self.assertNotEqual(run.returncode, 0)
            self.assertNotIn("INPUT", run.stdout)

    def test_board_first_then_exactly_one_choice(self):
        with self.assertRaises(ValueError):
            self.check("board")
        del self.c["choice"]
        self.data["preflight"]["rounds"] = []
        first = self.check("board")
        self.assertEqual(first["message"].count("Q?"), 1)
        self.assertEqual(first["message"].count("!["), 3)
        self.assertEqual(first["message"].count("https://example.org/"), 2)
        with self.assertRaises(ValueError):
            self.check("choose")
        self.c["question"] = "Q? Q?"
        with self.assertRaises(ValueError):
            self.check("board")

    def test_selection_binds_reader_board_and_return_turn(self):
        good = self.c["choice"].copy()
        for bad in (dict(receipt="stale"), dict(shown=False), dict(selected=[]),
                    dict(selected=["C"]), dict(response=""), dict(source="unattended")):
            self.c["choice"] = {**good, **bad}
            with self.assertRaises(ValueError):
                self.check()
        self.c["choice"] = good
        self.c["reader"] += "2"
        with self.assertRaises(ValueError):
            self.check("choose")

    def test_automatic_path_still_requires_research_and_authority(self):
        for mode in ("delegated", "unattended"):
            (self.dir/"board.png").unlink()
            c = attach_comparison(self.data, self.dir, mode)
            self.assertEqual(len(self.check()["sources"]), 3)
            c["choice"]["selected"] = ["B"]
            with self.assertRaises(ValueError):
                self.check()
            c["choice"]["selected"] = ["A"]
            del c["delegation"]
            with self.assertRaises(ValueError):
                self.check()

    def test_reference_and_trace_cannot_be_skipped(self):
        p = self.data["preflight"]
        rows = p["rounds"][0]
        for field in ("opened", "inspected", "picture", "evidence", "fit", "balance",
                      "mechanism", "structure", "limits", "accessed", "url"):
            ref = self.c["board"]["examples"][0]
            value = ref.pop(field)
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.check()
            ref[field] = value
        for row in rows:
            v = row.pop("trace")
            with self.assertRaises(ValueError):
                self.check()
            row["trace"] = v
        rows[-1]["trace"]["D"]["ref"] = "B"
        with self.assertRaises(ValueError):
            self.check()
        rows[-1]["trace"]["D"]["ref"] = "A"
        p["samples"] = []
        with self.assertRaises(ValueError):
            self.check()

    def test_unknown_results_are_never_a_pass(self):
        self.c["choice"]["selected"] = ["B"]
        p = self.data["preflight"]
        for row in p["rounds"][0]:
            row["trace"]["D"]["ref"] = "B"
        self.c["provisional"] = "G"
        with self.assertRaises(ValueError):
            self.check()
        p.update(selected=None, hold="G")
        self.check()

    def test_nonreview_and_different_stage(self):
        rows = self.data.pop("preflight")["rounds"][0]
        self.c.update(options=rows, preferred="A", recommendation="A", next="N")
        draft = "\n\n".join(r["text"] for r in rows)
        out = check_draft(self.data, self.dir, draft)
        self.assertEqual(out.count("![Z]"), 1)
        self.assertNotIn("Q?", out)
        self.assertEqual(out.count("example.org/A"), 4)
        with self.assertRaises(ValueError):
            check_draft(self.data, self.dir, draft, out.replace("example.org/A",""))
        self.c["stage"] = "new"
        with self.assertRaises(ValueError):
            self.check()

    def test_different_reference_picture_requires_refresh(self):
        (self.dir/"refA.png").write_bytes((self.dir/"a.png").read_bytes())
        with self.assertRaises(ValueError):
            self.check()


    def test_foundations_are_independent_of_research_without_authorizing_a_draft(self):
        from unittest.mock import patch
        from scripts.check_creative import present_foundations
        self.data.pop("creative")
        with patch("scripts.render_chat_sheet.display_sheet") as show:
            lines = present_foundations(self.data, self.dir)
            self.assertEqual([c.args[0].name for c in show.call_args_list], ["a.png", "b.png"])
            self.assertEqual(len(lines), 2)
            with self.assertRaises(ValueError):
                self.check()
            show.reset_mock()
            (self.dir / "a.png").unlink()
            with patch("builtins.print") as output, self.assertRaises(ValueError):
                present_foundations(self.data, self.dir)
            output.assert_called_once_with(lines[1])
            self.assertEqual(show.call_args.args[0].name, "b.png")

    def test_actual_board_message_needs_every_picture_and_link(self):
        from unittest.mock import patch
        from scripts.check_creative import present_board
        del self.c["choice"]
        self.data["preflight"]["rounds"] = []
        with patch("scripts.render_chat_sheet.display_sheet") as show:
            result = present_board(self.data, self.dir)
            self.assertEqual([c.args[0].name for c in show.call_args_list], ["a.png", "b.png", "board.png"])
            for bad in (result["message"].replace("![Z]", "[Z]"),
                        result["message"].replace("https://example.org/A", ""),
                        result["message"] + "\nQ?"):
                with self.assertRaises(ValueError):
                    present_board(self.data, self.dir, bad)
            show.reset_mock()
            show.side_effect = [ValueError("preview"), None, None]
            with self.assertRaisesRegex(ValueError, "preview"):
                present_board(self.data, self.dir)
            self.assertEqual(show.call_count, 3)

    def test_the_maker_cannot_pick_for_a_reachable_person(self):
        self.c["mode"] = "agency"
        self.c["choice"]["source"] = "agency"
        with self.assertRaisesRegex(ValueError, "person picks"):
            self.check()

    def test_user_can_delegate_on_the_choice_turn(self):
        self.c["choice"].update(source="delegated", response="D", automatic_note="N")
        self.assertIn("N", self.check()["notes"])
        self.c["choice"]["selected"] = ["B"]
        with self.assertRaises(ValueError):
            self.check()

    def test_missing_images_in_partial_delivery_never_unlock_copy(self):
        d = self.data
        d.pop("creative")
        (self.dir / "record").write_text(json.dumps(d))
        (self.dir / "new").write_text("NEW")
        for mode in ("--available", "--preflight"):
            r = subprocess.run([sys.executable, ROOT / "scripts/chat_reply.py", "record",
                                "--images", ".", "--draft", "new", mode], cwd=self.dir,
                               text=True, capture_output=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertNotIn("NEW", r.stdout)


class Reach(unittest.TestCase):
    def test_each_skill_and_chain(self):
        from scripts.check_skill_size import ENTRY
        for p in (ROOT/"skills").glob("*/SKILL.md"):
            text = p.read_bytes()
            self.assertTrue(text.partition(b"\n---\n")[2].startswith(ENTRY), p)
            self.assertEqual(text.count(ENTRY), 1, p)
        router = (ROOT/"docs/Marketer_Problem_Spectrum_Chain_Router_v6.md").read_text()
        import re
        routes = re.findall(r"(?ms)^### Chain (\d+)\b(.*?)(?=^##|\Z)", router)
        self.assertEqual([int(n) for n,_ in routes],list(range(1,22)))
        for n,section in routes:
            self.assertIn("creative-decisions.md", section, n)
