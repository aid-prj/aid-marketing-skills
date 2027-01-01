"""When checks cut the choices, the run finds more before showing them.

The method sits at the end of references/look-order.md of
brand-identity-director, and SKILL.md points to it from the directions rule.
"""
import os
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "skills/brand-identity-director/"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


class RefillAfterChecks(unittest.TestCase):
    def test_the_method_searches_again_and_keeps_the_checks(self):
        text = read(BASE + "references/look-order.md")
        self.assertIn("## When checks cut the choices, find more", text)
        section = text.split("## When checks cut the choices, find more", 1)[1]
        for line in (
            "references, directions and boards",
            "do not show that set yet",
            "using why the others failed",
            "Never lower a bar",
            "how many short it is",
        ):
            self.assertIn(line, section)

    def test_the_skill_page_points_to_it(self):
        self.assertIn("under when checks cut the choices", read(BASE + "SKILL.md"))


if __name__ == "__main__":
    unittest.main()
