---
name: dispatch-quality-gate
version: "2.5.9"
description: "Layer 0 unified mechanical gate checking aid-run-manifest.yaml before delegation (--stage dispatch) and before showing or publishing (--stage show). Unifies one-off visual receipts and visual design checks, generates briefs with embedded SKILL.md texts and PASS receipt (aid_brief_build.py), and writes session re-anchors (aid_reanchor.py)."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

For creative work, run [the combined entry](../../scripts/creative_dispatch.py) for dispatch and show, including rework, with the private board record and image folder. A prior manifest check alone cannot clear the new creative decision. The team chooses references using the shared [creative rules](../../docs/creative-decisions.md). The client chooses among complete alternatives after seeing the work. The reference board records the research and never grants release authority.

# Dispatch Quality Gate

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Header

- Skill slug: dispatch-quality-gate | Skill version: v2.5.9 (2026-12-29) | Layer: Layer 0 universal meta-process (brand-agnostic, domain-agnostic, tool-agnostic and model-agnostic)
- Scope: every delegation brief before it is sent, and every deliverable (including one-off visuals) before it is shown to its owner or published.
- Companion skills: `foundation-order-gate`, `stac-objective-setting`, `research-skills-before-iterating-output`, `reuse-freshness-gate`, `output-score-ledger`, `delegation-contract-enforcer`, `pre-flight-skill-discovery`, `generated-asset-acceptance-check`, `visual-identity-option-generation`, `brand-visual-lock-and-series-consistency`, `carousel-and-diagram-sequence-brief`, `publishing-qa`, `output-type-onboarding`.

## Objective

Written rules decay over long sessions. This gate moves quality enforcement out of memory and into one mechanical entry point (`aid_dispatch_gate.py`) reading one run manifest (`aid-run-manifest.yaml`). Delegation briefs are never written from memory: `aid_brief_build.py` runs the dispatch gate, embeds the full current `SKILL.md` texts with verified SHA-256 digests, and attaches a `DISPATCH_GATE_RECEIPT: PASS` block that receivers require. At the start of each session and after context summaries, `aid_reanchor.py` refreshes the short standing-rules and open-manifests anchor.

## Unified Entry Point and Scripts

| Script | Purpose |
|---|---|
| `scripts/aid_dispatch_gate.py` | Single entry point for `--stage dispatch`, `--stage show`, standalone one-off visual receipts (`--receipt`), visual design gate plug-in (`visual_design` section / `--visual-gate-script`), append-only failure logging (`--failure-log`), and failure summaries (`--summarize-failures`). |
| `scripts/aid_brief_build.py` | Runs `--stage dispatch` first (refusing on FAIL), fetches full current `SKILL.md` texts from main, checks SHA-256 digests, and outputs a delegation brief with an attached `DISPATCH_GATE_RECEIPT: PASS` and the exact show-stage gate command. |
| `scripts/aid_reanchor.py` | Scans open `aid-run-manifest.yaml` files and writes a concise `REANCHOR.md` (standing rules + open manifests table) to re-read at session start and after summaries. |

## Required Skills by Deliverable Type

| Deliverable type | Required skills in `skills_loaded` |
|---|---|
| All reader-facing / creative | `foundation-order-gate`, `stac-objective-setting` |
| `brief` | `pre-flight-skill-discovery`, `delegation-contract-enforcer` |
| Creative (`article`, `social_post`, `profile_text`, `visual`, `profile_visual`, `carousel`) | `research-skills-before-iterating-output` |
| Visuals (`visual`, `profile_visual`, `visual_identity`, `carousel`) | `generated-asset-acceptance-check`, `brand-visual-lock-and-series-consistency` (plus `visual-identity-option-generation` for `visual_identity`) |
| Carousels (`carousel`) | `carousel-and-diagram-sequence-brief` |


An output in another form (printed, physical, spoken, filmed, live or built into a product) runs under the listed type whose checks fit what the audience meets, with its real form named in `output_type.name`. Record how it was checked in the place and form where the audience meets it. If the script cannot take that evidence, report the check as open; do not mark it passed.

## Hard Checks (No Soft Warnings for Core Violations)

