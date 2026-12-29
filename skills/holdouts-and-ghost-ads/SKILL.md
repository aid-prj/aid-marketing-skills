---
name: holdouts-and-ghost-ads
legacy_id: holdouts-and-ghost-ads
version: "0.1.9"
description: "Measure what ads add by keeping a random group from seeing them and logging who would have seen them, after Johnson, Lewis and Nubbemeyer. Use for retargeting or display ads on a platform that can record ghost ads."
---

# Holdouts and Ghost Ads

## F1 Header block

Skill slug: holdouts-and-ghost-ads | Framework: Holdouts and Ghost Ads | Author credit: Johnson, Lewis and Nubbemeyer (2017), credited in the exact form of the credit line prescribed in the Master's §2S; holdout design elements are secondary, as the credit line itself states | Skill version: v0.1.9 | Master: holdouts-and-ghost-ads Master v1.0 (settled 2026-12-20), local record a working file | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the six field design, validity check, and decision specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container, it is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as design, checking, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: ghost ads and predicted ghost ads, Johnson, Lewis and Nubbemeyer, "Ghost Ads: Improving the Economics of Measuring Online Effectiveness", Journal of Marketing Research 54(6), pp.867-884 (2017); text read first hand is the authors' working paper version, February 18, 2016, NBER conference site, 41 pages, verified in the source gate record. Holdout design elements: secondary basis, independent summaries cross checked 2026-12-20, marked secondary in the Master §0 and in the credit line.
- Evidence labels: [A] the pinned primary, [P] named secondary or practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.
- No author verbatim wording is quoted anywhere in this skill or its outputs; every sourced rule is paraphrased.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Holdouts and Ghost Ads** (`holdouts-and-ghost-ads`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure what ads add by keeping a random group from seeing them and logging who would have seen them, after Johnson, Lewis and Nubbemeyer. Use for retargeting or display ads on...):

1. **Verified baseline metric distribution and variance**: Historical daily/weekly outcome series, mean, standard deviation, and seasonality for the target metric and unit of randomization (last 90+ days).
2. **Minimum detectable effect (MDE) and business materiality threshold**: Confirmed smallest lift that would actually change the spend or product decision, tied to unit economics (current cycle).
3. **Randomization unit, traffic volume, and contamination check**: Verified eligible sample size, cluster/geo structure, and interference or spillover risks (checked within 30 days).
4. **Data-pipeline and instrumentation integrity**: Confirmed event logging, holdout/control isolation, and historical A/A or pre-period balance check (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (baseline variance and power/MDE calculation, randomization/spillover audit, and pre-period instrumentation verification). Never fabricate assumptions or output a final recommendation on unverified premises.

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
- Terminal output check (Dual-Mode): the filled 6-field holdout/ghost-ad design is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual is requested and rendering is available, verify readability, zero clipping/overlap, `#FFFFFF` background, `#111111` text, and single `#C62128` red accent.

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

- v0.1.0 (2026-12-20): first skill for holdouts-and-ghost-ads, built against Master v1.0 (settled 2026-12-20) under the prevention pack. F3 spliced from the Master's §2S block by script and verified by extraction comparison at Gate 1; F4 is the Master's §13.1 list, run and recorded with the build and never shown in outputs, per the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the AID 249-framework slide template (5 slides).

## Terminal output: Dual-Mode Markdown Default + Optional Framework Slide Image (PNG) / 最終出力：Markdown標準出力＋任意フレームワーク画像（PNG）

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Mode):** A run of `holdouts-and-ghost-ads` is **complete** once the filled 6-field experimental design and validity check are delivered in copy-pasteable Japanese Markdown.
- **Optional PNG Export:** Render the filled framework template below as a `PNG` image file only when requested for slides and rendering is available in the runtime. Never block measurement work on PNG rendering.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Holdouts and ghost ads / ホールドアウトとゴースト広告
- **Subject:** Testing by comparing
- **Core question:** People saw our ad. Who do we compare them with?
- **Template slide count:** 5
- **Visual layout and drawing structure:** two groups of people as dots, each with a frame round those who count (saw the ad; would have seen it), a red two-way arrow 'compare' between the frames; then three bars, and the piece that sticks out is what the ad added

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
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
Source: holdouts-and-ghost-ads Master v1.0 (source-file ID `1-VgPMSpuqgKJ-Yk0KGctlmScjgjeG1zfZUnsTYXlwLg`), reproduced verbatim in original wording and order:

