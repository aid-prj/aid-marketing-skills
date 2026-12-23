---
name: fw-exp-015-sequential-testing
description: "Plan a test you may look at any time without fooling yourself, with the always-valid p-values of Johari, Koomen, Pekelis and Walsh. Use when people keep checking an A/B test early."
---

# SKILL: FW-EXP-015 Sequential Testing and Always-Valid P-Values (mSPRT) v0.1.0

## F1 Header block
FW ID: FW-EXP-015 | Framework: Sequential Testing and Always-Valid P-Values (mSPRT) | Author credit: Johari, Koomen, Pekelis and Walsh, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-EXP-015 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field sequential testing design, look-by-look computation, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design and checking steps.

## F2 Source pin
Pin: Johari, Pekelis and Walsh, arXiv:1512.04922, verified first-hand (published as Johari, Koomen, Pekelis and Walsh, Operations Research 70(3), 2022), equations and pages in Master source-gate. Labels: [A] primary, [AID] local design. The Gaussian closed form and group-sequential background are marked SECONDARY in the Master. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Question, streams, and outcome: the experiment, the null hypothesis (no effect, theta = 0) and the alternative (theta not 0), the streams compared, the single outcome counted the same way in both streams, and the effect measure (difference in means or in conversion rates).
Field 2. Design fixed before data: alpha; the mixing distribution H over effect sizes, in the normal case its variance tau^2 and the basis for it in the effect sizes considered plausible before the run; the data model (single-parameter exponential family, two-stream normal with known common variance, or two-stream Bernoulli under the paper's asymptotic form); the truncation cap if one is set, or "no cap set"; and the decision rule, stop and reject the first time the mixture likelihood ratio reaches 1/alpha.
Field 3. At the current look, computed by the stated formulas only: observations per stream, the observed effect (sample average or difference D), the variance V of that effect estimate, the mixture likelihood ratio Lambda = integral over Theta of (f_theta(s_n) / f_theta0(s_n))^n dH(theta), which for normal data with H = N(0, tau^2) is Lambda = sqrt(V / (V + tau^2)) times exp(tau^2 D^2 / (2 V (V + tau^2))), and the always valid p-value, the smallest value of 1/Lambda seen at any look so far (it never rises). An ordinary fixed-horizon p-value is never reported as this test's p-value.
Field 4. Validity conditions, checked at this look: observations independent within and across streams; group assignment and outcome definition unchanged since the start; alpha and H unchanged since they were fixed; no data excluded after seeing results. Any failed condition is named and the run's readings are marked not valid until it is resolved.
Field 5. Alternatives kept separate, named and not used: a fixed-horizon test (valid only at its one planned sample size, never at a peek); a group-sequential design with alpha spending or O'Brien-Fleming boundaries (a planned set of looks with a planned maximum sample size; a different design that yields no always valid p-value). Neither is merged with, substituted for, or averaged into the mixture likelihood ratio.
Field 6. Decision and limits: one decision (reject and ship, continue collecting, or stop at the cap as inconclusive), the current always valid p-value and Lambda against the 1/alpha threshold, and one sentence on what the result does not show, including that failing to reject is not proof of no effect (the test never accepts the null in finite time) and that validity is bought with power and run time compared with a fixed-horizon test at its planned size.
Credit line, written exactly as the last line of every output: 出典：Johari, Koomen, Pekelis and Walsh, "Always Valid Inference: Continuous Monitoring of A/B Tests", Operations Research 70(3), 2022 (arXiv:1512.04922).
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- MS1. Were alpha and the mixing distribution H (tau^2 in the normal case) fixed before data, with the tau^2 basis stated?
- MS2. Is Lambda computed by the mixture formula as stated in Field 3, and by nothing else?
- MS3. Is the always valid p-value the running minimum of 1/Lambda over all looks so far?
- MS4. Is rejection claimed only where Lambda first reached 1/alpha?
- MS5. Is every ordinary fixed-horizon p-value kept out of the decision and out of the report as this test's result?
- MS6. Are group-sequential methods (alpha spending, O'Brien-Fleming) named only as the separate Field 5 alternative, never merged into the computation?
- MS7. Does the decision match the threshold and cap state, with the power and run-time cost and the no-acceptance property stated?

## F5 Exclusions
Ordinary fixed-horizon p-values at peeks; group-sequential designs, alpha spending, and O'Brien-Fleming or Pocock boundaries inside the computation; the simple SPRT against one point alternative; Bayesian posterior probabilities and Bayes factors as the decision statistic; mid-run refitting of alpha, H, outcome, or groups; an inconclusive capped run relabelled as proof of no effect; invented thresholds, baselines, or power figures; platform product names and dashboard defaults.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or an inconclusive close is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any reject decision, D19 on every number (must trace to case sheet or a shown derivation from the Field 3 formulas).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 何度見ても間違えにくい確かさの数字, ありそうな効果の大きさをまとめて平均すること.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix question and streams, fix alpha, H, model, and cap before data, compute Lambda and the running-minimum p-value at each look by the stated formulas, check validity conditions, keep alternatives separate, decide at the threshold or close at the cap as inconclusive.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
