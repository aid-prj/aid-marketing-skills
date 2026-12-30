"""Check every catalog entry against the source, including after insertions."""
from collections import Counter
import unittest

from scripts.lookup_decision import entries, locate, lookup


class DecisionRegistry(unittest.TestCase):
    def test_complete_unique_inventory(self):
        rows = list(entries())
        self.assertGreaterEqual(len(rows), 785)
        self.assertTrue({f"D{i:03}" for i in range(1, 786)} <= {r["id"] for r in rows})
        self.assertEqual(len(rows), len({r["id"] for r in rows}))
        self.assertEqual(len(rows), len({(r["output"], r["decision"]) for r in rows}))
        self.assertEqual({"A", "B", "C", "D", "E", "N", "K"}, {r["method"] for r in rows})
        self.assertGreaterEqual(len(Counter(r["output"] for r in rows)), 27)
        for r in rows:
            self.assertTrue(all(field and field.strip() for field in r.values()))
            self.assertRegex(r["line_key"], "^[a-f0-9]{16}$")

    def test_live_source_lines(self):
        for r in entries():
            with self.subTest(item=r["id"]):
                if r["source"].startswith("marketer:"):
                    self.assertIsNone(locate(r))
                    self.assertEqual("marketer:SKILL.md", r["source"])
                else:
                    self.assertGreater(locate(r), 0)

    def test_no_silent_anchor_fallback(self):
        row = next(entries())
        with self.assertRaises(ValueError):
            locate(dict(row, line_key="x" * 16))
        with self.assertRaises(ValueError):
            locate(dict(row, source="../outside"))

    def test_operation_before_heading(self):
        self.assertEqual(["N"], [r["method"] for r in lookup("揃え方", "ロゴ")])
        self.assertEqual(["K"], [r["method"] for r in lookup("撮影リスト", "動画")])
        self.assertEqual(["D"], [r["method"] for r in lookup("検索意図と検索語", "戦略")])
        self.assertEqual(["C"], [r["method"] for r in lookup("D012")])
        self.assertEqual(["B"], [r["method"] for r in lookup("d768")])
        self.assertEqual([], list(lookup("D012", "動画")))

    def test_visual_appearance_is_not_a_performance_claim(self):
        visual = {"名前", "ロゴ・固有の目印・見た目の体系", "色",
                  "文字（書体・大きさ・太さ・強調）", "レイアウト・余白・情報の置き方"}
        for row in entries():
            if row["operation"] in visual:
                self.assertEqual("N", row["method"], row["id"])
