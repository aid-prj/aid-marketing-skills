# Changelog: dispatch-quality-gate

## v2.2.0 (2026-12-29)
- Objective: ensure every visual-identity or logo-lockup option set reaching the owner looks professionally stylish, covers a genuinely different range of styles, and is complete with every asset in place, using the project's routed image tool.
- Fix record (missed objective and stage): a prior banner and lockup run missed this objective at the brief and generation stages (no reference research, unrouted generic image tool producing one typeface hand at different weights, fragment-only prompt omitting real logo and tagline, and no pre-scoring stylistic-range check).
- Added `visual_identity` deliverable type and `check_visual_identity()` at `--stage show` in `scripts/aid_dispatch_gate.py` with five distinct refusal codes: `VI_MISSING_RESEARCH`, `VI_FRAGMENT_ONLY`, `VI_MISSING_RANGE_CHECK`, `VI_INCOMPLETE_LOCKUP`, and `VI_UNROUTED_TOOL`.
- Updated `references/manifest-format.md`, `assets/aid-run-manifest.template.yaml`, and `evals/evals.md`.
- Added unit test suite `tests/test_visual_identity_gate.py`.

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
