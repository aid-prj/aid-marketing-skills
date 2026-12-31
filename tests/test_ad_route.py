from copy import deepcopy
from pathlib import Path
from unittest import TestCase
from scripts.check_skill_size import ENTRY, CLIENT
from scripts.produce_ad import bind

ROOT = Path(__file__).resolve().parents[1]


class Agency(TestCase):
    def test_direct_calls_and_router_share_agency_rules(self):
        files = list((ROOT/"skills").glob("*/SKILL.md"))
        self.assertTrue(files)
        for p in files:
            self.assertTrue(p.read_bytes().partition(b"\n---\n")[2].startswith(ENTRY + CLIENT), p)
        docs = ROOT/"docs"
        route = (docs/"Marketer_Problem_Spectrum_Chain_Router_v6.md").read_text()
        c = route.split("### Chain 5:", 1)[1].split("### Chain 6:", 1)[0]
        self.assertNotIn("owner is not asked to choose", c)
        for token in ("Ad entry from zero", "client choose", "ad-production.md"):
            self.assertIn(token, c)
        self.assertIn("ad-production.md", (docs/"creative-decisions.md").read_text())
        for p in docs.glob("*Router*.md"):
            if "creative-decisions.md" in p.read_text():
                self.assertIn("agency-decisions-take-precedence", p.read_text())

    def test_only_matched_sources_and_finishes_reach_production(self):
        record = dict(creative=dict(options=[dict(id=1, trace={"X": {"ref":"a"}})],
                                    selection=dict(id=1), board=dict(examples=[dict(id="a", url="u")])))
        checked = dict(evidence=dict(status="unproven", choice="recommended", options_key="k", decisions={"X":{}}))
        spec = dict(option=1, options_key="k", storyboard="s", cast="c", voice="v", locations="l", edit="e",
                    scenes=[dict(prompt="p", references=["a"])], references={"a": dict(url="u")})
        result = bind(record, checked, spec)
        self.assertFalse(result["approved"] or result["publication"] or result["spend"])
        for k, v in [("option",2), ("options_key","t"), ("references",{}),
                     ("scenes",[]), ("cast",""), ("references",{"a":{"url":"b"}})]:
            with self.assertRaises(ValueError):
                bind(record, checked, dict(spec, **{k:v}))
        for k,v in (("choice","pending"), ("status","legacy"), ("decisions",{})):
            changed = deepcopy(checked)
            changed["evidence"][k] = v
            with self.assertRaises(ValueError):
                bind(record, changed, spec)

    def test_secondary_cli_requires_research_before_encoding(self):
        import subprocess
        import sys
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as folder:
            target = Path(folder) / "cut.mp4"
            cmd = [sys.executable, str(ROOT/"scripts/render_motion_ad.py"), "in.json", str(target)]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("--record", result.stderr)
            self.assertIn("--images", result.stderr)
            self.assertFalse(target.exists())

    def test_scored_path_and_selected_words(self):
        row = dict(id="I", text="XY", trace={"X": {"ref":"a"}})
        record = dict(creative=dict(options=[row], selection=dict(id="I"),
                                   board=dict(examples=[dict(id="a", url="u")])))
        checked = dict(evidence=dict(status="unproven", choice="recommended", options_key="k", decisions={"X":{}}))
        spec = dict(option="I", options_key="k", storyboard="s", cast="c", voice="v", locations="l", edit="e",
                    scenes=[dict(title="X\nY", prompt="p", references=["a"])], references={"a": dict(url="u")})
        bind(record, checked, spec)
        with self.assertRaises(ValueError):
            bind(dict(record, preflight=dict(rounds=[[row]])), checked, spec)
        spec["scenes"][0]["title"] = "XZ"
        with self.assertRaises(ValueError):
            bind(record, checked, spec)
