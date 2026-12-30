"""Exercise actual CLI transitions with intact and contradictory evidence."""
import json
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib


SKILLS = Path(__file__).resolve().parents[1] / "skills"
VISUAL = SKILLS / "visual-template-and-brand-style-check" / "scripts"
GATE = SKILLS / "delegation-and-release-quality-check"
FIXTURES = GATE / "tests" / "fixtures"


def pixel_png(gray):
    """Distinct one-pixel grayscale fixtures using standard PNG chunks."""
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))
    header = struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
            + chunk(b"IDAT", zlib.compress(bytes([0, gray]))) + chunk(b"IEND", b""))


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
        for label in ("Verdict: FAIL", "**Verdict:** FAIL", "判定：不合格", "Decision: HOLD"):
            review.write_text("Reviewer: independent-reviewer\n" + label)
            self.assertIn("attached review", self.check_cli(1, *args))
        for label in ("**Verdict:** PASS", "判定：合格"):
            review.write_text("Reviewer: independent-reviewer\n" + label)
            self.check_cli(0, *args)
        mobile = manifest.parent / "evidence" / "live_mobile.png"
        mobile.write_bytes(b"GIF89a" + b"?" * 18)
        self.assertIn("screenshot", self.check_cli(1, *args))
        mobile.write_bytes(pixel_png(230))
        self.check_cli(0, *args)

    def test_token_binding(self):
        (self.root / "tokens.json").write_text("{}")
        args = (VISUAL / "token_lint.py", "design.css", "--tokens", "tokens.json")
        source = self.root / "design.css"
        source.write_text("p {color:var(--color-ink)}")
        self.check_cli(0, *args)
        source.write_text(":root{--fw:400;--line:1px}p{font:var(--fw) 16px var(--font-primary);"
                          "border:var(--line) solid var(--color-ink)}")
        self.check_cli(0, *args)
        for bad in [":root{--color-ink:transparent}p{color:var(--color-ink)}",
                    ":root{--alias:UnapprovedFamily}p{font-family:var(--alias)}",
                    "p{color:var(--unknown)}",
                    "p{border:1px solid var(--missing)}",
                    ":root{--border:red}p{border:1px solid var(--border)}",
                    ".a{--alias:red;color:var(--alias)} .b{--alias:var(--color-ink)}",
                    "p{color:var(--color-ink);border:thin solid unapproved}"]:
            with self.subTest(css=bad):
                source.write_text(bad)
                self.check_cli(1, *args)

    def test_visual_gate_tracks_current_evidence(self):
        # A small synthetic image exercises the contract, never a brand asset.
        for index, name in enumerate(("a", "b", "sheet", "desktop", "mobile")):
            (self.root / (name + ".png")).write_bytes(pixel_png(index * 50))
        (self.root / "tokens.json").write_text("{}")
        source = self.root / "visual.css"
        source.write_text("p{color:var(--color-ink)}")
        self.check_cli(0, VISUAL / "token_lint.py", source.name, "--tokens", "tokens.json", "--report", "proof.json")
        (self.root / "empty.json").write_text(json.dumps({"pass": True}))
        registry = {"templates": [{"template_id": "ref", "status": "active", "template_path": source.name, "exemplars": [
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
        # A single registered image is enough to compare. The sheet must still be distinct.
        references = registry["templates"][0]["exemplars"]
        references[1]["status"] = "draft"
        (self.root / "registry.json").write_text(json.dumps(registry))
        single = json.loads(good)
        single["exemplars_compared"]["exemplar_ids"] = ["a"]
        path.write_text(json.dumps(single))
        self.check_cli(0, *args)
        for ids in ([], None, "a", ["b"], ["unknown"], ["a", "a"]):
            with self.subTest(invalid_references=ids):
                single["exemplars_compared"]["exemplar_ids"] = ids
                path.write_text(json.dumps(single))
                self.assertIn("exemplars_compared", self.check_cli(1, *args))
        single["exemplars_compared"] = {"exemplar_ids": ["a"], "comparison_sheet_path": "a.png"}
        path.write_text(json.dumps(single))
        self.assertIn("exemplars_compared", self.check_cli(1, *args))
        references[1]["status"] = "approved_reference"
        (self.root / "registry.json").write_text(json.dumps(registry))
        path.write_text(good)
        second = self.root / "b.png"
        for invalid in (pixel_png(0), b"GIF89a" + b"?" * 18, pixel_png(50)[:-12]):
            second.write_bytes(invalid)
            self.assertIn("exemplars_compared", self.check_cli(1, *args))
        second.write_bytes(pixel_png(50))
        other = self.root / "unrelated.css"
        other.write_text(source.read_text())
        self.check_cli(0, VISUAL / "token_lint.py", other.name, "--tokens", "tokens.json", "--report", "other.json")
        path.write_text(good.replace("proof.json", "other.json"))
        self.assertIn("checked source", self.check_cli(1, *args))
        rendered = self.root / "candidate.rendered.html"
        rendered.write_text("<style>" + source.read_text() + "</style>")
        proof = "candidate_token_lint.json"
        self.check_cli(0, VISUAL / "token_lint.py", rendered, "--tokens", "tokens.json", "--report", proof)
        path.write_text(good.replace("proof.json", proof))
        render_report = self.root / "candidate_render_report.json"
        evidence = dict(template_id="ref", rendered_html=str(rendered), token_lint_report=proof,
                        exemplar_comparison_sheet="sheet.png", exemplars_used=["a.png", "b.png"],
                        safe_zone_crop_previews={"desktop": "desktop.png", "mobile": "mobile.png"})
        render_report.write_text(json.dumps({"pass": True, **evidence}))
        self.check_cli(0, *args)
        for field, wrong, clue in (("template_id", "other", "rendering record"),
                                   ("exemplars_used", ["a.png"], "compared images"),
                                   ("safe_zone_crop_previews", {"mobile": "desktop.png"}, "preview differs")):
            render_report.write_text(json.dumps({"pass": True, **evidence, field: wrong}))
            self.assertIn(clue, self.check_cli(1, *args))
        for old, new in [('"a"', '"b"'), ('"a"', '"unknown"'), ("1x1", "0x0"), ("mobile.png", source.name),
                         ("PASS", "PASS_PENDING"), ("author", ""), ("proof.json", "empty.json")]:
            with self.subTest(change=new):
                path.write_text(good.replace(old, new))
                self.check_cli(1, *args)
        path.write_text(good)
        source.write_text("p{color:var(--color-bg)}")
        self.assertIn("Recheck", self.check_cli(1, *args))
