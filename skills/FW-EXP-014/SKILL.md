# SKILL: FW-EXP-014 Difference-in-Differences v0.1.3

## F1 Header block
FW ID: FW-EXP-014 | Framework: Difference-in-Differences, including staggered DiD | Author credit: Card and Krueger; Goodman-Bacon; Callaway and Sant'Anna; Sun and Abraham, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-EXP-014 Master v1.0 (2026-12-20), local internal/fidelity-queue/expansion-work/FW-EXP-014/master.md | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field DiD design, estimator selection, and claim, hold, or reject decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as checking and evidence steps.

## F2 Source pin
Pin: Card and Krueger 1994 (American Economic Review); Goodman-Bacon 2021, Callaway and Sant'Anna 2021, Sun and Abraham 2021 (Journal of Econometrics 225(2)), verified first-hand via public web text, cross-checked, in Master source-gate. Labels: [A] primary, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Design classification: single timing (one treatment date for all treated units) or staggered adoption (units first treated at different times, treatment absorbing unless stated otherwise), the treated group, the comparison group (never treated or not yet treated), the unit of assignment, and the outcome with its unit and measurement window.
Field 2. Data and identifying assumptions: pre and post outcome values or panel structure for treated and comparison groups; the parallel trends assumption stated for this case (without treatment, the treated group would have followed the comparison group's trend); pre-treatment trend evidence reported as a diagnostic only, never as proof; no anticipation stated or flagged; spillover and composition change checked or marked not supplied.
Field 3. Estimand: the average treatment effect on the treated for the stated outcome and window; in the single timing case the 2x2 contrast (treated post minus treated pre) minus (comparison post minus comparison pre); in the staggered case the group-time effects ATT(g,t) for each cohort g and time t, or cohort by relative time effects, with the aggregation weights stated before any headline number.
Field 4. Estimator selection: single timing uses the 2x2 contrast or its regression equivalent; staggered adoption uses a heterogeneity robust estimator (Callaway and Sant'Anna group-time estimation or Sun and Abraham interaction weighting, named with its control group); plain two-way fixed effects is never reported as the headline effect under staggered adoption unless treatment effects are shown constant and the Goodman-Bacon decomposition is reported, and an already treated group is never used as a clean comparison group.
Field 5. Computation and diagnostics: every number traced to the case facts or a shown derivation, the weights behind any aggregated staggered estimate, pre-treatment trend figures, the Goodman-Bacon decomposition result where a two-way fixed effects number is shown at all, uncertainty or "not supplied", and clustering at the assignment level or "not supplied".
Field 6. Result and decision: one decision (claim the effect as stated, hold pending named evidence, or reject the causal claim), the estimate with its estimand and window, and one sentence on what the result does not show, including that parallel trends is untestable and the estimate is conditional on the comparison group and window used.
Credit line, written exactly as the last line of every output: 出典：Card and Krueger (1994); Goodman-Bacon (2021); Callaway and Sant'Anna (2021); Sun and Abraham (2021), Difference-in-Differences and staggered adoption designs, Journal of Econometrics and American Economic Review.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- DD1. Is the design classified, with groups, timing, outcome, and window stated?
- DD2. Is parallel trends stated for this case as untestable, with pre trends as diagnostics only?
- DD3. Are anticipation, spillover, and composition checked or marked not supplied?
- DD4. Is the estimand the ATT, with the 2x2 formula or group-time effects and stated weights?
- DD5. Under staggered adoption, is the headline a heterogeneity robust estimator with clean controls, never plain TWFE and never an already treated control?
- DD6. Is every number traced or derived in view, with uncertainty and clustering reported or marked not supplied?
- DD7. Does the decision match the diagnostics, holding or rejecting where pre trends diverge?

## F5 Exclusions
Before and after comparisons as causal claims; post-treatment level differences as effects; plain TWFE as headline under staggered adoption without the Field 4 conditions; already treated units as clean controls; regression discontinuity, instrumental variables, synthetic control, and matching as substitutes; pre-trend similarity as proof; invented standard errors, weights, or pre-period data.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or a reject is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any claim decision, D19 on every number (must trace to case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 変化の差の比べ方, 変えなかったら同じ動きだったという前提, 始める時期がずれること.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited. Local only in this lane; Drive custody owed.

## Procedure
Master section 7 order: classify, assemble values and pre trends, state estimand and weights, select estimator by timing, compute with diagnostics, decide claim, hold, or reject.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-014-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.0, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-014-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
