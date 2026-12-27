---
name: unit-economics-cac-roas-backwards
legacy_id: SK-EX-UNIT-ECONOMICS
description: "Work backwards from order value and cost to the highest cost per customer and the ROAS you need. Use before running ads or a sale. For lifetime value, use FW-MEA-008. Draft."
version: "0.1.1"
---

# Working Backwards from Unit Economics (CM2 to Target CAC to Required ROAS)

Status: DRAFT v0.1, built 2026-12-21 from the execution discovery (Row 12, knowing if it worked). Source: queue entry Q12-05. Fidelity self-check written beside this file (fidelity-self-check-SK-EX-UNIT-ECONOMICS-v0.1.md). Independent fidelity judging and the value read are owed before this line is offered through the front door. Execution layer: the weekly update applies (Section W). This skill sells nothing and runs no ad; it produces the calculation record of F3 from the reader's own figures.

## F1 Header block

- FW ID: SK-EX-UNIT-ECONOMICS
- Framework name: Working Backwards from Unit Economics (CM2 -> Target CAC -> Required ROAS). Japanese working name: 1件あたりの経済から逆算する広告の物差し.
- Author credit: AID only, in the exact credit line at F3.
- Skill version: v0.1 DRAFT (2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and every part below carries that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one shop's average order value, landed cost, and desired first-order profit margin, run the source's four arithmetic steps backwards (AOV, then CM2, then Target CAC, then Required ROAS) and produce the calculation record of F3, so the reader judges ads and promotions against their own required ROAS instead of raw ROAS alone.
- Scope statement: one calculation for one shop (or one product line the reader calculates separately, recorded as such). The discovery record also files this entry as serving Row 7 (pricing and offers in practice) and Row 8 (ads on a small budget); it is built once, here, under its Row 12 filing. Not the batch hit-rate judgement that consumes a target CPA (that is SK-EX-AD-HIT-RATE, built from Q12-02; this skill derives the reader's figures, that one counts hits against them), not price setting, and not full bookkeeping: the source's formula is the simplified one, and its exclusions are carried on the face at F2 and Field 5.
- Disposition of the other Row 12 entries: the build queue names no survivor, fold, or cluster ruling for Row 12 in its sections 2C and 2D; the six entries are distinct sub-jobs and each converts separately. Q12-01 (weekly creative review), Q12-02 (batch ad hit-rate), Q12-03 (KPI spreadsheet tracker), Q12-04 (Search Console page-2 rewrite) and Q12-06 (Excel dashboard rules) each build as their own line in this folder, and none is merged into this skill.

## F2 Source pin and evidence discipline

Pinned source, held locally:

1. X post by DTC Midas (@DTCMidas), 2026-01-07, https://x.com/DTCMidas/status/2009007715499094202. Popularity as read 2026-12-21: 140 saves, 4 reposts, 128 likes, 16,891 views (the queue entry's figures, which list no quote count; the held candidate block records 1 quote for this post, noted here and never silently resolved). Held text: the candidate block in the shared discovery Doc export (372,090 characters, the same export the build queue was compiled from), at export lines 1239 to 1247. Queue entry: Q12-05.

The source's technique, in the source's own order (this is the whole of what this skill may teach):

- Stop judging ad performance by raw ROAS alone; calculate your true break-even/target ROAS in 4 arithmetic steps:
- (1) Record Average Order Value (AOV, e.g., $100).
- (2) Subtract Landed Cost (COGS + shipping/fulfillment, e.g., $25) to get Contribution Margin 2 (CM2 = $75).
- (3) Subtract your Desired First-Order Profit Margin (e.g., $25) to get Target CAC ($50; when starting out, always keep Target CAC below CM2 so you are profitable on the first order).
- (4) Divide AOV by Target CAC ($100 / $50 = 2.0x) to get your Required ROAS.

Tools the source names: calculator / spreadsheet.

Tool dependency judgment (the wide-acceptance rule): a calculator or any spreadsheet is universal; no step requires any named product. No obscure or vendor-locked tool appears in the source's steps.

Recorded caution from the discovery record, carried as the record's note and never presented beyond what it says: the author notes this simplified formula excludes fixed overhead, returns, and payment processing fees; subtract payment fees from CM2 for extra safety. The exclusion list stands in Field 5 of every record, and the payment-fee subtraction stands in Field 4 as the author's own safety step, labelled as the record carries it.

Evidence discipline: AOV, landed cost, and the desired margin enter only as the reader's real figures, in the reader's own currency, or as not supplied; the calculation does not start on a missing figure. The source's worked example ($100 AOV, $25 landed cost, $75 CM2, $25 margin, $50 Target CAC, 2.0x Required ROAS) is the author's example and is recorded as the author's wherever it stands; it is never the reader's figure. No step, definition, or figure enters this skill from anywhere but the pinned source, the labelled caution, and the reader's own recorded numbers.

Drops, with reasons: nothing in the held technique is dropped or weakened. The source's "Why it fits the reader" line is discovery record, not technique, and is not carried.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one unit-economics calculation record with the following fields in this order, followed by the credit line as the last line. A figure not supplied is recorded as not supplied and the calculation stops there, never estimated.

Field 1. Step 1, Average Order Value. The reader's AOV, as the reader's real figure in the reader's currency, and the ground it rests on as the reader states it (for example, the reader's own sales over their own period), or as not supplied.

Field 2. Step 2, Contribution Margin 2. The reader's Landed Cost (COGS + shipping/fulfillment), as the reader's real figure, and CM2 as the subtraction AOV minus Landed Cost, shown with both figures. A landed cost the reader cannot state per order is recorded as not supplied, and the calculation stops.

Field 3. Step 3, Target CAC. The reader's Desired First-Order Profit Margin, as the reader's figure, and Target CAC as the subtraction CM2 minus that margin, shown with both figures. The source's starting-out rule is recorded beside it: keep Target CAC below CM2 so the reader is profitable on the first order. A Target CAC at or above CM2 is recorded as breaking that rule, in those words, never silently adjusted.

Field 4. Author's safety step (from the recorded caution). Whether the reader subtracted payment processing fees from CM2 for extra safety, as the author's note in the discovery record's caution advises: subtracted, with the fee figure as the reader's, and Fields 2 to 3 restated on the adjusted CM2; or not subtracted, recorded as not subtracted. The unadjusted and adjusted Required ROAS are never mixed in one record.

Field 5. Step 4, Required ROAS, and the formula's limits. Required ROAS as the division AOV divided by Target CAC, shown with both figures, on the CM2 basis Field 4 fixes (unadjusted, or fee-adjusted, stated). Beside it, the formula's exclusions as the author's note records them: this simplified formula excludes fixed overhead, returns, and payment processing fees (payment fees enter only through Field 4's subtraction). A Required ROAS stated without its exclusions named is not a complete record.

