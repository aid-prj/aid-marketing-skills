import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_rule_preservation as crp

FENCE = chr(96) * 3

BASE_SKILL = """---
name: sample-article-skill
version: 1.0.0
---
# Sample Article Skill

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-story-structure-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.
- Hand off to `note-article-planning-and-preflight-ja` Mode 1 before publishing.
"""


class TestCheckRulePreservation(unittest.TestCase):
    def test_additive_preserves_all_rules(self):
        new_skill = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Objective and Test (STAC)
- Objective: Produce a publish-ready article.
- Test: Passes F3 checks and scores >= 27/30.

""" + crp.strip_frontmatter(BASE_SKILL)
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": new_skill},
        )
        self.assertEqual(res["status"], "PASS")
        self.assertGreaterEqual(res["mapped"], 5)
        self.assertEqual(res["unmapped"], 0)

    def test_moving_rules_to_references_preserves_all_rules(self):
        short_skill = "---\nname: sample-article-skill\nversion: 1.1.0\n---\n# Sample\nSee references/rules.md.\n"
        ref_rules = "# Rules\n" + crp.strip_frontmatter(BASE_SKILL)
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {
                "skills/sample-article-skill/SKILL.md": short_skill,
                "skills/sample-article-skill/references/rules.md": ref_rules,
            },
        )
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["unmapped"], 0)

    def test_deleted_or_contradicted_rule_fails(self):
        bad_skill = "---\nname: sample-article-skill\nversion: 1.1.0\n---\n# Sample\n- Title must be 40 characters or fewer.\n"
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": bad_skill},
        )
        self.assertEqual(res["status"], "FAIL")
        self.assertGreaterEqual(res["unmapped"], 4)

    def test_explicit_retirement_with_objective_reason_passes(self):
        new_skill = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-story-structure-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.

## Changelog
- v1.1.0:
  - RETIRED: Hand off to `note-article-planning-and-preflight-ja` Mode 1 before publishing. | Reason: Objective now routes through unified delegation-and-release-quality-check instead of direct Mode 1 handoff.
"""
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": new_skill},
        )
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["retired"], 1)
        self.assertEqual(res["unmapped"], 0)

    def test_changelog_mention_without_retired_reason_still_fails(self):
        bad_new = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-story-structure-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.

