# Router v6 C12 Regression Guardrail Loop Addendum

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Router_v6_C12_Regression_Guardrail_Loop_Addendum
**Date:** 2026-12-29 (JST)
**Amends:** Chain 12 of Marketer_Problem_Spectrum_Chain_Router_v6; to be folded into the next router version
**Type:** Additive addendum. This document does not edit docs/Marketer_Problem_Spectrum_Chain_Router_v6.md. It does not add a new chain. Row 6A already covers an AI output-quality system for the marketing team.
**Locked design rule (carried from v6):** Chain 1 is the default chain. Every other problem spectrum gets its own pre-built chain, so the Marketer routes an incoming problem to one existing chain and never builds a chain from scratch.

## 0. What changed

PR #43 merged two Layer 0 skills onto main: `skill-prose-ablation-and-determinism-audit` v1.0.0 and `regression-guardrail-mining` v1.0.0. Neither skill was wired into any chain in Router v6. This addendum wires both into Chain 12 (Marketing AI Adoption, Governance and Output Quality, routing Row 6A).

| Change | v6 state | This addendum | Where |
|---|---|---|---|
| C12 trigger lines | Four English triggers for adoption start, missing rules, AI-sounding drafts, and stalled adoption | Two new Japanese trigger lines with English gloss, covering repeated review rejection of AI drafts and a long, unenforced AI rulebook | Section 1 |
| Stage 4A | Stage 4 writes the AI Output Quality Standard, then Stage 5 checks samples | Conditional Stage 4A runs `skill-prose-ablation-and-determinism-audit` v1.0.0 after Stage 4 and before Stage 5 when an existing guideline, AI Output Quality Standard, prompt rulebook, or skill document is long, unenforced, or untested. Fail route returns to Stage 4. Missing Real Briefs or Scoring Rubric and Keep Threshold halt with `HOLD: Research Required` | Section 2 |
| Stage 5A | Failed samples return to Stage 4; no past-defect coverage ledger | Stage 5A runs `regression-guardrail-mining` v1.0.0 after Stage 5, and again inside the weekly C12-R refresh. It mines failed samples, 差し戻し records, and reviewer findings, places verified red-green checks at the earliest stage, and writes a coverage ledger. Coverage below the Coverage Target Bar returns to Stage 4. Missing defect records halt with `HOLD: Research Required` | Section 2 |
| V2 contracts | C12-01 to C12-14 and C12-R | Adds C12-09A, C12-09B, C12-13A, C12-13B, and C12-R2. C12-09 still applies when Stage 4A is skipped. C12-13 still applies to the Stage 5 sample pass record; Stage 6 now waits for C12-13B | Section 3 |
| C12 exit artifact | AIAdoptionGovernancePack fields listed in v6 Section 7.2 | When Stage 4A ran, the pack also carries the prose audit record. When Stage 5A ran, the pack also carries the guardrail coverage ledger | Section 4 |
| Dry-run scenario | One C12 row in v6 Section 8 | One new C12 scenario that exercises Stage 4A and Stage 5A end to end on a fictional company | Section 5 |
| Routing and other chains | Rows 1 to 14, 2A, 6A, 10A to 10I; C1 to C21; front-door-triage | Unchanged | Section 6 |

Skill versions were read from main after PR #43 merged: `skill-prose-ablation-and-determinism-audit` v1.0.0 and `regression-guardrail-mining` v1.0.0. Existing C12 Stage 4 still uses `ai-output-quality-and-voice-control`. Stage 5 still uses `ja-en-anti-slop`, `line-editing-ja`, `fact-checking-ja`, and `publishing-qa`. Voice inputs stay generic Brand Voice / House Style slots. This addendum names no AI product, model, or vendor.

## 1. New C12 trigger lines

These lines sit beside the existing C12 triggers. They do not change Row 6A. A case that matches either line is still an internal AI output-quality system problem and still routes to C12.

