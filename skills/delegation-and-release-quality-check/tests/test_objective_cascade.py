import argparse
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPTS = SKILL_DIR / "scripts"
FIXTURES = SKILL_DIR / "tests" / "fixtures"
sys.path.insert(0, str(SCRIPTS))
import aid_dispatch_gate as gate  # noqa: E402


def _opts(root):
    return argparse.Namespace(
        root=str(root),
        versions_file=str(FIXTURES / "versions.json"),
        frozen_versions_file=None,
        public_clone=None,
        private_clone=None,
        public_repo="aid-marketing-skills",
        private_repo="project-overlay-skills",
        public_raw="https://raw.githubusercontent.com/aid-prj/aid-marketing-skills/main",
        require_sha256=False,
        require_visual_design=False,
        require_objective_cascade=False,
        visual_gate_script=None,
        failure_log=None,
        output_registry=str(Path(root) / "output_type_registry.json") if (Path(root) / "output_type_registry.json").exists() else None,
        packet=None,
        offline=True,
    )


def _valid_chain_yaml(
    parent_pfm_ver="1.0.0",
    parent_brief_ver="1.0.0",
    brief_locked_at="2026-12-29 08:40 JST",
    output_locked_at="2026-12-29 08:50 JST",
    output_parent_id="OBJ-BRIEF-001",
    output_parent_ver="1.0.0",
    output_parent_sha=None,
    brief_sha=None,
    include_serves=True,
):
    brief_sha_line = f'      sha256: "{brief_sha}"\n' if brief_sha else ""
    out_sha_kv = f', sha256: "{output_parent_sha}"' if output_parent_sha else ""
    serves_line = '      serves_parent: "Delivers the brief objective in finished reader copy."\n' if include_serves else ""
    return f"""
objective_cascade:
  chain:
    strategy:
      objective_id: OBJ-STRAT-001
      stage: strategy
      lock_status: locked
      version: "1.0.0"
      locked_at: "2026-12-29 08:00 JST"
      stac_objective: {{specific: "Reach corporate marketers", testable: "Qualified reader inquiry rate >= 2%", achievable: "Within Q1 budget", consistent: "Matches brand positioning"}}
      observable_test: "Qualified reader inquiry rate >= 2%"
    canonical_quadrant:
      objective_id: OBJ-CQ-001
      stage: canonical_quadrant
      lock_status: locked
      version: "1.0.0"
      locked_at: "2026-12-29 08:10 JST"
      parent_objective_ref: {{objective_id: OBJ-STRAT-001, version: "1.0.0"}}
      serves_parent: "Positions the category frame to reach corporate marketers."
      stac_objective: {{specific: "Own plain-language execution frame", testable: "Blind reader identifies category gap", achievable: "Verified on 5 readers", consistent: "Aligned with Strategy"}}
      observable_test: "Blind reader identifies category gap"
    brand_holotype:
      objective_id: OBJ-BHM-001
      stage: brand_holotype
      lock_status: locked
      version: "1.0.0"
      locked_at: "2026-12-29 08:20 JST"
      parent_objective_ref: {{objective_id: OBJ-CQ-001, version: "1.0.0"}}
      serves_parent: "Defines Brand Holotype Model voice and target perception."
      stac_objective: {{specific: "Peer practitioner tone", testable: "Zero hype phrases in reader test", achievable: "Template-backed", consistent: "Aligned with Canonical Quadrant"}}
      observable_test: "Zero hype phrases in reader test"
    perception_flow:
      objective_id: OBJ-PFM-001
      stage: perception_flow
      lock_status: locked
      version: "{parent_pfm_ver}"
      locked_at: "2026-12-29 08:30 JST"
      parent_objective_ref: {{objective_id: OBJ-BHM-001, version: "1.0.0"}}
      serves_parent: "Maps Perception Flow Model shifts from current to target state."
      stac_objective: {{specific: "Shift skepticism to trial", testable: "Read-aloud panel passes floors", achievable: "7 stimuli locked", consistent: "Aligned with Brand Holotype Model"}}
      observable_test: "Read-aloud panel passes floors"
    brief:
      objective_id: OBJ-BRIEF-001
      stage: brief
      lock_status: locked
      version: "{parent_brief_ver}"
{brief_sha_line}      locked_at: "{brief_locked_at}"
      parent_objective_ref: {{objective_id: OBJ-PFM-001, version: "1.0.0"}}
      serves_parent: "Briefs the article around the locked Perception Flow Model shift."
      stac_objective: {{specific: "Draft article for stage 3 shift", testable: "Non-maker reader test passes >= 8/10", achievable: "1 sprint", consistent: "Aligned with Perception Flow Model"}}
      observable_test: "Non-maker reader test passes >= 8/10"
    output:
      objective_id: OBJ-OUT-001
      stage: output
      lock_status: locked
      version: "1.0.0"
      locked_at: "{output_locked_at}"
      parent_objective_ref: {{objective_id: {output_parent_id}, version: "{output_parent_ver}"{out_sha_kv}}}
{serves_line}      stac_objective: {{specific: "Finished article draft", testable: "Independent reader simulation passes >= 8/10", achievable: "Reviewed before show", consistent: "Aligned with brief"}}
      observable_test: "Independent reader simulation passes >= 8/10"
  backstop_rules:
    - {{label: backstop, rule: "Keep output brand-agnostic with zero em dashes."}}
"""


