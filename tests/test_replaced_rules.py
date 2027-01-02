"""A replaced rule must be gone from every page a run reads."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import check_replaced_rules as gate  # noqa: E402


class ReplacedRules(unittest.TestCase):
    def test_library_says_none_of_them(self):
        rules = json.loads(gate.LIST.read_text(encoding="utf-8"))
        self.assertEqual(gate.check(gate.ROOT, rules), [])

    def test_a_forgotten_copy_is_found_and_records_are_left(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("skills/a/SKILL.md", "skills/a/references/HISTORY.md"):
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("Ask the person which\nsteps to skip.\n", encoding="utf-8")
            found = gate.check(tmp, [{"old": "ask the person which steps to skip", "now": "docs/x.md"}])
            self.assertEqual(len(found), 1, found)
            self.assertTrue(found[0].startswith("skills/a/SKILL.md"))


if __name__ == "__main__":
    unittest.main()
