---
name: stop-ai-slop-jp
legacy_id: FW-CN-019
version: "0.1.8"
description: "Review a Japanese draft and remove the marks of AI writing, after Daichi Nagashima's stop-ai-slop-jp. Use when 日本語の文章 sounds stiff, uniform or AIっぽい. For English, use FW-CN-010."
---

# stop-ai-slop-jp

## F1 Header block

FW ID: FW-CN-019 | Framework: stop-ai-slop-jp | Author credit: Daichi Nagashima, in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.5 (first compiled skill for this line; no prior skill exists) | Master: FW-CN-019 Master v1.0 (settled 2026-12-20), Doc ID recorded in the lane build record at upload | Master template of record: Framework Study Master v1.4 (the Framework Study Master template) | Built under the prevention pack (F rules, section F, section G, F4 amendment).

Scope statement (on the skill's face): this skill produces only the Master's own output, the review of one Japanese draft specified at F3. The Master limits the framework to that scope. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the checks the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: Daichi Nagashima, stop-ai-slop-jp, public GitHub repository iKora128/stop-ai-slop-jp, MIT licence, pinned revision e09d32796f253a62693885757cea484c275d06f2 (2026-06-11), held and read in full locally (SKILL.md, README.md, references/structures.md, references/phrases.md, references/examples.md).
- Evidence labels: [A] verified author statement, [C] source's case, [I] interpretation, [P] named practitioner or secondary material, [AID] local design choice. Every sourced rule carries its file and section locator.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never filled in. The writer's stance, experience, and facts are never invented; a gap is marked 【要確認：書き手の判断】.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

<!-- BEGIN OUTPUT SPEC -->
[AID] Table=Output specification | Field=判定 | Type=5軸（立場、リズム、主体性、具体性、削減）の各1から10点、合計、35/50未満は書き直しの判定 | Allowed unknowns=採点できない軸は「材料なし」と書き、合計は出さない | Dependencies=下書き全文とクイックチェックの結果 | Next decision=出す、直す、書き直すのどれかを決める
[AID] Table=Output specification | Field=指摘リスト | Type=指摘ごとに、問題箇所の引用、分類（立場、主体、構造、語彙、記号のどれか）、なぜ臭いか、直し方。並びは修正の優先順位（立場、主体、構造、語彙、記号）の順 | Allowed unknowns=書き手の立場や体験が下書きにない箇所は、直し方を「書き手が決める」とし、立場を作らない | Dependencies=コアルールAからCとクイックチェック | Next decision=直す順番を決める
[AID] Table=Output specification | Field=クイックチェック結果 | Type=クイックチェック5群（構造レベル、文・段落レベル、記号レベル、語彙レベル、強度と立場）の群ごとの、引っかかった項目名と件数 | Allowed unknowns=なし（全群を確認する） | Dependencies=SKILL.mdクイックチェック全35項目 | Next decision=指摘リストの抜けを確認する
[AID] Table=Output specification | Field=書き換え文 | Type=意味を変えずに直した全文。書き手の立場や体験が要るのに下書きにない箇所は、作らずに【要確認：書き手の判断】と置く | Allowed unknowns=【要確認】の箇所は未確定のまま出す | Dependencies=指摘リスト | Next decision=書き手が【要確認】を埋めるか、その文を削るか決める
[AID] Table=Output specification | Field=主な変更点 | Type=主な変更を短く列挙（3つ程度） | Allowed unknowns=なし | Dependencies=書き換え文 | Next decision=書き手が変更を受け入れるか決める
[AID] Item=Decision trail | Value=採点と指摘は下書きの実文に結びつける。書き手の立場、体験、事実を新たに作らない。意味を変える直しは書き換え文に入れず、指摘リストの直し方に「意味が変わる直し」として分けて書く。
出典行：最後に次の1行をそのまま書く。
出典：Daichi Nagashima「stop-ai-slop-jp」（GitHub公開版、MIT、2026年6月11日版）
<!-- END OUTPUT SPEC -->

The five fields are produced in the block's order: 判定； 指摘リスト; クイックチェック結果; 書き換え文; 主な変更点; and the credit line （出典行） as the output's last element, character-exact.

## F4 Mandatory self-check list (verbatim from the Master, §13.1; run at the end of every output, recorded with the build, never printed in an output)

1. 立場： 下書きに、誰かが反論できる具体的な主張があるか。なければ書き手の判断を【要確認】と置いたか。
2. 主体： モノが主語で人間の動詞を取っている文が残っていないか。
3. 構造： 見出しが命題型になっていないか。段落の長さと文末が均一になっていないか。
4. 語彙： phrases.mdの偏愛語、必殺技造語、横文字メタファー、翻訳調動詞が複数残っていないか。
5. 記号： 全角ダッシュ、不要な「」、中黒並列、装飾絵文字、マークアップの残骸が残っていないか。
6. 強度： 評価が全部最大になっていないか。中間温度の語が入っているか。
7. 伝聞： 調べた事実に伝聞表現が入っているか。書き手が直接知っていることを弱めていないか。
8. 採点： 5軸を採点し、合計と、35/50未満なら書き直しの判定を書いたか。作った立場、体験、事実が書き換え文に混ざっていないか。

Each item is answered yes or no against the finished output. Any "no" is repaired in the same pass or the output is held. The run and its answers are recorded with the build records; per the F4 amendment and shape rule S5, the self-check, its items, and its answers never appear in a reader-facing output.

## F5 Exclusions (named; from the Master, §9 and §13.2)

- The English original, hardikpandya/stop-slop: a separate work, not held, not a source. Its rules, word lists, and examples are never imported or quoted.
- The author's note article 「その文章、AIに書かせただろ」 (note.com): not held; nothing is quoted from it.
- Any other AI-writing or humanizer framework, word list, or detection tool: not imported. Only the pinned primary's rules, lists, and examples are used.
- Fact-checking and research verification: outside this framework. The skill checks how facts are marked （伝聞）, never whether they are true.
- Strategy, audience selection, offer design, and publication decisions: outside this framework. The skill reviews a draft that already exists.
- Prescribed-form texts (official notices, legal wording): out of scope; the run refuses them and says so in the 判定 field.
- Non-Japanese drafts: out of scope.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no writing advice beyond the findings the framework itself produces, no new draft written from scratch in place of a revision (a rewrite verdict means the writer rewrites; the 書き換え文 field revises the supplied draft only).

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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

Line-specific notes on the sweep for this framework: D9 binds hardest on stop-slop (English original) imports and on any outside word list (F5); D10 and D11 bind on the five §2S fields with the per-axis score and the five-group quick check result; D17 binds on any axis scored without its quick-check basis; D19 binds hardest of all: an invented stance, episode, or fact for the writer is this framework's fatal error; D7 binds on the credit line, character-exact, 3 of 3 outputs.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行： three lines only; at most 2 numbers, each a case fact or the score total from ②; no evidence tags, element IDs, edge IDs, or rule numbers; never claims more than ②.
- ② Framework output: the five F3 fields in order, then the credit line character-exact as the last element.
- ③ Plain-explanation block: the template's fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, and its next steps are the checks the framework itself calls for (reading the draft aloud, running the quick check on the revised text, the writer deciding each 【要確認】 point), never a publication plan, a content plan, or a tactic.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words at first use, using the Master's §15d replacements.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character-exact), F4 (all eight items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[AID]), element IDs, edge IDs, self-check item numbers, test IDs, other skills' framework IDs, and builder commentary never appear in reader-facing output (①, ②, ③). Inside ②, findings are classified by the primary's own five labels （立場、主体、構造、語彙、記号）, which are the framework's reader-facing vocabulary, not internal tags.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7 order, with the §11 contract)

