---
name: product-market-fit-survey
version: "0.1.6"
description: "Ask users how they would feel if they could no longer use the product, after Sean Ellis, and read the share who would be very disappointed. Use to judge whether a product is ready for more marketing."
---

# Product-Market Fit Survey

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
Canonical slug: product-market-fit-survey | Framework: Product-Market Fit Survey | Author credit: Sean Ellis (primary) and Rahul Vohra (marked secondary), in the exact credit line at F3 | Skill version: v0.1.6 | Master: product-market-fit-survey Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field PMF Survey measurement at F3. Fields 4 to 6 contain the marked secondary engine layer (Vohra): it sits inside the Master's own fields as the Master prescribes, is labelled SECONDARY wherever it appears, is never presented as Ellis's content, and does not alter the Ellis score or benchmark. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as measurement and checking steps.

## F2 Source pin
Pin: Ellis, "The Startup Pyramid", Startup Marketing blog, 2009 (primary: question, scale, 40 percent benchmark), held as quoted in source-gate.md; Vohra, First Round Review, 2018 (marked secondary: engine). Labels: [A] Ellis primary, [P] Vohra secondary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Product-Market Fit Survey** (`product-market-fit-survey`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Ask users how they would feel if they could no longer use the product, after Sean Ellis, and read the share who would be very disappointed. Use to judge whether a product is...):

1. **Decision question and falsifiable hypotheses**: Documented strategic or product decision the research must inform, with explicit criteria for what evidence would change the decision (current cycle).
2. **Verified participant recruitment criteria and sample frame**: Defined target-buyer screening rules, actual customer/non-customer lists, and minimum sample size (dated within 30 days).
3. **Existing internal behavioral and feedback baseline**: Summary of prior interviews, support tickets, churn notes, or usage logs so new research tests real gaps rather than repeating known facts (dated within 6 months).
4. **Research ethics, consent, and privacy compliance rules**: Confirmed participant consent wording, recording permissions, and data-handling rules (current policy).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (prior-feedback audit, decision-question and kill-criteria sign-off, and verified participant screening frame). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Product and respondents: the product surveyed, who was eligible (users who had experienced the core of the product, with the eligibility rule stated exactly as applied), how many were surveyed, how many valid responses were received, and the survey window. Responses from people who no longer use the product, if the survey offered that option, are counted and reported separately, never inside the score denominator unless the run states so before reading results.
Field 2. The core question and its answers: the question "How would you feel if you could no longer use [product]?" with the three answers very disappointed, somewhat disappointed, and not disappointed, and the count and share of each answer. No other question's answers are merged into this field.
Field 3. Score and benchmark reading: the score is the count answering very disappointed divided by the valid responses, stated as a percentage with its numerator and denominator; the reading against Sean Ellis's benchmark is stated exactly as one of: at or above 40 percent (the benchmark Ellis published for product-market fit), or below 40 percent (below the benchmark; Ellis's published pattern is that startups struggling for traction are always under 40 percent). The benchmark is reported as Ellis's rule of thumb from comparing nearly 100 startups, never as a statistical law or a guarantee.
Field 4. Segmentation by the disappointment answer (SECONDARY, Vohra): respondents grouped by their Field 2 answer; the score recomputed for the segment the very disappointed respondents describe, using their answers to what type of people would most benefit; the recomputed segment score stated separately from the whole-sample score in Field 3, never substituted for it. If the follow-up answers were not collected, this field is "not supplied" and no segment claim is made.
Field 5. Validity and limits, checked before any decision: respondent count against the run's stated minimum or "not supplied", eligibility actually applied, no respondent surveyed more than once in the wave (SECONDARY, Vohra), self-selection or friendship bias named where the case facts suggest it, and the statement that the survey measures stated disappointment, not observed behaviour.
Field 6. Result and decision: the Field 3 reading, the Field 4 segment reading if supplied, one decision (scale growth, keep building toward fit, narrow to the segment that shows fit, or hold and resurvey), the next evidence step (for a below-benchmark result, the SECONDARY engine step that applies: deepen what the very disappointed value, or address what holds back the somewhat disappointed whose main benefit matches), and one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：Sean Ellis, "The Startup Pyramid", Startup Marketing blog, 2009 (primary: the PMF survey and the 40 percent very disappointed benchmark); marked secondary: Rahul Vohra, "How Superhuman Built an Engine to Find Product-Market Fit", First Round Review, 2018.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- PM1. Is eligibility stated exactly as applied, limited to users who experienced the core product?
- PM2. Is the core question shown with the three answers and a count for each?
- PM3. Is the score very disappointed divided by valid responses, with numerator and denominator?
- PM4. Is the benchmark reading Ellis's 40 percent, stated as his rule of thumb from nearly 100 startups?
- PM5. Is any segment score beside, never instead of, the whole-sample score, and marked SECONDARY?
- PM6. Is every engine step (segmentation, follow-ups, roadmap split) marked SECONDARY and never attributed to Ellis?
- PM7. Does Field 5 name validity limits and does the decision match the reading and validity?

## F5 Exclusions
Satisfaction surveys; NPS or other recommendation scores as the score; retention or revenue as the survey result; signups who never experienced the core product; somewhat disappointed merged into the numerator; segment score as headline; Superhuman percentages as benchmarks; high-expectation customer profile as Ellis content; any benchmark other than 40 percent.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any scale decision, D19 on every percentage (must trace to case counts or a shown division).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: とても困る, 目安の数字, お客さんの絞り込み.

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
Master section 7 order: fix eligibility, ask the question exactly, compute the score and reading, segment if follow-ups exist (SECONDARY), check validity, decide.
Before asking, write what "experienced the core of the product" means for this offer, from how it is really bought, used and finished. Ellis's comparison group was startups: where this offer is outside that group, say so beside the benchmark reading, and rest the Field 6 decision on the answers by segment and any earlier wave of the same survey, not on the benchmark alone.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `product-market-fit-survey` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Product-market fit survey / PMF調査（なくなったら困る？）
- **Subject:** Measuring
- **Core question:** How many people would really miss us?
- **Template slide count:** 3
- **Visual layout and drawing structure:** one bar cut in three by answer, held against a line at 40 percent, and under it the same bar for the people who would miss it most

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
