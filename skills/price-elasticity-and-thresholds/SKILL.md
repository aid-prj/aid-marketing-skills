---
name: price-elasticity-and-thresholds
legacy_id: FW-OP-018
version: "0.1.4"
description: "Measure how sales react to a price change and whether the first digit or a price ending in 9 makes a difference. Use before raising or lowering a price, if past prices and sales are known."
---

# Price elasticity and psychological pricing thresholds

- Framework: Price elasticity and psychological pricing thresholds, FW-OP-018
- Authors: in the exact form the Master prescribes: Anderson and Simester (2003) and Thomas and Morwitz (2005) for the threshold research, with the elasticity apparatus from economics textbooks
- Skill version: v0.1.4
- Master: FW-OP-018 Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, the abstract of Anderson and Simester, "Effects of $9 Price Endings on Retail Sales: Evidence from Field Experiments", Quantitative Marketing and Economics 1, 93 to 110, 2003 [A], and the abstract of Thomas and Morwitz, "Heuristics in Numerical Cognition: Implications for Pricing" (SSRN, 2008) [A]; cross-checked secondary for the elasticity formula and midpoint form, the band reading, the five determinants, and the left-digit firing condition [SECONDARY]. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.

## What this skill does

Given one item with a price pair and a quantity pair over a stated window, it computes the price elasticity by the midpoint form, reads the band, splits the revenue reading into predicted and observed, records the five determinants with their evidence states, and judges a candidate price against the two threshold conditions (the left-digit condition and the 9 ending conditions), ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (measuring a pair, checking a condition, running a clean retest that changes only one thing).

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
- E10 9 ending conditions and confounds: stronger for new items, some evidence of weaker beside Sale cues, more effective when customers have limited information [A abstract]; any simultaneous change holds attribution UNRESOLVED [AID].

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

Signed: AID.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OP-018` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Price elasticity and thresholds / 価格弾力性と心理的な境目
- **Subject:** Offer and price
- **Core question:** When we changed the price, how much did sales move?
- **Template slide count:** 5
- **Visual layout and drawing structure:** price and number sold from zero, money gained and lost as areas; then two prices on either side of the line where the first digit changes

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the AID visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
