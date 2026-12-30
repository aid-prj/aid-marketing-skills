"""Run the documented notebook entry and check its exact image handoff."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


class Notebook(unittest.TestCase):
    def test_render_then_display_each_file(self):
        notes = (ROOT / "docs/run-evidence.md").read_text(encoding="utf-8")
        helper = notes.split("```python\n", 1)[1].split("```", 1)[0]
        source = notes.split("## Offline PNG renderer\n")[1].split("```python\n")[1].split("```")[0]
        ns = {"__name__": "sheet"}
        exec(source, ns)
        exec(helper, ns)
        files = []
        ns["display_sheet"] = lambda path: files.append(path.read_bytes())
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "a.png"
            saved = Path(tmp) / "b.png"
            sheet = dict(title="T", fields=[["K", "V"]], source="S",
                         reason="R", rejected="X", impact="I", credit="C")
            ns["render_and_display"](out, sheet)
            with Image.open(out) as png:
                png.verify()
            Image.new("RGB", (10, 10), "white").save(saved)
            ns["render_and_display"](saved)
            self.assertEqual(files, [out.read_bytes(), saved.read_bytes()])
