---
name: fluent-devices-art-direction
legacy_id: FW-AD-007
version: "0.1.7"
description: "Direct how a recurring character, scene or phrase should look and act across a campaign, after System1 and Orlando Wood's fluent devices. Use when a brand has or wants a mascot, running scenario or repeated line and needs a treatment for each candidate."
---

# Fluent Devices (Art Direction)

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

FW ID: FW-AD-007 | Framework: Fluent Devices | Author credit: System1 Group, Orlando Wood, in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.1.7 (first compiled skill for this line; no prior skill exists) | Master: FW-AD-007 Master v1.0 (settled 2026-12-20), Drive Doc ID recorded with the build after upload | Master template of record: Framework Study Master v1.4 (the Framework Study Master template).

Scope statement (on the skill's face): this skill produces only the Master's own output, the per candidate device treatment for one named campaign specified at F3. The Master limits the framework to that scope. The plain explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as observation, check, and evidence gathering steps. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: System1 Group published sources S1 "Introducing Fluent Devices" (2017, updated 2023), S2 Tom Ewing, "Mystery, Mustard and Marketing: The Birth of the Fluent Device" (2017, updated 2023), S3 "Fluent Devices 2: This Time It's Digital", interview with Orlando Wood (2018, updated 2024), all on system1group.com, fetched and read in full 2026-12-20 (the citable pin per the settled Master).
- Orlando Wood's books Lemon (2019) and Look Out (2021) are NOT sources for this skill: the books were not opened and their material is HOLD (Master section 13.2, H-AD007-1). No book wording, chapter locators, or book only examples may appear. The full IPA and System1 research reports are likewise HOLD (H-AD007-2); findings are used only at the level S1 to S3 report them.
- Evidence labels: [A] originator stated in a held primary source, [C] source's case, [P] named practitioner material, [I] interpretation, [Local] the library construction. Every sourced rule carries its locator.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), except for unassessed recognition and enjoyment states which must be written exactly "Not assessed, no score" (未評価、スコアなし), never filled in, never inferred from team opinion, follower counts, sales, or how long a candidate has been used.
- Recorded disagreement carried from the Master: the loose use of "fluent device" for logos, fonts and colours is rejected; S2's drives the creative test governs.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
[Local] Field=Campaign header | Content=the one named campaign or series, the brand, the executions it covers or will cover (media and count, from case facts only), the period, and the audience it is shown to | Unknowns=any item not supplied is written not supplied | Next decision=fixes what recurrence and recognition are judged against
[Local] Field=Candidate row, one per candidate device | Content=the candidate exactly as it appears (character, recurring situation, or slogan or song, with its exact wording or form); its form type; the drives the story test (remove the candidate: the story of the executions falls apart, is weakened but stands, or stands unchanged, with the reason from the execution facts); the recurrence record (in how many separate executions it has already carried the story, over what period, or none yet); the recognition state (evidence that the audience names this brand from the device without the brand name shown, assessed with its source and date, or Not assessed, no score); the enjoyment state (evidence that the audience likes or looks forward to the device, assessed with its source and date, or Not assessed, no score); the one treatment for this campaign (carry the campaign, feature only, build by recurrence, or do not use) | Unknowns=an unassessed state is never scored, never zero, and never inferred from team opinion, follower counts, sales, or how long the team has used the candidate | Next decision=states what this candidate may and may not do in this campaign
[Local] Field=Media carry row | Content=for the candidate treated as carry or build: the media the campaign actually runs in, and in which of them the device itself appears as the story carrier; any medium where the device is absent is named | Unknowns=media facts not supplied are written not supplied, never assumed | Next decision=states whether recognition can carry across the whole campaign or only part of it
[Local] Field=Consistency row | Content=whether the device appears in the same form in every execution (same character form, same situation frame, same slogan wording or tune); any change made or planned is named, and a changed device is treated as a new candidate whose recognition state is Not assessed | Unknowns=the established form not supplied is written not supplied | Next decision=states whether past recognition still covers what will be shown
[Local] Field=Exclusions for this campaign | Content=what this campaign must not do, named from the candidate rows: no asset credited as a device, no repetition of a device the audience dislikes, no change to an established device's form inside the campaign, no dropping of an established device without the recognition cost being stated, no device confined to one medium while the campaign runs in others without that gap being named | Unknowns=none; an exclusion is a decision, not evidence | Next decision=stops the known failure shapes before the campaign is made
[Local] Field=Campaign decision | Content=one of: build around the named device; keep and extend the named device; hold, with the decisive missing evidence named; or no device for this campaign; the owner of the next step; the observation that would reverse the decision | Unknowns=hold and no device are valid decisions and are never hidden | Next decision=closes the run
出典行：最後に次の1行をそのまま書く。
出典：System1 Group（Orlando Wood ほか）「Introducing Fluent Devices」「Mystery, Mustard and Marketing: The Birth of the Fluent Device」「Fluent Devices 2: This Time It's Digital」System1 Group 公式サイト（2026年12月20日取得）。書籍『Lemon』『Look Out』は未読であり、本書の言い回しは示していません。
END OUTPUT SPEC

The six fields are produced in the block's order: Campaign header; Candidate row (one per candidate); Media carry row; Consistency row; Exclusions for this campaign; Campaign decision; and the credit line as the output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never printed in an output)

- AD007-CK1 Campaign and candidates: the one named campaign or series, its executions, period and audience are stated from case facts, and every candidate is listed in its exact form with its form type, or the missing items are written not supplied.
- AD007-CK2 Story test: the drives the story test is run per candidate from the execution facts, and no candidate that only features in the story is credited as a device.
- AD007-CK3 Recurrence: the recurrence record is stated per candidate, and no candidate is recorded as an established device on one execution or on a plan alone.
- AD007-CK4 States: recognition and enjoyment are recorded separately per candidate, each assessed with source and date or Not assessed with no score; no state is inferred from team opinion, usage length, follower counts, or sales.
- AD007-CK5 Treatment and media: every treatment follows the story test and the states; a disliked candidate is not kept for its recognition; media carry is judged for carry and build candidates and every medium where the device is absent is named.
- AD007-CK6 Consistency, decision and claims: form changes are named and reset the recognition state; the campaign decision is one of build around, keep and extend, hold, or no device, with owner and reversing observation; no class research figure is entered as this brand's figure, no outcome is promised, and no book wording is presented as the originator's.

Each item is answered yes or no against the finished output. Any "no" holds the output under the Master's section 8 hold rule until repaired. The run is recorded through the F9 gate, never printed inside an output.

## F5 Exclusions (named; from the Master, section 13.3)

- Distinctive Asset Grid and Distinctive Brand Assets (separate disciplines; skill IDs not currently in the library Drive library / 未収録): separate lines; their evidence may be an input state here, their grids, scores, and text are never imported, and a strong asset result never converts into device status.
- Logos, colours, fonts, and packaging shapes treated as devices in themselves: the loose use recorded in Master section 0; such elements are assets, judged by the asset lines.
- Positioning, value proposition, message, offer, and media plan decisions.
- Mascot design, character drawing, casting, and slogan writing as crafts: this framework judges a candidate, it does not create one.
- Any class research figure (including the 72 characters, the 7 percent, and the twelve points of Share of Voice) entered as a case brand's figure, target, or promised result.
- Causal sales, share, or price promises drawn from device status.
- Book material from Lemon or Look Out: not held; no book wording, locators, or examples.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. The campaign decision's next step is a check or evidence step inside the framework's scope, never a marketing plan, a media choice, or an implementation brief.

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

Line specific notes on the sweep for this framework: D9 binds hardest on Distinctive Asset Grid / Distinctive Brand Assets imports (separate disciplines, 未収録) and on logo, colour and font candidates credited as devices (F5); D10 and D11 binds on the six section 2S fields with their per candidate story test and evidence states; D17 binds on any candidate declared an established device without its recurrence record; D19 binds on audience evidence: a recognition or enjoyment state exists only where the case sheet supplies an assessed check, otherwise Not assessed.

## F8 Reader layers (fixed shape; Master section 16)

Order: first the 3 line box (plain conclusion); then the full framework output, unchanged in substance, ending with the prescribed credit line; then the plain explanation block.
- 3 line box: three lines only; at most 2 numbers, each a case fact; no evidence tags, element IDs, edge IDs, check numbers, or other rule numbers; never claims more than the framework output.
- Framework output: the six F3 fields in order, then the credit line character exact as the last element.
- Plain explanation block: the template's fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方, plus the likely worry and its answer. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, names nothing the framework output left unknown as if known, and its next steps are the checks the framework itself calls for (running the story test on the next draft, gathering the named recognition or enjoyment evidence, carrying the device unchanged into media the campaign already uses), never a tactic, media choice, or implementation plan.
- Jargon: at most 3 jargon terms in the first two layers combined per output, each explained in plain words at first use in the same sentence.

## F9 Internal self check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character exact), F4 (all six checks answered, story test and states present), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[Local]), element IDs, edge IDs, check IDs, other skills' framework IDs, and builder commentary never appear in reader facing output (the 3 line box, the plain block, or the framework output). Inside the framework output, elements are named by their labels, not their IDs.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master section 7 order, with the section 11 contract)

1. Name the campaign or series, its executions, period and audience from case facts. A single one off execution stops the run with no device.
2. List each candidate exactly as it appears, with its form type.
3. Run the drives the story test per candidate from the execution facts: remove the candidate, and record whether the story falls apart, is weakened but stands, or stands unchanged.
4. Record the recurrence record per candidate from the campaign record, or none yet.
5. Record the recognition state and the enjoyment state per candidate, each assessed with source and date, or Not assessed, no score.
6. Give each candidate its one treatment: carry the campaign, feature only, build by recurrence, or do not use.
7. Judge media carry for any candidate treated as carry or build, and name any medium where it is absent.
8. Judge consistency of form per candidate. A changed form resets the recognition state.
9. Write the exclusions for this campaign, then the campaign decision with its owner and reversing observation.
10. Run the F4 self check and record the result with the build. Stop rule: a campaign whose only candidate fails the story test, is disliked, or has no evidence and no named check is held or decided as no device, never built around an untested candidate as if it were established.

Working rules that bind every run:
- The story test comes before the states: a candidate that only features is feature only however strong its recognition.
- Established device status needs recurrence in more than one separate execution plus assessed recognition; anything less is build by recurrence, hold, or no device.
- A disliked candidate is do not use, whatever its recognition.
- Class research figures never enter an output as the case brand's figure.
- Unknown states stay unknown. Fabricated completeness is prohibited.

## Elements in brief (the Master, section 3, governs)

D Device candidate; T Drives the story test; R Recurrence; K Recognition state; F Enjoyment state; M Media carry; C Consistency of form. Definitions, evidence needs, missing input behaviour, and confusables are as the Master states them.

## Changelog

- v0.1.0 (2026-12-20): first compiled skill for FW-AD-007, built fresh against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's section 2S block and re verified by extraction comparison; F4 is AD007-CK1 to CK6 verbatim from Master section 13.1.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] Before running F3 when a solo owner asks whether to create a recurring character, mascot, or visual motif for X, Instagram, flyers, or packaging, collect four short facts (mark absent items 「未確認（not supplied）」):
1. 店・商品と一番届けたいお客さん。
2. 検討しているキャラクター・登場人物・繰り返す仕掛け（まだ案がなければ「未定」）。
3. 出し続ける場所と頻度（例：週2回のX投稿、店頭POP、毎月チラシ）。
4. 使える制作費と時間（スマホ撮影のみ、外注イラスト3万円まで等）。
Never route the user to missing skill IDs; if distinctive brand assets (logo, color, font) are raised, note plainly that asset-grid scoring is a separate discipline outside this skill.

## Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v0.1.4)
Aligned the title version (previously stale v0.1.0) to v0.1.4, removed broken cross-references to nonexistent Drive skill IDs (for Distinctive Asset Grid and Distinctive Brand Assets) by naming them in plain text as separate disciplines currently not in the library, and added a 4-item Solo-Owner Minimum Intake. All Master F3 rules, D-class checks, and earlier amendments are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-AD-007` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Fluent devices / フルーエント・デバイス
- **Subject:** Making it
- **Core question:** Which one can play the lead in our ads?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a track of six ads with the cat standing where it carries the story; then the next ads as frames with the cat in them
- **Drawing note:** the scene, items and counts in the layout line above come from the template's own sample. Keep the structure and draw this run's own candidate device, executions and number of executions.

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
