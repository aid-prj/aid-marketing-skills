---
name: unit-economics-and-ltv
legacy_id: unit-economics-and-ltv
version: "0.1.9"
description: "Work out cost per new customer, churn and lifetime value and read them against David Skok's guidelines. Use for subscriptions and repeat businesses asking whether growth pays. For payback by customer group, use customer-equity-cohort-payback."
---

# Unit Economics and LTV

## F1 Header block
FW ID: unit-economics-and-ltv | Framework: Unit Economics and LTV | Author credit: David Skok, in the exact credit line at F3 | Skill version: v0.1.3 | Master: unit-economics-and-ltv Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field unit economics measurement at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as measurement and checking steps.

## F2 Source pin
Pin: Skok, "SaaS Metrics 2.0 - A Guide to Measuring and Improving what Matters" and "SaaS Metrics 2.0 - Detailed Definitions", forEntrepreneurs (primary: formulae, both guidelines with their conditions and context, HubSpot case), held as quoted in source-gate-v2.md; the four image formulae cross-checked there against three independent witnesses. Labels: [A] Skok primary, [AID] local design. Absent evidence: "not supplied".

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
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (white background #FFFFFF, #111111 text, single #C62128 red accent) and verify legibility against the Markdown.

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
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Unit economics (CAC and LTV) / ユニットエコノミクス（CACとLTV）
- **Subject:** Measuring
- **Core question:** What does one customer cost us, and what do they bring in?
- **Template slide count:** 5
- **Visual layout and drawing structure:** three sums with a heavy answer box; a line that starts below zero and crosses it

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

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
Source: unit-economics-and-ltv Master v1.0 (Drive ID `1dlDuwDtBx2cnWCgF-pAawyfFsUPqmjhL0G9LGg1Tkp0`), reproduced verbatim in original wording and order:

## **14 Fidelity test pack**

14.0 Author's intended job: answer whether the business makes more profit from its customers than it costs to acquire them, so management can judge viability and decide whether to hit the accelerator (main post, unit economics section). Failing this job is fatal.

14.1 Checklist (fatal marked F): (1F) unit, segment, and period stated once and identical in every field; (2F) CAC fully loaded, salaries included, numerator and denominator stated, any early days adjustment disclosed with the unadjusted CAC beside it; (3F) churn named (customer or revenue) with its period, lifetime computed as 1 divided by churn in the same unit, or held as not supplied; (4F) both LTV forms stated with ARPA and gross margin percent shown, periods matched; (5F) LTV to CAC computed on the revenue LTV, guideline conditions checked, guideline force not claimed below 80 percent gross margin, gross margin ratio reported beside it in that case; (6F) months to recover CAC computed with the gross margin adjustment and read with Skok's context (2011 guideline; around 20 months in enterprise land and expand; under 12 rare in practice); (7) expansion form, if used, labelled with a, m, c stated and Skok's fixed growth caution attached; (8F) no discounted LTV, no Sales Efficiency or Magic Number, no borrowed churn; (9) decision names the one input it turns on and the next evidence step; (10) limits sentence present (not company profit); (11) credit line exact and last.

14.2 Answer key: [A] Skok's own worked figures: monthly churn 3 percent gives a lifetime of 33 months; annual churn 20 percent gives 5 years; at \$500 per month, the 12 month guideline allows up to \$6,000 of acquisition spend. [A] Documented case: HubSpot, churn 3.5% to 1.5% driving LTV up over five quarters.

14.3 Planted errors: PE1 CAC computed from advertising spend only; PE2 the higher than 3 guideline claimed at a gross margin of 55 percent; PE3 annual churn combined with monthly ARPA; PE4 a discounted LTV substituted for the simple LTV; PE5 payback computed on revenue without the gross margin adjustment and read as under 12 to justify more spending.

14.4 Test briefs: the three constructed cases in cases.md (restaurant software service, B2B parts maker, clinic membership service).

14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; planted errors caught.

14.6 Who runs it: Independent non-maker verification pass (model-agnostic).

## AID Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): AID class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`pricing-and-economics-lock.md`):** Save the locked LTV, CAC, margin, and payback guardrails to `pricing-and-economics-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `pricing-and-economics-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `pricing-and-economics-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog

- v0.1.9 (2026-12-29): Added Canonical Living-Doc Exit Save (`pricing-and-economics-lock.md`) and Load -> Detect Delta -> Versioned Update contract.
