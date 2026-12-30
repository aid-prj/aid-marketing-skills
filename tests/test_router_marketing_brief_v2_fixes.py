"""Regression tests for the Router marketing brief V2 findings (P0-001, P1-002..006, P2-007..013).

Most tests run the brief checker or the dispatch gate on fixtures. Where a finding is
about document text (router or triage wording, version labels, link anchors), the text
check is kept and paired with a behavioral assertion where one is possible.
"""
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
MB_DIR = ROOT / "skills/marketing-brief"
MB_CHECKER = MB_DIR / "scripts/check_marketing_brief.py"
MB_TEMPLATE = MB_DIR / "assets/brief-template.md"
MB_SKILL = MB_DIR / "SKILL.md"
MB_GOOD = MB_DIR / "tests/fixtures/good_brief.md"
DQG_DIR = ROOT / "skills/delegation-and-release-quality-check"
DQG_SCRIPT = DQG_DIR / "scripts/aid_dispatch_gate.py"
DQG_CHECKER = DQG_DIR / "scripts/check_marketing_brief.py"
DQG_TEMPLATE = DQG_DIR / "assets/aid-run-manifest.template.yaml"
MANIFEST_FORMAT = DQG_DIR / "references/manifest-format.md"
DQG_FIX = DQG_DIR / "tests/fixtures"
FDT_SKILL = ROOT / "skills/marketing-problem-triage/SKILL.md"
FDT_RULES = ROOT / "skills/marketing-problem-triage/references/rules.md"
CHANGELOG = ROOT / "CHANGELOG.md"

CASCADE = ("\n## Objective cascade\nStrategy -> Canonical Quadrant -> Brand Holotype Model -> "
           "Perception Flow Model -> brief -> output\n")
WAIVER_OK = ("# Overlay cascade waiver\nOverlay: example overlay\nDate: 2026-12-29\n"
             "Objective: the piece reuses an accepted brief whose cascade is recorded in the parent run.\n"
             "Waiver: the Objective cascade section is waived for this run.\n")


def skill_version(skill_dir):
    m = re.search(r'^version:\s*"([0-9.]+)"', (skill_dir / "SKILL.md").read_text(encoding="utf-8"), re.M)
    return m.group(1)


def github_slug(heading):
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def strip_cascade(text):
    i = text.find("\n## Objective cascade")
    return text if i < 0 else text[:i] + "\n"


