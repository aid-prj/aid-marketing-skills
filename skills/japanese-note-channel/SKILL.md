---
name: japanese-note-channel
legacy_id: FW-MED-020
version: "0.1.4"
description: "Specify a Japanese article for note: form and reader, title, opening, headings, images, magazine and hashtags. Use when an article is to be published on note. For writing the full text, use SK-W07."
---

# Japanese Note Channel Skill

## F1 Header block
FW ID: FW-MED-020 | Framework: Japanese Note Channel Skill (AID) | Author credit: AID, in the exact credit line at F3 | Skill version: v0.1.3 | Master: FW-MED-020 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4 | Catalogue entry: 600.
Scope statement: this skill produces only the Master's seven-field note draft specification at F3, for a Japanese note article in Japanese. The plain block at F8 is a chartered explanatory layer: it sits in a separate bounded container after the full Field output, the skill states here that it is explanatory and not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the Field output, and its next steps stay inside the Master's scope as checks on the draft (title, opening, headings, eyecatch, table carrying) and never as publication acts.

## F2 Source pin
Pin: AID basis in Master source-gate.md: the article production waterfall skill, the AID learning autoapply intake (note writing learnings carried as reflected into the waterfall; Drive-only sources unconfirmed, no rule rests on them alone), note.com editor behaviour as recorded in the project records (no table block, tables as figures or plain lines), and content plan v9 article forms T-PAIN and T-HUB. Labels: [AID] local design and project record. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Article form and reader: the form named as pain-door or framework hub, the target reader and their situation in the reader's own words, the completed framework run this article carries (framework name, its conclusion, its certainty label, and what it leaves open), and the one judgment or move the reader gains. A run that is not completed, or whose certainty label is not supplied, is held and no draft is produced. For a pain-door article the framework is named exactly once in the body and the hub is the link target; for a hub article the framework name and the connecting term sit in the title.
Field 2. Title: three candidates are recorded, then one final title is chosen. The final title passes the title-only test: a first reader, from the title alone, can say who it is for or what situation it is about, the named topic or trouble using the connecting term for the concept, and what they will get or be able to do. Every qualifier that makes the title claim true (scope, condition, source, uncertainty) sits inside the title itself, and the shortest visible cut-down form still contains the topic with its connecting term and states no stronger claim than the full title. No title promises what the body does not deliver, and no title widens, settles, or strengthens a framework claim.
Field 3. Opening: the first 120 characters are counted and quoted, and the first three lines contain a statement (not a question), one concrete detail the reader can picture or check taken from the frozen facts of the completed run, and the reader's action inside the first screen. No greeting, no topic announcement, no definition opens the article. If no real concrete detail exists, that is recorded as a gap and the draft is held, not filled with a general claim.
Field 4. Headings and body structure: a headings-only outline is listed first and the headings alone, read in order, tell the whole story and match the title's promise in order. Each heading states one conclusion or named content in plain words, with no bare label headings. The body pays the title in the first screen, states each finding once, glosses every specialist term in plain words at first use, keeps each number with its referent in the same line, and follows the length budget and the center of gravity named in Field 1. A section that only demonstrates that the framework was applied, without changing a decision or a next action, is cut.
Field 5. Eyecatch and figures: the eyecatch slot is specified at 1280 by 670 pixels, with its text, its image subject, and its ALT text. The launch set is the eyecatch plus one core figure (the diagnosis figure for a pain-door article, the structure figure for a hub). No number, claim, or relation appears in a figure unless it traces to the completed run or the article's sources; an invented example number is labelled 架空の例 in the figure, its caption, and its ALT text; claims are carried in body text, never only in an image. There is no table block in the note editor: a table from the run is carried as a figure or as plain text lines, never as raw pipe-delimited rows in the draft.
Field 6. Magazine, hashtag plan, and publication hold: the magazine the draft belongs to is named, or recorded as not supplied. Hashtags are listed as a plan only, with the standing note that hashtags are set at publish time only; the output never states or implies that hashtags are set, or that anything is published, posted, reserved, or scheduled. The output is a draft and a draft specification only, under the project's publication hold.
Field 7. Value and verification record: why this article is one its target reader is glad to read and wants to read, stated as the concrete situation it resolves for that reader (accurate and clear alone does not pass this field); the waterfall checks run for this draft (point, inference, title-only, first-three-lines, headings-only, plain first-read, claim and evidence, simulated cold reader); every gap, unconfirmed source, and framework point left open, named with its owner and next check. A draft failing any check in this field is returned, not delivered.
Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：AID
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- NT1. Is the form, reader, completed run, certainty label and reader gain stated, with any incomplete run held?
- NT2. Does the final title pass the title-only test with the connecting term, its qualifiers inside the title, and a cut-down form no stronger than the full title?
- NT3. Are the first 120 characters counted and quoted, with a statement, a frozen-fact detail, and the reader action in the first screen?
- NT4. Does the headings-only outline tell the story in title order, and does the body pay the title in the first screen within the length budget?
- NT5. Is the eyecatch specified at 1280 by 670 with ALT, one core figure, and every figure number traced or labelled 架空の例?
- NT6. Is every table carried as a figure or plain text lines, with no raw pipe rows in the draft?
- NT7. Are hashtags planned only, never stated as set, with the publication hold stated and the output a draft only?
- NT8. Is every framework claim carried at its run certainty, with any form conflict resolved by the form giving way and the reason stated?

## F5 Exclusions
Publishing, posting, reserving or scheduling; setting hashtags; the Japanese X form (FW-MED-021); English channel forms; raw pipe-delimited table rows; invented numbers, scenes or reader moments presented as real; any personal name in a credit or byline; re-running or revising the framework itself.

## F6 No additions rule
Only the F3 output in the F8 layers. No extra sections, no publication step, no X cut, no tactic brief in front of the Field output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any settled claim the run leaves provisional, D19 on every number and detail (must trace to the case sheet or the run), D7 on the credit line.

## F8 Reader layers
Order: ② Fields 1 to 7 in order, credit line exact and last in the Field output; then ③ plain block as the separate final container: 結論 / なぜ / 次にやること (up to 3, this week, in scope as draft checks) / スタッフへの伝え方. At most 3 numbers in the plain block and at most 3 jargon terms, each explained at first use. Plain wording: アイキャッチは最初に目に入る大きな画像, マガジンは記事をまとめる置き場所.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, self-check items, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: confirm the completed run, name form and budget, three titles and title tests, counted opening, headings outline, eyecatch and figure conversion, magazine and hashtag plan with the hold, Field 7 checks.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-MED-020` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Article plan for note / noteの記事の設計
- **Subject:** Media and budget
- **Core question:** What headline should our article have?
- **Template slide count:** 5
- **Visual layout and drawing structure:** three titles with the end that a list cuts off printed light, each held against three questions; then the article as a page, first screen and the rest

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
