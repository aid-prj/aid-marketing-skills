# SKILL: FW-EXP-011 CUPED v0.1.0

## F1 Header block
FW ID: FW-EXP-011 | Framework: CUPED (Controlled-experiment Using Pre-Experiment Data) | Author credit: Deng, Xu, Kohavi and Walker, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-EXP-011 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/FW-EXP-011/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field CUPED adjustment, validity check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as checking and computing steps.

## F2 Source pin
Pin: Deng, Xu, Kohavi and Walker, WSDM 2013, verified first-hand, locators in Master source-gate. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Metric, experiment, and windows: the experiment as a whole, the outcome metric Y with its analysis unit, numerator and denominator or unit where the metric is a ratio, the experiment window, and the pre-experiment window, all fixed before the adjusted result is read.
Field 2. Covariate and coverage: the covariate X, stated as the same metric measured in the pre-experiment period unless another pre-treatment covariate is justified, the pre-experiment period length, the share of experiment users with pre-experiment data (coverage), the handling of users with no pre-experiment data (a presence indicator covariate with missing values set to a constant), and the correlation rho between X and Y or "not supplied".
Field 3. Theta, stated exactly: the control-variate mean for one group is Ycv = Ybar - theta times Xbar + theta times E(X), equation (3); theta is chosen as theta = cov(Y, X) / var(X), equation (4); the same theta, estimated from the pooled treatment and control population, is used in both groups, and the same functional form is used in both groups for a nonlinear adjustment.
Field 4. Adjusted estimate and variance, stated separately: the unadjusted delta (treatment mean of Y minus control mean of Y), the CUPED delta Delta_cv = Ycv(treatment) - Ycv(control), equation (7), which equals the unadjusted delta minus theta times the treatment minus control difference in the covariate mean, the variance of the adjusted mean var(Ycv) = var(Ybar) times (1 - rho squared), equation (5), and the variance of the adjusted delta var(Delta_cv) = var(Delta) times (1 - rho squared). The expected value of the CUPED delta is the same as the unadjusted delta; CUPED changes precision, not the estimand.
Field 5. Validity, checked before any decision: the covariate satisfies E(X in treatment) = E(X in control); the covariate is not affected by the treatment and is built only from pre-experiment data or from information established before the user triggers the experiment feature; no post-triggering or in-experiment covariate is used; theta and functional form match across groups; for a non-user metric the delta method is combined with the adjustment; and any covariate or coverage fact that fails is named with its effect on the decision.
Field 6. Result and decision: the unadjusted and CUPED estimates each with uncertainty, the variance reduction achieved (rho squared as a share, or "not supplied"), one decision (ship, do not ship, or hold and rerun or extend), and one sentence on what the result does not show, including that the variance reduction at Bing reported in the paper does not guarantee the same reduction for this metric.
Credit line, written exactly as the last line of every output: 出典：Deng, Xu, Kohavi and Walker, "Improving the Sensitivity of Online Controlled Experiments by Utilizing Pre-Experiment Data", Proceedings of the Sixth ACM International Conference on Web Search and Data Mining (WSDM 2013).
<!-- END OUTPUT SPEC -->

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

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: fix metric and windows, choose X and coverage, verify timing, estimate pooled theta, compute adjusted means and delta, compute variances with rho, decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-011-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-011-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
