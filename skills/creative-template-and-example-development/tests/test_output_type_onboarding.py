import copy
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
FIXTURE = SKILL.parent / "delegation-and-release-quality-check" / "tests" / "fixtures" / "pass_show_article"
SCRIPT = SKILL / "scripts" / "output_type_registry.py"
sys.path.insert(0, str(SCRIPT.parent))
import output_type_registry as reg


class OnboardingTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.base = Path(self.tmp.name) / "lib"
        shutil.copytree(FIXTURE, self.base)
        self.path = self.base / "new_registry.json"
        self.entry = copy.deepcopy(reg.load(self.base / "output_type_registry.json")["templates"][0])
        self.first = self.entry["exemplars"].pop(0)
        self.entry["exemplars"] = []
        self.tid = self.entry["template_id"]

    def tearDown(self):
        self.tmp.cleanup()

    def later(self, scores, **kw):
        c = copy.deepcopy(self.first)
        c.update(id="later-piece", created_at="2026-12-29 12:00 JST", scores=scores)
        c.update(kw)
        return c

    def test_register_first_exemplar_and_promote_better_piece(self):
        self.assertEqual(reg.register(self.path, self.entry), "registered")
        self.assertTrue(reg.check_registry(self.path, template_id=self.tid)[0])
        self.assertFalse(reg.check_registry(self.path, template_id=self.tid, allow_first_piece=True)[0])
        self.assertEqual(reg.consider(self.path, self.tid, self.first), "approved")
        self.assertFalse(reg.check_registry(self.path, template_id=self.tid)[0])
        better = self.later({"reader_understanding": 15, "next_action": 15})
        self.assertEqual(reg.consider(self.path, self.tid, better), "promoted")
        entry = reg.load(self.path)["templates"][0]
        self.assertEqual([e["id"] for e in reg.current_exemplars(entry)], ["later-piece"])
        self.assertEqual(entry["exemplars"][0]["status"], "superseded")

    def test_tie_or_regression_keeps_current_exemplar(self):
        reg.register(self.path, self.entry)
        reg.consider(self.path, self.tid, self.first)
        self.assertEqual(reg.consider(self.path, self.tid, self.later({"reader_understanding": 14, "next_action": 14})), "retained")
        self.assertEqual(reg.consider(self.path, self.tid, self.later({"reader_understanding": 15, "next_action": 13})), "retained")

    def test_incomplete_preparation_is_rejected(self):
        mutations = {
            "research date": lambda e: e["research"].pop("date"),
            "research sources": lambda e: e["research"].update(sources=[]),
            "live measurement": lambda e: e["safe_zones"]["mobile"].update(measurement_status="unmeasured"),
            "mock": lambda e: e["safe_zones"]["desktop"].update(evidence_source="mock_preview"),
            "template": lambda e: e.update(template_path="missing.html"),
            "stac": lambda e: e["stac"].update(status="draft"),
        }
        for name, mutate in mutations.items():
            with self.subTest(name=name):
                e = copy.deepcopy(self.entry)
                mutate(e)
                with self.assertRaises(ValueError):
                    reg.register(self.path, e)
                self.assertFalse(self.path.exists())

    def test_exemplar_requires_reader_test_and_non_maker_review(self):
        reg.register(self.path, self.entry)
        bad = []
        c = copy.deepcopy(self.first); c["non_maker_review"]["reviewer"] = c["maker"]; bad.append(c)
        c = copy.deepcopy(self.first); c["reader_test"]["verdict"] = "FAIL"; bad.append(c)
        c = copy.deepcopy(self.first); c["created_at"] = "2026-12-29 08:00 JST"; bad.append(c)
        c = copy.deepcopy(self.first); c["reader_test"]["criteria_id"] = "different"; bad.append(c)
        for c in bad:
            with self.subTest(candidate=c):
                with self.assertRaises(ValueError):
                    reg.consider(self.path, self.tid, c)

    def test_changed_criteria_invalidate_registration(self):
        reg.register(self.path, self.entry)
        reg.consider(self.path, self.tid, self.first)
        p = self.base / self.entry["stac"]["path"]
        p.write_text(p.read_text() + "\nChanged after locking.\n")
        errs, _ = reg.check_registry(self.path, template_id=self.tid)
        self.assertTrue(any("changed" in e for e in errs), errs)

    def test_legacy_reference_is_not_an_approved_exemplar(self):
        legacy = {"template_id": self.tid, "status": "active", "template_path": self.entry["template_path"],
                  "exemplars": [{"id": "old", "path": self.first["path"], "status": "approved_reference"}]}
        reg.save(self.path, {"templates": [legacy]})
        self.assertTrue(reg.check_registry(self.path, template_id=self.tid)[0])
        self.assertEqual(reg.onboard_existing(self.path, self.entry), "completed")
        self.assertTrue(reg.check_registry(self.path, template_id=self.tid)[0])

    def test_cli(self):
        f = self.base / "entry.json"
        f.write_text(json.dumps(self.entry))
        def run(*args):
            return subprocess.run([sys.executable, str(SCRIPT), *args, "--registry", str(self.path)], capture_output=True, text=True)
        self.assertEqual(run("register", "--input", str(f)).returncode, 0)
        self.assertEqual(run("check", "--template-id", self.tid).returncode, 1)
        f.write_text(json.dumps(self.first))
        self.assertEqual(run("exemplar", "--template-id", self.tid, "--input", str(f)).returncode, 0)
        self.assertEqual(run("check", "--template-id", self.tid).returncode, 0)


if __name__ == "__main__":
    unittest.main()
