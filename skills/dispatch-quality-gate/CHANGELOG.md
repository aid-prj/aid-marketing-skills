# Changelog: dispatch-quality-gate

## v2.5.9 (2026-12-29)
- Objective: only exact per-post publication approvals pass to the owner as irreversible decisions; every creative choice still fails.
- Fix record: at the approval packet check, the classifier blocked a 31-slot per-post publication approval field. The first fix added broad publication patterns, which let creative choices through in review.
- Only a whole line matching "Post N: APPROVE / EDIT / HOLD" or 「投稿N：承認／修正／保留」 is a publication approval; a field of several such lines passes only when every line matches. All other questions use the existing classifier unchanged.

## v2.5.8 (2026-12-29)
- Objective: Note checks fail closed, so a Japanese Note cannot skip the SEO and title checks through a missing platform or an unknown language value, and Japanese output-type names receive the same skills check.
- Fix record: at the brief dispatch and show stages, any language value other than a few Japanese forms skipped the Japanese Note checks, a missing platform was accepted, and Japanese output-type names did not require `SKILLS_USED`.
- Added `CONTENT_LANGUAGE_UNKNOWN` and `CONTENT_PLATFORM_MISSING`, and Japanese output-type names for article, Note, slide, post and carousel content.

## v2.5.7 (2026-12-29)
- Objective: a content brief records which skills shaped it, and Japanese Note articles do not skip the SEO and title gates.
- Fix record: at the brief dispatch stage, a Note brief went out without `seo-writing-ja` and the title-length and front-loading gate, because no one ran pre-flight skill discovery and the gate did not check for it.
- At dispatch and show, content briefs now need `SKILLS_USED` (`SKILLS_USED_MISSING`). Japanese Note articles need `seo_lock` or a reasoned `not supplied` record (`SEO_LOCK_MISSING`) and a passing `title_gate` (`TITLE_GATE_MISSING`).
- Updated the manifest template and format docs, and added `tests/test_content_skills_gate.py`.

## v2.5.6 (2026-12-29)
- Objective: the dispatch show gate applies the same reader checks as perception-flow v0.3.2, and internal Perception Flow Model and Brand Holotype Model foundation sheets do not need the marketing brief that comes after them. Added `deliverable.foundation_sheet`; reader-facing pieces still require a marketing brief. Added refusal codes `PANEL_OVERRIDE_REFUSED`, `AI_PROXY_TIER_A_REFUSED`, and `AI_PROXY_NOT_INTERNAL`.

## v2.5.5 (2026-12-29)
- Page-cite cross-check (2026-12-29): Objective: every reader finds the cited statement on the printed page named. The book cites were compared with a second review record, CITATION_CHECK.md, and with the printed pages where the records differed in scope. No cite changed. The cross-check is recorded in [references/sources.md](references/sources.md).
- Page-cite verification (2026-12-29): Objective: every reader finds the cited statement on the printed page named. Fix record: at the citation check against the book page images, some cites to 『ブランディングの文法』 pointed to neighbouring pages or included pages on other topics. The cites are corrected, and each check is recorded under Page-cite verification in [references/sources.md](references/sources.md). The version is unchanged because this version has not been merged. The corrected cite is a comment in the bundled scripts/check_marketing_brief.py, which stays identical to the marketing-brief copy.
- Objective: a changed gate behaviour is visible in the gate version, so every current pin sends the work to the checker that enforces the current brief contract.
- The bundled `scripts/check_marketing_brief.py` is synced with `marketing-brief` v1.2.0. A brief under the transition contract that lacks a required Perception Flow Model transition field is refused as `MARKETING_BRIEF_INCOMPLETE`, with the checker's code in the message. Briefs written under 1.1.x keep their earlier result.
- Fix record: at the gate versioning stage, the synced checker changed the gate's behaviour, because transition briefs can now fail where they passed before, but the gate stayed at v2.5.4 on the grounds that its refusal codes were unchanged. The gate is now v2.5.5, and every current pin is updated.

## v2.5.4 (2026-12-29)
- Objective: every refusal names its actual cause, and a control item can never become a winner, selection or lock, whatever it is renamed or re-punctuated to.
- The Perception Flow Model show check now reports checker `CONTROL_ITEM_SELECTED` as `PF_CONTROL_SELECTED`, keeping the checker code in the message. `CANDIDATE_ID_UNRESOLVED` is reported as `PF_CHECK_FAILED`.
- Fix record: under v2.5.3, at the show-gate stage, every error from the show and blind-reaction checks took the generic code of that check, so a selected control was reported as `PF_MISSING_REAL_READER_READ` or `PF_FAILED_BLIND_PRETEST`.
- Added `tests/test_perception_flow_control_gate.py`.

