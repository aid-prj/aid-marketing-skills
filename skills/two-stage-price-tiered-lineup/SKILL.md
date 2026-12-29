---
name: two-stage-price-tiered-lineup
version: "0.2.0"
legacy_id: two-stage-price-tiered-lineup
description: "Design a two-stage or tiered corporate pricing lineup (Entry/Core Offer + High-Ticket Flagship Anchor) grounded in Thomas Nagle Good-Better-Best Price Architecture/Price Fences and Kahneman & Tversky Reference Dependence. Wired to owner approval and kill criteria. Use when structuring tiered packages or flagship anchors. Do not use for single-item vs bundle math (use single-item-and-bundle-pricing) or CAC/ROAS modeling (use unit-economics-cac-roas-backwards)."
---

# Two-Stage and Tiered Price Lineup Architecture

## 1. Objective and Test (STAC)

- **Specific Objective:** Structure a tiered pricing lineup (Entry/Core Offer + Flagship/Enterprise Anchor) with enforceable price fences so self-selecting buyer segments pay in proportion to value received without cannibalizing the flagship tier.
- **Testable Pass/Fail Gate:**
  1. Each tier specifies a distinct target buyer segment, concrete deliverable scope, variable cost, contribution margin (> 0), and an **enforceable price fence** (why a high-willingness-to-pay enterprise buyer cannot simply buy the entry tier).
  2. Flagship anchor price is strictly higher than Core/Entry price and reflects measurable incremental value (Nagle EVC), not arbitrary padding.
  3. Reference-price framing (Kahneman & Tversky) makes the Core offer clearly justifiable without deceptive fake "strikethrough" prices.
  4. **Refusal condition:** Refuse to finalize a tiered lineup if price fences are absent (guaranteed cannibalization), if any tier has margin <= 0, or if tier scopes overlap ambiguously; require explicit owner approval before publishing prices.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Good-Better-Best Architecture and Price Fence Design**
   - **Primary Source:** Thomas T. Nagle and Georg Muller, *The Strategy and Tactics of Pricing: A Guide to Growing More Profitably* (6th ed., Routledge, 2018).
   - **Application:** Tiering works only when explicit **price fences** (buyer-identification, usage-volume, SLA/speed, or scope-complexity fences) separate segments with different willingness to pay so high-value buyers do not downgrade.
2. **Reference Dependence and Anchoring**
   - **Primary Source:** Daniel Kahneman and Amos Tversky, "Prospect Theory: An Analysis of Decision under Risk," *Econometrica*, Vol. 47, No. 2 (1979), pp. 263 to 291; Daniel Kahneman, *Thinking, Fast and Slow* (2011).
   - **Application:** Buyers evaluate prices relative to an anchor, not in isolation. A legitimate, well-scoped Flagship tier establishes a high-value reference point that clarifies the value of the Core offer.
3. **When Not to Use:** Do not use for single-SKU bundle discounts (`single-item-and-bundle-pricing`) or raw survey price discovery (`van-westendorp-price-sensitivity`).

## 3. Input and Output Contract

### Required Inputs
- **Core offer & flagship scope**, target buyer segments, and estimated delivery/variable costs per tier.
- **Competitive reference alternatives** (what buyers currently pay instead).
- **Missing-Input Rule:** If delivery costs or buyer segments are missing, stop and request them or mark economics `[Provisional]`. Never invent competitor prices.

### Required Output Contract
1. **Tier Comparison Matrix:** Entry/Core vs Flagship Anchor (Target Segment, Scope, Price, Variable Cost, Contribution Margin %, Price Fence).
2. **Cannibalization & Fence Audit:** Explicit proof of why high-budget buyers will not downgrade to Entry.
3. **Mechanical Verification:** Result of `skills/unit-economics-cac-roas-backwards/scripts/check_pricing_and_economics.py --mode tiered`.
4. **Governance Block:** Owner sign-off requirement + rollback/kill criteria trigger.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Segment by Willingness to Pay:** Separate price-sensitive entry buyers from outcome/speed-sensitive flagship buyers.
2. **Design Enforceable Price Fences (Nagle):** Lock concrete boundaries (seats, SLA, custom audit, executive support).
3. **Set Honest Anchor & Margin Check:** Verify positive contribution margin on every tier and run mechanical validation.
4. **Wire Governance:** Attach owner approval and kill-criteria review window.

## 5. Quality Checks and Refusal Conditions

- **Missing-Fence Gate:** Hard fail if no concrete price fence separates Entry and Flagship tiers.
- **Deceptive-Anchor Gate:** Hard fail if the Flagship tier is a fake decoy with no real deliverable value.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Nagle & Muller (2018) and Kahneman & Tversky (1979). Added mechanical tier/fence checker and `evals/two-stage-price-tiered-lineup/cases.yaml`.