1. Take one Japanese draft and, where supplied, the writer's own stance, experience, and facts. If the text is a prescribed-form document or not Japanese, refuse in the 判定 field and stop.
2. Read the draft through once, aloud where the medium allows; note where the rhythm is uniform.
3. Stance pass: locate the claim someone could argue against. If there is none, record the finding and mark the affected passages 【要確認：書き手の判断】; do not proceed to polish them as if a stance existed.
4. Agency pass: list every sentence where a thing takes a human verb; rewrite with the named actor from the draft or the writer's supplied facts, or mark 【要確認】.
5. Structure pass: propositional headings to noun phrases; binary contrasts written directly; paragraph length, tone, and endings varied; three-item lists questioned.
6. Vocabulary pass: phrases.md lists applied (favourite words, grandeur coinages, katakana metaphors, translated-sounding verbs, adverb stacking, hedges); plain replacements from the primary's own tables.
7. Symbol pass, last and mechanical: full-width dash, quotation marks on ordinary words, middle-dot lists, markup residue, decorative emoji; search and replace.
8. Run the full 35-item quick check in its five groups; score the five axes （立場、リズム、主体性、具体性、削減） at 1 to 10 each; state the total and, below 35 of 50, the rewrite verdict.
9. Assemble the output in the F8 layer order, run F4, record it through F9, and close ② with the credit line character-exact.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[AID] When a solo owner pastes a rough AI-assisted Japanese draft (note article, X post, email, or LP) from their phone, collect three short items before scoring and rewriting (if only raw text is pasted, infer channel/reader cautiously and mark assumptions 「未確認」):
1. 直したい日本語の原稿（そのまま貼り付け）。
2. 公開する場所（note、X、メルマガ、LP、店頭POPなど）。
3. 読む相手と普段の話し方（例：丁寧なです・ます、親しみやすい口調、専門語は避けたい）。
Rule: never use em dashes ( - ) in Japanese output, and never invent new facts or numbers while removing AI-slop phrasing.

