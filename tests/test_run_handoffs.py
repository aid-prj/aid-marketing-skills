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
