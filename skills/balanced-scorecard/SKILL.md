---
name: balanced-scorecard
version: "0.1.6"
description: "Set measures for a strategy from four views: financial, customer, internal processes, learning and growth, after Kaplan and Norton. Use when a business is run on sales figures alone."
---

# Balanced Scorecard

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
Canonical slug: balanced-scorecard | Framework: Balanced Scorecard | Author credit: Robert S. Kaplan and David P. Norton, in the exact credit line at F3 | Skill version: v0.1.6 | Master: balanced-scorecard Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Balanced Scorecard at F3. The plain block at F8 is a chartered explanatory layer: separate container after the full framework output, stated on its face as explanatory and not the Master's content, nothing in it presented as the Master's, no distortion, and its next steps are observations and checks inside the Master's scope.

## F2 Source pin
Pin: Kaplan and Norton, "The Balanced Scorecard: Measures That Drive Performance", Harvard Business Review, January-February 1992, pages 71 to 79 (primary: definition p. 71, four perspective questions p. 72, customer categories pp. 73 to 74, internal rule p. 74, innovation measures pp. 75 to 76, ECI exhibit p. 76, linkage warning pp. 77 to 78, strategy at the center p. 79), held as read in full and located in source-gate-v2.md. Labels: [A] Kaplan and Norton primary, [C] authors' cases, [I] inference, [P] practitioner, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Balanced Scorecard** (`balanced-scorecard`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Set measures for a strategy from four views: financial, customer, internal processes, learning and growth, after Kaplan and Norton. Use when a business is run on sales figures...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Strategy and unit: the company or business unit, the vision and strategy statement being translated (quoted from the case material, or "not supplied", in which case the run holds and reports no scorecard), and the reporting period the measures cover. The scorecard puts strategy and vision, not control, at the center, so no field below may be filled from a control target that no strategy supports.
Field 2. Financial perspective (How do we look to shareholders?): the unit's financial goals, stated in the article's typical terms of profitability, growth, and shareholder value (the article's example form is survive, succeed, prosper), each goal paired with its measure and the measure's current value where the case supplies it, or "not supplied". Financial measures tell the results of actions already taken; no financial goal is stated as a driver of future performance.
Field 3. Customer perspective (How do customers see us?): the goals translated from the unit's mission statement on customer service into specific measures reflecting the factors that really matter to customers, organised by the customers' four concern categories: time, quality, performance and service, and cost. Each goal is paired with its measure and current value where supplied. A measure that customers themselves define (for example "on time" defined by each customer, or a ranking by key customers) is marked as customer defined; a customer goal whose measure the company defines without customer input is marked as such, never presented as customer defined.
Field 4. Internal business perspective (What must we excel at?): the goals for the business processes that have the greatest impact on customer satisfaction, and for the core competencies and critical technologies the unit must excel at, each goal paired with its measure and current value where supplied. Where a summary measure is stated, the run states how it decomposes to local levels (department or workstation targets) or marks the decomposition "not supplied". A process with no stated link to a Field 3 customer factor is marked unlinked.
Field 5. Innovation and learning perspective (Can we continue to improve and create value?): the goals and measures for the unit's ability to innovate, improve, and learn, including new product measures (for example percent of sales from new products) and, where the unit sets them, specific rates of improvement for existing processes, each with its measure and current value where supplied, or "not supplied".
Field 6. Balance, linkage, and decision: (a) Balance: all four perspectives are present, the measure set is limited to the handful that are most critical (measures beyond that are named as overload and cut or the run states why each is critical), and the suboptimization check is answered in one sentence: whether any improvement in one area was achieved at the expense of another, on the case evidence, or "not supplied". (b) Linkage: where operational measures improved over the period, the run states whether financial results improved over the same period; where they did not, the run states the article's consequence: rethink the strategy or its implementation plans, and name the excess capacity question (put the capacity created by quality and cycle time improvement to work, or eliminate its expense). No run states that operational improvement guarantees financial success. (c) Decision, exactly one of: adopt (scorecard complete and balanced); complete it (naming each perspective or goal that lacks a measure, and the evidence step that supplies it); rethink strategy or implementation (linkage failed on the case evidence); or hold (Field 1 strategy "not supplied"). One sentence states what this scorecard does not show.
Credit line, written exactly as the last line of every output: 出典：Robert S. Kaplan and David P. Norton, "The Balanced Scorecard: Measures That Drive Performance", Harvard Business Review, January-February 1992.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- BSC1. Is the strategy and unit stated, or "not supplied" with the run held and no scorecard reported?
- BSC2. Are all four perspectives present, each goal paired with a measure or named incomplete?
- BSC3. Are financial goals in profitability, growth, or shareholder value terms, treated as results already taken, never as drivers?
- BSC4. Are customer goals organised by time, quality, performance and service, and cost, with customer defined measures marked and company defined ones never presented as customer defined?
- BSC5. Are internal processes chosen by greatest impact on customer satisfaction, unlinked processes marked, and decomposition stated or "not supplied"?
- BSC6. Are innovation and learning measures present, or their absence named for completion?
- BSC7. Is the measure set limited to the handful most critical, the suboptimization check answered in one sentence, the linkage read on the same period with no guarantee stated, the decision exactly one of the four, and no excluded item imported?

## F5 Exclusions
Strategy maps as 1992 content; the 1996 book's targets and initiatives form as 1992 content; the renamed learning and growth wording presented as 1992; a fixed measure count per perspective; financial only measurement; shareholder value analysis as a substitute; OKR or other goal systems; a guarantee that operational improvement produces financial success; measures added on suggestion without a criticality reason.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (sweep recorded in gate-record.md). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any success claim, D19 on every number (must trace to case facts).

## F8 Reader layers
Order: 1) the 3-line box, 2) the full framework output (Fields 1 to 6, ending with the prescribed credit line), 3) the plain block. 1) Three lines: conclusion in one sentence, one action this week, what to decide today; at most 2 numbers. 3) Plain block: 結論 / なぜ / 次にやること (up to 3, this week, in-scope observations and checks) / スタッフへの伝え方. At most 3 jargon terms across 1) and 3), each explained in plain words at first use. Plain wording: 見る向き for perspective, 終わった行動の結果を表すお金の数字 for financial measures, 一か所だけ良くして全体で損をすること for suboptimization.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed or unrun gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs against this skill unchanged; the pack is never copied into outputs.

## F11 No leakage
No internal tags, rule numbers, framework IDs, gate language, or builder commentary in reader-facing output.

## F12 Custody
New version beside old, never shorter than what it replaces. Master Index not edited.

## Procedure
Master section 7 order: state strategy or hold, financial goals, customer goals in the four categories, internal processes by customer impact, innovation and learning measures, then the balance and linkage readings and the decision.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `balanced-scorecard` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Balanced scorecard / バランスト・スコアカード
- **Subject:** Measuring
- **Core question:** Besides sales, what tells us how the company is doing?
- **Template slide count:** 3
- **Visual layout and drawing structure:** strategy in the middle, four views round it, each with goal, measure and present figure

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
