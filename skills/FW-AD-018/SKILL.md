# SKILL: FW-AD-018 Graphical perception and encoding accuracy v0.1.0

## F1 Header block
- Framework ID: FW-AD-018
- Framework name: Graphical perception and encoding accuracy
- Author credit: Graphical Perception（ウィリアム・S・クリーブランド、ロバート・マギル、1984年）の方法に基づく。原典論文（JASA 79巻387号、531から554ページ）を所持し確認した。
- Skill version: v0.1.3
- Master: FW-AD-018 Master v1.0, settled 2026-12-20 (local master.md in the lane folder; Drive Doc ID recorded in the build record after upload)

## F2 Source pin and evidence discipline
- Source pin: Cleveland and McGill, "Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods", JASA Vol. 79 No. 387 (September 1984), pp. 531-554, JSTOR scan PDF held locally in the lane folder and read in full. Rules marked [A] in the Master rest on this paper with page locators.
- Evidence labels: [A] the pinned paper; [C] the authors' documented cases in the paper; secondary material (course summaries, the Heer and Bostock 2010 replication as reported secondarily) is marked secondary and never used for author wording; local design choices are [AID].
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

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-AD-018-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-AD-018-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
