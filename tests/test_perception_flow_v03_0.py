"""Regression tests for perception-flow-model v0.3.0 (Perception Flow Model v5.0 upgrade).

Generic invented fixtures only. Every test fails on v0.2.32 (9701cf74) and passes on v0.3.0.
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = Path(os.environ.get("PF_CHECKER_PATH", ROOT / "skills/perception-flow-model/scripts/check_stimulus_read_aloud.py"))


def valid_v5_record():
    return {
        "pfm_version": "5.0",
        "v5_states": ["現状", "課題認知", "興味", "購入", "第一印象", "使用体験", "愛着", "発信"],
        "target_exclusion": "Occasional buyers who only want the lowest sticker price and will resent routine care.",
        "build_order": {
            "step2_anchors": ["現状", "興味", "購入", "愛着"],
            "step3_bridges": ["使用体験", "発信", "第一印象", "課題認知"],
        },
        "step4_checklist": {
            "no_tactic_first": True,
            "no_crammed_duplicates": True,
            "no_wishful_story": True,
            "consumer_evidence_basis": True,
            "optimal_media_match": True,
        },
        "read_aloud_order": [
            "a", "1", "①",
            "b", "2", "②",
            "c", "3", "③",
            "d", "4", "④",
            "e", "5", "⑤",
            "f", "6", "⑥",
            "g", "7", "⑦",
            "h", "8",
        ],
        "kpis": [
            {"id": "i", "kpi_type": "perception_behavior_shift", "metric": "Problem recognition share"},
            {"id": "ii", "kpi_type": "perception_behavior_shift", "metric": "Benefit interest share"},
            {"id": "iii", "kpi_type": "stimulus_volume_reach", "metric": "Store distribution rate"},
            {"id": "iv", "kpi_type": "stimulus_quality", "metric": "First-use instruction clarity score"},
            {"id": "v", "kpi_type": "perception_behavior_shift", "metric": "Post-use satisfaction rate"},
            {"id": "vi", "kpi_type": "perception_behavior_shift", "metric": "Repeat usage share of requirement"},
            {"id": "vii", "kpi_type": "perception_behavior_shift", "metric": "Peer recommendation rate"},
        ],
        "kpi_objective_rollup": True,
        "plane_check": {
            "diagnoses_stage_failure": True,
            "detects_competitor_moves": True,
            "third_party_or_executive_review": True,
        },
        "advocacy_criteria": {
            "known_topic": True,
            "unknown_worthwhile_story": True,
            "self_image_consistent": True,
            "simple_four_beat_arc": True,
        },
    }


class TestPerceptionFlowV030BookUpgrade(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="pf_v030_book_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def run_v5(self, data):
        p = self.tmp / "v5.json"
        p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(CHECKER), "--v5-check", str(p)],
            capture_output=True,
            text=True,
        )

    def test_valid_v5_structure_passes(self):
        r = self.run_v5(valid_v5_record())
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("V5 RESULT: PASS", r.stdout)

    def test_superseded_2021_stage_labels_rejected(self):
        data = valid_v5_record()
        data["v5_states"] = ["現状", "認知", "興味", "購入", "試用", "満足", "再購入", "発信"]
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("PFM_V5_STAGE_INVALID", r.stdout)

    def test_read_aloud_order_wrong_sequence_rejected(self):
        data = valid_v5_record()
        # Swap a and 1 so the trace breaks the pp. 283-284 alternating order
        data["read_aloud_order"][0], data["read_aloud_order"][1] = "1", "a"
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("READ_ALOUD_ORDER_INVALID", r.stdout)

    def test_kpi_types_rollup_and_plane_check_enforced(self):
        data = valid_v5_record()
        for k in data["kpis"]:
            k["kpi_type"] = "stimulus_volume_reach"
        data["kpis"][0]["kpi_type"] = "vanity_clicks"
        data["kpi_objective_rollup"] = False
        data["plane_check"]["detects_competitor_moves"] = False
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("KPI_TYPE_INVALID", r.stdout)
        self.assertIn("KPI_OBJECTIVE_ROLLUP_MISSING", r.stdout)
        self.assertIn("KPI_PLANE_CHECK_MISSING", r.stdout)

    def test_step4_checklist_incomplete_rejected(self):
        data = valid_v5_record()
        data["step4_checklist"]["no_tactic_first"] = False
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("STEP4_CHECKLIST_INCOMPLETE", r.stdout)

    def test_advocacy_criteria_and_target_exclusion_enforced(self):
        data = valid_v5_record()
        data["advocacy_criteria"]["simple_four_beat_arc"] = False
        data["target_exclusion"] = ""
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("ADVOCACY_CRITERIA_INCOMPLETE", r.stdout)
        self.assertIn("TARGET_EXCLUSION_MISSING", r.stdout)

    def test_two_pass_build_order_enforced(self):
        data = valid_v5_record()
        data["build_order"]["step2_anchors"] = ["現状", "課題認知", "興味", "購入"]
        r = self.run_v5(data)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("BUILD_ORDER_INVALID", r.stdout)


if __name__ == "__main__":
    unittest.main()
