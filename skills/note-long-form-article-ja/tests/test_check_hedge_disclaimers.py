import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SCRIPT = SKILL / "scripts" / "check_hedge_disclaimers.py"
FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(SCRIPT.parent))
import check_hedge_disclaimers as checker


def run(path):
    return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)


class HedgeDisclaimerTests(unittest.TestCase):
    def run_text(self, text):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "draft.md"
            p.write_text(text, encoding="utf-8")
            return run(p)

    def test_each_pattern_fails(self):
        cases = {
            "見つかっていません": "日本語版は見つかっていません。",
            "現時点では": "現時点では、発売日を判断できません。",
            "時点では": "執筆した時点では、店舗は三か所です。",
            "分かりません": "今後の翻訳が出るかどうかも分かりません。",
            "わかりません": "今後の翻訳が出るかどうかもわかりません。",
            "確認できていません": "書店での取り扱いは確認できていません。",
            "かどうかは不明": "再版されるかどうかは不明です。",
        }
        for phrase, text in cases.items():
            with self.subTest(phrase=phrase):
                r = self.run_text(text)
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                self.assertIn("HEDGE_DISCLAIMER_FOUND", r.stdout)
                self.assertEqual([f[1] for f in checker.check(text)], [phrase])

    def test_allowed_disclosures_pass(self):
        r = run(FIX / "disclosures.md")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_adjacent_disclosure_does_not_hide_hedge(self):
        for text in (
            "広告\n日本語版は見つかっていません。",
            "販売サイトのアソシエイトとして、書き手は適格販売により収入を得ています。\n確認できていません。",
            "【広告】再版されるかどうかは不明です。",
            "出版社から献本を受けました。\n現時点では、翻訳はありません。",
        ):
            with self.subTest(text=text):
                r = self.run_text(text)
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                self.assertIn("HEDGE_DISCLAIMER_FOUND", r.stdout)

    def test_quoted_words_pass(self):
        for text in (
            "担当者は「次の予定は分かりません」と答えました。",
            "調査報告は“結果はまだ分かりません”と記しています。",
            "> 理由は分かりません。",
            "担当者は「次の予定はわかりません」と答えました。",
        ):
            with self.subTest(text=text):
                r = self.run_text(text)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_authorial_hedge_after_quote_fails(self):
        r = self.run_text("担当者は「分かりません」と答えました。私にも分かりません。")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(r.stdout.count("HEDGE_DISCLAIMER_FOUND"), 1)

    def test_text_added_to_disclosure_fails(self):
        for text in (
            "広告：再版されるかどうかは不明です。",
            "出版社から献本を受けました。今後の予定はわかりません。",
            "確認できていません。【広告】",
            "ExampleStoreのアソシエイトとして、Writerは適格販売により収入を得ています。現時点では未定です。",
            "言語確認は確認できていませんのアソシエイトとして、Writerは適格販売により収入を得ています。",
        ):
            with self.subTest(text=text):
                r = self.run_text(text)
                self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
                self.assertIn("HEDGE_DISCLAIMER_FOUND", r.stdout)

    def test_clean_draft_passes(self):
        r = run(FIX / "clean.md")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
