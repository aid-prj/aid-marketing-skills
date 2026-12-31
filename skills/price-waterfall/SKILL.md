---
name: price-waterfall
legacy_id: price-waterfall
version: "0.2.1"
description: "Trace what is really left of the list price after discounts, rebates and extras, after Marn, Rosiello, Roegner and Zawada. Use when sales are fine but profit is thin."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Price Waterfall

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Trace what remains of list price down to invoice price and pocket price (and pocket margin) after every on-invoice and off-invoice discount, rebate, freight allowance, payment term, and extra, following Marn, Rosiello, Roegner, and Zawada under the Mandatory Output Rules.
- **Testable:** Output passes when (1) all three price points (list, invoice, pocket) and every off-invoice leakage element are quantified from supplied accounting/ERP records, (2) absent figures are marked `not supplied` and never invented, (3) pocket-price band and element governance recommendations tie directly to observed leaks, and (4) missing list/invoice/discount records trigger `HOLD`.
- **Achievable:** Deterministic pocket-price waterfall diagnostic ready for commercial pricing governance.
- **Consistent:** Preserves every existing binding element definition, governing principle, exclusion, no-additions rule, and Delivered-Sheet Gate verbatim (with Exclusions through Internal Self-Check moved verbatim to `references/rules.md` to stay under 20KB).

## Primary Frameworks

1. **The Pocket Price Waterfall & Pocket Margin** - Michael V. Marn and Robert L. Rosiello, "Managing Price, Gaining Profit", *Harvard Business Review*, Vol. 70, No. 5, pp. 84-94, Sep-Oct 1992; Michael V. Marn, Eric V. Roegner, and Craig C. Zawada, "The Power of Pricing", *The McKinsey Quarterly*, 2003, No. 1, pp. 28-36; and Walter L. Baker, Michael V. Marn, and Craig C. Zawada, *The Price Advantage* (2nd ed.), Wiley, 2010. *Governs:* the three price points (list, invoice, pocket), off-invoice leakage catalog, pocket-price band, and element-level governance.
2. **When Not to Use:** Do not fabricate missing off-invoice rebates or freight costs (mark `not supplied` or `HOLD`), and do not use for new-product tier architecture (route to `two-stage-price-tiered-lineup`).

- Framework: Price Waterfall (the pocket price waterfall), price-waterfall
- Authors: Michael V. Marn and Robert L. Rosiello (1992), and Michael V. Marn, Eric V. Roegner and Craig C. Zawada (2003), in the exact form the Master prescribes: Marn and Rosiello『Managing Price, Gaining Profit』(1992年) and Marn, Roegner and Zawada『The Power of Pricing』(2003年)
- Skill version: v0.2.1
- Master: price-waterfall Master v1.0 (settled 2026-12-20), local text at a working file. Master Doc ID: not held in the local record.
- Source pin: held primary, the full text of Marn, Roegner and Zawada, "The power of pricing", The McKinsey Quarterly 2003 Number 1, pages 28 to 36, read in full on 2026-12-20, for the waterfall's definition, the three price points, the element catalogue, the band, pocket margin, element governance, and the lighting supplier and tempered glass cases [A]; cross-checked secondary for the 1992 Harvard Business Review article's specifics (the linoleum worked example and its figures, the 1992 leverage figure, the average invoice to pocket drops), from the publisher's article page and catalogue record [SECONDARY], an independent framework summary [SECONDARY], and corroborating summaries [SECONDARY]. Evidence labels used in this skill: [A] held primary, [C] author's documented case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Absent evidence is written "not supplied", never filled in.

## Framework Operational Gates (Mandatory Before Release)

1. **Marn, Rosiello, Roegner, Baker & Zawada Pocket-Price Waterfall Gate**: Reconcile List Price -> on-invoice discounts -> Invoice Price -> every off-invoice leakage element -> Pocket Price (and Pocket Margin if COGS supplied). PASS: exact arithmetic reconciliation across all 3 price points (`List - OnInvoice = Invoice`, `Invoice - OffInvoice = Pocket`), 100% of absent elements marked `not supplied`, and largest off-invoice leak named for governance; FAIL: stops at Invoice Price, miscalculates Pocket Price, or invents any absent figure/COGS. Library operating threshold (not from Marn, Rosiello, Roegner, Baker & Zawada): the 100% 'not supplied' marking rule is a library completeness check; the 3-point reconciliation itself follows the cited sources.