1. **Foundation order**: all four lock files (`strategy`, `canonical_quadrant`, `brand_holotype`, `perception_flow`) must exist and read `LOCKED` on disk. `GO_INFERRED` is forbidden when `perception_flow` is not `LOCKED`.
2. **Objective cascade and lead-with-objective (v2.1.0)**: every chain stage (`Strategy`, `Canonical Quadrant`, `Brand Holotype Model`, `Perception Flow Model`, `brief`, `output`) declares a STAC objective block with `objective_id`, `parent_objective_ref`, and `serves_parent`; briefs and fix records open with the objective they serve, the observable test, and (for fixes) the missed objective and stage, with mechanical rules permitted only as labelled backstops. Full schema and refusal codes: [references/objective-cascade.md](references/objective-cascade.md).
3. **STAC before draft**: `stac_objective.locked_at` and `scoring_criteria.locked_at` must be strictly earlier than every draft's `created_at` (or file mtime). A lock time later than or equal to a draft is a hard **FAIL**.
3. **Research before show**: a missing research record is a hard **FAIL** (holds the output).
4. **Skill version and SHA-256**: every listed skill must match main's version and (in manifest v2.0 or with `--require-sha256`) its `SKILL.md` SHA-256 digest. A manifest with `frozen_main_sha` must match each skill's full hash at that saved commit; a mismatch fails. If live main later changes only the file and keeps the same version, the gate warns and lists the change. A newer live version fails, because the work must be re-run under the new version. Without a saved commit, the gate compares directly with live main. The gate locates the private skill library automatically. Private skills that cannot be verified fail at show, and frozen private pins must be Git commit IDs. See `references/HOWTO.md`.
5. **Non-maker reviewer + review file**: at `show`, the reviewer must differ from the maker, record `PASS`, and attach a non-empty `reviewer.review_file` on disk.
6. **Live-surface verification**: visuals and profile items require real `live_platform_page` desktop and mobile screenshots with measured visible areas and `content_inside_visible_area: true`.
7. **Visual design plug-in & one-off receipt**: validates `visual_design` (template, tokens, token lint, exemplar comparison, optional `--visual-gate-script` hook) and `one_off_visual_receipt` when present.
8. **Append-only failure log**: pass `--failure-log <path>` to log every missed step and `--summarize-failures <path>` to surface repeated misses and the skill to fix.

9. **Owner-question filter**: group important strategic decisions with a recommendation and reason. Invite one choice among the finished alternatives for a stage with `finished_creative`. Resolve tactical questions within the team using evidence, target-reader testing against the locked STAC criteria and a non-maker check. If unable to obtain an answer, carry the recommendation forward as unapproved draft work. Record legal and rights constraints. Before spending, sending, publishing or any irreversible action obtain separate explicit approval for its exact scope. A choice never authorizes the action. Check a standalone comparison with `--owner-packet` and the actual creative record and images as described in [manifest format](references/manifest-format.md).
10. **Output-type library**: every creative deliverable names `output_type` with a project registry. No registered template or no approved exemplar is a hard **FAIL** until `output-type-onboarding` is complete. Dispatch may send the first piece only after research, live measurement, template registration, and the STAC lock are recorded. With `output_type.first_piece: true`, that first piece may be shown after a passing reader test and non-maker review, and is registered as the exemplar on approval. Refuse this exception once an approved exemplar exists.