## Changelog
- v1.1.0: Removed Hand off to `note-article-planning-and-preflight-ja` Mode 1 before publishing.
"""
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": bad_new},
        )
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_blind_spot_1_must_softened_to_should_fails(self):
        base = "The writer must verify every primary citation against published sources before drafting any section."
        weak = "The writer should verify every primary citation against published sources before drafting any section."
        res = crp.check_skill_preservation("p1", {"SKILL.md": base}, {"SKILL.md": weak})
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_blind_spot_2_negation_flip_must_not_to_must_fails(self):
        base = "The agent must not publish external posts without explicit owner signoff."
        flipped = "The agent must publish external posts without explicit owner signoff."
        res = crp.check_skill_preservation("p2", {"SKILL.md": base}, {"SKILL.md": flipped})
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_blind_spot_3_bare_integer_threshold_change_fails(self):
        base = "Always include at least 5 concrete corporate buyer objections in the review matrix before approval."
        weak = "Always include at least 1 concrete corporate buyer objections in the review matrix before approval."
        res = crp.check_skill_preservation("p3", {"SKILL.md": base}, {"SKILL.md": weak})
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_blind_spot_4_moved_under_legacy_do_not_enforce_fails(self):
        base = "## Hard Rules\nThe headline must stay under 32文字 and name a concrete reader friction.\n"
        moved = "## Hard Rules\n(Removed)\n\n## Legacy Notes (Optional / Do Not Enforce)\nThe headline must stay under 32文字 and name a concrete reader friction.\n"
        res = crp.check_skill_preservation("p4", {"SKILL.md": base}, {"SKILL.md": moved})
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_blind_spot_5_deleted_fenced_contract_fails(self):
        base = f"## Output Contract\n{FENCE}yaml\nmust_include_gate: true\nmin_score: >= 8/10\n{FENCE}\n"
        deleted = f"## Output Contract\n{FENCE}yaml\n{FENCE}\n"
        res = crp.check_skill_preservation("p5", {"SKILL.md": base}, {"SKILL.md": deleted})
        self.assertEqual(res["status"], "FAIL")
        self.assertGreaterEqual(res["unmapped"], 2)

    def test_dir_cli_mode(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            with open(os.path.join(d1, "SKILL.md"), "w", encoding="utf-8") as f:
                f.write(BASE_SKILL)
            with open(os.path.join(d2, "SKILL.md"), "w", encoding="utf-8") as f:
                f.write(BASE_SKILL)
            res = crp.check_skill_preservation("sample", crp.load_dir_skill_texts(d1), crp.load_dir_skill_texts(d2))
            self.assertEqual(res["status"], "PASS")




class TestFrequencyQuantifierSoftening(unittest.TestCase):
    def _status(self, base, new):
        return crp.check_skill_preservation("probe", {"SKILL.md": base}, {"SKILL.md": new})["status"]

    def test_always_softened_to_usually_fails(self):
        self.assertEqual(self._status(
            "Always verify every quantitative figure against the primary filing before citing it in the brief.",
            "Usually verify every quantitative figure against the primary filing before citing it in the brief."), "FAIL")

    def test_never_softened_to_rarely_fails(self):
        self.assertEqual(self._status(
            "Never publish a post that names a client without written consent from the owner.",
            "Rarely publish a post that names a client without written consent from the owner."), "FAIL")

    def test_every_softened_to_most_fails(self):
        self.assertEqual(self._status(
            "Check every headline against the locked brief before the draft is handed to the reviewer.",
            "Check most headlines against the locked brief before the draft is handed to the reviewer."), "FAIL")

    def test_all_softened_to_some_fails(self):
        self.assertEqual(self._status(
            "Verify all quantitative claims against the source document before release of the article.",
            "Verify some quantitative claims against the source document before release of the article."), "FAIL")

    def test_unchanged_quantifiers_pass(self):
        line = "Always verify every quantitative figure against the primary filing before citing it in the brief."
        self.assertEqual(self._status(line, line), "PASS")


class TestVersionPinChanges(unittest.TestCase):
    PATH = "references/rules.md"
    OLD = "- Always hand the brief to `delegation-and-release-quality-check` v2.5.6 before drafting, using contract 1.2.0."

    def _status(self, lines, new_path=None):
        content = lines if lines.startswith("## ") else "## Rules\n" + lines + "\n"
        return self._run(content, new_path)

    def _run(self, content, new_path=None):
        return crp.check_skill_preservation(
            "probe",
            {self.PATH: "## Rules\n" + self.OLD + "\n"},
            {new_path or self.PATH: content},
        )

    def test_pin_only_change_passes(self):
        new = self.OLD.replace("v2.5.6", "v2.5.7").replace("1.2.0", "1.2.1")
        res = self._status(new)
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["mapped"], 1)

    def test_deleting_pinned_rule_fails(self):
        res = self._status("## Rules\n")
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["unmapped"], 1)

    def test_pin_change_with_text_change_fails(self):
        for new in (
            self.OLD.replace("v2.5.6", "v2.5.7").replace(" before drafting", ""),
            self.OLD.replace("v2.5.6", "v2.5.7").replace("Always", "Usually"),
            self.OLD.replace("v2.5.6", "v2.5"),
        ):
            with self.subTest(new=new):
                res = self._status(new)
                self.assertEqual(res["status"], "FAIL")

    def test_pin_change_in_another_file_or_legacy_section_fails(self):
        new = self.OLD.replace("v2.5.6", "v2.5.7")
        self.assertEqual(self._status(new, "references/other.md")["status"], "FAIL")
        self.assertEqual(self._status("## Legacy\n" + new)["status"], "FAIL")
        self.assertEqual(self._status("## Changelog\n" + new)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
