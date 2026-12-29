#!/usr/bin/env python3
"""Builds the test fixtures for aid_dispatch_gate.py v2.0.0. Run from the skill folder:
    python3 tests/make_fixtures.py
Rewrites tests/fixtures/. Fixture files are committed so tests do not depend on this script.
"""
import hashlib
import json
import shutil
from pathlib import Path

FIX = Path(__file__).resolve().parent / "fixtures"

SAMPLE_SHA = hashlib.sha256(b"fixture-skill-content-v2\n").hexdigest()
STALE_SHA = hashlib.sha256(b"stale-skill-content-v1\n").hexdigest()

VERSIONS = {
    "aid-marketing-skills": {
        "foundation-order-gate": {"version": "1.1.0", "sha256": SAMPLE_SHA},
        "stac-objective-setting": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "research-skills-before-iterating-output": {"version": "1.1.0", "sha256": SAMPLE_SHA},
        "reuse-freshness-gate": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "output-score-ledger": {"version": "1.0.2", "sha256": SAMPLE_SHA},
        "pre-flight-skill-discovery": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "delegation-contract-enforcer": {"version": "1.1.0", "sha256": SAMPLE_SHA},
        "generated-asset-acceptance-check": {"version": "1.0.3", "sha256": SAMPLE_SHA},
        "brand-visual-lock-and-series-consistency": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "carousel-and-diagram-sequence-brief": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "headers-thumbnails-social-cards": None,
    },
    "project-overlay-skills": {"example-voice-overlay": {"version": "0.8.1", "sha256": SAMPLE_SHA}},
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
    w(base, "records/review_independent.md", "# Independent Non-Maker Review\n\nReviewer: independent-reviewer\nVerdict: PASS (29/30)\nEvidence checked against locked STAC criteria.\n")
    w(base, "records/template_header.html", "<div>approved template</div>\n")
    w(base, "records/design_tokens.json", '{"primary": "#0F172A"}\n')
    w(base, "records/exemplar_comparison.md", "# Exemplar Comparison\n\nCompared side by side against approved exemplars: PASS.\n")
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

SKILLS_ARTICLE_OK = f"""skills_loaded:
  - {{name: foundation-order-gate, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: research-skills-before-iterating-output, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: reuse-freshness-gate, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_BRIEF_OK = f"""skills_loaded:
  - {{name: foundation-order-gate, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: pre-flight-skill-discovery, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: delegation-contract-enforcer, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_VISUAL_OK = f"""skills_loaded:
  - {{name: foundation-order-gate, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: research-skills-before-iterating-output, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: generated-asset-acceptance-check, repository: aid-marketing-skills, version: "1.0.3", sha256: "{SAMPLE_SHA}"}}
  - {{name: brand-visual-lock-and-series-consistency, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_CAROUSEL_OK = SKILLS_VISUAL_OK + f"""  - {{name: carousel-and-diagram-sequence-brief, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

PASS_SHOW_ARTICLE = """manifest_version: "2.0"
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
""" + SKILLS_ARTICLE_OK + """reuse_freshness:
  result: Fresh
  checked_at: "2026-12-29 08:50 JST"
drafts:
  - {path: drafts/draft_v1.md, created_at: "2026-12-29 10:00 JST"}
reviewer:
  name: independent-reviewer
  verdict: PASS
  review_file: records/review_independent.md
  reviewed_at: "2026-12-29 11:00 JST"
live_surface:
  na: true
  na_reason: not_a_visual_or_profile_item
score_ledger:
  path: ledgers/score_ledger.md
  row_ref: example-article-01
"""

PASS_DISPATCH_BRIEF = """manifest_version: "2.0"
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
""" + SKILLS_BRIEF_OK + """reuse_freshness:
  result: Fresh
"""

PASS_SHOW_PROFILE_VISUAL = """manifest_version: "2.0"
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
""" + SKILLS_VISUAL_OK + """reuse_freshness:
  result: Fresh
drafts:
  - {path: drafts/draft_v1.md, created_at: "2026-12-29 10:00 JST"}
reviewer:
  name: independent-reviewer
  verdict: PASS
  review_file: records/review_independent.md
live_surface:
  items:
    - platform: example-profile
      evidence_source: live_platform_page
      desktop_screenshot: evidence/live_desktop.png
      mobile_screenshot: evidence/live_mobile.png
      measured_visible_area: {desktop: "1440x240 px", mobile: "390x63 px"}
      content_inside_visible_area: true
visual_design:
  template_id: header-v1
  template_path: records/template_header.html
  tokens_path: records/design_tokens.json
  token_lint_result: PASS
  exemplar_comparison_path: records/exemplar_comparison.md
  exemplar_verdict: PASS
score_ledger:
  path: ledgers/score_ledger.md
  row_ref: example-article-01
"""

PASS_SHOW_CAROUSEL = PASS_SHOW_PROFILE_VISUAL.replace(
    "type: profile_visual", "type: carousel"
).replace(
    "run_id: example-profile-header-01", "run_id: example-carousel-01"
).replace(
    SKILLS_VISUAL_OK, SKILLS_CAROUSEL_OK
)

FAIL_BANNER = """manifest_version: "2.0"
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
        "pass_show_carousel": (PASS_SHOW_CAROUSEL, True),
        "fail_banner_reproduction": (FAIL_BANNER, False),
    }
    variants = {
        "fail_missing_research": ("research:\n  status: done\n  date: \"2026-12-29 08:55 JST\"\n  sources:\n    - records/research_receipt.md\n    - public best-practice guide on article openings\n", ""),
        "fail_reviewer_is_maker": ("  name: independent-reviewer\n", "  name: writer-seat\n"),
        "fail_reviewer_missing_file": ("  review_file: records/review_independent.md\n", ""),
        "fail_stale_skill_version": (f'stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"', f'stac-objective-setting, repository: aid-marketing-skills, version: "0.9.0", sha256: "{SAMPLE_SHA}"'),
        "fail_skill_sha256_mismatch": (f'stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"', f'stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{STALE_SHA}"'),
        "fail_stac_locked_after_draft": ('  locked_at: "2026-12-29 09:00 JST"\nscoring_criteria', '  locked_at: "2026-12-29 10:30 JST"\nscoring_criteria'),
        "fail_na_reason_not_allowed": ("  na_reason: not_a_visual_or_profile_item\n", "  na_reason: ran_out_of_time\n"),
        "fail_na_without_reason": ("live_surface:\n  na: true\n  na_reason: not_a_visual_or_profile_item\n", "live_surface: N/A\n"),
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

    # Visual mock-only single-defect variant
    base = FIX / "fail_profile_visual_mock_only"
    locks(base)
    common_files(base)
    w(base, "aid-run-manifest.yaml", PASS_SHOW_PROFILE_VISUAL.replace(
        "evidence_source: live_platform_page", "evidence_source: mock_preview", 1
    ))

    # Inferred PFM when Perception Flow Model sheet is NOT locked
    base = FIX / "fail_inferred_pfm_when_unlocked"
    locks(base, pfm_locked=False)
    common_files(base)
    w(base, "aid-run-manifest.yaml", PASS_SHOW_ARTICLE.replace(
        "result: GO", "result: GO_INFERRED", 1
    ))

    # Carousel missing carousel-and-diagram-sequence-brief
    base = FIX / "fail_carousel_missing_skill"
    locks(base)
    common_files(base)
    w(base, "aid-run-manifest.yaml", PASS_SHOW_CAROUSEL.replace(
        f'  - {{name: carousel-and-diagram-sequence-brief, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}\n', ""
    ))


if __name__ == "__main__":
    build()
    print("Built fixtures in", FIX)
