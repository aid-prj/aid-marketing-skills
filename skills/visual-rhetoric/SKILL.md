---
name: visual-rhetoric
legacy_id: FW-AD-006
version: "0.1.8"
description: "Judge one finished picture or ad for one named lay audience with Sonja K. Foss's visual rhetoric: does it qualify, what is presented and suggested, what function it has, and how well it serves it. Use when asking what an existing image communicates and whether it does its job."
---

# Visual Rhetoric

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block

FW ID: FW-AD-006 | Framework: Visual Rhetoric | Author credit: Sonja K. Foss, in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.8 | Master: FW-AD-006 Master v1.2 (settled 2026-12-20, amended 2026-12-21), uploaded to the library Working with this lane's records | Master template of record: Framework Study Master v1.4 (the Framework Study Master template).

Scope statement (on the skill's face): this skill produces only the Master's own output, the qualification, nature, function, and two-part evaluation of one visual artifact for one named lay audience, specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as observation and checking steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin P1: Sonja K. Foss, "Theory of Visual Rhetoric", Chapter 9 in Handbook of Visual Communication: Theory and Methods (Lawrence Erlbaum, 2005), printed pp. 141-152, complete chapter retrieved and verified 2026-12-20.
- Pin P2: Sonja K. Foss, "Framing the Study of Visual Rhetoric", Chapter 14 in Defining Visual Rhetorics (Lawrence Erlbaum, 2004), printed pp. 303-313, partial coverage as recorded in the Master; unretrieved pages are HOLD and no rule rests on them alone.
- Secondary cross-checks (Wikipedia and peer-reviewed applications of the schema) are marked secondary in the Master and are never a source of rules for this skill.
- Evidence labels: [A] verified author statement, [C] source's case, [P] named secondary material, [I] interpretation, [Local] constructed safeguard or contract. Every sourced rule carries its locator in the Master. Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), never filled in.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=Artifact and audience | Type=the one artifact, where it is seen, the named lay audience | Allowed unknowns=audience or setting not supplied is written as such | Dependencies=the brief | Next decision=fixes the unit of analysis
[Local] Table=Output specification | Field=Qualification | Type=three characteristics, symbolic action, human intervention, presence of an audience, each marked evidenced, not evidenced, or not supplied, with the feature that evidences it | Allowed unknowns=a characteristic may be not evidenced; the output then holds as description only | Dependencies=the artifact itself | Next decision=whether the framework applies
[Local] Table=Output specification | Field=Nature, presented elements | Type=the major physical features: space and size, medium, shapes and forms, color, content shown | Allowed unknowns=a feature the artifact does not show is written as absent, not filled in | Dependencies=the artifact itself | Next decision=grounds every later field
[Local] Table=Output specification | Field=Nature, suggested elements | Type=the concepts, ideas, themes, and allusions a lay viewer is likely to infer, each tied to the presented element or elements it is inferred from | Allowed unknowns=an inference with no presented basis is not listed | Dependencies=presented elements and the named audience | Next decision=supplies the meaning the function states
[Local] Table=Output specification | Field=Function | Type=one statement of the action the image communicates for its audience, in the form: for this audience, this artifact does X | Allowed unknowns=function may be stated as unclear where suggested elements pull against each other, with the conflict named | Dependencies=suggested elements | Next decision=the claim both evaluations judge
[Local] Table=Output specification | Field=Evaluation A, accomplishment | Type=verdict of accomplished, partly accomplished, or not accomplished, with the presented elements that carry or fail the function named | Allowed unknowns=verdict may be provisional where the audience reading is untested, marked provisional | Dependencies=function and presented elements | Next decision=keep, or fix on craft grounds
[Local] Table=Output specification | Field=Evaluation B, legitimacy | Type=verdict of sound, questionable, or unsound, with the implication or consequence that decides it | Allowed unknowns=verdict may be provisional on the same marking | Dependencies=function | Next decision=an unsound verdict stops the artifact even if evaluation A passes
[Local] Table=Output specification | Field=Fix list | Type=element changes only: each entry names the presented element, the change, and the suggested element and function it serves; or the single line that no change is ordered | Allowed unknowns=none; an entry without a presented element is not a fix | Dependencies=evaluation A and evaluation B | Next decision=the art direction instruction handed to whoever remakes the artifact
出典行：最後に次の1行をそのまま書く。
出典：Sonja K. Foss「Theory of Visual Rhetoric」（Handbook of Visual Communication 第9章、2005年）および「Framing the Study of Visual Rhetoric」（Defining Visual Rhetorics 第14章、2004年）に基づく。二次資料の扱いは Master に記録。
END OUTPUT SPEC

The eight fields are produced in the block's order: Artifact and audience; Qualification; Nature, presented elements; Nature, suggested elements; Function; Evaluation A, accomplishment; Evaluation B, legitimacy; Fix list; and the credit line (出典行) as the output's last element, character-exact.

## F4 Mandatory self-check list (verbatim from the Master, §6.3; run at the end of every output, recorded with the build, never printed in an output)

- INV1: Are all three qualification characteristics checked against the artifact, each marked evidenced, not evidenced, or not supplied?
- INV2: Are the presented elements named as physical features (space and size, medium, shapes and forms, color, content) before any interpretation appears?
- INV3: Does every suggested element name the presented element or elements it is inferred from, for the named lay audience?
- INV4: Is the function stated as the action the image communicates, with the maker's purpose nowhere substituted for it?
- INV5: Does evaluation A judge accomplishment against that function, by whether the media, colors, forms, and content actually accomplish it?
- INV6: Is evaluation B stated separately, judging the legitimacy of the function by its implications and consequences, on a stated ground?
- INV7: Does every fix list entry change a presented element and name the suggested element and function it serves, with no excluded framework imported anywhere in the output?

Each item is answered yes or no against the finished output. Any "no" holds the output: the failing field is repaired and the check re-run before the output goes anywhere. The run is recorded through the F9 gate, never printed inside an output (prevention pack F4 amendment, shape gate S5).

## F5 Exclusions (named; from the Master, §9)

- Ethos, pathos, logos used as a scoring or grading scheme for the artifact: a deductive import from discourse rhetoric, a different approach from the pinned schema (Master §9, P1 pp. 148-149).
- Peirce's icon, index, symbol taxonomy: secondary summaries only, not in the pinned chapters.
- Gestalt principle checklists, universal color-psychology claims ("red always means urgency"), and any numeric design score or ten-point grade.
- AIDA and funnel models, trend and fashion advice, and platform format advice.
- Any other library framework's fields or terms, including Brand Holotype Model and Perception Flow: separate queue lines with their own Masters.
- The maker's stated purpose used as the function, and aesthetic praise (beauty, professional finish) used as an evaluation verdict.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no campaign, media, or production brief in front of or instead of the framework's own output. The fix list is the only instruction the output gives, and every entry changes a presented element of the artifact judged.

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

Line-specific notes on the sweep for this framework: D9 binds hardest on ethos/pathos/logos scoring and Peirce imports (F5); D17 binds on any function or verdict declared settled where the audience reading is untested (mark provisional); D19 binds on artifact features: only features the case material shows may be inventoried, the rest are not supplied.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers, each a case fact; no evidence tags, element IDs, edge IDs, invariant numbers, or other rule numbers; never claims more than ②.
- ③ Plain-explanation block: the template's fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, names nothing ② left unknown as if known, and its next steps are the observation and checking steps the framework itself calls for (looking at the artifact again against the output, checking a named feature, asking a named viewer what they took from it, remaking a named element), never a tactic, media choice, or implementation plan.
- ② Framework output: the eight F3 fields in order, then the credit line character-exact as the last element.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words at first use. The framework's terms are carried in plain Japanese as the Master §15d prescribes （提示要素 as 実際に写っているもの, 暗示要素 as 見た人が受け取る印象, 機能 as その見た目がお客さんにしていること).

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character-exact), F4 (all seven invariants answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[Local]), element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs, and builder commentary never appear in reader-facing output (①, ②, ③). Inside ②, elements are named by their labels, not their IDs.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7 order)

