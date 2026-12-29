---
name: unit-economics-and-ltv
legacy_id: unit-economics-and-ltv
version: "0.1.9"
description: "Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays. For payback by customer group, use customer-equity-cohort-payback."
---

# Unit Economics and LTV

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Unit Economics and LTV** (`unit-economics-and-ltv`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays....):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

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

## Procedure
Master section 7 order: fix unit, segment, period; compute CAC fully loaded; name churn and compute lifetime or hold; both LTV forms; both readings with conditions and context; decision, input, next evidence step, limits sentence.
---

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override); Working Verification Material (Self-Contained; Never Printed in Reader Output); **14 Fidelity test pack**; Design Specification (Self-Contained; Certification Gate); Canonical Living-Doc Exit Save and Delta-Update Contract.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Changelog.
