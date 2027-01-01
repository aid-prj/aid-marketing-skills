"""A skill must not tell the model that showing references needs no wait.

The person picks the real examples before anything creative is made
(docs/creative-decisions.md). A line about showing references or research that
calls it no approval stop has to say, in the same line, that the pick still
stops the work.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NO_STOP = re.compile(
    r"not (?:a|an additional) (?:stop for approval|approval gate|approval pause)"
    r"|without creating an approval pause|not a stop for approval",
    re.I,
)
ABOUT_REFERENCES = re.compile(r"reference|research|image", re.I)


def offending_lines(text):
    return [
        line for line in text.splitlines()
        if NO_STOP.search(line) and ABOUT_REFERENCES.search(line)
        and "pick" not in line.lower()
    ]


class PickIsAStop(unittest.TestCase):
    def test_no_skill_says_references_need_no_wait(self):
        found = []
        for base, _, names in os.walk(os.path.join(ROOT, "skills")):
            for name in names:
                if name.endswith(".md"):
                    path = os.path.join(base, name)
                    with open(path, encoding="utf-8") as handle:
                        for line in offending_lines(handle.read()):
                            found.append(f"{os.path.relpath(path, ROOT)}: {line[:120]}")
        self.assertEqual(found, [])

    def test_the_old_line_is_caught(self):
        old = "Show the researched reference images before the directions; not a stop for approval."
        self.assertEqual(offending_lines(old), [old])

    def test_the_stage_board_names_such_lines(self):
        path = os.path.join(ROOT, "docs", "creative-decisions.md")
        with open(path, encoding="utf-8") as handle:
            self.assertIn("never covers this pick", handle.read())


if __name__ == "__main__":
    unittest.main()
