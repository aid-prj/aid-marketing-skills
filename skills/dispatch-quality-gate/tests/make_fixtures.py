#!/usr/bin/env python3
"""Builds the test fixtures for aid_dispatch_gate.py. Run from the skill folder:
    python3 tests/make_fixtures.py
Rewrites tests/fixtures/. Fixture files are committed so tests do not depend on this script.
"""
import json
import os
import shutil
from pathlib import Path

FIX = Path(__file__).resolve().parent / "fixtures"

VERSIONS = {
    "aid-marketing-skills": {
        "foundation-order-gate": "1.0.1",
        "stac-objective-setting": "1.0.0",
        "research-skills-before-iterating-output": "1.0.1",
        "reuse-freshness-gate": "1.0.0",
        "output-score-ledger": "1.0.2",
        "headers-thumbnails-social-cards": None,
    },
    "project-overlay-skills": {"example-voice-overlay": "0.8.1"},
}


def w(base, rel, text):
    p = base / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def locks(base, pfm_locked=True):
    w(base, "locks/strategy-lock.md", "# Strategy Lock\n\n- Status: LOCKED\n")
    w(base, "locks/canonical-quadrant-lock.md", "# Canonical Quadrant Lock\n\n- Status: LOCKED as a consolidation\n")
    w(base, "locks/brand-holotype-lock.md", "# Brand Holotype Model Lock\n\n- Status: LOCKED\n")
    if pfm_locked:
        w(base, "locks/perception-flow-lock.md", "# Perception Flow Model Lock\n\n- Status: LOCKED\n")
    else:
        w(base, "locks/perception-flow-lock.md",
          "# Perception Flow Model Lock\n\n- Status: PARTIAL LOCK. The sheet is NOT filled. Fields stay unconfirmed.\n")


def common_files(base):
    w(base, "records/STAC_objective.md", "# STAC objective\n\nLocked: 2026-12-29 09:00 JST\n\nSpecific... Testable... Achievable... Consistent...\n")
    w(base, "records/scoring_criteria.md", "# Scoring criteria derived from the STAC objective\n\nLocked before drafting.\n")
    w(base, "records/research_receipt.md", "# Research receipt\n\nDate: 2026-12-29\n")
    w(base, "drafts/draft_v1.md", "draft text\n")
    w(base, "ledgers/score_ledger.md", "| Date | Output |\n|---|---|\n| 2026-12-29 | example-article-01 |\n")
    for n in ("live_desktop.png", "live_mobile.png", "desktop_mock.png"):
        (base / "evidence").mkdir(parents=True, exist_ok=True)
        (base / "evidence" / n).write_text("placeholder image file for fixture existence checks\n", encoding="utf-8")


FOUNDATION_OK = """foundation:
  result: GO
  checked_at: "2026-12-29 08:50 JST"
  layers:
    strategy: {path: locks/strategy-lock.md, lock_status: locked}
    canonical_quadrant: {path: locks/canonical-quadrant-lock.md, lock_status: locked}
    brand_holotype: {path: locks/brand-holotype-lock.md, lock_status: locked}
    perception_flow: {path: locks/perception-flow-lock.md, lock_status: locked}
"""

SKILLS_OK = """skills_loaded:
  - {name: foundation-order-gate, repository: aid-marketing-skills, version: "1.0.1"}
  - {name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0"}
  - {name: research-skills-before-iterating-output, repository: aid-marketing-skills, version: "1.0.1"}
  - {name: reuse-freshness-gate, repository: aid-marketing-skills, version: "1.0.0"}
"""

PASS_SHOW_ARTICLE = """manifest_version: "1.0"
run_id: example-article-01
deliverable:
  id: example-article-01
  type: article
  public_facing: true
  shown_to_owner: true
  maker: writer-seat
""" + FOUNDATION_OK + """stac_objective:
  path: records/STAC_objective.md
  locked_at: "2026-12-29 09:00 JST"
scoring_criteria:
  path: records/scoring_criteria.md
  locked_at: "2026-12-29 09:00 JST"
research:
  status: done
  date: "2026-12-29 08:55 JST"
  sources:
    - records/research_receipt.md
    - public best-practice guide on article openings
""" + SKILLS_OK + """reuse_freshness:
  result: Fresh
  checked_at: "2026-12-29 08:50 JST"
drafts:
  - {path: drafts/draft_v1.md, created_at: "2026-12-29 10:00 JST"}
reviewer:
  name: independent-reviewer
  verdict: PASS
  reviewed_at: "2026-12-29 11:00 JST"
live_surface:
  na: true
  na_reason: not_a_visual_or_profile_item
score_ledger:
  path: ledgers/score_ledger.md
  row_ref: example-article-01
"""

PASS_DISPATCH_BRIEF = """manifest_version: "1.0"
run_id: example-brief-01
deliverable:
  id: example-brief-01
  type: brief
  public_facing: false
  maker: lead-seat
""" + FOUNDATION_OK + """stac_objective:
  path: records/STAC_objective.md
  locked_at: "2026-12-29 09:00 JST"
scoring_criteria:
  path: records/scoring_criteria.md
  locked_at: "2026-12-29 09:00 JST"
research:
  status: planned
  planned_sources:
    - best-practice sources for this article type
""" + SKILLS_OK + """reuse_freshness:
  result: Fresh
"""