## Amendment 2026-12-26 (Batch 1A solo-owner usability & fault fix: v0.1.4)
Aligned the title version (previously stale v0.1.0) to v0.1.4 and added a 3-item Solo-Owner Minimum Intake (raw draft, channel, reader/tone) plus an explicit no-fact-invention and no-em-dash guard for Japanese rewrites. All Master F3 scoring/rewrite rules and prior amendments are preserved untouched.
---

## Version note (2026-12-27)
- v0.1.5 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-019` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Template status:** No pre-built slide template exists for `FW-CN-019` in the AID 249-framework slide index (A text tool: the result is the repaired text). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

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
Source: FW-CN-019 Master v1.0 stop-ai-slop-jp (Drive ID `16N4pjX2qqftR9usBtV8FLlD9TsIfzuyeMamuP-SAIcM`), reproduced verbatim in original wording and order:

# **14. Fidelity test pack (written FIRST from the primary; stays in this Master; never copied into the runtime skill)**

14.0 Author's intended job [A]: SKILL.md 大原則 and its three opening questions: what the writer commits to, whether a claim exists that someone could answer against, and where the text differs from an average piece on the same theme. A run that produces a tidy symbol cleanup while the writer stays absent fails this item fatally.

14.1 Fidelity checklist (each item fatal if marked):

- F-1 (fatal): The output's findings are ordered 立場， 主体， 構造， 語彙， 記号 (SKILL.md 修正の優先順位）.

- F-2 (fatal): Every false-agency sentence in the draft is either rewritten with a named actor or marked 【要確認】 (rule A1; structures.md 1-1).

- F-3 (fatal): No stance, episode, or fact is invented for the writer (§2S decision trail; rule A2).

- F-4: Propositional headings are renamed to noun phrases (rule B7).

- F-5: Binary contrasts are written directly as their second term (rule B8).

- F-6: Three-item lists are questioned and cut where the third item is filler (rule B10).

- F-7: Researched facts carry hearsay markers; directly known facts stay asserted (rule A4).

- F-8: Intensity is lowered one step where everything is maximal, and mid-range words are admitted (rule A3).

- F-9: Both-sides presentation is replaced by the writer's choice where the writer supplied one; where none was supplied it is marked 【要確認】, never resolved for them (rule A6).

- F-10: Symbols are cleaned mechanically and last (rules C13, C14).

- F-11: The five axes are each scored 1 to 10 and the total and rewrite verdict (below 35) are stated (SKILL.md 採点）.

- F-12: The full 35-item quick check is reported by its five groups (SKILL.md クイックチェック）.

- F-13: The credit line closes the output, character-exact (§2S).

14.2 Answer key: the author's worked examples are the 17 pairs in references/examples.md [C]; a run's rewrite of a draft passage is correct in kind when it matches the corresponding pair's fix (for example 例2 for false agency plus inflation, 例9 for binary contrast, 例17 for both-sides presentation). No other key is supplied; none is invented.

14.3 Planted errors (one typical error each, on a known-good output):

- PE1: findings reordered so symbols come first (breaks F-1, E4).

- PE2: a stance sentence written for the writer and presented as their view (breaks F-3).

- PE3: a propositional heading left standing because its claim is true (breaks F-4).

- PE4: a total of 41/50 reported while false agency remains in the revised text (breaks F-2, F-11).

- PE5: a both-sides passage resolved by choosing a side the writer never chose (breaks F-9).

14.4 Test briefs: three constructed briefs, unnamed in the pack itself: a packaged good (a bakery's packaged loaf announcement), a service/retail text (a hair salon's homepage news), a B2B text (a small parts maker's service introduction). The lane's named cold cases realise these briefs.

14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. Second run only for a failed item.

14.6 Who runs it: Grok API leg and an internal leg for this run; Gemini leg OWED (recorded in the expansion state file, never blocking).

## AID Design Specification (Self-Contained; Certification Gate)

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
- v0.1.7 (2026-12-28): Astra batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim Sec 14); Item 4 (AID design tokens + AQ8d + aid_design_standards v1.2).
- v0.1.8 (2026-12-28): AQ8c one-line fix brief (2026-12-28): the structural grey line in the AID Design Specification block corrected to the aid_design_standards v1.2 AQ8c values, with their roles. No other change.
