import argparse
import json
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
        require_visual_identity=False,
        visual_gate_script=None,
        failure_log=None,
        output_registry=str(Path(root) / "output_type_registry.json") if (Path(root) / "output_type_registry.json").exists() else None,
        packet=None,
        offline=True,
    )


def _valid_vi_block(
    research_path="records/vi_research_record.md",
    sources_count=4,
    brief_path="records/vi_full_brief.md",
    fragment_only=False,
    includes_full_wordmark=True,
    includes_logo_asset=True,
    includes_tagline=True,
    range_path="records/vi_range_check.md",
    checked_before_scoring=True,
    range_status="PASS",
    distinct_directions_count=4,
    distinct_axes="[type_classification, construction, weight_contrast]",
    near_duplicate_detected=False,
    complete_path="records/vi_complete_lockups.md",
    all_options_complete=True,
    missing_assets="[]",
    routing_config_path="config/image-routing.json",
    image_class="non_photographic",
    routed_tool="RoutedImageTool-A",
    tool_used="RoutedImageTool-A",
):
    return f"""
visual_identity:
  research_record:
    path: {research_path}
    run_by_generator: true
    sources_count: {sources_count}
  full_brief_record:
    path: {brief_path}
    fragment_only: {"true" if fragment_only else "false"}
    includes_full_wordmark: {"true" if includes_full_wordmark else "false"}
    includes_logo_asset: {"true" if includes_logo_asset else "false"}
    includes_tagline: {"true" if includes_tagline else "false"}
  range_check:
    path: {range_path}
    checked_before_scoring: {"true" if checked_before_scoring else "false"}
    status: {range_status}
    distinct_directions_count: {distinct_directions_count}
    distinct_axes: {distinct_axes}
    near_duplicate_detected: {"true" if near_duplicate_detected else "false"}
    near_duplicates_rejected: true
  complete_lockup_evidence:
    path: {complete_path}
    all_options_complete: {"true" if all_options_complete else "false"}
    missing_assets: {missing_assets}
  routing:
    routing_config_path: {routing_config_path}
    image_class: {image_class}
    routed_tool: "{routed_tool}"
    tool_used: "{tool_used}"
"""


