---
name: synthetic-control
version: "0.1.7"
description: "Estimate the effect on one treated area or shop by weighting untreated ones into a comparison, after Abadie and co-authors. Use when only one place changed and long data from others exist."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Synthetic Control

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

## F1 Header block

Canonical slug: synthetic-control | Framework: Synthetic Control | Author credit: Abadie and Gardeazabal (2003); Abadie, Diamond and Hainmueller (2010); Abadie (2021), credited in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.7 (first skill for this line) | Master: synthetic-control Master v1.0 (settled 2026-12-20), local record a working file, Drive Doc ID not applicable (local only lane) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the seven field synthetic control design, fit verdict, diagnostics, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: [A] Abadie and Gardeazabal (2003), American Economic Review 93(1), pp. 113-132, lineage and origin case only. [A] Abadie, Diamond and Hainmueller (2010), Journal of the American Statistical Association 105(490), pp. 493-505, the method and its placebo inference. [A] Abadie (2021), Journal of Economic Literature 59(2), pp. 391-425, the author's feasibility, data requirement, and diagnostics guidance. All verified first-hand 2026-12-20 per the source gate record in this folder.
- Evidence labels: [A] the pinned primary texts, [Local] local design choice. Absent evidence is written "not supplied", never filled in.
- Short quotes appear only in the Master, each with its locator. Outputs paraphrase; no output presents a paraphrase in quote marks.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Synthetic Control** (`synthetic-control`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Estimate the effect on one treated area or shop by weighting untreated ones into a comparison, after Abadie and co-authors. Use when only one place changed and long data from...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
Field 1. Treated unit and intervention: the one aggregate unit, the intervention, and its date, with the pre window and the post window stated in periods. One treated unit, one intervention.
Field 2. Donor pool and exclusions: every donor unit considered, and every exclusion with its reason, namely a similar intervention of its own, a large idiosyncratic shock of its own, possible spillover from the treated unit, or characteristics too dissimilar to the treated unit.
Field 3. Outcome and predictors: the one outcome series with its unit and source, the predictors used (pre-intervention outcome values and other predictors of the outcome, all unaffected by the intervention), and the predictor weights choice or "not supplied".
Field 4. Weights and pre-intervention fit: the donor weights (each nonnegative, summing to one, every weight shown), the predictor balance table (treated versus synthetic), and the pre-intervention fit measure (pre RMSPE or MSPE) next to the outcome's own scale, with the convex hull check stated: the treated unit's characteristics are, or are not, reproducible by a donor combination.
Field 5. Feasibility verdict: effect size against the outcome's unit-specific volatility, anticipation (present or absent, and any backdating applied), interference (present or absent, and donors removed for it), pre window length, post window length. Verdict: proceed, hold, or do not use. A poor pre fit in field 4 forces do not use or hold here, never proceed.
Field 6. Diagnostics: the in-space placebo distribution (the same method applied to every donor as if treated, with the treated unit's post/pre RMSPE ratio ranked against the donors' ratios, and ill-fitting placebo runs handled as the Master prescribes), the in-time placebo or backdating result, the leave-one-out result, and any donor pool or predictor robustness result, or "not supplied" for a diagnostic not run, with the claim in field 7 limited accordingly.
Field 7. Effect and decision: the post-intervention gap per period and its average, in the outcome's unit, with numerator, denominator or base where the outcome is a rate; the placebo rank from field 6; one decision, claim, do not claim, or hold; and one sentence on what the estimate does not show.
Credit line, written exactly as the last line of every output: 出典：Synthetic Control は Abadie and Gardeazabal (2003)、Abadie, Diamond and Hainmueller (2010)、Abadie (2021) に基づく（Master §0 参照）。
END OUTPUT SPEC

The seven fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never shown in an output)

- INV1. Is there exactly one treated aggregate unit, one intervention, and a stated intervention date?
- INV2. Is every donor free of its own similar intervention, its own large idiosyncratic shock, and spillover from the treated unit, with exclusions and reasons listed?
- INV3. Are the outcome and predictors unaffected by the intervention, and were donors, predictors, and weights chosen using pre-intervention data only?
- INV4. Are all weights shown, each nonnegative and summing to one, with the predictor balance table present?
- INV5. Is the pre-intervention fit close, on the outcome trajectory and the predictors, and is the treated unit reproducible inside the donors' range (convex hull check stated)?
- INV6. Does the feasibility verdict pass on effect size against volatility, anticipation (or backdating), interference, and pre and post window lengths, with a poor fit forcing do not use or hold?
- INV7. Are the in-space placebos reported as post/pre RMSPE ratios with the treated unit's rank, plus the in-time placebo and leave-one-out results, or written not supplied with the claim limited accordingly?
- INV8. Does the decision match the fit and the placebo rank: a poor fit, a contaminated pool, or a middling rank is never claimed?

