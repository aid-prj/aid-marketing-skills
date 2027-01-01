import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LastPass(unittest.TestCase):
    def section(self):
        text = (ROOT / "docs/creative-decisions.md").read_text(encoding="utf-8")
        title = "### The last pass before anything is shown"
        self.assertEqual(text.count(title), 1)
        return text.split(title, 1)[1].split("\n### ", 1)[0]

    def test_six_checks_in_order(self):
        section = self.section()
        found = [section.index(f"**{name}.**") for name in
                 ("Purpose", "Cut", "Hierarchy", "Keep", "Proof", "Conduct")]
        self.assertEqual(found, sorted(found))

    def test_cut_keeps_examples_and_explanation(self):
        section = self.section()
        self.assertIn("pictures and examples", section)
        self.assertIn("a strategy keeps the explanation", section)

    def test_wording_is_read_for_speaker_and_box(self):
        section = self.section()
        self.assertIn("whose point of view is speaking", section)
        self.assertIn("defined to hold", section)

    def test_worst_reading_is_open_and_counts_small_remarks(self):
        section = self.section()
        self.assertIn("Would this person say it?", section)
        self.assertIn("One \"no\" fails the line", section)
        self.assertIn("Start with the open question", section)
        self.assertIn("any remark that a line felt off is a finding", section)
        self.assertIn("Mend what the line leaves out", section)

    def test_the_personality_sets_the_conduct(self):
        text = (ROOT / "docs/creative-decisions.md").read_text(encoding="utf-8")
        self.assertIn("The personality sets how the brand behaves", text)
        self.assertIn("the speaker keeps their own part", text)

    def test_no_personality_overrides_the_floor(self):
        text = (ROOT / "docs/creative-decisions.md").read_text(encoding="utf-8")
        self.assertIn("No brand shows a fault, whatever its personality", text)
        self.assertIn("never *whether*", text)
        self.assertIn("**Does it show a fault?**", self.section())
        sheet = (ROOT / "skills/brand-holotype/references/rules.md").read_text(encoding="utf-8")
        self.assertIn("**Fault shape**", sheet)

    def test_the_wording_pass_carries_the_same_check(self):
        text = (ROOT / "skills/ja-en-anti-slop/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("worst reading", text)
        self.assertIn("the-last-pass-before-anything-is-shown", text)

    def test_every_skill_reaches_the_document(self):
        missing = [p.parent.name for p in ROOT.glob("skills/*/SKILL.md")
                   if "docs/creative-decisions.md" not in p.read_text(encoding="utf-8")]
        self.assertEqual(missing, [])


if __name__ == "__main__":
    unittest.main()
