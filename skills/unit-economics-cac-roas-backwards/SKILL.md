---
name: unit-economics-cac-roas-backwards
legacy_id: SK-EX-UNIT-ECONOMICS
description: "Work backwards from commercial value and gross margin to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS across corporate B2B pipeline, SaaS/subscription, e-commerce, and brand campaigns. Pairs with unit-economics-and-ltv for full cohort LTV analysis."
version: "1.0.3"
---

# Working Backwards from Unit Economics (CM2 to Target CAC to Required ROAS)

Status: PRODUCTION v1.0.0 (2026-12-28). Originally drafted 2026-12-21 from execution discovery (Row 12, queue entry Q12-05); upgraded 2026-12-28 to corporate production v1.0.0 per the Chain C2 to C6 meta-audit to cover B2B pipeline, SaaS/subscription, e-commerce, and corporate campaign economics. Execution layer: the weekly update applies (Section W). This skill makes no media spend decisions on its own; it outputs the locked backwards economic ceiling for budget and media planning.

## F1 Header block

- FW ID: this skill
- Framework name: Working Backwards from Unit Economics (CM2 -> Target CAC -> Required ROAS). Japanese working name: 1件あたりの経済から逆算する広告の物差し.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v1.0.0 (2026-12-28); supersedes v0.1 DRAFT and v0.1.1.
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and every part below carries that pin.
- Last checked against sources: 2026-12-28.
- Job of this skill: given one shop's average order value, landed cost, and desired first-order profit margin, run the source's four arithmetic steps backwards (AOV, then CM2, then Target CAC, then Required ROAS) and produce the calculation record of F3, so the reader judges ads and promotions against their own required ROAS instead of raw ROAS alone.
- Scope statement: one calculation for one shop (or one product line the reader calculates separately, recorded as such). The discovery record also files this entry as serving Row 7 (pricing and offers in practice) and Row 8 (ads on a small budget); it is built once, here, under its Row 12 filing. Not the batch hit-rate judgement that consumes a target CPA (that is this skill, built from Q12-02; this skill derives the reader's figures, that one counts hits against them), not price setting, and not full bookkeeping: the source's formula is the simplified one, and its exclusions are carried on the face at F2 and Field 5.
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

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Working Backwards from Unit Economics (CM2 to Target CAC to Required ROAS)** (`unit-economics-cac-roas-backwards`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work backwards from commercial value and gross margin to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS across corporate B2B pipeline,...):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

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
出典：ライブラリ管理者「this skill 1件あたりの経済から逆算する広告の物差し」v0.1、2026-12-21。土台はXの実務投稿1件（DTC Midas @DTCMidas、2026-01-07、保存140件）であり、外部の著者の理論ではない。手順は投稿の順序のままに記し、追加は[Local]と明記した箇所だけである（本スキルに追加はない）。ツール名と利用条件は2026-12-21時点の記録であり、使用前に各ツールの現在の案内で再確認する。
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

Only the F3 output, in the F8 layers. No addition is admitted in this skill: no [Local] field and no merged step from any other Row 12 entry. Field 4 is the recorded caution's own safety step, labelled as such at F2; it is not an [Local] addition. Where a reader needs another job, it is a separate line, per the dispositions recorded at F1.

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

Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Upgraded from local DRAFT v0.1 to production v1.0.0 on 2026-12-28 with corporate in-house scope, chain handoff contracts, and hygiene verification.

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
NOT HELD: Master Section 14 fidelity test pack is not held in the accessible Drive/repo sources for `this skill`. Settling source: this skill Master v1.0. Never reconstruct missing test items; hold Section 14 certification open until the settling source is supplied.

## Version note (2026-12-28)
- v0.1.1 (2026-12-28): Batch 1 class fix applied: Item 3 (verbatim D1-D21); Item 3 (Sec 14 NOT HELD note).

## Corporate Production Extension (v1.0.0): B2B Pipeline, SaaS & Multi-Motion Backwards Economics

To serve Japanese in-house corporate marketing teams across Chains C4, C5, and C8 without shortening or altering the pinned e-commerce AOV-to-CAC/ROAS backwards formula, v1.0.0 supports four explicit business-model modes:

1. **Mode 1 - E-Commerce / Transactional Retail (Pinned Original Sequence):** Start from realized Average Order Value (AOV, net of discounts/returns) minus landed COGS, fulfillment, shipping, and payment fees to derive contribution margin per order -> maximum allowable CAC (break-even and target profit margin) -> break-even ROAS and target ROAS.
2. **Mode 2 - Corporate B2B / Enterprise Lead-Gen Pipeline:** Work backwards from realized Annual Contract Value (ACV) or first-year gross-margin contribution:
   - `Gross Contribution per Won Deal = Realized ACV * Gross Margin % * Expected Contract Years (or Year-1 only for conservative payback)`
   - `Max Allowable CAC = Gross Contribution per Won Deal / Target LTV:CAC Ratio (or capped by Target Payback Months)`
   - `Max Allowable Cost per SQL = Max Allowable CAC * Verified SQL-to-Closed-Won Rate`
   - `Max Allowable CPL (MQL) = Max Allowable Cost per SQL * Verified MQL-to-SQL Rate`
   - `Max Allowable CPC / Click Cost = Max Allowable CPL * Verified LP-to-MQL Conversion Rate`
   Every funnel rate must be tagged `supplied` (from verified CRM/analytics) or `not supplied` (never guessed from generic benchmarks without flagging as an unverified planning assumption).
3. **Mode 3 - SaaS / Subscription / Repeat B2C:** Work backwards from ARPA/ARPU, gross margin %, and verified cohort retention (or monthly churn rate) via `unit-economics-and-ltv` to derive contribution LTV, maximum allowable CAC at the company's target payback window (for example, 6, 12, or 18 months), and minimum required LTV:CAC guardrail.
4. **Mode 4 - Upper-Funnel Brand / Awareness Campaign Guardrail:** When a Chain C5 campaign is an upper-funnel brand or reach investment (per `workflow-strategy` and `perception-flow`), DO NOT force short-term last-click ROAS as a kill metric. Instead, use this skill to calculate the incremental revenue/pipeline lift required over the planning horizon to pay back the total campaign budget set by `objective-and-task-budgeting`, and explicitly note the attribution horizon.
5. **Chain C5 & C8 Handoff Contract:** Feed the locked economic ceilings (Max CAC, Max CPL/Cost-per-SQL, Target ROAS, and Payback Guardrail) directly into `objective-and-task-budgeting`, `reach-and-recency`, `workflow-media`, `pre-mortem`, and `strategic-decision-check` BEFORE Owner budget sign-off.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`pricing-and-economics-lock.md`):** Save the locked backwards CAC/ROAS ceilings and unit-economics guardrails to `pricing-and-economics-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `pricing-and-economics-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `pricing-and-economics-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog
- v1.0.3 (2026-12-29): Added Canonical Living-Doc Exit Save (`pricing-and-economics-lock.md`) and Load -> Detect Delta -> Versioned Update contract.
- v1.0.0 (2026-12-28): Upgraded from DRAFT v0.1.1 to production v1.0.0; expanded from shop-order-value-only to 4 corporate modes (E-Commerce, B2B Pipeline CPL/SQL/CAC backwards math, SaaS/Subscription payback & LTV:CAC, and Brand Campaign payback guardrail); wired handoffs to `objective-and-task-budgeting`, `workflow-media`, and `strategic-decision-check`; cleaned legacy internal ID and seat-name references.
- v0.1.1 (2026-12-28): Batch 1 class fix applied (verbatim D1-D21; Section 14 NOT HELD note).
- v0.1 (2026-12-21): Initial execution discovery draft.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `unit-economics-cac-roas-backwards` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
