"""Tests for aid_dispatch_gate.py.

Run from the skill folder:
    python3 -m unittest discover -s tests -v
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SCRIPT = SKILL / "scripts" / "aid_dispatch_gate.py"
FIX = SKILL / "tests" / "fixtures"
VERSIONS = FIX / "versions.json"
sys.path.insert(0, str(SKILL / "scripts"))
import aid_dispatch_gate as gate  # noqa: E402


def run(fixture, stage):
    manifest = FIX / fixture / "aid-run-manifest.yaml"
    return subprocess.run(
        [sys.executable, str(SCRIPT), str(manifest), "--stage", stage, "--versions-file", str(VERSIONS)],
        capture_output=True, text=True)


class GateTests(unittest.TestCase):
    def test_pass_fixtures_pass_at_show(self):
        for name in ("pass_show_article", "pass_show_profile_visual"):
            with self.subTest(name):
                r = run(name, "show")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn("PASS", r.stdout)

    def test_dispatch_brief_passes_dispatch_but_not_show(self):
        self.assertEqual(run("pass_dispatch_brief", "dispatch").returncode, 0)
        r = run("pass_dispatch_brief", "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("non-maker reviewer", r.stdout)

    def test_every_fail_fixture_fails_at_show(self):
        fails = sorted(p.name for p in FIX.iterdir() if p.name.startswith("fail_"))
        self.assertGreaterEqual(len(fails), 8)
        for name in fails:
            with self.subTest(name):
                r = run(name, "show")
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                self.assertIn("Missing or wrong", r.stdout)

    def test_banner_reproduction_fails_for_each_skipped_step(self):
        for stage in ("dispatch", "show"):
            r = run("fail_banner_reproduction", stage)
            self.assertEqual(r.returncode, 1)
            self.assertIn("Perception Flow Model is not locked", r.stdout)
            self.assertIn("No research step is recorded", r.stdout)
            self.assertIn("foundation-order-gate is not in the list", r.stdout)
        r = run("fail_banner_reproduction", "show")
        self.assertIn("is the maker", r.stdout)
        self.assertIn("not live_platform_page", r.stdout)
        self.assertIn("measured visible area", r.stdout)

    def test_single_defect_fixtures_report_only_their_defect(self):
        expect = {
            "fail_missing_research": "No research step is recorded",
            "fail_reviewer_is_maker": "is the maker",
            "fail_stale_skill_version": "Load the latest version",
            "fail_stac_locked_after_draft": "not provably earlier",
            "fail_na_reason_not_allowed": "not an allowed reason",
            "fail_na_without_reason": "without a reason",
            "fail_foundation_missing_layer": "Perception Flow Model lock file path is missing",
            "fail_ledger_row_missing": "no row matching",
            "fail_reuse_stale": "not Fresh",
            "fail_profile_visual_mock_only": "not live_platform_page",
        }
        for name, text in expect.items():
            with self.subTest(name):
                r = run(name, "show")
                self.assertIn(text, r.stdout)
                self.assertIn("Missing or wrong (1)", r.stdout)

    def test_missing_manifest_is_usage_error(self):
        r = subprocess.run([sys.executable, str(SCRIPT), str(FIX / "nope.yaml"), "--stage", "show"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_json_output(self):
        manifest = FIX / "pass_show_article" / "aid-run-manifest.yaml"
        r = subprocess.run([sys.executable, str(SCRIPT), str(manifest), "--stage", "show",
                            "--versions-file", str(VERSIONS), "--json"], capture_output=True, text=True)
        data = json.loads(r.stdout)
        self.assertEqual(data[0]["result"], "PASS")


class ParserTests(unittest.TestCase):
    def test_inline_maps_in_lists(self):
        d = gate.parse_yaml("skills_loaded:\n  - {name: a, version: \"1.0.0\"}\n")
        self.assertEqual(d["skills_loaded"][0]["name"], "a")

    def test_timestamps(self):
        a = gate.parse_ts("2026-12-29 09:00 JST")
        b = gate.parse_ts("2026-12-29T01:00:00Z")
        self.assertTrue(gate.strictly_before(a, b))
        day = gate.parse_ts("2026-12-29 JST")
        self.assertFalse(gate.strictly_before(day, b))

    def test_partial_lock_is_not_locked(self):
        self.assertEqual(gate.lock_status_from_text("# X\n\n- Status: PARTIAL LOCK. Sheet NOT filled.\n")[0], "partial")
        self.assertEqual(gate.lock_status_from_text("# X\n\n- Status: LOCKED\n")[0], "locked")

    def test_version_lines(self):
        self.assertEqual(gate.skill_version_from_text('---\nversion: "1.2.3"\n---\n'), "1.2.3")
        self.assertEqual(gate.skill_version_from_text("# Guide v0.8.1\n\n- **Version:** v0.8.1\n"), "0.8.1")


if __name__ == "__main__":
    unittest.main()
