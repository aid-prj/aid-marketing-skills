---
name: van-westendorp-price-sensitivity
legacy_id: FW-OP-006
version: "0.1.4"
description: "Find an acceptable price range by asking four questions about too cheap, cheap, expensive and too expensive (Van Westendorp). Use for a new product whose price nobody knows yet."
---

# Van Westendorp Price Sensitivity Meter (PSM)

- Framework: Van Westendorp Price Sensitivity Meter (PSM), FW-OP-006
- Author: Peter H. van Westendorp, in the exact form the Master prescribes: Peter H. van Westendorp『NSS-Price Sensitivity Meter (PSM)』(1976年)
- Skill version: v0.1.4
- Master: FW-OP-006 Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, the complete paper "NSS-Price Sensitivity Meter (PSM) – A new approach to study consumer perception of price" (Proceedings of the 29th ESOMAR Congress, 1976), as republished in full by ESOMAR's Research World, read end to end and verified by its citation line, section order, author byline, and reference list [A]; secondary only for the proceedings page range [S1], and for naming the Newton, Miller and Smith extension [S2] and the practitioner variant of the marginal definitions [S3] as exclusions. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [AID] local design choice. Absent evidence is written "not supplied", never filled in.

## What this skill does

Given survey answers (or supplied cumulative distributions) for one product, service, or brand, it builds the four cumulative distributions and the two reversed distributions on the answering sub-sample only, reads the four crossing points under the author's definitions (IDP, OPP or the optimal price range, PMC, PME), states the range of acceptable prices, and records the survey handling (don't knows, impossible answers, scale), ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (checking the survey record, reading the crossings, testing prices inside the range).

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。価格は1つの商品・サービス・ブランドについてだけ測る。

1. 対象と聞き方：測る対象（商品かブランドか、その区別と、回答者に具体的に説明・提示した内容）、決める人の名前、答えた人の数と「分からない」の数（「分からない」は処理に入れず、価格意識の目安として記録する）、無理な答え（順序が逆の答え）の扱い、価格のものさし（段数、両端にあり得ない安さと高さを含むこと、高い順と安い順の2版を質問1・4と質問2・3で使い分けたこと）を書く。質問は原典の順序と聞き方で4つ全部を書く（安い、高い、高すぎる、安すぎる）。
2. 4つの分布：価格の段ごとに、安い、高い、高すぎる、安すぎるの累積パーセントを表で書く。あわせて、反転した「安くない」と「高くない」の分布も書く。パーセントは答えた人だけを分母にする。
3. 4つの交点：次の4点を、それぞれ何と何の交わりかと、交わる価格（段と段の間は直線で補間する）と、交点でのパーセントとともに書く。限界の安さ（安すぎると安くないの交わり）、最適価格点（安すぎると高すぎるの交わり）、無関心価格（安いと高いの交わり）、限界の高さ（高すぎると高くないの交わり）。安すぎると高すぎるが交わらない場合は、最適価格点ではなく最適価格の幅として書く。
4. 受け入れられる価格の範囲と読み方：限界の安さから限界の高さまでを受け入れられる価格の範囲として書く。最適価格点と無関心価格の位置関係（一致、最適価格点が左、など）と、それが示す読み（ずれは価格意識のストレスの目安）を書く。分布に急な段差（心理的な境目の価格）があれば、その価格を名前で挙げる。無関心パーセントから価格意識の鋭さ・鈍さの読みを書く。
5. 分けて見る：市場の分け方（価格意識の強い・弱い層、買うブランドの層など）ごとの交点がデータにあれば書く。なければ「分けたデータなし」と書く。
6. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、買う意向を聞く質問を標準として足すこと、最適価格点を利益や売上が一番大きくなる価格として扱うこと、の2つは毎回挙げる。
7. 出典行：最後に次の行をそのまま置く。
出典：Peter H. van Westendorp『NSS-Price Sensitivity Meter (PSM)』（1976年）のVan Westendorp価格感度測定に基づく。

## Technique definitions (Master section 3, binding)

