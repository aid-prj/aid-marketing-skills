---
name: porter-tradeoffs
version: "0.7.0"
description: "Diagnose whether a company's stated strategy is a real strategic position in Michael E. Porter's sense, only operational effectiveness, or straddling, and name the exact trade-offs missing. Grounded in Michael E. Porter's 'What Is Strategy?' (Harvard Business Review, 1996). Use when stress-testing whether a strategy is defensible or copyable by rivals. Do not use to design a brand-new strategy from scratch (use playing-to-win)."
---

# Porter Strategic Trade-Offs Diagnostic

## 1. Objective and Test (STAC)

- **Specific Objective:** Stress-test a stated business or marketing strategy to distinguish true strategic positioning (deliberate trade-offs and reinforcing activity fit) from copyable Operational Effectiveness (OE) or fatal straddling, returning an evidence-backed diagnosis and the #1 trade-off to fix first.
- **Testable Pass/Fail Gate:**
  1. Classifies the stated strategy cleanly into one of 3 Porter verdicts: `Real Strategy (Defensible Trade-Offs)`, `Operational Effectiveness Only (Copyable Best Practice)`, or `Straddling (Conflicting Activities)`.
  2. Lists concrete **"What We Deliberately Choose NOT to Do"** trade-offs (or flags their absence as a P0 strategic failure).
  3. Maps at least 3 internal activities and tests whether they reinforce each other (1st-, 2nd-, or 3rd-order fit) or cancel each other out.
  4. **Refusal condition:** Hold if no stated strategy or activity description is supplied; refuse to classify generic "we will use AI, be faster, and serve everyone" statements as a real strategy.

## 2. Field-Proven Frameworks (Primary Sources)

1. **What Is Strategy? (Operational Effectiveness vs Strategic Positioning, Trade-Offs, and Activity Fit)**
   - **Primary Source:** Michael E. Porter, "What Is Strategy?," *Harvard Business Review*, Vol. 74, No. 6 (November-December 1996), pp. 61 to 78.
   - **Application:**
     - **Operational Effectiveness (OE) is not strategy:** Performing similar activities better/faster than rivals (e.g., adopting the same AI tools) shifts the productivity frontier temporarily and leads to competitive convergence.
     - **Trade-offs are essential:** Without choosing what *not* to do (due to image inconsistency, incompatible activities, or coordination limits), rivals can easily copy the position.
     - **Straddling destroys value:** Trying to match a rival's features while keeping an incompatible legacy model degrades both.
     - **Fit locks out imitators:** First-order (simple consistency), second-order (reinforcing activities), and third-order (optimization of effort across the whole system).
2. **When Not to Use:** Do not use to invent a new strategy from a blank page (use `playing-to-win` or `workflow-strategy`).

## 3. Input and Output Contract

### Required Inputs
- **Stated strategy text** (strategy deck, memo, or leadership plan) and **key activities/channels/pricing**.
- **Primary competitor(s) or category norm** (mark as inferred if obvious; hold if missing).
- **Missing-Input Rule:** If no stated strategy is supplied, stop and request it.

### Required Output Contract
1. **Porter Verdict:** `Real Strategy` vs `Operational Effectiveness Only` vs `Straddling` with plain-language justification.
2. **Trade-Off Audit Table:** Stated Claim, Is it Copyable OE or Real Trade-Off?, Explicit "What We Will NOT Do" (Present or Missing).
3. **Activity-System Fit Map:** 3+ core activities evaluated for reinforcement vs contradiction (straddling).
4. **Priority Fix #1:** The single trade-off or straddling conflict leadership must resolve first.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Separate OE from Positioning:** Strip out every best-practice claim any rival can buy or copy ("use AI", "improve UX", "lower CAC").
2. **Test for Real Trade-Offs:** Check what customers, features, channels, or price points the strategy explicitly refuses.
3. **Test for Straddling & Fit:** Check whether core activities reinforce each other or pull in opposite directions.
4. **Deliver Verdict & Fix #1:** Name the diagnosis plainly and specify the single highest-leverage trade-off decision.

## 5. Quality Checks and Refusal Conditions

- **OE-Disguise Gate:** Hard fail if a best-practice list with zero exclusions is praised as a "Real Strategy."
- **Scope Gate:** Stay in diagnostic mode; do not fabricate a new business plan without being asked.

## 6. Changelog and Fix Record

- **v0.7.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, missing explicit primary citation to Porter HBR 1996 in SKILL.md, and zero evals). Grounded faithfully in Porter (HBR, Nov-Dec 1996). Added structured trade-off/fit diagnostic contract and `evals/porter-tradeoffs/cases.yaml`.
