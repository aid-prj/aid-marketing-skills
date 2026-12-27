---
name: small-n-measurement
legacy_id: FW-MEA-023
version: "0.1.4"
description: "Read one before-and-after change in a small shop's own counts against a rule written down beforehand. Use when numbers are too small for statistics and the owner asks whether a change helped."
---

# Small-N Measurement (one before-and-after test)

## F1 Header block
FW ID: FW-MEA-023 | Framework: Small-N Measurement (one before-and-after test) | Author credit: AID, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.3 | Master: FW-MEA-023 Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4 | Catalogue entry: 606 (proposal P12 of the 2026-12-20 audit reconciliation)
Basis, on the skill's face: AID-ORIGINAL. This skill is AID's own procedure, settled as the project's own practice: pick one change, one number, one period, and a decision rule stated in advance, before the change is made. No external author stands behind it, no output attributes it to any external author or named external test framework, and it borrows no machinery from the enterprise experimentation family (FW-EXP-008 onward), which is resequenced behind the demand matched lines per reconciliation findings A2 and A8.
Scope statement, on the skill's face: this skill produces only the Master's own output, a small-N measurement record specified at F3: a reading of one change against a decision rule recorded in advance, on the shop's own counts, with the confounder screen, the size floor, and the cause boundary the Master prescribes. It produces no significance statement, no comparison group claim, and no cause claim. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the counting, checking, and record steps the framework itself calls for, plus naming a decision that only the owner can make, as the owner's, where the framework output leaves it open. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: the Master itself is the source of record, an AID-original Master settled 2026-12-20 on the authority of an AID decision of 2026-12-20 and the audit reconciliation (findings A2, A8; proposal P12). Evidence labels: [AID] local design and settled practice; no [A], [C], or [P] material exists for this framework and none may be invented. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない, or わからない, never filled in. The size floor (before count 20 or more for a clear reading, 10 to 19 weakened at best, under 10 no conclusion about direction) is an AID design rule and is always presented as one, never as a finding from any study.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
Field 1 Test setup record: the ONE change, stated exactly (what changes, what stays the same, and the date the change starts); the ONE number (what is counted, its unit, and the counting method, which must be the same method in both periods); the ONE period pair (the before period and the after period, each with its start date, end date, and length; equal lengths, or the difference named); and the decision rule stated in advance (the threshold on the number, the action if the rule is met, the action if it is not met, and the date the rule was recorded, which must be before the change start date). If no decision rule was recorded before the change started, this field says so, and the reading in Field 4 is cannot conclude, whatever the counts show; a rule written after the result was seen is never accepted as a rule.
Field 2 Counts and arithmetic: the before count and the after count, each tied to its period from Field 1; the difference (after minus before); the percentage change, computed as the difference divided by the before count, and never reported without both base counts beside it; and, where the two period lengths differ, the per week rate for each period and the difference of the rates, with the direct count comparison marked as not comparable. Every number in this field is a count or is computed from the two counts and the two period lengths by the stated arithmetic, and nothing else.
Field 3 Confounder and comparability check: each of the following, marked present, absent, or not supplied, with the fact it rests on: a seasonal shift across the period boundary; weather that differed between the periods in a way that affects this business; a local event in either period; another change bundled with the tested change (including a price change made on the same day as the change under test, or the tested change being itself a price change bundled with another change); a change in the counting method; a change in the weekday mix of the periods. This field also states whether anything else the shop knows of moved at the same time as the change, or writes not supplied. A confounder marked present is carried into Field 4 as a downgrade; it is never noted here and ignored there.
Field 4 Reading against the rule: exactly one reading, chosen from: rule met; rule not met; cannot conclude. The reading first applies the decision rule of Field 1 to the arithmetic of Field 2 exactly as stated in advance: a result at or past the threshold is rule met on the numbers, a result short of the threshold is rule not met, and a short result is reported as short, never reinterpreted, rethresholded, or rescued by a different number. The reading then applies two downgrades. Size downgrade, an AID design rule stated as one: a before count of 20 or more can carry a clear reading; a before count of 10 to 19 weakens any reading to a weakened reading at best; a before count under 10 means cannot conclude about direction, whatever the difference or the percentage, and this field states what would have to be true for a reading to be possible (the period length at the observed pace that would bring the before count to 20, or a number the shop counts more often). Confounder downgrade: where Field 3 marks a confounder present that moves with the change, the reading is weakened, and where the confounder cannot be separated from the change at all (a bundled change), the reading is cannot conclude about the tested change alone, even where the rule's number was reached; the field then names the combined change as the thing the numbers actually describe. Cause boundary, stated in every reading: this test reads the result against the rule set in advance; it does not prove the change caused the movement, and no reading in this field uses the words significant, proven, or control group, or any equivalent claim.
Field 5 Feedback and next check: what this record does not show, stated for this case; the next check (what will be counted, by whom, and by when), or the open point where that is undecided; any decision the record leaves open (for example, whether to treat a bundled pair as one combined change from now on, or whether to run a longer test) named as the owner's decision, with later steps gated on it, never made by this record; and the feedback route: the reading is carried into the shop's next plan review, and through the plan into strategy, per the operating chain. This record does not by itself order any execution change beyond the one change its own decision rule governed.
Credit line: the last element of every output is the exact credit line below.
出典：AID オリジナル（AID）。本スキルは外部の著者の枠組みではなく、AIDが定めた前後比較の手順である。
<!-- END OUTPUT SPEC -->
The five fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
INV1 Does Field 1 state the ONE change with its start date, the ONE number with its unit and counting method, both periods with dates and lengths, and the decision rule with its threshold, both actions, and a recorded date before the change start; or, where no such rule exists, does it say so plainly?
INV2 Does Field 2 give both counts tied to their periods, the difference, and the percentage change computed as the difference divided by the before count and never standing without both base counts, with per week rates and a not comparable mark where the period lengths differ?
INV3 Does Field 3 mark every screen item present, absent, or not supplied with the fact it rests on, including any bundled change and any price change interaction, and is every present confounder carried into Field 4?
INV4 Does Field 4 carry exactly one reading (rule met, rule not met, or cannot conclude), apply the rule exactly as recorded in advance with a short result reported as short, apply the size downgrade (before count 20 or more clear, 10 to 19 weakened at best, under 10 cannot conclude about direction, with what would make a reading possible stated), and apply the confounder downgrade (a bundled change read as the combination, not the one change)?
INV5 Does Field 4 state the cause boundary, with no significance, proof, or control group language or any equivalent claim anywhere in the output, and no cause claim for the tested change?
INV6 Does Field 5 state what the record does not show for this case, name the next check with its owner and timing or mark the open point, name any open decision as the owner's decision with later steps gated on it, and route the reading into the next plan review rather than ordering execution changes beyond the one action the rule itself named?
INV7 Does the output import no excluded item (no external author or framework attribution, no significance or comparison group machinery, no percentage without its base counts, no late rule), and does the credit line close the framework output character exact?
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
(named, binding on the skill)
Any attribution to an external author or named external test framework; significance, confidence interval, or probability language about a result; a control group, comparison group, or holdout claim where no such group was run; the enterprise experimentation family's machinery in any form (sequential testing, uplift modelling, difference-in-differences, CUPED, brand lift designs); a decision rule written, adjusted, or rethresholded after the result was seen, presented as the rule; a percentage change reported without both base counts beside it; a cause claim for the tested change (the change worked, the change failed to work, or any equivalent) as distinct from the reading against the rule; a bundled change read as the tested change alone; a reading about direction from a before count under 10; ongoing monitoring or dashboard content with no single change and no rule; any execution order beyond the one action the output's own decision rule named.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output orders an execution change beyond the one action its own decision rule named; everything else the reading suggests goes to the next plan review, as Field 5 records.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions, above all the borrowed machinery and the invented attribution; D10 and D11 bind on the five F3 fields in order; D17 binds on any cause, proof, or significance claim declared settled; D19 binds on invented counts, confounder facts, or rule dates; D5 and D13 bind on layer order and on keeping the output a measurement record, not an action plan.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: output 1, the plain conclusion box (まず3行), first; output 2, the full framework output, unchanged in substance, second, ending with the prescribed credit line; output 3, the plain explanation block, last, closing the output.
Output 1, the 3 line box: three lines only, the conclusion first, what not to do stated early, at most 2 numbers.
Output 3, the plain explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty (a weakened reading stays weakened, a cannot conclude stays a cannot conclude, and meeting the rule is never rewritten as proof the change worked), adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 前後比較 is written out as 変える前と後の数を比べること, 判定ルール as 先に決めた決め with the numbers written out, and 交絡 and 有意 are never used in the plain layer at all (the overlapping other change is written out as 同じ時期に重なった別の変化). A percentage never appears in a reader layer without the counts it came from standing in the same layer.
Output 2, the framework output: the five F3 fields in order, then the credit line character exact as the last element.
Exclusions are surfaced early: what the framework says not to do for this case appears in the reader layers or in the opening of the framework output, as guidance for this case. For this framework the standing exclusions are: do not read a result against a rule written after the result, do not credit a bundled change to one of its parts, and do not read a direction from counts under the size floor.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, invariant numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Before the change starts, write Field 1 (the one change and its start date, the one number and its counting method, the two periods, the decision rule with threshold, both actions, and the recorded date). Count the before period by the stated method, holding everything else the setup promised still. Make the one change on the stated date and nothing else with it; anything else that must change the same day is recorded in Field 3 as a bundled change before the after period starts. Count the after period the same way. Compute Field 2 (difference, percentage change with both counts, per week rates where lengths differ). Complete Field 3 item by item. Read Field 4: the rule exactly as written, then the size downgrade, then the confounder downgrade, then the cause boundary. Write Field 5 (limits, next check with owner and timing, open decisions named as the owner's, the plan review the reading goes to). A missing or late rule stops the reading at cannot conclude; a missing count stops the run with the gap named.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-MEA-023` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Small before-and-after test / 小さな数の前後くらべ
- **Subject:** Measuring
- **Core question:** We changed one thing. Did we reach our line?
- **Template slide count:** 5
- **Visual layout and drawing structure:** one square for each job, two piles before and after, and the line that was agreed beforehand; then a line that drops one step where a check finds something

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