## What this skill does

Given one product and a stated period of its transactions, it builds the price waterfall from the transaction records: list price, invoice price, and pocket price, with every on-invoice and off-invoice element named and traced; it reads the pocket price band across transactions; where product costs or the cost to serve vary by account, it continues to the pocket margin; and it produces the fix order for the leak elements, ending with the prescribed credit line. Where an off-invoice record is missing, the output states the pocket price as not yet computable, names the missing elements, and designs the record keeping fix instead of estimating. Reader order in every output: 1) the 3 line box, 2) the full framework output ending with the prescribed credit line, 3) the plain block. The plain block is explanatory and is not the Master's framework content; it sits in its own bounded container after the full framework output, presents nothing as the Master's content beyond restating the framework output, and its next steps are only the observations and checks the framework itself calls for (pulling the records, checking an element against its rule, recomputing the waterfall next period).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Price Waterfall** (`price-waterfall`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Trace what is really left of the list price after discounts, rebates and extras, after Marn, Rosiello, Roegner and Zawada. Use when sales are fine but profit is thin):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES

出力は次の順序と項目で構成する。金額はすべて、取引の記録に結びつけて書く。記録がない要素は、推測で埋めず「データなし」と書く。

会話ペースと暫定ポケット価格レンジモード（Intake research & Provisional Range Mode）：
- **質問上限:** 入口での確認後は追加の質問を待たず、資料から不足分を補う。
- **暫定レンジモード:** 協賛金・事後リベート・販売奨励金などの請求書外控除が営業管理部門から未着でも、手元で止まらずに「定価 -> 請求書価格 -> 暫定手元価格レンジ（未着項目は`要確認`）」を明示して `value-based-pricing-evc` へ引き継ぎ、不足している控除内訳だけを限定確認依頼（Bounded Evidence Request）として1枚にまとめる。

1. 対象行：対象の商品名と、集計した期間と、取引の件数を一文で書く。決める人の名前。金額の単位（1個あたり、1取引あたりなど）を書く。
2. 価格の3点：定価（基準価格）、請求書価格、手元価格を、金額と定価を100とした割合で書く。手元価格がまだ計算できない場合は、その旨と、計算できない理由を書く。
3. 請求書に載る値引き：定価から請求書価格までの値引きを、要素ごとに名前と金額と割合で書く。要素は、請求書に実際に載っているものだけを挙げる。
4. 請求書に載らない漏れ：請求書価格から手元価格までの要素を、名前と金額と割合で書く。記録が会社全体の合計しかない要素は、その旨と、取引ごとに分ける方法を書く。記録自体がない要素は「データなし」と書く。
5. 手元価格の幅：同じ商品の取引ごとの手元価格について、一番低い取引と一番高い取引、売れた量の偏りを書く。取引ごとの記録がそろっていない場合は「幅はまだ作れない」と書き、足りない記録を書く。
6. 手元利益（必要な場合だけ）：商品の原価や、客先ごとに違う手間賃が取引ごとに違う場合にだけ、手元価格から直接の原価とその客先のための費用を引いた手元利益を書き、損が出始める境目の数字（根拠を書く）と、それを下回る売上の割合を書く。原価の記録がない場合は「計算できない」と書く。原価がほぼ一様な場合は、その旨を書いて、この項は手元価格で足りるとする。
7. 漏れの見立て：どの要素が大きく、どの客や取引に偏っているかを書く。客の大きさと値引きの大きさが食い違っている場合は、その客を名前で挙げる。幅が広いこと自体は悪いことと書いてはいけない。
8. 直す順番と決まり：要素ごとに、やめる、上限を決める、承認を必要にする、別料金にする、のどれで直すかを書く。値引きの決まりと、客の大きさや種類ごとの手元価格の目標があるかどうかも書く。定価そのものの値上げや値下げを、直し方として書いてはいけない。
9. やらないこと：この枠組みでやらないことを名前で挙げる。少なくとも、請求書価格だけで判断すること、平均の手元価格だけで幅を見ないこと、の2つは毎回挙げる。
10. 出典行：最後に次の行をそのまま置く。
出典：Marn and Rosiello『Managing Price, Gaining Profit』（1992年）と Marn, Roegner and Zawada『The Power of Pricing』（2003年）の価格ウォーターフォールに基づく。

