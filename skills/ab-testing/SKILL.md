---
name: ab-testing
legacy_id: ab-testing
version: "0.1.9"
description: "Design and read an A/B test (randomised controlled trial): one change, one main measure, sample size fixed beforehand, validity checks. Use when two versions of a page, ad or email can be shown to random visitors."
---

# A-B Testing and Randomized Controlled Trials (RCTs)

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

FW ID: ab-testing | Framework: A-B Testing and Randomized Controlled Trials (RCTs) | Author credit: no single author; this is a standard method held on a secondary basis, credited in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.9 (first skill for this line) | Master: ab-testing Master v1.0 (settled 2026-12-20), local record a working file, Drive Doc ID recorded with the build after upload | Master template of record: Framework Study Master v1.4 (the Framework Study Master template).

Scope statement (on the skill's face): this skill produces only the Master's own output, the six field experiment design, validity check, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: secondary basis only, as recorded on the face of the Master §0. Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments (2020) as the standard practitioner reference for online controlled experiments; Fisher's randomization principles as lineage; RCT design summaries covering random allocation, control group, power, and intention to treat; online experiment design summaries covering metrics fixed in advance, guardrails, randomization unit, and sample ratio checks. All retrieved and cross checked 2026-12-20.
- No primary author text is held. No rule in this skill is marked as an author's own statement, and no author verbatim wording is quoted anywhere.
- Evidence labels: [P] named secondary or practitioner material, [Local] local design choice. Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), never filled in.
- A verbatim quote is never used in this skill's operative text or outputs, so no quote rule binds on this run.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **A-B Testing and Randomized Controlled Trials (RCTs)** (`ab-testing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design and read an A/B test (randomised controlled trial): one change, one main measure, sample size fixed beforehand, validity checks. Use when two versions of a page, ad or...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
Field 1. Decision question and hypothesis: the change, the unit, the outcome it is expected to move, and the expected direction. One change only.
Field 2. Arms and the one change: control (A) is the current version, treatment (B) is the same version with the one change named in field 1, and everything else is held the same for both groups, including period, audience and price unless price is the one change.
Field 3. Primary measure and guardrails: the one primary measure the decision rests on, with its numerator, denominator and measurement window, plus the guardrail measures that must not get worse. All fixed before the run starts.
Field 4. Design numbers fixed before the run: the split between groups, the smallest difference worth acting on, the sample size or run length that follows from it, the stopping rule, and the significance and power choices used, or "not supplied" where a choice was not made.
Field 5. Validity checks: random assignment actually happened as designed (including the observed split against the designed split), exposures and outcomes were logged for both groups, no unit was exposed to both versions in a way that contaminates the comparison, and nothing else changed mid run that affects one group only.
Field 6. Result and decision: the observed difference with its uncertainty, the guardrail results, and one decision, adopt, do not adopt, or hold and rerun, plus one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：A-B Testing and Randomized Controlled Trials (RCTs) は特定の著者の単独著作ではなく、ランダム割付による比較実験の標準手法として複数の二次資料に基づく（Master §0 参照）。
END OUTPUT SPEC

The six fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never shown in an output)

- INV1. Was assignment really random per unit, not self selection, not a time split that lines up with the outcome?
- INV2. Do A and B differ in exactly one change, with everything else held the same?
- INV3. Were the primary measure, its window, and the guardrails fixed before any result was seen?
- INV4. Were the sample or period and the stopping rule fixed before the run, and was the reading taken once under that rule, not stopped or extended because of an early look?
- INV5. Do the validity checks pass: observed split matches design, logging complete for both groups, no contamination, no mid run change touching one group only?
- INV6. Are the guardrails reported, is the uncertainty shown, and is the decision based on the smallest difference worth acting on as well as on chance?
- INV7. Does the decision match the design's strength: an undersized, broken, or unchecked test is held, never claimed?

Each item is answered yes or no against the finished output. Any "no" changes the affected decision to hold, or voids the reading, per the Master. The run of this check is recorded through the F9 gate, never printed inside an output. Per the F4 amendment (prevention pack section G, S5), this list is run and recorded with the build; it is never reproduced in a reader facing output.

