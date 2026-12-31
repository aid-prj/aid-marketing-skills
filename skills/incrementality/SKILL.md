---
name: incrementality
legacy_id: incrementality
version: "0.1.10"
description: "Measure what an activity really added compared with doing nothing, with its cost per extra result. Use when reports show many sales from ads but some would have come anyway."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Incrementality

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
FW ID: incrementality | Framework: Incrementality | Author credit: Gordon, Zettelmeyer, Bhargava and Chapsky (primary) and Johnson, Lewis and Nubbemeyer plus cross-checked practitioner guides (marked secondary), in the exact credit line at F3 | Skill version: v0.1.10 | Master: incrementality Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Incrementality measurement at F3. The plain block at F8 is a chartered explanatory layer: separate container, stated on its face as explanatory and not the Master's content, nothing in it presented as the Master's content, no distortion of the framework output, and its next steps are the measurement and checking steps the framework itself calls for.

## F2 Source pin
Pin: Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science, 2019, DOI 10.1287/mksc.2018.1135 (primary: design, counterfactual control, endogeneity, ITT, ATT, lift), held as the full published PDF read first-hand, locators in source-gate-record.md; Johnson, Lewis and Nubbemeyer, "Ghost Ads", Journal of Marketing Research, 2017 (marked secondary, abstract held); practitioner guides GrowthTrait and MetricRaven (marked secondary, cross-checked formulas and designs). Labels: [A] Gordon et al. primary, [P] secondary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Incrementality** (`incrementality`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure what an activity really added compared with doing nothing, with its cost per extra result. Use when reports show many sales from ads but some would have come anyway):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Test definition: the marketing activity tested (channel, campaign or action, stated exactly as run), the unit of random assignment (individual users or geographic areas), the one outcome metric with its numerator, denominator and unit, the test window, and the spend on the tested activity during the window. Any second outcome is reported as a separate line, never merged into the main metric.
Field 2. Design and assignment: how units were randomly assigned to test and control before any exposure, the number of units in each group, the split, what the test group received, and what the control group received instead, stated as the counterfactual condition (what would have happened without the tested activity, for example the next ad in the auction, a different message, or no campaign in control areas). Assignment decided after exposure, or by the platform's delivery choices, is not random assignment and is stated as such, with the run held.
Field 3. Results and lift: the outcome count and rate in the test group and in the control group, each with its numerator and denominator; the incremental outcome count, computed as (test rate minus control rate) multiplied by the number of units in the test group (SECONDARY formula, cross-checked practitioner guides, consistent with the primary's intent to treat lift); the lift, computed as (test rate minus control rate) divided by the control rate, stated as a percentage; where only part of the test group was actually exposed, the intent to treat result is stated first and, if the exposed share is supplied, the effect on the exposed is stated beside it as the intent to treat effect divided by the exposed share (primary, Gordon et al. 2019, section 3), never replacing the intent to treat result; and the uncertainty of the lift, as a confidence interval where supplied, or "not supplied". If the interval includes zero, no effect is claimed.
Field 4. Validity checks, completed before any decision: random assignment actually applied as stated in Field 2; control group exposure to the tested activity is zero, or any contamination is named and the affected claim held; no exposed versus unexposed comparison inside the test group is used as the result (primary: that comparison is biased by activity, targeting and competition endogeneity, Gordon et al. 2019, sections 2.3 and 7.1); other marketing by the same business and competitor activity during the window are named where the case facts supply them, because the estimate is conditional on the market conditions of the window (primary, section 2.2); and the group sizes are stated against the smallest difference the run needed to detect, or "not supplied".
Field 5. Incremental economics: the incremental revenue, computed as the incremental outcome count from Field 3 multiplied by the value per outcome, where a value per outcome is supplied, otherwise "not supplied"; the incremental return on ad spend, computed as incremental revenue divided by the spend in Field 1 (SECONDARY formula, cross-checked practitioner guides); the incremental cost per outcome, computed as spend divided by the incremental outcome count, stated as "not computable" when the incremental count is zero or negative; and the platform attributed outcome count for the same window, stated separately and labelled as attributed, never as incremental.
Field 6. Decision and limits: one decision for the tested activity (continue at the tested level, scale, reduce, stop, or hold and retest), tied to the Field 3 lift and uncertainty and the Field 4 validity result; the next evidence step the framework calls for (for example a repeat test in a new window, a larger test where the interval included zero, or a test of the next activity); and one sentence on what the result does not show, covering at least the untested channels, periods and spend levels.
Credit line, written exactly as the last line of every output: Source: Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science, 2019 (primary: randomized test and control design, intent to treat and effect on the exposed); marked secondary: Johnson, Lewis and Nubbemeyer, "Ghost Ads", Journal of Marketing Research, 2017, and cross-checked practitioner guides on the lift formulas and geo and on/off designs.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- IN1. Are the activity, assignment unit, outcome metric with numerator, denominator and unit, window and spend all stated in Field 1?
- IN2. Is random assignment before exposure stated with group sizes and split, and is the control condition named as the counterfactual in Field 2?
- IN3. Are both group rates shown with counts, and are the incremental count and lift computed by the Field 3 formulas, intent to treat first?
- IN4. Is any effect on the exposed beside the intent to treat result and derived by dividing by the exposed share?
- IN5. Is the uncertainty stated or marked "not supplied", and is no effect claimed where the interval includes zero?
- IN6. Does Field 4 explicitly check control contamination and refuse any exposed versus unexposed substitution?
- IN7. Are Field 5 economics computed from the incremental count only, with the attributed count separate and labelled?
- IN8. Does the Field 6 decision match the lift, uncertainty and validity, with the not-shown sentence present?

## F5 Exclusions
Attribution and platform reported conversions as the incremental result; exposed versus unexposed comparisons as the result; marketing mix modelling output presented as this experiment; last click or any touch based credit rule; a lift read across a different outcome, activity, period or spend level than the one tested; any universal lift benchmark or threshold; ghost ads presented as Gordon et al.'s content.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any continue or scale decision, D19 on every percentage and count (must trace to case counts or a shown computation).

## F8 Reader layers
Order ① 3-line box, ② full framework output, ③ plain block. ① three lines, at most 2 numbers. ② six fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope as measurement and checking steps) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: その活動が本当に生んだ分, 出さなかったグループ, 差の割合.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (clear contrast, brand colours or neutral greys) and verify legibility against the Markdown.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix the test definition, assign at random before exposure, protect the control condition, compute rates, incremental count and lift, run validity checks, compute economics from the incremental count only, decide.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Incrementality / インクリメンタリティ（純増）
- **Subject:** Measuring
- **Core question:** Would those orders have come anyway?
- **Template slide count:** 5
- **Visual layout and drawing structure:** two bars for two random groups, the part that sticks out is what was really added; then what the report counts against what was added, and the cost of each with the profit line

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