## v2.5.3 (2026-12-29)
- Objective: when the owner has decided on one design, the show packet proves that decision with a dated owner record, shows exactly one design, and renders exact type by code, while the full-brief and complete-lockup checks still hold.
- Added `visual_identity.mode: single_design`. It requires a dated owner record (`visual_identity.owner_record`), exactly one design (`design_count: 1` or a `designs` list with one entry), and `routing.image_class: exact_type` whose routed tool is code rendering.
- `single_design` waives the stylistic-range check (`range_check`) only. The research record, full-brief record, complete-lockup evidence, and routed-tool checks still apply. A missing or undated owner record, a future-dated owner record, more or fewer than one design, another image class, a non-code route, or an unknown mode is refused with `VI_SINGLE_DESIGN_INVALID`.
- Fix record: before this version the gate had no single-design mode, so a packet showing one owner-chosen design failed `VI_MISSING_RANGE_CHECK` unless it produced a range of directions the owner had not asked for.
- Added `tests/test_single_design_mode.py`.

## v2.5.2 (2026-12-29)
- Objective: no statement ships without a brief that is accepted and current against the latest locked strategy.
- Synced the bundled `scripts/check_marketing_brief.py` with `marketing-brief` v1.1.2: the strategy record value stops at the next field label, a brief with no labelled strategy line fails `UPSTREAM_LOCK_UNVERSIONED`, and a cascade waiver dated after the run date fails `CASCADE_WAIVER_FUTURE_DATED`.
- On a cascade opt-out, the gate passes `--run-date` from the manifest's `foundation.checked_at` date when recorded.
- Split the same-line `Serves:` clause onto its own line in the shipped brief fixtures, matching the template layout.

## v2.5.1 (2026-12-29)
- Objective: no statement ships without a brief that is accepted and current against the latest locked strategy.
- Synced the bundled `scripts/check_marketing_brief.py` with `marketing-brief` v1.1.1: the strategy lock is compared only with the brief's strategy record line, and a cited lock header with no comparable version or date fails `UPSTREAM_LOCK_UNVERSIONED`.
- `require_cascade: false` (boolean or the string `"false"`) now passes `--cascade-waiver` to the checker, from `marketing_brief.cascade_waiver`. Without a dated, documented overlay waiver that cites its objective, the gate refuses `MARKETING_BRIEF_INCOMPLETE` with `CASCADE_WAIVER_UNDOCUMENTED`.
- Documented `marketing_brief.cascade_waiver` in `references/manifest-format.md` and the manifest template; set the `manifest-format.md` title to v2.5.1.
- Note: briefs written under marketing-brief 1.0.0 will HOLD until reissued, as expected.

## v2.5.0 (2026-12-29)
- Objective: every reader-facing brief starts from current upstream foundation locks, real dated audience evidence, and an explicit objective cascade before drafting begins.
- Fix record (missed objective and stage): at the dispatch stage, `check_marketing_brief()` left `--require-cascade` opt-in, did not compare the brief's section 2 against the manifest's locked strategy and Perception Flow Model files, did not distinguish `HOLD: Research Required` (exit 3) from generic brief failure, and `assets/aid-run-manifest.template.yaml` omitted the `marketing_brief:` block.
- Synced bundled `scripts/check_marketing_brief.py` with `marketing-brief` v1.1.0 (`STATUS_MISSING`, `HOLD_RESEARCH_REQUIRED` exit 3, `--strategy-lock`, `--pfm-lock`).
- Updated `scripts/aid_dispatch_gate.py` `check_marketing_brief()` to enforce `--require-cascade` by default for reader-facing deliverables and `brief`, pass `--strategy-lock` and `--pfm-lock` from `foundation.layers` when present, and emit `MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED` on exit 3.
- Added `marketing_brief:` (`path`, `require_cascade: true`) to `assets/aid-run-manifest.template.yaml` and updated `references/manifest-format.md`.

## v2.4.0 (2026-12-29)
- Objective: no Perception Flow Model lock reaches the owner (show stage) without a recorded real-reader reaction read by a non-maker.
- Fix record (missed objective and stage): at the show stage, the dispatch gate did not call the real-reader requirement added in perception-flow v0.2.28, so a lock could reach the owner without a real reader's reaction.
- Added `perception_flow_packet` to the manifest. At `--stage show`, the gate imports the perception-flow checker and reuses its show, blind reaction and full checks. New refusal codes: `PF_MISSING_REAL_READER_READ`, `PF_MISSING_BLIND_PRETEST`, `PF_FAILED_BLIND_PRETEST`, `PF_CHECK_FAILED`, and `PF_CHECKER_UNAVAILABLE`.
- Updated `references/manifest-format.md` and `assets/aid-run-manifest.template.yaml`, and added `tests/test_perception_flow_show_gate.py`.

