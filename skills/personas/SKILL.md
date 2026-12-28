---
name: personas
version: "0.1.8"
description: "Build personas from observed behaviour and choose one primary persona, after Alan Cooper and Robert Reimann. Use when designing a website, app or service. For a single person in one situation, use personas."
---

# Personas

## F1 Header block
Canonical slug: personas | Framework: Personas (composite user archetypes and type designation, inside Goal-Directed Design) | Author credit: Alan Cooper and Robert Reimann, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.4 | Master: personas Master v1.1 (settled 2026-12-20, amended 2026-12-21) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: held primary, Alan Cooper and Robert Reimann, About Face 2.0: The Essentials of Interaction Design (Sams Publishing, 2003), Chapter 5 read first hand (the sections "Personas", "Goals", and "Constructing Personas" in full); Pruitt and Grudin and Dubberly used as labelled cross-checks [P]. No element of this skill rests on an unread chapter, and no page number is claimed.
Scope statement, on the skill's face: this skill produces only the Master's own output, a designated cast of personas for one named product or service, specified at F3. It builds the cast from observed behavior (variables, mapping, patterns), synthesizes personas with goals, and designates one primary persona per interface. It does not produce feature lists, screen designs, prices, or campaigns; it does not segment a market by demographics; it never presents an average, a stereotype, or an invented cast as personas. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the observation, checking, and designation steps the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Alan Cooper and Robert Reimann, About Face 2.0: The Essentials of Interaction Design, Sams Publishing, 2003, Chapter 5, Modeling Users: Personas and Goals; text layer read 2026-12-20 through the retrieved full text record, the three persona sections in full. Cross-checks [P]: Pruitt and Grudin, "Personas: Practice and Theory", read 2026-12-20; Dubberly, "Alan Cooper and the Goal Directed Design Process", Gain, 2001. Evidence labels: [A] the pinned book, [C] a documented case in a source, [I] interpretation, [P] named practitioner or owner material, [AID] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No effect size for personas is supplied by the pinned source, and no run states one; the counts a run may carry are the source's method counts (variables per role, cluster size, goal counts) and the case facts (subject counts, ranges), nothing else.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Personas** (`personas`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build personas from observed behaviour and choose one primary persona, after Alan Cooper and Robert Reimann. Use when designing a website, app or service. For a single person...):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：対象の製品またはサービスの名前、設計の対象となる画面または接点、決める人の名前、適用を始める日。
2. 決めること：誰を設計の中心に置くかを一文で書く（主要ペルソナの名前を含む）。やらないことも同じ行に書く。
3. 調査の土台：観察と聞き取りの対象（人数と役割）、使った補助資料（関係者の見方、市場調査、文献のどれか）を書く。直接の観察がない場合は、その不足を明記し、観察の手順を先に置く。仮説として置いた役割や行動が、調査で支持されたか、変わったかも書く。
4. 行動変数の一覧：役割ごとに、観察された行動の変数（活動、態度、技能、動機、環境、つまずきの範囲）を並べる。変数は行動のものが中心で、年齢などの属性は行動に効く場合だけ添える。
5. 行動パターン：複数の変数にわたって集まった対象者の集まりを、パターンとして書く。各パターンには、行動の間に論理的なつながりがあることを確かめた結果を添える。つながりのない偶然の一致は、パターンにしないと明記する。
6. ペルソナの一覧：パターンごとに1人。名前（姓と名）、類型（次の項目で指定）、行動の特徴（箇条書き）、使う環境、典型的な1日の流れ、今のやり方と不満、関係する他者、目標（達成したい目標は3つから5つ、体験の目標は0から2つ、人生の目標は0か1つ）、物語の要約を書く。詳しさは調査の深さを越えない。
7. 類型の指定：主要ペルソナは画面ごとに1人。主要ペルソナは、他の誰に向けた設計でも満足できない者として、目標の比較で確かめた結果を添える。副次ペルソナには、主要の設計に追加で必要な1つか2つの要望を書く。補完ペルソナ、顧客ペルソナ、提供先ペルソナ、否定ペルソナは、いる場合だけ理由とともに書く。
8. 完全性と重複の確認：ペルソナ同士が少なくとも1つの重要な行動で違うことを確かめた結果を書く。属性だけで違うペルソナは、統合するか作り直す。調査の範囲に欠けがある場合は、追加の観察の手順を書く。
9. やらないこと：この出力で扱わないものを名前で挙げる（例：属性だけの市場区分、平均的な利用者像の作成、別の製品への流用、機能や画面の設計そのもの）。
10. 出典行：最後に次の行をそのまま置く。
出典：Alan Cooper、Robert Reimann『About Face 2.0: The Essentials of Interaction Design』（Sams Publishing、2003年）。ペルソナは実際の利用者の観察から作る複合的な典型像であり、各画面の設計は1つの主要ペルソナに向けて行う。
<!-- END OUTPUT SPEC -->
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 直接の観察が土台にあるか。ない場合は、不足が明記され、観察の手順が先に置けているか。補助資料を観察の代わりにしていないか。
2. 行動変数が役割ごとに並び、属性だけの変数に寄っていないか。観察されていない変数を挙げていないか。
3. 各パターンが複数の変数にわたる集まりで、行動の間に論理的なつながりが確かめてあるか。偶然の一致をパターンにしていないか。
4. 各ペルソナが、観察された行動に沿った特徴を持ち、詳しさが調査の深さを越えていないか。作り話の経歴で厚みを付けていないか。
5. 目標が行動から導かれ、この製品に関係し、数（達成したい目標3つから5つ、体験の目標0から2つ、人生の目標0か1つ）の範囲に収まっているか。
6. 物語が長くても2ページ相当の要約に収まり、細部の1つ1つが調査にたどれるか。
7. 主要ペルソナが画面ごとに1人で、他の誰に向けた設計でも満足できない者として確かめてあるか。副次ペルソナの追加要望が、主要ペルソナの邪魔になっていないか。
8. ペルソナ同士が少なくとも1つの重要な行動で違い、属性だけで違うペルソナが残っていないか。調査の欠けが、追加の観察の手順として書けているか。
9. やらないことが名前で挙がっているか。属性だけの区分、平均像、紋切り型、別の製品への流用を持ち込んでいないか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Demographic market segmentation, user profiles, and average user descriptions as the output's method (supplemental inputs at most); stereotypes and caricatures; the elastic user (designing for an undefined "user"); edge cases as the design focus; persona reuse across products without new research; Goal-Directed Design as a whole process, scenarios, and requirements definition as products of this skill (the neighbouring layers that consume personas); feature lists, screen design, pricing, and campaign design; guaranteed outcomes of any kind (no satisfaction gain, conversion gain, or design quality figure is promised).

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output recommends a feature, draws a screen, sets a price, or promises that satisfaction or sales will rise by any amount.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing demographic segmentation or scenario writing as the method); D11 binds on the ten F3 items in order, in particular the pattern evidence trail and the type designation with its primary test; D17 binds on any persona or primary declared settled without its pattern and goal evidence; D19 binds on invented behaviors, invented goals, and biography detail beyond the research depth; D10 binds on the F3 fields exactly as specified, with no custom persona canvas replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first (who the design centres on, by name); what not to do stated early (do not design for a vague "customer" in general; do not build the cast from demographics alone); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: ペルソナ is 観察から作った、具体的な1人のお客さんの像 at first use, then used consistently; 主要ペルソナ is 設計の中心に置く1人; 行動変数 is 人によってどう違うかを見る、行動のものさし. Where the framework output leaves a pattern unconfirmed or a primary undecided, the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Revisit the persona hypothesis against the data; add, subtract, or modify roles and behaviors, and list the complete set of behavioral variables observed per role, behavior first. Map each interview subject against each variable range, relative placement only. Identify significant behavior patterns: clusters across multiple variables (six to eight marks a likely pattern), each with a logical or causative connection between the behaviors; a cluster without one is rejected and recorded as rejected. Synthesize characteristics and goals per pattern: environment, typical day, current solutions and frustrations, relationships, in brief bullets stuck to observed behavior; give the persona a first and last name; infer goals from the behaviors' logical connections, inside the counts (end three to five, experience zero to two, life zero or one), each goal relating to this product. Check completeness and distinctiveness: fill gaps with directed research; mark stakeholder requested personas as political, expected supplemental; merge or rebuild any persona differing from another only in demographics. Develop narratives of one or two pages at most, detail never beyond the research depth. Designate types by comparing goals: the primary is the persona no other persona's design would satisfy, one per interface; a secondary's one or two additional needs are checked against the primary's design and must not obstruct it; supplemental, customer, served, and negative are designated where they apply, with reasons. Branches: no direct observation exists, the output states the gap and puts the observation step first, delivering the hypothesis and suggested variables only, nothing presented as a finished persona; the elimination test cannot be run, the output states the primary is undecided and why, and names the comparison as the next step.

