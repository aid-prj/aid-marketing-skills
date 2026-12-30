"""Keep one matched comparison and each filled page in the actual first reply."""
from base64 import b64decode
from importlib.util import find_spec
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import call, patch

from PIL import Image

from creative_fixture import attach_comparison
from test_check_preflight import record
from scripts.preflight_reply import clean, show_first_reply


class FirstReply(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name)
        self.data = record()
        rows = self.data["preflight"]["rounds"][-1]
        self.draft = "\n\n".join(row["text"] for row in rows)
        self.data.update(frameworks=["X", "Y"], pictures={"X": "x.png", "Y": "y.png"},
                         delivery=dict(verdict="V", original_label="O", why="W",
                                       labels={i: i for i in "ABC"}, pick_label="P",
                                       notes={"X": "M", "Y": "N"}, next="D"))
        for n, filename in enumerate(self.data["pictures"].values()):
            image = Image.new("RGB", (30, 30), "white")
            image.putpixel((n, 0), (0, 0, 0))
            image.save(self.folder / filename)
        attach_comparison(self.data, self.folder)
        self.paths = [self.folder / filename for filename in ("board.png", "x.png", "y.png")]

    def test_all_pages_in_checked_order(self):
        with patch("scripts.preflight_reply._emit_png") as emit:
            result = show_first_reply(self.data, self.folder, self.draft)
            self.assertEqual(emit.call_args_list, [call(path) for path in self.paths])
            self.assertEqual([part.split("](sandbox:")[1][:-1] for part in result.split("\n\n")
                              if part.startswith("![")], list(map(str, self.paths)))
            with self.assertRaises(ValueError):
                show_first_reply(self.data, self.folder, self.draft, result.replace("![Z]", "[Z]"))

    def test_one_failed_result_never_suppresses_other_pages(self):
        with patch("scripts.preflight_reply._emit_png", side_effect=[None, OSError("X"), None]) as emit:
            with self.assertRaisesRegex(ValueError, "x.png"):
                show_first_reply(self.data, self.folder, self.draft)
            self.assertEqual(emit.call_args_list, [call(path) for path in self.paths])

    def test_internal_status_stays_out_of_public_notes_and_attributions(self):
        with self.assertRaises(ValueError):
            clean("専用の画像検査は実施できていません")
        self.data["preflight"]["rounds"][-1][0]["trace"]["D"]["change"] = "layout tests not run"
        with patch("scripts.preflight_reply._emit_png"), self.assertRaisesRegex(ValueError, "private"):
            show_first_reply(self.data, self.folder, self.draft)

    @unittest.skipUnless(find_spec("IPython"), "requires notebook runtime")
    def test_text_only_first_attempt_recovers_the_exact_png_without_duplicate_output(self):
        from IPython.core.interactiveshell import InteractiveShell
        from IPython.utils.capture import capture_output
        from scripts.render_chat_sheet import display_sheet

        InteractiveShell.instance()
        def preview(path):
            if path == self.paths[1]:
                print(path)
            else:
                display_sheet(path)

        with patch("scripts.render_chat_sheet.display_sheet", side_effect=preview):
            with capture_output() as emitted:
                show_first_reply(self.data, self.folder, self.draft)
        self.assertEqual(emitted.stdout, "")
        self.assertEqual(len(emitted.outputs), len(self.paths))
        for actual, expected in zip(emitted.outputs, self.paths):
            self.assertEqual(set(actual.data), {"image/png"})
            self.assertEqual(b64decode(actual.data["image/png"]), expected.read_bytes())