## Element definitions (Master section 3, binding)

- Standard list price （定価）: the price list figure the waterfall starts from, set to 100 [A].
- On-invoice elements （請求書に載る値引き）: deductions itemized on the invoice itself: standard, special, large volume, promotional, and end-customer discounts, and on-invoice promotions [A].
- Invoice price （請求書価格）: list price minus the on-invoice elements; the figure this framework says must never be judged by [A].
- Off-invoice elements （請求書に載らない漏れ）: cash discounts, receivables carrying cost, annual volume bonuses and rebates, cooperative advertising, merchandising allowances, off-invoice promotions, freight, consignment cost, market-development funds, on-line order discounts, performance penalties, slotting allowances, stocking allowances [A, the authors' catalogue].
- When the sale has no invoice, or another party takes its share before the money arrives: use the price the buyer is shown as the invoice price, trace every deduction from there to the money received in the payout records, and name any element the catalogue above does not hold as [Local], found in the records.
- Pocket price （手元価格）: invoice price minus the off-invoice elements; the revenue actually kept from the transaction [A].
- Pocket price band （手元価格の幅）: the distribution of pocket prices across all transactions of the one product in the period; built only from per transaction pocket prices, never from the average [A].
- Pocket margin （手元利益）: pocket price minus direct product costs and the costs incurred specifically to serve the individual account; computed only where those costs vary by account; where costs are uniform, pocket price is an adequate measure [A].
- Element policies and targets （決まりと目標）: each standard element carries an objective, accountability, and controls; discounting rules; and explicit pocket price targets by account size, type, and segment [A].

## Governing principles (binding)

- Judge by the pocket price: no customer, product, or transaction is judged by its invoice price, because the decisive leaks sit beyond the invoice and never appear on it [A, page 31].
- Records or honest gaps: every amount traces to a named record; a company wide total is entered as a total with the split owed; an element with no record is データなし and is never estimated [Master sections 3 and 7].
- The band, not only the average: the average waterfall and the per transaction band are both reported; a wide band is read against account facts, never written as bad in itself [A, pages 32 to 33].

## Required reading (part of this skill)

- Read `references/rules.md` for Exclusions (Master section 13.3), No additions rule, Reader layers (Master sections 15 and 16), and Internal self-check gate.

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Price waterfall / 価格ウォーターフォール
- **Subject:** Offer and price
- **Core question:** How much of our list price do we really keep?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a price that shrinks step by step; then customers lined up by what is left, bar height = how much they buy

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. When an optional PNG is rendered, visually inspect it before finalizing.

**Self-check gate (dual-mode output: Markdown default + optional PNG):**
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); optionally render a verified 1-page PNG when image rendering is available.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.

## Changelog

### v0.2.0 (2026-12-29)
- Corrected The Price Advantage (2nd ed., 2010) citation to Baker, Marn & Zawada; operationalized Pocket-Price Waterfall 3-point reconciliation gate; removed decorative Nagle & Müller 2017 citation; added Skills Executed to references/rules.md (0 release-gate errors).
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Marn & Rosiello 1992; Marn, Roegner & Zawada 2003/2010; Nagle & Müller 2017), and `evals/price-waterfall/cases.yaml` + `assertions.json`.
- Moved Exclusions through Internal Self-Check Gate verbatim into `references/rules.md` to stay under the 20,000-byte `SKILL.md` budget while preserving 100% of every rule. Retired rules: none.
