---
name: single-item-and-bundle-pricing
version: "0.2.2"
legacy_id: single-item-and-bundle-pricing
description: "Design production corporate single-offer vs. bundle pricing and order/volume-threshold economics for B2B, SaaS, distributor, or B2C lines, including a thin-data pricing fallback when survey and price-history records are absent."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Raising the Single-Item Price While Holding the Bundle Price Flat, with a Free-Shipping Threshold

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

- **Specific:** Design a governed corporate single-item vs. bundle pricing and order/volume-threshold recommendation (including thin-data fallback when price history is absent) under the F3 run record for Owner approval.
- **Testable:** Output passes when (1) all Required Evidence Inputs carry explicit source and date (or enter the documented thin-data fallback with provisional flags), (2) single-item vs. bundle margin and threshold math are shown transparently without inventing demand elasticity, (3) rollback/kill criteria and Owner approval gate are stated, and (4) missing cost/margin floor or requests to auto-change live prices trigger `HOLD`.
- **Achievable:** Governance-ready pricing recommendation packet (sets no live price itself).
- **Consistent:** Preserves every existing Required Evidence Input, F3 rule, Procedure, and `references/` file verbatim.

## Primary Frameworks

1. **Value-Based Pricing & Price Structure Design** - Thomas T. Nagle and Georg Müller, *The Strategy and Tactics of Pricing: A Guide to Growing More Profitably* (6th ed.), Routledge, 2017. *Governs:* separating single-item vs. bundle price fences and tying thresholds to contribution margin rather than cost-plus guesswork.
2. **Monetizing Innovation & Bundle Packaging** - Madhavan Ramanujam and Georg Tacke, *Monetizing Innovation: How Smart Companies Design the Product Around the Price*, Wiley, 2016. *Governs:* structuring bundles around distinct willingness-to-pay segments instead of arbitrary discounting.
3. **Price Psychology & Reference Anchoring** - Hermann Simon, *Confessions of the Pricing Man: How Price Affects Everything*, Springer, 2015. *Governs:* holding bundle price flat while raising the single-item anchor to shift mix profitably.
4. **When Not to Use:** Never set or push live prices automatically without Owner approval, and never invent unit costs or gross margins (issue `HOLD` if cost floors are missing).

## Framework Operational Gates (Mandatory Before Release)

1. **Nagle & Müller Economic Value Estimation (EVE) & Margin Gate**: Compute unit and bundle contribution margin (Price - COGS - shipping/fulfillment) and verify price fences before recommending any price change. PASS: bundle contribution margin per order >= single-item contribution margin AND free-shipping threshold sits >= 1.15x single-item price; FAIL: bundle dilutes contribution margin or cost/shipping inputs are missing -> `HOLD`. Library operating threshold (not from Nagle & Müller): the >= 1.15x free-shipping threshold is a library pricing rule, not a figure stated by Nagle & Müller.
2. **Ramanujam & Tacke Willingness-to-Pay (WTP) Packaging Gate**: Verify the bundle groups complementary items/quantities matched to a distinct buyer WTP segment rather than an arbitrary flat discount. PASS: bundle discount stays <= 20% off sum-of-singles with a stated segment use case; FAIL: arbitrary > 20% discount or unsegmented bundle stuffing -> FAIL and redesign. Library operating threshold (not from Ramanujam & Tacke): the <= 20% bundle-discount cap is a library pricing rule, not a figure stated by Ramanujam & Tacke.
3. **Simon Price-Anchoring Mix-Shift Gate**: Verify the single-item price raise creates a clear reference anchor favoring the flat-priced bundle. PASS: per-unit savings on the bundle >= 10% vs. the raised single-item price AND rollback/kill criteria are locked for Owner approval; FAIL: < 10% anchor spread or missing rollback criteria. Library operating threshold (not from Simon): the >= 10% anchor-spread minimum is a library pricing rule, not a figure stated by Simon.
Setting the three limits: the 1.15x, 20% and 10% figures are placeholders for limits this business has to set. Work each one out from its own contribution margin per order, the spread of its present order sizes, and the smallest price gap its buyers have been seen to respond to, or a bounded test where no record exists. Write the limit and its basis before judging, and give PASS or FAIL against that limit. Where the offer has no shipping, the first gate uses the order size or commitment that covers the cost of serving one order.

