---
name: grid-systems
legacy_id: FW-AD-002
version: "0.1.7"
description: "Set up a layout grid for one printed or screen piece with Müller-Brockmann's grid systems: format, content list, text setting, margins, columns, fields and a placement table. Use when a page, flyer, slide or screen looks untidy or needs a consistent layout before it is designed."
---

# Grid Systems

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
- Framework ID: FW-AD-002
- Framework name: Grid Systems
- Author credit: Grid Systems（ヨーゼフ・ミュラー＝ブロックマン、1981年）の方法に基づく。本書の本文は未所持であり、この内容は二次資料による。
- Skill version: v0.1.7
- Master: FW-AD-002 Master v1.2, settled 2026-12-20, amended 2026-12-21; Drive Doc ID recorded in the build record after upload)

## F2 Source pin and evidence discipline
- Source pin: secondary basis only. The author's book (Grid Systems in Graphic Design, Niggli, 1981) is not held. Pins: S1 WE AND THE COLOR book review and worked constructions; S2 iamarchie.com method essay; S3 Stanford SearchWorks and City of Melbourne Libraries catalogue records. All retrieved 2026-12-20.
- Evidence labels: [A] is not used in this skill, because no primary text is held. Rules carried from S1 to S3 are secondary. Reviewer coinages in S1 are [P] and are never used as framework terms. Local design choices are [Local].
- Absent evidence is written "not supplied", never filled in. Book-level wording and page locators are HOLD and never reconstructed.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)
MANDATORY OUTPUT RULES, FW-AD-002 Grid Systems. Every run produces exactly these fields, in this order, for one surface:
1. 対象物と判型: the piece being designed, its finished size (in millimetres for a print surface; for a screen surface, the one fixed viewport it is built for, stated as width and height in CSS pixels, with the surface and viewport named), and whether it is one surface or one page of a series. A screen specification covers that one viewport only; any other viewport is a new run. Viewport selection rule, in order: (1) a viewport named in the brief governs; (2) otherwise the run names the narrowest width the surface is actually read at, as a library application extension and never as the author's guidance, defaulting to a phone width of 360 CSS pixels where the surface's record names no width; (3) the chosen viewport and the rule step that chose it are recorded in this field, the fields are computed for that one viewport, and responsive behaviour and enlarged type stay HOLD.
2. 載せる中身の一覧: every content item that must appear (headline, body text blocks, images, tables, captions, prices, page number), each with its count and, for text, its approximate length. An item not in this list is not placed.
3. 本文の設定: the body typeface or typeface class, the body type size in points, and the line spacing (leading) in points. The leading is the line unit for everything that follows. This field is decided before fields 4 to 6.
4. 版面と余白: the type area's depth stated as a whole number of lines of the line unit, and the four margins (in millimetres for print; in CSS pixels for a screen surface).
5. 段と段間: the number of columns, the width of one column, and the gap between columns (in millimetres for print; in CSS pixels for a screen surface).
6. マス目: the number of rows, the total field count (columns times rows), the number of text lines in one field, and the check that the type area's line count plus one divides exactly by the number of rows, with one empty line between rows.
7. 置き方表: a table with one row per content item from field 2: the item, how many fields it occupies and which ones, and what its top and bottom edges align to.
8. やらないこと: the exclusions from the Master's exclusion list that this run applies, stated as guidance for this piece.
9. 合わない点と未確認: any content item that does not fit its field, any field left empty on purpose, and any input that was not supplied, each named plainly.
Credit line, printed exactly, as the last line of every framework output: 出典：Grid Systems（ヨーゼフ・ミュラー＝ブロックマン、1981年）の方法に基づく。本書の本文は未所持であり、この内容は二次資料による。

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output; the result is recorded with the build and never printed in an output)
- INV1 本文の文字サイズと行送りが、判型や段の分割より先に決まっているか。
- INV2 版面の総行数に1を足した数が、行方向のマス目の数で割り切れるか。
- INV3 マス目とマス目の間が、空の1行分だけになっているか。
- INV4 すべての要素の上下の端が、マス目の線と行の線にそろっているか。
- INV5 本文を読む段の1行の長さが、およそ7語から10語の目安から大きく外れていないか。外れている場合は、その扱いが「合わない点と未確認」に書かれているか。
- INV6 載せる中身にない大きさや種類のためのマス目を作っていないか。
- INV7 For a screen surface, is the one viewport recorded in output field 1 with the rule step that chose it (brief, narrowest width actually read at, or the 360 CSS pixel default), and are the fields computed for that one viewport only, with responsive behaviour and enlarged type left HOLD?

## F5 Exclusions (named; from the Master, section 13.3)
- Software default grids (a ready made 12 column overlay or template chosen before the type is set).
- Guides without rows (a column only overlay).
- Golden ratio or other proportion systems as a substitute for the line unit arithmetic.
- Copying the Swiss surface style as if it were the method.
- Placing or cropping an image by eye so its edges end between baselines.
- Any claim that a grid improves sales, inquiries or reading results.
- Responsive breakpoint systems and CSS grid frameworks (HOLD, not imported).
- Presenting the fixed viewport screen mode as the author's own guidance. The book gives no screen guidance; the mode is a library application extension and is named as one in the output.

