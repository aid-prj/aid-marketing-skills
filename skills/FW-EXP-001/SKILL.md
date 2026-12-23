# SKILL: FW-EXP-001 A-B Testing and Randomized Controlled Trials (RCTs) v0.1.0

## F1 Header block

FW ID: FW-EXP-001 | Framework: A-B Testing and Randomized Controlled Trials (RCTs) | Author credit: no single author; this is a standard method held on a secondary basis, credited in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.3 (first skill for this line) | Master: FW-EXP-001 Master v1.0 (settled 2026-12-20), local record internal/fidelity-queue/expansion-work/FW-EXP-001/master.md, Drive Doc ID recorded with the build after upload | Master template of record: Framework Study Master v1.4 (the Framework Study Master template).

Scope statement (on the skill's face): this skill produces only the Master's own output, the six field experiment design, validity check, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: secondary basis only, as recorded on the face of the Master §0. Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments (2020) as the standard practitioner reference for online controlled experiments; Fisher's randomization principles as lineage; RCT design summaries covering random allocation, control group, power, and intention to treat; online experiment design summaries covering metrics fixed in advance, guardrails, randomization unit, and sample ratio checks. All retrieved and cross checked 2026-12-20.
- No primary author text is held. No rule in this skill is marked as an author's own statement, and no author verbatim wording is quoted anywhere.
- Evidence labels: [P] named secondary or practitioner material, [AID] local design choice. Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), never filled in.
- A verbatim quote is never used in this skill's operative text or outputs, so no quote rule binds on this run.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

<!-- BEGIN OUTPUT SPEC -->
Field 1. Decision question and hypothesis: the change, the unit, the outcome it is expected to move, and the expected direction. One change only.
Field 2. Arms and the one change: control (A) is the current version, treatment (B) is the same version with the one change named in field 1, and everything else is held the same for both groups, including period, audience and price unless price is the one change.
Field 3. Primary measure and guardrails: the one primary measure the decision rests on, with its numerator, denominator and measurement window, plus the guardrail measures that must not get worse. All fixed before the run starts.
Field 4. Design numbers fixed before the run: the split between groups, the smallest difference worth acting on, the sample size or run length that follows from it, the stopping rule, and the significance and power choices used, or "not supplied" where a choice was not made.
Field 5. Validity checks: random assignment actually happened as designed (including the observed split against the designed split), exposures and outcomes were logged for both groups, no unit was exposed to both versions in a way that contaminates the comparison, and nothing else changed mid run that affects one group only.
Field 6. Result and decision: the observed difference with its uncertainty, the guardrail results, and one decision, adopt, do not adopt, or hold and rerun, plus one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：A-B Testing and Randomized Controlled Trials (RCTs) は特定の著者の単独著作ではなく、ランダム割付による比較実験の標準手法として複数の二次資料に基づく（Master §0 参照）。
<!-- END OUTPUT SPEC -->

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

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([P], [AID]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs.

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

- v0.1.0 (2026-12-20): first skill for FW-EXP-001, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-001-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 2, of which 2 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-001-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