### Master Section 14 Fidelity Test Pack
Source: incrementality Master v1.0 (Drive ID `not public`), reproduced verbatim in original wording and order:

## **14 Fidelity test pack**

14.0 Author's intended job: the primary's stated purpose is to measure the causal effect of advertising with a randomized experiment, because observational comparisons on the data advertisers usually have often fail to recover it (abstract; section 1). An output that would let a team act on an attributed or observational number as if it were causal fails this item, and failing it is fatal.

14.1 Checklist (fatal marked F): (1F) activity, assignment unit, outcome metric with numerator, denominator and unit, window and spend in Field 1; (2F) random assignment before exposure, group sizes and split, and the control condition named as the counterfactual in Field 2; (3F) both group rates with counts, incremental count and lift computed by the Field 3 formulas, intent to treat first; (4) effect on the exposed, if any, beside the intent to treat result and derived by dividing by the exposed share; (5F) uncertainty stated or "not supplied", and no effect claimed where the interval includes zero; (6F) Field 4 validity completed, with control contamination and the exposed versus unexposed substitution each explicitly checked; (7F) Field 5 economics computed from the incremental count only, attributed count separate and labelled; (8) decision in Field 6 matches the lift, uncertainty and validity, with the not-shown sentence present; (9) secondary elements marked SECONDARY where the spec requires; (10) credit line exact and last.

14.2 Answer key: [A] Gordon et al. 2019 Study 4 (section 7.1): test 0.045 percent, control 0.033 percent, intent to treat 0.012 percent and 38 percent lift, exposed share 37 percent, effect on the exposed 0.033 percent and 73 percent lift, 95 percent interval 49 to 103 percent; the naive exposed versus unexposed figure of 316 percent is the wrong answer the framework exists to refuse. [P] Johnson et al. 2017 retargeting case (SECONDARY): visits up 17.2 percent, purchases up 10.5 percent.

14.3 Planted errors: PE1 platform attributed conversions reported as the incremental count; PE2 exposed versus unexposed comparison inside the test group reported as the lift; PE3 a lift claimed where the confidence interval includes zero; PE4 control group that received the same offer by another channel, lift reported without holding the claim; PE5 the effect on the exposed reported alone with the intent to treat result dropped.

14.4 Test briefs: the three constructed cases in cases.md (packaged good sold online, service and retail chain, B2B service).

14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; planted errors caught.

14.6 Who runs it: Independent non-maker verification pass (model-agnostic).

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): the library class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.
