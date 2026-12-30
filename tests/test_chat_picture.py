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
