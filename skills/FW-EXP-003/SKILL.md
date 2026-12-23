# SKILL: FW-EXP-003 Holdouts and Ghost Ads v0.1.0

## F1 Header block

FW ID: FW-EXP-003 | Framework: Holdouts and Ghost Ads | Author credit: Johnson, Lewis and Nubbemeyer (2017), credited in the exact form of the credit line prescribed in the Master's §2S; holdout design elements are secondary, as the credit line itself states | Skill version: v0.1.3 (first skill for this line) | Master: FW-EXP-003 Master v1.0 (settled 2026-12-20), local record internal/fidelity-queue/expansion-work/FW-EXP-003/master.md | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the six field design, validity check, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: ghost ads and predicted ghost ads, Johnson, Lewis and Nubbemeyer, "Ghost Ads: Improving the Economics of Measuring Online Effectiveness", Journal of Marketing Research 54(6), pp.867-884 (2017); text read first hand is the authors' working paper version, February 18, 2016, NBER conference site, 41 pages, verified in the source gate record. Holdout design elements: secondary basis, independent summaries cross checked 2026-12-20, marked secondary in the Master §0 and in the credit line.
- Evidence labels: [A] the pinned primary, [P] named secondary or practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.
- No author verbatim wording is quoted anywhere in this skill or its outputs; every sourced rule is paraphrased.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

<!-- BEGIN OUTPUT SPEC -->
Field 1. Decision question and baseline design: the campaign, the audience, the outcome the decision rests on, and the baseline design chosen (plain holdout reading over all assigned users, substitute ad (PSA) design, intent-to-treat reading, ghost ads, or predicted ghost ads), with the reason for the choice stated from the platform facts.
Field 2. Random assignment and groups: the unit assigned, the assignment moment (before any exposure decision), the split, the eligibility rules applied before assignment, and confirmation that neither the user nor the operator could steer assignment.
Field 3. Counterfactual identification: how the control counterparts of the exposed users are identified. For a plain holdout, the withheld group itself, with no would-be exposure subset claimed. For ghost ads, the would-be impressions logged by the platform's simulated auction for control users. For predicted ghost ads, the prediction method and what it was trained or simulated on. For a substitute ad design, the substitute ad and its delivery terms. A design that cannot identify this set says so and does not borrow a stronger design's name.
Field 4. Primary measure and guardrails: the one primary measure with its numerator, denominator and measurement window, the lift form used (the exposed rate minus the identified control rate, divided by the identified control rate, for the identified subsets, or the assigned group form for a plain holdout reading), plus the guardrail measures that must not get worse. All fixed before the run starts.
Field 5. Validity checks: assignment balance on pre campaign facts, symmetry of the would-be impression logging or prediction between groups (including delivery optimization acting the same way on both sides), contamination (control users seeing the campaign through another route), pre campaign outcomes equal between the compared subsets, and no mid run change to targeting, bidding, or budget rules that touches one side only.
Field 6. Result and decision: the observed lift with its uncertainty, the cost of the design against the substitute ad alternative where relevant, the guardrail results, and one decision, continue, stop, scale, or hold and rerun, plus one sentence on what the result does not show.
Credit line, written exactly as the last line of every output: 出典：Johnson, Lewis and Nubbemeyer (2017) "Ghost Ads: Improving the Economics of Measuring Online Effectiveness", Journal of Marketing Research 54(6), pp.867-884. Holdout design elements are marked secondary in Master §0.
<!-- END OUTPUT SPEC -->

The six fields are produced in the block's order, inside layer ②, and the credit line is the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never shown in an output)

- INV1. Is the design named correctly: ghost or predicted ghost only where would-be impressions were logged or validly predicted, plain holdout where they were not?
- INV2. Was assignment random, before exposure, and unsteerable by user or operator?
- INV3. Are the compared subsets defined symmetrically (exposed against identified would-be exposed, or all assigned against all assigned), with no post assignment selection?
- INV4. Were the primary measure, its window, the lift form, and the guardrails fixed before any result was seen, and does the lift form match the design?
- INV5. Do the validity checks pass: assignment balance, logging or prediction symmetry with balance checks where predicted, no contamination, pre campaign outcomes equal, no mid run change touching one side only?
- INV6. If a substitute ad design was used, was delivery free of per ad optimization, and were its cost and bias risk recorded?
- INV7. Does the decision match the identification's strength: an unidentified, contaminated, or unchecked comparison is held, never reported as a lift?

