"""Real working pictures, distinct from print approval and unchanged control checks."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_model_chat import prepare, reading_fields
sys.path.pop(0)

BRAND = ROOT / "skills/brand-holotype/template"
FLOW = ROOT / "skills/perception-flow/template"
CANVAS = shutil.which("node") and not subprocess.run(
    ["node", "-e", "require('@napi-rs/canvas')"], cwd=ROOT / "scripts", capture_output=True).returncode
JAPANESE = shutil.which("fc-list") and subprocess.check_output(["fc-list", ":lang=ja"]).strip()


def values(model):
    raw = (model / "sheet-data.example.json").read_text(encoding="utf-8")
    data = json.loads(raw.replace('""', '"Item"'))
    data["date"] = "2026-12-31"
    if model == BRAND:
        data.update(benefit="推定　項目", icon="未確認")
    else:
        data["lang"] = "en"
        data["frame"].update(brand="Unknown", target="Estimate: item")
        for row in data["stimuli"]:
            row.update(stimulus="Unknown", media="Unknown")
    return data


class WorkingPictures(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.source = Path(folder.name) / "input.json"
        self.out = Path(folder.name) / "picture.png"

    def draw(self, model, data, *flags, canvas_only=False):
        self.source.write_text(json.dumps(data), encoding="utf-8")
        cmd = [sys.executable, "-B"]
        if canvas_only:
            cmd.append("-S")
        return subprocess.run(cmd + [model / "render_sheet.py", self.source, self.out, *flags],
                              text=True, capture_output=True, timeout=90)

    def test_filling_does_not_change_input_or_lose_cells(self):
        for model, expected in ((BRAND, 15), (FLOW, 24)):
            data = values(model)
            if model == BRAND:
                data["equity"] = " "
                del data["personality"]
            else:
                data["stimuli"][-1].update(base=None, window="Last period")
                data["states"][-1]["perception"] = "Last perception"
            original = json.dumps(data)
            rows = list(reading_fields(prepare(model, data)))
            self.assertEqual(original, json.dumps(data))
            self.assertEqual(expected, len(rows))
            if model == BRAND:
                self.assertEqual(["未確認"] * 3, [v for _, v in rows[-4:-1]])
                self.assertIn("推定　項目", rows[-5])
            else:
                self.assertIn("Out of　Unknown", rows[-2][1])
                self.assertIn("Last period", rows[-2][1])
                self.assertIn("Last perception", rows[-1][1])
            with self.assertRaises(ValueError):
                prepare(model, {**data, "decisions": []})

    def test_preflight_holds_in_both_modes(self):
        for model, error in ((BRAND, "purpose_shown_because"), (FLOW, "CONTROL_ITEM_SELECTED")):
            data = values(model)
            if model == BRAND:
                data["taigi"]["purpose"] = "Purpose"
            else:
                data["stimuli"][0]["control"] = True
            for mode in ("--mobile", "--chat"):
                run = self.draw(model, data, mode)
                self.assertEqual(run.returncode, 1, run.stdout + run.stderr)
                self.assertIn(error, run.stdout)
                self.assertFalse(self.out.exists())

    @unittest.skipUnless(CANVAS, "Optional Canvas backend missing")
    def test_uncertainty_visible_in_working_layout_only(self):
        for model in (BRAND, FLOW):
            data = values(model)
            if model == BRAND:
                data["personality"] = "項目（仮案）"
            else:
                data["frame"]["campaign"] = "項目（仮案）"
            strict = self.draw(model, data, canvas_only=True)
            self.assertEqual(strict.returncode, 1, strict.stdout + strict.stderr)
            self.assertIn("uncertain value", strict.stdout)
            self.assertFalse(self.out.exists())
            pixels = []
            for change in (False, True):
                if change:
                    if model == BRAND:
                        data["icon"] = "推定　項目"
                    else:
                        data["frame"]["brand"] = "Estimate: item"
                run = self.draw(model, data, "--chat", canvas_only=True)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                with Image.open(self.out) as im:
                    self.assertEqual((im.format, im.size), ("PNG", (3508, 2480)))
                    pixels.append(im.convert("L").tobytes())
                self.out.unlink()
            self.assertTrue(pixels[0] != pixels[1], "Changed label never reached the picture")

    @unittest.skipUnless(JAPANESE, "Needs local fonts covering both model credits")
    def test_reflow_and_overflow_preserve_a_real_nonblank_png(self):
        for model in (BRAND, FLOW):
            data = values(model)
            if model == BRAND:
                data["benefit"] = "推定　" + "項目" * 200
            else:
                data["states"][0]["perception"] = "Estimate: " + "item " * 60
            for mode in ("--chat", "--mobile"):
                run = self.draw(model, data, mode)
                self.assertEqual(run.returncode, 0, run.stdout + run.stderr)
                with Image.open(self.out) as im:
                    self.assertEqual(im.format, "PNG")
                    self.assertGreater(im.width, im.height)
                    self.assertIsNone(im.getcolors(1))
                saved = self.out.read_bytes()
                self.assertNotEqual(self.draw(model, data, mode).returncode, 0)
                self.assertEqual(saved, self.out.read_bytes())
                self.out.unlink()
