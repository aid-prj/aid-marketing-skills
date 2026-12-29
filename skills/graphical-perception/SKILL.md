---
name: graphical-perception
legacy_id: FW-AD-018
version: "0.1.5"
description: "Audit one graph with Cleveland and McGill's graphical perception: name the comparison the reader must make, which visual task it now needs, and a chart form that makes it easier to read accurately. Use when a chart is hard to read or misleads. To specify a new chart from data, use SK-A08."
---

# Graphical perception and encoding accuracy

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
- Framework ID: FW-AD-018
- Framework name: Graphical perception and encoding accuracy
- To specify a new chart from data, use `data-figures-and-charts` (formerly SK-A08).
- Author credit: Graphical Perception（ウィリアム・S・クリーブランド、ロバート・マギル、1984年）の方法に基づく。原典論文（JASA 79巻387号、531から554ページ）を所持し確認した。
- Skill version: v0.1.5
- Master: FW-AD-018 Master v1.0, settled 2026-12-20; Drive Doc ID recorded in the build record after upload)

## F2 Source pin and evidence discipline
- Source pin: Cleveland and McGill, "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods", JASA Vol. 79 No. 387 (September 1984), pp. 531-554, JSTOR scan PDF and read in full. Rules marked [A] in the Master rest on this paper with page locators.
- Evidence labels: [A] the pinned paper; [C] the authors' documented cases in the paper; secondary material (course summaries, the Heer and Bostock 2010 replication as reported secondarily) is marked secondary and never used for author wording; local design choices are [Local].
- Absent evidence is written "not supplied", never filled in. Values are never read off a drawing as if measured.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)
MANDATORY OUTPUT RULES, FW-AD-018 Graphical perception and encoding accuracy. Every run produces exactly these fields, in this order, for one graph:
1. 対象の図とデータ: the graph or draft being judged, where it appears, its size in use, and the data behind it (the values or the table), each value as supplied. A value not supplied is written as not supplied, never estimated from the drawing.
2. 一番大事な比べ方: the single most important comparison the reader must make with this graph, stated as who compares what against what. If the brief names several, the run ranks them and says which one this audit protects first.
3. 目の仕事の一覧: for each required comparison, the elementary perceptual task it currently requires, chosen only from the Master's six rank groups (1 position along a common scale; 2 position along nonaligned scales; 3 length, direction, angle; 4 area; 5 volume, curvature; 6 shading, colour saturation), with the rank group number.
4. 判定: whether the most important comparison sits on the highest task this data structure allows, and for every other comparison whether a higher task is available unused. Each judgment cites the comparison it belongs to from field 3.
5. 直し方: for every comparison that can move up, the replacement form, chosen only from the Master's replacement set (dot chart; grouped dot chart; bar chart read by position; grouped bar chart; framed rectangle; showing the difference directly as its own plotted value; small panels on identical scales), and what changes in the drawing. A comparison that cannot move up is named here with the reason.
6. やらないこと: the exclusions from the Master's exclusion list that this run applies, stated as guidance for this graph.
7. 合わない点と未確認: any comparison whose data was not supplied, any task identification that is uncertain between two rank groups, and any point where the evidence caution (the middle of the ordering is less settled) changes how strongly the judgment is stated, each named plainly.
Credit line, printed exactly, as the last line of every framework output: 出典：Graphical Perception（ウィリアム・S・クリーブランド、ロバート・マギル、1984年）の方法に基づく。原典論文（JASA 79巻387号、531から554ページ）を所持し確認した。

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output; the result is recorded with the build and never printed in an output)
- INV1 一番大事な比べ方が、図の種類の話より先に、比べるもの同士の形で書かれているか。
- INV2 必要な比べ方の一つひとつに、6つの順位グループの中から目の仕事が付けられているか。
- INV3 上の段の棒や円グラフの切り分けを「共通のものさしでの位置」と取り違えていないか。
- INV4 一番大事な比べ方が、そのデータで使える一番正確な目の仕事に乗っているか。乗っていない場合は、直し方が書かれているか。
- INV5 直し方が、マスターの直し方の一覧の中の形だけになっているか。
- INV6 色の濃さや色の種類で数量を比べる話を、順位のある目の仕事として扱っていないか。
- INV7 データの数字を変えず、足さず、図から目分量で読み取った数字を本物の数字として書いていないか。

