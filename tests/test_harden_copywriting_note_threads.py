import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "threads-organic-growth-ja" / "scripts" / "check_copy_and_threads.py"


class TestHardenCopywritingNoteThreads(unittest.TestCase):
    def _run(self, mode: str, payload: dict) -> subprocess.CompletedProcess:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False)
            tmp = Path(fh.name)
        try:
            return subprocess.run(
                [sys.executable, str(CHECKER), "--mode", mode, str(tmp)],
                capture_output=True,
                text=True,
                check=False,
            )
        finally:
            tmp.unlink(missing_ok=True)

    def test_note_golden_passes(self):
        res = self._run(
            "note-article",
            {
                "title": "AI記事の手戻りを3回から1回に減らす3行の目的固定法",
                "h2_headings": ["書き直す原因は文章力ではなく目的の曖昧さにある", "3行の目的と合否テストを先に決める手順"],
                "has_friction_seed": True,
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_note_refuses_long_title_generic_h2_and_no_seed(self):
        res = self._run(
            "note-article",
            {
                "title": "あ" * 45,
                "h2_headings": ["はじめに", "まとめ"],
                "has_friction_seed": False,
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("exceeds 40", res.stderr)
        self.assertIn("generic label", res.stderr)
        self.assertIn("Missing Friction Seed", res.stderr)

    def test_threads_golden_passes(self):
        res = self._run(
            "threads",
            {
                "text": "月曜朝の企画会議で1ページ目から差し戻された資料を5件見返したら、4件は『何を決めてほしいか』が8ページ目に埋もれていました。皆さんの会社では資料の1枚目に何を置いていますか？",
                "topic_tags": ["マーケティング"],
                "x_source_text": "Totally different X thread opener about Q1 webinar CPA.",
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_threads_refuses_verbatim_x_bare_url_and_many_tags(self):
        x_txt = "今週のチェックリストです https://note.com/example/n/n99999 #マーケ #AI #仕事術"
        res = self._run(
            "threads",
            {
                "text": x_txt,
                "topic_tags": ["マーケ", "AI"],
                "x_source_text": x_txt,
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("exceeds 1", res.stderr)
        self.assertIn("Bare external URL forbidden", res.stderr)
        self.assertIn("Verbatim X cross-post refused", res.stderr)

    def test_plain_language_refuses_jargon_and_dropped_caveat(self):
        res = self._run(
            "plain-language",
            {
                "conclusion": "Our idempotent ingestion pipeline has schema drift.",
                "why": "Tail-latency spikes occur.",
                "next_action": "Fix it.",
                "team_brief": "Update webhooks.",
                "source_had_caveat": True,
                "caveat_preserved": False,
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Untranslated technical jargon", res.stderr)
        self.assertIn("caveat", res.stderr)


if __name__ == "__main__":
    unittest.main()
