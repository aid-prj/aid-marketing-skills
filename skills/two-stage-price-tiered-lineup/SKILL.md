---
name: two-stage-price-tiered-lineup
legacy_id: SK-EX-PRICE-LADDER
description: "Design a production corporate tiered pricing lineup (Entry/Core Offer + High-Ticket Flagship/Enterprise Anchor) for B2B, SaaS, distributor, or B2C lines, paired with good-better-best-tiering and wired into Owner approval, decision-journal-and-kill-criteria, and rollback."
---

# Two-Stage Price-Tiered Product Lineup (Entry + High-Ticket Anchor)

Status: PRODUCTION v1.0.0 (2026-12-28; upgraded from v0.1 DRAFT built 2026-12-21 from execution discovery Row 7, queue entry Q07-02). Execution layer: weekly update applies (Section W). This skill sets no live price itself; it produces the governed run record of F3 and the corporate production layer below for Owner approval.

## F1 Header block

- FW ID: SK-EX-PRICE-LADDER
- Framework name: Two-Stage Price-Tiered Product Lineup (Low-Price Entry Items + High-Ticket Anchor Items), a 6-Step Price Ladder. Japanese working name: 入口商品と高額アンカーの2段階価格帯ラインナップ.
- Author credit: AID only, in the exact credit line at F3.
- Skill version: v1.0.0 (2026-12-28; upgraded from v0.1 DRAFT 2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and every step below carries that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one maker, pop-up shop, or small retail owner selling physical goods in person, arrange their merchandise on the source's two-stage logic (low-price entry items that stop passersby, high-ticket anchor items that carry total sales) as the source's six-step ladder, and produce the record of F3: the mapping of the reader's own items onto the ladder, the ladder as stocked, the stocking record, and the bestseller record.
- Scope statement: the price-tier structure of a physical lineup and its stocking. Not price display typography (SK-EX-PRICE-SYMBOL), not online bundle and shipping pricing (SK-EX-SINGLE-AND-BUNDLE), and not the setting of any individual item's price from cost or market data, which no step here does: the ladder's yen bands are the source case's bands, and the reader's own prices are recorded as the reader sets them.
- Disposition of the other Row 7 entries: Q07-02 is this skill. The queue records it as a distinct technique from Q07-01 (shrinking the ¥ symbol relative to price digits, @appmarkelabo, 599 saves, the row's strongest candidate, built as SK-EX-PRICE-SYMBOL) and Q07-03 (raising the single-item price while holding the bundle price flat, with a free-shipping threshold, @DTCMidas, 228 saves, built as SK-EX-SINGLE-AND-BUNDLE); all convert separately in this same batch. Sections 2C and 2D of the queue record no near-duplicate cluster and no silo pairing for Row 7, so nothing is folded or merged.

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

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one lineup record with the following fields in this order, followed by the credit line as the last line.

Field 1. Mapping record. The source's six steps with their items and yen bands, stated as the Design Festa case's; beside each step, the reader's own item mapped onto the same two-stage logic (entry, mid-tier, or anchor role named), with the reader's own price as the reader sets it, or the step recorded as unmapped with the reason. A reader whose goods do not divide into entry, mid-tier, and anchor is recorded as such, and the run stops at this field rather than forcing the mapping.

Field 2. Ladder record. The lineup as stocked, step by step in the source's order: for each step, the item stocked, its price, and its quantity class (heavier stock, standard, or small quantity), each as stocked or recorded as not stocked. Steps the reader does not stock are shown as not stocked, never silently dropped, so the ladder's gaps are visible.

Field 3. Stocking record. The source's stocking rule as carried out: heavier stock in the low-price entry items and a small number of high-price items, until bestsellers are known, recorded as carried out or as differed from, with what differed. Step 5's own watch (tote bags and cloth goods: inventory weight) is recorded where the reader stocks that step: the quantity held and the weight or bulk problem, if any, as the reader reports it.

Field 4. Bestseller record. What has become known: per step, the items that sold, as counted from the reader's own sales over a named period, or recorded as not yet known. When bestsellers are known, the record states the restocking change the reader made (heavier stock moved toward the known sellers), as made or as not made. No sales figure is stated that the reader did not count.

出典行：最後に次の1行をそのまま書く。
出典：AID「SK-EX-PRICE-LADDER 2段階価格帯ラインナップ」v0.1、2026-12-21。土台はXの実務投稿1件（イラストレーター生存戦略の粕田 @ksd_illust、2026-12-20、保存320件）であり、外部の著者の理論ではない。6段の階段と金額帯はデザインフェスタの出店事例のものとして記し、読み手の商品は読み手自身の対応付けとして分けて記した。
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

Only the F3 output, in the F8 layers. No [AID] addition is admitted in this skill. Field 1's mapping record operationalizes the queue's caution; it adds no step and no band.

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

### Chain 8 Risk, Approval, Rollback, and Commitment Sequence (Exact Order)
To eliminate the ordering defects flagged in the Chain 8 meta-audit, every corporate pricing tier change MUST execute in this exact order:
1. `price-waterfall` + `value-based-pricing-evc` (confirm leakage and economic value first).
2. `two-stage-price-tiered-lineup` + `good-better-best-tiering` + `decoy-effect` honesty check + `unit-economics-and-ltv`.
3. **Risk Gate:** `pre-mortem` + `scenario-planning` (model customer pushback, distributor margin reaction, and competitor counter-moves).
4. **Decision Quality Gate:** `strategic-decision-check` (weakest-element verdict; hold if Information or Values & Trade-Offs are insufficient).
5. **Undo Plan BEFORE Commitment:** `rollback` (define exact reversion trigger, contract-grandfathering rule, and channel price-list rollback procedure).
6. **Owner Approval** (explicit named executive sign-off via `rapid-daci-decision-roles`).
7. **Commitment Record:** `decision-journal-and-kill-criteria` (written immediately AFTER Owner approval, linking directly to the `rollback` plan and setting the Chain 11 review date).
8. **Customer & Channel Communication:** `difficult-conversations` when announcing a price or tier restructuring.

## Changelog

- v0.1 DRAFT (2026-12-21): Initial execution-layer build from Q07-02 discovery pin.
- v1.0.0 (2026-12-28): Promoted to production for corporate B2B/SaaS/distributor/B2C tiered pricing; wired companion Chain 8 checks and enforced exact Risk Gate -> `strategic-decision-check` -> `rollback` -> Owner approval -> `decision-journal-and-kill-criteria` sequence.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

- Every user-facing run of this skill MUST terminate with a rendered visual summary card (PNG) generated from the completed F3 fields, alongside the structured text record.
- Palette (locked standing ruling): background `#FFFFFF`, primary text and rules `#111111`, accent `#C62128` (at most one semantic region per figure for the single core verdict or bottleneck), structural greys `#BDBDBD` (frames/rules, never text), `#F2F2F2` (soft fill), `#666666` (secondary labels), `#FBE7E8` (accent tint fill, never text).
- Legibility check: inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable sans-serif font for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and confirm the rendered PNG passes the legibility check above.