- The four questions, in the author's order, each answered by pointing at a price on the scale: (1) cheap; (2) expensive; (3) too expensive, so that you would never consider buying it yourself; (4) too cheap, so that you say "at this price the quality cannot be good" [A, "The basic technique"].
- The price scale: impossibly low and impossibly high prices at the ends, most often 25 to 40 steps in the author's practice; two versions, high to low for questions 1 and 4, low to high for questions 2 and 3 [A, "Additional technical remarks" items 3 and 4]. A study's own step count from its brief is used as supplied; the author's 25 to 40 is his practice, not a pass rule for supplied data.
- Data handling: calculations and reporting are based on the sub-sample which answers; don't knows are registered, their level an indication of general price-consciousness, and are not processed; impossible answers are corrected automatically in processing [A, "The basic technique"].
- Indifference price (IDP): the crossing of the cheap and expensive distributions; generally the median price paid or a market leader's price; never equated with propensity to buy [A, "Point of indifference and indifference-price"].
- Optimal pricing point (OPP): the crossing of the too cheap and too expensive distributions; least resistance is meant, no relation to economic optimum theory; if that pair does not cross, the optimal price range is reported instead [A, "The optimal pricing point" and "Range of Optimal Prices"].
- Marginal points: PMC is too cheap crossing the reversed not-cheap distribution; PME is too expensive crossing the reversed not-expensive distribution; the range between them is the range of acceptable prices [A, "Marginal Pricing Points"].

## Governing principles (binding)

- Perception, not behaviour: every reading states how prices are experienced by the answering sub-sample. No purchase, revenue, or profit prediction is made [A, Introduction and "Psychological and behavioural research in pricing"].
- Fixed pairs only: each named point comes from its defining pair of distributions and from no other pair. The practitioner variant pairing for PMC and PME is never used [A, "Marginal Pricing Points"; variant SECONDARY, S3].
- The OPP to IDP relation is read, not smoothed: equal is the most numerous case; OPP left of IDP is read as stress in price-consciousness [A, "Relations between IDP and OPP"].

## Exclusions (named, Master section 13.3)

- The Newton, Miller and Smith purchase intention extension (1993) and its reach and revenue estimates, as part of this technique.
- The practitioner variant definitions of PMC and PME (too cheap crossing expensive; cheap crossing too expensive).
- Gabor-Granger, as this skill's method.
- Treating the optimal pricing point as an economic optimum, a profit maximum, or a revenue maximum.
- Equating price-consciousness with propensity to buy, or any prediction of purchase volume from PSM readings.
- Cost based, competitor based, or value based price setting, as outputs.
- Applying the technique to a product whose quantity cannot very well be defined, without recording the problem case.

## No additions rule

This skill produces only the output in the MANDATORY OUTPUT RULES. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output. The runtime self-check (Master section 13.1, 10 items) is run at the end of every output run and its result is recorded with the build records; the self-check, its items, and its answers never appear in reader facing output.

## Reader layers (Master sections 15 and 16, additions only)

- 1) まず3行 box: the conclusion in one sentence, one action this week (who does what), and what to decide today if anything.
- 2) The full framework output per the MANDATORY OUTPUT RULES, unchanged in substance, ending with the prescribed credit line.
- 3) Plain-explanation block from Master section 15: 結論, なぜ, 次にやること (who, when, what, effort and money; steps stay inside the framework's own scope: checking the record, reading the crossings, testing a price inside the range), スタッフへの伝え方, よくある心配と答え.
- Limits: at most 2 numbers in layer 1, at most 3 in layer 3; at most 3 jargon terms, each explained in everyday words at first use; one running example (the reader's own business); one analogy at most; no evidence tags, rule numbers, or version labels in layers 1 and 3; layers 1 and 3 never claim more than layer 2.

## Internal self-check gate

Before any output goes to judging, it is checked against the MANDATORY OUTPUT RULES, the governing principles, the exclusions, the no additions rule, and the reader layer shape, and the result is recorded with the build. A failed or unrun gate never reaches a judge. Test hooks: the Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

Signed: AID.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the AID 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-OP-006` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Price Sensitivity Meter / 価格感度測定（PSM）
- **Subject:** Offer and price
- **Core question:** What price feels neither cheap nor expensive?
- **Template slide count:** 5
- **Visual layout and drawing structure:** four answer lines over a price scale with their numbers in a table right below; then the lines turned round and the accepted range shaded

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