0. Supply: the artifact comes from the person asking for the run, as the artifact file itself, a photograph or screenshot of it in its setting, or a description carrying its presented features. Never fetch, photograph, or reconstruct the artifact from other material. If the artifact has not been made yet, run the pre-publication mode below instead of steps 1 to 9.
1. Fix the unit: name the one artifact, the setting, and the lay audience. Audience or artifact not supplied: write not supplied and hold at qualification.
2. Qualification: test symbolic action, human intervention, and presence of an audience against the artifact as presented. Any characteristic not evidenced: the output holds as description only and states no function or evaluation.
3. Nature, presented: inventory the major physical features by inspection (space and size, medium, shapes and forms, color, content).
4. Nature, suggested: derive the suggested elements from the presented elements, for the named lay audience; each one names its presented basis.
5. Function: state the action the image communicates, from the suggested set. Record the maker's purpose separately where the brief gives it; never merge the two.
6. Evaluation A: judge accomplishment by whether the media, colors, forms, and content actually accomplish that function.
7. Evaluation B: judge the legitimacy of the function by its implications and consequences, on the stated ground (the business's own stated claims and the duty not to mislead). Unsound stops the artifact.
8. Fix list: entries only from evaluation A failures, each changing a presented element; plus the stop where evaluation B fails.
9. Run the F4 self-check; record it with the build; ship only on all yes.
Pre-publication mode: if no artifact exists yet, the output is the preparation record: the unit fields that can be fixed, the artifact fields not supplied with the reason "not made yet", the supply specification (what the artifact must show for the qualification, nature, function and evaluation steps to run), and the verdict hold at qualification, naming the decision that waits on the artifact. No function or evaluation is stated in this mode.
Three-state supply rule (v1.2 amendment, 2026-12-21): the modes distinguish three states explicitly. State 1, no piece exists yet: the pre-publication mode above applies as written. State 2, exists-not-supplied mode: the piece exists but was not supplied in a prescribed form; the run records the piece's existence and every fact about it that is fixed on record, marks every piece-dependent judgment not supplied, and names supply in a prescribed form as the next action with the person asking for the run as the named supplier; the runner still never fetches, photographs, or reconstructs the piece. State 3, the piece is supplied in a prescribed form: the full mode applies. From-record rule: in states 1 and 2, an element or field that can be settled from facts on record is settled and marked as from record; only piece-dependent items are not supplied. Procedure step 0's trigger is aligned with the supply step: an existing but unsupplied artifact is explicitly assigned to state 2, and the qualification hold stands in state 2 exactly as in state 1. The framework output names the person asking for the run as the owner of the supply action.


Working rules that bind every run:
- Describe before interpreting, always: no suggested element appears before the presented inventory.
- The maker's intention is a brief fact, never evidence about function.
- Verdicts are two, separate, never averaged and never merged into a score.
- An audience reading that no one has tested is marked provisional.
- Unknown features stay unknown. An artifact feature the material does not show is not supplied, never reconstructed from what such artifacts usually look like.

## Elements (the Master's §3 is the record; labels and definitions carried from it)

- Symbolic action: the image goes beyond serving as a sign; its link to what it stands for is arbitrary and learned (P1, p. 144).
- Human intervention: human action in creation or interpretation; in creation, conscious choices about color, form, medium, and size (P1, p. 144).
- Presence of an audience: elements arranged for communication with an audience, real or ideal; the creator may be their own audience (P1, pp. 144-145).
- Presented elements: the major physical features: space and size, medium, shapes and forms, color, content (P1, p. 146).
- Suggested elements: the concepts, ideas, themes, and allusions a viewer is likely to infer from the presented elements (P1, p. 146).
- Function: the action the image communicates for its audience; not the creator's purpose (P1, p. 147).
- Evaluation A, accomplishment: whether the media, colors, forms, and content actually accomplish the function (P1, p. 147).
- Evaluation B, legitimacy: whether the function itself is sound, judged by its implications and consequences (P1, p. 147).

## Changelog


- v0.1.7 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
- v0.1.0 (2026-12-20): first compiled skill for FW-AD-006, built against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's §2S block and re-verified by extraction comparison at Gate 1; F4 is INV1 to INV7 verbatim from Master §6.3.
- v0.1.1 (2026-12-21): follows Master v1.1 (self-application fix). The procedure gains the supply step and the pre-publication mode. F8 reader order corrected to the Master's governing order (box, framework output, plain block); v0.1.0's F8 stated the superseded order. F3, F4 and F5 are unchanged, because the Master changed no specification field, self-check item, or exclusion.

- v0.1.2 (2026-12-21): follows Master v1.2 (re-run fix). The mode rules gain the three-state supply rule (state 1 no piece exists yet; state 2 exists-not-supplied, with the from-record rule and the person asking for the run named as supplier; state 3 piece supplied, full mode), carried into the procedure's supply and mode fields. Line-specific application: Procedure step 0's trigger is aligned with the supply step: an existing but unsupplied artifact is explicitly assigned to state 2, and the qualification hold stands in state 2 exactly as in state 1. The framework output names the person asking for the run as the owner of the supply action. F3, F4 and F5 are unchanged, because the Master changed no specification field, self-check item, or exclusion. The guard is unchanged: an unsupplied piece is never judged on its merits and is never fetched, photographed, or reconstructed.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-AD-006` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Visual rhetoric / ビジュアル・レトリック
- **Subject:** Making it
- **Core question:** What is this picture telling the people who see it?
- **Template slide count:** 5
- **Visual layout and drawing structure:** One picture read from left to right (what you see, what it brings to mind, what it does), then the picture at two gates, does it get across and is it fair, with the changed picture behind them

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
