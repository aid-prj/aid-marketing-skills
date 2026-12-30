"""Tests for SKILLS_USED and the Japanese Note SEO and title gates."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
SKILLS = TESTS.parent.parent
SCRIPT = TESTS.parent / "scripts" / "aid_dispatch_gate.py"
FIX = TESTS / "fixtures"


class ContentSkillsGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="content_skills_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        shutil.copytree(FIX, self.tmp / "fixtures")

    def run_gate(self, stage="dispatch", fixture=None, note=True, used=True, seo="lock", title="PASS",
                 language="ja", edit=None):
        fixture = fixture or "pass_show_article"
        mp = self.tmp / "fixtures" / fixture / "aid-run-manifest.yaml"
        # Start each call from the committed fixture.
        t = (FIX / fixture / "aid-run-manifest.yaml").read_text(encoding="utf-8")
        t = re.sub(r"SKILLS_USED:\n(?:  - .*\n)", "", t)
        if isinstance(used, str):
            t += "\nSKILLS_USED: " + used + "\n"
        elif used == "incomplete":
            t += '\nSKILLS_USED:\n  - {slug: marketing-brief, version: "1.2.0"}\n'
        elif isinstance(used, list):
            t += "\nSKILLS_USED: " + json.dumps(used) + "\n"
        elif used:
            t += '\nSKILLS_USED:\n  - {slug: marketing-brief, version: "1.2.0", step: brief}\n'
        if note:
            t = t.replace("  platform: website\n", "", 1)
            fields = "  platform: note\n"
            if language:
                fields += "  language: %s\n" % language
            t = t.replace("deliverable:\n", "deliverable:\n" + fields, 1)
        if seo == "lock":
            t += '\nseo_lock: {slug: seo-writing-ja, version: "1.0.4", lock_id: seo-lock-01}\n'
        elif seo == "path":
            t += '\nseo_lock: {slug: seo-writing-ja, version: "1.0.4", path: locks/seo-lock.md}\n'
        elif seo:
            t += "\nseo_lock: " + json.dumps(seo) + "\n"
        if title:
            t += '\ntitle_gate: {version: "0.3.2", result: %s}\n' % title
        if edit:
            t = edit(t)
        mp.write_text(t, encoding="utf-8")
        r = subprocess.run([sys.executable, str(SCRIPT), str(mp), "--stage", stage,
                            "--versions-file", str(self.tmp / "fixtures" / "versions.json")],
                           capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def test_named_skills_exist(self):
        for slug in ("seo-writing-ja", "note-article-planning-and-preflight-ja"):
            self.assertTrue((SKILLS / slug / "SKILL.md").is_file(), slug)

    def test_fully_passing_brief(self):
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                code, out = self.run_gate(stage=stage)
                self.assertEqual(code, 0, out)

    def test_missing_skills_used(self):
        for stage in ("dispatch", "show"):
            for used in (False, "[]"):
                with self.subTest(stage=stage, used=used):
                    code, out = self.run_gate(stage=stage, used=used)
                    self.assertEqual(code, 1, out)
                    self.assertIn("SKILLS_USED_MISSING", out)

    def test_skills_used_entry_needs_all_fields(self):
        code, out = self.run_gate(used="incomplete")
        self.assertEqual(code, 1, out)
        self.assertIn("SKILLS_USED_MISSING", out)
        self.assertIn("step", out)

    def test_content_deliverables_require_skills_used(self):
        for dtype, output in (("article", "article"), ("social_post", "article"), ("carousel", "carousel"),
                              ("brief", "article"), ("visual", "slide-deck")):
            def edit(t, dtype=dtype, output=output):
                t = t.replace("  type: article\n", "  type: %s\n" % dtype, 1)
                return t.replace("  name: article\n", "  name: %s\n" % output, 1)
            with self.subTest(dtype=dtype):
                code, out = self.run_gate(note=False, used=False, edit=edit)
                self.assertEqual(code, 1, out)
                self.assertIn("SKILLS_USED_MISSING", out)

    def test_internal_research_does_not_require_skills_used(self):
        code, out = self.run_gate(note=False, used=False,
                                  edit=lambda t: t.replace("  type: article\n", "  type: internal_research\n", 1))
        self.assertNotIn("SKILLS_USED_MISSING", out)

    def test_missing_seo_lock(self):
        for stage in ("dispatch", "show"):
            for seo in (None, "not supplied: ", "not supplied:"):
                with self.subTest(stage=stage, seo=seo):
                    code, out = self.run_gate(stage=stage, seo=seo)
                    self.assertEqual(code, 1, out)
                    self.assertIn("SEO_LOCK_MISSING", out)

    def test_seo_not_supplied_with_reason_passes(self):
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                code, out = self.run_gate(stage=stage, seo="not supplied: the requester writes for existing subscribers and supplied no search plan")
                self.assertNotIn("SEO_LOCK_MISSING", out)
                self.assertEqual(code, 0, out)

    def test_seo_lock_path_passes(self):
        code, out = self.run_gate(seo="path")
        self.assertEqual(code, 0, out)

    def test_missing_or_failed_title_gate(self):
        for stage in ("dispatch", "show"):
            for title in (None, "FAIL"):
                with self.subTest(stage=stage, title=title):
                    code, out = self.run_gate(stage=stage, title=title)
                    self.assertEqual(code, 1, out)
                    self.assertIn("TITLE_GATE_MISSING", out)

    def test_existing_live_surface_note_platform_triggers_checks(self):
        def edit(t):
            t = t.replace("live_surface:\n  na: true\n  na_reason: not_a_visual_or_profile_item\n",
                          "live_surface:\n  items:\n    - platform: note\n")
            return t
        code, out = self.run_gate(note=False, seo=None, title=None, edit=edit)
        self.assertEqual(code, 1, out)
        self.assertIn("SEO_LOCK_MISSING", out)
        self.assertIn("TITLE_GATE_MISSING", out)

    def test_other_languages_and_platforms_skip_note_checks(self):
        code, out = self.run_gate(language="en", seo=None, title=None)
        self.assertEqual(code, 0, out)
        code, out = self.run_gate(note=False, seo=None, title=None)
        self.assertEqual(code, 0, out)

    def test_template_documents_new_fields(self):
        tpl = (TESTS.parent / "assets" / "aid-run-manifest.template.yaml").read_text(encoding="utf-8")
        doc = (TESTS.parent / "references" / "manifest-format.md").read_text(encoding="utf-8")
        for field in ("SKILLS_USED", "seo_lock", "title_gate"):
            self.assertIn(field, tpl)
            self.assertIn(field, doc)


    def test_japanese_and_unknown_languages_keep_note_checks(self):
        for language in ("ja", "ja-JP", "ja_JP", "jpn", "日本語", "JA_jp"):
            with self.subTest(language=language):
                code, out = self.run_gate(seo=None, title=None, language=language)
                self.assertEqual(code, 1, out)
                self.assertIn("SEO_LOCK_MISSING", out)
                self.assertIn("TITLE_GATE_MISSING", out)
                self.assertNotIn("CONTENT_LANGUAGE_UNKNOWN", out)
        for language in ("jp", "unknown", "english"):
            with self.subTest(language=language):
                code, out = self.run_gate(seo=None, title=None, language=language)
                self.assertEqual(code, 1, out)
                self.assertIn("CONTENT_LANGUAGE_UNKNOWN", out)
                self.assertIn("SEO_LOCK_MISSING", out)
                self.assertIn("TITLE_GATE_MISSING", out)

    def test_recognized_non_japanese_language_codes_opt_out(self):
        for language in ("EN", "en-US", "zh-Hans"):
            with self.subTest(language=language):
                code, out = self.run_gate(seo=None, title=None, language=language)
                self.assertEqual(code, 0, out)

    def test_content_platform_is_required(self):
        for stage in ("dispatch", "show"):
            with self.subTest(stage=stage):
                code, out = self.run_gate(stage=stage, note=False,
                                          edit=lambda t: t.replace("  platform: website\n", "", 1))
                self.assertEqual(code, 1, out)
                self.assertIn("CONTENT_PLATFORM_MISSING", out)
                code, out = self.run_gate(stage=stage, note=False)
                self.assertEqual(code, 0, out)

    def test_japanese_output_type_names_require_skills_used(self):
        for name in ("スライド", "プレゼン資料", "資料", "記事", "note記事", "ノート記事", "SNS投稿", "カルーセル"):
            with self.subTest(name=name):
                def edit(t, name=name):
                    return t.replace("  type: article\n", "  type: visual\n", 1).replace(
                        "  name: article\n", "  name: %s\n" % name, 1)
                code, out = self.run_gate(note=False, used=False, edit=edit)
                self.assertEqual(code, 1, out)
                self.assertIn("SKILLS_USED_MISSING", out)
        code, out = self.run_gate(note=False, used=False, edit=lambda t: t.replace(
            "  type: article\n", "  type: visual\n", 1).replace("  name: article\n", "  name: ロゴ\n", 1))
        self.assertNotIn("SKILLS_USED_MISSING", out)

if __name__ == "__main__":
    unittest.main()
