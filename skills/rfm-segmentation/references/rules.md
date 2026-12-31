
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
FW ID: rfm-segmentation | Framework: RFM Segmentation / Analysis (Recency, Frequency, Monetary) | Author credit: no single author; the method is direct marketing practice, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.10 | Master: rfm-segmentation Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. No primary text is held in this line and no single inventor of RFM is documented. The basis is a scholarly paper read first hand (Simester, Sun and Tsitsiklis, "Dynamic Catalog Mailing Policies", 2002 draft) and a source-naming framework reference read in full (the Wepushers RFM reference), recorded in source-gate.md. Every framework element in this skill is SECONDARY, and no run presents any wording as Hughes's or Bult and Wansbeek's own.
Scope statement, on the skill's face: this skill produces only the Master's own output, an RFM run for one named customer base and one fixed window, specified at F3: the fixed definitions, every customer's raw R, F and M values, the boundaries and scores, the segments as stated score conditions with working names, and a recorded contact decision per segment with its basis or its stated absence. It does not say why any customer buys, does not promise any future purchase, does not forecast lifetime value, does not import a tool's named segments as findings, and does not design the campaign the decision feeds. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the record checks, re-scoring, and response-record gathering the framework itself calls for. There is no other addition layer in this skill.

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
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (clear contrast, brand colours or neutral greys) and verify legibility against the Markdown.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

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
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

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
F-c. Every score recomputes from the raw values printed in the same output; no customer in scope is silently missing. [Local: evidence discipline on the agreed core] (F)
F-d. Segments are defined by stated score conditions, cover the base exactly once, and are named as working names, never as a tool's or the method's standard categories. [SECONDARY] (F)
F-e. Frequency is read together with recency; a lapsed-frequent pattern is named as its own case, never read as safe on frequency alone. [SECONDARY, the paradox] (F)
F-f. Long-cycle and new customers are flagged and handled as named cases; neither is written off or crowned by the raw scores alone. [Local: on the basis's window logic] (F)
F-g. A contact decision is recorded per segment, with the breakeven comparison where its inputs exist and the stated absence of that basis where they do not. [SECONDARY] (F)
F-h. Monetary's form (total or average) is stated, and where the total form is used, its overlap with frequency is acknowledged in the reading. [SECONDARY] (F)
F-i. No motive, satisfaction, future purchase, or lifetime value claim appears anywhere in the output. [Local: evidence discipline] (F)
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
The cases.md file named above is not in this repository. To run the test, write one brief per kind of business named above from a real purchase record, and recompute every score from that record.
14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; reviewer catches every planted error before its scores count. Second run only for a failed item. Plain AI output is shown beside the results for readers and is not the gate.
14.6 Who runs it: Independent non-maker verification pass (model-agnostic).

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable `font` rendering.
