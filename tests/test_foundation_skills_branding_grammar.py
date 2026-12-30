"""Regression tests for the foundation-skill updates from the 2026 branding grammar book.

Covers the optional Brand Holotype Model Purpose row, the value-language lint, the
foundation-order modes, and the dynamic positioning tie-breaker. Renderer checks that need
a browser are skipped when Playwright is not installed; the data checks always run.
"""
import copy
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BH = os.path.join(ROOT, "skills", "brand-holotype-model", "template")
VL = os.path.join(ROOT, "skills", "value-proposition-canvas", "scripts", "check_value_language.py")
FM = os.path.join(ROOT, "skills", "creative-brief-prerequisite-check", "scripts", "check_foundation_mode.py")
DP = os.path.join(ROOT, "skills", "positioning-conflict-resolution", "scripts", "check_dynamic_positioning.py")


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run(script, *args):
    return subprocess.run([sys.executable, script, *args], capture_output=True, text=True)


def has_playwright():
    return importlib.util.find_spec("playwright") is not None


render = load("bh_render", os.path.join(BH, "render_sheet.py"))
vl = load("vl", VL)
fm = load("fm", FM)
dp = load("dp", DP)


def example():
    with open(os.path.join(BH, "sheet-data.example.json"), encoding="utf-8") as f:
        data = json.load(f)
    # The public template has empty slots. Supply distinct test values here.
    for key, value in data.items():
        if key == "theme":
            continue
        if isinstance(value, dict):
            data[key] = {field: field for field in value}
        else:
            data[key] = "2026-12-27" if key == "date" else key
    return data


PURPOSE = "毎日の台所仕事を、ボトルを捨てない気持ちのいい習慣に変える。"
WHY = "Vision, Mission and Value each cover part of the reason, but none states why the brand exists."


