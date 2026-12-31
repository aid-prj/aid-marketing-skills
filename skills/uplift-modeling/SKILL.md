---
name: uplift-modeling
version: "0.1.6"
description: "Find who buys because of a contact and who would buy anyway, with uplift models. Use when choosing whom to send coupons or calls, if data from a randomised campaign exist."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Uplift Modeling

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
Canonical slug: uplift-modeling | Framework: Uplift Modeling | Author credit: Radcliffe; Kane, Lo and Zheng; Künzel, Sekhon, Bickel and Yu, in the exact credit line at F3 | Skill version: v0.1.6 | Master: uplift-modeling Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Uplift Modeling design, evaluation, and targeting decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design, evaluation, and checking steps.

## F2 Source pin
Pin: Radcliffe (2007) and Radcliffe and Surry (2011), held PDFs; Künzel et al. (2019), authors' arXiv version of the PNAS paper, held; Kane et al. authors' presentation (2011), held. [SECONDARY] four segment names and Kane, Lo and Zheng (2014) journal record, cross-checked, never quoted. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Uplift Modeling** (`uplift-modeling`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Find who buys because of a contact and who would buy anyway, with uplift models. Use when choosing whom to send coupons or calls, if data from a randomised campaign exist):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Treatment, outcome, and experiment basis: the treatment (the marketing action being decided), the outcome with numerator, denominator, and measurement window fixed before scoring, and the randomized experiment the scores come from (treated and randomized control groups, assignment record, and the share treated). No randomized control, no uplift model: a response model alone never substitutes.
Field 2. Uplift estimand, stated per person or segment: the predicted difference P(outcome | treatment) minus P(outcome | no treatment) for that person or segment, equivalently the conditional average treatment effect for the segment, never the treated response probability alone. Individual uplift is never observed, because no person is both treated and untreated, so every score is an estimate over a segment, with its uncertainty or "not supplied".
Field 3. Model route, named and justified: one of (a) the two-model route (separate treated and control models, predictions subtracted, with the warning that neither fit targets the difference and their errors combine), (b) a single model with treatment interactions in the Lo form (scored as the treated score minus the untreated score for the same person), (c) a direct uplift method that fits the difference itself (for example modified-split uplift trees), or (d) a meta-learner in the Künzel et al. form (S-learner: one model with treatment as an input, differenced by switching the treatment indicator; T-learner: separate response models, differenced; X-learner: response models, then imputed effects for each group fitted separately and combined with a weight). The route, base learner, and pre-treatment variables only are stated; any post-treatment variable in the inputs fails this field.
Field 4. Segment reading, using the four segment taxonomy as a reading aid only: persuadables (respond only if treated, positive uplift, the only segment that creates incremental outcomes), sure things (respond either way, uplift near zero, treatment spend wasted on them), lost causes (respond neither way, uplift near zero, treatment spend wasted on them), and do-not-disturbs, also called sleeping dogs (respond if untreated but less if treated, negative uplift, treatment destroys outcomes). Segment membership is latent and never claimed for an individual; the output ranks by predicted uplift and reports segment shares only as model estimates.
Field 5. Evaluation by Qini on held-out randomized data: the Qini curve and at least one Qini coefficient (Q, q0, or Qc, with the one used named), computed on held-out data with both treated and control records, against the random targeting diagonal, plus the overall treated minus control difference as the ceiling reference. Accuracy, response rate, or gains on treated records alone are never an uplift evaluation. If held-out randomized data or a Qini value is not supplied, the model is unevaluated and no targeting decision is made from it.
Field 6. Targeting decision and limits: who to treat (the highest predicted uplift groups, up to the share where cumulative incremental outcomes stop rising), who not to treat (predicted uplift at or below zero, and every predicted negative uplift group, named as do-not-disturb protection), one decision (target as ranked, target a smaller share, or hold and rerun the experiment), the retained randomized holdout for the next run, and one sentence on what the scores do not show, including that segment membership for any individual is unobserved and that the estimate is conditional on the treatment, outcome window, and population of the experiment it was built on.
Credit line, written exactly as the last line of every output: 出典：Radcliffe, "Using Control Groups to Target on Predicted Lift: Building and Assessing Uplift Models", Direct Marketing Analytics Journal 1 (2007), pp. 14-21; Kane, Lo and Zheng, "Mining for the Truly Responsive Customers and Prospects Using True-Lift Modeling: Comparison of New and Existing Methods", Journal of Marketing Analytics 2(4) (2014), pp. 218-238; Künzel, Sekhon, Bickel and Yu, "Metalearners for Estimating Heterogeneous Treatment Effects Using Machine Learning", Proceedings of the National Academy of Sciences 116(10) (2019), pp. 4156-4165.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- UP1. Is uplift defined as treated minus control probability, never as response?
- UP2. Is the randomized treated and control basis verified, or the output held?
- UP3. Are outcome, window, and sign convention fixed before scoring, with pre-treatment variables only?
- UP4. Is the model route named from the Master's route set and justified, with its limit stated?
- UP5. Are the four segments read as segment estimates only, never as individual labels?
- UP6. Is evaluation by Qini on held-out randomized data, or the model recorded unevaluated with no targeting decision?
- UP7. Are predicted negative uplift groups excluded, the treat share set at or before the Qini peak, and a randomized holdout retained?

## F5 Exclusions
Response or propensity models as uplift; campaign-level lift, ITT, or ATT as a targeting score (uplift-modeling); targeting on churn risk alone; accuracy or treated gains as evaluation; post-treatment variables as inputs; individual segment membership claims; vendor tools and platform surfaces; invented Qini values, segment shares, or effect sizes.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any targeting decision, D19 on every rate and Qini value (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 案内のおかげで増える割合, くじ引きで分けた比べる相手, 上から順に案内したときの増えた分.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix treatment, outcome, window and verify randomization, state estimand and sign, choose route, fit on both groups, read segments as estimates, evaluate by held-out Qini, decide and retain a holdout.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `uplift-modeling` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** Uplift modeling / アップリフトモデリング
- **Subject:** Testing by comparing
- **Core question:** Who buys because we wrote, and who would anyway?
- **Template slide count:** 5
- **Visual layout and drawing structure:** for each kind of customer a ring (didn't get it) and a dot (got it) on one scale, the distance is the gap; then extra orders added up as more of the list gets it, against the straight line of a random choice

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
