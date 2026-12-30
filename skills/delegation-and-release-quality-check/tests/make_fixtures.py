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
        "creative-brief-prerequisite-check": {"version": "1.1.0", "sha256": SAMPLE_SHA},
        "stac-objective-setting": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "creative-skill-research-update-check": {"version": "1.2.0", "sha256": SAMPLE_SHA},
        "reuse-suitability-check": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "deliverable-score-tracking": {"version": "1.0.2", "sha256": SAMPLE_SHA},
        "skill-and-template-selection": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "delegation-brief-and-delivery-check": {"version": "1.2.0", "sha256": SAMPLE_SHA},
        "generated-image-and-video-review": {"version": "1.0.3", "sha256": SAMPLE_SHA},
        "brand-visual-consistency-check": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "carousel-and-diagram-sequence-brief": {"version": "1.0.0", "sha256": SAMPLE_SHA},
        "header-thumbnail-and-social-card-brief": None,
        "creative-template-and-example-development": {"version": "1.0.0", "sha256": SAMPLE_SHA},
    },
    "project-overlay-skills": {"example-voice-overlay": {"version": "0.8.1", "sha256": SAMPLE_SHA}},
}


def w(base, rel, text):
    p = base / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def locks(base, pfm_locked=True):
    w(base, "locks/strategy-lock.md", "# Strategy Lock\nVersion: v3\nLocked: 2026-12-28\n\n- Status: LOCKED\n")
    w(base, "locks/canonical-quadrant-lock.md", "# Canonical Quadrant Lock\n\n- Status: LOCKED as a consolidation\n")
    w(base, "locks/brand-holotype-lock.md", "# Brand Holotype Model Lock\n\n- Status: LOCKED\n")
    if pfm_locked:
        w(base, "locks/perception-flow-lock.md", "# Perception Flow Model Lock\nVersion: v1\nLocked: 2026-12-28\n\n- Status: LOCKED\n")
    else:
        w(base, "locks/perception-flow-lock.md",
          "# Perception Flow Model Lock\n\n- Status: PARTIAL LOCK. The sheet is NOT filled. Fields stay unconfirmed.\n")


def common_files(base):
    w(base, "records/STAC_objective.md", "# STAC objective\n\nLocked: 2026-12-29 09:00 JST\n\nSpecific... Testable... Achievable... Consistent...\n")
    w(base, "records/scoring_criteria.md", "# Scoring criteria derived from the STAC objective\n\nLocked before drafting.\n")
    w(base, "records/research_receipt.md", "# Research receipt\n\nDate: 2026-12-29\n")
    w(base, "records/review_independent.md", "# Independent Non-Maker Review\n\nReviewer: independent-reviewer\nVerdict: PASS (29/30)\nEvidence checked against locked STAC criteria.\n")
    w(base, "records/template_header.html", "<div>approved template</div>\n")
    w(base, "records/design_tokens.json", '{"reason": "No identity supplied for this fixture. Use neutral grayscale."}\n')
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

SKILLS_ARTICLE_OK = f"""SKILLS_USED:
  - {{slug: marketing-brief, version: "1.2.0", step: brief}}
skills_loaded:
  - {{name: creative-brief-prerequisite-check, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: creative-skill-research-update-check, repository: aid-marketing-skills, version: "1.2.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: reuse-suitability-check, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_BRIEF_OK = f"""SKILLS_USED:
  - {{slug: marketing-brief, version: "1.2.0", step: brief}}
