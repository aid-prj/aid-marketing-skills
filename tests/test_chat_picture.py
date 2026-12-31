"""Check image creation independently of the host's actual chat display."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "render_chat_sheet.py"


class ChatPicture(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.src = Path(folder.name) / "data.json"
        self.png = self.src.with_suffix(".png")
        self.data = dict(title="Test", fields=[["A", "B"], ["C", "D"]],
                         source="E", reason="F", rejected="G", impact="H")

    def render(self):
        self.src.write_text(json.dumps(self.data), encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(self.src), str(self.png)],
                              capture_output=True, text=True)

    def test_filled_image_does_not_prove_chat_delivery(self):
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        record = json.loads(result.stdout)
        self.assertEqual(record["fields"], 2)
        self.assertIn("unverified", record["next_step"])
        with Image.open(self.png) as image:
            self.assertEqual(image.format, "PNG")
            self.assertGreater(len(image.getcolors(maxcolors=512)), 1)
        original = self.png.read_bytes()
        self.assertNotEqual(self.render().returncode, 0)
        self.assertEqual(self.png.read_bytes(), original)

    def test_source_and_reason_are_drawn_on_the_picture(self):
        def draw(**change):
            self.png.unlink(missing_ok=True)
            self.data.update(change)
            result = self.render()
            self.assertEqual(result.returncode, 0, result.stderr)
            with Image.open(self.png) as image:
                return json.loads(result.stdout)["notes_shown"], image.size[1], image.tobytes()
        shown, height, pixels = draw()
        self.assertTrue(shown)
        for note in ("source", "reason", "rejected", "impact"):
            with self.subTest(note=note):
                before = self.data[note]
                self.assertNotEqual(draw(**{note: "XYZ"})[2], pixels)
                self.data[note] = before
        shown, short, _ = draw(show_notes=False)
        self.assertFalse(shown)
        self.assertLess(short, height)

    def test_offline_source_matches_and_runs_without_a_repository(self):
        notes = (SCRIPT.parents[1] / "docs" / "run-evidence.md").read_text(encoding="utf-8")
        section = notes.split("## Offline PNG renderer\n", 1)[1]
        source = section.split("```python\n", 1)[1].split("```", 1)[0]
        self.assertEqual(source, SCRIPT.read_text(encoding="utf-8"))
        offline = self.src.with_name(SCRIPT.name)
        offline.write_text(source, encoding="utf-8")
        self.src.write_text(json.dumps(self.data), encoding="utf-8")
        result = subprocess.run([sys.executable, offline.name, self.src.name, self.png.name],
                                cwd=self.src.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["fields"], len(self.data["fields"]))
        with Image.open(self.png, formats=["PNG"]) as picture:
            picture.verify()

    def test_chat_copy_keeps_every_pixel_and_never_overwrites(self):
        notes = (SCRIPT.parents[1] / "docs" / "run-evidence.md").read_text(encoding="utf-8")
        section = notes.split("### Recover a missing picture", 1)[1]
        code = section.split("```python\n", 1)[1].split("```", 1)[0]
        program = self.src.with_name("copy_page.py")
        program.write_text(code + "\nchat_copy('data.png', 'retry.png', 9, (220, 220, 220, 255))\n",
                           encoding="utf-8")
        original = Image.new("RGBA", (32, 48), (10, 20, 30, 255))
        original.putpixel((31, 47), (90, 80, 70, 50))
        original.save(self.png)
        untouched = self.png.read_bytes()
        def run():
            return subprocess.run([sys.executable, program.name], cwd=program.parent,
                                  capture_output=True, text=True)
        result = run()
        self.assertEqual(result.returncode, 0, result.stderr)
        out = program.with_name("retry.png")
        with Image.open(out) as copy:
            self.assertEqual(copy.size, (50, 66))
            self.assertEqual(copy.crop((9, 9, 41, 57)).tobytes(), original.tobytes())
        first = out.read_bytes()
        self.assertNotEqual(run().returncode, 0)
        self.assertEqual(out.read_bytes(), first)
        self.assertEqual(self.png.read_bytes(), untouched)

    def test_notebook_embeds_verified_bytes_and_rejects_blank_pages(self):
        from runpy import run_path
        from unittest.mock import Mock, patch
        show = run_path(str(SCRIPT))["display_sheet"]
        notebook = Mock()
        with patch.dict(sys.modules, {"IPython.display": notebook}):
            image = Image.new("RGB", (12, 12), "white")
            image.save(self.png)
            with self.assertRaises(ValueError):
                show(self.png)
            notebook.display.assert_not_called()
            image.putpixel((1, 1), (0, 0, 0))
            image.save(self.png)
            show(self.png)
            notebook.Image.assert_called_once_with(data=self.png.read_bytes(), format="png", embed=True)
            notebook.display.assert_called_once_with(notebook.Image.return_value)

    def drawn_lines(self, value, size=51):
        """The lines the renderer draws for one field value."""
        from runpy import run_path
        from unittest.mock import patch
        from PIL import ImageDraw
        drawn = []
        with patch.object(ImageDraw.ImageDraw, "text",
                          lambda _, xy, text, **kw: drawn.append((text, kw["font"].size))):
            run_path(str(SCRIPT))["render"](
                dict(self.data, fields=[["A", value]]), self.png)
        self.png.unlink()
        return [text for text, font_size in drawn if font_size == size]

    def test_lines_keep_numbers_whole_and_brackets_with_their_text(self):
        import re
        samples = [
            "Teams used it in 43.9% of cases (n=540) for ¥500,000 (guide price), don't split.",
            "全体の68.5%で（一部を含む）、費用は１，２００円（税込）。「違う」という声は2027年に10人。",
        ]
        try:
            self.drawn_lines(samples[1])
        except ValueError as exc:
            if "Missing glyph" in str(exc):
                samples.pop()  # no Japanese font on this machine
        starts = re.compile(r"[%％、。，．,.）)」』]")
        ends = re.compile(r"[（(「『¥]$")
        number = re.compile(r"\d[.,，]?$")
        rest = re.compile(r"[\d.,，%％円年人]")
        for sample in samples:
            # Shift the text along so every break point meets the right edge.
            for lead in range(45):
                value = "a" * lead + " " + sample
                with self.subTest(value=value):
                    lines = self.drawn_lines(value)
                    self.assertEqual("".join("".join(lines).split()), "".join(value.split()))
                    for line, following in zip(lines, lines[1:]):
                        self.assertIsNone(starts.match(following), lines)
                        self.assertIsNone(ends.search(line), lines)
                        self.assertFalse(number.search(line) and rest.match(following), lines)

    def test_text_wider_than_a_line_is_still_drawn_whole(self):
        for value in ("W" * 200 + ".", "1," * 90 + "1%", "(" * 90 + "a"):
            with self.subTest(value=value):
                self.assertEqual("".join(self.drawn_lines(value)), value)

    def test_empty_and_unfilled_fields(self):
        for fields in ([], [["A", ""]], [["A", "TBD"]], [["A"]]):
            with self.subTest(fields=fields):
                self.data["fields"] = fields
                self.assertNotEqual(self.render().returncode, 0)
                self.assertFalse(self.png.exists())

    def test_source_required(self):
        del self.data["source"]
        self.assertNotEqual(self.render().returncode, 0)
        self.assertFalse(self.png.exists())
