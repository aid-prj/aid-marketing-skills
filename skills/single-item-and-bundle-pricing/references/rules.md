
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block

- FW ID: single-item-and-bundle-pricing
- Framework name: Raising Single-Item Base Price While Holding Bundle Price Flat + Free-Shipping Threshold. Japanese working name: 単品値上げ・セット価格据え置きと送料無料ライン.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v0.1.0 (2026-12-28; upgraded from v0.1 DRAFT 2026-12-21).
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and both levers below carry that pin.
- Last checked against sources: 2026-12-21.
- Job of this skill: given one online seller of consumable or multi-buy products, improve unit economics without discounting by running the source's two levers (a free-shipping threshold in place of blanket free shipping, and a higher single-item price with bundle prices held flat) and produce the record of F3: the scope and fit record, one record per lever, and the conversion monitoring record the caution requires.
- Scope statement: online pricing structure for products buyers purchase singly or in bundles. Not price display typography (price-display-symbol), not in-person lineup structure (entry-and-premium-tier-pricing), and not discounting, coupons, or sales campaigns, which no lever here uses. The fit limit is the caution's and is stated at Field 1: the levers suit consumable or multi-buy products; a seller whose products are neither is recorded as outside the fit, and the run stops there.
- Disposition of the other Row 7 entries: Q07-03 is this skill. The queue records it as a distinct technique from Q07-01 (shrinking the ¥ symbol relative to price digits, @appmarkelabo, 599 saves, the row's strongest candidate, built as price-display-symbol) and Q07-02 (the two-stage price-tiered lineup, @ksd_illust, 320 saves, built as entry-and-premium-tier-pricing); all convert separately in this same batch. Sections 2C and 2D of the queue record no near-duplicate cluster and no silo pairing for Row 7, so nothing is folded or merged.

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

## Corporate In-House Marketer Production Layer (v1.0.0, 2026-12-28)

This production upgrade extends `single-item-and-bundle-pricing` from repeat-goods e-commerce sellers to corporate B2B, SaaS, distributor, and B2C offer-packaging economics inside Chain 8, preserving the original pinned source custody while closing two audit gaps: corporate channel applicability and thin-data pricing fallback.

### Corporate Mapping of the Two Packaging Levers
1. **Order / Volume / Freight Threshold (replacing blanket free concessions):**
   - For B2C/DTC: replace blanket free shipping with a margin-checked free-shipping threshold.
   - For B2B / Distributor / Wholesale: replace unpriced small-lot shipping or ad-hoc service concessions with a clear minimum-order-value (MOV) / freight-prepaid threshold or annual volume rebate tier, checked against `pocket-price-waterfall` pocket margin.
2. **Single-Offer / Single-Module Price Lift While Holding Multi-Unit / Suite Bundle Flat:**
   - Widens the transparent economic advantage of buying the multi-unit pack, annual bundle, or multi-module SaaS suite without discounting the bundle price - lifting average contract value (ACV/AOV) and strengthening retention through deeper product adoption.
   - Check `unit-economics-and-ltv` to confirm single-unit margin covers fulfillment/onboarding cost and bundle margin stays above floor.

### Thin-Data Pricing Fallback Protocol (When Survey and Price-History Data Are Absent)
When a corporate team lacks BOTH survey willingness-to-pay data (`van-westendorp-price-sensitivity-meter`) AND historical price-change records (`price-elasticity-and-psychological-thresholds`):
1. Do NOT invent elasticity numbers or guess a threshold from intuition.
2. Run `economic-value-to-the-customer` using verifiable customer cost/time-saved operational records to establish an Economic Value floor and ceiling.
3. Issue a named **Bounded Evidence Request**: 5 to 10 past-behaviour commercial interviews (`the-mom-test`) with existing buyers/distributors plus a bounded pilot (e.g. new-account cohort or single region) with pre-set `rollback-plan` criteria.
4. Log the thin-data status explicitly in `decision-quality-review` (Information element) so the Owner chooses knowingly between a bounded pilot or delaying until data is gathered.

### Chain 8 Commitment & Rollback Handoff (Router v2 C8 Steps 5 to 12)
Feed verified single-vs-bundle economics strictly through Router v2 Chain 8 Steps 5 to 12, in this exact order: Step 5 `bowmans-strategy-clock` (position check) -> Step 6 `unit-economics-and-ltv` (economics check) -> Step 7 `proact-decision-making` -> `rapid-and-daci-decision-roles` (decision build) -> Step 8 `project-premortem`, plus `scenario-planning` when rival response is uncertain (risk gate) -> Step 9 `decision-quality-review` (decision quality) -> Step 10 `rollback-plan` (reversion plan ready BEFORE commitment) -> Step 11 **Owner Approval** -> `decision-journal-and-kill-criteria` (Commitment Record + review date) -> Step 12 `client-bad-news-communication` (for existing-customer/distributor notice) -> Step 13 C5 or C6 to communicate, then Chain 11 (`corporate-small-sample-measurement` or `report-campaign-results`) at the review date.

## Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary card generated from the completed F3 fields as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual summary card (PNG) matching the Markdown output.
- Apply [theme rules](../../../templates/theme.md). Show why. Roles: `bg`, `ink` (text and rules), `accent` (at most one region for the core verdict or bottleneck), `rule` (frames/rules, never text), `soft_fill`, `secondary_label`, `accent_tint` (fill only, never text).
- Legibility check (applies only when an optional PNG is rendered): inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable `font` for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and, when an optional PNG is rendered, confirm that it passes the legibility check above.
