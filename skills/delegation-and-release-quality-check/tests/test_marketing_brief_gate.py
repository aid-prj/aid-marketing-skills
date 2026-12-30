"""Tests for the marketing brief check in aid_dispatch_gate.py (delegation-and-release-quality-check v2.2.0)."""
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

    def add_brief(self, dst, mp, brief_name, extra_lines="", include_cascade=True):
        btxt = (BRIEFS / brief_name).read_text(encoding="utf-8")
        if not include_cascade and "\n## Objective cascade" in btxt:
            btxt = btxt[:btxt.index("\n## Objective cascade")] + "\n"
        if include_cascade and brief_name == "good_brief.md" and "## Objective cascade" not in btxt:
            btxt = btxt.rstrip() + "\n\n## Objective cascade\nStrategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> brief -> output\n"
        (dst / "marketing_brief.md").write_text(btxt, encoding="utf-8")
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
        self.add_brief(dst, mp, "good_brief.md", "  require_cascade: true\n", include_cascade=False)
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("CASCADE_MISSING", r.stdout)


    def test_v25_cascade_enforced_by_default_for_reader_facing(self):
        # P1-003: omitting require_cascade on a reader-facing deliverable still requires Objective cascade
        dst, mp = self.copy("pass_show_article")
        self.add_brief(dst, mp, "good_brief.md", include_cascade=False)
        r = run_gate(mp, "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("CASCADE_MISSING", r.stdout)

    def test_v25_stale_upstream_locks_fail(self):
        # P1-003: manifest strategy and Perception Flow Model lock versions/dates must match section 2
        dst, mp = self.copy("pass_dispatch_brief")
        self.add_brief(dst, mp, "good_brief.md")
        (dst / "locks/strategy-lock.md").write_text("# Strategy Lock v4\nLocked: 2026-12-29\n", encoding="utf-8")
        (dst / "locks/perception-flow-lock.md").write_text("# Perception Flow Model Lock v2\nLocked: 2026-12-29\n", encoding="utf-8")
        r = run_gate(mp, "dispatch")
        self.assertEqual(r.returncode, 1)
        self.assertIn("UPSTREAM_LOCK_MISMATCH", r.stdout)

    def test_v25_missing_audience_evidence_emits_hold_refusal_code(self):
        # P1-005: missing audience evidence triggers MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED
        dst, mp = self.copy("pass_dispatch_brief")
        self.add_brief(dst, mp, "good_brief.md")
        bp = dst / "marketing_brief.md"
        bp.write_text("\n".join(ln for ln in bp.read_text(encoding="utf-8").splitlines() if not ln.startswith("Audience evidence:")), encoding="utf-8")
        r = run_gate(mp, "dispatch")
        self.assertEqual(r.returncode, 1)
        self.assertIn("MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED", r.stdout)

    def test_v25_missing_status_line_emits_status_missing(self):
        # P2-008: missing Status: header fails with STATUS_MISSING
        dst, mp = self.copy("pass_dispatch_brief")
        self.add_brief(dst, mp, "good_brief.md")
        bp = dst / "marketing_brief.md"
        bp.write_text(bp.read_text(encoding="utf-8").replace("Status: accepted\n", ""), encoding="utf-8")
        r = run_gate(mp, "dispatch")
        self.assertEqual(r.returncode, 1)
        self.assertIn("STATUS_MISSING", r.stdout)

    def test_v25_manifest_template_declares_marketing_brief(self):
        # P2-009: manifest template includes marketing_brief.path and require_cascade
        tpl = (SKILL_DIR / "assets/aid-run-manifest.template.yaml").read_text(encoding="utf-8")
        self.assertIn("marketing_brief:", tpl)
        self.assertIn("require_cascade:", tpl)

if __name__ == "__main__":
    unittest.main()
