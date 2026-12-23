---
name: sk-ex-single-and-bundle
description: "Raise profit without discounts by a free-shipping threshold and a higher single price with the bundle price unchanged. Use for online sellers of goods people buy again. Draft."
---

# SKILL: SK-EX-SINGLE-AND-BUNDLE Raising the Single-Item Price While Holding the Bundle Price Flat, with a Free-Shipping Threshold v0.1 (DRAFT)

Status: DRAFT v0.1, built 2026-12-21 from the execution discovery (Row 7, pricing and offers in practice). Source: queue entry Q07-03. Fidelity self-check written beside this file (fidelity-self-check-SK-EX-SINGLE-AND-BUNDLE-v0.1.md). Independent fidelity judging and the value read are owed before this line is offered through the front door. Execution layer: the weekly update applies (Section W). This skill publishes nothing and changes no price itself; it produces the pricing change record of F3, and the reader makes the changes in their own store. The source also serves Row 14 (selling online) in its own filing; it is built once here, in Row 7, as the queue files it.

## F1 Header block

- FW ID: SK-EX-SINGLE-AND-BUNDLE
- Framework name: Raising Single-Item Base Price While Holding Bundle Price Flat + Free-Shipping Threshold. Japanese working name: 単品値上げ・セット価格据え置きと送料無料ライン.
- Author credit: AID only, in the exact credit line at F3.
- Skill version: v0.1 DRAFT (2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and both levers below carry that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one online seller of consumable or multi-buy products, improve unit economics without discounting by running the source's two levers (a free-shipping threshold in place of blanket free shipping, and a higher single-item price with bundle prices held flat) and produce the record of F3: the scope and fit record, one record per lever, and the conversion monitoring record the caution requires.
- Scope statement: online pricing structure for products buyers purchase singly or in bundles. Not price display typography (SK-EX-PRICE-SYMBOL), not in-person lineup structure (SK-EX-PRICE-LADDER), and not discounting, coupons, or sales campaigns, which no lever here uses. The fit limit is the caution's and is stated at Field 1: the levers suit consumable or multi-buy products; a seller whose products are neither is recorded as outside the fit, and the run stops there.
- Disposition of the other Row 7 entries: Q07-03 is this skill. The queue records it as a distinct technique from Q07-01 (shrinking the ¥ symbol relative to price digits, @appmarkelabo, 599 saves, the row's strongest candidate, built as SK-EX-PRICE-SYMBOL) and Q07-02 (the two-stage price-tiered lineup, @ksd_illust, 320 saves, built as SK-EX-PRICE-LADDER); all convert separately in this same batch. Sections 2C and 2D of the queue record no near-duplicate cluster and no silo pairing for Row 7, so nothing is folded or merged.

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

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one pricing change record with the following fields in this order, followed by the credit line as the last line.

Field 1. Scope and fit record. The products in scope, recorded as consumable, as multi-buy, or as neither, in the reader's own description; the current state before any change: the single-item price, each bundle's contents and price, and the current shipping terms (blanket free shipping, charged shipping, or an existing threshold, with its amount). Each item as supplied or recorded as not supplied. A scope recorded as neither consumable nor multi-buy is recorded as outside the caution's fit, and the run stops at this field.

Field 2. Lever 1 record: the free-shipping threshold. The threshold as set (amount and date), replacing blanket free shipping where that was the prior state; shipping charged below the threshold, as set; and each gradual raise of the threshold tested afterward, with its date. Where volume has grown, the source's closing note is recorded here: competing quotes from multiple 3PLs obtained, as obtained or as not yet obtained. A lever the reader did not apply is recorded as not applied, with the reason.

Field 3. Lever 2 record: the single-item raise with bundles held. The single-item price before and after, with the date of the change; each bundle's price recorded as unchanged, verified against Field 1's pre-change state; and the bundle's visible percentage discount against the single price, as it stood before and as it stands after, computed from the reader's own prices and labelled as computed. No bundle price may move inside this skill; a bundle change is recorded as outside this skill.

Field 4. Monitoring record. Per lever change: the conversion rate (or the closest count the reader's store gives, named as what it is) over a named period after the change, as counted from the reader's own record, or recorded as not countable. A change recorded as not countable is also recorded as unmonitored, and the record states that no further raise of that lever is made on unmonitored ground. Average order value and repeat purchase observations, if the reader counts them, are recorded here the same way, as counted or as not counted; the source's stated mechanism is never written in their place.

出典行：最後に次の1行をそのまま書く。
出典：AID「SK-EX-SINGLE-AND-BUNDLE 単品値上げ・セット据え置きと送料無料ライン」v0.1、2026-12-21。土台はXの実務投稿1件（DTC Midas @DTCMidas、2026-09-07、保存228件）であり、外部の著者の理論ではない。2つの手段は投稿の順序のままに記し、金額は読み手自身の設定として分けて記した。転換率の確認は本スキルの必須記録である。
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

Only the F3 output, in the F8 layers. No [AID] addition is admitted in this skill. Field 4's monitoring record operationalizes the queue's caution; it adds no lever. The computed discount percentages at Field 3 are arithmetic on the reader's own prices, labelled as computed; they add no figure.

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

Order of work: fix the scope, the fit, and the pre-change state (Field 1); set the free-shipping threshold and record its gradual raises (Field 2); raise the single-item price with every bundle verified held (Field 3); monitor conversion after each change and record it counted or not countable (Field 4); then run the F4 self-check and record it with the build.