class VisualIdentityGateTests(unittest.TestCase):
    def _make_run(self, vi_yaml=None, dtype="profile_visual", include_vi_files=True):
        tmp = Path(tempfile.mkdtemp(prefix="dqg-vi-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        shutil.copytree(FIXTURES / "pass_show_article", tmp / "pass_show_article")
        shutil.copytree(FIXTURES / "pass_show_profile_visual", tmp / "run")
        run_dir = tmp / "run"
        if include_vi_files:
            (run_dir / "config").mkdir(exist_ok=True)
            (run_dir / "records" / "vi_research_record.md").write_text(
                "# Reference Research\n- 2026-12-29 Source A\n- 2026-12-29 Source B\n",
                encoding="utf-8",
            )
            (run_dir / "records" / "vi_full_brief.md").write_text(
                "# Full Brief\nWordmark, primary logo file, and tagline included.\n",
                encoding="utf-8",
            )
            (run_dir / "records" / "vi_range_check.md").write_text(
                "# Range Check\n4 distinct directions across 3 axes before scoring. PASS.\n",
                encoding="utf-8",
            )
            (run_dir / "records" / "vi_complete_lockups.md").write_text(
                "# Complete Lockups\nAll 4 options contain logo, wordmark, and tagline.\n",
                encoding="utf-8",
            )
            (run_dir / "config" / "image-routing.json").write_text(
                json.dumps({"routes": {
                    "non_photographic": {"tool": "RoutedImageTool-A", "research_mode": "generator_web_search"},
                    "photographic": {"tool": "RoutedImageTool-C", "research_mode": "external_research"},
                    "framework_sheet": {"tool": "code-rendered", "research_mode": "locked_templates"},
                }}),
                encoding="utf-8",
            )
        mpath = run_dir / "aid-run-manifest.yaml"
        base = mpath.read_text(encoding="utf-8")
        if dtype != "profile_visual":
            base = base.replace("type: profile_visual", f"type: {dtype}")
        if vi_yaml:
            base = base + "\n" + vi_yaml
        mpath.write_text(base, encoding="utf-8")
        return run_dir, mpath

    def _run_show(self, run_dir, mpath):
        checker = gate.Gate(_opts(run_dir))
        rep, _ = checker.run(str(mpath), "show")
        return rep

    def _codes(self, rep):
        return [msg for _, msg in rep.missing]

    def test_valid_visual_identity_packet_passes(self):
        run_dir, mpath = self._make_run(_valid_vi_block())
        rep = self._run_show(run_dir, mpath)
        self.assertEqual(rep.missing, [], f"Expected PASS, got: {rep.missing}")

    def test_actual_viable_range_without_padding(self):
        for count in (1, 2, 5):
            with self.subTest(count=count):
                run_dir, mpath = self._make_run(_valid_vi_block(distinct_directions_count=count))
                (run_dir / "records/vi_range_check.md").write_text(
                    f"{count} surviving directions across three axes. Weight-only repeats removed before scoring.")
                (run_dir / "records/vi_complete_lockups.md").write_text(
                    f"All {count} surviving options include the real logo, wordmark and tagline.")
                self.assertEqual(self._run_show(run_dir, mpath).missing, [])

    def test_range_can_use_a_single_relevant_axis(self):
        run_dir, mpath = self._make_run(
            _valid_vi_block(distinct_directions_count=2, distinct_axes="[construction]"))
        (run_dir / "records/vi_range_check.md").write_text(
            "Construction changes how the mark relates to the name at the required size. "
            "Integrated and separate marks survived. Weight-only repeats removed before scoring.")
        (run_dir / "records/vi_complete_lockups.md").write_text(
            "Both options include the real logo, wordmark and tagline.")
        self.assertEqual(self._run_show(run_dir, mpath).missing, [])

    def test_range_still_requires_evidence_and_respects_explicit_brief(self):
        for block in (
            _valid_vi_block(distinct_directions_count=0),
            _valid_vi_block(distinct_directions_count="true"),
            _valid_vi_block(distinct_directions_count=1.5),
            _valid_vi_block(distinct_directions_count=1, distinct_axes="[type, Type]"),
            _valid_vi_block(distinct_axes="[]"),
            _valid_vi_block(distinct_axes="construction"),
            _valid_vi_block(distinct_axes='[type, " ", construction]'),
            _valid_vi_block(distinct_axes="[type, construction, Type]"),
            _valid_vi_block(distinct_directions_count=2, near_duplicate_detected=True),
            _valid_vi_block(distinct_directions_count=2).replace("  range_check:", "  range_check:\n    min_directions: 4"),
        ):
            with self.subTest(block=block):
                run_dir, mpath = self._make_run(block)
                rep = self._run_show(run_dir, mpath)
                self.assertTrue(any("VI_MISSING_RANGE_CHECK" in m for m in self._codes(rep)), rep.missing)

    def test_fragment_only_output_refused(self):
        run_dir, mpath = self._make_run(_valid_vi_block(fragment_only=True))
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_FRAGMENT_ONLY" in m for m in self._codes(rep)), rep.missing)

    def test_missing_full_brief_assets_refused(self):
        run_dir, mpath = self._make_run(_valid_vi_block(includes_logo_asset=False))
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_FRAGMENT_ONLY" in m for m in self._codes(rep)), rep.missing)

    def test_missing_range_check_refused(self):
        run_dir, mpath = self._make_run(_valid_vi_block(range_path="records/does_not_exist.md"))
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_MISSING_RANGE_CHECK" in m for m in self._codes(rep)), rep.missing)

    def test_range_check_after_scoring_or_near_duplicate_refused(self):
        run_dir, mpath = self._make_run(
            _valid_vi_block(checked_before_scoring=False, near_duplicate_detected=True)
        )
        rep = self._run_show(run_dir, mpath)
        msgs = [m for m in self._codes(rep) if "VI_MISSING_RANGE_CHECK" in m]
        self.assertGreaterEqual(len(msgs), 2, rep.missing)

    def test_missing_research_record_refused(self):
        run_dir, mpath = self._make_run(_valid_vi_block(research_path="records/no_research.md"))
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_MISSING_RESEARCH" in m for m in self._codes(rep)), rep.missing)

    def test_incomplete_lockup_refused(self):
        run_dir, mpath = self._make_run(
            _valid_vi_block(all_options_complete=False, missing_assets="[tagline]")
        )
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_INCOMPLETE_LOCKUP" in m for m in self._codes(rep)), rep.missing)

    def test_unrouted_tool_mismatch_refused(self):
        run_dir, mpath = self._make_run(
            _valid_vi_block(routed_tool="RoutedImageTool-A", tool_used="GenericTool-B")
        )
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_UNROUTED_TOOL" in m for m in self._codes(rep)), rep.missing)

    def test_visual_identity_type_without_block_refuses_all_five(self):
        run_dir, mpath = self._make_run(vi_yaml=None, dtype="visual_identity")
        rep = self._run_show(run_dir, mpath)
        msgs = "\n".join(self._codes(rep))
        for code in (
            "VI_MISSING_RESEARCH",
            "VI_FRAGMENT_ONLY",
            "VI_MISSING_RANGE_CHECK",
            "VI_INCOMPLETE_LOCKUP",
            "VI_UNROUTED_TOOL",
        ):
            self.assertIn(code, msgs)


    def _routing_refused(self, vi_yaml, config=None):
        run_dir, mpath = self._make_run(vi_yaml)
        if config is not None:
            (run_dir / "config" / "image-routing.json").write_text(config, encoding="utf-8")
        rep = self._run_show(run_dir, mpath)
        self.assertTrue(any("VI_UNROUTED_TOOL" in m for m in self._codes(rep)), rep.missing)

    def test_routing_config_is_source_without_manifest_routed_tool(self):
        block = _valid_vi_block().replace('    routed_tool: "RoutedImageTool-A"\n', "")
        run_dir, mpath = self._make_run(block)
        rep = self._run_show(run_dir, mpath)
        self.assertEqual(rep.missing, [], rep.missing)

    def test_routing_uses_tool_for_each_image_class(self):
        block = _valid_vi_block(image_class="photographic", routed_tool="RoutedImageTool-C", tool_used="RoutedImageTool-C")
        run_dir, mpath = self._make_run(block)
        rep = self._run_show(run_dir, mpath)
        self.assertEqual(rep.missing, [], rep.missing)
        self._routing_refused(_valid_vi_block(image_class="photographic"))

    def test_manifest_cannot_override_routing_config(self):
        self._routing_refused(_valid_vi_block(routed_tool="GenericTool-B", tool_used="GenericTool-B"))

    def test_missing_routing_config_refused(self):
        self._routing_refused(_valid_vi_block(routing_config_path="config/missing.json"))
        self._routing_refused(_valid_vi_block().replace("    routing_config_path: config/image-routing.json\n", ""))

    def test_invalid_routing_config_or_unknown_class_refused(self):
        for config in (
            "not json",
            "[]",
            '{"non_photographic": "RoutedImageTool-A"}',
            '{"routes": {"non_photographic": {"tool": ""}}}',
            '{"routes": {"non_photographic": {"tool": "GenericTool-B"}, "non_photographic": {"tool": "RoutedImageTool-A"}}}',
        ):
            with self.subTest(config=config):
                self._routing_refused(_valid_vi_block(), config)
        self._routing_refused(_valid_vi_block(image_class="unknown_class"))


if __name__ == "__main__":
    unittest.main()
