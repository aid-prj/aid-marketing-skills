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

    def test_the_board_shows_the_real_places_the_brand_meets_people(self):
        text = read(BASE + "references/brand-board.md")
        for line in (
            "Variations, tests and candidates are for choosing; they are not the board",
            "where this brand really meets its people",
            "Each colour with its job and its code",
            "One consistent photo treatment",
            "disclaimer lines",
            "never return a key visual",
            "one brand board and one key visual",
            "following that board",
            "in a single generation from the references",
            "where its user meets and uses it",
            "exactly as a user would see it",
            "no placeholder bars",
        ):
            self.assertIn(line, text)
        self.assertIn("references/brand-board.md", read(BASE + "SKILL.md"))


if __name__ == "__main__":
    unittest.main()