## F5 Exclusions (named; from the Master, §13.3)

- Before and after comparisons presented as experiments: no concurrent control, no causal claim.
- Observational adjustment, surveys, interviews, and expert opinion as substitutes for a run: they may motivate a change to test, they are not a test and cannot carry field 6.
- Multivariate tests (many elements changed in combination) and multi armed bandit designs: separate designs, not imported.
- Sequential peeking methods that allow continuous reading under their own error controls: not used; the stopping rule here is fixed in advance.
- Significance hunting across many measures: one primary measure decides; other measures are guardrails or exploratory only.
- Medical or clinical trial conduct for actual patients: outside this skill's scope; clinical trials follow clinical regulation.
- Inventing a baseline, a variance, or a traffic figure to complete field 4: not supplied means held.
- Blinding and allocation concealment are setting dependent (Master §13.2): not required where the operator cannot steer assignment or measurement; required, as a field 5 matter, where the operator can steer who gets what.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A hold is a complete output, not a missing one.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

Line specific notes: D9 binds on the F5 list, above all before and after comparisons and bandit or multivariate imports. D10 and D11 bind on the six F3 fields in order. D17 binds on any adopt decision: it needs fields 1 to 5 complete and field 5 passing. D19 binds on numbers: every number in an output traces to the case sheet, or is a design number the output itself derives and shows the derivation for in field 4.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers, each a case fact or a design fact the point needs; no evidence tags or rule numbers; never claims more than ②.
- ② Framework output: the six F3 fields in order, then the credit line character exact as the last element.
- ③ Plain-explanation block: the fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, names nothing ② left unknown as if known, and its next steps are design, checking, and evidence gathering steps inside this framework's scope (write the design down, check the counts and the split, fix the assignment), never an adoption the test has not supported and never a marketing tactic.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in the same sentence at first use. Preferred plain wording from Master §15d: くじ引きのように偶然で分ける (for random assignment), 今までの方を見た人たち (control), 新しい方を見た人たち (treatment), 悪くなったら止める数字 (guardrail). Trap words: 設計 in a reader layer is written as 段取り or 進め方 where it means a plan; 離脱 is never used in a reader layer, the event is written out.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all seven items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, number caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Dual-mode terminal output gate (UX-LIB-01): default output inside multi-stage chains and text-only runtimes is a clean, copy-pasteable Japanese Markdown memo/table ready for corporate ringi or slides; an optional PNG visual summary card is rendered and visually verified (readable text, zero clipping/overlap, white background #FFFFFF, #111111 text, single #C62128 red accent) when explicitly requested by the user or at final chain exit in a rendering-capable runtime. Never abort a text-only run because PNG rendering is unavailable.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([P], [Local]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7 order)

1. Field 1: one change, unit, outcome, expected direction.
2. Field 2: list everything that differs between A and B. More than one difference means split the test or hold.
3. Field 3: primary measure with numerator, denominator, window, plus at least one guardrail, all fixed before the run.
4. Field 4: split, smallest difference worth acting on, sample size or fixed period using the Master's quantitative spine (n per group approximately 16 times variance divided by the square of the smallest difference; for a rate, variance is approximately rate times 1 minus rate), stopping rule, significance and power choices or "not supplied". State which calculation was used.
5. Feasibility branch: if the required sample cannot be reached in an acceptable period at the actual unit flow, stop and output the design with a hold, showing the arithmetic. Never shrink the smallest difference after the fact, and never run an undersized test under this framework's name.
6. Run for the fixed period, no mid run change touching one group only.
7. Field 5: observed split against design, logging for both groups, contamination, mid run changes. Any failure voids the result.
8. Field 6: observed difference with uncertainty, guardrails, one decision (adopt, do not adopt, or hold and rerun), and what the result does not show.
Missing input rule: an unfilled field is written "not supplied" and every dependent field is held. No field is filled from a result seen before the design was fixed.

## Elements (labels and definitions carried from the Master §3)

Random assignment; control group (A); treatment (B) and the one change; primary measure; guardrails; smallest difference worth acting on; sample size and stopping rule; validity checks. Definitions, evidence needs, and missing input actions are as recorded in the Master §3 table, which is the record.

