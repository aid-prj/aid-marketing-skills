"""Check the active instructions and evaluation criteria, excluding change history."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


def instructions(name, file="SKILL.md"):
    text = (ROOT / "skills" / name / file).read_text(encoding="utf-8")
    return re.sub(r"^## Changelog\b.*?(?=^## |\Z)", "", text, flags=re.M | re.S)


class DraftScope(unittest.TestCase):
    def test_launch_checks_cover_the_actual_set(self):
        name = "first-week-on-x"
        texts = [instructions(name), instructions(name, "references/rules.md")]
        for file in ("cases.yaml", "assertions.json"):
            texts.append((ROOT / "evals" / name / file).read_text(encoding="utf-8"))
        for text in texts:
            self.assertNotRegex(text.lower(), r"(?:3|three) (?:launch|finished) posts|"
                                               r"(?:5|five) (?:reply-search )?phrases|"
                                               r"always write three posts|探す言葉五つ")
        self.assertIn("every post", texts[0])
        self.assertIn("every reply-search phrase", texts[0])
        self.assertIn("An empty set cannot pass", texts[0])
        self.assertIn("a person sends", texts[1])

    def test_editorial_gates_use_the_brief(self):
        for name in ("research-paper-to-note-brief-ja", "note-magazine-and-hub-architecture-ja",
                     "note-to-marketplace-bridge-ja", "social-image-and-carousel-packet",
                     "social-weekly-scorecard-and-resequencing-ja"):
            with self.subTest(name=name):
                body = instructions(name).lower()
                self.assertNotRegex(body, r"zero bakery|smb/bakery examples|non-corporate example|"
                                          r"corporate-marketer-only|4 free theme magazines|"
                                          r"4-flagship|3 candidate angles|3 starter (?:reading )?paths")
                self.assertRegex(body, r"target reader|verified audience|intended reader|intended audience")

    def test_web_gate_uses_real_action_without_lowering_bar(self):
        text = instructions("web-page-ux-and-trust-simulator-ja")
        self.assertNotIn("trust this hub and try a skill", text)
        self.assertIn("take its primary action", text)
        self.assertIn("at least 3 of 4 personas", text)
        self.assertIn("zero `CRITICAL` red flags", text)
        self.assertIn(">= 27/30", text)

    def test_production_quantity_does_not_imply_permission(self):
        ad = instructions("meta-ads-small-test-playbook")
        self.assertIn("explicit spending permission", ad)
        self.assertIn("assignment cannot authorize a spend", ad)
        video = instructions("reference-swap-ai-ugc-video-test")
        self.assertIn("consent state is not supplied stops the run", video)
        self.assertIn("does not pad the set", video)
        self.assertIn("never approval or consent", video)
