import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LastPass(unittest.TestCase):
    def section(self):
        text = (ROOT / "docs/creative-decisions.md").read_text(encoding="utf-8")
        title = "### The last pass before anything is shown"
        self.assertEqual(text.count(title), 1)
        return text.split(title, 1)[1].split("\n### ", 1)[0]

    def test_five_checks_in_order(self):
        section = self.section()
        found = [section.index(f"**{name}.**") for name in
                 ("Purpose", "Cut", "Hierarchy", "Keep", "Proof")]
        self.assertEqual(found, sorted(found))

    def test_cut_keeps_examples_and_explanation(self):
        section = self.section()
        self.assertIn("pictures and examples", section)
        self.assertIn("a strategy keeps the explanation", section)

    def test_wording_is_read_for_speaker_and_box(self):
        section = self.section()
        self.assertIn("whose point of view is speaking", section)
        self.assertIn("defined to hold", section)

    def test_every_skill_reaches_the_document(self):
        missing = [p.parent.name for p in ROOT.glob("skills/*/SKILL.md")
                   if "docs/creative-decisions.md" not in p.read_text(encoding="utf-8")]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
