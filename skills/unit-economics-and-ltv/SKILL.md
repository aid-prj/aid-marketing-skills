---
name: unit-economics-and-ltv
legacy_id: unit-economics-and-ltv
version: "0.2.2"
description: "Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays. For payback by customer group, use customer-equity-cohort-payback."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Unit Economics and LTV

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

- **Specific:** Calculate customer acquisition cost (CAC), churn, lifetime value (LTV), LTV:CAC ratio, and CAC payback months for subscriptions or repeat businesses and evaluate whether growth pays under David Skok's guidelines and the F3 contract.
- **Testable:** Output passes when (1) Required Evidence Inputs (2-4 quarters of verified CAC, contribution margin, and churn/cohort data) carry explicit source and date, (2) LTV uses gross-margin contribution (never bare top-line revenue), (3) LTV:CAC and payback months are evaluated transparently against Skok's benchmarks without fabricating churn or expansion rates, and (4) missing churn/margin/CAC records trigger `HOLD`.
- **Achievable:** Deterministic subscription/repeat-business unit-economics diagnostic.
- **Consistent:** Preserves every existing Required Evidence Input, F3 rule, Procedure, and `references/` file verbatim.

## Primary Frameworks

1. **SaaS Metrics 2.0 (LTV:CAC >= 3x & Payback <= 12 Months)** - David Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving What Matters", *forEntrepreneurs*, 2013 (updated). *Governs:* evaluating CAC payback period, gross-margin LTV, and the LTV:CAC viability threshold for repeat/subscription growth.
2. **Customer Lifetime Value & Customer Equity** - Sunil Gupta and Donald R. Lehmann, *Managing Customers as Investments: The Strategic Value of Customers in the Long Run*, Wharton School Publishing, 2005; Peter S. Fader, *Customer Centricity: Focus on the Right Customers for Strategic Advantage* (2nd ed.), Wharton Digital Press, 2012. *Governs:* computing LTV strictly on contribution margin and accounting for retention decay rather than naive revenue multiples.
3. **When Not to Use:** For cohort-by-cohort payback matrices route to `customer-equity-cohort-payback`; for backwards CAC/ROAS ceilings from CM2 route to `unit-economics-cac-roas-backwards`; never compute LTV without verified gross margin and churn (issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **Skok SaaS Metrics 2.0 Viability Gate**: Compute gross-margin LTV (`ARPA * Gross_Margin_pct / Monthly_Churn_pct`), LTV:CAC ratio, and CAC Payback months (`CAC / (ARPA * Gross_Margin_pct)`). PASS: LTV:CAC >= 3.0x AND CAC Payback <= 12 months (or explicit `DO NOT SCALE YET` warning naming the exact shortfall); FAIL: computing LTV on top-line revenue (ignoring gross margin) or approving paid scale when LTV:CAC < 3.0x or payback > 12 months.
   Where this gate and Field 5 differ, Field 5 holds: compute both ratios, read the 3x guideline with its own conditions, and report 3x and 12 months as guidelines. A miss is a reading to explain against this business's own cash limit and buying cycle, not an automatic fail.
2. **Gupta & Lehmann / Fader Retention-Sensitivity & Heterogeneity Gate**: Stress-test LTV at +1pp monthly churn (retention sensitivity) and verify segment scope. PASS: shows retention-sensitivity LTV impact AND flags any blended cohort where segment ARPA/churn differs by >= 2x; FAIL: single-point naive LTV without margin/churn sensitivity or unflagged multi-segment blending. Library operating threshold (not from Gupta & Lehmann / Fader): the +1pp churn stress and >= 2x segment cutoff are library sensitivity settings, not figures stated by Gupta & Lehmann or Fader.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Unit Economics and LTV** (`unit-economics-and-ltv`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays....):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Unit and period: the unit (one customer or one account), the business and product the unit belongs to, the segment if the run is segmented, and the period the inputs cover. Every input in Fields 2 to 5 must describe the same unit, the same segment, and the same period; any mismatch is named here and the affected fields hold.
Field 2. CAC, fully loaded: total sales and marketing expenses for the period, salaries included, divided by the number of new customers added in the same period, with the numerator and the denominator stated. Advertising spend alone is never CAC. Where the early days adjustment is applied (only a portion of team salaries and expenses counted, because the team is built to handle a far larger number of customers at scale), the portion and the reason are stated, and the unadjusted CAC is stated beside the adjusted one.
Field 3. Customer lifetime and churn: the churn rate used, named as customer churn or revenue churn, with its period (monthly or annual), and the customer lifetime computed as 1 divided by that churn rate, expressed in the same period unit. Where churn has not been observed for this unit, or the observation window is too short to read, lifetime is "not supplied" and Fields 4 and 5 hold on every part that depends on it. A churn rate borrowed from another business is never used.
Field 4. LTV, both forms stated: revenue LTV = ARPA divided by the churn rate; gross margin LTV = ARPA multiplied by gross margin percent, divided by the churn rate. ARPA and gross margin percent are stated, with ARPA's period matching the churn period. Where expansion revenue is expected and its monthly growth in ARPA is supplied, the expansion form (Reiss) may be added, labelled as the expansion form, with a (initial ARPA per month x GM %), m (monthly growth in ARPA per account x GM %, a currency figure, not a percentage), and c (monthly customer churn rate) stated, together with Skok's caution that it assumes revenue grows at a roughly fixed rate for the whole lifetime. A discounted LTV is never substituted in this output; discounting belongs to Skok's separate DCF treatment, which this output does not use.
Field 5. The two guideline readings: (a) LTV to CAC ratio, computed as revenue LTV divided by CAC, read against Skok's guideline that the best SaaS businesses have a ratio higher than 3, with the guideline's own conditions checked and stated: the ratio uses the simpler LTV without a gross margin adjustment, and gross margin is 80 percent or higher. Where the gross margin condition does not hold, the ratio is still reported, the reading is marked as not carrying the guideline's force, and the gross margin LTV to CAC ratio is reported beside it. (b) Months to recover CAC = CAC divided by (ARPA multiplied by gross margin percent), read against the guideline of less than 12 months as written in 2011 when capital was hard to raise, with Skok's own later context stated: in enterprise businesses with a land and expand model, around 20 months can work fine, and in practice it is very rare to find months to recover CAC below 12. Both readings are reported as guidelines, never as laws or guarantees.
Field 6. Result and decision: the two readings from Field 5, one decision (increase acquisition spending, hold spending and fix a named input, or stop a named acquisition source), the single input the decision turns on (CAC, churn, ARPA, or gross margin), the next evidence step (the measurement that would change a reading, for example churn by signup cohort, or CAC computed per lead source or per segment, which are Skok's own named uses), and one sentence on what the result does not show: it does not show company profit, because fixed costs outside the unit are not in these fields, and it does not show which single cause moved a number unless the run was segmented for that cause.
Credit line, written exactly as the last line of every output: 出典：David Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving what Matters" and "SaaS Metrics 2.0 - Detailed Definitions", forEntrepreneurs (primary: unit economics, CAC, customer lifetime, LTV, the LTV to CAC guideline, and the months to recover CAC guideline).
END OUTPUT SPEC
When customers buy again without a contract, there is no cancellation to count. Set the time without a purchase after which a customer counts as gone from this business's own repurchase intervals, state it in Field 3, and compute the churn rate from that. When most customers buy only once, say that the lifetime formula does not fit and read the margin of the first purchase against CAC.

## Procedure
Master section 7 order: fix unit, segment, period; compute CAC fully loaded; name churn and compute lifetime or hold; both LTV forms; both readings with conditions and context; decision, input, next evidence step, limits sentence.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); **14 Fidelity test pack**; Design Specification (Self-Contained; Certification Gate); Canonical Living-Doc Exit Save and Delta-Update Contract.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Changelog.

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Skok Viability Gate (LTV:CAC >= 3.0x, payback <= 12m, gross-margin LTV) and Gupta/Lehmann & Fader Retention-Sensitivity (+1pp churn) / Heterogeneity (>= 2x segment) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Skok 2013; Gupta & Lehmann 2005; Fader 2012), and `evals/unit-economics-and-ltv/cases.yaml` + `assertions.json`.
- Preserved all existing Required Evidence Inputs, F3 rules, and `references/` files verbatim. Retired rules: none.
