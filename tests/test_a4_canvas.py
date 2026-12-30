"""The optional A4 fallback still uses the actual template and Python preflight."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def has_canvas():
    return shutil.which("node") and subprocess.run(
        ["node", "-e", "require('@napi-rs/canvas')"],
        cwd=ROOT / "scripts", capture_output=True).returncode == 0


class A4Fallback(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.directory = Path(temp.name)

    def sheet(self, kind):
        self.renderer = ROOT / "skills" / kind / "template" / "render_sheet.py"
        schema = self.renderer.with_name("sheet-data.example.json").read_text(encoding="utf8")
        data = json.loads(schema.replace('""', '"item"'))
        data.update(date="2026-12-30", theme={"reason": "Layout check"})
        if "stimuli" in data:
            data["lang"] = "en"
            for idx, row in enumerate(data["stimuli"]):
                row["stimulus"] = "Item " + str(idx)
        return data

    def run_record(self, data):
        source = self.directory / "run.json"
        source.write_text(json.dumps(data), encoding="utf8")
        self.out = self.directory / (self.renderer.parents[1].name + ".png")
        # Exclude site-packages so Playwright is unavailable even on a browser host.
        return subprocess.run([sys.executable, "-S", str(self.renderer), str(source), str(self.out)],
                              capture_output=True, text=True, timeout=65)

    def test_python_preflight_is_required(self):
        for kind, code in [("brand-holotype-model", "purpose_shown_because"),
                           ("perception-flow-model", "CONTROL_ITEM_SELECTED")]:
            with self.subTest(kind=kind):
                data = self.sheet(kind)
                if kind == "brand-holotype-model":
                    data["taigi"]["purpose"] = "Missing reason"
                else:
                    data["stimuli"][0]["control"] = True
                result = self.run_record(data)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn(code, result.stdout)
                self.assertFalse(self.out.exists())

    @unittest.skipUnless(has_canvas(), "Optional Node Canvas dependency unavailable")
    def test_invalid_and_valid_sheets(self):
        for kind in ("brand-holotype-model", "perception-flow-model"):
            with self.subTest(kind=kind):
                data = self.sheet(kind)
                result = self.run_record({**data, "decisions": []})
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertFalse(self.out.exists())
                result = self.run_record(data)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("Used local Canvas", result.stdout)
                with Image.open(self.out) as im:
                    self.assertEqual((im.format, im.size), ("PNG", (3508, 2480)))
                    low, high = im.convert("L").getextrema()
                    self.assertLess(low, high)
                original = self.out.read_bytes()
                self.assertNotEqual(self.run_record(data).returncode, 0)
                self.assertEqual(self.out.read_bytes(), original)

    @unittest.skipUnless(has_canvas(), "Optional Node Canvas dependency unavailable")
    def test_japanese_fields_change_the_actual_pixels(self):
        # A nonblank page of rules, headings and digits alone is a false positive.
        for kind in ("brand-holotype-model", "perception-flow-model"):
            with self.subTest(kind=kind):
                data = self.sheet(kind)
                if kind == "perception-flow-model":
                    data["lang"] = "ja"
                images = []
                for value in ("図面", "修理"):
                    if kind == "brand-holotype-model":
                        data["benefit"] = value
                    else:
                        data["states"][0]["behavior"] = value
                    result = self.run_record(data)
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                    with Image.open(self.out) as im:
                        images.append(im.convert("L").tobytes())
                    self.out.unlink()
                self.assertTrue(images[0] != images[1], "Changing a field had no visible effect")
