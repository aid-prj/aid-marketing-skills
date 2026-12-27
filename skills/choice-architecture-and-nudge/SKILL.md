---
name: choice-architecture-and-nudge
legacy_id: FW-JO-025
version: "0.1.5"
description: "Audit how choices are laid out and design a fair nudge, after Thaler and Sunstein, with a check on people's welfare and freedom. Use for menus, forms, defaults and price lists."
---

# Choice Architecture and Nudge

## F1 Header block
FW ID: FW-JO-025 | Framework: Choice Architecture and Nudge | Author credit: Thaler and Sunstein, in the exact credit line at F3 | Skill version: v0.1.4 | Master: FW-JO-025 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field choice architecture audit, nudge test, principle work, and design decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as audit and checking steps.

## F2 Source pin
Pin: Thaler and Sunstein, "Libertarian Paternalism", American Economic Review 93(2), 2003 [A]; Sunstein, Harvard Olin Discussion Papers No. 806 and No. 809, 2015 [A]; definition quote, Nudge (2008) p.6 [A, quote only]; six principles and NUDGES mnemonic [SECONDARY, cross-checked]; Final Edition structure and sludge [A, published contents]. Book wording beyond the definition quote: HOLD. Labels: [A] authors' own, [SECONDARY] cross-checked treatments, [AID] local design. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. The choice situation and the choosers' own goal: the situation, who chooses, the decision they face, what being better off means as judged by the choosers themselves, and the evidence for that goal or "not supplied". If the goal is not evidenced, the output holds here and no change is proposed.
Field 2. Current architecture audit: what happens if the chooser does nothing (the default), the order and presentation of options, the effort and friction on each path including sludge (friction that blocks what the chooser intends), how each option is mapped to what the chooser will actually experience, what feedback the chooser gets and when, and where predictable error occurs. Each element is stated from the case facts or marked "not supplied".
Field 3. The nudge test, applied to every proposed change before any principle work: the change forbids no option; it does not significantly change economic incentives; it is easy and cheap to avoid; and it can be stated openly to the choosers. A change failing any part is not a nudge: it is named what it is (a mandate, an incentive, or a restriction) and is refused or taken out of this output.
Field 4. The six principles, each applied or marked not applicable with the reason: iNcentives (who feels which costs and benefits, and whether they are visible at the moment of choice; this principle is about salience, not about changing the size of incentives), Understand mappings (each option translated into the experience, total cost, or outcome it brings), Defaults (what happens if the chooser does nothing, set to what most choosers would pick if they thought it through, with leaving it easy), Give feedback (timely information about how the chooser is doing, while they can still act), Expect error (predictable slips named, and the design changed so a slip does not cause harm), Structure complex choices (when options are many, a way to sort, group, or compare them instead of leaving the chooser lost).
Field 5. Welfare and freedom check: for each surviving change, whose welfare it serves as judged by the choosers themselves, who could be made worse off, the exact route and cost of avoiding or leaving each change, sludge added or removed by the change, and the manipulation check (nothing hidden, nothing steering against the choosers' own goals; a change that works only while hidden fails).
Field 6. Design decision and check: the changes adopted, the changes refused and why, what is explicitly not done, one decision (adopt, adopt with change, or hold), and how the result will be checked after the change (the feedback measure and window from the case, or "not supplied"), including one sentence on what this design does not settle.
Credit line, written exactly as the last line of every output: 出典：Thaler and Sunstein, "Nudge: Improving Decisions About Health, Wealth, and Happiness", Yale University Press, 2008; "Nudge: The Final Edition", Penguin Books, 2021.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- NA1. Is the choosers' own goal evidenced in Field 1, or does the output hold there?
- NA2. Does Field 2 audit the default, presentation, effort and sludge, mapping, feedback, and error points from case facts or "not supplied"?
- NA3. Did every proposed change pass the Field 3 nudge test before principle work, with failures named and refused or reclassified?
- NA4. Are all six principles worked, each applied or not applicable with a reason, with incentives kept to salience only?
- NA5. Does any default rest on what most choosers would pick on reflection, with leaving it easy and cheap?
- NA6. Does Field 5 check welfare as judged by the choosers themselves, who could be worse off, the exit route and its sludge, and the manipulation check per change?
- NA7. Is the Field 6 decision consistent with the test and check results, with effects stated as predicted unless a measured result was supplied?

## F5 Exclusions
Mandates, bans, and forced choice presented as nudges; taxes, subsidies, discounts, and price changes presented as nudges; dark patterns and added sludge used against the chooser; EAST and its four principles (FW-JO-008); other Behavioural Insights Team frameworks; Fogg Behavior Model; COM-B; persuasion copywriting and advertising creative; invented effect sizes; the seller's or the state's goal substituted for the choosers' own goal.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold or a refusal is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5 (above all EAST imports and price changes as nudges), D10/D11 on the six fields, D17 on any welfare claim, D19 on every effect (predicted unless measured and supplied).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ② six fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 最初の設定, 選ぶ場面の作り, やろうとしたことを邪魔する面倒な手続き.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: fix the choosers' goal, audit the current architecture, run the nudge test per change, work the six principles, run the welfare and freedom check, decide with the check measure.

Fix note, 2026-12-21 (fidelity fix lane 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-JO-025` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Choice architecture and nudge / 選択アーキテクチャとナッジ
- **Subject:** How people come to buy
- **Core question:** Does the way we offer the choice help people get what they want?
- **Template slide count:** 5
- **Visual layout and drawing structure:** one chooser, the ways open today and what each leads to; then one change through four conditions and six principles in NUDGES order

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
