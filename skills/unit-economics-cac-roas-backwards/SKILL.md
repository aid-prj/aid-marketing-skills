---
name: unit-economics-cac-roas-backwards
legacy_id: SK-EX-UNIT-ECONOMICS
description: "Work backwards from commercial value and gross margin to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS across corporate B2B pipeline, SaaS/subscription, e-commerce, and brand campaigns. Pairs with unit-economics-and-ltv for full cohort LTV analysis. Use when setting the most a business can pay to win a customer."
version: "1.1.2"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Working Backwards from Unit Economics (CM2 to Target CAC to Required ROAS)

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

## Objective and Test (STAC)

- **Specific:** Work backwards from commercial value and gross margin (CM2) to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS under the F3 contract across B2B pipeline, SaaS, e-commerce, and brand campaigns.
- **Testable:** Output passes when (1) every economic input (price/ACV, gross margin/CM2, conversion rates, target payback) carries an explicit source and date or provisional flag, (2) backwards arithmetic from CM2 to max CAC, CPL/SQL ceiling, and break-even/target ROAS is exact and verifiable, (3) zero media spend decision is made autonomously, and (4) missing gross margin or revenue value triggers `HOLD`.
- **Achievable:** Deterministic backwards unit-economics ceiling for budget and media planning.
- **Consistent:** Preserves every existing Required Evidence Input, F3 rule, Procedure, and `references/` file verbatim.

## Primary Frameworks

1. **Customer Lifetime Value & Acquisition Ceilings** - Sunil Gupta and Donald R. Lehmann, *Managing Customers as Investments: The Strategic Value of Customers in the Long Run*, Wharton School Publishing, 2005. *Governs:* working backwards from contribution margin and customer value to the strict maximum allowable acquisition cost (CAC).
2. **Customer Centricity & Unit-Level Profitability** - Peter S. Fader, *Customer Centricity: Focus on the Right Customers for Strategic Advantage* (2nd ed.), Wharton Digital Press, 2012. *Governs:* grounding acquisition ceilings in real segment economics rather than blended vanity ROAS.
3. **Contribution-Margin Pricing & Break-Even Analysis** - Thomas T. Nagle and Georg Müller, *The Strategy and Tactics of Pricing: A Guide to Growing More Profitably* (6th ed.), Routledge, 2017. *Governs:* separating CM2 contribution margin from top-line revenue when computing break-even ROAS and payback period.
4. **When Not to Use:** Do not use for full multi-cohort LTV modeling (pair with `unit-economics-and-ltv`), and never compute CAC/ROAS ceilings from top-line revenue without gross margin/CM2 (issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **Gupta & Lehmann Backwards CAC Ceiling Gate**: Compute maximum allowable CAC strictly from gross-margin contribution (`ACV * CM2_pct * (target_payback_months / 12)`), then derive max Cost-per-SQL (`Max_CAC * SQL_to_Close`) and max CPL (`Max_SQL_Cost * Lead_to_SQL`). PASS: every ceiling reconciles arithmetically to 0% rounding error from CM2; FAIL: any ceiling computed from bare top-line revenue or with arithmetic mismatch. Library operating threshold (not from Gupta & Lehmann): the 0% rounding-error tolerance is a library arithmetic check, not a figure stated by Gupta & Lehmann.
2. **Fader Customer-Heterogeneity Guardrail Gate**: Verify whether blended averages hide distinct segment economics (e.g., SMB vs. Enterprise ACV/conversion). PASS: segment scope is explicitly named (or blended limitation logged as provisional); FAIL: applying a single blended CPL/ROAS ceiling across segments whose ACV differs by >= 2x without flagging heterogeneity. Library operating threshold (not from Fader): the >= 2x segment-difference cutoff is a library heterogeneity flag; Fader warns against blended averages without this cutoff.
3. **Nagle & Müller Break-Even ROAS Gate**: Compute break-even ROAS strictly as `1 / CM2_pct` (never 1.0x) and target ROAS above break-even. PASS: break-even ROAS = `1 / CM2_pct` explicitly shown (e.g., 75% CM2 -> 1.33x break-even); FAIL: break-even ROAS omitted or confused with top-line revenue. Library operating threshold (not from Nagle & Müller): the 75% CM2 -> 1.33x example is a library illustration of break-even ROAS = 1 / CM2.

Status: PRODUCTION v1.0.0 (2026-12-28). Originally drafted 2026-12-21 from execution discovery (Row 12, queue entry Q12-05); upgraded 2026-12-28 to corporate production v1.0.0 per the Chain C2 to C6 meta-audit to cover B2B pipeline, SaaS/subscription, e-commerce, and corporate campaign economics. Execution layer: the weekly update applies (Section W). This skill makes no media spend decisions on its own; it outputs the locked backwards economic ceiling for budget and media planning.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Working Backwards from Unit Economics (CM2 to Target CAC to Required ROAS)** (`unit-economics-cac-roas-backwards`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work backwards from commercial value and gross margin to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS across corporate B2B pipeline,...):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES

BEGIN OUTPUT SPEC
The output is one unit-economics calculation record with the following fields in this order, followed by the credit line as the last line. A figure not supplied is recorded as not supplied and the calculation stops there, never estimated.

Which rule wins: that line holds for the locked record. In a working draft, the estimate rule in "Run from whatever you are given" (line 4) comes first wherever a figure is missing, including in Fields 1 to 6, the operational gates and the self-check. Record the figure as not supplied, put the nearest dated evidence beside it as an estimate marked 推定 with its basis and link, and carry the sum to the end. The result stays an estimate and the `HOLD` on the final ceiling stays. Stop only where no evidence at all can be found, and name the figure that would restart it. When the request is to get money approved, use the budget payback sum in [references/rules.md](references/rules.md).

Field 1. Step 1, Average Order Value. The reader's AOV, as the reader's real figure in the reader's currency, and the ground it rests on as the reader states it (for example, the reader's own sales over their own period), or as not supplied.

