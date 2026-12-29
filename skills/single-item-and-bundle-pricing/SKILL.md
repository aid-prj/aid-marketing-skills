---
name: single-item-and-bundle-pricing
version: "0.2.0"
legacy_id: single-item-and-bundle-pricing
description: "Design single-item vs bundle pricing and volume-threshold economics for B2B, SaaS, or B2C offers grounded in Thomas Nagle & Georg Muller Value-Based Pricing/Bundling and Hermann Simon pricing principles, with a thin-data fallback when price history is absent. Use when setting single-unit vs bundle prices. Do not use for multi-tier Good-Better-Best lineups (use two-stage-price-tiered-lineup) or willingness-to-pay surveys (use van-westendorp-price-sensitivity)."
---

# Single-Item and Bundle Pricing Architecture

## 1. Objective and Test (STAC)

- **Specific Objective:** Set single-item and bundle prices that protect per-unit contribution margin, create a clear economic reason for buyers to choose the bundle, and pass breakeven sales-change analysis before any price change goes live.
- **Testable Pass/Fail Gate:**
  1. Single-item and bundle contribution margins (Price - Variable Cost) are calculated explicitly and both are strictly positive.
  2. Bundle price offers genuine buyer savings vs the sum of standalone items while preserving or lifting total contribution profit per order.
  3. Breakeven sales-change volume (Nagle formula) is computed for any proposed single-item price increase.
  4. **Refusal condition:** Refuse to recommend a price change if variable cost or current unit price is missing (enter explicit Thin-Data Fallback Mode instead of guessing), or if bundle pricing yields negative contribution margin or exceeds standalone sum.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Value-Based Pricing, Breakeven Sales Change, and Bundling**
   - **Primary Source:** Thomas T. Nagle and Georg Muller, *The Strategy and Tactics of Pricing: A Guide to Growing More Profitably* (6th ed., Routledge, 2018).
   - **Application:** Never price by cost-plus guesswork. Compute Economic Value to Customer (EVC), verify breakeven volume tolerance (`% Breakeven Sales Change = -%PriceChange / (%CM + %PriceChange)`), and bundle complementary items with negatively correlated buyer valuations to capture surplus without eroding single-item margins.
2. **Price Psychology and Margin Discipline**
   - **Primary Source:** Hermann Simon, *Confessions of the Pricing Man: How Price Affects Everything* (Springer, 2015).
   - **Application:** Small percentage gains in realized price drive outsized profit impact compared to volume chasing; hold bundle value steady while nudging single-item anchors rather than running destructive across-the-board discounts.
3. **When Not to Use:** Do not use for multi-tier Good-Better-Best SaaS lineups (`two-stage-price-tiered-lineup`) or pocket-price discount leakage audits (`price-waterfall`).

## 3. Input and Output Contract

### Required Inputs
- **Standalone item prices and variable unit costs** (or explicit Thin-Data Fallback flag if cost/history is partial).
- **Proposed bundle composition** and target customer segment.
- **Missing-Input Rule:** If variable costs are missing, stop and ask for unit cost bounds or enter explicit Thin-Data Fallback Mode marking margin figures `[Provisional]`. Never invent costs.

### Required Output Contract
1. **Unit & Bundle Economics Table:** Single price, variable cost, contribution margin (amount and %), bundle sum vs bundle price, buyer savings %, and profit per order.
2. **Nagle Breakeven Sensitivity Check:** Max allowable volume drop before a single-item price rise loses profit.
3. **Mechanical Verification:** Result of `skills/unit-economics-cac-roas-backwards/scripts/check_pricing_and_economics.py --mode bundle`.
4. **Rollout & Kill Criteria:** Owner approval note and rollback trigger if order-mix or conversion drops below threshold.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Audit Baseline Costs:** Verify standalone prices and variable costs; trigger Thin-Data Fallback if incomplete.
2. **Design the Bundle Spread:** Set bundle price below standalone sum with clear buyer savings while lifting contribution dollars per order.
3. **Run Nagle Breakeven Math & Mechanical Check:** Confirm positive margin and tolerable volume sensitivity.
4. **Attach Rollback & Approval:** Require explicit owner sign-off before any live price change.

## 5. Quality Checks and Refusal Conditions

- **Negative-Margin Gate:** Hard fail if any item or bundle has contribution margin <= 0.
- **Bundle-Surcharge Gate:** Hard fail if bundle price >= sum of standalone items.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 12/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Nagle & Muller (2018) and Simon (2015). Added mechanical pricing validator integration and `evals/single-item-and-bundle-pricing/cases.yaml`.
