---
name: customer-equity-cohort-payback
version: "0.1.6"
description: "Work out how long one group of new customers takes to pay back its cost and what it is worth over time, after Blattberg and Deighton. Use when deciding how much to spend on winning customers or on keeping them."
---

# Customer Equity (CLV-CAC cohort payback)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: customer-equity-cohort-payback | Framework: Customer Equity (the customer equity test) | Author credit: Robert C. Blattberg and John Deighton, in the exact credit line at F3 | Skill version: v0.1.6 | Master: customer-equity-cohort-payback Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field customer equity and cohort payback reading at F3. The plain block at F8 is a chartered explanatory layer: separate container, stated on its face as explanatory and not the Master's framework content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as measurement and checking steps. The cohort payback computation is a library derivation from the primary's contribution and retention structure, marked as such; the Rust, Zeithaml and Lemon three driver model is excluded, never imported.

## F2 Source pin
Pin: Blattberg and Deighton, "Manage Marketing by the Customer Equity Test", Harvard Business Review, July-August 1996, Reprint 96402 (held primary: definition page 137, curves and closed form inserts pages 139 and 142, worked example pages 138 to 140, guidelines pages 140 to 144), held as recorded in source-gate-record.md; marked secondary: the aggregate sum of lifetime values definition and CAC payback practice points, each marked SECONDARY wherever used; the cohort payback computation marked [Local] derivation. Labels: [A] primary, [P] secondary, [I] inference, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Customer Equity (CLV-CAC cohort payback)** (`customer-equity-cohort-payback`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work out how long one group of new customers takes to pay back its cost and what it is worth over time, after Blattberg and Deighton. Use when deciding how much to spend on...):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Cohort and acquisition cost: the cohort definition (acquisition period and channel or program), the number of prospects targeted and the number acquired, the total acquisition spend for the cohort, and the acquisition cost per acquired customer (total acquisition spend divided by customers acquired, shown as a division). Where the case gives spend per prospect $A and an acquisition rate a instead, the cost per acquired customer is $A divided by a, shown. Any of these the case does not supply is written "not supplied", and no later field may silently use it.
Field 2. Per period contribution: the per period margin per surviving customer (contribution toward fixed costs, never revenue), the per period retention spend per surviving customer where the case separates it, and the net contribution per surviving customer per period (margin minus retention spend per surviving customer), each with its source in the case. A figure stated in revenue is refused here and the run holds until a contribution figure is supplied.
Field 3. Retention: the retention rate per period, stated either as the cohort's observed survival from period to period as the case supplies it, or as one constant rate, in which case it is marked as an assumption, not an observation; plus, where a spending balance reading is made, the retention ceiling and the acquisition ceiling as supplied, or "not supplied".
Field 4. Cumulative payback (the library derivation from the primary's contribution and retention structure): the expected contribution per acquired customer in each period (the Field 2 net contribution multiplied by the share of the cohort still present in that period, the first period counted at the full acquired cohort), the cumulative sum per acquired customer after each period, and the payback period: the first period in which the cumulative sum reaches or passes the Field 1 acquisition cost per acquired customer. Where retention is a constant r below 1, the lifetime sum is the net contribution divided by (1 minus r); if that lifetime sum is at or below the acquisition cost, the verdict is NEVER, stated as such, with the lifetime sum shown. A payback figure computed without retention, as net contribution multiplied by a period count, is not a cohort payback and is refused.
Field 5. Discounted value and customer equity: the discount rate d, or "not supplied", in which case every discounted figure in this field is held and only Fields 1 to 4 are reported. With d supplied: the discounted cumulative contribution per acquired customer after each period (each period's expected contribution divided by (1 plus d) raised to that period's number, the first period counted as period 1), the discounted payback period on the same first crossing rule, the discounted lifetime value per acquired customer (for constant r, the net contribution divided by (1 plus d minus r)), the customer equity per acquired customer (discounted lifetime value minus the Field 1 acquisition cost), and the cohort customer equity (the per acquired figure multiplied by the number acquired, shown as a multiplication).
Field 6. Balance reading and decision: which single lever, among lowering the acquisition cost, raising retention, and raising the net contribution, changes the payback period or the customer equity most on this case's own numbers, with the recomputation shown for at least two levers; then one decision (keep acquiring cohorts of this kind at this cost, hold acquisition of this kind and gather the named evidence, or stop acquiring this kind because it never pays back or its customer equity is negative); and the next evidence step. No spending level beyond the case's supplied figures is recommended as a number; a new spending level is the owner's decision, gated on this reading.
Field 7. What this does not show: one or two sentences naming what this run cannot establish, drawn from the case: why customers stayed or left, the value of customers never acquired, proof that the acquisition program caused the contribution, or any figure for a period beyond the supplied retention evidence where retention was observed rather than assumed.
Credit line, written exactly as the last line of every output: 出典：Robert C. Blattberg and John Deighton, "Manage Marketing by the Customer Equity Test", Harvard Business Review, July-August 1996, Reprint 96402 (primary: customer equity definition, the acquisition and retention curves, the closed form, and the worked example); cohort payback computation marked as a library derivation, and the aggregate lifetime value definition marked secondary, as recorded in customer-equity-cohort-payback Master v1.0.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CE1. Are cohort, counts, spend, and the cost per acquired customer stated as a shown division, with gaps written "not supplied"?
- CE2. Is the contribution margin minus retention spend on one stated basis, and is any revenue figure refused?
- CE3. Is retention stated as observed survival, or as a constant rate marked as an assumption, with ceilings carried where a balance reading is made?
- CE4. Is the cumulative payback built period by period with the cohort shrinking by retention, and read at the first crossing?
- CE5. Where the lifetime sum is at or below the acquisition cost, is the verdict NEVER, with the lifetime sum shown?
- CE6. Are discounted figures stated only where the discount rate is supplied, and is the discounted payback never earlier than the undiscounted one on the same stream?
- CE7. Are customer equity per acquired customer and per cohort shown as their arithmetic?
- CE8. Are at least two levers recomputed on the case's own numbers, and does the decision match the payback and equity fields?

## F5 Exclusions
The Rust, Zeithaml and Lemon three driver model (value equity, brand equity, relationship equity) as this framework's content; brand equity valuation; the lifetime value to acquisition cost ratio presented as a payback period; payback computed on revenue; payback computed without retention; blended acquisition cost folding returning or reactivated customers into a new cohort's CAC without stating it; individual customer level prediction models (Pareto/NBD, BG/NBD) presented as this framework; any universal payback benchmark in months; firm valuation beyond the customer base.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections, no marketing plan, no tactic brief. A hold or a NEVER verdict is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the seven fields, D17 on any keep decision for a NEVER or negative equity cohort, D19 on every figure (must trace to case facts or a shown division, multiplication, or period sum).

## F8 Reader layers
Order ①, ②, ③. ① three lines: conclusion in one sentence, one action this week, what to decide today; at most 2 numbers. ② the seven fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方, plus the reader's likely worry answered; at most 3 numbers, at most 3 jargon terms explained at first use. Plain wording: お客さん一人を連れてくるのにかかったお金, 残してくれる利益, 翌年も残ってくれる割合, 元を取るまでの年数.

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
Master section 7 order: fix the cohort and cost per acquired customer, fix the contribution on one basis, state retention, build the cumulative payback period by period, discount only where the rate is supplied, recompute two levers and decide, state the limits.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `customer-equity-cohort-payback` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Customer equity / カスタマー・エクイティ
- **Subject:** Measuring
- **Core question:** How long until a new customer pays us back?
- **Template slide count:** 5
- **Visual layout and drawing structure:** bars that add up month by month and cross the line of what a new customer cost; then four bars that show how much is left after one change at a time

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
