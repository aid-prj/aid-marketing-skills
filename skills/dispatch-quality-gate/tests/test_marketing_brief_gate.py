"""Tests for the marketing brief check in aid_dispatch_gate.py (dispatch-quality-gate v2.2.0)."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SKILL_DIR = TESTS.parent
SCRIPT = SKILL_DIR / "scripts" / "aid_dispatch_gate.py"
FIX = TESTS / "fixtures"
VERSIONS = FIX / "versions.json"
BRIEFS = SKILL_DIR.parent / "marketing-brief" / "tests" / "fixtures"


def run_gate(manifest, stage="show", extra=()):
    cmd = [sys.executable, str(SCRIPT), str(manifest), "--stage", stage, "--versions-file", str(VERSIONS), *extra]
    return subprocess.run(cmd, capture_output=True, text=True)


class MarketingBriefGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="mb_gate_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def copy(self, name, version="2.0"):
        dst = self.tmp / name
        shutil.copytree(FIX / name, dst)
        mp = dst / "aid-run-manifest.yaml"
        mp.write_text(mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "%s"' % version), encoding="utf-8")
        return dst, mp

    def add_brief(self, dst, mp, brief_name, extra_lines=""):
        shutil.copy(BRIEFS / brief_name, dst / "marketing_brief.md")
        text = mp.read_text(encoding="utf-8")
        if "marketing_brief:" not in text:
            text += "\nmarketing_brief:\n  path: marketing_brief.md\n"
        mp.write_text(text + extra_lines, encoding="utf-8")

    def test_v22_article_with_good_brief_passes_show(self):
        dst, mp = self.copy("pass_show_article")
        self.add_brief(dst, mp, "good_brief.md")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def strip_brief(self, mp):
        text = mp.read_text(encoding="utf-8").replace("\nmarketing_brief:\n  path: marketing_brief.md\n", "\n")
        mp.write_text(text, encoding="utf-8")

    def test_v22_article_without_brief_fails(self):
        dst, mp = self.copy("pass_show_article")
        self.strip_brief(mp)
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("MARKETING_BRIEF_MISSING", r.stdout)

    def test_v22_known_bad_brief_fails_with_reasons(self):
        dst, mp = self.copy("pass_show_article")
        self.add_brief(dst, mp, "known_bad_brief.md")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        for needle in ("MARKETING_BRIEF_INCOMPLETE", "AUDIENCE_EVERYONE", "MESSAGE_NOT_SINGLE", "CRITERIA_LOCKED_AFTER_DRAFT", "Sign-off and acceptance"):
            self.assertIn(needle, r.stdout)

    def test_v22_dispatch_brief_without_marketing_brief_fails(self):
        dst, mp = self.copy("pass_dispatch_brief")
        self.strip_brief(mp)
        r = run_gate(mp, "dispatch")
        self.assertEqual(r.returncode, 1)
        self.assertIn("MARKETING_BRIEF_MISSING", r.stdout)

    def test_v22_dispatch_brief_with_good_brief_passes(self):
        dst, mp = self.copy("pass_dispatch_brief")
        self.add_brief(dst, mp, "good_brief.md")
        r = run_gate(mp, "dispatch")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_older_manifest_without_brief_fails_too(self):
        # The brief is required for reader-facing work whatever the manifest version.
        dst, mp = self.copy("pass_show_article", version="2.0")
        text = mp.read_text(encoding="utf-8").replace("\nmarketing_brief:\n  path: marketing_brief.md\n", "\n")
        mp.write_text(text, encoding="utf-8")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("MARKETING_BRIEF_MISSING", r.stdout)

    def test_internal_research_may_mark_brief_na(self):
        dst, mp = self.copy("pass_show_article", version="2.0")
        text = mp.read_text(encoding="utf-8").replace("type: article", "type: internal_research")
        mp.write_text(text + "\nmarketing_brief:\n  na: true\n  na_reason: not_reader_facing\n", encoding="utf-8")
        r = run_gate(mp, "dispatch")
        self.assertNotIn("MARKETING_BRIEF", r.stdout)

    def test_older_manifest_with_known_bad_brief_fails(self):
        dst, mp = self.copy("pass_show_article", version="2.0")
        self.add_brief(dst, mp, "known_bad_brief.md")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("MARKETING_BRIEF_INCOMPLETE", r.stdout)


    def test_missing_brief_file_fails(self):
        dst, mp = self.copy("pass_show_article")
        mp.write_text(mp.read_text(encoding="utf-8") + "\nmarketing_brief:\n  path: nowhere.md\n", encoding="utf-8")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("does not exist", r.stdout)

    def test_require_cascade_flag_in_manifest(self):
        dst, mp = self.copy("pass_show_article")
        self.add_brief(dst, mp, "good_brief.md", "  require_cascade: true\n")
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("CASCADE_MISSING", r.stdout)


if __name__ == "__main__":
    unittest.main()
