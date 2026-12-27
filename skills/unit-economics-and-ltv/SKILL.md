---
name: unit-economics-and-ltv
legacy_id: FW-MEA-008
version: "0.1.4"
description: "Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays. For payback by customer group, use FW-MEA-017."
---

# Unit Economics and LTV

## F1 Header block
FW ID: FW-MEA-008 | Framework: Unit Economics and LTV | Author credit: David Skok, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-MEA-008 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field unit economics measurement at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as measurement and checking steps.

## F2 Source pin
Pin: Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving what Matters" and "SaaS Metrics 2.0 - Detailed Definitions", forEntrepreneurs (primary: formulae, both guidelines with their conditions and context, HubSpot case), held as quoted in source-gate-v2.md; the four image formulae cross-checked there against three independent witnesses. Labels: [A] Skok primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Unit and period: the unit (one customer or one account), the business and product the unit belongs to, the segment if the run is segmented, and the period the inputs cover. Every input in Fields 2 to 5 must describe the same unit, the same segment, and the same period; any mismatch is named here and the affected fields hold.
Field 2. CAC, fully loaded: total sales and marketing expenses for the period, salaries included, divided by the number of new customers added in the same period, with the numerator and the denominator stated. Advertising spend alone is never CAC. Where the early days adjustment is applied (only a portion of team salaries and expenses counted, because the team is built to handle a far larger number of customers at scale), the portion and the reason are stated, and the unadjusted CAC is stated beside the adjusted one.
Field 3. Customer lifetime and churn: the churn rate used, named as customer churn or revenue churn, with its period (monthly or annual), and the customer lifetime computed as 1 divided by that churn rate, expressed in the same period unit. Where churn has not been observed for this unit, or the observation window is too short to read, lifetime is "not supplied" and Fields 4 and 5 hold on every part that depends on it. A churn rate borrowed from another business is never used.
Field 4. LTV, both forms stated: revenue LTV = ARPA divided by the churn rate; gross margin LTV = ARPA multiplied by gross margin percent, divided by the churn rate. ARPA and gross margin percent are stated, with ARPA's period matching the churn period. Where expansion revenue is expected and its monthly growth in ARPA is supplied, the expansion form (Reiss) may be added, labelled as the expansion form, with a (initial ARPA per month x GM %), m (monthly growth in ARPA per account x GM %, a currency figure, not a percentage), and c (monthly customer churn rate) stated, together with Skok's caution that it assumes revenue grows at a roughly fixed rate for the whole lifetime. A discounted LTV is never substituted in this output; discounting belongs to Skok's separate DCF treatment, which this output does not use.
Field 5. The two guideline readings: (a) LTV to CAC ratio, computed as revenue LTV divided by CAC, read against Skok's guideline that the best SaaS businesses have a ratio higher than 3, with the guideline's own conditions checked and stated: the ratio uses the simpler LTV without a gross margin adjustment, and gross margin is 80 percent or higher. Where the gross margin condition does not hold, the ratio is still reported, the reading is marked as not carrying the guideline's force, and the gross margin LTV to CAC ratio is reported beside it. (b) Months to recover CAC = CAC divided by (ARPA multiplied by gross margin percent), read against the guideline of less than 12 months as written in 2011 when capital was hard to raise, with Skok's own later context stated: in enterprise businesses with a land and expand model, around 20 months can work fine, and in practice it is very rare to find months to recover CAC below 12. Both readings are reported as guidelines, never as laws or guarantees.
Field 6. Result and decision: the two readings from Field 5, one decision (increase acquisition spending, hold spending and fix a named input, or stop a named acquisition source), the single input the decision turns on (CAC, churn, ARPA, or gross margin), the next evidence step (the measurement that would change a reading, for example churn by signup cohort, or CAC computed per lead source or per segment, which are Skok's own named uses), and one sentence on what the result does not show: it does not show company profit, because fixed costs outside the unit are not in these fields, and it does not show which single cause moved a number unless the run was segmented for that cause.
Credit line, written exactly as the last line of every output: 出典：David Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving what Matters" and "SaaS Metrics 2.0 - Detailed Definitions", forEntrepreneurs (primary: unit economics, CAC, customer lifetime, LTV, the LTV to CAC guideline, and the months to recover CAC guideline).
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- UE1. Are the unit, segment, and period stated once and the same in every field?
- UE2. Is CAC fully loaded, salaries included, with numerator and denominator, and any early days adjustment disclosed with the unadjusted CAC beside it?
- UE3. Is the churn named (customer or revenue) with its period, and is lifetime 1 divided by churn in the same unit, or held as not supplied?
- UE4. Are both LTV forms stated, with ARPA and gross margin percent shown and periods matched, and no discounted LTV substituted?
- UE5. Is the LTV to CAC ratio computed on the revenue LTV, with the guideline's conditions (simpler LTV, gross margin 80 percent or higher) checked before any guideline reading is claimed, and the gross margin ratio beside it where the condition fails?
- UE6. Is months to recover CAC computed with the gross margin adjustment, and read with Skok's context (2011 guideline; around 20 months in enterprise land and expand; under 12 rare in practice)?
- UE7. Does the decision name the one input it turns on and the next evidence step, and does the output state what the result does not show?

## F5 Exclusions
Discounted (DCF) LTV; Sales Efficiency and the Magic Number; Bookings, Billings, and Revenue as unit economics; company profit or loss as the output; CAC from advertising spend alone; any benchmark other than Skok's two guidelines; a churn rate borrowed from another business or an industry average presented as the unit's own churn.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any spending decision, D19 on every figure (must trace to case facts or a shown division).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 一人を連れてくるのにかかったお金, 一人が続けてくれる間に残してくれるお金, 途中でやめていく割合, かかったお金を取り戻すまでの月数.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix unit, segment, period; compute CAC fully loaded; name churn and compute lifetime or hold; both LTV forms; both readings with conditions and context; decision, input, next evidence step, limits sentence.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-MEA-008` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Unit economics (CAC and LTV) / ユニットエコノミクス（CACとLTV）
- **Subject:** Measuring
- **Core question:** What does one customer cost us, and what do they bring in?
- **Template slide count:** 5
- **Visual layout and drawing structure:** three sums with a heavy answer box; a line that starts below zero and crosses it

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