class ObjectiveCascadeTests(unittest.TestCase):
    def _copy_fixture(self, name):
        tmp = tempfile.mkdtemp(prefix="obj_cascade_")
        self.addCleanup(shutil.rmtree, tmp, True)
        dst = Path(tmp) / name
        shutil.copytree(FIXTURES / name, dst)
        return dst

    def test_brief_with_no_objective_is_refused(self):
        d = self._copy_fixture("pass_dispatch_brief")
        mp = d / "aid-run-manifest.yaml"
        text = mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "2.1"')
        mp.write_text(text, encoding="utf-8")
        rep, _ = gate.Gate(_opts(d)).run(str(mp), "dispatch")
        self.assertTrue(any("OBJ_CASCADE_MISSING_OBJECTIVE" in msg for _, msg in rep.missing), rep.missing)

        mp.write_text(
            text + "\nobjective_cascade:\n  leads_with_rules: true\n  bans:\n    - No bullet lists\n",
            encoding="utf-8",
        )
        rep2, _ = gate.Gate(_opts(d)).run(str(mp), "dispatch")
        self.assertTrue(any("OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE" in msg for _, msg in rep2.missing), rep2.missing)

    def test_output_with_broken_parent_link_is_refused(self):
        d = self._copy_fixture("pass_show_article")
        mp = d / "aid-run-manifest.yaml"
        base = mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "2.1"')

        mp.write_text(base + _valid_chain_yaml(output_parent_id="OBJ-NONEXISTENT-999"), encoding="utf-8")
        rep, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertTrue(any("OBJ_CASCADE_BROKEN_PARENT" in msg for _, msg in rep.missing), rep.missing)

        mp.write_text(base + _valid_chain_yaml(include_serves=False), encoding="utf-8")
        rep2, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertTrue(any("OBJ_CASCADE_BROKEN_PARENT" in msg for _, msg in rep2.missing), rep2.missing)

    def test_output_with_stale_parent_link_is_refused(self):
        d = self._copy_fixture("pass_show_article")
        mp = d / "aid-run-manifest.yaml"
        base = mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "2.1"')

        mp.write_text(base + _valid_chain_yaml(parent_brief_ver="1.1.0", output_parent_ver="1.0.0"), encoding="utf-8")
        rep_ver, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertTrue(any("OBJ_CASCADE_STALE_PARENT" in msg for _, msg in rep_ver.missing), rep_ver.missing)

        mp.write_text(
            base + _valid_chain_yaml(brief_sha="a" * 64, output_parent_sha="b" * 64),
            encoding="utf-8",
        )
        rep_sha, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertTrue(any("OBJ_CASCADE_STALE_PARENT" in msg for _, msg in rep_sha.missing), rep_sha.missing)

        mp.write_text(
            base + _valid_chain_yaml(brief_locked_at="2026-12-29 09:30 JST", output_locked_at="2026-12-29 08:50 JST"),
            encoding="utf-8",
        )
        rep_ts, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertTrue(any("OBJ_CASCADE_STALE_PARENT" in msg for _, msg in rep_ts.missing), rep_ts.missing)

    def test_valid_chain_from_strategy_to_output_passes(self):
        d = self._copy_fixture("pass_show_article")
        mp = d / "aid-run-manifest.yaml"
        base = mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "2.1"')
        mp.write_text(base + _valid_chain_yaml(brief_sha="a" * 64, output_parent_sha="a" * 64), encoding="utf-8")
        rep, _ = gate.Gate(_opts(d)).run(str(mp), "show")
        self.assertEqual(rep.missing, [], rep.missing)

    def test_fix_record_with_no_missed_objective_or_stage_is_refused(self):
        d = self._copy_fixture("pass_dispatch_brief")
        mp = d / "aid-run-manifest.yaml"
        base = mp.read_text(encoding="utf-8").replace('manifest_version: "2.0"', 'manifest_version: "2.1"') + _valid_chain_yaml()

        mp.write_text(
            base
            + "\nfix_record:\n"
            + '  serves_objective_ref: {objective_id: OBJ-PFM-001, version: "1.0.0"}\n'
            + '  observable_test: "Regression test fails on main and passes on branch."\n',
            encoding="utf-8",
        )
        rep, _ = gate.Gate(_opts(d)).run(str(mp), "dispatch")
        self.assertTrue(any("OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE" in msg for _, msg in rep.missing), rep.missing)

        mp.write_text(
            base
            + "\nfix_record:\n"
            + '  serves_objective_ref: {objective_id: OBJ-PFM-001, version: "1.0.0"}\n'
            + '  observable_test: "Regression test fails on main and passes on branch."\n'
            + "  missed_objective_id: OBJ-PFM-001\n"
            + "  missed_stage: perception_flow\n"
            + "  backstop_rules:\n"
            + '    - {label: backstop, rule: "Keep output brand-agnostic."}\n',
            encoding="utf-8",
        )
        rep_ok, _ = gate.Gate(_opts(d)).run(str(mp), "dispatch")
        self.assertEqual(rep_ok.missing, [], rep_ok.missing)


if __name__ == "__main__":
    unittest.main()