class PurposeRowData(unittest.TestCase):
    def test_no_purpose_is_accepted(self):
        self.assertEqual(render.check_purpose_row(example()), [])

    def test_purpose_with_reason_is_accepted(self):
        d = example()
        d["taigi"]["purpose"] = PURPOSE
        d["taigi"]["purpose_shown_because"] = WHY
        self.assertEqual(render.check_purpose_row(d), [])

    def test_purpose_without_reason_is_refused(self):
        d = example()
        d["taigi"]["purpose"] = PURPOSE
        errs = render.check_purpose_row(d)
        self.assertTrue(any("purpose_shown_because" in e for e in errs), errs)

    def test_reason_without_purpose_is_refused(self):
        d = example()
        d["taigi"]["purpose_shown_because"] = WHY
        self.assertTrue(render.check_purpose_row(d))

    def test_empty_purpose_is_refused(self):
        d = example()
        d["taigi"]["purpose"] = "  "
        d["taigi"]["purpose_shown_because"] = WHY
        self.assertTrue(any("empty" in e for e in render.check_purpose_row(d)))

    def test_purpose_copying_vision_is_refused(self):
        d = example()
        d["taigi"]["purpose"] = d["taigi"]["vision"]
        d["taigi"]["purpose_shown_because"] = WHY
        self.assertTrue(any("repeats" in e for e in render.check_purpose_row(d)))

    def test_cli_refuses_purpose_without_reason_before_browser(self):
        d = example()
        d["taigi"]["purpose"] = PURPOSE
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "run.json")
            with open(src, "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False)
            r = run(os.path.join(BH, "render_sheet.py"), src, os.path.join(tmp, "out.png"))
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn("purpose_shown_because", r.stdout)
            self.assertFalse(os.path.exists(os.path.join(tmp, "out.png")))


@unittest.skipUnless(has_playwright(), "Playwright not installed")
class PurposeRowRender(unittest.TestCase):
    def render(self, data):
        tmp = tempfile.mkdtemp()
        src = os.path.join(tmp, "run.json")
        with open(src, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        out = os.path.join(tmp, "out.png")
        r = run(os.path.join(BH, "render_sheet.py"), src, out)
        return r, out

    def test_role_still_required_when_purpose_shown(self):
        d = example()
        d["taigi"]["purpose"] = PURPOSE
        d["taigi"]["purpose_shown_because"] = WHY
        d["taigi"]["role"] = ""
        r, out = self.render(d)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("taigi.role", r.stdout)

    def test_unknown_purpose_key_refused_by_template(self):
        d = example()
        d["taigi"]["purpose_note"] = "x"
        r, out = self.render(d)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)

    def test_purpose_row_renders(self):
        d = example()
        d["taigi"]["purpose"] = PURPOSE
        d["taigi"]["purpose_shown_because"] = WHY
        r, out = self.render(d)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(os.path.exists(out))

    def test_default_sheet_still_renders(self):
        r, out = self.render(example())
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class ValueLanguage(unittest.TestCase):
    def test_labels_flagged(self):
        hits = vl.scan_text("情緒的価値を高める\n機能的価値\n体験価値\n提供価値")
        self.assertEqual(len(hits), 4, hits)

    def test_consumer_benefit_passes(self):
        self.assertEqual(vl.scan_text("こぼさず15秒で詰め替えられる心地よさ。\n価値観は人それぞれ"), [])

    def test_quoted_example_line_skipped(self):
        self.assertEqual(vl.scan_text("体験価値 value-language-lint: quoted-example"), [])

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = os.path.join(tmp, "bad.md")
            good = os.path.join(tmp, "good.md")
            open(bad, "w", encoding="utf-8").write("社会的価値を訴求する\n")
            open(good, "w", encoding="utf-8").write("家族に勧めやすくなる\n")
            self.assertEqual(run(VL, bad).returncode, 1)
            self.assertEqual(run(VL, good).returncode, 0)
            self.assertEqual(run(VL).returncode, 2)


def annual(**over):
    rec = {
        "mode": "annual_plan",
        "brand_status": "existing",
        "strategy_change_cascade": False,
        "plan_cycle": "annual",
        "annual_plan_record": {
            "locked_brand_holotype_model": "brand definition sheet",
            "locked_version_or_date": "2026-04-01",
            "freshness_check": "reuse freshness check against current strategy",
            "freshness_result": "Fresh",
            "dna_reuse_statement": "Target and benefit reused unchanged.",
        },
    }
    rec.update(over)
    return rec


def upward(**over):
    rec = {
        "mode": "upward_discovery",
        "brand_status": "existing",
        "breakthrough": {"description": "a refill that needs no bottle", "four_p_element": "product", "evidence_backed": True},
        "upward_review_record": {
            "strategy_review": "reviewed against the objective reinterpretation",
            "brand_holotype_model_review": "target and benefit still fit",
            "return_step": "resource_search",
            "decision": "adopt_after_upstream_review",
            "target_or_benefit_changed_to_fit_4p": False,
        },
    }
    rec.update(over)
    return rec


class FoundationModes(unittest.TestCase):
    def codes(self, rec):
        return " ".join(fm.check(rec))

    def test_linear_default_passes(self):
        self.assertEqual(fm.check({"brand_status": "new"}), [])

    def test_annual_plan_valid(self):
        self.assertEqual(fm.check(annual()), [])

    def test_annual_plan_new_brand_refused(self):
        self.assertIn("ANNUAL_PLAN_MODE_NOT_ELIGIBLE", self.codes(annual(brand_status="new")))

    def test_annual_plan_strategy_cascade_refused(self):
        self.assertIn("ANNUAL_PLAN_MODE_NOT_ELIGIBLE", self.codes(annual(strategy_change_cascade=True)))

    def test_annual_plan_missing_record(self):
        r = annual()
        del r["annual_plan_record"]
        self.assertIn("ANNUAL_PLAN_RECORD_MISSING", self.codes(r))

    def test_annual_plan_missing_freshness(self):
        r = annual()
        del r["annual_plan_record"]["freshness_result"]
        self.assertIn("freshness_result", self.codes(r))

    def test_annual_plan_stale_dna(self):
        r = annual()
        r["annual_plan_record"]["freshness_result"] = "Possibly Stale"
        self.assertIn("ANNUAL_PLAN_DNA_NOT_FRESH", self.codes(r))

    def test_annual_plan_dna_rewritten(self):
        r = annual()
        r["annual_plan_record"]["dna_rewritten"] = True
        self.assertIn("ANNUAL_PLAN_DNA_REWRITTEN", self.codes(r))

    def test_upward_valid(self):
        self.assertEqual(fm.check(upward()), [])

    def test_upward_without_breakthrough(self):
        r = upward()
        del r["breakthrough"]
        self.assertIn("UPWARD_DISCOVERY_NO_BREAKTHROUGH", self.codes(r))

    def test_upward_missing_review(self):
        r = upward()
        del r["upward_review_record"]["strategy_review"]
        self.assertIn("strategy_review", self.codes(r))

    def test_upward_dna_fitted_to_4p(self):
        r = upward()
        r["upward_review_record"]["target_or_benefit_changed_to_fit_4p"] = True
        self.assertIn("DNA_CHANGED_TO_FIT_4P", self.codes(r))

    def test_unknown_mode(self):
        self.assertIn("MODE_UNKNOWN", self.codes({"mode": "skip"}))


def dyn(**over):
    rec = {
        "mature_category_leader": True,
        "collision": "move_brand_vs_move_axes",
        "brands_placed_first": True,
        "axes_discovered_after_placement": True,
        "quadrants_attractive": ["手軽さ", "専門性", "ゆとり", "こだわり"],
        "chosen_move": "move_axes",
        "axis_to_raise": "詰め替えの手間の少なさ",
        "resource_advantage_reason": "Own product strength sits on the raised attribute.",
    }
    rec.update(over)
    return rec


class DynamicPositioning(unittest.TestCase):
    def codes(self, rec):
        return " ".join(dp.check(rec)[0])

    def test_move_axes_passes(self):
        self.assertEqual(dp.check(dyn())[0], [])

    def test_not_applicable_keeps_existing_tie_break(self):
        faults, applies = dp.check({"mature_category_leader": False})
        self.assertEqual(faults, [])
        self.assertFalse(applies)

    def test_axes_before_brands_refused(self):
        self.assertIn("DYNAMIC_POSITIONING_ORDER", self.codes(dyn(brands_placed_first=False)))

    def test_three_quadrants_refused(self):
        self.assertIn("QUADRANT_NOT_ATTRACTIVE", self.codes(dyn(quadrants_attractive=["a", "b", "c"])))

    def test_move_brand_without_turnaround_refused(self):
        self.assertIn("BRAND_MOVED_WITHOUT_TURNAROUND", self.codes(dyn(chosen_move="move_brand")))

    def test_move_brand_in_turnaround_with_risk_passes(self):
        r = dyn(chosen_move="move_brand", existential_turnaround=True, dna_and_loyalist_risk="Loyal users may leave; owner accepts.")
        self.assertEqual(dp.check(r)[0], [])

    def test_move_axes_needs_axis(self):
        r = dyn()
        del r["axis_to_raise"]
        self.assertIn("AXIS_TO_RAISE_MISSING", self.codes(r))


if __name__ == "__main__":
    unittest.main()