v1.1 mode, the From-record provisional mode (Master v1.1 amendment, an AID extension [AID], not the author's text): the mode applies when no interviews or observation have been done yet, so the research base the full run requires does not exist in that form. The mode is declared in the target line of the output, and the full run's order is unchanged: research base declared, behaviour variables per role, patterns clustered across several variables with their internal logic checked, one persona per pattern, type designation with one primary persona per interface; nothing is dropped, and personas differing only in attributes are still merged or rebuilt. The research base is the behaviour already recorded in the business's own material: sales and inquiry logs, support and complaint records, reviews and messages in customers' own words, and behaviour notes staff have written down; every behaviour variable carries the record it came from, and a variable no record supports is written as not observed, never filled in from imagination, a stock description, or what people like this are usually like. Every persona built in this mode is labelled provisional in the output, and the research base line states that it is record-based and names what direct observation would add; the primary persona is designated provisionally and may carry only decisions that are cheap to reverse (draft wording, layout drafts, the order things are shown in). Any decision that is costly or hard to reverse is held, named as held, until the observation and interview procedure the output names (who will be observed or interviewed, doing what, by when, with an owner) has been run and the cast rebuilt from it; the held list appears in the output where the full run places its checks. The mode changes no F3 item, no F4 check, and no F5 exclusion.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `personas` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Personas / ペルソナ
- **Subject:** Know your customers
- **Core question:** What do the people who use it really do?
- **Template slide count:** 5
- **Visual layout and drawing structure:** numbered people as dots on seven lines, four of them always close together; then one person made from them

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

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

### Master Section 14 Fidelity Test Pack
Source: personas Master v1.0.docx (Drive ID `1QxaD9Z5c5QAJLmYlwnvHh8pUFeQRObql`), reproduced verbatim in original wording and order:

14. Fidelity test pack

14.0 Author's intended job [A, "Personas"; "The elastic user"]: personas exist so a team designs for specific types of individuals with specific needs, against a target that cannot stretch to fit whoever holds the floor. An output fails fatally if its cast could be stretched to justify any design, or if a reader could take it as a set of demographic profiles.
14.1 Fidelity checklist (each item fatal if marked F):
F-a. Personas are defined as composite archetypes synthesized from observations of real people, represented as specific individuals, and never confused with stereotypes, averages, roles, or segments. [A, "Personas"] (F)
F-b. The research base is direct observation and interviews; supplemental data is marked and never presented as a replacement. [A] (F)
F-c. Behavioral variables are listed per role, behavior first; subjects are mapped; patterns are clusters across multiple variables with a logical connection, and spurious clusters are rejected. [A] (F)
F-d. Each persona carries characteristics stuck to observed behavior, at no more detail than the research supports, with a first and last name. [A] (F)
F-e. Goals are inferred from the pattern's behaviors, relate to the product, and sit in the three kinds within the counts (end three to five, experience zero to two, life zero or one). [A] (F)
F-f. Type designations are complete: exactly one primary per interface, passing the elimination test; secondary needs named and non-obstructing; supplemental, customer, served, and negative designated where they apply, with reasons. [A] (F)
F-g. The completeness and redundancy check has run: personas differ in at least one significant behavior; demographic only duplicates are merged or rebuilt; research gaps carry an observation step. [A] (F)
F-h. Exclusions are named, and no demographic profile, average, or stereotype is presented as a persona. [A] (F)
F-i. No number, effect, or outcome appears that the source and the case facts do not supply; the method counts are carried as the authors' guidance, not as measured results. [AID evidence discipline] (F)
F-j. The credit line closes the framework output, character exact. [AID]
14.2 Answer key: the author's own worked material in the held text is the construction sequence of section 5 and its e-commerce mapping example [C]: input, interview subjects and their observed behaviors; author's output, subjects mapped across behavioral axes, clusters across multiple axes read as significant behavior patterns, each pattern synthesized into a persona and the cast designated by type. No full worked persona with an input and output pair beyond the chapter's example persona by reference is supplied in the held text; NONE SUPPLIED beyond that.
14.3 Planted errors (one typical error each, applied to a known-good output):
P1. A persona is built from age, income, and family composition, with a stock photo and no observed behavior. (Breaks F-a and F-c.)
P2. A cluster is accepted as a pattern although the clustered behaviors have no logical connection. (Breaks F-c.)
P3. Three personas are named co-equal primaries for one interface. (Breaks F-f.)
P4. A persona is given six end goals and two life goals, several with no behavior behind them. (Breaks F-e.)
P5. The output promises the redesign will raise user satisfaction by a stated percentage. (Breaks F-i.)
14.4 Test briefs: 3 constructed briefs, one each for packaged good, service/retail, B2B, using unnamed brands. Written in full in this line's cases.md.
14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; reviewer catches every planted error before its scores count. Second run only for a failed item. Plain AI output is shown beside the results for readers and is not the gate.
14.6 Who runs it: per the coordinator route rule in force (owner, 2026-12-20), judging runs through the seats, not the paid APIs. The internal leg is run in this lane and recorded in gate-record.md; the Grok leg and the research AI assistant leg are recorded as OWED (seat route) in the gate record.

## AID Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`release-gate check`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`release-gate check`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.6 (2026-12-28): specialist reviewer batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim D1-D21); Item 3 (verbatim Sec 14); Item 4 (AID design tokens + release-gate check + aid_design_standards v1.2).
- v0.1.7 (2026-12-28): release-gate check one-line fix brief (2026-12-28): the structural grey line in the AID Design Specification block corrected to the aid_design_standards v1.2 release-gate check values, with their roles. No other change.