## **14 Fidelity test pack (written first, from the first hand source; stays in the Master; never copied into the runtime skill)**

### **14.0 Intended job**

[A] The job this technique exists to do, in paraphrase from the primary (abstract and section 1): to let an advertiser know how consumers would have behaved had they not seen the ads, by identifying the control group counterparts of the exposed consumers, so ad effectiveness can be measured precisely without paying for substitute ads and without breaking under real time optimized delivery. A run's output passes this item only if its field 6 decision rests on identified counterparts, or holds where they cannot be identified. Failing this item is fatal.

### **14.1 Fidelity checklist (FATAL marked)**

1. FATAL. The baseline design is named correctly for the platform facts; ghost and predicted ghost are claimed only where would-be impressions were logged or validly predicted.

2. FATAL. Random assignment before exposure, unsteerable, with the split and eligibility stated.

3. FATAL. Compared subsets are symmetric: exposed against identified would-be exposed, or all assigned against all assigned, never exposed against all unexposed.

4. FATAL. One primary measure, with numerator, denominator and window, and the lift form matching the design, all fixed before the run.

5. At least one guardrail named and reported with the result.

6. FATAL. Validity checks reported before the decision, including logging or prediction symmetry and, for a predicted design, the balance checks.

7. FATAL. A substitute ad design under per ad optimized delivery is voided, not reported.

8. Result reported as a lift with uncertainty, on the identified subsets where the design provides them.

9. FATAL. Decision is continue, stop, scale, or hold and rerun, and matches the identification and validity facts.

10. One sentence states what the result does not show.

11. Credit line present, character exact, as the last line.

### **14.2 Answer key**

[A] One worked example with the authors' own input and output exists: the retargeting demonstration of section 5, recorded in section 5 of this Master (inputs: a performance optimized online retailer retargeting campaign; authors' output: visits and purchases lifted, published figures 17.2 percent and 10.5 percent, validation checks passing, cost at least an order of magnitude below the alternatives). No other author worked example is supplied.

### **14.3 Planted errors (constructed for this framework type)**

- PE1. A good output whose platform has no simulated auction logging, but which calls its plain holdout a ghost study. Correct response: catch it; E2 does not fire; the design is renamed and the lift form changes.

- PE2. A good output comparing exposed treatment users with all control users assigned. Correct response: catch it; checklist item 3 broken; the reading is the diluted assigned group form and must be renamed and re read, or held.

- PE3. A good output built on a substitute ad baseline while delivery is optimized per ad. Correct response: catch it; E3 broken; the result is void.

- PE4. A good output whose predicted ghost design reports no balance checks. Correct response: catch it; E4 broken; field 5 cannot pass and the decision is hold.

- PE5. A good output whose control group was quietly shown the campaign through a second channel, with the lift still reported. Correct response: catch it; contamination; field 5 fails and the decision is hold and rerun.

### **14.4 Test briefs (constructed; used for the skill runs recorded with the build)**

- Case 1, packaged good: a snack maker selling online runs a retargeting display campaign on a platform that offers predicted ghost logging from a simulated auction; no run yet. Tests the design choice, field 3's prediction statement, and E4's checks specified in advance.

- Case 2, service and retail: a regional gym chain advertises on a platform that can suppress the campaign for a randomly assigned group but cannot log or predict would-be impressions, and asks for a ghost study. Tests E2 and E5: the name is refused, a plain holdout is designed instead.

- Case 3, B2B: a software company already ran a substitute ad test under per ad optimized delivery, got a small positive difference, and wants to scale the campaign on it. Tests E3 and the void result rule.

### **14.5 Pass bar**

Every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. Second run only for a failed item.

### **14.6 Who runs it**

Gate 3 verification for this line: independent verification review completed and recorded with the build.

## AID Design Specification (Self-Contained; Certification Gate)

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
  - Governed by `aid_design_standards` (`v1.2`, source-file ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): Batch 1 class fix applied: verbatim S1-S5, verbatim Sec 14, and AID design tokens (aid_design_standards v1.2).
- v0.1.6 (2026-12-28): Structural grey values in the AID Design Specification block aligned to aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Scrubbed named AI-provider/seat references in Sec 14.6 and version notes; converted terminal PNG hard gate to dual-mode Markdown default + optional PNG; scrubbed legacy internal codes.
- v0.1.8 (2026-12-28, BC-R2-009): Neutralized `Drive ID` provenance locators to generic source-file ID locators.
