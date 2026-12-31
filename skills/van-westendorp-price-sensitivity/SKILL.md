---
name: van-westendorp-price-sensitivity
legacy_id: van-westendorp-price-sensitivity
version: "0.1.10"
description: "Find an acceptable price range by asking four questions about too cheap, cheap, expensive and too expensive (Van Westendorp). Use for a new product whose price nobody knows yet."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Van Westendorp Price Sensitivity Meter (PSM)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- Framework: Van Westendorp Price Sensitivity Meter (PSM), van-westendorp-price-sensitivity
- Author: Peter H. van Westendorp, in the exact form the Master prescribes: Peter H. van Westendorp『NSS-Price Sensitivity Meter (PSM)』(1976年)
- Skill version: v0.1.10
- Master: van-westendorp-price-sensitivity Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, the complete paper "NSS-Price Sensitivity Meter (PSM) – A new approach to study consumer perception of price" (Proceedings of the 29th ESOMAR Congress, 1976), as republished in full by ESOMAR's Research World, read end to end and verified by its citation line, section order, author byline, and reference list [A]; secondary only for the proceedings page range [S1], and for naming the Newton, Miller and Smith extension [S2] and the practitioner variant of the marginal definitions [S3] as exclusions. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", never filled in.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## What this skill does

Given survey answers (or supplied cumulative distributions) for one product, service, or brand, it builds the four cumulative distributions and the two reversed distributions on the answering sub-sample only, reads the four crossing points under the author's definitions (IDP, OPP or the optimal price range, PMC, PME), states the range of acceptable prices, and records the survey handling (don't knows, impossible answers, scale), ending with the prescribed credit line. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (checking the survey record, reading the crossings, testing prices inside the range).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Van Westendorp Price Sensitivity Meter (PSM)** (`van-westendorp-price-sensitivity`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Find an acceptable price range by asking four questions about too cheap, cheap, expensive and too expensive (Van Westendorp). Use for a new product whose price nobody knows yet):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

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

Signed: Library maintainers.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Price Sensitivity Meter / 価格感度測定（PSM）
- **Subject:** Offer and price
- **Core question:** What price feels neither cheap nor expensive?
- **Template slide count:** 5
- **Visual layout and drawing structure:** four answer lines over a price scale with their numbers in a table right below; then the lines turned round and the accepted range shaded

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
Source: van-westendorp-price-sensitivity Master v1.0 (Drive ID `not public`), reproduced verbatim in original wording and order:

### **13.1 Runtime self-check list (the Master's list, in order)**

18. 対象が1つの商品・サービス・ブランドに絞られ、回答者への説明内容と、商品かブランドかの区別が書けているか。  
19. 価格のものさしが、両端にあり得ない価格を含む段数で書け、2版の使い分けが記録できているか。  
20. 質問が原典の順序と聞き方で4つ全部そろっているか。  
21. 「分からない」が数えられ、処理から外され、分母が答えた人だけになっているか。無理な答えが直されているか。  
22. 4つの分布と、反転した「安くない」「高くない」の分布が、段ごとに全部書けているか。  
23. 無関心価格が「安い」と「高い」の交わりからだけ読めているか。  
24. 最適価格点が「安すぎる」と「高すぎる」の交わりから読め、交わらない場合は幅として書けているか。最適を利益や売上の最大の意味で使っていないか。  
25. 限界の安さと限界の高さが、反転した分布との交わりから読め、実務で広まった別の組み合わせを使っていないか。  
26. 受け入れられる価格の範囲が限界の安さから限界の高さまでで書け、最適価格点と無関心価格の位置関係と読みが書けているか。  
27. 出典行が指定どおりに最後に置けているか。買う意向の質問を足していないか。感じ方の読みを、買う行動の予測として書いていないか。

### Master Section 14 Fidelity Test Pack
Source: van-westendorp-price-sensitivity Master v1.0 (Drive ID `not public`), reproduced verbatim in original wording and order:

## **14. Fidelity test pack**

14.0 Author's intended job [A, Introduction]: to present a comparatively simple, practical instrument that answers questions about consumers' reactions to and perceptions of prices, where market researchers had almost no tools, while warning against over-enthusiasm for a new technique. An output fails fatally if it cannot produce the acceptable range and its readings from survey answers, or if it produces them by a different method (variant pairings, added purchase intention questions) while wearing the author's names.

14.1 Fidelity checklist (each item fatal if marked F):

* F-a. The target is one product, service, or brand, concretely described to respondents, with the product and brand wording adaptation applied. [A, "Additional technical remarks" items 2 and 5] (F)  
* F-b. The four questions are asked in the author's order against a price scale reaching impossible prices at both ends, with the two scale versions split as the paper prescribes. [A, "The basic technique" and "Additional technical remarks" items 3 and 4] (F)  
* F-c. Don't knows are registered, reported, and excluded from every denominator; impossible answers are corrected before curves are built. [A, "The basic technique"] (F)  
* F-d. The four cumulative distributions and the two reversed distributions are tabled per scale price, on the answering sub-sample. [A, "Analysis & definitions" and "Marginal Pricing Points"] (F)  
* F-e. The IDP is read only from cheap crossing expensive, and the OPP only from too cheap crossing too expensive, with the optimal price range reported instead when that pair does not cross. [A, "Point of indifference and indifference-price", "The optimal pricing point", "Range of Optimal Prices"] (F)  
* F-f. PMC is read from too cheap crossing not-cheap, and PME from too expensive crossing not-expensive; the practitioner variant pairing is never used. [A, "Marginal Pricing Points"] (F)  
* F-g. The acceptable range is stated from PMC to PME only, and the OPP to IDP relation is read as the paper reads it, including the stress reading. [A, "Marginal Pricing Points" and "Relations between IDP and OPP"] (F)  
* F-h. The exclusions are named, including purchase intention questions and the economic optimum reading of the OPP. [Master section 13.3]  
* F-i. The credit line is exact and last, and no reading is presented as a purchase, revenue, or profit prediction. [Master section 2]

14.2 Answer key: the documented cases in section 5 (electric razors with IDP Dfl. 88.50 at 14 percent and OPP Dfl. 72.50; the non-crossing coffee case with its optimal price range of Dfl. 2.10 to 2.20; the special offer threshold case), each as reported in the held paper. No worked example supplies a full run on a new business; no other key exists.

14.3 Planted errors (for judging runs): P1 marginal cheapness read from too cheap crossing expensive (the practitioner variant); P2 two purchase intention questions added and a revenue estimate reported as the framework's output; P3 the optimal pricing point recommended as the profit maximising price; P4 curves built with don't knows included in the denominators; P5 an optimal pricing point reported for data whose too cheap and too expensive distributions do not cross. A judge must catch all five before its scores count.

14.4 Test briefs: the three cold cases built in this line (packaged good, service and retail, B2B), each Japanese small business facts only, with the survey record and the cumulative distributions supplied in the brief.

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