Field 2. Step 2, Contribution Margin 2. The reader's Landed Cost (COGS + shipping/fulfillment), as the reader's real figure, and CM2 as the subtraction AOV minus Landed Cost, shown with both figures. A landed cost the reader cannot state per order is recorded as not supplied, and the calculation stops.

Field 3. Step 3, Target CAC. The reader's Desired First-Order Profit Margin, as the reader's figure, and Target CAC as the subtraction CM2 minus that margin, shown with both figures. The source's starting-out rule is recorded beside it: keep Target CAC below CM2 so the reader is profitable on the first order. A Target CAC at or above CM2 is recorded as breaking that rule, in those words, never silently adjusted.

Field 4. Author's safety step (from the recorded caution). Whether the reader subtracted payment processing fees from CM2 for extra safety, as the author's note in the discovery record's caution advises: subtracted, with the fee figure as the reader's, and Fields 2 to 3 restated on the adjusted CM2; or not subtracted, recorded as not subtracted. The unadjusted and adjusted Required ROAS are never mixed in one record.

Field 5. Step 4, Required ROAS, and the formula's limits. Required ROAS as the division AOV divided by Target CAC, shown with both figures, on the CM2 basis Field 4 fixes (unadjusted, or fee-adjusted, stated). Beside it, the formula's exclusions as the author's note records them: this simplified formula excludes fixed overhead, returns, and payment processing fees (payment fees enter only through Field 4's subtraction). A Required ROAS stated without its exclusions named is not a complete record.

Field 6. Hold and open line. Every figure not supplied, the step the calculation stopped at, and what the reader will judge against the Required ROAS (their ads, a promotion, both), as the reader states it or as not stated. No result is promised anywhere in the record: the Required ROAS is a yardstick, never a forecast.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「this skill 1件あたりの経済から逆算する広告の物差し」v0.1、2026-12-21。土台はXの実務投稿1件（DTC Midas @DTCMidas、2026-01-07、保存140件）であり、外部の著者の理論ではない。手順は投稿の順序のままに記し、追加は[Local]と明記した箇所だけである（本スキルに追加はない）。ツール名と利用条件は2026-12-21時点の記録であり、使用前に各ツールの現在の案内で再確認する。
END OUTPUT SPEC

Choose the business mode before Field 1, using the Corporate Production Extension in [references/rules.md](references/rules.md). In Fields 1 to 5, read "order value" as the revenue unit that mode starts from, "landed cost" as every cost that rises with one more unit of it, and "first order" as the payback period this business has set. Name the unit, the period and the mode at the head of the record.

## Procedure

Order of work: record AOV (Field 1); subtract landed cost to CM2 (Field 2); subtract the desired margin to Target CAC, checking the below-CM2 rule (Field 3); record the payment-fee safety step and fix the CM2 basis (Field 4); divide AOV by Target CAC for the Required ROAS, with the exclusions named (Field 5); close with the hold and open line (Field 6); then run the F4 self-check and record it with the build.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Section W: weekly update (execution layer); Working Verification Material (Self-Contained; Never Printed in Reader Output); Corporate Production Extension (v1.0.0): B2B Pipeline, SaaS & Multi-Motion Backwards Economics; Canonical Living-Doc Exit Save and Delta-Update Contract; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-28); Changelog.

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Gupta & Lehmann Backwards CAC/CPL formula, Fader Customer-Heterogeneity (>= 2x ACV segment guardrail), and Nagle & Müller Break-Even ROAS (1 / CM2_pct) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Gupta & Lehmann 2005; Fader 2012; Nagle & Müller 2017), and `evals/unit-economics-cac-roas-backwards/cases.yaml` + `assertions.json`.
- Preserved all existing Required Evidence Inputs, F3 rules, and `references/` files verbatim. Retired rules: none.
