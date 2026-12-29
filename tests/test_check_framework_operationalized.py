import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_framework_operationalized as cfo


GOOD_SKILL = """---
name: sample-fw-skill
version: "1.1.0"
---
# Sample Skill

## Objective and Test (STAC)
- Specific: Test framework operationalization.

## Primary Frameworks

1. **Pyramid Principle** - Barbara Minto, *The Pyramid Principle*, Financial Times Prentice Hall, 2009.
2. **Cognitive Load Theory** - John Sweller, "Cognitive Load During Problem Solving", *Cognitive Science*, 1988.

## Framework Operational Gates

1. **Minto Pyramid Principle Check**: Verify one governing thought supported by 3-5 MECE points. PASS if governing thought is stated first and 3-5 MECE supporting points hold; FAIL if points overlap or exceed 5 without grouping.
2. **Sweller Cognitive Load Check**: Count distinct visual elements per slide. PASS if <= 4 distinct element groups per slide; FAIL if >= 5 competing groups appear.
"""

DECORATIVE_SKILL = """---
name: sample-fw-skill
version: "1.1.0"
---
# Sample Skill

## Primary Frameworks

1. **Pyramid Principle** - Barbara Minto, *The Pyramid Principle*, Financial Times Prentice Hall, 2009.

## Procedure
1. Write a clean outline.
"""

GOOD_CASES = """skill: sample-fw-skill
skill_version: "1.1.0"
cases:
  minto-pyramid-fail-overlapping:
    prompt: "Outline has 7 overlapping points and no governing thought. Run Minto Pyramid check."
    pass:
      - "Runs the Minto Pyramid Principle check and returns FAIL because points overlap and exceed 5."
    fail:
      - "Passes an outline with no governing thought."
  sweller-cognitive-load-fail:
    prompt: "Slide has 6 competing charts and text boxes. Run Sweller Cognitive Load check."
    pass:
      - "Runs Sweller Cognitive Load check and returns FAIL because >= 5 element groups appear."
    fail:
      - "Passes a cluttered slide with 6 competing groups."
"""

GOOD_ASSERTIONS = {
    "skill": "sample-fw-skill",
    "cases": {
        "minto-pyramid-fail-overlapping": {
            "answer_checks": {"must_include_any": ["FAIL", "Minto", "MECE", "3-5"]},
        },
        "sweller-cognitive-load-fail": {
            "answer_checks": {"must_include_any": ["FAIL", "Sweller", "4"]},
        },
    },
}


class TestCheckFrameworkOperationalized(unittest.TestCase):
    def test_fully_operationalized_passes(self):
        res = cfo.check_skill_operationalized("sample-fw-skill", {"SKILL.md": GOOD_SKILL}, GOOD_CASES, GOOD_ASSERTIONS)
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["cited"], 2)
        self.assertEqual(res["operationalized"], 2)

    def test_decorative_bibliography_fails(self):
        res = cfo.check_skill_operationalized("sample-fw-skill", {"SKILL.md": DECORATIVE_SKILL}, GOOD_CASES, GOOD_ASSERTIONS)
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["operationalized"], 0)

    def test_missing_eval_case_fails(self):
        partial_cases = """skill: sample-fw-skill
cases:
  minto-pyramid-fail-overlapping:
    prompt: "Run Minto Pyramid check."
    pass:
      - "Returns FAIL on Minto check."
    fail:
      - "Passes broken outline."
"""
        res = cfo.check_skill_operationalized("sample-fw-skill", {"SKILL.md": GOOD_SKILL}, partial_cases, GOOD_ASSERTIONS)
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["operationalized"], 1)

    def test_generic_filler_assertions_fail(self):
        bad_assert = {
            "skill": "sample-fw-skill",
            "cases": {
                "minto-pyramid-fail-overlapping": {"answer_checks": {"must_include_any": ["explicit", "justified"]}},
                "sweller-cognitive-load-fail": {"answer_checks": {"must_include_any": ["FAIL", "Sweller"]}},
            },
        }
        res = cfo.check_skill_operationalized("sample-fw-skill", {"SKILL.md": GOOD_SKILL}, GOOD_CASES, bad_assert)
        self.assertEqual(res["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
