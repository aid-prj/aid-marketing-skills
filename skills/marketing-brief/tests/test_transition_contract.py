"""Tests for the Perception Flow Model transition fields (marketing-brief v1.2.0).

Objective: a brief under the transition contract records the transition row, the
perception before and after contact, the Brand Holotype Model personality tone, the
action standards, both sign-offs with dates, and the no-unbriefed-rework rule.
Briefs written under 1.1.x keep passing under the 1.1 contract.
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "check_marketing_brief.py"
FIX = HERE / "fixtures"
LEGACY = (FIX / "good_brief.md").read_text(encoding="utf-8")
TRANSITION = (FIX / "transition_brief.md").read_text(encoding="utf-8")
CASCADE = ["--require-cascade", "--first-draft-at", "2026-12-29 10:00"]


def run(text, extra=CASCADE):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
        f.write(text)
    r = subprocess.run([sys.executable, str(SCRIPT), f.name, *extra], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def drop_line(text, prefix):
    return "\n".join(ln for ln in text.splitlines() if not ln.startswith(prefix)) + "\n"


def set_line(text, prefix, new):
    return "\n".join(new if ln.startswith(prefix) else ln for ln in text.splitlines()) + "\n"


class TransitionContractTests(unittest.TestCase):
    def test_transition_brief_passes(self):
        code, out = run(TRANSITION)
        self.assertEqual(code, 0, out)

    def test_legacy_1_1_brief_still_passes(self):
        self.assertNotIn("Brief contract", LEGACY)
        code, out = run(LEGACY)
        self.assertEqual(code, 0, out)

    def test_legacy_1_1_brief_keeps_its_own_failures(self):
        code, out = run(LEGACY.replace("Status: accepted", "Status: draft"))
        self.assertEqual(code, 1, out)
        self.assertIn("NOT_ACCEPTED", out)
        self.assertNotIn("TRANSITION_MISSING", out)

    def test_declared_contract_without_fields_fails_each_field(self):
        t = LEGACY.replace("Date: 2026-12-29\n", "Date: 2026-12-29\nBrief contract: transition 1.2\n", 1)
        code, out = run(t)
        self.assertEqual(code, 1, out)
        for c in ("TRANSITION_MISSING", "BEFORE_PERCEPTION_MISSING", "AFTER_PERCEPTION_MISSING",
                  "PERSONALITY_TONE_MISSING", "ACTION_STANDARDS_MISSING", "DUAL_SIGNOFF_MISSING",
                  "UNBRIEFED_REWORK_RULE_MISSING"):
            self.assertIn(c, out)

    def test_each_missing_field_fails_with_its_code(self):
        cases = [
            ("Perception Flow Model transition:", "TRANSITION_MISSING"),
            ("Before perception:", "BEFORE_PERCEPTION_MISSING"),
            ("After perception:", "AFTER_PERCEPTION_MISSING"),
            ("Personality tone:", "PERSONALITY_TONE_MISSING"),
            ("Action standards:", "ACTION_STANDARDS_MISSING"),
            ("Client sign-off:", "DUAL_SIGNOFF_MISSING"),
            ("Agency sign-off:", "DUAL_SIGNOFF_MISSING"),
            ("Unbriefed rework:", "UNBRIEFED_REWORK_RULE_MISSING"),
        ]
        for prefix, code_name in cases:
            with self.subTest(field=prefix):
                code, out = run(drop_line(TRANSITION, prefix))
                self.assertEqual(code, 1, out)
                self.assertIn(code_name, out)

    def test_placeholder_field_counts_as_missing(self):
        code, out = run(set_line(TRANSITION, "Action standards:", "Action standards: <TBD>"))
        self.assertEqual(code, 1, out)
        self.assertIn("ACTION_STANDARDS_MISSING", out)

    def test_one_transition_field_without_declaration_enters_contract(self):
        t = drop_line(TRANSITION, "Brief contract:")
        code, out = run(drop_line(t, "Personality tone:"))
        self.assertEqual(code, 1, out)
        self.assertIn("PERSONALITY_TONE_MISSING", out)

    def test_same_before_and_after_fails(self):
        t = set_line(TRANSITION, "After perception:", "After perception: I know planning takes time, but I have not looked for a better way.")
        code, out = run(t)
        self.assertEqual(code, 1, out)
        self.assertIn("PERCEPTION_NO_SHIFT", out)

    def test_undated_signoff_fails(self):
        for prefix in ("Client signed at:", "Agency signed at:"):
            with self.subTest(field=prefix):
                code, out = run(drop_line(TRANSITION, prefix))
                self.assertEqual(code, 1, out)
                self.assertIn("DUAL_SIGNOFF_UNDATED", out)

    def test_rework_rule_that_allows_unbriefed_requests_fails(self):
        for value in ("Unbriefed rework: allowed", "Unbriefed rework: the client may add requests later"):
            with self.subTest(value=value):
                code, out = run(set_line(TRANSITION, "Unbriefed rework:", value))
                self.assertEqual(code, 1, out)
                self.assertIn("UNBRIEFED_REWORK_RULE_WEAK", out)

    def test_japanese_labels_are_read(self):
        t = TRANSITION
        for en, ja in (("Perception Flow Model transition:", "遷移:"), ("Before perception:", "事前のパーセプション:"),
                       ("After perception:", "事後のパーセプション:"), ("Personality tone:", "トーン＆マナー:"),
                       ("Action standards:", "アクション・スタンダード:"), ("Client sign-off:", "クライアント責任者:"),
                       ("Agency sign-off:", "代理店責任者:"), ("Client signed at:", "クライアント承認日:"),
                       ("Agency signed at:", "代理店承認日:")):
            t = t.replace("\n" + en, "\n" + ja)
        t = t.replace("\nUnbriefed rework: requests not written in this brief are not added after the proposal; a real change goes through a revised, re-signed brief",
                      "\nブリーフにない要求: 提案後に追加しない。変更は再署名した改訂ブリーフで行う")
        code, out = run(t)
        self.assertEqual(code, 0, out)

    def test_shipped_template_declares_contract_and_fields(self):
        tpl = (HERE.parent / "assets" / "brief-template.md").read_text(encoding="utf-8")
        self.assertIn("Brief contract: transition 1.2", tpl)
        for label in ("Before perception:", "After perception:", "Personality tone:", "Action standards:",
                      "Client sign-off:", "Agency sign-off:", "Unbriefed rework:"):
            self.assertIn(label, tpl)
        # An unfilled template fails, because its placeholders are not decisions.
        code, out = run(tpl)
        self.assertNotEqual(code, 0, out)

    def test_creative_brief_template_exists_with_generic_name(self):
        assets = HERE.parent / "assets"
        p = assets / "creative-brief-template.md"
        self.assertTrue(p.is_file())
        text = p.read_text(encoding="utf-8")
        for label in ("Before perception", "After perception", "Tone and manner", "Action standard", "Agency lead signature", "Client lead signature", "No unbriefed rework"):
            self.assertIn(label, text)


if __name__ == "__main__":
    unittest.main()
