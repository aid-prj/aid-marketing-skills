#!/usr/bin/env python3
"""Tests for scripts/neutralize_brand_mentions.py."""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "scripts"))
import neutralize_brand_mentions as nb  # noqa: E402

B = "A" + "ID"


class Neutralize(unittest.TestCase):
    def check(self, src, want):
        got, _ = nb.neutralize(src)
        self.assertEqual(got, want)
        self.assertNotRegex(got, r"\b" + B + r"\b")

    def test_label(self):
        self.check(f"[{B}] local design choice", "[Local] local design choice")

    def test_design_phrases(self):
        self.check(f"Follow {B} visual hierarchy and the {B} 249-framework slide", "Follow the current brand’s visual hierarchy and the 249-framework slide")

    def test_credit_lines(self):
        self.check(f"Credit: {B}.", "Credit: Library maintainers.")
        self.check("\u51fa\u5178\uff1a" + B, "\u51fa\u5178\uff1a\u30e9\u30a4\u30d6\u30e9\u30ea\u7ba1\u7406\u8005")

    def test_article(self):
        self.check(f"It is an {B} extension", "It is a library extension")

    def test_lowercase_repo_untouched(self):
        self.check("aid-prj/aid-marketing-skills", "aid-prj/aid-marketing-skills")

    def test_idempotent(self):
        once, _ = nb.neutralize(f"[{B}] and {B}'s palette")
        twice, _ = nb.neutralize(once)
        self.assertEqual(once, twice)


if __name__ == "__main__":
    unittest.main()