## F6 No additions rule
The skill produces only the output in F3, wrapped in the reader layers of F8. No extra sections, no hand-off briefs, no copy or content advice, no production instructions beyond the specification itself. The plain explanation block is a chartered layer: it sits in its own bounded container after the framework output's reader order (see F8), the skill states here on its face that the block is explanatory and is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the framework's scope (checking the inventory, measuring the real text, confirming sizes), never selections or implementation plans outside that scope.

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

## F8 Reader layers (fixed shape; Master sections 15 and 16)
Order in every output: ① まず3行 box first (the conclusion in one sentence, one action this week naming who does what, what to decide today if anything); ② the full framework output of F3, unchanged in substance; ③ the plain explanation block from Master section 15 (結論, なぜ, 次にやること, スタッフへの伝え方, よくある心配と答え) last. Limits: at most 2 numbers in ① and at most 3 in ③; at most 3 jargon terms across ① and ③, each explained in plain words in the same sentence at first use; one running example, the reader's own piece; one analogy at most; no evidence tags, rule numbers, version labels or other frameworks in ① and ③; ① and ③ never claim more than ② and keep provisional points provisional.

## F9 Internal self-check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, and the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master's section 14 test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, rule numbers, other skills' framework IDs, evidence labels and builder commentary never appear in reader-facing output. The runtime self-check is run and recorded with the build; it is never reproduced in an output.

## F12 Custody
Every change is a new version saved as a new Doc beside the old. A new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7 order, with the section 11 contract)
1. For a screen surface, choose the one viewport by the viewport selection rule in F3 field 1 and record the chosen viewport and the rule step that chose it in field 1. Take the surface size and write the complete content inventory: every item that must appear, with counts and approximate text lengths. An item not in the inventory is not placed. If the inventory is not supplied, stop and record it.
2. Settle the body typeface, type size and line spacing from the real body text. The line spacing is the line unit for the whole run.
3. Construct the type area: choose a whole number of lines and the four margins.
4. Divide the type area into columns and a column gap. Check the reading column: about 7 to 10 words per line for English body text. For Japanese body text, the character count equivalent is an [Local] adaptation, flagged as such wherever it is used, never presented as the author's rule.
5. Divide into rows with exactly one empty line between rows. Check: line count plus one divides exactly by the row count. If it does not, change the line count or the row count; never stretch a field. Choose the smallest field count the inventory needs.
6. Place every inventory item in whole fields. State spans. Name deliberate empty fields. An item that fits no field goes to the misfits field, not onto the page by eye.
7. State the exclusions applied to this piece as guidance, then the misfits and not supplied inputs.
8. Print the credit line exactly, as the last line.
9. Run the F4 self-check and record the result with the build. Wrap the output in the F8 reader layers.

## Elements in brief (the Master's section 3 is the record)
Format and inventory; body text setting; line unit; type area and margins; columns and column width; column gap; rows, fields and the empty line; baseline alignment; placement and spanning; page number position. The worked grids in the source record are 8 fields (2 columns by 4 rows), 20 fields (4 by 5) and 32 fields (4 by 8).

## Conflicts register
- The book is not held, so no rule in this skill rests on a page locator. Any conflict between the secondary pins would be recorded here; S1 and S2 agree on the construction order and the empty line rule, and no conflict is open.
- Japanese line length: handled as an [Local] adaptation at procedure step 4, flagged in outputs that use it.

## Changelog
- v0.1.0, 2026-12-20: built from Master v1.0 under the prevention pack, including section F plain layer rules, section G shape gate, and the F4 amendment.
- v0.1.1, 2026-12-21: follows Master v1.1 (self-application fix). F3 fields 1, 4 and 5 now carry the screen-native form of the measure (one fixed named viewport in CSS pixels) beside the print form; F5 gains the exclusion against presenting that mode as the author's guidance. F8 reader order corrected to the Master's governing order (① box, ② framework output, ③ plain block); v0.1.0's F8 still stated the superseded ①, ③, ② order. No other rule changed.

- v0.1.2, 2026-12-21: follows Master v1.2 (re-run fix). F3 field 1 and the procedure now carry the viewport selection rule, and F4 gains INV7 recording the chosen viewport and its rule step. No other rule changed.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-AD-002` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Grid systems / グリッドシステム
- **Subject:** Making it
- **Core question:** How do we line up the words and pictures on a page?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a page with nine equal boxes true to scale and the five settings in order; then the same page with six things placed in the boxes
- **Drawing note:** the scene, items and counts in the layout line above come from the template's own sample. Keep the structure and draw this run's own page size, field count and content items.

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
