---
name: two-stage-price-tiered-lineup
version: "0.1.0"
legacy_id: two-stage-price-tiered-lineup
description: "Design a production corporate tiered pricing lineup (Entry/Core Offer + High-Ticket Flagship/Enterprise Anchor) for B2B, SaaS, distributor, or B2C lines, paired with good-better-best-tiering and wired into Owner approval, decision-journal-and-kill-criteria, and rollback."
---

# Two-Stage Price-Tiered Product Lineup (Entry + High-Ticket Anchor)

Status: PRODUCTION v1.0.0 (2026-12-28; upgraded from v0.1 DRAFT built 2026-12-21 from execution discovery Row 7, queue entry Q07-02). Execution layer: weekly update applies (Section W). This skill sets no live price itself; it produces the governed run record of F3 and the corporate production layer below for Owner approval.

## F1 Header block

- FW ID: two-stage-price-tiered-lineup
- Framework name: Two-Stage Price-Tiered Product Lineup (Low-Price Entry Items + High-Ticket Anchor Items), a 6-Step Price Ladder. Japanese working name: 入口商品と高額アンカーの2段階価格帯ラインナップ.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v0.1.0 (2026-12-28; upgraded from v0.1 DRAFT 2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and every step below carries that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: for corporate B2B, FMCG, SaaS, distributor, or retail marketing leads, structure a product/plan lineup on two-stage Good-Better-Best price-tier logic (entry tier that drives category entry and trial, core mid-tier, and high-ticket flagship/anchor tier that protects total margin and frames value) and produce an executive-ready Tiered Lineup & Margin Card (営業本部向け価格帯ラインナップ・粗利確認カード). (The original physical pop-up / handmade-booth case is preserved solely in F2 source attribution.)
- Scope statement: the price-tier structure of a physical lineup and its stocking. Not price display typography (price-display-symbol), not online bundle and shipping pricing (single-item-and-bundle-pricing), and not the setting of any individual item's price from cost or market data, which no step here does: the ladder's yen bands are the source case's bands, and the reader's own prices are recorded as the reader sets them.
- Disposition of the other Row 7 entries: Q07-02 is this skill. The queue records it as a distinct technique from Q07-01 (shrinking the ¥ symbol relative to price digits, @appmarkelabo, 599 saves, the row's strongest candidate, built as price-display-symbol) and Q07-03 (raising the single-item price while holding the bundle price flat, with a free-shipping threshold, @DTCMidas, 228 saves, built as single-item-and-bundle-pricing); all convert separately in this same batch. Sections 2C and 2D of the queue record no near-duplicate cluster and no silo pairing for Row 7, so nothing is folded or merged.

## F2 Source pin and evidence discipline

Pinned source, held locally:

1. X post by イラストレーター生存戦略の粕田 (@ksd_illust), 2026-12-20, https://x.com/ksd_illust/status/2134611268745007119. Popularity as read 2026-12-21: 320 saves, 23 reposts, 1 quote, 286 likes, 18,959 views. Held text: the candidate block in the shared discovery Doc export (372,090 characters, the same export the build queue was compiled from). Queue entry: Q07-02. One record note: the queue entry omits the quote count the held block carries (1 quote); this skill follows the held block, and the omission is recorded in the self-check.

The source's technique, in the source's own order (this is the whole of what this skill may teach). Arrange the merchandise in a clear 6-step price ladder combining volume drivers and margin drivers:

(1) Postcards (100 to 300 JPY) as low-friction entry and business card substitute.
(2) Stickers (200 to 500 JPY) in many varieties, to trigger add-on buys.
(3) Pin badges (300 to 500 JPY), for gacha-like multi-buy.
(4) Acrylic keychains (700 to 1,200 JPY) as the mid-price core.
(5) Tote bags and cloth goods (1,500 to 3,000 JPY; watch inventory weight).
(6) Original and one-of-a-kind pieces (several thousand to tens of thousands JPY, small quantity), to spike revenue.

And the source's stocking rule, carried whole: start with heavier stock in the low-price entry items and a small number of high-price items, until bestsellers are known.

Caution carried from the queue, on the face of the skill: the exact items and yen bands are drawn from Design Festa (illustrator booths); non-craft shops need to map their own entry, mid-tier, and anchor products onto the same two-stage logic. Field 1 exists to carry that caution as the mapping record: the six steps and their bands are stated as the source case's wherever they appear, and the reader's own items are recorded as the reader's, in the reader's own price bands where they differ. No run presents the Design Festa bands as the prices a non-craft shop should charge.

Tools the source names: none. Tool dependency judgment (the wide-acceptance rule): no tool dependency exists.

Evidence discipline: what sells is recorded only from the reader's own sales (Field 4), as counted or as not countable. The source case's outcome is not stated as a result anywhere in the held text, and this skill states none: the ladder is taught as the author's arrangement, not as a promised sales figure.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Two-Stage Price-Tiered Product Lineup (Entry + High-Ticket Anchor)** (`two-stage-price-tiered-lineup`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Design a production corporate tiered pricing lineup (Entry/Core Offer + High-Ticket Flagship/Enterprise Anchor) for B2B, SaaS, distributor, or B2C lines, paired with...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one lineup record with the following fields in this order, followed by the credit line as the last line.

Intake Pacing & Corporate Primary Path (会話ペースと法人標準出力):
- **Turn-Pacing Cap:** Ask at most 3 to 4 plain-Japanese questions per turn.
- **Corporate Primary Output (営業本部向け価格帯ラインナップ・粗利確認カード):** Lead every corporate B2B/FMCG/SaaS run with a clean Good-Better-Best & channel-allocation table (松・竹・梅／入口・主力・上位フラッグシップの役割、対象チャネル、定価・想定手元価格レンジ、粗利メモ、営業トーク上の位置づけ). Never place the historical Design Festa booth table side-by-side in a corporate executive deliverable; keep Design Festa attribution strictly in F2.

Field 1. Corporate Tier & Channel-Allocation Mapping (Primary Path). Map the company's own products, plans, or channel assortments onto the two-stage Good-Better-Best structure (entry / trial tier, core mid-tier, and high-ticket anchor / flagship tier), recording each tier's commercial role, target channel, list/contract price (as supplied), and margin band (or `要確認` if not supplied). If the lineup does not divide into entry, mid-tier, and anchor roles, record that plainly and stop rather than forcing an artificial split.

Note on origin attribution: the historical physical-booth six-step example (pinned in F2) is retained only as provenance reference and is never required in Field 1 corporate tables.

Field 2. Ladder record. The lineup as stocked, step by step in the source's order: for each step, the item stocked, its price, and its quantity class (heavier stock, standard, or small quantity), each as stocked or recorded as not stocked. Steps the reader does not stock are shown as not stocked, never silently dropped, so the ladder's gaps are visible.

Corporate-run mapping (corporate runs only): for each step, record the corporate tier, SaaS plan, or distributor assortment offered, its contract or list price, and its sales emphasis (actively sold entry tier, standard, or limited flagship offer), each as offered or recorded as not offered, so tier gaps stay visible.

Field 3. Stocking record. The source's stocking rule as carried out: heavier stock in the low-price entry items and a small number of high-price items, until bestsellers are known, recorded as carried out or as differed from, with what differed. Step 5's own watch (tote bags and cloth goods: inventory weight) is recorded where the reader stocks that step: the quantity held and the weight or bulk problem, if any, as the reader reports it.

Corporate-run mapping (corporate runs only): record the stocking rule as the distributor or channel allocation rule carried out (broader allocation to the low-price entry tier and a limited allocation to the high-ticket anchor tier until bestselling tiers are known), as carried out or as differed from, with what differed. Inventory weight is recorded only where the corporate run holds physical stock.

Field 4. Bestseller record. What has become known: per step, the items that sold, as counted from the reader's own sales over a named period, or recorded as not yet known. When bestsellers are known, the record states the restocking change the reader made (heavier stock moved toward the known sellers), as made or as not made. No sales figure is stated that the reader did not count.

Corporate-run mapping (corporate runs only): record, per tier, the contracts, subscriptions, or distributor orders that closed, as counted from the reader's own records over a named period, or as not yet known, and any contract, rebate, or allocation change the reader made toward the known sellers, as made or as not made.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「Two-Stage Price-Tiered Lineup（松竹梅・二段階価格ラインナップ設計）」v1.0.1、2026-12-28。法人B2B/FMCG/SaaS向けGood-Better-Best・チャネル配分設計および営業本部向け確認カード形式は[Local]による標準化設計である。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

- CL1. Does Field 1 state the six steps and bands as the source case's, with the reader's items mapped beside them or the step recorded as unmapped?
- CL2. Does Field 2 show every step as stocked or not stocked, in the source's order, with no gap hidden?
- CL3. Does Field 3 record the stocking rule as carried out or differed from, and step 5's inventory weight watch where that step is stocked?
- CL4. Does Field 4 record bestsellers only as counted from the reader's own sales, or as not yet known, with no figure the reader did not count?
- CL5. Is the credit line exact and last?

## F5 Exclusions

Presenting the Design Festa items or yen bands as the prices any other shop should charge; forcing a mapping onto goods that do not divide into entry, mid-tier, and anchor (Field 1 records the stop instead); stocking heavy quantities of high-price items before bestsellers are known, while calling it the source's stocking rule; stating any sales result for the source case or for the reader that was not counted; and setting an individual item's price inside this skill, which no step does.

## F6 No additions rule

Only the F3 output, in the F8 layers, plus the v1.0.0 Corporate In-House Marketer Production Layer (2026-12-28) appended after the Procedure, which is chartered here for corporate B2B, SaaS, distributor, and B2C tiered pricing runs inside Chain 8, together with the corporate-run mapping lines inside F3 Fields 1 to 4. Those lines map B2B contract and distributor equivalents onto the existing F3 fields for corporate runs; they add no step, no band, and no figure, and they do not change the retail record. Field 1's mapping record operationalizes the queue's caution; it adds no step and no band. Outside the chartered layer and its F3 mapping lines, no [Local] addition is admitted in this skill.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number (the yen bands, the save counts, the reader's counted sales) stated without its locator; D19 on the stocking rule and on the caution's mapping discipline, which may not be dropped or softened in any output.

## F8 Reader layers

Order: ① the governing box (the F1 header facts and the F2 caution in short form), ② the full output (the F3 fields in order, credit line exact and last), ③ the plain block in the standard shape: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. The plain block explains the lineup to the reader in plain words; it never presents the source case's bands as the reader's prices without Field 1's mapping beside them.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks

No test pack exists yet for this line. The first judged run builds one from a worked mapping for a fictional small non-craft retailer, and records it beside this skill before the line is offered.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in the reader-facing record. Locators live in F1 and F2 only. (The disposition record at F1 is build record, not reader output.)

## F12 Custody

New version beside old, never shorter. This draft is local only; independent checking is still owed. Named limit, on the face: the held record is the discovery Doc's candidate block, not the post's full verbatim text, so the skill teaches only what the block records. The source case's sales outcome is not in the held text and none is stated.

## Section W: weekly update (execution layer)

This skill sits on in-person selling practice at events and small retail. Its last-checked date is in F1. A weekly refresh re-checks: the source post for edits; and event or venue rules only where a run's venue publishes a change the reader can point to. Moved ground means a new version and a fresh fidelity check. Framework skills carry no such cadence; this one does.

## Procedure

Order of work: map the reader's goods onto the two-stage logic beside the source's six steps (Field 1); record the ladder as stocked, gaps visible (Field 2); record the stocking rule as carried out, with the step 5 weight watch (Field 3); record bestsellers as they become known and the restocking change (Field 4); then run the F4 self-check and record it with the build.

## Corporate In-House Marketer Production Layer (v1.0.0, 2026-12-28)

This production upgrade expands `two-stage-price-tiered-lineup` from market stalls and small retail to full corporate B2B, SaaS, distributor, and B2C tiered pricing architecture inside Chain 8 (Pricing, Commercial Offer, and Revenue Economics), while keeping the original pinned retail two-stage anchor logic intact.

### Corporate B2B / SaaS / Distributor Tiering Architecture
- **Entry / Core Commercial Tier:** Low-friction entry SKU, starter SaaS tier, or standard distributor assortment that proves value quickly without cannibalising flagship gross margin.
- **High-Ticket Anchor / Flagship / Enterprise Tier:** High-margin enterprise suite, full-service retainer, or premium flagship line whose genuine delivered scope (SLA, integrations, dedicated support, exclusivity) legitimately anchors perceived value.
- **Mandatory Companion Checks:** Pair with `good-better-best-tiering` (when a 3-tier corporate ladder is required), `decoy-effect` (strictly as an honesty and fairness check - never fabricate fake tiers), `bowmans-strategy-clock` (competitive position check), and `unit-economics-and-ltv` (gross margin and churn impact check).

### Chain 8 Risk, Approval, Rollback, and Commitment Sequence (Exact Order, Router v2 C8 Steps 5 to 12)
For corporate pricing tier changes, the Chain 8 handoff after this skill follows Router v2 Chain 8 Steps 5 to 12 in this exact order:
1. **Step 5, Position check:** `bowmans-strategy-clock`.
2. **Step 6, Economics check:** `unit-economics-and-ltv` (margin and churn effect).
3. **Step 7, Decision build:** `proact-decision-making` -> `rapid-daci-decision-roles`.
4. **Step 8, Risk gate:** `pre-mortem`, plus `scenario-planning` when rival response is uncertain (model customer pushback, distributor margin reaction, and competitor counter-moves).
5. **Step 9, Decision quality:** `strategic-decision-check` (weakest-element verdict; hold if Information or Values & Trade-Offs are insufficient).
6. **Step 10, Undo plan:** `rollback` (define exact reversion trigger, contract-grandfathering rule, and channel price-list rollback procedure BEFORE commitment).
7. **Step 11, Owner approval, then commitment record:** **Owner Approval** (explicit named executive sign-off) -> `decision-journal-and-kill-criteria` (Commitment Record written immediately AFTER Owner approval, linking directly to the `rollback` plan and setting the Chain 11 review date).
8. **Step 12, Customer communication:** `difficult-conversations` when a price or tier restructuring is announced.
9. **Step 13, Handoff:** C5 or C6 to communicate, then Chain 11 (`corporate-small-n-measurement` or `workflow-reporting`) at the review date.

## Changelog

- v0.1 DRAFT (2026-12-21): Initial execution-layer build from Q07-02 discovery pin.
- v1.0.1 (2026-12-28): Promoted to production for corporate B2B/SaaS/distributor/B2C tiered pricing; wired companion Chain 8 checks and enforced exact Risk Gate -> `strategic-decision-check` -> `rollback` -> Owner approval -> `decision-journal-and-kill-criteria` sequence.
- v1.0.0 patch (2026-12-28, C8-V3-001, C8-V3-003): F3 credit line updated from v0.1, 2026-12-21 to v1.0.0, 2026-12-28; F6 amended to charter the v1.0.0 Corporate In-House Marketer Production Layer and B2B contract/distributor mapping lines added to F3 Fields 1 to 4; Chain 8 handoff sequence aligned with Router v2 C8 Steps 5 to 12, adding `bowmans-strategy-clock` (Step 5) and `proact-decision-making` -> `rapid-daci-decision-roles` (Step 7) before the Risk Gate.

## Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）

**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary card generated from the completed F3 fields as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual summary card (PNG) matching the Markdown output.
- Palette (locked standing ruling): background `#FFFFFF`, primary text and rules `#111111`, accent `#C62128` (at most one semantic region per figure for the single core verdict or bottleneck), structural greys `#BDBDBD` (frames/rules, never text), `#F2F2F2` (soft fill), `#666666` (secondary labels), `#FBE7E8` (accent tint fill, never text).
- Legibility check (applies only when an optional PNG is rendered): inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable sans-serif font for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and, when an optional PNG is rendered, confirm that it passes the legibility check above.
