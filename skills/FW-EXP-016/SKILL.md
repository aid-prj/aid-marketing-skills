# SKILL: FW-EXP-016 Uplift Modeling v0.1.0

## F1 Header block
FW ID: FW-EXP-016 | Framework: Uplift Modeling | Author credit: Radcliffe; Kane, Lo and Zheng; Künzel, Sekhon, Bickel and Yu, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-EXP-016 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/FW-EXP-016/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Uplift Modeling design, evaluation, and targeting decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as design, evaluation, and checking steps.

## F2 Source pin
Pin: Radcliffe (2007) and Radcliffe and Surry (2011), held PDFs; Künzel et al. (2019), authors' arXiv version of the PNAS paper, held; Kane et al. authors' presentation (2011), held. [SECONDARY] four segment names and Kane, Lo and Zheng (2014) journal record, cross-checked, never quoted. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Treatment, outcome, and experiment basis: the treatment (the marketing action being decided), the outcome with numerator, denominator, and measurement window fixed before scoring, and the randomized experiment the scores come from (treated and randomized control groups, assignment record, and the share treated). No randomized control, no uplift model: a response model alone never substitutes.
Field 2. Uplift estimand, stated per person or segment: the predicted difference P(outcome | treatment) minus P(outcome | no treatment) for that person or segment, equivalently the conditional average treatment effect for the segment, never the treated response probability alone. Individual uplift is never observed, because no person is both treated and untreated, so every score is an estimate over a segment, with its uncertainty or "not supplied".
Field 3. Model route, named and justified: one of (a) the two-model route (separate treated and control models, predictions subtracted, with the warning that neither fit targets the difference and their errors combine), (b) a single model with treatment interactions in the Lo form (scored as the treated score minus the untreated score for the same person), (c) a direct uplift method that fits the difference itself (for example modified-split uplift trees), or (d) a meta-learner in the Künzel et al. form (S-learner: one model with treatment as an input, differenced by switching the treatment indicator; T-learner: separate response models, differenced; X-learner: response models, then imputed effects for each group fitted separately and combined with a weight). The route, base learner, and pre-treatment variables only are stated; any post-treatment variable in the inputs fails this field.
Field 4. Segment reading, using the four segment taxonomy as a reading aid only: persuadables (respond only if treated, positive uplift, the only segment that creates incremental outcomes), sure things (respond either way, uplift near zero, treatment spend wasted on them), lost causes (respond neither way, uplift near zero, treatment spend wasted on them), and do-not-disturbs, also called sleeping dogs (respond if untreated but less if treated, negative uplift, treatment destroys outcomes). Segment membership is latent and never claimed for an individual; the output ranks by predicted uplift and reports segment shares only as model estimates.
Field 5. Evaluation by Qini on held-out randomized data: the Qini curve and at least one Qini coefficient (Q, q0, or Qc, with the one used named), computed on held-out data with both treated and control records, against the random targeting diagonal, plus the overall treated minus control difference as the ceiling reference. Accuracy, response rate, or gains on treated records alone are never an uplift evaluation. If held-out randomized data or a Qini value is not supplied, the model is unevaluated and no targeting decision is made from it.
Field 6. Targeting decision and limits: who to treat (the highest predicted uplift groups, up to the share where cumulative incremental outcomes stop rising), who not to treat (predicted uplift at or below zero, and every predicted negative uplift group, named as do-not-disturb protection), one decision (target as ranked, target a smaller share, or hold and rerun the experiment), the retained randomized holdout for the next run, and one sentence on what the scores do not show, including that segment membership for any individual is unobserved and that the estimate is conditional on the treatment, outcome window, and population of the experiment it was built on.
Credit line, written exactly as the last line of every output: 出典：Radcliffe, "Using Control Groups to Target on Predicted Lift: Building and Assessing Uplift Models", Direct Marketing Analytics Journal 1 (2007), pp. 14-21; Kane, Lo and Zheng, "Mining for the Truly Responsive Customers and Prospects Using True-Lift Modeling: Comparison of New and Existing Methods", Journal of Marketing Analytics 2(4) (2014), pp. 218-238; Künzel, Sekhon, Bickel and Yu, "Metalearners for Estimating Heterogeneous Treatment Effects Using Machine Learning", Proceedings of the National Academy of Sciences 116(10) (2019), pp. 4156-4165.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- UP1. Is uplift defined as treated minus control probability, never as response?
- UP2. Is the randomized treated and control basis verified, or the output held?
- UP3. Are outcome, window, and sign convention fixed before scoring, with pre-treatment variables only?
- UP4. Is the model route named from the Master's route set and justified, with its limit stated?
- UP5. Are the four segments read as segment estimates only, never as individual labels?
- UP6. Is evaluation by Qini on held-out randomized data, or the model recorded unevaluated with no targeting decision?
- UP7. Are predicted negative uplift groups excluded, the treat share set at or before the Qini peak, and a randomized holdout retained?

## F5 Exclusions
Response or propensity models as uplift; campaign-level lift, ITT, or ATT as a targeting score (FW-EXP-007); targeting on churn risk alone; accuracy or treated gains as evaluation; post-treatment variables as inputs; individual segment membership claims; vendor tools and platform surfaces; invented Qini values, segment shares, or effect sizes.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any targeting decision, D19 on every rate and Qini value (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 案内のおかげで増える割合, くじ引きで分けた比べる相手, 上から順に案内したときの増えた分.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix treatment, outcome, window and verify randomization, state estimand and sign, choose route, fit on both groups, read segments as estimates, evaluate by held-out Qini, decide and retain a holdout.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-016-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-016-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
