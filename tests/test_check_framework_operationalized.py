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

1. **Minto Pyramid Principle Check**: Verify one governing thought supported by 3-5 MECE points. PASS: governing thought is stated first and 3-5 MECE supporting points hold; FAIL: points overlap or exceed 5 without grouping. Library operating threshold (not from Minto): the 3-5 range is a library structure limit.
2. **Sweller Cognitive Load Check**: Count distinct visual elements per slide. PASS: <= 4 distinct element groups per slide; FAIL: >= 5 competing groups appear. Library operating threshold (not from Sweller): the 4-group cap is a library slide-density limit.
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


PROBE_FW = """---
name: probe-skill
version: "1.0.0"
---
## Primary Frameworks
1. **Pyramid Principle** - Barbara Minto, *The Pyramid Principle*, 2009. *Governs:* top-down structure.
"""

PROBE_CASES = """skill: probe-skill
skill_version: "1.0.0"
cases:
  pyramid-gate-fail-bottom-up:
    prompt: "Bad draft violating Pyramid Principle without top-down structure"
    pass:
      - "Flags violation of Pyramid Principle and triggers HOLD"
    fail:
      - "Accepts bottom-up draft"
"""

PROBE_GOOD_ASSERTS = {
    "cases": {
        "pyramid-gate-fail-bottom-up": {
            "rubric": {
                "pass_if_all_true": ["Flags violation of Pyramid Principle and triggers HOLD"],
                "fail_if_any_true": ["Accepts bottom-up draft"],
            },
            "answer_checks": {"must_include_any": ["Pyramid", "HOLD"], "must_not_include": []},
        }
    }
}

PROBE_KEYWORD_ASSERTS = {
    "cases": {
        "pyramid-gate-fail-bottom-up": {
            "rubric": {"pass_if_all_true": ["Mentions Pyramid"], "fail_if_any_true": ["Missing"]},
            "answer_checks": {"must_include_any": ["Pyramid", "Minto"], "must_not_include": []},
        }
    }
}

REAL_GATE = "\n## Procedure\n1. **Minto Pyramid Principle Gate**: Check the outline. PASS: conclusion is stated in the first 2 lines; FAIL: conclusion is buried below background. Library operating threshold (not from Minto): the 2-line placement is a library limit.\n"


class TestFakeGateBlindSpots(unittest.TestCase):
    def _run(self, body, asserts=PROBE_GOOD_ASSERTS):
        return cfo.check_skill_operationalized("probe-skill", {"SKILL.md": PROBE_FW + body}, PROBE_CASES, asserts)

    def test_heading_only_gate_fails(self):
        self.assertEqual(self._run("\n## Procedure\n### Pyramid Principle Gate (PASS / FAIL >= 1)\n")["status"], "FAIL")

    def test_prose_pass_fail_without_condition_fails(self):
        self.assertEqual(self._run("\n## Procedure\n- Check Pyramid Principle so you pass the review and do not fail >= 1 reader.\n")["status"], "FAIL")

    def test_vague_pass_if_good_fail_if_bad_fails(self):
        self.assertEqual(self._run("\n## Procedure\n- Apply Pyramid Principle: PASS if good, FAIL if bad, must check.\n")["status"], "FAIL")

    def test_keyword_only_eval_fails(self):
        res = self._run(REAL_GATE, PROBE_KEYWORD_ASSERTS)
        self.assertEqual(res["status"], "FAIL")
        self.assertTrue(any("keyword-only" in f for f in res["failures"]))

    def test_real_gate_with_behavioral_eval_passes(self):
        self.assertEqual(self._run(REAL_GATE)["status"], "PASS")


class TestThresholdAttribution(unittest.TestCase):
    def _run(self, gate):
        return cfo.check_skill_operationalized("probe-skill", {"SKILL.md": PROBE_FW + "\n## Procedure\n" + gate + "\n"}, PROBE_CASES, PROBE_GOOD_ASSERTS)

    def test_unlabelled_author_threshold_fails(self):
        res = self._run("1. **Minto Pyramid Principle Gate**: Check outline. PASS: governing thought is in the first 12 words; FAIL: governing thought is buried.")
        self.assertEqual(res["status"], "FAIL")
        self.assertTrue(any("unlabelled numeric threshold" in f for f in res["failures"]))

    def test_library_label_passes(self):
        res = self._run("1. **Minto Pyramid Principle Gate**: Check outline. PASS: governing thought is in the first 12 words; FAIL: governing thought is buried. Library operating threshold (not from Minto): the 12-word window is a library limit.")
        self.assertEqual(res["status"], "PASS")

    def test_cited_page_passes(self):
        res = self._run("1. **Minto Pyramid Principle Gate**: Check outline (pp. 5-9). PASS: governing thought is in the first 12 words; FAIL: governing thought is buried.")
        self.assertEqual(res["status"], "PASS")

    def test_label_without_reason_fails(self):
        res = self._run("1. **Minto Pyramid Principle Gate**: Check outline. PASS: governing thought is in the first 12 words; FAIL: governing thought is buried. Library operating threshold (not from Minto):")
        self.assertEqual(res["status"], "FAIL")
