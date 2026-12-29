import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "output-quality-reader-simulator-ja" / "scripts" / "check_reader_scorecard.py"


class TestHardenReaderSimulators(unittest.TestCase):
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

    def test_30pt_golden_passes(self):
        res = self._run(
            "30pt",
            {
                "objective": "Move Stage 2 marketer to bookmark and try the 3-line brief check",
                "require_three_fives": True,
                "fatal_dunk_vectors": 0,
                "dimensions": [
                    {"name": "R1", "score": 5, "evidence_quote": "月曜朝の企画会議で差し戻された資料の4/5は..."},
                    {"name": "R2", "score": 5, "evidence_quote": "1人マーケ担当の現実の悩み"},
                    {"name": "R3", "score": 5, "evidence_quote": "5社のワークショップ実績"},
                    {"name": "R4", "score": 4, "evidence_quote": "3行チェックリストの具体例"},
                    {"name": "R5", "score": 5, "evidence_quote": "30秒で試せる手順"},
                    {"name": "R6", "score": 4, "evidence_quote": "明日の会議前にコピペして確認"},
                ],
                "personas": [
                    {"id": "P1", "verdict": "試す"},
                    {"id": "P2", "verdict": "試す"},
                    {"id": "P3", "verdict": "試す"},
                    {"id": "P4", "verdict": "保留"},
                ],
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_30pt_refuses_unquoted_low_dim_and_dunk_vector(self):
        res = self._run(
            "30pt",
            {
                "objective": "",
                "fatal_dunk_vectors": 1,
                "dimensions": [
                    {"name": "R1", "score": 3, "evidence_quote": ""},
                    {"name": "R2", "score": 5, "evidence_quote": "q"},
                    {"name": "R3", "score": 5, "evidence_quote": "q"},
                    {"name": "R4", "score": 5, "evidence_quote": "q"},
                    {"name": "R5", "score": 5, "evidence_quote": "q"},
                    {"name": "R6", "score": 5, "evidence_quote": "q"},
                ],
                "personas": [
                    {"id": "P1", "verdict": "試す"},
                    {"id": "P2", "verdict": "試す"},
                    {"id": "P3", "verdict": "保留"},
                    {"id": "P4", "verdict": "試さない"},
                ],
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Missing locked or inferred objective", res.stderr)
        self.assertIn("below floor of 4/5", res.stderr)
        self.assertIn("missing verbatim evidence_quote", res.stderr)
        self.assertIn("Fatal Dunk Vectors", res.stderr)
        self.assertIn("No-Try veto", res.stderr)

    def test_cta_10_golden_passes(self):
        personas = [{"verdict": "YES", "evidence_quote": "3行テンプレートと5社実績"} for _ in range(9)]
        personas.append({"verdict": "NO", "fogg_gap": "M"})
        res = self._run(
            "cta-10",
            {
                "target_reader": "Japanese in-house B2B marketing manager",
                "locked_cta": "Copy and run the 3-line objective check tomorrow",
                "personas": personas,
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_cta_10_refuses_invitation_only_and_missing_cta(self):
        personas = [{"verdict": "YES", "invitation_only": True, "evidence_quote": "please try"} for _ in range(10)]
        res = self._run(
            "cta-10",
            {
                "target_reader": "",
                "locked_cta": "",
                "personas": personas,
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Missing target_reader", res.stderr)
        self.assertIn("Missing locked_cta", res.stderr)
        self.assertIn("invitation_only", res.stderr)
        self.assertIn("CTA Achievement Gate FAIL", res.stderr)


if __name__ == "__main__":
    unittest.main()