Field 6. Hold and open line. Every figure not supplied, the step the calculation stopped at, and what the reader will judge against the Required ROAS (their ads, a promotion, both), as the reader states it or as not stated. No result is promised anywhere in the record: the Required ROAS is a yardstick, never a forecast.

出典行：最後に次の1行をそのまま書く。
出典：AID「SK-EX-UNIT-ECONOMICS 1件あたりの経済から逆算する広告の物差し」v0.1、2026-12-21。土台はXの実務投稿1件（DTC Midas @DTCMidas、2026-01-07、保存140件）であり、外部の著者の理論ではない。手順は投稿の順序のままに記し、追加は[AID]と明記した箇所だけである（本スキルに追加はない）。ツール名と利用条件は2026-12-21時点の記録であり、使用前に各ツールの現在の案内で再確認する。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

- CL1. Do Fields 1 to 3 and 5 run the source's four steps in the source's order, each subtraction and the division shown with both of its figures, all figures the reader's own or not supplied?
- CL2. Does Field 3 record the source's starting-out rule (Target CAC below CM2) beside the result, with any breach recorded in those words and never adjusted silently?
- CL3. Does Field 4 record the payment-fee subtraction as done with restated figures, or as not subtracted, with the two bases never mixed?
- CL4. Does Field 5 name the formula's three exclusions (fixed overhead, returns, payment processing fees) beside the Required ROAS?
- CL5. Does Field 6 name every open item and the stopping step, with the author's worked example nowhere presented as the reader's figure and no result promised?
- CL6. Is the credit line exact and last?

