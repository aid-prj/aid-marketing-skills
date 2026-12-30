"""Check the shared build order, shortcut routes, and their actual destinations."""
from pathlib import Path
import re
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"
ROUTER = DOCS / "Marketer_Problem_Spectrum_Chain_Router_v6.md"
TEXT = ROUTER.read_text(encoding="utf-8")
RULE = TEXT.split("\n## 0B.", 1)[1].split("\n## ", 1)[0]
ANCHOR = "#" + re.sub(r"[^\w -]", "", "0B." + RULE.splitlines()[0]).lower().replace(" ", "-")


class BrandChainOrder(unittest.TestCase):
    def test_the_order_covers_each_live_chain(self):
        chains = re.findall(r"^### Chain (\d+)\b", TEXT, re.M)
        entries = re.findall(r"^\| (C\d+(?:, C\d+)*) \|", RULE, re.M)
        covered = [n for entry in entries for n in re.findall(r"C(\d+)", entry)]
        self.assertTrue(chains)
        self.assertCountEqual(chains, covered)
        for route in ("Row 9A", "C5-Lite", "Lightweight bridge", "Row 13A"):
            self.assertIn(route, RULE)

    def test_decisions_precede_sheet_and_flow(self):
        stages = re.findall(r"^\d+\. \*\*(.*?)\.\*\* (.+)$", RULE, re.M)
        self.assertEqual([name for name, _ in stages], [
            "Strategy", "Market → target → benefit", "Brand Holotype Model", "Perception Flow Model"
        ])
        self.assertRegex(stages[0][1], r"purpose.*reinterpretation.*resources.*resource advantage.*one-sentence strategy.*deployment")
        self.assertIn("brand-holotype-model-check", stages[2][1])
        self.assertIn("推定", RULE)
        self.assertIn("approved work", RULE)
        self.assertIn("音部大輔", RULE)
        links = re.findall(r"\]\((\.\./skills/[^)]+)\)", RULE)
        self.assertIn("../skills/strategic-syntax-model/SKILL.md", links)
        self.assertIn("../skills/perception-flow-model/references/build.md", links)
        self.assertIn("../skills/marketing-brief/assets/creative-brief-template.md", links)
        for link in links:
            self.assertTrue((DOCS / link).is_file(), link)

    def test_producer_and_return_paths_use_the_same_order(self):
        for start, end in (
            ("**Publishing-plan route.", "**Checks before delivery."),
            ("### Chain 1 (Default)", "**Stage 1, strategy"),
            ("### Chain 2:", "**Brand definition:**"),
            ("### Chain 5:", "**Plan layer:**"),
            ("## 4B.", "**Who produces it:**"),
            ("## 4D.", "**Creative choices:**"),
        ):
            with self.subTest(start=start):
                self.assertIn(ANCHOR, TEXT.split(start, 1)[1].split(end, 1)[0])
        for addendum in ("Chain_Router_v6_0_9_Tagline_Wiring.md",
                         "Chain_Router_v6_1_Brand_Sheet_Entry_Gate_Wiring.md"):
            self.assertIn(ROUTER.name + ANCHOR, (DOCS / addendum).read_text(encoding="utf-8"))

    def test_short_request_and_optional_outputs(self):
        entry = TEXT.split("**13A on a short request or continuation.", 1)[1].split("\n\n", 1)[0]
        self.assertIn("opening message", entry)
        self.assertIn("urgent", entry)
        naming = TEXT.split("## 0N.", 1)[1].split("\n## ", 1)[0]
        self.assertIn("one landscape image", naming)
        self.assertNotIn("one per name", naming)
        self.assertNotIn("top 3 fixes", TEXT)
        handoff = (DOCS / "Router_v6_C13_C15_v1_1_0_Handoff_Sync_Addendum.md").read_text(encoding="utf-8")
        self.assertNotIn("asks at most 3 targeted follow-up questions", handoff)
        self.assertNotIn("summary with two options", handoff)