skills_loaded:
  - {{name: creative-brief-prerequisite-check, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: skill-and-template-selection, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: delegation-brief-and-delivery-check, repository: aid-marketing-skills, version: "1.2.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_VISUAL_OK = f"""skills_loaded:
  - {{name: creative-brief-prerequisite-check, repository: aid-marketing-skills, version: "1.1.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: stac-objective-setting, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: creative-skill-research-update-check, repository: aid-marketing-skills, version: "1.2.0", sha256: "{SAMPLE_SHA}"}}
  - {{name: generated-image-and-video-review, repository: aid-marketing-skills, version: "1.0.3", sha256: "{SAMPLE_SHA}"}}
  - {{name: brand-visual-consistency-check, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

SKILLS_CAROUSEL_OK = SKILLS_VISUAL_OK + f"""  - {{name: carousel-and-diagram-sequence-brief, repository: aid-marketing-skills, version: "1.0.0", sha256: "{SAMPLE_SHA}"}}
"""

PASS_SHOW_ARTICLE = """manifest_version: "2.0"
run_id: example-article-01
deliverable:
  platform: website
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
  platform: website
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




ORIGINAL_FIXTURES = {
    "fail_banner_reproduction", "fail_foundation_missing_layer", "fail_ledger_row_missing",
    "fail_missing_research", "fail_na_reason_not_allowed", "fail_na_without_reason",
    "fail_profile_visual_mock_only", "fail_reuse_stale", "fail_reviewer_is_maker",
    "fail_stac_locked_after_draft", "fail_stale_skill_version", "pass_dispatch_brief",
    "pass_show_article", "pass_show_profile_visual",
}
ADDED_RECORDS = {
    "records/design_tokens.json", "records/exemplar_comparison.md",
    "records/review_independent.md", "records/template_header.html",
}


def finalize():
    """Add one shared output-type registry and remove duplicate fixture support files."""
    import sys
    sys.path.insert(0, str(FIX.parent.parent / "scripts"))
    import aid_dispatch_gate as gate

    canon = FIX / "pass_show_article"
    helper = gate.load_helper("output_type_registry")
    h = lambda rel: helper.digest(canon / rel)

    def entry(name, tid):
        zone = {
            "measurement_status": "measured",
            "evidence_source": "live_platform_page",
            "live_url": "https://example.com/profile",
            "visible_area_px": "1440x240",
            "measured_at": "2026-12-29 08:56 JST",
        }
        return {
            "template_id": tid,
            "output_type": name,
            "gate_types": [name],
            "status": "active",
            "template_path": "records/template_header.html",
            "research": {"date": "2026-12-29 08:55 JST", "sources": ["public best-practice guide"]},
            "safe_zones": {"desktop": dict(zone), "mobile": dict(zone, visible_area_px="390x63")},
            "stac": {
                "id": name + "-stac-v1",
                "status": "locked",
                "locked_at": "2026-12-29 09:00 JST",
                "path": "records/STAC_objective.md",
                "sha256": h("records/STAC_objective.md"),
                "dimensions": ["reader_understanding", "next_action"],
            },
            "exemplars": [{
                "id": name + "-exemplar-1",
                "path": "drafts/draft_v1.md",
                "sha256": h("drafts/draft_v1.md"),
                "status": "approved_exemplar",
                "created_at": "2026-12-29 09:30 JST",
                "maker": "fixture-maker",
                "reader_test": {"verdict": "PASS", "path": "records/exemplar_comparison.md", "criteria_id": name + "-stac-v1"},
                "non_maker_review": {"reviewer": "independent-reviewer", "verdict": "PASS", "path": "records/review_independent.md", "criteria_id": name + "-stac-v1"},
                "scores": {"reader_understanding": 14, "next_action": 14},
                "evidence": {"reader_understanding": "Test readers restated the main message.", "next_action": "Test readers named the intended next step."},
            }],
            "open_conflicts": [],
        }

    templates = []
    for name in gate.TYPES:
        if gate.TYPES[name]["creative"]:
            templates.append(entry(name, "header-v1" if name == "profile_visual" else name.replace("_", "-") + "-v1"))
    # Carousel fixtures share the visual fixture's header template id in visual_design;
    # each fixture below points to the template registered for its own type.
    reg = {"registry_version": "1.1.0", "templates": templates}
    (canon / "output_type_registry.json").write_text(json.dumps(reg, indent=2) + "\n", encoding="utf-8")
    by_type = {t["output_type"]: t["template_id"] for t in templates}

    article = canon / "aid-run-manifest.yaml"
    base_text = article.read_text(encoding="utf-8")
    creative = FIX / "fail_creative_owner_question_x_header_subline"
    visual = (FIX / "pass_show_profile_visual" / "aid-run-manifest.yaml").read_text(encoding="utf-8")
    w(creative, "aid-run-manifest.yaml", visual +
      "owner_questions:\n"
      "  - question: \"Should the X header include a sub-line under the tagline, or use the tagline only?\"\n"
      "    category: strategy\n")
    w(FIX / "fail_unregistered_output_type", "aid-run-manifest.yaml",
      base_text + "output_type:\n  name: short-video\n  registry: ../pass_show_article/output_type_registry.json\n")

    for d in sorted(p for p in FIX.iterdir() if p.is_dir()):
        mp = d / "aid-run-manifest.yaml"
        if not mp.is_file():
            continue
        text = mp.read_text(encoding="utf-8")
        m = gate.parse_yaml(text)
        dtype = (m.get("deliverable") or {}).get("type")
        if dtype in by_type and "output_type" not in m:
            tid = by_type[dtype]
            registry = "output_type_registry.json" if d == canon else "../pass_show_article/output_type_registry.json"
            text += "output_type:\n  name: %s\n  registry: %s\n  template_id: %s\n" % (dtype, registry, tid)
            text = text.replace("visual_design:\n  template_id: header-v1", "visual_design:\n  template_id: " + tid)

        if d != canon:
            for f in sorted(d.rglob("*")):
                if not f.is_file() or f == mp:
                    continue
                rel = f.relative_to(d).as_posix()
                original = d.name in ORIGINAL_FIXTURES and rel not in ADDED_RECORDS
                if original:
                    continue
                shared = canon / rel
                if shared.is_file() and shared.read_bytes() == f.read_bytes():
                    import re
                    text = re.sub(r"(?<![\w/.])" + re.escape(rel) + r"(?![\w/])", "../pass_show_article/" + rel, text)
                    f.unlink()

        if d.name in ("fail_creative_owner_question_x_header_subline", "fail_unregistered_output_type") or d.name not in ORIGINAL_FIXTURES:
            # New fixtures are stored as a manifest only; point every support path at the shared fixture.
            import re
            for f in sorted(canon.rglob("*")):
                if f.is_file() and f.name != "aid-run-manifest.yaml":
                    rel = f.relative_to(canon).as_posix()
                    if not (d / rel).exists():
                        text = re.sub(r"(?<![\w/.])" + re.escape(rel) + r"(?![\w/])", "../pass_show_article/" + rel, text)

        # Remove empty directories left in new fixtures.
        for sub in sorted((p for p in d.rglob("*") if p.is_dir()), reverse=True):
            if not any(sub.iterdir()):
                sub.rmdir()

        if "owner_questions:" not in text:
            text += "owner_questions: []\n"
        mp.write_text(text, encoding="utf-8")

if __name__ == "__main__":
    build()
    finalize()
    print("Built fixtures in", FIX)
