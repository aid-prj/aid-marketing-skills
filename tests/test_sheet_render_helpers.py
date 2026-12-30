"""Tests for the two sheet render helpers.

These cover the checks that run before a browser is needed: missing arguments,
and refusing to overwrite an existing picture. A full render needs Playwright.
"""
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEETS = [
    os.path.join(ROOT, "skills", "perception-flow-model", "template", "render_sheet.py"),
    os.path.join(ROOT, "skills", "brand-holotype-model", "template", "render_sheet.py"),
]


def run(script, *args):
    return subprocess.run([sys.executable, script, *args], capture_output=True, text=True)


class SheetRenderHelpers(unittest.TestCase):
    def test_missing_arguments_prints_usage_and_fails(self):
        for script in SHEETS:
            r = run(script)
            self.assertNotEqual(r.returncode, 0, script)
            self.assertIn("render_sheet.py", r.stdout + r.stderr)

    def test_existing_output_is_not_overwritten(self):
        for script in SHEETS:
            with tempfile.TemporaryDirectory() as tmp:
                out = os.path.join(tmp, "sheet.png")
                open(out, "wb").write(b"old")
                data = os.path.join(tmp, "run.json")
                open(data, "w", encoding="utf-8").write("{}")
                r = run(script, data, out)
                self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("exists already", r.stdout + r.stderr)
                self.assertEqual(open(out, "rb").read(), b"old")


if __name__ == "__main__":
    unittest.main()
