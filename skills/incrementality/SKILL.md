---
name: incrementality
legacy_id: FW-MEA-002
version: "0.1.4"
description: "Measure what an activity really added compared with doing nothing, with its cost per extra result. Use when reports show many sales from ads but some would have come anyway."
---

# Incrementality

## F1 Header block
FW ID: FW-MEA-002 | Framework: Incrementality | Author credit: Gordon, Zettelmeyer, Bhargava and Chapsky (primary) and Johnson, Lewis and Nubbemeyer plus cross-checked practitioner guides (marked secondary), in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-MEA-002 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Incrementality measurement at F3. The plain block at F8 is a chartered explanatory layer: separate container, stated on its face as explanatory and not the Master's content, nothing in it presented as the Master's content, no distortion of the framework output, and its next steps are the measurement and checking steps the framework itself calls for.

## F2 Source pin
Pin: Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science, 2019, DOI 10.1287/mksc.2018.1135 (primary: design, counterfactual control, endogeneity, ITT, ATT, lift), held as the full published PDF read first-hand, locators in source-gate-record.md; Johnson, Lewis and Nubbemeyer, "Ghost Ads", Journal of Marketing Research, 2017 (marked secondary, abstract held); practitioner guides GrowthTrait and MetricRaven (marked secondary, cross-checked formulas and designs). Labels: [A] Gordon et al. primary, [P] secondary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Test definition: the marketing activity tested (channel, campaign or action, stated exactly as run), the unit of random assignment (individual users or geographic areas), the one outcome metric with its numerator, denominator and unit, the test window, and the spend on the tested activity during the window. Any second outcome is reported as a separate line, never merged into the main metric.
Field 2. Design and assignment: how units were randomly assigned to test and control before any exposure, the number of units in each group, the split, what the test group received, and what the control group received instead, stated as the counterfactual condition (what would have happened without the tested activity, for example the next ad in the auction, a different message, or no campaign in control areas). Assignment decided after exposure, or by the platform's delivery choices, is not random assignment and is stated as such, with the run held.
Field 3. Results and lift: the outcome count and rate in the test group and in the control group, each with its numerator and denominator; the incremental outcome count, computed as (test rate minus control rate) multiplied by the number of units in the test group (SECONDARY formula, cross-checked practitioner guides, consistent with the primary's intent to treat lift); the lift, computed as (test rate minus control rate) divided by the control rate, stated as a percentage; where only part of the test group was actually exposed, the intent to treat result is stated first and, if the exposed share is supplied, the effect on the exposed is stated beside it as the intent to treat effect divided by the exposed share (primary, Gordon et al. 2019, section 3), never replacing the intent to treat result; and the uncertainty of the lift, as a confidence interval where supplied, or "not supplied". If the interval includes zero, no effect is claimed.
Field 4. Validity checks, completed before any decision: random assignment actually applied as stated in Field 2; control group exposure to the tested activity is zero, or any contamination is named and the affected claim held; no exposed versus unexposed comparison inside the test group is used as the result (primary: that comparison is biased by activity, targeting and competition endogeneity, Gordon et al. 2019, sections 2.3 and 7.1); other marketing by the same business and competitor activity during the window are named where the case facts supply them, because the estimate is conditional on the market conditions of the window (primary, section 2.2); and the group sizes are stated against the smallest difference the run needed to detect, or "not supplied".
Field 5. Incremental economics: the incremental revenue, computed as the incremental outcome count from Field 3 multiplied by the value per outcome, where a value per outcome is supplied, otherwise "not supplied"; the incremental return on ad spend, computed as incremental revenue divided by the spend in Field 1 (SECONDARY formula, cross-checked practitioner guides); the incremental cost per outcome, computed as spend divided by the incremental outcome count, stated as "not computable" when the incremental count is zero or negative; and the platform attributed outcome count for the same window, stated separately and labelled as attributed, never as incremental.
Field 6. Decision and limits: one decision for the tested activity (continue at the tested level, scale, reduce, stop, or hold and retest), tied to the Field 3 lift and uncertainty and the Field 4 validity result; the next evidence step the framework calls for (for example a repeat test in a new window, a larger test where the interval included zero, or a test of the next activity); and one sentence on what the result does not show, covering at least the untested channels, periods and spend levels.
Credit line, written exactly as the last line of every output: Source: Gordon, Zettelmeyer, Bhargava and Chapsky, "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook", Marketing Science, 2019 (primary: randomized test and control design, intent to treat and effect on the exposed); marked secondary: Johnson, Lewis and Nubbemeyer, "Ghost Ads", Journal of Marketing Research, 2017, and cross-checked practitioner guides on the lift formulas and geo and on/off designs.
<!-- END OUTPUT SPEC -->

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
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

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
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-MEA-002` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Incrementality / インクリメンタリティ（純増）
- **Subject:** Measuring
- **Core question:** Would those orders have come anyway?
- **Template slide count:** 5
- **Visual layout and drawing structure:** two bars for two random groups, the part that sticks out is what was really added; then what the report counts against what was added, and the cost of each with the profit line

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
