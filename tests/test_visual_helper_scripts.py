"""Tests for the shared visual helper scripts of visual-template-and-token-gate.

Covers token_lint.py, visual_gate.py and template_render.py, including failure cases.
The render tests need Pillow and Chrome; they are skipped, and say so, when either is missing.
"""
import json
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "skills", "visual-template-and-token-gate", "scripts")
HAVE_CHROME = any(os.path.exists(p) for p in ("/usr/bin/google-chrome", "/usr/bin/chromium", "/usr/bin/chromium-browser")) or bool(shutil.which("google-chrome") or shutil.which("chromium"))
try:
    import PIL  # noqa: F401
    HAVE_PIL = True
except ImportError:
    HAVE_PIL = False

TOKENS = {
    "reason": "Test grayscale contrast with device type and keep the headline readable inside the mobile crop.",
    "colors": {"core": {"ink": "#000", "bg": "#fff"}},
    "type_scale": {"h1": "64px"},
    "spacing": {"inset": "80px"},
    "logos": {},
}

GOOD_HTML = """<!doctype html><html><head><style>
/*__DESIGN_TOKENS_ROOT__*/
body { margin: 0; background: var(--color-bg); color: var(--color-ink); font-family: var(--font-primary); }
h1 { font-size: var(--text-h1); margin: var(--space-inset); }
</style></head><body data-design-tokens="yes"><h1 class="headline">{{headline}}</h1></body></html>
"""

BAD_HTML = """<!doctype html><html><head><style>
body { color: #888; font-family: "UnapprovedTestFamily"; }
</style></head><body><h1>Bad</h1></body></html>
"""


def run(script, *args, cwd=None):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args], capture_output=True, text=True, cwd=cwd)


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.tokens = os.path.join(self.tmp, "design_tokens.json")
        with open(self.tokens, "w", encoding="utf-8") as f:
            json.dump(TOKENS, f)
        self.good = os.path.join(self.tmp, "good.html")
        self.bad = os.path.join(self.tmp, "bad.html")
        open(self.good, "w", encoding="utf-8").write(GOOD_HTML)
        open(self.bad, "w", encoding="utf-8").write(BAD_HTML)

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


@unittest.skipUnless(HAVE_PIL, "Pillow not installed")
class ExemplarComparison(Fixture):
    def test_comparison_reports_and_displays_every_reference(self):
        from PIL import Image
        from unittest.mock import patch
        with patch.object(sys, "path", [SCRIPTS, *sys.path]):
            from template_render import build_exemplar_comparison
        images = []
        for index in range(5):
            path = os.path.join(self.tmp, f"{index}.png")
            Image.new("RGB", (32, 32), (40 * index, 0, 0)).save(path)
            images.append(path)
        out = os.path.join(self.tmp, "comparison.png")
        used = build_exemplar_comparison(images[0], images[1:], out)
        self.assertEqual(used, images[1:])
        with Image.open(out) as sheet:
            self.assertIn((160, 0, 0), {color for _, color in sheet.getcolors(65536)})


class SlideReviewContract(unittest.TestCase):
    def test_priority_list_follows_findings_and_preserves_scoring(self):
        path = os.path.join(ROOT, "skills", "slide-quality-review-simulator-ja", "references", "rules.md")
        with open(path, encoding="utf-8") as stream:
            rules = stream.read()
        self.assertNotRegex(rules, r"(?i)top[- ]3\b")
        self.assertIn("修正点がなければ「なし」", rules)
        self.assertIn(">= 32/35", rules)
        self.assertIn("zero Fatal/Major Red Flags", rules)


