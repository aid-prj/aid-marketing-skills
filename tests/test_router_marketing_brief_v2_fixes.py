"""Regression tests for PR #180 Router V2 findings (P0-001, P1-002..006, P2-007..010)."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(os.environ.get("ASF98_TEST_ROOT", Path(__file__).resolve().parent.parent))
ROUTER = ROOT / "docs/Marketer_Problem_Spectrum_Chain_Router_v6.md"
ADDENDA = [
    ROOT / "docs/Chain_Router_Content_Entry_Pair_Wiring.md",
    ROOT / "docs/Chain_Router_v6_0_3_CTA_Objective_Pair_Wiring.md",
    ROOT / "docs/Chain_Router_v6_1_Brand_Sheet_Entry_Gate_Wiring.md",
    ROOT / "docs/Chain_Router_v6_1_Research_Gate_Wiring.md",
    ROOT / "docs/Chain_Router_v6_C6_Note_V3_Handoff_Sync_Addendum.md",
    ROOT / "docs/Router_Addendum_Threads_Organic_Growth.md",
]
MB_CHECKER = ROOT / "skills/marketing-brief/scripts/check_marketing_brief.py"
MB_TEMPLATE = ROOT / "skills/marketing-brief/assets/brief-template.md"
MB_SKILL = ROOT / "skills/marketing-brief/SKILL.md"
MB_GOOD = ROOT / "skills/marketing-brief/tests/fixtures/good_brief.md"
DQG_SCRIPT = ROOT / "skills/dispatch-quality-gate/scripts/aid_dispatch_gate.py"
DQG_TEMPLATE = ROOT / "skills/dispatch-quality-gate/assets/aid-run-manifest.template.yaml"
DQG_FIX = ROOT / "skills/dispatch-quality-gate/tests/fixtures"
FDT_SKILL = ROOT / "skills/front-door-triage/SKILL.md"
FDT_RULES = ROOT / "skills/front-door-triage/references/rules.md"
CHANGELOG = ROOT / "CHANGELOG.md"


class RouterMarketingBriefV2FixTests(unittest.TestCase):
    def test_p0_001_c10_closes_written_statement_bypass(self):
        text = ROUTER.read_text(encoding="utf-8")
        self.assertNotIn("If a live crisis leaves no time for the full brief", text)
        self.assertNotIn("The only crisis exception is the existing C10 live-crisis exception.", text)
        self.assertIn("no written public statement or written customer response may bypass the brief check", text)

    def test_p1_002_no_stale_dispatch_quality_gate_pins(self):
        text = ROUTER.read_text(encoding="utf-8")
        body = text[text.index("\n## 1."):]
        stale = re.findall(r"dispatch-quality-gate`? v2\.[0-4]\.\d+", body)
        self.assertEqual(stale, [], f"Stale dispatch-quality-gate pins in router body: {stale}")
        for p in ADDENDA + [FDT_SKILL, FDT_RULES]:
            t = p.read_text(encoding="utf-8")
            st = re.findall(r"dispatch-quality-gate`? v2\.[0-4]\.\d+", t)
            self.assertEqual(st, [], f"Stale dispatch-quality-gate pins in {p.name}: {st}")

    def test_p1_003_default_cascade_and_upstream_lock_enforcement(self):
        tmp = Path(tempfile.mkdtemp(prefix="v2_p1003_"))
        self.addCleanup(shutil.rmtree, tmp, True)
        dst = tmp / "run"
        shutil.copytree(DQG_FIX / "pass_dispatch_brief", dst)
        mp = dst / "aid-run-manifest.yaml"
        # 1) Omitting require_cascade still fails when Objective cascade section is absent
        good_no_cascade = MB_GOOD.read_text(encoding="utf-8")
        (dst / "marketing_brief.md").write_text(good_no_cascade, encoding="utf-8")
        r1 = subprocess.run(
            [sys.executable, str(DQG_SCRIPT), str(mp), "--stage", "dispatch", "--versions-file", str(DQG_FIX / "versions.json")],
            capture_output=True, text=True,
        )
        self.assertEqual(r1.returncode, 1, r1.stdout + r1.stderr)
        self.assertIn("CASCADE_MISSING", r1.stdout)
        # 2) Stale strategy lock version fails UPSTREAM_LOCK_MISMATCH
        good_with_cascade = good_no_cascade.rstrip() + "\n\n## Objective cascade\nStrategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> brief -> output\n"
        (dst / "marketing_brief.md").write_text(good_with_cascade, encoding="utf-8")
        (dst / "locks/strategy-lock.md").write_text("# Strategy Lock v9\nLocked: 2026-12-29\n", encoding="utf-8")
        r2 = subprocess.run(
            [sys.executable, str(DQG_SCRIPT), str(mp), "--stage", "dispatch", "--versions-file", str(DQG_FIX / "versions.json")],
            capture_output=True, text=True,
        )
        self.assertEqual(r2.returncode, 1, r2.stdout + r2.stderr)
        self.assertIn("UPSTREAM_LOCK_MISMATCH", r2.stdout)

    def test_p1_004_marketing_brief_skill_and_template_include_pfm_and_cascade(self):
        sk = MB_SKILL.read_text(encoding="utf-8")
        tpl = MB_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("Perception Flow Model", sk)
        self.assertIn("parent_objective_ref", sk)
        self.assertIn("Perception Flow Model lock:", tpl)
        self.assertIn("Audience evidence:", tpl)
        self.assertIn("## Objective cascade", tpl)

    def test_p1_005_missing_audience_evidence_returns_hold_exit_3_and_gate_code(self):
        tmp = Path(tempfile.mkdtemp(prefix="v2_p1005_"))
        self.addCleanup(shutil.rmtree, tmp, True)
        bp = tmp / "no_ev.md"
        txt = "\n".join(ln for ln in MB_GOOD.read_text(encoding="utf-8").splitlines() if not ln.startswith("Audience evidence:"))
        bp.write_text(txt, encoding="utf-8")
        r = subprocess.run([sys.executable, str(MB_CHECKER), str(bp)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertIn("HOLD: Research Required", r.stdout)
        self.assertIn("HOLD_RESEARCH_REQUIRED", r.stdout)

    def test_p1_006_c2_stage9_revalidation_requires_accepted_brief(self):
        text = ROUTER.read_text(encoding="utf-8")
        self.assertNotIn("uses its carried brief when one exists", text)
        self.assertIn("always requires an accepted `marketing-brief` v1.1.0 brief", text)

    def test_p2_007_no_leftover_6026_wiring_labels_in_router_or_changelog(self):
        text = ROUTER.read_text(encoding="utf-8")
        body = text[text.index("\n## 1."):]
        self.assertNotIn("6.0.26", body)
        cl = CHANGELOG.read_text(encoding="utf-8")
        self.assertNotIn("brought onto router v6.0.26 by merge", cl)

    def test_p2_008_missing_status_header_emits_status_missing(self):
        tmp = Path(tempfile.mkdtemp(prefix="v2_p2008_"))
        self.addCleanup(shutil.rmtree, tmp, True)
        bp = tmp / "nostatus.md"
        bp.write_text(MB_GOOD.read_text(encoding="utf-8").replace("Status: accepted\n", ""), encoding="utf-8")
        r = subprocess.run([sys.executable, str(MB_CHECKER), str(bp)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("STATUS_MISSING", r.stdout)

    def test_p2_009_manifest_template_declares_marketing_brief(self):
        tpl = DQG_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("marketing_brief:", tpl)
        self.assertIn("require_cascade:", tpl)

    def test_p2_010_front_door_triage_field8_synced_with_skill_md(self):
        rules = FDT_RULES.read_text(encoding="utf-8")
        f8 = rules[rules.index("Field 8."):]
        self.assertIn("marketing-brief", f8)
        self.assertIn("dispatch-quality-gate", f8)


if __name__ == "__main__":
    unittest.main()
