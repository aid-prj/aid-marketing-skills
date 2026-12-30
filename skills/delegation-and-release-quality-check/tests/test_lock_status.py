import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "scripts"))
import aid_dispatch_gate as gate

CASES = json.loads((TESTS / "lock_status_fixtures.json").read_text(encoding="utf-8"))


class LockStatusRegressionTests(unittest.TestCase):
    def test_explicit_status_in_both_gate_paths(self):
        parser = gate._explicit_lock_parser()
        with tempfile.TemporaryDirectory() as td:
            for c in CASES:
                with self.subTest(case=c["name"]):
                    p = Path(td) / "record.md"
                    p.write_text(c["text"], encoding="utf-8")
                    self.assertEqual(parser.parse_lock_status(c["text"])[0], c["expected"])
                    manifest_state, _ = gate.lock_status_from_text(c["text"])
                    receipt_state = gate._r_status_of_record(p)
                    if c["expected"] == "LOCKED":
                        self.assertEqual(manifest_state, "locked")
                        self.assertEqual(receipt_state, "LOCKED")
                    else:
                        self.assertNotEqual(manifest_state, "locked")
                        self.assertNotEqual(receipt_state, "LOCKED")
                        self.assertIn(c["expected"], receipt_state)
            self.assertEqual(gate._r_status_of_record(Path(td) / "absent.md"), "MISSING")

    @unittest.skipUnless((TESTS / "fixtures" / "pass_show_article" / "output_type_registry.json").exists(),
                         "requires current shared fixtures")
    def test_manifest_gate_uses_explicit_status(self):
        import subprocess
        with tempfile.TemporaryDirectory() as td:
            fixtures = Path(td) / "fixtures"
            shutil.copytree(TESTS / "fixtures", fixtures)
            base = fixtures / "pass_show_article"
            for c in CASES:
                with self.subTest(case=c["name"]):
                    # The strategy lock header carries its version, so the brief lock comparison can run;
                    # the case text under test (its status lines) is unchanged.
                    head, _, rest = c["text"].partition("\n")
                    (base / "locks" / "strategy-lock.md").write_text(head + "\nVersion: v3\n" + rest, encoding="utf-8")
                    r = subprocess.run([sys.executable, str(TESTS.parent / "scripts" / "aid_dispatch_gate.py"),
                                        str(base / "aid-run-manifest.yaml"), "--stage", "show",
                                        "--versions-file", str(fixtures / "versions.json"), "--json"],
                                       capture_output=True, text=True)
                    data = json.loads(r.stdout)[0]
                    fields = [x["field"] for x in data["missing"]]
                    if c["expected"] == "LOCKED":
                        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                    else:
                        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                        self.assertEqual(set(fields), {"foundation"}, r.stdout)


if __name__ == "__main__":
    unittest.main()
