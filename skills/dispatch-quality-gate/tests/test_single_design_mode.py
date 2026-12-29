"""visual_identity.mode single_design in the public dispatch gate.

Objective: when the owner has decided on one design, the show packet proves that
decision with a dated owner record, shows exactly one design, and renders exact
type by code, while the full-brief and complete-lockup checks still hold. Only
the stylistic-range check is waived.
"""
import json
import unittest

from test_visual_identity_gate import VisualIdentityGateTests, _valid_vi_block


def _single_block(owner="records/vi_owner_record.md", design_count="1", image_class="exact_type",
                 tool="code-rendered", drop_range=True, extra=""):
    block = _valid_vi_block(image_class=image_class, routed_tool=tool, tool_used=tool)
    block = block.replace('    routed_tool: "%s"\n' % tool, "")
    if drop_range:
        start = block.index("  range_check:")
        end = block.index("  complete_lockup_evidence:")
        block = block[:start] + block[end:]
    block = block.replace("visual_identity:\n", "visual_identity:\n  mode: single_design\n", 1)
    if owner is not None:
        block += "  owner_record:\n    path: %s\n" % owner
    if design_count is not None:
        block += "  design_count: %s\n" % design_count
    return block + extra


class SingleDesignModeTests(VisualIdentityGateTests):
    def _make_run(self, vi_yaml=None, dtype="profile_visual", include_vi_files=True, owner_text=None,
                  exact_tool="code-rendered"):
        run_dir, mpath = super()._make_run(vi_yaml, dtype, include_vi_files)
        if include_vi_files:
            (run_dir / "records" / "vi_owner_record.md").write_text(
                owner_text if owner_text is not None else
                "# Owner decision\nDate: 2026-12-20\nThe owner chose one design and asked for that design only.\n",
                encoding="utf-8",
            )
            cfg = run_dir / "config" / "image-routing.json"
            data = json.loads(cfg.read_text(encoding="utf-8"))
            data["routes"]["exact_type"] = {"tool": exact_tool, "research_mode": "locked_templates"}
            cfg.write_text(json.dumps(data), encoding="utf-8")
        return run_dir, mpath

    def _refused(self, rep, code):
        self.assertTrue(any(code in m for m in self._codes(rep)), rep.missing)

    def test_single_design_without_range_check_passes(self):
        run_dir, mpath = self._make_run(_single_block())
        rep = self._run_show(run_dir, mpath)
        self.assertEqual(rep.missing, [], rep.missing)

    def test_default_mode_still_requires_range_check(self):
        block = _single_block().replace("  mode: single_design\n", "")
        run_dir, mpath = self._make_run(block)
        self._refused(self._run_show(run_dir, mpath), "VI_MISSING_RANGE_CHECK")

    def test_missing_owner_record_refused(self):
        run_dir, mpath = self._make_run(_single_block(owner=None))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")
        run_dir, mpath = self._make_run(_single_block(owner="records/absent.md"))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_undated_owner_record_refused(self):
        run_dir, mpath = self._make_run(_single_block(), owner_text="# Owner decision\nOne design only.\n")
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_future_dated_owner_record_refused(self):
        run_dir, mpath = self._make_run(_single_block(), owner_text="# Owner decision\nDate: 2099-01-01\n")
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_more_than_one_design_refused(self):
        run_dir, mpath = self._make_run(_single_block(design_count="2"))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")
        run_dir, mpath = self._make_run(_single_block(design_count=None))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_designs_list_must_hold_one_entry(self):
        run_dir, mpath = self._make_run(_single_block(design_count=None, extra="  designs: [a, b]\n"))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")
        run_dir, mpath = self._make_run(_single_block(design_count=None, extra="  designs: [a]\n"))
        self.assertEqual(self._run_show(run_dir, mpath).missing, [])

    def test_image_class_must_be_exact_type(self):
        run_dir, mpath = self._make_run(_single_block(image_class="non_photographic", tool="RoutedImageTool-A"))
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_exact_type_must_be_code_rendered(self):
        run_dir, mpath = self._make_run(_single_block(tool="RoutedImageTool-A"), exact_tool="RoutedImageTool-A")
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")

    def test_full_brief_and_complete_lockup_still_required(self):
        block = _single_block().replace("fragment_only: false", "fragment_only: true")
        run_dir, mpath = self._make_run(block)
        self._refused(self._run_show(run_dir, mpath), "VI_FRAGMENT_ONLY")
        block = _single_block().replace("all_options_complete: true", "all_options_complete: false")
        run_dir, mpath = self._make_run(block)
        self._refused(self._run_show(run_dir, mpath), "VI_INCOMPLETE_LOCKUP")
        block = _single_block().replace("records/vi_research_record.md", "records/no_research.md")
        run_dir, mpath = self._make_run(block)
        self._refused(self._run_show(run_dir, mpath), "VI_MISSING_RESEARCH")

    def test_unknown_mode_refused(self):
        block = _single_block().replace("mode: single_design", "mode: single")
        run_dir, mpath = self._make_run(block)
        self._refused(self._run_show(run_dir, mpath), "VI_SINGLE_DESIGN_INVALID")


if __name__ == "__main__":
    unittest.main()
