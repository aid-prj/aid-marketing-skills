"""A look follows a shown order from the strategy before any design.

references/look-order.md of brand-identity-director holds the order: a changed
strategy reopens an approved look, and the person approves one page of tone and
manner before any example is searched for.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = "skills/brand-identity-director/references/look-order.md"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


class LookOrder(unittest.TestCase):
    def test_steps_stand_in_order(self):
        steps = re.findall(r"^## (\d)\. (.+)$", read(ORDER), re.M)
        self.assertEqual([number for number, _ in steps], list("0123456"))
        titles = [title.lower() for _, title in steps]
        for index, word in enumerate(
            ["still standing", "visual jobs", "reader's world", "tone and manner", "picks", "directions", "full look"]
        ):
            self.assertIn(word, titles[index])

    def test_the_page_comes_before_examples_and_steps_say_what_to_do(self):
        text = read(ORDER)
        self.assertIn("before a single reference is searched for", text)
        self.assertIn("what they are meant to do with it", text)
        for changed in ("strategy", "target", "benefit", "personality"):
            self.assertIn(changed, text.split("## 1.", 1)[0])

    def test_every_route_to_a_look_points_to_it(self):
        for path in (
            "skills/brand-identity-director/SKILL.md",
            "skills/brand-identity-director/references/method-entry.md",
            "skills/brand-identity-director/references/identity-system.md",
            "skills/brand-identity-director/references/existing-identity-adaptation.md",
            "docs/creative-decisions.md",
            "docs/Marketer_Problem_Spectrum_Chain_Router_v6.md",
        ):
            with self.subTest(path=path):
                self.assertIn("look-order.md", read(path))

    def test_the_option_skill_reaches_it_through_the_stage_board(self):
        self.assertIn("docs/creative-decisions.md", read("skills/visual-identity-option-generation/SKILL.md"))


if __name__ == "__main__":
    unittest.main()
