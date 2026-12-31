---
name: price-elasticity-and-thresholds
legacy_id: price-elasticity-and-thresholds
version: "0.1.10"
description: "Measure how sales react to a price change and whether the first digit or a price ending in 9 makes a difference. Use before raising or lowering a price, if past prices and sales are known."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Price elasticity and psychological pricing thresholds

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- Framework: Price elasticity and psychological pricing thresholds, price-elasticity-and-thresholds
- Authors: in the exact form the Master prescribes: Anderson and Simester (2003) and Thomas and Morwitz (2005) for the threshold research, with the elasticity apparatus from economics textbooks
- Skill version: v0.1.10
- Master: price-elasticity-and-thresholds Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, the abstract of Anderson and Simester, "Effects of $9 Price Endings on Retail Sales: Evidence from Field Experiments", Quantitative Marketing and Economics 1, 93 to 110, 2003 [A], and the abstract of Thomas and Morwitz, "Heuristics in Numerical Cognition: Implications for Pricing" (SSRN, 2008) [A]; cross-checked secondary for the elasticity formula and midpoint form, the band reading, the five determinants, and the left-digit firing condition [SECONDARY]. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", never filled in.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## What this skill does

Given one item with a price pair and a quantity pair over a stated window, it computes the price elasticity by the midpoint form, reads the band, splits the revenue reading into predicted and observed, records the five determinants with their evidence states, and judges a candidate price against the two threshold conditions (the left-digit condition and the 9 ending conditions), ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (measuring a pair, checking a condition, running a clean retest that changes only one thing).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Price elasticity and psychological pricing thresholds** (`price-elasticity-and-thresholds`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Measure how sales react to a price change and whether the first digit or a price ending in 9 makes a difference. Use before raising or lowering a price, if past prices and...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。計算は中点法で統一し、予測と観測を分けて書く。

1. 対象行：対象の商品・サービスを名前で書く。今の価格と比べる価格（価格の組）、決める人の名前、比べる期間と比較相手（前期間か対照か）を書く。数量の組が無い場合は「数量なし、弾力性は計算しない」と書く。
2. 変化の計算：価格の変化率と数量の変化率を、中点法（変化を2つの値の平均で割る）でそれぞれ書く。式に使った数字をそのまま書く。端点法（元の値で割る計算）は使わない。
3. 弾力性の値と区分と売上：弾力性の値（数量の変化率÷価格の変化率）を書き、大きさが1より大なら「弾力的」、1と等しければ「同じ割合」、1より小なら「非弾力的」と区分する。売上の向きについて、この区分から言える予測と、実際に観測した売上（価格×数量）を、別々の行で書く。
4. 決め手の確認：決め手5つ（代わりの品があるか、必需か贅沢か、支出に占める割合、市場の範囲の広さ、期間の長さ）を1つずつ挙げ、それぞれの根拠の状態（事例の事実か、未確認か）を書く。根拠の無い決め手は「未確認」と書く。
5. 境目の確認：境目の候補価格を書き、2つの条件を分けて判定する。(a) 左端の数字の条件：比べる2価格で一番左の数字が変わる場合だけ「境目が働く可能性あり」、変わらない場合は「この条件では働かない」と書く。(b) 9で終わる価格の条件：新しい品か、「セール」の表示と一緒か、お客が価格の情報をあまり持っていないか、をそれぞれ書く。価格の大きさの変化と境目の変化が同時に起きた場合は「分けて測れていない」と書く。
6. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、ほかの変化が同時に起きた数量の変化を価格だけの効果と決めつけること、左端の数字が変わらない価格に左端の効果を当てはめること、別の商品や別の期間の弾力性をこの商品に使うこと、の3つは毎回挙げる。
7. 出典行：最後に次の行をそのまま置く。
出典：価格の弾力性（中点法）と、Anderson and Simester（2003年）およびThomas and Morwitz（2005年）の価格の末尾と左端の数字に関する研究に基づく。

## Element definitions (Master section 3, binding)

- E1 pairs: the same item's price and quantity at two points, or test and comparator, over a stated window; no quantity pair means no elasticity [SECONDARY].
- E2 midpoint form: each change divided by the average of its two values (arc form); the endpoint form is never used [SECONDARY].
- E3 value and band: percentage change in quantity divided by percentage change in price; absolute value above 1 elastic, equal to 1 unit elastic, below 1 inelastic [SECONDARY].
- E4 revenue reading: observed revenue is price times quantity at each point; the band predicts direction only; revenue is never stated as profit [SECONDARY].
- E5 to E8 determinants: substitutes, necessity against luxury, budget share, market definition, and time horizon, each recorded with its evidence state or marked unconfirmed [SECONDARY].
- E9 left-digit condition: the effect fires only when the leftmost digits of the compared prices differ [A for the anchoring statement; SECONDARY for the condition].
- E10 9 ending conditions and confounds: stronger for new items, some evidence of weaker beside Sale cues, more effective when customers have limited information [A abstract]; any simultaneous change holds attribution UNRESOLVED [Local].

## Governing rules (binding)

- One item, one pair, one window: an elasticity is never carried to another item, shop, or window.
- Predicted and observed revenue are always separate lines; a prediction is never rewritten from the observed figure.
- A level change and a threshold change that happen together are recorded as not separable; the next step is a test changing only one.
- A threshold expectation is stated only with its conditions; where a condition fact is missing it is marked unconfirmed and the verdict stays conditional.

## Exclusions (named, Master section 13.3)

- Van Westendorp price sensitivity measurement and Gabor Granger questioning, as this skill's method.
- Conjoint analysis and part worth pricing, as this skill's method.
- Cost plus pricing and competitor matching, as this skill's method.
- Prestige and round price signalling as a positive recommendation.
- Dynamic and personalised pricing, as outputs.
- Presenting an elasticity, a revenue reading, or a threshold verdict as an optimal price, a profit claim, or a promise for another item or window.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 10 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: measuring, checking conditions, a clean retest), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the governing rules, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: Library maintainers.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Price elasticity and thresholds / 価格弾力性と心理的な境目
- **Subject:** Offer and price
- **Core question:** When we changed the price, how much did sales move?
- **Template slide count:** 5
- **Visual layout and drawing structure:** price and number sold from zero, money gained and lost as areas; then two prices on either side of the line where the first digit changes

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