Status: PRODUCTION v1.0.0 (2026-12-28; upgraded from v0.1 DRAFT built 2026-12-21 from execution discovery Row 7, queue entry Q07-03). Execution layer: weekly update applies (Section W). This skill sets no live price itself; it produces the governed run record of F3 and the corporate production layer below for Owner approval.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Raising the Single-Item Price While Holding the Bundle Price Flat, with a Free-Shipping Threshold** (`single-item-and-bundle-pricing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design production corporate single-offer vs. bundle pricing and order/volume-threshold economics for B2B, SaaS, distributor, or B2C lines, including a thin-data pricing...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES

BEGIN OUTPUT SPEC
Corporate MOV / Suite-Bundle Primary Path & Intake research (法人標準パス・会話ペース・中間サマリー):
- **Intake research:** use available evidence without further intake questions.
- **Corporate MOV / Suite-Bundle Framing First (F3標準):** For corporate B2B, SaaS, distributor, and FMCG runs, lead Field 2 and Field 3 with **Minimum Order Value (MOV) / Freight-Prepaid Threshold / Multi-Module Suite Bundle** framing (最低発注額・送料条件・保守/複数モジュールバンドルの価格差設計), treating EC free-shipping threshold strictly as the B2C/DTC variant rather than the default corporate wording.
- **Interim 1-Page Executive Pricing & Tradeoff Summary (Stage 6 中間役員サマリー):** Immediately after completing Stage 6 packaging economics (before running Stages 7 to 11 governance gates), emit a boss-ready 1-page Japanese summary covering: (1) 単品価格とバンドル価格の改定案, (2) 想定ACV/AOVおよび粗利影響（暫定レンジ可）, (3) 営業現場・既存顧客の想定反発と対策, and (4) 稟議前に確定すべき残論点.
The output is one pricing change record with the following fields in this order, followed by the credit line as the last line.

Field 1. Scope and fit record. The products in scope, recorded as consumable, as multi-buy, or as neither, in the reader's own description; the current state before any change: the single-item price, each bundle's contents and price, and the current shipping terms (blanket free shipping, charged shipping, or an existing threshold, with its amount). Each item as supplied or recorded as not supplied. A scope recorded as neither consumable nor multi-buy is recorded as outside the caution's fit, and the run stops at this field.

Corporate-run mapping (v1.0.0 Corporate In-House Marketer Production Layer, corporate B2B, SaaS, and distributor runs only): record the corporate offers in scope (single SKU or single module, multi-unit pack, annual bundle, or multi-module SaaS suite), the current contract or list price of each, and the current order, freight, or concession terms (unpriced small-lot shipping, ad-hoc service concessions, minimum-order-value, or annual volume rebate tier), each as supplied or recorded as not supplied.

Field 2. Lever 1 record: the free-shipping threshold. The threshold as set (amount and date), replacing blanket free shipping where that was the prior state; shipping charged below the threshold, as set; and each gradual raise of the threshold tested afterward, with its date. Where volume has grown, the source's closing note is recorded here: competing quotes from multiple 3PLs obtained, as obtained or as not yet obtained. A lever the reader did not apply is recorded as not applied, with the reason.

Corporate-run mapping (corporate runs only): Lever 1 is recorded as the minimum-order-value (MOV) or freight-prepaid threshold, or the annual volume rebate tier, that replaces unpriced small-lot shipping or ad-hoc service concessions, with its amount or rebate rate and date as the reader set them, and the `price-waterfall` pocket-margin check recorded as done or not done.

Field 3. Lever 2 record: the single-item raise with bundles held. The single-item price before and after, with the date of the change; each bundle's price recorded as unchanged, verified against Field 1's pre-change state; and the bundle's visible percentage discount against the single price, as it stood before and as it stands after, computed from the reader's own prices and labelled as computed. No bundle price may move inside this skill; a bundle change is recorded as outside this skill.

Corporate-run mapping (corporate runs only): Lever 2 is recorded as the single-offer or single-module contract price before and after, with every multi-unit pack, annual bundle, or suite price verified unchanged, and the visible contract-price advantage of the bundle labelled as computed from the reader's own prices.

Field 4. Monitoring record. Per lever change: the conversion rate (or the closest count the reader's store gives, named as what it is) over a named period after the change, as counted from the reader's own record, or recorded as not countable. A change recorded as not countable is also recorded as unmonitored, and the record states that no further raise of that lever is made on unmonitored ground. Average order value and repeat purchase observations, if the reader counts them, are recorded here the same way, as counted or as not counted; the source's stated mechanism is never written in their place.

Corporate-run mapping (corporate runs only): monitor each lever change by order conversion, average contract value (ACV), distributor reorder rate, or rebate-tier uptake, as counted from the reader's own records over a named period, or as not countable, with the same unmonitored rule.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「Single-Item and Bundle Pricing（単品・バンドル価格および発注条件設計）」v1.0.1、2026-12-28。法人向けMOV/スイートバンドル標準パス、薄データ時のフォールバック規約、およびStage 6中間役員サマリーは[Local]による標準化設計である。
END OUTPUT SPEC

## Procedure

Order of work: fix the scope, channel fit, and pre-change commercial state (Field 1); set the Corporate MOV / freight-prepaid threshold (or B2C free-shipping threshold) and record staged adjustments (Field 2); lift the single-item / single-module price while holding multi-unit or suite bundle prices flat (Field 3); monitor conversion/ACV after each change and emit the Interim 1-Page Executive Pricing & Tradeoff Summary before downstream governance gates (Field 4); then run the F4 self-check and record it with the build.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Section W: weekly update (execution layer); Corporate In-House Marketer Production Layer (v1.0.0, 2026-12-28); Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Nagle & Müller EVE/Margin (>= 1.15x threshold), Ramanujam & Tacke WTP Packaging (<= 20% bundle discount), and Simon Price-Anchoring (>= 10% spread + rollback) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Nagle & Müller 2017; Ramanujam & Tacke 2016; Simon 2015), and `evals/single-item-and-bundle-pricing/cases.yaml` + `assertions.json`.
- Preserved all existing Required Evidence Inputs, F3 rules, and `references/` files verbatim. Retired rules: none.