Each item is answered yes or no against the finished output. Any "no" changes the affected decision to hold, or voids the reading, per the Master. The run of this check is recorded through the F9 gate, never printed inside an output. Per the F4 amendment (prevention pack section G, S5), this list is run and recorded with the build; it is never reproduced in a reader facing output.

## F5 Exclusions (named; from the Master, §13.3)

- Any single platform's product implementation (a named lift product, its console settings, its minimum spend or duration thresholds): a product may be the instrument; its settings are never framework rules.
- Attributed conversion reporting (last click, view through, or platform attribution of any kind) presented as measurement: attribution counts outcomes near ads; it identifies no counterfactual.
- Comparing exposed users with all unexposed users as if that were a ghost or holdout reading: that comparison credits the platform's selection to the ad.
- Substitute ad designs under per ad performance optimized delivery, presented as valid.
- Post assignment selection of control users (by clicks, visits, or any later behaviour): the ghost log is written at serving time, before outcomes.
- Using a lift figure from one campaign, audience, or window as the expected lift of another.
- Inventing platform capability (logging, prediction, split control) to complete field 1 or field 3: not supplied means held.
- Estimator rescalings beyond the field 4 lift form, geographic holdouts, and in flight frequency or creative effects are on the Master's §13.2 HOLD register and are not produced by this skill.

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

Line specific notes: D9 binds on the F5 list, above all platform product implementations and attributed conversion reporting. D18 binds on the holdout / ghost ads boundary: the design choice and the measurement technique are never blurred, and a platform product is never the framework. D10 and D11 bind on the six F3 fields in order. D17 binds on any scale decision: it needs fields 1 to 5 complete and field 5 passing. D19 binds on platform capability: a logging or prediction capability is stated only where the case sheet states it.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers, each a case fact the point needs; no evidence tags or rule numbers; never claims more than ②.
- ② Framework output: the six F3 fields in order, then the credit line character exact as the last element.
- ③ Plain-explanation block: the fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, names nothing ② left unknown as if known, and its next steps are design, checking, and evidence gathering steps inside this framework's scope (establish the platform's logging fact, write the design down, check the balance counts), never a scaling the comparison has not supported and never a marketing tactic.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in the same sentence at first use. Preferred plain wording from Master §15d: 広告を見せないことにした人たち (holdout group), 「本当なら見せていたはず」と記録だけ残すやり方 (ghost logging, always with the record keeping stated), 広告のおかげで増えた割合 (lift). Trap words: 設計 in a reader layer is written as 段取り or 進め方 where it means a plan; 離脱 is never used in a reader layer, the event is written out.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all seven items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, number caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A], [P], [AID]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, gate language, and builder commentary never appear in reader facing output (①, ②, ③). Inside ②, elements are named by their plain labels, not their IDs.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7 order)

1. Field 1: campaign, audience, outcome, candidate designs. Establish the platform facts first: direct would-be impression logging, prediction from a simulated auction, or neither; and whether delivery is optimized per ad.
2. Choose the design by those facts (ghost, then predicted ghost, then plain holdout reading, then substitute ad only where delivery is not optimized per ad) and record the reason. Never choose by a product's name.
3. Field 2: unit, assignment moment, split, eligibility before assignment, unsteerability.
4. Field 3: how the control counterparts are identified, in the form for the chosen design. A design that cannot identify them says so and borrows no stronger name.
5. Field 4: primary measure with numerator, denominator, window, the lift form matching the design, at least one guardrail, all fixed before the run.
6. Run the flight with no mid run change touching one side only.
7. Field 5: assignment balance, logging or prediction symmetry with balance checks where predicted, contamination, pre campaign outcome equality, mid run changes. Any failure voids the lift.
8. Field 6: lift with uncertainty, design cost against the substitute ad alternative where relevant, guardrails, one decision (continue, stop, scale, or hold and rerun), and what the result does not show.
Missing input rule: an unfilled field is written "not supplied" and every dependent field is held. If field 3's identification cannot be stated, no lift figure exists.

## Elements (labels and definitions carried from the Master §3)

Random assignment; holdout (withheld group); exposed treatment subset; ghost ads; predicted ghost ads; substitute ad (PSA) design; delivery optimization symmetry; lift on identified subsets. Definitions, evidence needs, and missing input actions are as recorded in the Master §3 table, which is the record.

## Changelog

- v0.1.0 (2026-12-20): first skill for FW-EXP-003, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block by script and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-EXP-003-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 2, of which 2 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-EXP-003-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
