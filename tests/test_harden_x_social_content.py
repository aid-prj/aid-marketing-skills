import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "social-hook-test" / "scripts" / "check_social_packet.py"


class TestHardenXSocialContent(unittest.TestCase):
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

    def test_x_post_golden_passes(self):
        res = self._run(
            "x-post",
            {
                "bare_links_allowed": False,
                "posts": [
                    {
                        "text": "Across 14 enterprise onboarding reviews, 11 delays came from missing IT security forms, not training. Sending the form 7 days early cut launch time from 28 to 16 days.",
                        "requires_back_translation": True,
                        "back_translation_ja": "14件の企業導入レビューのうち11件の遅延はITセキュリティ確認書の未提出が原因だった。",
                    }
                ],
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_x_post_refuses_bare_link_and_overlength(self):
        res = self._run(
            "x-post",
            {
                "bare_links_allowed": False,
                "posts": [
                    {
                        "text": "Read our new article here https://note.com/example/n/n12345 " + ("あ" * 135),
                        "requires_back_translation": True,
                        "back_translation_ja": "",
                    }
                ],
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("exceeds 280", res.stderr)
        self.assertIn("bare external URL forbidden", res.stderr)
        self.assertIn("missing required Japanese back-translation", res.stderr)

    def test_hook_test_golden_passes(self):
        res = self._run(
            "hook-test",
            {
                "metric_locked_before_run": True,
                "primary_metric": "detail_expands_per_1000_impressions",
                "verdict": "Inconclusive / Directional Only",
                "variant_a": {
                    "platform": "x",
                    "hook": "3 checks that cut webinar no-shows by 20%.",
                    "body": "Confirm the agenda 48h prior, cap slides at 12, and send a 1-page summary.",
                    "visual": "card_v1.png",
                    "cta": "Save this checklist",
                    "events": 18,
                },
                "variant_b": {
                    "platform": "x",
                    "hook": "Most B2B webinars lose half their registrants before minute 5.",
                    "body": "Confirm the agenda 48h prior, cap slides at 12, and send a 1-page summary.",
                    "visual": "card_v1.png",
                    "cta": "Save this checklist",
                    "events": 24,
                },
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_hook_test_refuses_confounded_posthoc_small_sample(self):
        res = self._run(
            "hook-test",
            {
                "metric_locked_before_run": False,
                "primary_metric": "likes",
                "verdict": "Statistically proven winner: Variant B",
                "variant_a": {
                    "platform": "x",
                    "hook": "Hook A",
                    "body": "Body A",
                    "visual": "img_a.png",
                    "cta": "Webinar",
                    "events": 3,
                },
                "variant_b": {
                    "platform": "x",
                    "hook": "Hook B",
                    "body": "Body B",
                    "visual": "none",
                    "cta": "Newsletter",
                    "events": 6,
                },
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("not locked before the run", res.stderr)
        self.assertIn("Confounded test", res.stderr)
        self.assertIn("Small-sample violation", res.stderr)


if __name__ == "__main__":
    unittest.main()