PASS_SHOW_PROFILE_VISUAL = """manifest_version: "1.0"
run_id: example-profile-header-01
deliverable:
  id: example-profile-header-01
  type: profile_visual
  public_facing: true
  shown_to_owner: true
  maker: design-seat
""" + FOUNDATION_OK + """stac_objective:
  path: records/STAC_objective.md
  locked_at: "2026-12-29 09:00 JST"
scoring_criteria:
  path: records/scoring_criteria.md
  locked_at: "2026-12-29 09:00 JST"
research:
  status: done
  date: "2026-12-29 08:55 JST"
  sources:
    - measured live profile page at desktop and mobile widths
""" + SKILLS_OK + """reuse_freshness:
  result: Fresh
drafts:
  - {path: drafts/draft_v1.md, created_at: "2026-12-29 10:00 JST"}
reviewer:
  name: independent-reviewer
  verdict: PASS
live_surface:
  items:
    - platform: example-profile
      evidence_source: live_platform_page
      desktop_screenshot: evidence/live_desktop.png
      mobile_screenshot: evidence/live_mobile.png
      measured_visible_area: {desktop: "1440x240 px", mobile: "390x63 px"}
      content_inside_visible_area: true
score_ledger:
  path: ledgers/score_ledger.md
  row_ref: example-article-01
"""

# Reproduction of the profile banner failure of 2026-12-29:
# foundation not run and Perception Flow Model only partly locked; objective inferred the stage;
# no research before designing; the maker's own process scored the work; previews were mocks and
# crops of the upload file, not screenshots of the new banner on the live page; the visible strip
# the platform shows was not measured.
FAIL_BANNER = """manifest_version: "1.0"
run_id: profile-banners-reproduction
deliverable:
  id: profile-banners
  type: profile_visual
  public_facing: true
  shown_to_owner: true
  maker: design-seat
foundation:
  result: HOLD
  layers:
    strategy: {path: locks/strategy-lock.md, lock_status: locked}
    canonical_quadrant: {path: locks/canonical-quadrant-lock.md, lock_status: locked}
    brand_holotype: {path: locks/brand-holotype-lock.md, lock_status: locked}
    perception_flow: {path: locks/perception-flow-lock.md, lock_status: partial}
stac_objective:
  path: records/STAC_objective.md
  locked_at: "2026-12-29 09:16 JST"
scoring_criteria:
  path: records/STAC_objective.md
  locked_at: "2026-12-29 09:16 JST"
skills_loaded:
  - {name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0"}
reuse_freshness:
  result: Fresh
drafts:
  - {path: drafts/draft_v1.md, created_at: "2026-12-29 09:18 JST"}
reviewer:
  name: design-seat
  verdict: PASS
live_surface:
  items:
    - platform: note
      evidence_source: mock_preview
      desktop_screenshot: evidence/desktop_mock.png
      mobile_screenshot: evidence/desktop_mock.png
      content_inside_visible_area: false
score_ledger:
  path: ledgers/score_ledger.md
  row_ref: example-article-01
"""


def build():
    if FIX.exists():
        shutil.rmtree(FIX)
    FIX.mkdir(parents=True)
    (FIX / "versions.json").write_text(json.dumps(VERSIONS, indent=2), encoding="utf-8")

    cases = {
        "pass_show_article": (PASS_SHOW_ARTICLE, True),
        "pass_dispatch_brief": (PASS_DISPATCH_BRIEF, True),
        "pass_show_profile_visual": (PASS_SHOW_PROFILE_VISUAL, True),
        "fail_banner_reproduction": (FAIL_BANNER, False),
    }
    # single-defect variants of the passing article
    variants = {
        "fail_missing_research": ("research:\n  status: done\n  date: \"2026-12-29 08:55 JST\"\n  sources:\n    - records/research_receipt.md\n    - public best-practice guide on article openings\n", ""),
        "fail_reviewer_is_maker": ("  name: independent-reviewer\n", "  name: writer-seat\n"),
        "fail_stale_skill_version": ('stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0"', 'stac-objective-setting, repository: aid-marketing-skills, version: "0.9.0"'),
        "fail_stac_locked_after_draft": ('  locked_at: "2026-12-29 09:00 JST"\nscoring_criteria', '  locked_at: "2026-12-29 10:30 JST"\nscoring_criteria'),
        "fail_na_reason_not_allowed": ("  na_reason: not_a_visual_or_profile_item\n", "  na_reason: ran_out_of_time\n"),
        "fail_foundation_missing_layer": ("    perception_flow: {path: locks/perception-flow-lock.md, lock_status: locked}\n", ""),
        "fail_ledger_row_missing": ("  row_ref: example-article-01\n", "  row_ref: no-such-row\n"),
        "fail_reuse_stale": ("reuse_freshness:\n  result: Fresh\n", "reuse_freshness:\n  result: Possibly Stale\n"),
    }
    for name, (text, pfm) in cases.items():
        base = FIX / name
        locks(base, pfm_locked=pfm)
        common_files(base)
        w(base, "aid-run-manifest.yaml", text)
    for name, (old, new) in variants.items():
        assert old in PASS_SHOW_ARTICLE, name
        base = FIX / name
        locks(base)
        common_files(base)
        w(base, "aid-run-manifest.yaml", PASS_SHOW_ARTICLE.replace(old, new, 1))
    # profile visual checked only with a mock
    base = FIX / "fail_profile_visual_mock_only"
    locks(base)
    common_files(base)
    w(base, "aid-run-manifest.yaml", PASS_SHOW_PROFILE_VISUAL.replace("evidence_source: live_platform_page", "evidence_source: mock_preview"))
    # N/A without a reason
    base = FIX / "fail_na_without_reason"
    locks(base)
    common_files(base)
    w(base, "aid-run-manifest.yaml", PASS_SHOW_ARTICLE.replace("live_surface:\n  na: true\n  na_reason: not_a_visual_or_profile_item\n", "live_surface: N/A\n"))
    print("fixtures written to", FIX)


if __name__ == "__main__":
    build()
