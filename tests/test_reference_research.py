"""A look gathers annotated references before any direction.

references/reference-research.md says how step 4 of the look order is done, and
references/typography-taste.md says how type is judged.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "skills/brand-identity-director/"
RESEARCH = BASE + "references/reference-research.md"
TASTE = BASE + "references/typography-taste.md"


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as handle:
        return handle.read()


class ReferenceResearch(unittest.TestCase):
    def test_routes_point_to_it(self):
        for path in (
            BASE + "SKILL.md",
            BASE + "references/look-order.md",
            BASE + "references/identity-system.md",
            BASE + "references/behance-design-research.md",
        ):
            with self.subTest(path=path):
                self.assertIn("reference-research.md", read(path))
        self.assertIn("typography-taste.md", read(BASE + "references/look-order.md"))

    def test_the_counts_and_the_stop(self):
        text = read(RESEARCH)
        for phrase in ("20 to 30", "10 to 12", "at least 3", "at least 2", "at least 1", "1 or 2 counterexamples",
                       "Never copy or redistribute reference images", "when the person asks for one", "robots.txt", "before any direction"):
            self.assertIn(phrase, text)

    def test_design_is_searched_first(self):
        text = read(RESEARCH)
        start = text.index("## Design first, meaning last")
        self.assertLess(start, text.index("## 2. Search by job"))
        order = [text.index(step, start) for step in (
            "Start from the reader and the field", "Gather what the person has already given",
            "Distill a few feeling words", "whatever its topic", "drop misfits, at the end")]
        self.assertEqual(order, sorted(order))
        self.assertIn("Design first, meaning last", read(BASE + "references/look-order.md"))

    def test_every_visual_job_has_its_own_search(self):
        text = read(RESEARCH)
        for job in ("Typography", "Colour", "Images", "Layout and composition", "Graphic devices", "Diagrams and data"):
            self.assertRegex(text, r"\| \*\*\d\. " + job + r"\*\*")
        for phrase in ("its own search lane", "grouped by visual job", "in each job", "what it gives for each", "390 pixels"):
            self.assertIn(phrase, text)
        self.assertIn("picks job by job", read(BASE + "references/look-order.md"))
        self.assertIn("job by job", read(BASE + "SKILL.md"))

    def test_the_person_picks_whole_pieces(self):
        text = read(RESEARCH)
        start = text.index("## Whole finished pieces")
        section = text[start:text.index("## 1. Start from the decided direction")]
        for phrase in ("this section wins", "as it met the public", "there for its design", "Popularity alone does not qualify",
                       "fewer rather than pad", "up to 3", "The six visual jobs are your analysis"):
            self.assertIn(phrase, section)
        for path in (BASE + "SKILL.md", BASE + "references/look-order.md"):
            with self.subTest(path=path):
                self.assertIn("whole finished pieces", read(path))

    def test_a_look_is_not_tied_to_ads_or_open_platforms(self):
        text = read(RESEARCH)
        for phrase in ("not tied to a platform or to advertising", "assume none and name none",
                       "only when the work to be made is advertising", "never the reason it is shown",
                       "do not list or assume any"):
            self.assertIn(phrase, text)
        self.assertNotIn("popular thumbnails, article headers", text)

    def test_every_reference_passes_the_gate(self):
        text = read(RESEARCH)
        start = text.index("## What is being designed now")
        self.assertLess(start, text.index("## Whole finished pieces"))
        section = text[start:text.index("## Whole finished pieces")]
        for phrase in ("This section wins", "read what is already locked", "same kind of object", "used the same way",
                       "whole and in use", "current", "not an advertisement", "only shares a principle",
                       "type, colour, images, layout, graphic devices and diagrams", "how many were dropped and why",
                       "Never fill its place with a look-alike"):
            self.assertIn(phrase, section)

    def test_a_reference_is_also_among_the_best_of_its_kind(self):
        text = read(RESEARCH)
        start = text.index("**The second gate")
        self.assertLess(text.index("## What is being designed now"), start)
        self.assertLess(start, text.index("## Whole finished pieces"))
        section = text[start:text.index("## Whole finished pieces")]
        for phrase in ("Both gates must pass", "at run time", "never a pass",
                       "would a top practitioner in this field save it to their own reference board", "Drop the ordinary",
                       "Say what makes each one exceptional", "show fewer"):
            self.assertIn(phrase, section)

    def test_sources_are_worked_out_each_round(self):
        text = read(RESEARCH)
        for phrase in ("fresh each round", "for this audience and culture", "why it was chosen",
                       "Carry no list over from an earlier round", "names no source, site, studio or award"):
            self.assertIn(phrase, text)
        self.assertNotRegex(text, r"https?://")

    def test_rejections_are_kept_and_checked(self):
        text = read(RESEARCH)
        start = text.index("**What the person has turned down stays turned down.**")
        self.assertLess(start, text.index("**The gate.**"))
        section = text[start:text.index("**The gate.**")]
        for phrase in ("record of rejections", "their own words and the reason", "carry it across rounds",
                       "Check every candidate against every line of the record before showing it"):
            self.assertIn(phrase, section)
        self.assertIn("counting the rejection drops apart", text)

    def test_makers_covers_and_spreads_count_and_nothing_else_is_let_in(self):
        text = read(RESEARCH)
        for phrase in ("A maker's own covers and spreads count", "Only covers and spreads are let in like this",
                       "an invented mock-up scene and art shown on its own still fail", "Rules 3 and 4 still hold",
                       "and so does the second gate"):
            self.assertIn(phrase, text)

    def test_makers_and_inspiration_sites_are_searched(self):
        text = read(RESEARCH)
        for phrase in ("open their own project pages", "any the person has named or praised",
                       "Search design inspiration and gallery sites too", "That shuts none of them out",
                       "robots.txt and terms allow it"):
            self.assertIn(phrase, text)

    def test_a_cut_set_is_refilled(self):
        text = read(RESEARCH)
        for phrase in ("find more before showing", "under when checks cut the choices",
                       "only after new searches bring nothing more"):
            self.assertIn(phrase, text)

    def test_taste_is_judged_in_order(self):
        text = read(TASTE)
        levels = re.findall(r"^\d\. \*\*(.+?)\*\*", text, re.M)
        self.assertEqual(len(levels), 3)
        for level, word in zip(levels, ("personality", "Legibility", "Craft")):
            self.assertIn(word, level)


if __name__ == "__main__":
    unittest.main()
