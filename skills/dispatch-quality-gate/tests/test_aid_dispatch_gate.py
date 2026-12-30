"""Tests for aid_dispatch_gate.py v2.0.0, aid_brief_build.py, and aid_reanchor.py."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SKILL_DIR = TESTS.parent
SCRIPTS = SKILL_DIR / "scripts"
SCRIPT = SCRIPTS / "aid_dispatch_gate.py"
BRIEF_BUILD = SCRIPTS / "aid_brief_build.py"
REANCHOR = SCRIPTS / "aid_reanchor.py"
FIX = TESTS / "fixtures"
VERSIONS = FIX / "versions.json"

sys.path.insert(0, str(SCRIPTS))
import aid_dispatch_gate as gate  # noqa: E402


def run_gate(manifest, stage="show", extra=()):
    cmd = [sys.executable, str(SCRIPT), str(manifest), "--stage", stage, "--versions-file", str(VERSIONS), *extra]
    return subprocess.run(cmd, capture_output=True, text=True)


class GateTests(unittest.TestCase):
    def test_pass_fixtures_pass_at_show(self):
        for name in ("pass_show_article", "pass_show_profile_visual", "pass_show_carousel"):
            with self.subTest(name=name):
                r = run_gate(FIX / name / "aid-run-manifest.yaml", "show")
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertTrue(r.stdout.startswith("PASS:"))

    def test_dispatch_brief_passes_dispatch_but_not_show(self):
        m = FIX / "pass_dispatch_brief" / "aid-run-manifest.yaml"
        r = run_gate(m, "dispatch")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r_show = run_gate(m, "show")
        self.assertEqual(r_show.returncode, 1)
        self.assertIn("non-maker reviewer", r_show.stdout)

    def test_every_fail_fixture_fails_at_show(self):
        fails = sorted(p for p in FIX.iterdir() if p.is_dir() and p.name.startswith("fail_"))
        self.assertGreaterEqual(len(fails), 12)
        for d in fails:
            with self.subTest(fixture=d.name):
                r = run_gate(d / "aid-run-manifest.yaml", "show")
                self.assertEqual(r.returncode, 1, f"{d.name} unexpectedly passed:\n{r.stdout}")
                self.assertTrue(r.stdout.startswith("FAIL:"))

    def test_banner_reproduction_fails_for_each_skipped_step(self):
        r = run_gate(FIX / "fail_banner_reproduction" / "aid-run-manifest.yaml", "show")
        self.assertEqual(r.returncode, 1)
        for needle in (
            "Perception Flow Model is not locked",
            "No research step is recorded",
            "creative-brief-prerequisite-check",
            "generated-image-and-video-review",
            "brand-visual-consistency-check",
            "is the maker",
            "review_file",
            "mock_preview",
            "measured visible area",
        ):
            self.assertIn(needle, r.stdout)

    def test_single_defect_fixtures_report_only_their_defect(self):
        cases = {
            "fail_missing_research": "No research step is recorded",
            "fail_reviewer_is_maker": "is the maker",
            "fail_reviewer_missing_file": "reviewer.review_file",
            "fail_stale_skill_version": "v0.9.0, but main",
            "fail_skill_sha256_mismatch": "sha256",
            "fail_stac_locked_after_draft": "later than or equal to draft",
            "fail_na_reason_not_allowed": "not an allowed reason",
            "fail_na_without_reason": "N/A without a reason",
            "fail_foundation_missing_layer": "Perception Flow Model lock file path is missing",
            "fail_ledger_row_missing": "no row matching 'no-such-row'",
            "fail_reuse_stale": "Possibly Stale",
            "fail_profile_visual_mock_only": "mock_preview",
            "fail_carousel_missing_skill": "carousel-and-diagram-sequence-brief",
        }
        for name, expected in cases.items():
            with self.subTest(name=name):
                r = run_gate(FIX / name / "aid-run-manifest.yaml", "show")
                self.assertEqual(r.returncode, 1)
                self.assertIn(expected, r.stdout)
                self.assertIn("Missing or wrong (1)", r.stdout, r.stdout)

    def test_inferred_pfm_fails_when_sheet_unlocked(self):
        r = run_gate(FIX / "fail_inferred_pfm_when_unlocked" / "aid-run-manifest.yaml", "show")
        self.assertEqual(r.returncode, 1)
        self.assertIn("forbidden when the Perception Flow Model sheet itself is not LOCKED", r.stdout)

    def test_failure_log_and_summary(self):
        with tempfile.TemporaryDirectory() as td:
            logp = Path(td) / "failures.jsonl"
            r = run_gate(FIX / "fail_missing_research" / "aid-run-manifest.yaml", "show", ("--failure-log", str(logp)))
            self.assertEqual(r.returncode, 1)
            self.assertTrue(logp.is_file())
            rows = [json.loads(ln) for ln in logp.read_text(encoding="utf-8").splitlines() if ln.strip()]
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["field"], "research")
            s = subprocess.run([sys.executable, str(SCRIPT), "--summarize-failures", str(logp)], capture_output=True, text=True)
            self.assertEqual(s.returncode, 0)
            self.assertIn("creative-skill-research-update-check", s.stdout)

    def test_brief_builder_refuses_failing_and_builds_passing(self):
        # Create a small fake public clone so aid_brief_build works offline
        with tempfile.TemporaryDirectory() as td:
            clone = Path(td) / "pub"
            for sk in ("creative-brief-prerequisite-check", "stac-objective-setting", "skill-and-template-selection", "delegation-brief-and-delivery-check"):
                p = clone / "skills" / sk / "SKILL.md"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b"fixture-skill-content-v2\n")
            out_ok = Path(td) / "brief.md"
            r_fail = subprocess.run(
                [sys.executable, str(BRIEF_BUILD), str(FIX / "fail_banner_reproduction" / "aid-run-manifest.yaml"),
                 "--public-clone", str(clone), "--versions-file", str(VERSIONS), "-o", str(out_ok)],
                capture_output=True, text=True,
            )
            self.assertEqual(r_fail.returncode, 1)
            self.assertIn("REFUSED", r_fail.stderr)
            self.assertFalse(out_ok.exists())

            r_ok = subprocess.run(
                [sys.executable, str(BRIEF_BUILD), str(FIX / "pass_dispatch_brief" / "aid-run-manifest.yaml"),
                 "--public-clone", str(clone), "--versions-file", str(VERSIONS), "-o", str(out_ok)],
                capture_output=True, text=True,
            )
            self.assertEqual(r_ok.returncode, 0, r_ok.stdout + r_ok.stderr)
            txt = out_ok.read_text(encoding="utf-8")
            self.assertIn("DISPATCH_GATE_RECEIPT: PASS", txt)
            self.assertIn("fixture-skill-content-v2", txt)
            self.assertIn("--stage show", txt)

    def test_reanchor_generates_rules_and_manifest_table(self):
        with tempfile.TemporaryDirectory() as td:
            outp = Path(td) / "REANCHOR.md"
            r = subprocess.run(
                [sys.executable, str(REANCHOR), str(FIX / "pass_show_article"), str(FIX / "fail_missing_research"),
                 "--versions-file", str(VERSIONS), "-o", str(outp)],
                capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            txt = outp.read_text(encoding="utf-8")
            self.assertIn("Standing Rules", txt)
            self.assertIn("PASS", txt)
            self.assertIn("FAIL (1 missing)", txt)

    def test_json_output(self):
        r = run_gate(FIX / "pass_show_article" / "aid-run-manifest.yaml", "show", ("--json",))
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertEqual(data[0]["result"], "PASS")
        self.assertEqual(data[0]["missing"], [])

    def test_missing_manifest_is_usage_error(self):
        r = run_gate(FIX / "does_not_exist.yaml", "dispatch")
        self.assertEqual(r.returncode, 2)


class ParserTests(unittest.TestCase):
    def test_inline_maps_in_lists(self):
        d = gate.parse_yaml('a:\n  - {name: x, version: "1.0.0"}\n  - {name: y, version: "2.0.0"}\n')
        self.assertEqual(d["a"][1]["version"], "2.0.0")

    def test_timestamps(self):
        a = gate.parse_ts("2026-12-29 09:00 JST")
        b = gate.parse_ts("2026-12-29 09:05 JST")
        self.assertTrue(gate.strictly_before(a, b))
        self.assertFalse(gate.strictly_before(b, a))
        self.assertFalse(gate.strictly_before(a, a))

    def test_version_lines(self):
        self.assertEqual(gate.skill_version_from_text('---\nversion: "1.2.3"\n---\n'), "1.2.3")
        self.assertEqual(gate.skill_version_from_text("Skill version: v2.3.4 (2026-12-29)"), "2.3.4")

    def test_partial_lock_is_not_locked(self):
        st, _ = gate.lock_status_from_text("- Status: PARTIAL LOCK. Sheet not filled.")
        self.assertEqual(st, "partial")
        st, _ = gate.lock_status_from_text("- Status: LOCKED")
        self.assertEqual(st, "locked")


if __name__ == "__main__":
    unittest.main()