## F5 Exclusions (named; from the Master, section 13.3)
- Mackinlay's APT expressiveness and effectiveness rankings and any later channel ranking system.
- Bertin's visual variables as a ranking.
- Colour hue as a quantitative encoding with a rank.
- Treemaps, 3D charts and other forms prescribed as replacements (prescriptions come only from the Master's replacement set; an existing form of any kind may still be audited).
- Any claim that a redesign improves sales, inquiries, liking or trust.
- Reading values off a drawing by eye and presenting them as the data.

## F6 No additions rule
The skill produces only the output in F3, wrapped in the reader layers of F8. No extra sections, no hand-off briefs, no message or data collection advice. The plain explanation block is a chartered layer: it sits in its own bounded container in the F8 reader order, the skill states here on its face that the block is explanatory and is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the framework's scope (checking the data table, redrawing the prescribed form, confirming reader extraction), never selections or implementation plans outside that scope.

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
Order in every output: ① まず3行 box first (the conclusion in one sentence, one action this week naming who does what, what to decide today if anything); ② the full framework output of F3, unchanged in substance, headed as the detailed part; ③ the plain explanation block from Master section 15 (結論, なぜ, 次にやること, スタッフへの伝え方, よくある心配と答え). Limits: at most 2 numbers in ① and at most 3 in ③; at most 3 jargon terms across ① and ③, each explained in plain words in the same sentence at first use; one running example, the reader's own graph; one analogy at most; no evidence tags, rule numbers, version labels or other frameworks in ① and ③; ① and ③ never claim more than ② and keep provisional points provisional.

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
1. Write the comparison set: every comparison the reader must make, with the single most important one named. If it is not supplied, record it and issue the audit as provisional.
2. For each comparison, identify the task the current graph requires, from the six rank groups only: 1 position along a common scale; 2 position along nonaligned scales; 3 length, direction, angle; 4 area; 5 volume, curvature; 6 shading, colour saturation. A divided bar's upper segment is length, never position. A pie slice is angle. Colour hue gets no rank.
3. Judge the most important comparison first: does it sit on the highest task this data structure allows? Then each remaining comparison.
4. Prescribe replacements from the replacement set only: dot chart; grouped dot chart; bar chart read by position; grouped bar chart; framed rectangle; showing the difference directly as its own plotted value; small panels on identical scales. State what changes in the drawing. A comparison that cannot move up is named with its reason.
5. State the exclusions applied, then the misfits and unconfirmed points. Where a task identification is uncertain between two groups, judge on the lower group and record it.
6. Print the credit line exactly, as the last line.
7. Run the F4 self-check and record the result with the build. Wrap the output in the F8 reader layers.

## Elements in brief (the Master's section 3 is the record)
Six rank groups: 1 position along a common scale; 2 position along nonaligned scales; 3 length, direction, angle; 4 area; 5 volume, curvature; 6 shading, colour saturation. Groups 3, 5 and 6 are ties inside the group in the paper. Colour hue and density are excluded by the authors for quantitative ranking.

## Conflicts register
- The grouped ordering is the authors' hypothesised ordering, partly tested. Judgments state it at that strength. The secondary replication caution (angle closer to length in 2010) is carried in field 7 where a group 3 internal claim would bite; it does not change any prescription in the settled cases, because all prescriptions move comparisons to group 1.
- No other conflict is open.

## Changelog
- v0.1.0, 2026-12-20: built from Master v1.0 under the prevention pack, including section F plain layer rules, section G shape gate, and the F4 amendment.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-AD-018` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Graphical perception / グラフの読み取りやすさの順位
- **Subject:** Making it
- **Core question:** Can people read the difference in this chart?
- **Template slide count:** 5
- **Visual layout and drawing structure:** the six ways to show an amount in order of exactness; small pie charts move by an arrow to dots on one scale; then two pies redrawn as dots
- **Drawing note:** the scene, items and counts in the layout line above come from the template's own sample. Keep the structure and draw this run's own audited chart, its data and the replacement form chosen in field 5.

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
