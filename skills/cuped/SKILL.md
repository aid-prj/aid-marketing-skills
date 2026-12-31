---
name: cuped
version: "0.1.6"
description: "Make an A/B test more precise with data from before it began, by the CUPED method of Deng, Xu, Kohavi and Walker. Use when an experiment has past data for the same users and the result is too noisy."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# CUPED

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
Canonical slug: cuped | Framework: CUPED (Controlled-experiment Using Pre-Experiment Data) | Author credit: Deng, Xu, Kohavi and Walker, in the exact credit line at F3 | Skill version: v0.1.6 | Master: cuped Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field CUPED adjustment, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as checking and computing steps.

## F2 Source pin
Pin: Deng, Xu, Kohavi and Walker, WSDM 2013, verified first-hand, locators in Master source-gate. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **CUPED** (`cuped`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Make an A/B test more precise with data from before it began, by the CUPED method of Deng, Xu, Kohavi and Walker. Use when an experiment has past data for the same users and...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Metric, experiment, and windows: the experiment as a whole, the outcome metric Y with its analysis unit, numerator and denominator or unit where the metric is a ratio, the experiment window, and the pre-experiment window, all fixed before the adjusted result is read.
Field 2. Covariate and coverage: the covariate X, stated as the same metric measured in the pre-experiment period unless another pre-treatment covariate is justified, the pre-experiment period length, the share of experiment users with pre-experiment data (coverage), the handling of users with no pre-experiment data (a presence indicator covariate with missing values set to a constant), and the correlation rho between X and Y or "not supplied".
Field 3. Theta, stated exactly: the control-variate mean for one group is Ycv = Ybar - theta times Xbar + theta times E(X), equation (3); theta is chosen as theta = cov(Y, X) / var(X), equation (4); the same theta, estimated from the pooled treatment and control population, is used in both groups, and the same functional form is used in both groups for a nonlinear adjustment.
Field 4. Adjusted estimate and variance, stated separately: the unadjusted delta (treatment mean of Y minus control mean of Y), the CUPED delta Delta_cv = Ycv(treatment) - Ycv(control), equation (7), which equals the unadjusted delta minus theta times the treatment minus control difference in the covariate mean, the variance of the adjusted mean var(Ycv) = var(Ybar) times (1 - rho squared), equation (5), and the variance of the adjusted delta var(Delta_cv) = var(Delta) times (1 - rho squared). The expected value of the CUPED delta is the same as the unadjusted delta; CUPED changes precision, not the estimand.
Field 5. Validity, checked before any decision: the covariate satisfies E(X in treatment) = E(X in control); the covariate is not affected by the treatment and is built only from pre-experiment data or from information established before the user triggers the experiment feature; no post-triggering or in-experiment covariate is used; theta and functional form match across groups; for a non-user metric the delta method is combined with the adjustment; and any covariate or coverage fact that fails is named with its effect on the decision.
Field 6. Result and decision: the unadjusted and CUPED estimates each with uncertainty, the variance reduction achieved (rho squared as a share, or "not supplied"), one decision (ship, do not ship, or hold and rerun or extend), and one sentence on what the result does not show, including that the variance reduction at Bing reported in the paper does not guarantee the same reduction for this metric.
Credit line, written exactly as the last line of every output: 出典：Deng, Xu, Kohavi and Walker, "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data", Proceedings of the Sixth ACM International Conference on Web Search and Data Mining (WSDM 2013).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CU1. Is X built only from pre-experiment or pre-triggering data and unaffected by treatment, with E(X treatment) = E(X control)?
- CU2. Is theta = cov(Y, X) / var(X), one pooled theta and one functional form for both groups?
- CU3. Is each adjusted mean computed by equation (3) and Delta_cv by equation (7)?
- CU4. Is the variance stated by equation (5) and its delta form, with rho and coverage stated or marked not supplied?
- CU5. Is the missing pre data handling stated (presence indicator, constant fill)?
- CU6. Is the expected value unchanged, with no effect size claim added by the adjustment?
- CU7. Does the decision match validity, rho, coverage, and uncertainty, holding where they fail?

## F5 Exclusions
Covariates affected by treatment or measured after triggering; in-experiment covariates as pre-experiment ones; per group thetas or functional forms; invented rho, coverage, or variance figures; ANCOVA or semiparametric assumptions as CUPED requirements; stratification as a different estimate for a categorical covariate; platform product names, interfaces, defaults; Bing percentages as a guarantee.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or a refusal to adjust is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any ship decision, D19 on every number (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: ばらつき, 実験の前の数字, 前と今の連動の強さ.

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
Master section 7 order: fix metric and windows, choose X and coverage, verify timing, estimate pooled theta, compute adjusted means and delta, compute variances with rho, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `cuped` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** CUPED (less noise with earlier data) / CUPED（前の数字で、ぶれを減らす）
- **Subject:** Testing by comparing
- **Core question:** People differ so much that you can't see the effect?
- **Template slide count:** 5
- **Visual layout and drawing structure:** one dot for each member, before across and during up, with the line the past predicts and the short distances left over; then the same gap twice on one scale, wide as counted and narrow with the past taken off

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