## v2.3.0 (2026-12-29)
- Version: main already released v2.2.0 for the marketing brief check, so this change is v2.3.0.
- Objective: ensure every visual-identity or logo-lockup option set reaching the owner looks professionally stylish, covers a genuinely different range of styles, and is complete with every asset in place, using the project's routed image tool.
- Fix record (missed objective and stage): a prior banner and lockup run missed this objective at the brief and generation stages (no reference research, unrouted generic image tool producing one typeface hand at different weights, fragment-only prompt omitting real logo and tagline, and no pre-scoring stylistic-range check).
- Added `visual_identity` deliverable type and `check_visual_identity()` at `--stage show` in `scripts/aid_dispatch_gate.py` with five distinct refusal codes: `VI_MISSING_RESEARCH`, `VI_FRAGMENT_ONLY`, `VI_MISSING_RANGE_CHECK`, `VI_INCOMPLETE_LOCKUP`, and `VI_UNROUTED_TOOL`.
- The routed-tool check requires and reads the project routing config (JSON `routes.<image_class>.tool`), so tool choice comes from one project configuration rather than values declared by the manifest itself.
- Updated `references/manifest-format.md`, `assets/aid-run-manifest.template.yaml`, and `evals/evals.md`.
- Added unit test suite `tests/test_visual_identity_gate.py`.

## v2.2.0 (2026-12-29)
- Objective: the maker starts from a written brief that states the audience change the work must cause and how it will be judged. Added the marketing brief check. Reader-facing creative deliverables and `deliverable.type: brief` must name `marketing_brief.path`; the gate runs `marketing-brief` v1.0.0's `check_marketing_brief.py` on it and reports `MARKETING_BRIEF_MISSING` or `MARKETING_BRIEF_INCOMPLETE` with each missing decision.
- Bundled a copy of `check_marketing_brief.py` in `scripts/` so installed copies of the gate can run the check. `--marketing-brief-checker` points to another copy.
- Existing manifests for reader-facing work that do not name a marketing brief now fail. Add `marketing_brief.path`, or, for internal research and skill changes, `marketing_brief: {na: true, na_reason: not_reader_facing}`.
- Tests: `tests/test_marketing_brief_gate.py`. Existing pass fixtures now carry a good brief, and existing fail fixtures carry a good brief so each still fails only for its own defect.

## v2.1.0 (2026-12-29)
- Added canonical objective cascade schema ([references/objective-cascade.md](references/objective-cascade.md)) covering Strategy, Canonical Quadrant, Brand Holotype Model, Perception Flow Model, brief, and output.
- Enforced parent link integrity, upstream staleness detection (version, SHA-256, and lock timestamp), lead-with-objective checks for briefs and fix records, labelled backstop rules, and explicit refusal codes in `scripts/aid_dispatch_gate.py`.
- Updated `scripts/aid_brief_build.py` (v1.1.0) to open generated delegation briefs with the Objective Cascade block when present.
- Added unit test suite `tests/test_objective_cascade.py`.

## v2.0.3 (2026-12-29)
- Allow the first piece of a new output type to be shown after a passing reader test and non-maker review, with its exemplar pending approval. Refuse the first-piece exception when an approved exemplar already exists.
- Locate the private skill library automatically, fail at show when private skills cannot be verified, and require Git commit IDs for frozen private pins.

## v2.0.2 (2026-12-29)
- Check frozen builds against the saved commit named in `frozen_main_sha`. A different file with the same skill version on current main now gives a warning; a newer skill version still fails. Manifests without a saved commit keep the previous checks.

## v2.0.1 (2026-12-29)
- Read foundation lock state only from each record's explicit Status field, failing closed when that field is missing, unrecognized, or conflicting.

## v2.0.0 (2026-12-29)
- Unified entry point: integrated one-off visual receipt verification (`--receipt` / `one_off_visual_receipt`) and visual design gate plug-in (`visual_design` / `--visual-gate-script`) into `aid_dispatch_gate.py`.
- Added `scripts/aid_brief_build.py` (generates delegation briefs from passing dispatch manifests with embedded full `SKILL.md` texts, SHA-256 digests, and `DISPATCH_GATE_RECEIPT: PASS`).
- Added `scripts/aid_reanchor.py` (generates standing rules + open manifests re-anchoring file).
- Hardened checks: required `reviewer.review_file` on disk, verified `SKILL.md` SHA-256 against main, enforced required skills per deliverable type (including `carousel`), made STAC lock time >= draft a hard FAIL, forbade `GO_INFERRED` when Perception Flow Model is unlocked.
- Added append-only failure log (`--failure-log`) and summary (`--summarize-failures`).
- Added the owner-question filter for manifests and approval packets, and the output-type registry check used with `output-type-onboarding`.
- Expanded process regression suite and CI trigger paths to cover gate, router, and delegation contract changes.

## v1.0.0 (2026-12-29)
- Initial release of `dispatch-quality-gate` and `scripts/aid_dispatch_gate.py`.
