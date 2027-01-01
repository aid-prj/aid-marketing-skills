"""Picked brands are built from their own pictures, and the output is a brand board."""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "skills/brand-identity-director/"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


class PickedBrandsBoard(unittest.TestCase):
    def test_the_prompt_names_jobs_and_adds_nothing(self):
        text = read(BASE + "references/from-picked-brands.md")
        for line in (
            "attach them to the generator as image inputs",
            "what it does for that brand",
            "Add no looks, scenes, devices, styles or ideas of your own",
            "A piece that carries one is replaced",
            "change one thing in each variation",
        ):
            self.assertIn(line, text)

    def test_the_skill_page_points_to_it_and_asks_for_a_board(self):
        text = read(BASE + "SKILL.md")
        self.assertIn("references/from-picked-brands.md", text)
        self.assertIn("**The output is a brand board,**", text)
        self.assertIn("It reads on a phone", text)


if __name__ == "__main__":
    unittest.main()
