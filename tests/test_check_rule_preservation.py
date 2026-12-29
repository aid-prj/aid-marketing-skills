import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import check_rule_preservation as crp


BASE_SKILL = """---
name: sample-article-skill
version: 1.0.0
---
# Sample Article Skill

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-narrative-arc-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.
- Hand off to `japanese-note-channel` Mode 1 before publishing.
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
        self.assertEqual(res["retired"], 0)

    def test_moving_rules_to_references_preserves_all_rules(self):
        short_skill = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Objective and Test (STAC)
- Objective: Produce a publish-ready article.

See `references/rules.md` for full F3 spec.
"""
        ref_rules = """# Rules

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-narrative-arc-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.
- Hand off to `japanese-note-channel` Mode 1 before publishing.
"""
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
        bad_skill = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Output Spec
- Title must be 40 characters or fewer.
"""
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
- Choose Arc A or Arc B from `editorial-narrative-arc-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.

## Changelog
- v1.1.0:
  - RETIRED: Hand off to `japanese-note-channel` Mode 1 before publishing. | Reason: Objective now routes through unified dispatch-quality-gate instead of direct Mode 1 handoff.
"""
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": new_skill},
        )
        self.assertEqual(res["status"], "PASS")
        self.assertEqual(res["retired"], 1)
        self.assertEqual(res["unmapped"], 0)

    def test_dir_cli_mode(self):
        with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
            with open(os.path.join(d1, "SKILL.md"), "w", encoding="utf-8") as f:
                f.write(BASE_SKILL)
            with open(os.path.join(d2, "SKILL.md"), "w", encoding="utf-8") as f:
                f.write(BASE_SKILL)
            base_t = crp.load_dir_skill_texts(d1)
            new_t = crp.load_dir_skill_texts(d2)
            res = crp.check_skill_preservation("sample", base_t, new_t)
            self.assertEqual(res["status"], "PASS")


    def test_changelog_mention_without_retired_reason_still_fails(self):
        bad_new = """---
name: sample-article-skill
version: 1.1.0
---
# Sample Article Skill

## Output Spec (F3)
- Search query MUST be front-loaded in 28-32 full-width characters.
- Note headline must be 45 characters or fewer.
- Choose Arc A or Arc B from `editorial-narrative-arc-ja`.
- Hold output (HOLD: Framework Run Required) if no framework run is attached.

## Changelog
- v1.1.0: Removed Hand off to `japanese-note-channel` Mode 1 before publishing.
"""
        res = crp.check_skill_preservation(
            "sample-article-skill",
            {"skills/sample-article-skill/SKILL.md": BASE_SKILL},
            {"skills/sample-article-skill/SKILL.md": bad_new},
        )
        self.assertEqual(res["status"], "FAIL")
        self.assertEqual(res["retired"], 0)
        self.assertEqual(res["unmapped"], 1)


if __name__ == "__main__":
    unittest.main()