Each item is answered yes or no against the finished output. Any "no" on INV1 to INV6 changes the decision to hold or do not claim, per the Master; a "no" on INV7 limits the claim as field 6 prescribes. The run of this check is recorded through the F9 gate, never printed inside an output. Per the F4 amendment (prevention pack section G, S5), this list is run and recorded with the build; it is never reproduced in a reader facing output.

## F5 Exclusions (named; from the Master, §13.3)

- Difference-in-differences (synthetic-control): a separate framework, not imported, not blended, never a fallback when the fit fails.
  In this library that framework is its own skill, `difference-in-differences`.
- Before and after comparison of the treated unit alone, and comparison against a single hand-picked unit or the unweighted average of all other units, presented as this framework.
- Regression counterfactuals with negative or non-summing weights, and any extrapolation outside the donors' range.
- Choosing or revising donors, predictors, predictor weights, or the intervention date after seeing post-intervention outcomes.
- Reporting a post gap as an effect without the pre fit record and the placebo rank.
- Geo experiments and randomised designs: separate designs; this skill covers interventions that already happened to one unit without randomisation.
- Inventing an outcome series, a weight, a fit measure, or a placebo result to complete a field: not supplied means held.
- Extensions held at Master §13.2 (multiple treated units pooled silently, augmented or penalised variants, outcome transformations used as quiet fixes, synthetic difference-in-differences): not produced by this skill.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A hold and a do not use verdict are complete outputs, not missing ones.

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

Line specific notes: D9 binds on the F5 list, above all difference-in-differences and regression counterfactuals. D10 and D11 bind on the seven F3 fields in order. D17 binds on any claim decision: it needs fields 4, 5 and 6 passing. D19 binds on numbers: every weight, fit measure, gap, and rank in an output traces to the case sheet, or is arithmetic on case sheet numbers shown in the output.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers, each a case fact the point needs; no evidence tags or rule numbers; never claims more than ②.
- ② Framework output: the seven F3 fields in order, then the credit line character exact as the last element.
- ③ Plain-explanation block: the fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, names nothing ② left unknown as if known, and its next steps are design, checking, and evidence gathering steps inside this framework's scope (write the donor list down, check the announcement date, collect the missing pre periods), never an extension of an intervention whose effect was not claimed and never a marketing tactic.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in the same sentence at first use. Preferred plain wording from Master §15d: 似た地域を混ぜて作った比べ相手 (for the synthetic control), 比べ相手の候補になる地域 (for donors), もしもなかったらどうなっていたか (for the counterfactual), 混ぜる割合 (for weights). Trap words: 設計 in a reader layer is written as 段取り or 進め方 where it means a plan; 離脱 is never used in a reader layer, the event is written out.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all eight items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, number caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A], [Local]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs. Naming difference-in-differences in ② only to record its exclusion under field 5 or the confusables is the Master's own boundary statement, not an import.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. no Drive copy was made.

## Procedure (how the skill runs; Master §7 order)

1. Field 1: treated unit, intervention, date, pre and post windows.
2. Field 2: every candidate donor listed; exclusions applied with reasons (own similar intervention, own large shock, spillover, gross dissimilarity).
3. Field 3: outcome series and predictors, all unaffected by the intervention.
4. Feasibility pre-check: effect against volatility, anticipation, interference, pre and post lengths, convex hull plausibility. A plain failure stops here with do not use.
5. Weights computed on pre-intervention data only: predictor weights chosen to minimise pre MSPE, then donor weights minimising predictor distance, each nonnegative, summing to one. Where no computing tool is available to the operator, the output stops at the design and the fit gate with a hold and never invents weights.
6. Field 4: weights in full, balance table, pre fit, convex hull check. Poor fit stops the run: do not use or hold.
7. Field 5 in full, with its verdict.
8. Field 6: in-space placebos with post/pre RMSPE ratios and the treated rank (ill-fitting placebo runs handled per the Master), in-time placebo or backdating, leave-one-out, robustness.
9. Field 7: gap per period and average, placebo rank, one decision (claim, do not claim, or hold), and what the estimate does not show.
Missing input rule: an unfilled field is written "not supplied" and every dependent field is held. No donor, predictor, or date choice is revised after post outcomes are examined; a revision restarts at step 2.

## Elements (labels and definitions carried from the Master §3)

Treated unit; donor pool; outcome series; predictors; weights W; predictor weights V; pre-intervention fit; placebo inference. Definitions, evidence needs, and missing input actions are as recorded in the Master §3 table, which is the record.
The Master is not in this library. Fields 1 to 6 above say what each element is, what evidence it needs and what to do when it is missing; use those.

## Changelog

- v0.1.0 (2026-12-20): first skill for synthetic-control, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `synthetic-control` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Synthetic control / 合成コントロール法
- **Subject:** Testing by comparing
- **Core question:** What if this store hadn't changed anything?
- **Template slide count:** 5
- **Visual layout and drawing structure:** two lines, the treated unit and its weighted controls, showing actual fit before and divergence, if any, after the change; then our gap as a thick line among the thin ones of unchanged units, and all units in order

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