class TokenLint(Fixture):
    def test_token_based_file_passes(self):
        r = run("token_lint.py", self.good, "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(json.loads(r.stdout)["pass"])

    def test_hardcoded_colour_and_font_fail(self):
        r = run("token_lint.py", self.bad, "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        codes = {v["code"] for v in json.loads(r.stdout)["results"][0]["violations"]}
        self.assertIn("HARDCODED_COLOR", codes)

    def test_missing_tokens_file_is_usage_error(self):
        r = run("token_lint.py", self.good, "--tokens", os.path.join(self.tmp, "missing.json"))
        self.assertEqual(r.returncode, 2)
        self.assertIn("not found", r.stderr)

    def test_missing_input_file_is_usage_error(self):
        r = run("token_lint.py", os.path.join(self.tmp, "nope.html"), "--tokens", self.tokens)
        self.assertEqual(r.returncode, 2)


class FontRoles(Fixture):
    """A brand's second face passes only through its own declared variable and stack."""

    def lint(self, declared):
        with open(self.tokens, encoding="utf-8") as f:
            tokens = json.load(f)
        tokens.setdefault("typography", {})["wordmark"] = {"css_variable": "--font-wordmark", "stack": '"Logo Face", sans-serif'}
        roles = os.path.join(self.tmp, "roles.json")
        with open(roles, "w", encoding="utf-8") as f:
            json.dump(tokens, f)
        page = os.path.join(self.tmp, "roles.html")
        with open(page, "w", encoding="utf-8") as f:
            f.write('<html data-design-tokens="x"><style>:root { --font-wordmark: ' + declared
                    + '; } .w { font-family: var(--font-wordmark); }</style><body></body></html>')
        r = run("token_lint.py", page, "--tokens", roles, "--json")
        return [v["code"] for v in json.loads(r.stdout)["results"][0]["violations"]]

    def test_declared_stack_passes(self):
        self.assertNotIn("UNRESOLVED_TOKEN", self.lint('"Logo Face", sans-serif'))

    def test_other_font_under_the_role_variable_fails(self):
        self.assertIn("UNRESOLVED_TOKEN", self.lint('"Comic Sans MS", sans-serif'))


class VisualGate(Fixture):
    def registry(self, status="registered"):
        p = os.path.join(self.tmp, "template_registry.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump({"templates": [{"template_id": "card", "status": status, "template_path": "good.html", "canvas": {"width": 800, "height": 400}}]}, f)
        return p

    def manifest(self, data):
        p = os.path.join(self.tmp, "manifest.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return p

    def test_registered_template_passes_dispatch(self):
        m = self.manifest({"visual_gate": {"template_id": "card"}})
        r = run("visual_gate.py", m, "--stage", "dispatch", "--registry", self.registry(), "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_unregistered_template_fails_dispatch(self):
        m = self.manifest({"visual_gate": {"template_id": "unknown"}})
        r = run("visual_gate.py", m, "--stage", "dispatch", "--registry", self.registry(), "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_blocked_template_fails_dispatch(self):
        m = self.manifest({"visual_gate": {"template_id": "card"}})
        r = run("visual_gate.py", m, "--stage", "dispatch", "--registry", self.registry("blocked"), "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_show_without_evidence_fails(self):
        m = self.manifest({"visual_gate": {"template_id": "card"}})
        r = run("visual_gate.py", m, "--stage", "show", "--registry", self.registry(), "--tokens", self.tokens, "--json")
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_missing_manifest_is_usage_error(self):
        r = run("visual_gate.py", os.path.join(self.tmp, "missing.json"), "--stage", "dispatch", "--registry", self.registry(), "--tokens", self.tokens)
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)


@unittest.skipUnless(HAVE_CHROME and HAVE_PIL, "Chrome or Pillow not installed")
class Render(Fixture):
    def registry(self, status="registered"):
        p = os.path.join(self.tmp, "template_registry.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump({"templates": [{"template_id": "card", "status": status, "template_path": "good.html",
                                      "canvas": {"width": 800, "height": 400},
                                      "safe_zones": {"desktop": {"safe_box_canvas_px": {"x": 0, "y": 0, "w": 800, "h": 400}},
                                                     "mobile": {"safe_box_canvas_px": {"x": 0, "y": 0, "w": 800, "h": 400}}}}]}, f)
        return p

    def render(self, template_id, registry):
        data = os.path.join(self.tmp, "data.json")
        with open(data, "w", encoding="utf-8") as f:
            json.dump({"headline": "見出し"}, f, ensure_ascii=False)
        out = os.path.join(self.tmp, "out.png")
        args = ["--template-id", template_id, "--data", data, "--out", out, "--registry", registry, "--tokens", self.tokens, "--template-root", self.tmp, "--json"]
        r = run("template_render.py", *args, cwd=self.tmp)
        return r, out

    def test_registered_template_renders_png(self):
        r, out = self.render("card", self.registry())
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(json.loads(r.stdout)["pass"])
        self.assertEqual(png_size(out), (800, 400))

    def test_browser_exit_before_page_reports_startup_failure(self):
        sys.path.insert(0, SCRIPTS)
        self.addCleanup(sys.path.remove, SCRIPTS)
        import template_render
        browser = os.path.join(self.tmp, "browser")
        with open(browser, "w", encoding="utf-8") as f:
            f.write("#!/bin/sh\necho 'startup unavailable' >&2\nexit 3\n")
        os.chmod(browser, 0o755)
        out = os.path.join(self.tmp, "failed.png")
        with self.assertRaisesRegex(RuntimeError, r"(?s)browser exited with code 3.*startup unavailable"):
            template_render.render_and_measure_dom(browser, self.good, 800, 400, out)
        self.assertFalse(os.path.exists(out))

    def test_unregistered_template_is_refused(self):
        r, out = self.render("unknown", self.registry())
        self.assertEqual(r.returncode, 1)
        self.assertIn("REFUSED", r.stderr)
        self.assertFalse(os.path.exists(out))

    def test_blocked_template_is_refused(self):
        r, out = self.render("card", self.registry("blocked"))
        self.assertEqual(r.returncode, 1)
        self.assertIn("REFUSED", r.stderr)


if __name__ == "__main__":
    unittest.main()
