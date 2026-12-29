import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "readable-slide-design-check" / "scripts" / "check_slide_packet.py"


class TestHardenSlidesVisualQA(unittest.TestCase):
    def _run(self, payload: dict) -> subprocess.CompletedProcess:
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
            json.dump(payload, fh, ensure_ascii=False)
            tmp = Path(fh.name)
        try:
            return subprocess.run(
                [sys.executable, str(CHECKER), str(tmp)],
                capture_output=True,
                text=True,
                check=False,
            )
        finally:
            tmp.unlink(missing_ok=True)

    def test_golden_deck_passes(self):
        res = self._run(
            {
                "reading_mode": "projected",
                "require_renders": True,
                "rendered_images": ["slide_01.png", "slide_02.png"],
                "slides": [
                    {
                        "title": "Q2予算300万円をウェビナーへ再配分しSQL単価を78%削減する",
                        "subhead": "Q1実績: ウェビナー4.5万円 vs ディスプレイ21万円",
                        "body_font_pt": 16,
                        "fg_hex": "#111111",
                        "bg_hex": "#FFFFFF",
                        "has_clipping_or_overlap": False,
                    }
                ],
            }
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_known_bad_deck_refused(self):
        res = self._run(
            {
                "reading_mode": "projected",
                "require_renders": True,
                "rendered_images": [],
                "slides": [
                    {
                        "title": "市場環境",
                        "subhead": "市場環境",
                        "body_font_pt": 9,
                        "fg_hex": "#999999",
                        "bg_hex": "#FFFFFF",
                        "has_clipping_or_overlap": True,
                    }
                ],
            }
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Rendered images required", res.stderr)
        self.assertIn("topic-label title", res.stderr)
        self.assertIn("below 14.0pt floor", res.stderr)
        self.assertIn("WCAG 2.1 AA contrast failure", res.stderr)
        self.assertIn("clipping or box overlap", res.stderr)
        self.assertIn("Sweller redundancy", res.stderr)


if __name__ == "__main__":
    unittest.main()
