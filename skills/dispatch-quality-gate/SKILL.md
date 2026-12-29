---
name: dispatch-quality-gate
version: "1.0.0"
description: "Layer 0 mechanical gate that checks a run manifest before work is delegated and again before a result is shown or published. Use when handing a brief to a worker or before showing or releasing a deliverable. Runs scripts/aid_dispatch_gate.py, which refuses when a required step has no record: foundation order, locked STAC objective and criteria, research, current skill versions, reuse freshness, non-maker review, live-surface evidence for visuals, or the score ledger row."
---

# Dispatch Quality Gate

## Header

- Skill slug: dispatch-quality-gate | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (brand-agnostic, domain-agnostic, tool-agnostic and model-agnostic)
- Scope: every delegation brief before it is sent, and every deliverable before it is shown to its owner or published.
- Companion skills: `foundation-order-gate`, `stac-objective-setting`, `research-skills-before-iterating-output`, `reuse-freshness-gate`, `output-score-ledger`, `delegation-contract-enforcer`, `publishing-qa`.

## Objective

A reader receives work that rests on the decisions made before it, pursues a stated objective, reflects current best practice, was checked by someone other than its maker, and looks right on the page where the reader will actually see it. Each of those conditions depends on a step that is easy to skip when a brief is written from memory. A skipped step is invisible in the finished file, so the reader meets the consequence instead: a message that does not match the strategy, a score judged against criteria chosen after the draft existed, a design that is cut off on the real page.

This gate moves the check out of memory. Every brief and every deliverable carries one run manifest, `aid-run-manifest.yaml`, and a script reads it. If a required step has no record, the script refuses and lists what is missing in plain language. The work does not start, and the result is not shown, until the record is complete.

## Why each field protects the reader

| Field | What it protects |
|---|---|
| Deliverable type and public-facing flag | Decides which checks apply, so a visual is not released with the checks meant for a text brief. |
| Foundation-order-gate result, with the four lock files and their lock status | The reader meets one consistent brand. If Strategy, the Canonical Quadrant, the Brand Holotype Model or the Perception Flow Model is not locked, the maker would guess the audience or the intended perception change, and the guess reaches the reader. |
| STAC objective file, locked before any draft | The objective is the standard the work is judged by. If it is written or changed after the draft exists, the standard bends to fit the draft, and the reader gets work judged by convenience. |
| Scoring criteria | Criteria derived from the objective and locked with it make every score traceable to what the reader should experience. |
| Research step (research-skills-before-iterating-output) | Readers compare the work with the best examples they know. Research before making, and before each new round, keeps quality from stalling at the maker's habits. |
| Skills loaded, with versions on main | The reader benefits from every earlier lesson only if the current version of each skill was used. An old copy quietly drops later fixes. |
| Reuse-freshness check | Old decisions, templates and approved text can be out of date after an upstream change. Reusing them unchecked carries the old message to the reader. |
| Non-maker reviewer and verdict | The maker sees what they intended. A different reviewer sees what the reader sees. |
| Live-surface verification for visuals and profile items | Platforms crop, scale and overlay images. A design checked only at upload size, or on a mock, can be cut off or unreadable where the reader sees it. Screenshots of the real page at desktop and mobile widths, with the measured visible area, show the reader's view. |
| Score ledger row | Recording every score makes repeated shortfalls visible, so the skill behind them gets improved instead of the same flaw returning. |

## Inputs

| Input | Required | Notes |
|---|---|---|
| Run manifest `aid-run-manifest.yaml` | Yes | One per brief or deliverable. Template: [assets/aid-run-manifest.template.yaml](assets/aid-run-manifest.template.yaml). Format: [references/manifest-format.md](references/manifest-format.md). |
| Stage | Yes | `dispatch` before work starts; `show` before the result is shown to the owner or published. |
| Access to skill versions on main | Yes for version checks | Public repository read over the network; private repository from a local clone. If neither is available, the version check is skipped with a warning. |
| Project Overlay Rules | Optional | Project paths, such as the ledger location, supplied by the project. Never written into this skill. |

## Procedure

1. **Before dispatch.** The delegator fills the manifest for the brief: deliverable type and public-facing flag, foundation result with the four lock files, STAC objective and scoring criteria with lock times, research plan, skills to load with versions, reuse-freshness result. Run:
   `python3 scripts/aid_dispatch_gate.py <folder>/aid-run-manifest.yaml --stage dispatch`
   Send the brief only on exit code 0.
2. **During the work.** The worker keeps the same manifest beside the output and fills in drafts with their creation times, the completed research record, and the review.
3. **Before showing or publishing.** Run:
   `python3 scripts/aid_dispatch_gate.py <folder>/aid-run-manifest.yaml --stage show`
   Show or publish only on exit code 0.
4. **On failure.** Do not edit the manifest to make it pass. Do the missing step. If the output itself failed, follow `delete-and-rebuild-rule`: fix the upstream cause, discard the failed output, and rebuild from scratch with a new manifest.

## Output

- Exit code 0: `PASS`, with any warnings (for example a version that could not be checked).
- Exit code 1: `FAIL` and a numbered plain-language list of what is missing or wrong.
- Exit code 2: the manifest is missing or unreadable.

## Rules the script enforces

- A foundation layer counts as locked only when its record says LOCKED. PARTIAL LOCK, HOLD, DRAFT or a missing status fails.
- The STAC lock time must be provably earlier than every draft. A date without a time on the same day as a draft cannot prove order and fails.
- A skill version that differs from main fails. A skill that is not on main fails.
- N/A is accepted only with a reason code allowed for that field and deliverable type. For example, live-surface verification can be N/A for an article or a text post (`not_a_visual_or_profile_item`), but not for a profile banner.
- At `show`, the reviewer must be named, must differ from the maker, and must give a PASS verdict, whenever the deliverable is public-facing or shown to the owner.
- Live-surface evidence must come from the real platform page (`evidence_source: live_platform_page`). Mocks, crops and previews made from the upload file fail.
- The ledger row reference must appear in the ledger file.

## Failure behaviour

- Manifest missing: treat as FAIL. A brief or deliverable without a manifest has no proof that the steps ran.
- Foundation not locked: HOLD. Send the work back to the stage that locks the missing layer.
- Version cannot be checked: warning, not a pass of that check. Recheck when access returns.

## Files

- [scripts/aid_dispatch_gate.py](scripts/aid_dispatch_gate.py): the gate.
- [assets/aid-run-manifest.template.yaml](assets/aid-run-manifest.template.yaml): blank manifest.
- [references/manifest-format.md](references/manifest-format.md): every field, both stages, and the allowed N/A reasons.
- [tests/](tests/): unit tests and pass and fail fixtures, including a reproduction of a profile banner run that skipped steps.
- [evals/evals.md](evals/evals.md): behaviour checks.
- [CHANGELOG.md](CHANGELOG.md): version history.