11. **Marketing brief (v2.2.0)**: objective: the maker starts from a written brief that states the audience change the work must cause and how it will be judged, so the work aims at the right outcome and reviewers judge it against the brief. For reader-facing creative deliverables and for `deliverable.type: brief`, the manifest must name `marketing_brief.path`. The gate runs `marketing-brief`'s checker (` scripts/check_marketing_brief.py `, also bundled beside the gate script for installed copies) on that file. A missing brief fails with `MARKETING_BRIEF_MISSING`; a brief that lacks a required decision fails with `MARKETING_BRIEF_INCOMPLETE` and each problem named. The checker uses the earliest draft time to confirm the success criteria were locked and the brief accepted before drafting. `marketing_brief.require_cascade: true` also requires the objective cascade section, which project overlays use. `internal_research` and `skill_change` may set `marketing_brief: {na: true, na_reason: not_reader_facing}`. Objective: foundation sheets are completed before the brief is written. An internal, non-creative deliverable that declares `deliverable.foundation_sheet` as `perception-flow` or `brand-holotype`, with `public_facing: false`, needs no marketing brief. Reader-facing pieces still require one.
12. **Visual-identity option-generation show packet (v2.3.0)**: at `--stage show`, any `visual_identity` deliverable or manifest declaring `visual_identity` is refused if it lacks a dated reference research record (`VI_MISSING_RESEARCH`), a full-brief record with real assets and `fragment_only: false` (`VI_FRAGMENT_ONLY`), a pre-scoring stylistic-range check across distinct visual axes (`VI_MISSING_RANGE_CHECK`), complete-lockup evidence (`VI_INCOMPLETE_LOCKUP`), or routed-tool verification matching the project's image routing config (`VI_UNROUTED_TOOL`). The gate reads the routed tool from the JSON config at `visual_identity.routing.routing_config_path`; see [references/manifest-format.md](references/manifest-format.md). Single-design mode (v2.5.3): Objective: when the owner has decided on one design, the show packet proves that decision with a dated owner record, shows exactly one design, and renders exact type by code, while the full-brief and complete-lockup checks still hold. `visual_identity.mode: single_design` requires a dated `owner_record`, exactly one design, and `routing.image_class: exact_type` rendered by code; it waives the stylistic-range check only and refuses a failed requirement with `VI_SINGLE_DESIGN_INVALID`.

13. **Perception Flow Model show packet (v2.4.0)**: objective: no Perception Flow Model lock reaches the owner without a recorded real-reader reaction read by a non-maker. At `--stage show`, a manifest with `perception_flow_packet` is checked by the perception-flow checker, imported directly. The gate refuses a missing or invalid real-reader read with `PF_MISSING_REAL_READER_READ`, a missing blind reaction pretest with `PF_MISSING_BLIND_PRETEST`, a failed one with `PF_FAILED_BLIND_PRETEST`, a selected or locked control item with `PF_CONTROL_SELECTED`, and any other checker failure with `PF_CHECK_FAILED`. See [references/manifest-format.md](references/manifest-format.md). Objective: the show gate applies the same proportionate reader checks as perception-flow. It accepts a recorded one-point panel override and a declared `ai_proxy_fresh_context` reader for internal work. A proxy on Tier A public work is refused with `AI_PROXY_TIER_A_REFUSED`; a refused override is reported as `PANEL_OVERRIDE_REFUSED`.

14. **Skills used, SEO lock and title gate (v2.5.8)**: objective: a content brief records which skills shaped it, and Japanese Note articles do not skip the SEO and title gates. At both `--stage dispatch` and `--stage show`, an article, Note, slide, post, carousel or brief must carry `SKILLS_USED`, a non-empty list of `{slug, version, step}`, or the gate refuses `SKILLS_USED_MISSING`. A Japanese Note article (`deliverable.platform: note`, `deliverable.language: ja`, or the existing `live_surface` platform) needs `seo_lock`, or `"not supplied: <reason>"`, else `SEO_LOCK_MISSING`; and a passing `title_gate` for `japanese-note-channel` Field 2, else `TITLE_GATE_MISSING`. Content is also recognized by Japanese output-type names. Content needs a declared platform (`CONTENT_PLATFORM_MISSING`); only a recognized non-Japanese language code skips the Japanese Note checks, and an unknown language is refused (`CONTENT_LANGUAGE_UNKNOWN`). See [references/manifest-format.md](references/manifest-format.md).

## Failure Handling

Never edit a manifest to fake a PASS. Complete the missing step, and if a finished deliverable failed QA, fix the upstream skill first and rebuild from scratch (`delete-and-rebuild-rule`).

## Drafting continues under a hold

A HOLD or refusal from this check holds release, publication, spend and the final verdict. Concepts, roughs, rewrites and retests continue, as set out in [which rule wins](../../docs/creative-decisions.md#agency-decisions-take-precedence). Never issue a false lock to get past it.