def set_section2_line(text, prefix, new_line):
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith(prefix):
            lines[i] = new_line
            return "\n".join(lines)
    raise AssertionError("line not found: " + prefix)


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="v2_r2_"))
        self.addCleanup(shutil.rmtree, self.tmp, True)

    def run_fixture(self, fixture="pass_dispatch_brief", brief=None, manifest_extra="", strategy_lock=None,
                    pfm_lock=None, files=None, stage="dispatch"):
        dst = self.tmp / ("run_%d" % len(list(self.tmp.iterdir())))
        shutil.copytree(DQG_FIX / fixture, dst)
        mp = dst / "aid-run-manifest.yaml"
        if brief is not None:
            (dst / "marketing_brief.md").write_text(brief, encoding="utf-8")
        if manifest_extra:
            text = mp.read_text(encoding="utf-8")
            text = text.replace("marketing_brief:\n  path: marketing_brief.md\n",
                                "marketing_brief:\n  path: marketing_brief.md\n" + manifest_extra)
            mp.write_text(text, encoding="utf-8")
        if strategy_lock is not None:
            (dst / "locks/strategy-lock.md").write_text(strategy_lock, encoding="utf-8")
        if pfm_lock is not None:
            (dst / "locks/perception-flow-lock.md").write_text(pfm_lock, encoding="utf-8")
        for name, content in (files or {}).items():
            (dst / name).write_text(content, encoding="utf-8")
        r = subprocess.run([sys.executable, str(DQG_SCRIPT), str(mp), "--stage", stage,
                            "--versions-file", str(DQG_FIX / "versions.json")], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr, dst

    def run_checker(self, brief, extra=(), locks=None):
        bp = self.tmp / ("brief_%d.md" % len(list(self.tmp.iterdir())))
        bp.write_text(brief, encoding="utf-8")
        args = list(extra)
        for flag, content in (locks or {}).items():
            lp = self.tmp / ("lock_%d.md" % len(list(self.tmp.iterdir())))
            lp.write_text(content, encoding="utf-8")
            args += [flag, str(lp)]
        r = subprocess.run([sys.executable, str(MB_CHECKER), str(bp), *args], capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr

    def good(self):
        return MB_GOOD.read_text(encoding="utf-8")


class RouterMarketingBriefV2FixTests(Base):
    # ---- PR180-001: text contract, paired with gate behavior on a public statement run ----
    def test_p0_001_c10_closes_written_statement_bypass(self):
        text = ROUTER.read_text(encoding="utf-8")
        self.assertNotIn("If a live crisis leaves no time for the full brief", text)
        self.assertNotIn("The only crisis exception is the existing C10 live-crisis exception.", text)
        self.assertIn("no written public statement or written customer response may bypass the brief check", text)
        # Behavioral pair: a public-facing run whose brief was never accepted does not pass dispatch.
        brief = self.good().replace("Status: accepted", "Status: issued")
        code, out, _ = self.run_fixture("pass_show_article", brief=brief, stage="dispatch")
        self.assertEqual(code, 1, out)
        self.assertIn("NOT_ACCEPTED", out)
        code, out, dst = self.run_fixture("pass_show_article", stage="dispatch")
        (dst / "marketing_brief.md").unlink()
        r = subprocess.run([sys.executable, str(DQG_SCRIPT), str(dst / "aid-run-manifest.yaml"), "--stage", "dispatch",
                            "--versions-file", str(DQG_FIX / "versions.json")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("MARKETING_BRIEF_MISSING", r.stdout)

    # ---- PR180-002: labels, paired with the gate's own reported version ----
    def test_p1_002_no_stale_dispatch_quality_gate_pins(self):
        gate_ver = skill_version(DQG_DIR)
        text = ROUTER.read_text(encoding="utf-8")
        body = text[text.index("\n## 1."):]
        pins = set(re.findall(r"delegation-and-release-quality-check`? v(\d+\.\d+\.\d+)", body))
        self.assertEqual(pins, {gate_ver}, "router delegation-and-release-quality-check pins")
        for p in ADDENDA + [FDT_SKILL, FDT_RULES, MANIFEST_FORMAT, DQG_TEMPLATE]:
            t = p.read_text(encoding="utf-8")
            if p in ADDENDA:
                # Historical pin records keep their versions; operative instructions are still checked.
                current_router = text.split("**Version:** ", 1)[1].split(" ", 1)[0]
                kept = []
                for line in t.splitlines(keepends=True):
                    if line.startswith("**Update for Router v"):
                        v = line[len("**Update for Router v"):].split(" ", 1)[0]
                        if v != current_router and ("Router v%s pins " % v) in line:
                            continue
                    kept.append(line)
                t = "".join(kept)
            found = set(re.findall(r"delegation-and-release-quality-check`? v(\d+\.\d+\.\d+)", t))
            found |= set(re.findall(r"manifest format \(delegation-and-release-quality-check v(\d+\.\d+\.\d+)\)", t))
            found |= set(re.findall(r"template, delegation-and-release-quality-check v(\d+\.\d+\.\d+)", t))
            self.assertLessEqual(found, {gate_ver}, "stale delegation-and-release-quality-check pins in %s: %s" % (p.name, found))
        # Behavioral pair: the gate script reports the same version the documents pin.
        r = subprocess.run([sys.executable, str(DQG_SCRIPT), "--version"], capture_output=True, text=True)
        self.assertIn(gate_ver, r.stdout + r.stderr)
        code, out, _ = self.run_fixture()
        self.assertEqual(code, 0, out)

    # ---- PR180-003: gate and checker behavior, including the residual cross-line probes ----
    def test_p1_003_default_cascade_and_upstream_lock_enforcement(self):
        code, out, _ = self.run_fixture(brief=strip_cascade(self.good()))
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_MISSING", out)
        code, out, _ = self.run_fixture(strategy_lock="# Strategy Lock v9\nLocked: 2026-12-29\n")
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_MISMATCH", out)
        code, out, _ = self.run_fixture()
        self.assertEqual(code, 0, out)

    def test_p1_003a_date_only_strategy_lock_not_satisfied_by_pfm_line(self):
        brief = set_section2_line(self.good(), "Strategy record:", "Strategy record: Strategy v1, locked 2020-01-01.")
        brief = set_section2_line(brief, "Perception Flow Model lock:",
                                  "Perception Flow Model lock: Perception Flow Model v1 (2026-12-28).")
        lock = "# Strategy Lock\nLocked: 2026-12-28\n- Status: LOCKED\n"
        code, out = self.run_checker(brief, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_MISMATCH", out)
        self.assertIn("Strategy lock date", out)
        code, out, _ = self.run_fixture(brief=brief, strategy_lock=lock)
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_MISMATCH", out)
        # Control: the strategy line itself carries the lock date.
        ok = set_section2_line(brief, "Strategy record:", "Strategy record: Strategy, locked 2026-12-28.")
        code, out = self.run_checker(ok, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 0, out)

    def test_p1_003b_version_matching_only_on_pfm_line_fails(self):
        brief = set_section2_line(self.good(), "Strategy record:", "Strategy record: Strategy v1, locked 2020-01-01.")
        brief = set_section2_line(brief, "Perception Flow Model lock:",
                                  "Perception Flow Model lock: Perception Flow Model v3 (2026-12-28).")
        lock = "# Strategy Lock\nVersion: v3\n- Status: LOCKED\n"
        pfm = "# Perception Flow Model Lock\nVersion: v3\n- Status: LOCKED\n"
        code, out = self.run_checker(brief, ["--require-cascade"], {"--strategy-lock": lock, "--pfm-lock": pfm})
        self.assertEqual(code, 1, out)
        self.assertIn("Strategy lock version (v3)", out)
        code, out, _ = self.run_fixture(brief=brief, strategy_lock=lock, pfm_lock=pfm)
        self.assertEqual(code, 1, out)
        self.assertIn("Strategy lock version (v3)", out)

    def test_p1_003c_lock_header_without_version_or_date_fails_unversioned(self):
        brief = set_section2_line(self.good(), "Strategy record:", "Strategy record: Strategy v1, locked 2020-01-01.")
        lock = "# Strategy Lock\n\n- Status: LOCKED\n"
        code, out = self.run_checker(brief, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_UNVERSIONED", out)
        code, out, _ = self.run_fixture(brief=brief, strategy_lock=lock)
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_UNVERSIONED", out)

    def test_p1_003d_bundled_checker_is_byte_identical(self):
        self.assertEqual(MB_CHECKER.read_bytes(), DQG_CHECKER.read_bytes())

    # ---- PR180-004: declared inputs, paired with checker behavior on the declared fields ----
    def test_p1_004_marketing_brief_skill_and_template_include_pfm_and_cascade(self):
        sk = MB_SKILL.read_text(encoding="utf-8")
        tpl = MB_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("Perception Flow Model", sk)
        self.assertIn("parent_objective_ref", sk)
        self.assertIn("Perception Flow Model lock:", tpl)
        self.assertIn("Audience evidence:", tpl)
        self.assertIn("## Objective cascade", tpl)
        # Behavioral pair: with --require-cascade the checker enforces the declared Perception Flow Model lock and cascade.
        no_pfm = set_section2_line(self.good(), "Perception Flow Model lock:", "")
        code, out = self.run_checker(no_pfm, ["--require-cascade"])
        self.assertEqual(code, 1, out)
        self.assertIn("PFM_LOCK_MISSING", out)
        code, out = self.run_checker(strip_cascade(self.good()), ["--require-cascade"])
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_MISSING", out)
        code, out = self.run_checker(self.good(), ["--require-cascade"])
        self.assertEqual(code, 0, out)

    # ---- PR180-005: checker and gate ----
    def test_p1_005_missing_audience_evidence_returns_hold_exit_3_and_gate_code(self):
        txt = "\n".join(ln for ln in self.good().splitlines() if not ln.startswith("Audience evidence:"))
        code, out = self.run_checker(txt)
        self.assertEqual(code, 3, out)
        self.assertIn("HOLD: Research Required", out)
        self.assertIn("HOLD_RESEARCH_REQUIRED", out)
        code, out, _ = self.run_fixture(brief=txt)
        self.assertEqual(code, 1, out)
        self.assertIn("MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED", out)

    # ---- PR180-006: text contract, paired with gate behavior on a carried, unaccepted brief ----
    def test_p1_006_c2_stage9_revalidation_requires_accepted_brief(self):
        text = ROUTER.read_text(encoding="utf-8")
        self.assertNotIn("uses its carried brief when one exists", text)
        self.assertIn("always requires an accepted `marketing-brief` v", text)
        brief = self.good().replace("Status: accepted", "Status: draft")
        code, out, _ = self.run_fixture(brief=brief)
        self.assertEqual(code, 1, out)
        self.assertIn("NOT_ACCEPTED", out)

    # ---- PR180-007: labels and anchors (textual), paired with a passing current brief ----
    def test_p2_007_no_leftover_6026_wiring_labels_in_router_or_changelog(self):
        text = ROUTER.read_text(encoding="utf-8")
        body = text[text.index("\n## 1."):]
        self.assertNotIn("6.0.26", body)
        cl = CHANGELOG.read_text(encoding="utf-8")
        self.assertNotIn("brought onto router v6.0.26 by merge", cl)
        router_ver = re.search(r"^\*\*Version:\*\* (\d+\.\d+\.\d+)", text, re.M).group(1)
        heads = [ln for ln in text.splitlines() if ln.startswith("### 7.12 ")]
        self.assertEqual(len(heads), 1)
        self.assertIn("(v%s)" % router_ver, heads[0])
        slug = github_slug(heads[0].lstrip("#"))
        for p in ADDENDA:
            t = p.read_text(encoding="utf-8")
            anchors = re.findall(r"Marketer_Problem_Spectrum_Chain_Router_v6\.md#([^)\s]+)", t)
            self.assertTrue(anchors, p.name)
            for a in anchors:
                if "712-stage-level-contracts" in a:
                    self.assertEqual(a, slug, p.name)
            self.assertIn("Router v%s" % router_ver, t, p.name)
        mb_ver = skill_version(MB_DIR)
        self.assertRegex(text, r"\| marketing-brief v%s \|" % re.escape(mb_ver))
        rules_head = FDT_RULES.read_text(encoding="utf-8").splitlines()[1]
        self.assertIn("Skill version: v%s " % skill_version(FDT_SKILL.parent), rules_head)
        # Behavioral pair: the current brief and locks pass dispatch.
        code, out, _ = self.run_fixture()
        self.assertEqual(code, 0, out)

    def test_p2_008_missing_status_header_emits_status_missing(self):
        bp_text = self.good().replace("Status: accepted\n", "")
        code, out = self.run_checker(bp_text)
        self.assertEqual(code, 1, out)
        self.assertIn("STATUS_MISSING", out)

    def test_p2_009_manifest_template_declares_marketing_brief(self):
        tpl = DQG_TEMPLATE.read_text(encoding="utf-8")
        self.assertIn("marketing_brief:", tpl)
        self.assertIn("require_cascade:", tpl)

    # ---- PR180-010: Field 8 text, paired with gate behavior ----
    def test_p2_010_front_door_triage_field8_synced_with_skill_md(self):
        rules = FDT_RULES.read_text(encoding="utf-8")
        f8 = rules[rules.index("Field 8."):]
        self.assertIn("marketing-brief", f8)
        self.assertIn("delegation-and-release-quality-check", f8)
        mb_ver, gate_ver = skill_version(MB_DIR), skill_version(DQG_DIR)
        self.assertIn("marketing-brief` v%s" % mb_ver, f8)
        self.assertIn("delegation-and-release-quality-check` v%s" % gate_ver, f8)
        skill = FDT_SKILL.read_text(encoding="utf-8")
        self.assertIn("marketing-brief` v%s" % mb_ver, skill)
        self.assertIn("delegation-and-release-quality-check` v%s" % gate_ver, skill)
        # Behavioral pair: the route's next action leads to a gate that refuses a run without a brief.
        code, out, dst = self.run_fixture()
        mp = dst / "aid-run-manifest.yaml"
        mp.write_text(mp.read_text(encoding="utf-8").replace("marketing_brief:\n  path: marketing_brief.md\n", ""), encoding="utf-8")
        r = subprocess.run([sys.executable, str(DQG_SCRIPT), str(mp), "--stage", "dispatch",
                            "--versions-file", str(DQG_FIX / "versions.json")], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("MARKETING_BRIEF_MISSING", r.stdout)

    # ---- PR180-011: the documented step 8 command passes on the shipped good brief ----
    def test_p2_011_step8_uses_mb02_flags_and_good_brief_has_cascade(self):
        sk = MB_SKILL.read_text(encoding="utf-8")
        step8 = sk[sk.index("8. Run the checker:"):sk.index("9. If the brief changes")]
        for flag in ("--require-cascade", "--strategy-lock", "--pfm-lock"):
            self.assertIn(flag, step8)
        checks = sk[sk.index("## Checks and tests"):]
        self.assertIn("exit 3", checks)
        self.assertIn("## Objective cascade", self.good())
        locks = {"--strategy-lock": "# Strategy Lock\nVersion: v3\nLocked: 2026-12-28\n", "--pfm-lock": "# Perception Flow Model Lock\nVersion: v1\n"}
        code, out = self.run_checker(self.good(), ["--require-cascade"], locks)
        self.assertEqual(code, 0, out)

    # ---- PR180-013: cascade opt-out needs a documented overlay waiver ----
    def _opt_out(self, waiver=None, value="false"):
        extra = "  require_cascade: %s\n" % value
        files = {}
        if waiver is not None:
            extra += "  cascade_waiver: waiver.md\n"
            files["waiver.md"] = waiver
        return self.run_fixture(brief=strip_cascade(self.good()), manifest_extra=extra, files=files)

    def test_p2_013_undocumented_cascade_opt_out_fails(self):
        for value in ("false", '"false"'):
            code, out, _ = self._opt_out(value=value)
            self.assertEqual(code, 1, out)
            self.assertIn("CASCADE_WAIVER_UNDOCUMENTED", out)

    def test_p2_013_documented_waiver_passes(self):
        code, out, _ = self._opt_out(WAIVER_OK)
        self.assertEqual(code, 0, out)
        code, out = self.run_checker(strip_cascade(self.good()), [])
        self.assertEqual(code, 0, out)

    def test_p2_013_waiver_without_date_or_objective_fails(self):
        no_date = "\n".join(ln for ln in WAIVER_OK.splitlines() if not ln.startswith("Date:")) + "\n"
        code, out, _ = self._opt_out(no_date)
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_WAIVER_UNDOCUMENTED", out)
        no_obj = "\n".join(ln for ln in WAIVER_OK.splitlines() if not ln.startswith("Objective:")) + "\n"
        code, out, _ = self._opt_out(no_obj)
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_WAIVER_UNDOCUMENTED", out)
        code, out = self.run_checker(strip_cascade(self.good()))
        wp = self.tmp / "nodate.md"
        wp.write_text(no_date, encoding="utf-8")
        code, out = self.run_checker(strip_cascade(self.good()), ["--cascade-waiver", str(wp)])
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_WAIVER_UNDOCUMENTED", out)


class PostMergeFollowupTests(Base):
    """Report 37 P2 follow-ups: PR180-007 residual, PR184-014, PR184-015."""

    # PR180-007 residual: stale marketing-brief version labels anywhere in the skill's files.
    def test_p2_007b_no_stale_marketing_brief_labels_in_skill_files(self):
        current = skill_version(MB_DIR)
        stale = []
        for p in sorted(MB_DIR.rglob("*")):
            if not p.is_file() or p.suffix not in (".md", ".py", ".yaml", ".json", ".txt"):
                continue
            if p.name in ("HISTORY.md", "CHANGELOG.md") or "__pycache__" in p.parts:
                continue
            for n, ln in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                for v in re.findall(r"marketing-brief v(\d+\.\d+\.\d+)", ln):
                    if v != current:
                        stale.append("%s:%d v%s" % (p.relative_to(MB_DIR), n, v))
                if p.name == "sources.md" and n == 1:
                    for v in re.findall(r"v(\d+\.\d+\.\d+)", ln):
                        if v != current:
                            stale.append("%s:%d v%s" % (p.relative_to(MB_DIR), n, v))
        self.assertEqual(stale, [], "stale marketing-brief version labels: %s" % stale)
        # Behavioral pair: the checker reports the same current version.
        r = subprocess.run([sys.executable, str(MB_CHECKER), "--version"], capture_output=True, text=True)
        self.assertIn(current, r.stdout + r.stderr)

    # PR184-014: the strategy value stops at the next field label.
    def test_pr184_014_same_line_serves_clause_does_not_satisfy_strategy_lock(self):
        brief = set_section2_line(self.good(), "Strategy record:",
                                  "Strategy record: Strategy v1, locked 2020-01-01. Serves: built on Strategy v3.")
        lock = "# Strategy Lock\nVersion: v3\n- Status: LOCKED\n"
        code, out = self.run_checker(brief, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 1, out)
        self.assertIn("Strategy lock version (v3)", out)
        code, out, _ = self.run_fixture(brief=brief, strategy_lock=lock)
        self.assertEqual(code, 1, out)
        self.assertIn("Strategy lock version (v3)", out)
        # Control: a current strategy record followed by a Serves clause still passes.
        ok = set_section2_line(self.good(), "Strategy record:",
                               "Strategy record: Strategy v3, locked 2026-12-28. Serves: help in-house marketers.")
        code, out = self.run_checker(ok, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 0, out)

    def test_pr184_014_unlabelled_strategy_line_fails_unversioned(self):
        brief = set_section2_line(self.good(), "Strategy record:",
                                  "Upstream direction: Strategy v3, locked 2026-12-28. Serves: help in-house marketers.")
        lock = "# Strategy Lock\nVersion: v3\n- Status: LOCKED\n"
        code, out = self.run_checker(brief, ["--require-cascade"], {"--strategy-lock": lock})
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_UNVERSIONED", out)
        code, out, _ = self.run_fixture(brief=brief, strategy_lock=lock)
        self.assertEqual(code, 1, out)
        self.assertIn("UPSTREAM_LOCK_UNVERSIONED", out)

    def test_pr184_014_shipped_fixture_keeps_serves_on_its_own_line(self):
        for fx in sorted(DQG_FIX.glob("*/marketing_brief.md")):
            for ln in fx.read_text(encoding="utf-8").splitlines():
                if ln.startswith("Strategy record:"):
                    self.assertNotRegex(ln, r"\sServes\s*[:：]", str(fx))
        code, out, _ = self.run_fixture()
        self.assertEqual(code, 0, out)

    # PR184-015: a cascade waiver dated after the run date is refused.
    def _waiver(self, date):
        return WAIVER_OK.replace("Date: 2026-12-29", "Date: %s" % date)

    def test_pr184_015_future_dated_waiver_fails(self):
        code, out, _ = self.run_fixture(brief=strip_cascade(self.good()),
                                        manifest_extra="  require_cascade: false\n  cascade_waiver: waiver.md\n",
                                        files={"waiver.md": self._waiver("2027-06-01")})
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_WAIVER_FUTURE_DATED", out)
        wp = self.tmp / "future.md"
        wp.write_text(self._waiver("2027-06-01"), encoding="utf-8")
        code, out = self.run_checker(strip_cascade(self.good()), ["--cascade-waiver", str(wp), "--run-date", "2026-12-29"])
        self.assertEqual(code, 1, out)
        self.assertIn("CASCADE_WAIVER_FUTURE_DATED", out)

    def test_pr184_015_waiver_dated_on_run_date_passes(self):
        code, out, _ = self.run_fixture(brief=strip_cascade(self.good()),
                                        manifest_extra="  require_cascade: false\n  cascade_waiver: waiver.md\n",
                                        files={"waiver.md": self._waiver("2026-12-29")})
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