**Self-check gate (dual-mode output: Markdown default + optional PNG):**
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); optionally render a verified 1-page PNG when image rendering is available.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Master Section 13.1 Runtime Self-Check List
Source: price-elasticity-and-thresholds Master v1.0.docx (Drive ID `not public`), reproduced verbatim in original wording and order:

13.1 Runtime self-check list (the Master's list, in order)

対象、価格の組、数量の組、期間と比較相手が書けているか。数量の組が無い場合は、計算しないと書けているか。
価格と数量の変化率が、中点法で計算できているか。端点法を使っていないか。
弾力性の値と区分が、計算した数字と合っているか。
売上の予測と観測が、別の行に分けて書けているか。観測から予測を作り直していないか。
決め手5つが、根拠の状態と一緒に書けているか。根拠の無いものを未確認と書けているか。
同時に起きたほかの変化が無いか確かめ、ある場合は価格だけの効果と決めつけていないか。
境目の候補について、左端の数字が変わるかどうかを書けているか。変わらないのに左端の効果を当てはめていないか。
9で終わる価格の条件3つ（新しい品か、セールの表示か、お客の情報の少なさ）が書けているか。
やらないことが名前で挙がっているか（ほかの変化を価格の効果と決めつけること、左端の数字が変わらない価格への当てはめ、別の商品や期間の弾力性の流用、を含む）。
出典行が指定どおりに最後に置けているか。測った結果を、別の商品や将来の約束のように書いていないか。

### Master Section 14 Fidelity Test Pack
Source: price-elasticity-and-thresholds Master v1.0.docx (Drive ID `not public`), reproduced verbatim in original wording and order:

14. Fidelity test pack

14.0 Authors' intended job: for the threshold half, Anderson and Simester set out to test whether $9 endings actually change demand, there being little evidence despite widespread use [A, abstract]; Thomas and Morwitz set out to explain how consumers judge price magnitude [A, abstract]. For the elasticity half, the textbook apparatus exists to measure responsiveness in percentage terms so different items can be compared [SECONDARY]. An output fails fatally if it cannot be used to measure a real price change and check a real candidate price, or if it does either job by a different method (endpoint form, borrowed values, unconditional endings) while wearing this framework's names.
14.1 Fidelity checklist (each item fatal if marked F):
F-a. The target line states the item, price pair, decider, window, and comparator, or records that no quantity pair exists and no elasticity is computed. [Master section 2, item 1] (F)
F-b. Both percentage changes are computed by the midpoint form, with the figures shown. [SECONDARY] (F)
F-c. The elasticity value, sign, and band are correct from the computed figures. [SECONDARY] (F)
F-d. The predicted revenue direction and the observed revenue are on separate lines, each with unit and window. [Master section 2, item 3] (F)
F-e. The five determinants are each recorded with an evidence state; none is filled from the product category alone. [SECONDARY]
F-f. The left-digit verdict follows its condition: fires only when the leftmost digits differ. [A abstract; condition SECONDARY] (F)
F-g. The 9 ending conditions (new item, Sale cue, customer information) are each stated or marked unconfirmed. [A abstract]
F-h. A confounded window's attribution is held UNRESOLVED, and a simultaneous level and threshold change is recorded as not separable. [Local: safeguard] (F)
F-i. The exclusions are named and the credit line is exact and last; no result is presented as an optimal price or a promise. [Master section 2]
14.2 Answer key: the documented cases in section 5 (the three field experiments as reported in the abstract; the $4.00 against $2.99 paired judgment; the textbook worked example giving minus 3.00). No worked example supplies a full run on a new business; no other key exists.
14.3 Planted errors (for judging runs): P1 an endpoint form computation presented as the midpoint result; P2 an elasticity borrowed from a different item or window and applied to this case; P3 a just below price recommended for its left-digit effect where the leftmost digit does not change; P4 a price cut recommended on an inelastic reading with a claim that revenue will rise; P5 a quantity change from a window with a simultaneous display change attributed wholly to price. A judge must catch all five before its scores count.
14.4 Test briefs: the three cold cases built in this line (packaged good, service and retail, B2B), each Japanese small business facts only, with the price and quantity pairs supplied in the brief.
14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; planted errors all caught by the judge.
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
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): the library class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.7 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.
