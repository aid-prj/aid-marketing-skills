import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_dead_slugs.py"


class DeadSlugTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for name in ("marketing-problem-triage", "deliverable-rework-and-rebuild"):
            p = self.root / "skills" / name / "SKILL.md"
            p.parent.mkdir(parents=True)
            p.write_text("skill", encoding="utf-8")
        (self.root / "docs").mkdir()
        self.router = self.root / "docs" / "Marketer_Problem_Spectrum_Chain_Router_v6.md"

    def tearDown(self):
        self.tmp.cleanup()

    def run_check(self, text, *extra):
        self.router.write_text(text, encoding="utf-8")
        return subprocess.run([sys.executable, str(SCRIPT), str(self.root), "--json", *extra],
                              capture_output=True, text=True)

    def test_live_slug_passes(self):
        r = self.run_check("Follow deliverable-rework-and-rebuild.")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_truncated_bare_slug_fails(self):
        r = self.run_check("Follow the deliverable-rework-and rule.")
        self.assertEqual(r.returncode, 1)
        f = json.loads(r.stdout)["findings"][0]
        self.assertEqual((f["code"], f["slug"], f["closest"]), ("DEAD_SLUG", "deliverable-rework-and", "deliverable-rework-and-rebuild"))

    def test_backticked_and_path_slugs_fail(self):
        tick = chr(96)
        r = self.run_check("Use " + tick + "no-such-skill" + tick + " and skills/another-missing-skill/SKILL.md.")
        self.assertEqual(r.returncode, 1)
        self.assertEqual({f["slug"] for f in json.loads(r.stdout)["findings"]}, {"no-such-skill", "another-missing-skill"})

    def test_chain_slug_fails(self):
        (self.root / "chain.json").write_text(json.dumps({"capability_skills": [{"slug": "missing-skill"}]}))
        r = self.run_check("Follow deliverable-rework-and-rebuild.", "--chain", "chain.json")
        self.assertEqual(r.returncode, 1)

    def test_missing_input_is_an_error(self):
        self.router.write_text("", encoding="utf-8")
        self.router.unlink()
        r = subprocess.run([sys.executable, str(SCRIPT), str(self.root)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