## F5 Exclusions

Inventing or estimating an AOV, a landed cost, or a margin; stating a Required ROAS without its exclusions; adding fixed overhead, returns, or any other cost into the formula as if the source included it (payment fees enter only through Field 4, as the author's note carries them); presenting the source's $100/$25/$75/$25/$50/2.0x example as the reader's calculation; adjusting a Target CAC that breaks the below-CM2 rule instead of recording the breach; and promising that meeting the Required ROAS makes any single order or campaign profitable (the formula is simplified, and its exclusions stand).

## F6 No additions rule

Only the F3 output, in the F8 layers. No addition is admitted in this skill: no [AID] field and no merged step from any other Row 12 entry. Field 4 is the recorded caution's own safety step, labelled as such at F2; it is not an [AID] addition. Where a reader needs another job, it is a separate line, per the dispositions recorded at F1.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number or popularity figure stated without its F2 locator (including the quote-count note recorded at F2, which is never silently resolved); D19 on the source's own step order and definitions (AOV, Landed Cost as COGS + shipping/fulfillment, CM2, Target CAC, Required ROAS), carried as held.

## F8 Reader layers

Order: ① the governing box (the F1 header facts and the F2 tool note in short form), ② the full output (the F3 fields in order, credit line exact and last), ③ the plain block in the standard shape: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. The plain block explains the calculation to the reader in plain words; it never adds a cost the formula excludes, and it never turns the Required ROAS into a promise about any order.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks

No test pack exists yet for this line. The first judged run builds one from a worked calculation on a fictional small shop's figures, and records it beside this skill before the line is offered.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in the reader-facing record. Locators live in F1 and F2 only. (The disposition record at F1 is build record, not reader output.)

## F12 Custody

New version beside old, never shorter. This draft is local only; independent checking is still owed.

## Section W: weekly update (execution layer)

This skill sits on no fast-moving platform, but its inputs sit on the reader's suppliers and carriers, whose prices move. Its last-checked date is in F1. A weekly refresh re-checks: the source post itself, for edits or a fuller text (and for anything that settles the quote-count note at F2); and whether the platforms the reader advertises on still define ROAS and CAC in the form this yardstick is compared against, against their current help. The reader's own figures are the reader's to refresh at each run and are never carried forward silently; a run on stale figures is recorded as such in Field 1. Moved ground means a new version of this skill and a fresh fidelity check. Framework skills carry no such cadence; this one does.

## Procedure

Order of work: record AOV (Field 1); subtract landed cost to CM2 (Field 2); subtract the desired margin to Target CAC, checking the below-CM2 rule (Field 3); record the payment-fee safety step and fix the CM2 basis (Field 4); divide AOV by Target CAC for the Required ROAS, with the exclusions named (Field 5); close with the hold and open line (Field 6); then run the F4 self-check and record it with the build.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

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
NOT HELD: Master Section 14 fidelity test pack is not held in the accessible Drive/repo sources for `SK-EX-UNIT-ECONOMICS`. Settling source: SK-EX-UNIT-ECONOMICS Master v1.0. Never reconstruct missing test items; hold Section 14 certification open until the settling source is supplied.

## Version note (2026-12-28)
- v0.1.1 (2026-12-28): Astra batch 1 class fix applied: Item 3 (verbatim D1-D21); Item 3 (Sec 14 NOT HELD note).
