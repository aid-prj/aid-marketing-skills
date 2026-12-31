"""Every slide template can be filled and drawn, and a slide that can't be read is refused."""
import copy, json, pathlib, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
RENDER = ROOT / "scripts" / "render_slide.py"
sys.path.insert(0, str(ROOT / "scripts"))

BASE = {"lang": "en", "kind": "Test output", "title": "A short title", "brand": "Test", "date": "2000-01-01"}
LAYOUTS = {
    "statement": {"statement": "One sentence.", "boxes": [["Box", "Words"]]},
    "boxes": {"boxes": [["One", "Words"], ["Two", "Words"]]},
    "table": {"table": {"head": ["Item", "Finding"], "rows": [["A", "B\nC"]]}},
    "flow": {"steps": [["First", "Words"], ["Then", "Words"]]},
    "map": {"map": {"x": {"low": "Low", "high": "High"}, "y": {"low": "Low", "high": "High"},
                    "points": [{"name": "Us", "x": 3, "y": 3, "role": "now"}, {"name": "Aim", "x": 8, "y": 8, "role": "aim"}]}},
}

try:
    import render_slide
except ImportError:  # Pillow isn't installed
    render_slide = None


class Templates(unittest.TestCase):
    def test_every_template_names_a_layout(self):
        found = sorted(ROOT.glob("skills/*/template/slide*.json"))
        self.assertGreater(len(found), 90)
        for path in found:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertIn(data.get("layout"), LAYOUTS, path)
            self.assertIn("templates/slide.md", data.get("_fill", ""), path)


@unittest.skipIf(render_slide is None, "needs Pillow")
class Drawing(unittest.TestCase):
    def run_one(self, data):
        with tempfile.TemporaryDirectory() as folder:
            source, out = pathlib.Path(folder, "slide.json"), pathlib.Path(folder, "slide.png")
            source.write_text(json.dumps(data), encoding="utf-8")
            done = subprocess.run([sys.executable, "-B", str(RENDER), str(source), str(out)], capture_output=True, text=True)
            return done, out.exists()

    def test_each_layout_draws(self):
        for layout, parts in LAYOUTS.items():
            done, saved = self.run_one(dict(BASE, layout=layout, takeaway="", **copy.deepcopy(parts)))
            self.assertEqual(done.returncode, 0, layout + done.stderr)
            self.assertTrue(saved, layout)

    def test_too_full_is_refused(self):
        data = dict(BASE, layout="boxes", boxes=[["Box", "too many words " * 300]])
        done, saved = self.run_one(data)
        self.assertNotEqual(done.returncode, 0)
        self.assertFalse(saved)
        self.assertIn("Shorten", done.stderr)

    def test_mixed_language_and_placeholders_are_refused(self):
        self.assertTrue(render_slide.check(dict(BASE, layout="boxes", boxes=[["Box", "日本語の文"]])))
        self.assertTrue(render_slide.check(dict(BASE, layout="boxes", boxes=[["Box", "TBD"]])))


if __name__ == "__main__":
    unittest.main()
