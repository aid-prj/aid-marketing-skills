---
name: copy-editing
legacy_id: FW-CN-018
version: "0.1.8"
description: "Copy-edit a finished text at a chosen level (light, medium, heavy) with a change log and questions to the author. Use for grammar, consistency and clarity before publishing. It does not rewrite the message."
---

# Copy Editing, skill

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Header: FW ID FW-CN-018. Framework name: Copy Editing. Author credit: The Chicago Manual of Style on manuscript editing and Amy Einsohn, The Copyeditor's Handbook (levels of edit), as prescribed by Master FW-CN-018 v1.1. Skill version: v0.1.8. Master: local settled Master v1.1, 2026-12-21 (Drive Doc ID recorded with the upload record).

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Source pin
The held basis is the secondary and practitioner basis pinned in Master section 0: the Chicago Manual range of manuscript editing and Einsohn's mechanical list, levels (Handbook page 12 as cited), and four basic procedures, all held through the Copy editing article on Wikipedia retrieved 2026-12-20. Evidence labels follow the Master: [A] author source, [C] author case, [I] interpretation, [P] practitioner or secondary, [Local] local design. Absent evidence is written not supplied, never filled in.

## Mandatory output rules
BEGIN OUTPUT SPEC (Master section 2S, verbatim in the skill)
Output order in every run: first the 1 box (section 16 layer 1), then the full framework output (layer 2), then the plain-explanation block (layer 3). The framework output carries exactly these fields, in this order:
1. Edit decision line: the level chosen (light, medium, or heavy), the style basis named for this text (a named style guide, a house style sheet supplied with the brief, or internal consistency only), and what this run will not do.
2. Edited text: the full text after editing, with every change at the chosen level applied. No partial text.
3. Change log: a table with one row per change, columns Location, Category, Before, After, Reason. Category is one of: mechanical, grammar and usage, consistency, clarity at the chosen level.
4. Query list: every point the editor must not fix alone, numbered, each written as a question to the author. Facts, numbers, names, and unclear meaning always go here, never into the edited text as a silent change.
5. Style sheet entries: each consistency decision made in this run, written as the form to use from now on in this text, with the place it was decided from.
6. Remaining risks: each fact, number, or name that could not be confirmed from the brief, marked as unconfirmed, or the single line: none beyond the query list.
7. Credit line, exactly: Framework: Copy Editing, after The Chicago Manual of Style on manuscript editing and Amy Einsohn, The Copyeditor's Handbook (levels of edit).
END OUTPUT SPEC

## How to run
1. Read the brief: reader, purpose, deadline, style basis. No style basis named means internal consistency only, stated in the edit decision line.
2. Read the whole draft once without editing. Choose light, medium, or heavy from the draft's condition and the brief, and record the choice before editing. No instruction on level means light, stated as a default.
3. Edit in passes at the chosen level only: mechanical (spelling, punctuation, capitalization, numbers form, abbreviations, hyphenation), grammar and usage (rules that are not open to preference, while respecting the author's correct choices), consistency against the style sheet built during the run, and at medium or heavy a clarity pass (sentences a first reader could take two ways, overlong sentences, words carrying no meaning).
4. Log every change in the change log as it is made. The moment a point can only be settled by the author (a fact, a number, a name, an unclear meaning), stop on that point and write it as a numbered query. Never guess it into the text.
5. Finish the style sheet entries and the remaining risks, add the credit line exactly as prescribed, and run the runtime self-check. The self-check runs and its result is recorded with the build records; it is never reproduced in any output.

## Elements in brief
Level of edit; mechanical editing; grammar and usage; clarity at the chosen level; queries; style sheet. Full definitions, edges, and failure modes are in the Master, sections 3, 6, and 9.

## Exclusions, named (Master section 13.3)
Developmental and substantive restructuring of argument or structure; proofreading of laid-out pages; line editing as a separate creative pass beyond the chosen level; ghostwriting or writing new material; fact verification against outside sources; the detailed rules of any named style guide. Output may not import anything on this list. Excluded work (developmental restructuring, proofreading, new writing) is named as not done in the edit decision line. Where a case asks for other excluded work, the edit decision line names it as not done and the framework output still delivers the copy edit at the chosen level.

## No additions rule
The skill produces only the output in the mandatory output rules. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The plain layers are the chartered explanatory layer of the slide template: they sit in their own bounded containers, they are explanatory and not the Master's framework content, nothing in them is presented as the Master's content, they do not distort the framework output, and their next steps stay inside the Master's scope as checks and author answers.

## Plain layer drafting rules
Layer 1 opens with the decision. Layer 3 (結論, なぜ, 次にやること, スタッフへの伝え方) claims no more than layer 2: no upgraded certainty, no added fact or number, no added cause, no promised outcome. Every hard term is explained in its sentence at first use. No placeholder survives. A word whose everyday meaning in the reader's own trade could reverse the intended meaning is written out as the event itself. Next steps in the plain layer are only checks, log reviews, and author answers that the framework itself calls for; where a step names a decision only the owner can make, it is named as the owner's decision and later steps wait on it.

## Deviation classes checked in the build sweep
D1 to D21 from the prevention pack were checked against this skill and its outputs at build time; the result is recorded in the gate record. Particular care on this line: D7 credit line exact, D9 excluded imports, D10 and D11 the prescribed fields complete, D19 no invented facts, D21 no internal tags or self-check text in any output.

## Custody
Every change is a new version saved as a new Doc beside the old. This is v0.1.0, the first skill for this line.
The current version is the one in this file's front matter; v0.1.0 above records the first build.

## Runtime self-check list (Master section 13.1, reproduced for the builder; run at the end of every output, recorded with the build records, never reproduced in any reader facing output)
SC1. The level was chosen and named before editing, and no change exceeds that level.
SC2. Every change appears in the change log with its category, before, after, and reason.
SC3. No fact, number, name, or meaning was changed silently; each such point is in the query list.
SC4. The author's wording and voice are preserved wherever the chosen level does not require a change.
SC5. Consistency decisions are recorded in the style sheet entries, and the same form is used throughout the edited text.
SC6. Excluded work (developmental restructuring, proofreading, new writing) was not done; each is named in the edit decision line as not done.

Fix note, 2026-12-21 (governing reader order pass): this version follows FW-CN-018 Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-018` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-CN-018` in the 249-framework slide index (A text tool: the result is the edited text and a list of changes). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`AQ8c`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`AQ8d`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.6 (2026-12-28): Astra batch 1 class fix applied: Item 3 (verbatim D1-D21); Item 4 (design tokens + AQ8d + aid_design_standards v1.2).
- v0.1.7 (2026-12-28): AQ8c one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 AQ8c values, with their roles. No other change.
