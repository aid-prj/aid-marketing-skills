import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "unit-economics-cac-roas-backwards" / "scripts" / "check_pricing_and_economics.py"


class TestHardenPricingPositioning(unittest.TestCase):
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

    def test_economics_golden_passes(self):
        res = self._run(
            "economics",
            {"gross_margin": 0.75, "target_roas": 2.0, "ltv_gross_margin": 900000, "max_cac": 300000, "target_ltv_cac_ratio": 3.0},
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_economics_refuses_below_breakeven_roas(self):
        res = self._run("economics", {"gross_margin": 0.40, "target_roas": 1.5})
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("below Break-Even ROAS", res.stderr)

    def test_bundle_golden_passes(self):
        res = self._run(
            "bundle",
            {
                "items": [
                    {"name": "A", "price": 5500, "variable_cost": 1500},
                    {"name": "B", "price": 4000, "variable_cost": 1000},
                ],
                "bundle_price": 8000,
            },
        )
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_bundle_refuses_surcharge(self):
        res = self._run(
            "bundle",
            {
                "items": [
                    {"name": "A", "price": 5000, "variable_cost": 1500},
                    {"name": "B", "price": 4000, "variable_cost": 1000},
                ],
                "bundle_price": 12000,
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Bundle surcharge violation", res.stderr)

    def test_tiered_refuses_missing_price_fence(self):
        res = self._run(
            "tiered",
            {
                "tiers": [
                    {"name": "Core", "price": 100000, "variable_cost": 30000, "price_fence": "SMB self-serve"},
                    {"name": "Flagship", "price": 500000, "variable_cost": 100000, "price_fence": ""},
                ]
            },
        )
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("missing enforceable Nagle price_fence", res.stderr)


if __name__ == "__main__":
    unittest.main()
