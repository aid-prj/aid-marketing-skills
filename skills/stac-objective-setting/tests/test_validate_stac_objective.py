"""Tests for validate_stac_objective.py.

Run from the skill folder:
    python3 -m unittest discover -s tests -v
"""
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SCRIPT = SKILL / "scripts" / "validate_stac_objective.py"
FIX = SKILL / "tests" / "fixtures"


def run(*paths):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, paths)], capture_output=True, text=True)


class ValidatorTests(unittest.TestCase):
    def test_every_fixture_named_pass_or_hold_passes(self):
        files = sorted(FIX.glob("pass_*.md")) + sorted(FIX.glob("hold_*.md"))
        self.assertGreaterEqual(len(files), 3)
        for f in files:
            with self.subTest(f.name):
                r = run(f)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_every_fixture_named_fail_fails(self):
        files = sorted(FIX.glob("fail_*.md"))
        self.assertGreaterEqual(len(files), 8)
        for f in files:
            with self.subTest(f.name):
                r = run(f)
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                self.assertIn("FAIL", r.stdout)

    def test_specific_failure_reasons_are_named(self):
        cases = {
            "fail_unlocked.md": "not locked before drafting",
            "fail_missing_layer.md": "missing layer 'Canonical Quadrant'",
            "fail_missing_anchor_level.md": "missing anchored level 3",
            "fail_inferred_no_reason.md": "gives no reason",
            "fail_multi_cta.md": "more than one Target CTA",
            "fail_after_release_test.md": "only after release",
            "fail_no_evidence_rule.md": "No evidence means 0",
            "fail_trace_contradiction.md": "marked not consistent",
        }
        for name, reason in cases.items():
            with self.subTest(name):
                self.assertIn(reason, run(FIX / name).stdout)

    def test_layers_out_of_order_fail(self):
        text = (FIX / "pass_good_declared.md").read_text(encoding="utf-8")
        lines = text.splitlines()
        i2 = next(i for i, l in enumerate(lines) if l.startswith("| 2 | Canonical Quadrant"))
        i3 = next(i for i, l in enumerate(lines) if l.startswith("| 3 | Brand Holotype Model"))
        lines[i2], lines[i3] = lines[i3], lines[i2]
        import tempfile, os
        fd, path = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        try:
            r = run(path)
            self.assertEqual(r.returncode, 1)
            self.assertIn("bottom-up order", r.stdout)
        finally:
            os.unlink(path)

    def test_mixed_batch_fails_if_any_fails(self):
        r = run(FIX / "pass_good_declared.md", FIX / "fail_unlocked.md")
        self.assertEqual(r.returncode, 1)

    def test_unreadable_file_exits_2(self):
        r = run(FIX / "does_not_exist.md")
        self.assertEqual(r.returncode, 2)

    def test_no_arguments_exits_2(self):
        r = run()
        self.assertEqual(r.returncode, 2)

    def test_template_with_placeholders_does_not_pass(self):
        import re
        tpl = (SKILL / "references" / "objective-template.md").read_text(encoding="utf-8")
        block = re.search(r"\x60\x60\x60markdown\n(.*?)\x60\x60\x60", tpl, re.S).group(1)
        import tempfile, os
        fd, path = tempfile.mkstemp(suffix=".md")
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(block)
        try:
            self.assertEqual(run(path).returncode, 1)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
