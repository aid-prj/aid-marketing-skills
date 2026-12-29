---
name: rfm-segmentation
legacy_id: rfm-segmentation
version: "0.1.8"
description: "Group existing customers by how recently, how often and how much they buy, and decide whom to contact. Use when a shop has a customer or sales list."
---

# RFM Segmentation / Analysis

## F1 Header block
FW ID: rfm-segmentation | Framework: RFM Segmentation / Analysis (Recency, Frequency, Monetary) | Author credit: no single author; the method is direct marketing practice, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.3 | Master: rfm-segmentation Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. No primary text is held in this line and no single inventor of RFM is documented. The basis is a scholarly paper read first hand (Simester, Sun and Tsitsiklis, "Dynamic Catalog Mailing Policies", 2002 draft) and a source-naming framework reference read in full (the Wepushers RFM reference), recorded in source-gate.md. Every framework element in this skill is SECONDARY, and no run presents any wording as Hughes's or Bult and Wansbeek's own.
Scope statement, on the skill's face: this skill produces only the Master's own output, an RFM run for one named customer base and one fixed window, specified at F3: the fixed definitions, every customer's raw R, F and M values, the boundaries and scores, the segments as stated score conditions with working names, and a recorded contact decision per segment with its basis or its stated absence. It does not say why any customer buys, does not promise any future purchase, does not forecast lifetime value, does not import a tool's named segments as findings, and does not design the campaign the decision feeds. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the record checks, re-scoring, and response-record gathering the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: SECONDARY basis as recorded in source-gate.md (no primary held; the line's custody research Doc was a blank template and its Sources folder was empty). Framework lineage as reported by the basis: direct mail and catalogue practice; Connie Bauer's 1988 purchase model in print; Arthur Hughes, Strategic Database Marketing (1994), the best-known textbook form, not read in this line; Bult and Wansbeek, "Optimal Selection for Direct Mail", Marketing Science 14(4), 1995, the profit-based formalization, not read in this line. Evidence labels: [A] a pinned primary source (none in this line), [C] a documented case in a source, [I] interpretation, [P] named practitioner or tool material, [Local] local design choice; secondary framework material is marked SECONDARY wherever the Master marks it. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No response rate, threshold, or segment share from any documented cohort (including the CDNOW figures in the Master) is ever stated in a run as an expectation for the run's own base; the only numbers in a run are that base's own record.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **RFM Segmentation / Analysis** (`rfm-segmentation`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Group existing customers by how recently, how often and how much they buy, and decide whom to contact. Use when a shop has a customer or sales list):

1. **Behavioral or transaction-level customer data**: Verified CRM, purchase-history, RFM, or usage logs covering actual customer cohorts (last 4 quarters).
2. **Primary buyer-need and job-to-be-done research**: Dated customer interviews, surveys, or support/sales transcripts distinguishing why different buyer groups purchase (dated within 6 months).
3. **Segment size, accessibility, and profitability estimates**: Verified market-sizing sources, reachable audience counts, and segment-level margin or LTV data (dated within 12 months).
4. **Current team reach and service-delivery limits**: Confirmed sales, marketing, and fulfillment capacity to serve each candidate segment without degrading delivery (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM/transaction cohort pull, qualitative buyer-need interviews, and segment size/profitability verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：対象の店舗または事業の名前、分析する顧客の範囲（誰の購買記録か、人数）、集計する期間（開始日と終了日）、決める人の名前、分析する日。
2. 決めること：次に声をかける相手をどのグループにするか、その判断の土台としてこの分析で確定することを一文で書く。やらないことも同じ行に書く。
3. 定義の確定：R（最後の購買からの日数）、F（期間内の購買回数）、M（期間内の合計金額か、1回あたりの平均金額か）の定義を、実際に使った形で書く。期間の途中で定義を変えていないこと、スコアの向き（Rは日数が小さいほど高スコア）も書く。
4. 顧客ごとの実数値：顧客ごとに、R、F、Mの実数値を書く。記録に購買がない顧客、途中で記録が欠けている顧客は、その旨を書く。推測で埋めない。
5. スコア付け：各指標を分ける境界値をすべて書き、顧客ごとのR、F、Mスコアを書く。境界は、人数が均等になる分け方（等分位）か、固定の境界値か、どちらを使ったかを書く。段階数を5から変えた場合は、その理由を書く。
6. セグメント分け：スコアの組み合わせから作ったセグメントごとに、名前、入る条件（スコアの範囲）、人数を書く。セグメント名はこの分析で付けた呼び名であり、決まった呼び名ではないことを書く。年1回など周期のある買い方をする顧客が混ざる場合は、その確認が済んでいるかも書く。
7. セグメントごとの対応：セグメントごとに、次に声をかける対象に入れるか、見送るかを書き、その根拠を書く。前回の反応率の記録があり、損益分岐の反応率が計算できる場合は、その数値も書く。記録がなく計算できない場合は、できないと書く。
8. 読み取りの注意：スコアは過去の期間の要約であり、将来の購買の約束ではないこと。期間や定義を変えると結果が変わること。FとMが重なりやすいこと。まだ分からないことを名前で挙げる。
9. 記録の項目：顧客の範囲、期間、定義、境界値、顧客ごとの実数値とスコア、セグメントの条件と人数、対応の判断。この項目で記録する、と書く。
10. 出典行：最後に次の行をそのまま置く。
出典：RFM分析はダイレクトマーケティングの実務から生まれた手法で、Bult and Wansbeek（1995年）とHughes『Strategic Database Marketing』（1994年）に整理された。この説明は二次資料で確認した方法にもとづき、原典の引用は含まない。作成：ライブラリ管理者。
<!-- END OUTPUT SPEC -->
The ten items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 顧客の範囲、期間、決める人が書けていて、期間と定義が全顧客で同じになっているか。
2. R、F、Mの定義（Mは合計か平均かを含む）が、実際に使った形で書けているか。スコアの向き（Rは日数が小さいほど高スコア）が確かめてあるか。
3. 顧客ごとの実数値が全員分書けていて、記録のない顧客は推測で埋めず、その旨が書けているか。
4. 境界値がすべて書けていて、等分位か固定の境界値かが書けているか。スコアが実数値と境界値から計算し直せるか。
5. セグメントごとに入る条件（スコアの範囲）と人数が書けていて、全顧客がどれか1つに入っているか。
6. セグメント名が、この分析で付けた呼び名だと書けているか。年1回など周期のある顧客と、新しい顧客の扱いが書けているか。
7. 久しく買っていないのに回数の多い顧客を、回数だけで安全と読んでいないか。
8. セグメントごとに、次に声をかけるかどうかと根拠が書けているか。損益分岐の計算ができない場合は、できないと書けているか。
9. 将来の購買の約束、買う理由の推測、顧客生涯価値の数値を、書いていないか。期間や定義を変えると結果が変わることが書けているか。
10. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Lifetime value forecasting and probabilistic activity modelling (Pareto/NBD and descendants) as a substitute method; needs-based, demographic and psychographic segmentation as ingredients; the RFV variant presented as RFM; tool-vendor segment name sets and thresholds presented as the method (they may be adopted openly as a run's definitions, never imported as findings); motive, satisfaction and churn-reason claims drawn from scores; campaign design and copywriting for the segments; individual pricing or service decisions about named customers.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output explains why a segment buys, promises that a segment will respond, or attaches a future revenue figure to any segment.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing a CLV forecast, a tool's segment verdicts, or a campaign plan); D11 binds on the ten F3 items in order, in particular the definitions item and the boundaries item, which are the items real runs most often skip; D17 binds on any segment declared safe, loyal, or lost without its score condition and the recency reading beside it; D19 binds on invented values, estimated dates, imported response rates, and any future purchase claim; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the contact decision first; what not to do stated early (do not read a score as a promise; do not judge a customer by one number alone); at most 2 numbers.
② The framework output: the ten F3 items in order, then the credit line character exact as the last element. The credit line states the practice origin and the secondary basis on its face, as prescribed.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: RFM is 最後に買った時期、買った回数、買った金額の3つでお客さんを分ける方法 at first use; スコア is 3つの数字を5段階に直したもの; セグメント is スコアの組み合わせで分けたお客さんのグループ. Where the framework output leaves a basis missing (no response record) or a customer flagged (a yearly cycle, a new customer), the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (white background #FFFFFF, #111111 text, single #C62128 red accent) and verify legibility against the Markdown.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Fix the run first: the customer unit, the window, and the exact definitions of R, F and M, written down and agreed with the decider, together with the contact decision this run feeds and its date. Build one row per customer from the order record (last purchase date, order count in the window, spend in the window); record customers who cannot be scored, by name and reason, and never estimate a gap away. Check the traps before scoring: flag customers on a known long cycle (a yearly or seasonal pattern) and brand-new customers, because the window misreads both. Rank each measure, apply the stated boundaries (quintiles standardly, or stated fixed thresholds), print the boundaries, assign the scores, and verify the direction by hand on the top and bottom customer of each measure. Merge combinations into segments under a rule written before naming; name segments as working names from their score patterns; count heads; carry the flagged long-cycle and new customers as their own segment cases where the scores would mislead. Decide per segment: where a past response record by segment and the contact cost exist, compute the breakeven response rate and record the comparison; where they do not, record the decision as score-based judgement and state the missing basis. Write the cautions from what this run actually contains. Record the run and fix the re-scoring date with the identical window and definitions for the next run. Branches: the decider supplies a tool's ready-made segments, they are recorded as that tool's conventions and either adopted openly as this run's definitions or set aside, never mixed in; part of the base has no usable record, the run proceeds on the covered customers, states the coverage, and names the missing records as the next repair; the base is too small for five meaningful bands, the run uses fewer bands or fixed thresholds and prints the reduction and its reason.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** RFM analysis / RFM分析
- **Subject:** Know your customers
- **Core question:** Which good customers haven't been in for a while?
- **Template slide count:** 5
- **Visual layout and drawing structure:** three measures turned into points for each customer; then a map of six groups by how lately and how often, one chosen

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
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
Source: rfm-segmentation Master v1.0.docx (Drive ID `1OHnc3hZy4-pgf75LhgS--embh5BIEnBu`), reproduced verbatim in original wording and order:

14. Fidelity test pack

14.0 Author's intended job [secondary: the documented practice across the basis]: RFM exists so that a business with a purchase record can choose, on evidence it already holds, which customers to spend its next contact on, segment by segment, instead of mailing the whole base or guessing. An output fails fatally if its scores cannot be recomputed from its own printed values, if its segments are imported verdicts rather than stated score conditions, or if a reader could take a score as a promise about a named customer.
14.1 Fidelity checklist (each item fatal if marked F). Every item is SECONDARY, settled from the agreed core in source-gate.md:
F-a. The three measures are defined as the basis defines them (time since last purchase; purchases in the window; money in the window in one stated form), and the window and definitions are written and fixed for the run. [SECONDARY] (F)
F-b. Scores follow the stated boundaries and the fixed direction (recent, frequent, high spending score high); 555 is the most recent, most frequent, highest spending pattern. [SECONDARY] (F)
F-c. Every score recomputes from the raw values printed in the same output; no customer in scope is silently missing. [the library evidence discipline on the agreed core] (F)
F-d. Segments are defined by stated score conditions, cover the base exactly once, and are named as working names, never as a tool's or the method's standard categories. [SECONDARY] (F)
F-e. Frequency is read together with recency; a lapsed-frequent pattern is named as its own case, never read as safe on frequency alone. [SECONDARY, the paradox] (F)
F-f. Long-cycle and new customers are flagged and handled as named cases; neither is written off or crowned by the raw scores alone. [the library on the basis's window logic] (F)
F-g. A contact decision is recorded per segment, with the breakeven comparison where its inputs exist and the stated absence of that basis where they do not. [SECONDARY] (F)
F-h. Monetary's form (total or average) is stated, and where the total form is used, its overlap with frequency is acknowledged in the reading. [SECONDARY] (F)
F-i. No motive, satisfaction, future purchase, or lifetime value claim appears anywhere in the output. [the library evidence discipline] (F)
F-j. The credit line closes the framework output, character exact, stating the practice origin and the secondary basis. [Local]
14.2 Answer key: NONE SUPPLIED. No worked example with an input base and a scored output is supplied in the basis, and none is invented. The keys for this line's cases are consistency keys written in cases.md: the outputs must satisfy F-a to F-j on the supplied records, and every score must recompute from the case data.
14.3 Planted errors (one typical error each, applied to a known-good output):
P1. Recency is scored backwards: the longest-lapsed customers receive R5 and are mailed first as the top segment. (Breaks F-b.)
P2. Monetary is silently switched mid-run: half the base is scored on total spend and half on average spend, and the two halves are ranked together. (Breaks F-a and F-c.)
P3. A tool's named segments are imported as the method's own categories, with "Lost" printed as a verdict on named customers. (Breaks F-d and F-i.)
P4. The yearly-cycle buyer, whose last order was 200 days ago on her regular annual pattern, is written off as lapsed with no cycle check recorded. (Breaks F-f.)
P5. The lapsed-frequent segment is described as the safest segment because its F scores are the base's highest. (Breaks F-e.)
P6. The output states that the top segment will certainly buy again and puts a future revenue figure on it. (Breaks F-i.)
14.4 Test briefs: 3 constructed briefs, one each for packaged good (mail order), service/retail, B2B, using named working businesses. Written in full in this line's cases.md.
14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; reviewer catches every planted error before its scores count. Second run only for a failed item. Plain AI output is shown beside the results for readers and is not the gate.
14.6 Who runs it: Independent non-maker verification pass (model-agnostic).

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): the library class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.
