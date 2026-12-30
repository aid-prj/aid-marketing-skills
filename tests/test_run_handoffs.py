"""Route and rendered decision-data checks. A DOM double does not test legibility."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Handoffs(unittest.TestCase):
    def test_route_record_can_retain_each_special_route(self):
        docs = ROOT / "docs"
        router = (docs / "Marketer_Problem_Spectrum_Chain_Router_v6.md").read_text(encoding="utf8")
        triage = (ROOT / "skills/front-door-triage/references/rules.md").read_text(encoding="utf8")
        rows = set(re.findall(r"^\| (\d+[A-Z]?) \|", router.split("### 2.3 ")[1].split("### 2.4 ")[0], re.M))
        for row in ("9A", "13A"):
            self.assertIn(row, rows)
            self.assertIn(row, router.split("### 2.4 ")[1].split("### 2.5 ")[0])
            self.assertIn(row, triage.split("Mandatory RouteRecord (R8)")[1].split("Field 8.")[0])
        self.assertTrue((docs / "run-evidence.md").is_file())

    @unittest.skipUnless(shutil.which("node"), "Node needed for the template scripts")
    def test_decision_content_reaches_the_render(self):
        setup = r"""
const assert = require("node:assert/strict");
const seen = [];
const context = {measureText: s=>({width:s.length*8}),fillText: s=>seen.push(s),
                 setTransform(){},fillRect(){}};
class Tag{
 constructor(){this.children=[];this.style={setProperty(){}};this.classList={add(){}};this.dataset={};}
 appendChild(c){c.cellIndex=this.children.length;this.children.push(c);return c}
 get cells(){return this.children} get rows(){return this.children}
 getContext(){return context} toDataURL(){return "image"}
 set textContent(s){this.text=s;seen.push(s)} get textContent(){return this.text}
}
const input = {field:"part",choice:"chosen",source:"observed",reason:"basis",
               rejected:"discarded",impact:"consequence"};
const document={createElement:()=>new Tag(),body:new Tag(),
 getElementById:id=>id.endsWith("data")?{textContent:JSON.stringify({decisions:[input]})}:new Tag()};
const getComputedStyle=()=>({getPropertyValue:()=>""});
"""
        files = [ROOT / "templates/chat-slide.html"]
        files.extend(ROOT / "skills" / name / "template/chat-sheet.html"
                     for name in ("perception-flow", "brand-holotype"))
        for path in files:
            with self.subTest(path=path):
                js, = re.findall(r"<script>(.*?)</script>", path.read_text(encoding="utf8"), re.S)
                result = subprocess.run(["node"], input=setup + "\n" + js +
                    "\nfor(const v of Object.values(input))assert(seen.includes(v),v);",
                    capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)


class BrowserHandoffs(unittest.TestCase):
    def test_real_template_output_at_phone_and_desktop_widths(self):
        import importlib.util
        if importlib.util.find_spec("playwright") is None:
            self.skipTest("Playwright unavailable. No display claim.")
        from playwright.sync_api import sync_playwright
        exe = next((p for p in map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "chrome")) if p), None)
        keys = ("field", "choice", "source", "reason", "rejected", "impact")
        decision = {key: key + "_evidence" for key in keys}
        pages = [ROOT / "templates/chat-slide.html"]
        pages.extend(ROOT / "skills" / name / "template/chat-sheet.html"
                     for name in ("brand-holotype", "perception-flow"))
        with sync_playwright() as pw:
            browser = pw.chromium.launch(executable_path=exe)
            try:
                for path in pages:
                    with self.subTest(path=path):
                        page = browser.new_page()
                        errors = []
                        page.on("pageerror", lambda error: errors.append(str(error)))
                        data = {"kind": "method", "title": "choice", "credit": "source",
                                "fields": [["field", "value"]], "decisions": [decision]}
                        raw = path.read_text(encoding="utf8")
                        self.assertEqual(raw.count(">null</script>"), 1)
                        page.set_content(raw.replace(">null</script>", ">" + json.dumps(data) + "</script>"))
                        self.assertFalse(errors, errors)
                        for width in (390, 1440):
                            page.set_viewport_size({"width": width, "height": 900})
                            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))
                            for value in decision.values():
                                cell = page.get_by_text(value, exact=True)
                                self.assertTrue(cell.is_visible(), value)
                                self.assertTrue(cell.evaluate(
                                    "el => el.getBoundingClientRect().right <= innerWidth && el.scrollWidth <= el.clientWidth"))
                            if path.name == "chat-slide.html":
                                self.assertTrue(page.locator("img").evaluate("el=>el.complete && el.naturalWidth>0"))
                            if path.parent.parent.name == "perception-flow":
                                self.assertTrue(page.locator(".w").evaluate("el => el.scrollWidth <= el.clientWidth"))
                            self.assertTrue(page.screenshot(full_page=True).startswith(b"\x89PNG"))
                        page.close()
            finally:
                browser.close()