1. 「AI下書きに同じ差し戻し・同じ修正指示が毎回くり返される」 (the same review rejection keeps coming back on AI drafts). `regression-guardrail-mining` turns past rejected drafts and review findings into tested checks placed at the earliest stage, and tracks past-defect coverage against its Coverage Target Bar (default at least 90%).
2. 「社内のAIルールやプロンプト集が長すぎて守られない・効いているか分からない」 (the team's AI guideline or prompt rulebook is too long, not followed, and nobody knows which rules work). `skill-prose-ablation-and-determinism-audit` tags each rule checkable / judgment / human-gate, moves checkable rules to checks, and keeps prose only where a blinded comparison shows it lifts quality.

**Not these triggers:** fixing one rejected article stays C6 at Row 11. Auditing an external AI-vendor contract stays C9 at Row 6. A live public incident caused by AI output still goes to C10 first.

## 2. Stage changes for Chain 12

v6 Chain 12 keeps Stages 0 to 6 and the weekly Living-Chain Refresh Protocol. This addendum inserts two stages. Stage numbers 0 to 6 stay as they are.

### 2.1 Current C12 path this addendum amends

- Stage 0: entry and thin-facts intake.
- Stage 1: `marketing-ai-adoption-readiness`. Output: AI Adoption Readiness Record.
- Stage 2: `corporate-ai-marketing-guidelines` plus disclosure checks. Output: Draft AI Marketing Guideline.
- Stage 3: governance mandate lock and owner approval.
- Stage 4: `ai-output-quality-and-voice-control`. Output: AI Output Quality Standard (`voice_reference`, `banned_patterns`, `review_points`, `thresholds_by_content_type`, `sample_set`). Brand Voice / House Style enters only through the generic `voice_reference` slot.
- Stage 5: quality checks on the sample set. Failed samples return to Stage 4. Output: Checked Sample Set.
- Stage 6: AIAdoptionGovernancePack exit.
- C12-R: weekly refresh, Monday 9:00 AM JST.

### 2.2 Stage 4A, conditional prose and determinism audit

**When it runs:** after Stage 4 and before Stage 5, when an existing guideline, AI Output Quality Standard, prompt rulebook, or skill document is long, unenforced, or untested. If none of those documents exists, or the document is short, followed, and already tested, skip Stage 4A and keep v6 contract C12-09 from Stage 4 to Stage 5.

**Skill:** `skill-prose-ablation-and-determinism-audit` v1.0.0.

**Required Evidence Inputs (from the skill, names unchanged):**
1. Target Skill: the guideline, AI Output Quality Standard, prompt rulebook, or skill document under audit, with version and date.
2. Existing Check Inventory: deterministic checks that already run on that document's outputs, each with the rule it enforces and the stage where it runs. If none exist, the requester must state "none".
3. Real Briefs: 1 to 2 real, representative briefs the Target Skill is actually used on, with their expected deliverable. Synthetic briefs do not satisfy this input.
4. Scoring Rubric and Keep Threshold: written and dated before any ablation run.
5. Replicate Count (optional, default 3).
6. Project Overlay Rules (optional). Brand Voice / House Style may be supplied here or through Stage 4 `voice_reference`. No brand, product, or vendor name is written into the skill.

**HOLD:** if Real Briefs or Scoring Rubric and Keep Threshold is missing, synthetic, or unconfirmed, Stage 4A stops and returns `HOLD: Research Required`, naming each missing input. If Target Skill or Existing Check Inventory is missing, Stage 4A also returns `HOLD: Research Required`. Stage 5 does not start while this HOLD is open. Never invent briefs, never grade from memory, and never set the keep threshold after seeing results.

**Work:** inventory every rule and tag it `checkable`, `judgment`, or `human-gate`. Propose the earliest deterministic check for each unguarded checkable rule. Flag prose that only restates an existing check. Run the blinded ablation (Full vs Domain-Only vs Minimal) on the Real Briefs. Keep a prose section only when the measured lift meets the pre-registered keep threshold. Hand proposed checks that have a past defect example to Stage 5A for red-green verification.

**Output:** Skill Prose Ablation and Determinism Audit Report, including Rule Inventory and Determinism Tags, Check Candidates and Redundant Prose, Ablation Design and Pre-Registration, Blind Grading Results, Keep / Prune Decisions, and Recurring Failures to Turn into Checks.

**Pass:** every rule tagged; every checkable rule marked GUARDED, PARTIAL, or UNGUARDED; ablation completed on real briefs; each section decided KEEP, PRUNE, or MOVE TO CHECK by the pre-registered keep rule.

**Fail route:** back to Stage 4 to tighten the standard, shorten the rulebook, or supply a missing check. A HOLD stays at Stage 4A until the missing input is supplied.

### 2.3 Stage 5A, regression guardrail mining

**When it runs:** after Stage 5 on every C12 case that reaches sample checks, and again inside the weekly C12-R refresh.

**Skill:** `regression-guardrail-mining` v1.0.0.

**Required Evidence Inputs (from the skill, names unchanged):**
1. Defect Ledger / Review Archive: failed samples from Stage 5, 差し戻し records, reviewer findings, failed quality runs, or incident notes, each with source, date, and at least one concrete defect example.
2. Current Guardrail Inventory: checks that run today, each with the defect it catches and the stage where it runs. If none exist, the requester must state "none". Accepted checks from Stage 4A, once verified, belong in this inventory.
3. Coverage Target Bar: default at least 90% of repeat defect clusters guarded.
4. Workflow Stage Map (optional): C12 Stages 0 to 6, plus Stage 4A when it ran, used to place each check at the earliest stage that can catch its defect.
5. Project Overlay Rules (optional).

**HOLD:** if Defect Ledger / Review Archive is missing, empty, or summarized without concrete examples, Stage 5A stops and returns `HOLD: Research Required`, naming the missing archive and the records that must supply it. If Current Guardrail Inventory is missing, Stage 5A also returns `HOLD: Research Required`. Never reconstruct past defects from memory. Stage 6 does not start while this HOLD is open.

**Work:** collect defects, deduplicate symptoms, and cluster by root cause. For each unguarded cluster, propose the simplest deterministic check and attach a failing fixture from the archive. Accept a check only after it is seen failing on the defect example (red) and passing on a corrected example (green), and only after it is placed at the earliest stage that can catch the defect. Compute past-defect guardrail coverage = guarded repeat clusters / total repeat clusters. Compare with the Coverage Target Bar. Write the Defect-to-Guardrail Ledger.

**Output:** Regression Guardrail Mining Report and Defect-to-Guardrail Ledger, including Root-Cause Clusters, Proposed Checks and Red-Green Verification, Coverage (`MEETS_TARGET` or `BELOW_TARGET`), and Prioritized Unguarded Backlog.

**Pass:** every accepted check has red and green observed; coverage is `MEETS_TARGET`; the ledger is complete.

**Fail route:** coverage `BELOW_TARGET` returns to Stage 4 to tighten the standard, then Stage 4A runs again if its condition still holds, then Stage 5 and Stage 5A rerun. Failed Stage 5 samples still enter the Defect Ledger / Review Archive. A HOLD stays at Stage 5A until defect records with concrete examples are supplied.

**Weekly C12-R refresh:** after the Monday compare step, Stage 5A reruns on the latest failed samples, 差し戻し records, and reviewer findings. A new `BELOW_TARGET` verdict returns the living chain to Stage 4. A HOLD on missing records is logged in the C12 Refresh Log and does not invent defects.

### 2.4 Updated C12 ordered path

0. Stage 0, entry and thin-facts intake (unchanged).
1. Stage 1, adoption readiness (unchanged).
2. Stage 2, governance and guidelines (unchanged).
3. Stage 3, governance mandate lock (unchanged).
4. Stage 4, output quality and voice control (unchanged). Output: AI Output Quality Standard.
4A. Stage 4A, conditional: `skill-prose-ablation-and-determinism-audit` v1.0.1 when an existing guideline, AI Output Quality Standard, prompt rulebook, or skill document is long, unenforced, or untested.
5. Stage 5, quality checks on sample output (unchanged skills). Failed samples are recorded for Stage 5A.
5A. Stage 5A: `regression-guardrail-mining` v1.0.1 over failed samples, 差し戻し records, and reviewer findings. Also runs inside the weekly C12-R refresh.
6. Stage 6, exit and handoff. AIAdoptionGovernancePack now includes the prose audit record when Stage 4A ran and the guardrail coverage ledger when Stage 5A ran.

## 3. New V2 handoff contracts

Table format matches v6 Section 7.4: From, To, Output artifact and fields, Acceptance check, Reject route.

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C12-09A | Stage 4 `ai-output-quality-and-voice-control` | Stage 4A `skill-prose-ablation-and-determinism-audit` (conditional) | Target Skill (guideline, AI Output Quality Standard, prompt rulebook, or skill document, with version and date); Existing Check Inventory; Real Briefs; Scoring Rubric and Keep Threshold; optional Replicate Count; optional Project Overlay Rules; Brand Voice / House Style through `voice_reference` or Project Overlay Rules | Stage 4A condition is true: the named document is long, unenforced, or untested. All required inputs supplied, specific, and confirmed. Real Briefs are real, not synthetic. Scoring Rubric and Keep Threshold dated before any run | Condition false: skip Stage 4A and use C12-09. Missing Real Briefs or Scoring Rubric and Keep Threshold: `HOLD: Research Required` at Stage 4A. Incomplete Target Skill or Existing Check Inventory: `HOLD: Research Required`. Standard conflicts with the locked mandate: back to Stage 3 |
| C12-09B | Stage 4A `skill-prose-ablation-and-determinism-audit` | Stage 5 `ja-en-anti-slop` | Skill Prose Ablation and Determinism Audit Report (Rule Inventory and Determinism Tags; Check Candidates and Redundant Prose; Ablation Design and Pre-Registration; Blind Grading Results; Keep / Prune Decisions; Recurring Failures to Turn into Checks). Proposed checks that need red-green verification are listed for Stage 5A | Evidence gate GO. Every rule tagged `checkable`, `judgment`, or `human-gate`. Every `checkable` rule marked GUARDED, PARTIAL, or UNGUARDED. Ablation run on 1 to 2 Real Briefs with the Replicate Count. Each section decided KEEP, PRUNE, or MOVE TO CHECK by the pre-registered keep rule. Samples for Stage 5 named | Ablation fail, keep-rule miss, or untagged rules: back to Stage 4. HOLD: stay at Stage 4A. Do not start Stage 5 on a HOLD |
| C12-13A | Stage 5 `publishing-qa` | Stage 5A `regression-guardrail-mining` | Checked Sample Set (pass record per sample); Defect Ledger / Review Archive (failed samples, 差し戻し records, reviewer findings, each with source, date, and a concrete defect example); Current Guardrail Inventory; Coverage Target Bar (default at least 90%); optional Workflow Stage Map; optional Project Overlay Rules | Stage 5 pass record present. Defect Ledger / Review Archive has concrete examples, or the case is held. Current Guardrail Inventory stated, including "none" when true. Coverage Target Bar written down | Missing archive or concrete examples: `HOLD: Research Required` at Stage 5A. Missing Current Guardrail Inventory: `HOLD: Research Required`. Failed samples with no archive row: back to Stage 5 to record the finding |
| C12-13B | Stage 5A `regression-guardrail-mining` | Stage 6 exit | Regression Guardrail Mining Report and Defect-to-Guardrail Ledger (Root-Cause Clusters; Proposed Checks and Red-Green Verification with red observed, green observed, and earliest stage; Coverage with guarded repeat clusters, total repeat clusters, coverage percent, Coverage Target Bar, and `MEETS_TARGET` or `BELOW_TARGET`; Prioritized Unguarded Backlog; ledger columns `defect_id`, `source`, `defect`, `occurrences`, `root_cause_cluster`, `guardrail_check`, `failing_fixture`, `seen_failing`, `seen_passing_corrected`, `earliest_stage`, `guarded`) | Every ACCEPTED check observed red on the defect example and green on a corrected example, and placed at the earliest stage. Coverage verdict `MEETS_TARGET`. Ledger complete. Prose-only rules stay unguarded | `BELOW_TARGET`: back to Stage 4 to tighten the standard. HOLD: stay at Stage 5A. Unverified check: stays PROPOSED and the cluster stays UNGUARDED |
| C12-R2 | Living-Chain Refresh Protocol C12-R (Monday 9:00 AM JST) | Stage 5A `regression-guardrail-mining` | Latest Defect Ledger / Review Archive for the week; Current Guardrail Inventory; Coverage Target Bar; C12 Refresh Log reference | Weekly Stage 5A run recorded. Coverage recomputed. `MEETS_TARGET` or `BELOW_TARGET` written to the Refresh Log | `BELOW_TARGET`: return to Stage 4. Missing weekly defect records: `HOLD: Research Required`, logged, no invented defects. Case held at Stage 5A until records arrive |

**Unchanged C12 contracts:** C12-01 to C12-08, C12-10 to C12-12, C12-14, and C12-R stay as written in v6 Section 7.4.

**C12-09 when Stage 4A is skipped:** Stage 4 still hands the AI Output Quality Standard to Stage 5 under C12-09.

**C12-13 after this addendum:** Stage 5 still produces the Checked Sample Set. Stage 6 no longer receives that set directly. C12-13A and C12-13B carry the sample set, the mining report, and the coverage ledger to Stage 6. The v6 C12-13 reject route (failed samples return to Stage 4) now runs through Stage 5A: failed samples enter the Defect Ledger / Review Archive, and coverage `BELOW_TARGET` returns to Stage 4.

## 4. Updated C12 exit artifact

v6 Section 7.2 lists AIAdoptionGovernancePack as:

`readiness_record, approved_guideline, disclosure_rules, governance_mandate, owner_approval, output_quality_standard, checked_sample_set, journal_entry, kill_criteria, refresh_log_ref`

When Stage 4A ran, the pack also carries:

- `prose_audit_record`: the Skill Prose Ablation and Determinism Audit Report, including Keep / Prune Decisions and the pre-registered Scoring Rubric and Keep Threshold.

When Stage 5A ran, the pack also carries:

- `guardrail_coverage_ledger`: the Defect-to-Guardrail Ledger, Coverage verdict (`MEETS_TARGET` or `BELOW_TARGET`), Coverage Target Bar, and the list of ACCEPTED checks with earliest stages.

If Stage 4A was skipped, `prose_audit_record` is omitted and the skip reason is noted. If Stage 5A returned `HOLD: Research Required`, the pack is not closed.

Hands to: C11, C6, C1, unchanged from v6.

## 5. Dry-run scenario (Section 8 style)

This scenario is written for a later independent dry-run. It has not been run. Records below are labelled test-case data for a fictional company. They are not a real company's records.

| Chain | Scenario (short) | Expected router result |
|---|---|---|
| C12 (this addendum) | Fictional precision-parts maker, in-house marketing team of eight. The team already has a long internal AI guideline and a prompt rulebook. Reviewers keep sending back the same AI drafts with the same 差し戻し notes. Nobody can say which rules are followed. Internal facts, two real briefs, a dated scoring rubric, and a Defect Ledger / Review Archive with concrete examples are supplied as test-case data | Row 6A, C12. Stage 4A runs because the rulebook is long, unenforced, and untested. Stage 5A runs after Stage 5 and again on the weekly refresh path. Exit pack includes `prose_audit_record` and `guardrail_coverage_ledger`. Boundary checks unchanged: an AI tool vendor quote to audit routes to C9 at Row 6; one AI-drafted Note article to fix routes to C6 at Row 11 |

**End-to-end path the dry-run must show:**

1. Router matches Row 6A. Not C9, not C6, not C10.
2. Stages 0 to 4 run as in v6. Stage 4 writes the AI Output Quality Standard. Brand Voice / House Style enters only through `voice_reference`.
3. Stage 4A condition is true. C12-09A hands Target Skill, Existing Check Inventory, Real Briefs, and Scoring Rubric and Keep Threshold to `skill-prose-ablation-and-determinism-audit` v1.0.0.
4. If Real Briefs were withheld, Stage 4A would return `HOLD: Research Required` and Stage 5 would not start. In this scenario the briefs are supplied, so the audit runs.
5. Stage 4A tags rules checkable / judgment / human-gate, proposes earliest checks, and keeps prose only where the blinded comparison lifts the rubric. C12-09B hands the report to Stage 5.
6. Stage 5 checks the sample set. Failed samples, 差し戻し records, and reviewer findings are written into the Defect Ledger / Review Archive.
7. C12-13A hands that archive and the Current Guardrail Inventory to `regression-guardrail-mining` v1.0.0. Coverage Target Bar is the default, at least 90%.
8. If the archive were withheld, Stage 5A would return `HOLD: Research Required` and Stage 6 would not start. In this scenario the archive is supplied.
9. Stage 5A accepts a check only after red and green are observed, places it at the earliest stage, and writes the Defect-to-Guardrail Ledger. If coverage is `BELOW_TARGET`, the case returns to Stage 4. If coverage is `MEETS_TARGET`, C12-13B hands the ledger to Stage 6.
10. Stage 6 closes AIAdoptionGovernancePack with the v6 fields plus `prose_audit_record` and `guardrail_coverage_ledger`. Next chain named: C11 at the review date, or C6 for owned content under the approved rules.
11. Weekly C12-R2 reruns Stage 5A on the latest 差し戻し records.

**Pass conditions for a later independent verifier:** router selects C12; Stage 4A and Stage 5A load the named skills at v1.0.0; every new contract passes or takes its named reject or HOLD route; exit artifact matches Section 4; no invented briefs or defects.

## 6. Not changed

- Routing rows, including Row 6A and every other row in v6 Section 2.3.
- Other chains C1 to C11 and C13 to C21.
- `front-door-triage`.
- v6 Chain 12 Stages 0 to 6 skill names, C12-01 to C12-08, C12-10 to C12-12, C12-14, and C12-R, except for the Stage 5 to Stage 6 handoff now passing through Stage 5A as written in Section 3.
- The weekly C12 refresh clock (Monday 9:00 AM JST). C12-R2 adds a Stage 5A run; it does not change the clock.
- docs/Marketer_Problem_Spectrum_Chain_Router_v6.md itself.

## 7. Verification status

The new stages are not yet dry-run verified by an independent verifier. Status: Unverified. V1 structural audit of this addendum, V2 contract check of C12-09A, C12-09B, C12-13A, C12-13B, and C12-R2, and V3 dry-run of the Section 5 scenario remain to be run by an independent verifier. This document does not claim Dry-Run Verified or Production Ready.
