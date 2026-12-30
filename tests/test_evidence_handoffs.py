"""Exercise actual CLI transitions with intact and contradictory evidence."""
import base64
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
VISUAL = SKILLS / "visual-template-and-token-gate" / "scripts"
GATE = SKILLS / "dispatch-quality-gate"
FIXTURES = GATE / "tests" / "fixtures"


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def check_cli(self, expected, *args):
        run = subprocess.run([sys.executable, *args], cwd=self.root, text=True, capture_output=True)
        self.assertEqual(run.returncode, expected, run.stdout + run.stderr)
        return run.stdout

    def test_dispatch_checks_claims_and_records(self):
        for fixture in ("pass_show_article", "pass_show_profile_visual"):
            shutil.copytree(FIXTURES / fixture, self.root / fixture)
        manifest = self.root / fixture / "aid-run-manifest.yaml"
        original = manifest.read_text()
        args = (GATE / "scripts" / "aid_dispatch_gate.py", manifest, "--stage", "show",
                "--versions-file", FIXTURES / "versions.json", "--offline")
        self.assertIn("TEST ONLY", self.check_cli(0, *args))
        for old, new, clue in [
            ("result: Fresh", "result: Freshness unchecked", "freshness"),
            ("result: GO", "result: GO_PENDING", "foundation"),
            ("verdict: PASS", "verdict: PASS_PENDING", "reviewer"),
            ("08:55 JST", "17:00 JST", "Research must predate"),
            ("08:55 JST", "29:00 JST", "valid date"),
            ("  sources:", "  planned_sources:", "source actually used"),
            ("visual_design:", "unrelated:", "design record"),
            ("390x63 px", "0x0 px", "positive measured"),
            ("evidence/live_mobile.png", "records/research_receipt.md", "screenshot"),
        ]:
            with self.subTest(change=new):
                self.assertIn(old, original)
                manifest.write_text(original.replace(old, new, 1))
                self.assertIn(clue, self.check_cli(1, *args))
        manifest.write_text(original)
        review = self.root / "pass_show_article" / "records" / "review_independent.md"
        review.write_text(review.read_text().replace("PASS", "FAIL"))
        self.assertIn("attached review", self.check_cli(1, *args))

    def test_token_binding(self):
        (self.root / "tokens.json").write_text("{}")
        args = (VISUAL / "token_lint.py", "design.css", "--tokens", "tokens.json")
        source = self.root / "design.css"
        source.write_text("p {color:var(--color-ink)}")
        self.check_cli(0, *args)
        for bad in [":root{--color-ink:transparent}p{color:var(--color-ink)}",
                    ":root{--alias:UnapprovedFamily}p{font-family:var(--alias)}",
                    "p{color:var(--unknown)}",
                    "p{color:var(--color-ink);border:thin solid unapproved}"]:
            with self.subTest(css=bad):
                source.write_text(bad)
                self.check_cli(1, *args)

    def test_visual_gate_tracks_current_evidence(self):
        # A small synthetic image exercises the contract, never a brand asset.
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=")
        for name in ("a", "b", "sheet", "desktop", "mobile"):
            (self.root / (name + ".png")).write_bytes(png)
        (self.root / "tokens.json").write_text("{}")
        source = self.root / "visual.css"
        source.write_text("p{color:var(--color-ink)}")
        self.check_cli(0, VISUAL / "token_lint.py", source.name, "--tokens", "tokens.json", "--report", "proof.json")
        (self.root / "empty.json").write_text(json.dumps({"pass": True}))
        registry = {"templates": [{"template_id": "ref", "status": "active", "exemplars": [
            {"id": key, "path": key + ".png", "status": "approved_reference"} for key in ("a", "b")]}]}
        (self.root / "registry.json").write_text(json.dumps(registry))
        record = {"maker": "author", "template_id": "ref",
                  "exemplars_compared": {"exemplar_ids": ["a", "b"], "comparison_sheet_path": "sheet.png"},
                  "token_lint_pass": True, "token_lint_report_path": "proof.json",
                  "safe_zone_evidence": {"all_important_content_inside_safe_zone": True, "mobile_min_text_px_pass": True},
                  "non_maker_review": {"reviewer": "reader", "is_maker": False, "verdict": "PASS"}}
        for kind in ("desktop", "mobile"):
            record["safe_zone_evidence"][kind] = {"visible_area_px": "1x1", "measurement_status": "measured",
                                                  "crop_preview_path": kind + ".png"}
        path = self.root / "run.json"
        args = (VISUAL / "visual_gate.py", path, "--stage", "show", "--registry", "registry.json", "--tokens", "tokens.json")
        good = json.dumps(record)
        path.write_text(good)
        self.check_cli(0, *args)
        for old, new in [('"a"', '"b"'), ('"a"', '"unknown"'), ("1x1", "0x0"), ("mobile.png", source.name),
                         ("PASS", "PASS_PENDING"), ("author", ""), ("proof.json", "empty.json")]:
            with self.subTest(change=new):
                path.write_text(good.replace(old, new))
                self.check_cli(1, *args)
        path.write_text(good)
        source.write_text("p{color:var(--color-bg)}")
        self.assertIn("Recheck", self.check_cli(1, *args))
