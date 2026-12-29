---
name: marginal-roas
version: "0.1.6"
description: "Decide whether to raise or cut an ad budget from the return on the last money spent, not the average. Use when average ROAS looks good and someone wants to spend more."
---

# Marginal ROAS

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
Canonical slug: marginal-roas | Framework: Marginal ROAS | Author credit: no originating author; the exact credit line at F3 carries the SECONDARY basis mark | Skill version: v0.1.6 | Master: marginal-roas Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's five-field Marginal ROAS budget change decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation and checking steps.

## F2 Source pin
Pin: SECONDARY basis, cross-checked 2026-12-20: Aluminar, "Incremental ROAS and Marginal ROAS", Measurement Field Manual (S-S1); Vexpower, "Marginal ROAS (mROAS) vs Average ROAS, Explained" (S-S2); Plaid Testing, "Marginal ROAS: When the Next Ad Dollar Stops Paying" (S-S3). Full record in source-gate-v2.md. No originator primary held or claimed; no page numbers claimed. Labels: [secondary] for all framework rules, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Marginal ROAS** (`marginal-roas`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Decide whether to raise or cut an ad budget from the return on the last money spent, not the average. Use when average ROAS looks good and someone wants to spend more):

1. **Verified historical acquisition cost and payback data**: Accounting, ad-platform, and CRM cohort records showing actual CAC, contribution margin, and LTV or payback period (last 2 to 4 quarters).
2. **Confirmed budget ceiling and financial targets**: Approved financial plan, gross-margin floor, cash-flow limit, or ROI/payback hurdle rate from finance or leadership (current fiscal period).
3. **Channel-level marginal response or baseline conversion rates**: Measured conversion rates, lead-to-close ratios, and spend-response history per channel (dated within 90 days).
4. **Fixed versus variable capacity constraints**: Verified headcount, partner/vendor fees, and fulfillment limits that bound scalable spend (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/finance cohort reconciliation, verified margin and CAC/LTV calculation, and current budget/hurdle-rate confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Current spend and revenue basis: the channel, the current spend amount and the period it covers, the revenue figure that goes with that spend, and the revenue basis stated exactly as supplied (incremental revenue measured against a holdout or a model, or attributed or store revenue, which is not incremental), each with its evidence state (supplied in the brief, or "not supplied"). An average ROAS (revenue divided by spend at the current level) may be shown here for contrast only; it never decides Field 5.
Field 2. Marginal ROAS and its method: the marginal figure, and how it was obtained on the supplied facts, in one of three stated forms: (a) the finite difference between two spend levels, (revenue at the higher level minus revenue at the lower level) divided by (higher spend minus lower spend), with both levels, both revenue figures, and the arithmetic shown; (b) a response curve slope or an elasticity multiplied by the average incremental return, with the curve or elasticity source the brief supplies named; or (c) "not supplied", where the brief gives only one spend level and no curve or elasticity. A marginal figure may never be replaced by the average ROAS, invented, or read at a spend level far from the levels the brief supplies without that distance being stated.
Field 3. Break-even ROAS: 1 divided by the contribution margin before advertising, with the margin stated as supplied in the brief and the arithmetic shown (for example a margin of 0.40 gives a break-even of 2.5). Where the margin is not supplied, Field 3 records "not supplied" and no comparison is made; the rule that a marginal ROAS below 1.0 loses money is never used as the comparison line, because it holds only at a margin of 100 percent.
Field 4. Validity check: three flags, each stated present or absent on the supplied facts. Flag A, average used as marginal: the brief offers only an average ROAS (or a platform reported ROAS) for the change decision, with no marginal figure of any stated form. Flag B, basis mismatch: the revenue behind the marginal figure is attributed or total revenue while the figure is presented as incremental, or the two spend levels mix channels, periods, or revenue bases. Flag C, stale or out of range: the marginal figure is read far outside the spend levels actually observed, or the curve or step it came from predates a change the brief states (new creative, a new offer, a new product, a fresh audience, or a peak or sale period inside the measurement window), so it describes a curve the channel may no longer sit on. Any flag present is carried into Field 5, never dropped.
Field 5. Decision: one decision only (raise the budget in one stated step of the size the evidence supports, where the Field 2 marginal figure is above the Field 3 break-even and no Field 4 flag is present; keep the budget at the current level, where the marginal figure is at about break-even and no flag is present; lower the budget toward the last spend level whose marginal return was at or above break-even, where the marginal figure is below break-even and no flag is present; or hold, where the marginal figure or the margin is not supplied, or any Field 4 flag is present), what is explicitly not done and why, and the next evidence step inside this framework's scope (supplying the second spend level by a step change, supplying the margin, or re-measuring at the current spend range). A budget may never be raised on an average ROAS alone, and a marginal figure below break-even may never be presented as a reason to raise.
Credit line, written exactly as the last line of every output: 出典：Marginal ROAS（限界ROAS）。本スキルは二次資料に基づきます（SECONDARY basis: cross-checked measurement sources, 2026-12-20）。
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SP1. Does Field 1 state the channel, current spend, period, revenue, and its basis exactly as supplied, with the average shown for contrast only or its absence stated?
- SP2. Does Field 2 state the marginal figure with its form and arithmetic shown, or record "not supplied", with no average substituted?
- SP3. Does Field 3 compute break-even as 1 divided by the supplied margin with arithmetic shown, or record "not supplied", with no comparison against 1.0 as the line?
- SP4. Does Field 4 state Flags A, B, and C each present or absent, and is any stale or out-of-range figure flagged rather than used silently?
- SP5. Does Field 5 give one decision only, under the flag and comparison rules, with what is not done and the next evidence step inside scope?
- SP6. Does the output decide no excluded question (keep-or-stop verdict, model fitting, bidding target, creative change) inside any field?
- SP7. Is a hold, where it occurs, delivered as a complete output with its evidence steps?
- SP8. Is the credit line exact, carrying the SECONDARY basis mark, and the last line of the output?

## F5 Exclusions
Keeping or stopping a whole channel; platform reported ROAS as a decision figure; media mix modelling and curve fitting itself; bidding targets and platform automation settings; creative, offer, product, or audience changes as the decision; budget splits across channels decided inside one output; any universal benchmark for a good marginal ROAS; success guarantees.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the five fields, D17 on any raise decision, D19 on every marginal figure (must carry its two levels and basis, or be held).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② five fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording from Master section 15d.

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
Master section 7 order: fix the current level and its basis, fix the marginal figure and its form, compute break-even, run the three flags, decide under the flag and comparison rules with exclusions named and the next evidence step.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `marginal-roas` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Marginal ROAS / 限界ROAS
- **Subject:** Media and budget
- **Core question:** Did the last bit of ad money pay for itself?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a curve of sales over ad spend that flattens, the last step drawn as run and rise; beside it the average, the last step and the break-even line as bars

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
