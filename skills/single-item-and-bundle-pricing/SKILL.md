---
name: single-item-and-bundle-pricing
version: "0.1.0"
legacy_id: single-item-and-bundle-pricing
description: "Design production corporate single-offer vs. bundle pricing and order/volume-threshold economics for B2B, SaaS, distributor, or B2C lines, including a thin-data pricing fallback when survey and price-history records are absent."
---

# Raising the Single-Item Price While Holding the Bundle Price Flat, with a Free-Shipping Threshold

Status: PRODUCTION v1.0.0 (2026-12-28; upgraded from v0.1 DRAFT built 2026-12-21 from execution discovery Row 7, queue entry Q07-03). Execution layer: weekly update applies (Section W). This skill sets no live price itself; it produces the governed run record of F3 and the corporate production layer below for Owner approval.

## F1 Header block

- FW ID: single-item-and-bundle-pricing
- Framework name: Raising Single-Item Base Price While Holding Bundle Price Flat + Free-Shipping Threshold. Japanese working name: 単品値上げ・セット価格据え置きと送料無料ライン.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v0.1.0 (2026-12-28; upgraded from v0.1 DRAFT 2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and both levers below carry that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one online seller of consumable or multi-buy products, improve unit economics without discounting by running the source's two levers (a free-shipping threshold in place of blanket free shipping, and a higher single-item price with bundle prices held flat) and produce the record of F3: the scope and fit record, one record per lever, and the conversion monitoring record the caution requires.
- Scope statement: online pricing structure for products buyers purchase singly or in bundles. Not price display typography (price-display-symbol), not in-person lineup structure (two-stage-price-tiered-lineup), and not discounting, coupons, or sales campaigns, which no lever here uses. The fit limit is the caution's and is stated at Field 1: the levers suit consumable or multi-buy products; a seller whose products are neither is recorded as outside the fit, and the run stops there.
- Disposition of the other Row 7 entries: Q07-03 is this skill. The queue records it as a distinct technique from Q07-01 (shrinking the ¥ symbol relative to price digits, @appmarkelabo, 599 saves, the row's strongest candidate, built as price-display-symbol) and Q07-02 (the two-stage price-tiered lineup, @ksd_illust, 320 saves, built as two-stage-price-tiered-lineup); all convert separately in this same batch. Sections 2C and 2D of the queue record no near-duplicate cluster and no silo pairing for Row 7, so nothing is folded or merged.

## F2 Source pin and evidence discipline

Pinned source, held locally:

1. X post by DTC Midas (@DTCMidas), 2026-09-07, https://x.com/DTCMidas/status/2096967770659312126. Popularity as read 2026-12-21: 228 saves, 10 reposts, 8 quotes, 214 likes, 61,695 views. Held text: the candidate block in the shared discovery Doc export (372,090 characters, the same export the build queue was compiled from). Queue entry: Q07-03.

The source's technique, in the source's own order (this is the whole of what this skill may teach). Two concrete pricing levers to improve unit economics without slashing margins:

(1) Replace blanket free shipping with a free-shipping threshold: charge shipping on smaller orders below the threshold, so small orders cover cost and shoppers add items to unlock free shipping; test raising the threshold gradually.
(2) Increase the price of buying a single (1-item) unit while keeping multi-item bundle prices unchanged: this widens the visible percentage discount on bundles, raises average order value (AOV), and improves repeat retention because multi-unit buyers have enough product to build a habit.

And the source's closing note, carried as a later step, not a third lever: getting competing quotes from multiple 3PLs once volume grows. Field 2 records it where volume has grown; it is never presented as part of either lever.

The effects named in lever 2 (a wider visible bundle discount, higher AOV, better repeat retention) are the source's stated mechanism, recorded as the source's wherever they appear. No run of this skill presents them as the reader's measured results; the reader's results enter only through Field 4's monitoring record, as counted or as not countable.

Caution carried from the queue, on the face of the skill: best suited to consumable or multi-buy products; monitor conversion rate after raising single-item prices or shipping thresholds. Field 1 carries the fit half of that caution as a scope record, and Field 4 carries the monitoring half as a required record: every lever change is followed by a conversion observation over a named period, as counted from the reader's own store record, or recorded as not countable, in which case the record says the change stands unmonitored and the next raise waits.

Tools the source names: any EC store / pricing table. Tool dependency judgment (the wide-acceptance rule): no named product is required; the levers are settings in whatever store platform the reader already sells on, so the dependency does not count against the candidate. The 3PL note names a service category (third-party logistics providers), not a product; obtaining competing quotes is the reader's own errand, recorded at Field 2 only when volume has grown.

Evidence discipline: prices, thresholds, and conversion figures enter the record only as the reader set or counted them, each with its date. No figure for the new single price, the threshold amount, or an expected conversion change is supplied by this skill or by the source; the source names no amounts, and none are invented here.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Raising the Single-Item Price While Holding the Bundle Price Flat, with a Free-Shipping Threshold** (`single-item-and-bundle-pricing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design production corporate single-offer vs. bundle pricing and order/volume-threshold economics for B2B, SaaS, distributor, or B2C lines, including a thin-data pricing...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
Corporate MOV / Suite-Bundle Primary Path & Turn-Pacing Cap (法人標準パス・会話ペース・中間サマリー):
- **Turn-Pacing Cap:** Ask at most 3 to 4 plain-Japanese questions per turn.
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
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

- CL1. Does Field 1 record the fit (consumable, multi-buy, or neither) and the full pre-change state, and stop the run where the fit fails?
- CL2. Does Field 2 record the threshold as set with its date, each gradual raise tested, and the 3PL note only where volume has grown?
- CL3. Does Field 3 record the single price before and after, every bundle price verified unchanged, and the visible discount percentages labelled as computed from the reader's own prices?
- CL4. Does Field 4 monitor every lever change as counted or as not countable, with unmonitored changes marked and no further raise built on them?
- CL5. Is the credit line exact and last?

## F5 Exclusions

Discounting, coupons, or sale pricing inside this skill (the levers work by raising and holding, never by cutting); moving any bundle price while recording the run under this skill; raising the single price or the threshold again on unmonitored ground (Field 4 forbids it); applying the levers to products recorded as neither consumable nor multi-buy; stating the source's mechanism (wider visible discount, higher AOV, better retention) as the reader's measured result; and supplying any amount for the threshold or the new single price, which are the reader's settings only.

## F6 No additions rule

Only the F3 output, in the F8 layers, plus the v1.0.0 Corporate In-House Marketer Production Layer (2026-12-28) appended after the Procedure, which is chartered here for corporate B2B, SaaS, distributor, and B2C offer-packaging runs inside Chain 8, together with the corporate-run mapping lines inside F3 Fields 1 to 4. Those lines map B2B contract, minimum-order, and rebate equivalents onto the existing F3 fields for corporate runs; they add no lever and no figure, and they do not change the retail record. Field 4's monitoring record operationalizes the queue's caution; it adds no lever. The computed discount percentages at Field 3 are arithmetic on the reader's own prices, labelled as computed; they add no figure. Outside the chartered layer and its F3 mapping lines, no [Local] addition is admitted in this skill.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number (prices, thresholds, percentages, save counts, counted conversion figures) stated without its locator; D19 on Field 4's monitoring record and on the bundle-held verification at Field 3, which may not be dropped or softened in any output.

## F8 Reader layers

Order: ① the governing box (the F1 header facts and the F2 caution in short form), ② the full output (the F3 fields in order, credit line exact and last), ③ the plain block in the standard shape: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. The plain block explains the changes to the reader in plain words; it never presents the source's stated mechanism as the reader's measured outcome without Field 4's count beside it.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks

No test pack exists yet for this line. The first judged run builds one from a worked change on a fictional small seller of a consumable product, and records it beside this skill before the line is offered.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in the reader-facing record. Locators live in F1 and F2 only. (The disposition record at F1 is build record, not reader output.)

## F12 Custody

New version beside old, never shorter. This draft is local only; independent checking is still owed. Named limit, on the face: the held record is the discovery Doc's candidate block, not the post's full verbatim text, so the skill teaches only what the block records. The source names no amounts for the threshold or the raise, and none are stated anywhere in this skill.

## Section W: weekly update (execution layer)

This skill sits on EC platform pricing and shipping settings that move. Its last-checked date is in F1. A weekly refresh re-checks: the source post for edits; and the pricing and shipping settings of a run's store platform only where that platform publishes a change the reader can point to. Moved ground means a new version and a fresh fidelity check. Framework skills carry no such cadence; this one does.

## Procedure

Order of work: fix the scope, channel fit, and pre-change commercial state (Field 1); set the Corporate MOV / freight-prepaid threshold (or B2C free-shipping threshold) and record staged adjustments (Field 2); lift the single-item / single-module price while holding multi-unit or suite bundle prices flat (Field 3); monitor conversion/ACV after each change and emit the Interim 1-Page Executive Pricing & Tradeoff Summary before downstream governance gates (Field 4); then run the F4 self-check and record it with the build.

## Corporate In-House Marketer Production Layer (v1.0.0, 2026-12-28)

This production upgrade extends `single-item-and-bundle-pricing` from repeat-goods e-commerce sellers to corporate B2B, SaaS, distributor, and B2C offer-packaging economics inside Chain 8, preserving the original pinned source custody while closing two audit gaps: corporate channel applicability and thin-data pricing fallback.

### Corporate Mapping of the Two Packaging Levers
1. **Order / Volume / Freight Threshold (replacing blanket free concessions):**
   - For B2C/DTC: replace blanket free shipping with a margin-checked free-shipping threshold.
   - For B2B / Distributor / Wholesale: replace unpriced small-lot shipping or ad-hoc service concessions with a clear minimum-order-value (MOV) / freight-prepaid threshold or annual volume rebate tier, checked against `price-waterfall` pocket margin.
2. **Single-Offer / Single-Module Price Lift While Holding Multi-Unit / Suite Bundle Flat:**
   - Widens the transparent economic advantage of buying the multi-unit pack, annual bundle, or multi-module SaaS suite without discounting the bundle price - lifting average contract value (ACV/AOV) and strengthening retention through deeper product adoption.
   - Check `unit-economics-and-ltv` to confirm single-unit margin covers fulfillment/onboarding cost and bundle margin stays above floor.

### Thin-Data Pricing Fallback Protocol (When Survey and Price-History Data Are Absent)
When a corporate team lacks BOTH survey willingness-to-pay data (`van-westendorp-price-sensitivity`) AND historical price-change records (`price-elasticity-and-thresholds`):
1. Do NOT invent elasticity numbers or guess a threshold from intuition.
2. Run `value-based-pricing-evc` using verifiable customer cost/time-saved operational records to establish an Economic Value floor and ceiling.
3. Issue a named **Bounded Evidence Request**: 5 to 10 past-behaviour commercial interviews (`the-mom-test`) with existing buyers/distributors plus a bounded pilot (e.g. new-account cohort or single region) with pre-set `rollback` criteria.
4. Log the thin-data status explicitly in `strategic-decision-check` (Information element) so the Owner chooses knowingly between a bounded pilot or delaying until data is gathered.

### Chain 8 Commitment & Rollback Handoff (Router v2 C8 Steps 5 to 12)
Feed verified single-vs-bundle economics strictly through Router v2 Chain 8 Steps 5 to 12, in this exact order: Step 5 `bowmans-strategy-clock` (position check) -> Step 6 `unit-economics-and-ltv` (economics check) -> Step 7 `proact-decision-making` -> `rapid-daci-decision-roles` (decision build) -> Step 8 `pre-mortem`, plus `scenario-planning` when rival response is uncertain (risk gate) -> Step 9 `strategic-decision-check` (decision quality) -> Step 10 `rollback` (reversion plan ready BEFORE commitment) -> Step 11 **Owner Approval** -> `decision-journal-and-kill-criteria` (Commitment Record + review date) -> Step 12 `difficult-conversations` (for existing-customer/distributor notice) -> Step 13 C5 or C6 to communicate, then Chain 11 (`corporate-small-n-measurement` or `workflow-reporting`) at the review date.

## Changelog

- v0.1 DRAFT (2026-12-21): Initial execution-layer build from Q07-03 discovery pin.
- v1.0.1 (2026-12-28): Promoted to production for corporate B2B/SaaS/distributor/B2C packaging economics; added Thin-Data Pricing Fallback Protocol and wired exact Chain 8 risk, rollback, Owner approval, and Decision Journal sequence.
- v1.0.0 patch (2026-12-28, C8-V3-001, C8-V3-003): F3 credit line updated from v0.1, 2026-12-21 to v1.0.0, 2026-12-28; F6 amended to charter the v1.0.0 Corporate In-House Marketer Production Layer and B2B contract/rebate mapping lines added to F3 Fields 1 to 4; Chain 8 handoff sequence aligned with Router v2 C8 Steps 5 to 12, adding `bowmans-strategy-clock`, `proact-decision-making`, and `rapid-daci-decision-roles`.

## Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）

**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary card generated from the completed F3 fields as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual summary card (PNG) matching the Markdown output.
- Palette (locked standing ruling): background `#FFFFFF`, primary text and rules `#111111`, accent `#C62128` (at most one semantic region per figure for the single core verdict or bottleneck), structural greys `#BDBDBD` (frames/rules, never text), `#F2F2F2` (soft fill), `#666666` (secondary labels), `#FBE7E8` (accent tint fill, never text).
- Legibility check (applies only when an optional PNG is rendered): inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable sans-serif font for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and, when an optional PNG is rendered, confirm that it passes the legibility check above.
