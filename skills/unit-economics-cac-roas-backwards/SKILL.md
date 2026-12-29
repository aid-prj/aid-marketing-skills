---
name: unit-economics-cac-roas-backwards
legacy_id: SK-EX-UNIT-ECONOMICS
version: "1.1.0"
description: "Work backwards from commercial value and gross margin to maximum allowable CAC, CPL/cost-per-SQL, payback period, and break-even/target ROAS grounded in Binet & Field short-term activation vs long-term brand ROI and Nagle contribution margin math. Use when setting allowable acquisition budgets or ROAS floors. Do not use for full multi-year cohort LTV curves (pair with unit-economics-and-ltv)."
---

# Unit Economics: CAC and ROAS Backwards

## 1. Objective and Test (STAC)

- **Specific Objective:** Calculate mathematically sound maximum allowable CAC, break-even ROAS, target ROAS, CPL/cost-per-SQL caps, and payback period from real gross margin and conversion rates so no paid campaign launches with negative unit economics.
- **Testable Pass/Fail Gate:**
  1. Every output derives from **gross margin** (not top-line revenue): `Break-Even ROAS = 1 / Gross Margin %`.
  2. Max allowable CAC respects both the target LTV:CAC floor (default >= 3:1 unless stated) and payback-period cap (default <= 12 months for SMB/mid-market).
  3. Explicitly separates **short-term activation ROAS** from **long-term brand-building investment** (Binet & Field) so brand budgets are not killed by last-click ROAS traps.
  4. **Refusal condition:** Refuse to compute a "safe" ad budget if gross margin <= 0% or >= 100%, if conversion rates are fabricated without labeling `[Provisional]`, or if target ROAS is set below break-even ROAS.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Contribution Margin and Break-Even Marketing Math**
   - **Primary Source:** Thomas T. Nagle and Georg Muller, *The Strategy and Tactics of Pricing* (6th ed., Routledge, 2018).
   - **Application:** Revenue-based ROAS hides money-losing campaigns. Working backwards from unit contribution margin (`Price - Variable COGS - Fulfillment/Payment Fees`) establishes the true break-even ROAS floor.
2. **Short-Term Activation vs Long-Term Brand Building**
   - **Primary Source:** Les Binet and Peter Field, *The Long and the Short of It: Balancing Short and Long-Term Marketing Strategies* (Institute of Practitioners in Advertising [IPA], 2013).
   - **Application:** Short-term activation campaigns convert existing in-market demand and are governed by immediate CAC/ROAS floors; long-term brand campaigns build future Mental Availability and should be measured on share of search, brand lift, and base-sales growth (typical 60/40 brand/activation balance in mature categories).
3. **When Not to Use:** Do not use as the sole evaluation gate for long-term brand awareness campaigns without pairing brand-health metrics, or for complex SaaS cohort retention modeling (`unit-economics-and-ltv`).

## 3. Input and Output Contract

### Required Inputs
- **Average Order Value (AOV) or Annual Contract Value (ACV)** and **Gross Margin %** (after COGS and variable fulfillment).
- **Funnel conversion rates** (lead-to-SQL, SQL-to-close) and **customer lifetime / retention** (or mark explicitly `[Provisional]`).
- **Target LTV:CAC ratio and payback-month cap.**
- **Missing-Input Rule:** If AOV/ACV or Gross Margin % is missing, stop and ask for both before recommending any ad spend.

### Required Output Contract
1. **Backwards Economics Table:** Gross Margin %, Break-Even ROAS, Target ROAS, Max Allowable CAC, Max Cost-per-SQL, Max CPL, and Payback Months.
2. **Binet & Field Budget Split Note:** Explicit boundary between activation budget (governed by this ROAS floor) and brand-building budget.
3. **Mechanical Verification:** Result of `scripts/check_pricing_and_economics.py --mode economics`.
4. **Sensitivity Table:** Impact on max CAC if close rate drops by 25%.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Validate Margin Inputs:** Confirm real gross margin (0 < GM < 1); stop if missing or non-positive.
2. **Compute Backwards Floors:** Calculate Break-Even ROAS (`1 / GM`), Max CAC (`LTV_gross_margin / target_ratio`), Payback Months, and Max CPL.
3. **Run Mechanical Validator:** Execute `python3 skills/unit-economics-cac-roas-backwards/scripts/check_pricing_and_economics.py --mode economics <econ.json>`.
4. **Add Binet & Field Guardrail:** State clearly that these ROAS caps apply to short-term activation, not long-term brand building.

## 5. Quality Checks and Refusal Conditions

- **Below-Breakeven Gate:** Hard fail if target ROAS < `1 / gross_margin`.
- **Zero-Margin Gate:** Hard fail if gross margin <= 0.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Binet & Field (IPA, 2013) and Nagle & Muller (2018). Added mechanical validator `scripts/check_pricing_and_economics.py`, unit tests, and `evals/unit-economics-cac-roas-backwards/cases.yaml`.