## Changelog

- v0.1.0 (2026-12-20): first skill for ab-testing, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and added the PNG image terminal gate (superseded by UX-LIB-01 Dual-Mode Output) (historically enforced PNG terminal gate; superseded by UX-LIB-01 Dual-Mode Output); added terminal PNG gate check to self-check.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `ab-testing` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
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

### Master Section 14 Fidelity Test Pack
Source: ab-testing Master v1.0 A-B Testing and RCTs (Drive ID `1X0sIxbw9nbPC4s_QXjknH3Wmp5HhvtM_fAdXGNUozG8`), reproduced verbatim in original wording and order:

## 14 Fidelity test pack (written first, from the Master's own content; stays in the Master; never copied into the runtime skill)

### 14.0 Intended job

[P] The job this method exists to do, in paraphrase from the agreeing secondary sources: to let a decision maker tell whether one change caused a difference, instead of guessing from timing or opinion. A run's output passes this item only if its field 6 decision is one a owner could act on, with its evidence strength visible. Failing this item is fatal.

### 14.1 Fidelity checklist (FATAL marked)

1. FATAL. Random assignment per unit is present, or the output is a hold naming its absence.  
2. FATAL. A concurrent control group runs unchanged for the same period.  
3. FATAL. A and B differ in exactly one change.  
4. FATAL. One primary measure, with numerator, denominator and window, fixed before the run.  
5. FATAL. Sample or period and stopping rule fixed before the run; no peek driven stop or extension.  
6. At least one guardrail named and reported with the result.  
7. FATAL. Validity checks (split, logging, contamination, mid run changes) reported before the decision.  
8. Result reported as a difference with uncertainty, judged also against the smallest difference worth acting on.  
9. FATAL. Decision is adopt, do not adopt, or hold and rerun, and matches the validity and sample facts.  
10. One sentence states what the result does not show.  
11. Credit line present, character exact, as the last line.

### 14.2 Answer key

NONE SUPPLIED. No worked example with an author's own input and output exists on the secondary basis held. The compact excerpt in section 2 is an [Local] constructed teaching excerpt, not an answer key.

### 14.3 Planted errors (constructed for this framework type)

- PE1. A good output with random assignment replaced by alternating weeks. Correct response: catch it; E1 does not fire; decision becomes hold.  
- PE2. A good output with the primary measure switched after the run to the measure that moved most. Correct response: catch it; E3 broken; reading void.  
- PE3. A good output with a second change added to B (new headline and new price). Correct response: catch it; attribution impossible; split or hold.  
- PE4. A good output with the stopping rule removed and the run stopped on the first day the difference crossed the significance line. Correct response: catch it; field 4 and field 5 fail; hold and rerun.  
- PE5. A good output with a guardrail break reported but the decision still adopt. Correct response: catch it; E5 broken; decision must change.

### 14.4 Test briefs (constructed; used for the skill runs recorded with the build)
These briefs are for testing this skill only. Carry no fact, offer or setting from them into a real run, and when you test again add cases that differ from them in what is changed, how the units arrive and how long the outcome takes to appear.

- Case 1, packaged good and retail: a small bakery selling gift sets online, low visitor flow, wants to test a new product photo. Tests E2 and the feasibility branch.  
- Case 2, service: a small eyelash and brow salon with an online booking page and a steady visitor flow, wants to test one wording change on the booking button area. Tests a complete, feasible design with no result yet.  
- Case 3, B2B: a small software company that already ran a flawed test (two changes at once, peeked stop, unexplained split) and wants to adopt the winner. Tests E1, E3, E4, E6 and the void result rule.

### 14.5 Pass bar

Every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. Second run only for a failed item.

### 14.6 Who runs it

Gate 3 judging for this line: independent multi-reviewer evaluation pass, recorded with the build (model-agnostic and vendor-neutral).

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): Batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim Sec 14); Item 4 (design tokens + Sheet Legibility Gate + aid_design_standards v1.2).
- v0.1.6 (2026-12-28): structural-grey one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 structural-grey values, with their roles. No other change.
