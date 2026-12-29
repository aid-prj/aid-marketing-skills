---
name: slide-quality-review-simulator-ja
version: "1.1.0"
description: "Model-agnostic Japanese executive presentation reviewer simulator grounded in Minto Pyramid Principle, Sweller Cognitive Load Theory, and Shankar & Husain anchored-evidence evals. Runs a 3-second executive scan, 6-dimension 30-point rubric (>= 27/30 pass floor, none < 4/5, >= three 5/5, Try/Approve primary test), red-flag triggers, and slide-by-slide rewrites. Use before delivering Japanese executive slides. Do not use without inspectable slide evidence."
---

# Slide Quality Review Simulator (日本語プレゼン資料 厳格レビュー・シミュレーター)

## 1. Objective and Test (STAC)

- **Specific Objective:** Simulate a strict Japanese corporate executive reviewer on any slide deck before delivery so only decks scoring >= 27/30 (target 30/30) with zero dimensions below 4/5, at least three 5/5 dimensions, and an executive "Approve / Try (試す)" decision ship.
- **Testable Pass/Fail Gate:**
  1. **Score Floor:** Total >= 27/30 across 6 anchored dimensions (5 points each), zero dimensions < 4/5, at least three dimensions at 5/5.
  2. **Primary Action Test:** Simulated executive verdict is `試す / 承認 (Approve)`, not `保留 (Hold)` or `却下 (Reject)`.
  3. **Anchored Evidence Rule (Shankar & Husain):** Every dimension score cites concrete slide numbers and quoted text/visual evidence from the deck.
  4. **Refusal condition:** Refuse to score if the deck cannot be inspected; fail immediately if any P0 red flag triggers (missing decision ask, ungrounded numbers, unreadable overflow, or wall-of-text > 180 JP chars per projected slide).

## 2. Field-Proven Frameworks (Primary Sources)

1. **The Pyramid Principle (3-Second Executive Scan)**
   - **Primary Source:** Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed., Financial Times Prentice Hall, 2009).
   - **Application:** Executives scan the cover, executive summary, and action titles in 3 seconds per slide. If the governing thought is buried at the bottom, the deck fails executive clarity.
2. **Cognitive Load Theory**
   - **Primary Source:** John Sweller, "Cognitive Load During Problem Solving: Effects on Learning," *Cognitive Science*, Vol. 12, No. 2 (1988), pp. 257 to 285.
   - **Application:** Penalize slides that force working-memory juggling (multiple competing takeaways, dense prose blocks, ungrouped bullets).
3. **Anchored-Evidence Eval Rubrics and Error Analysis**
   - **Primary Source:** Shreya Shankar and Hamel Husain, *Evals for AI Engineers: Systematically Measuring and Improving AI Applications* (O'Reilly Media, 2025).
   - **Application:** Prevent score inflation by locking objective-tied criteria before scoring, requiring observable evidence quotes per dimension, and logging failure modes for upstream skill repair rather than patching symptoms.
4. **When Not to Use:** Do not use when no inspectable deck or slide outline exists; never score from memory or verbal claims about a deck.

## 3. Input and Output Contract

### Required Inputs
- **Inspectable slide deck or slide outline** (rendered images, PDF text, PowerPoint export, or structured Markdown blueprint).
- **Target executive role and decision ask** (mark as inferred if obvious from the deck; hold if genuinely ambiguous).
- **Missing-Input Rule:** If the deck cannot be inspected, refuse to score and return `HOLD: Uninspectable Input`.

### Required Output Contract
1. **3-Second Executive Scan Verdict:** Pass/Fail + primary `試す / 承認` vs `保留` vs `却下` decision.
2. **6-Dimension 30-Point Scorecard (with Evidence Quotes):** D1 Decision Clarity, D2 Pyramid Logic, D3 Evidence & Honesty, D4 Cognitive Load & Scan Speed, D5 Visual Hierarchy & Japanese Typography, D6 Actionability (`試す`).
3. **Red-Flag Check:** Explicit list of P0 triggers (zero allowed for PASS).
4. **Slide-by-Slide Before-to-After Fixes:** Concrete rewrite instructions for any slide scoring < 4/5.
5. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Verify Inspectability:** Confirm every slide is readable before scoring.
2. **Run 3-Second Scan:** Read only the executive summary and action titles; log where comprehension stalls.
3. **Score 6 Dimensions with Quotes:** Assign 1 to 5 per dimension anchored to observable slide evidence; verify against hard floor (>= 27/30, none < 4/5, >= three 5/5).
4. **Output Verdict & Upstream Fix:** If FAIL, specify exact slide rewrites and which upstream planning/design skill needs repair.

## 5. Quality Checks and Refusal Conditions

- **Zero-Inflation Gate:** A score without quoted slide evidence is invalid.
- **Uninspectable Gate:** Never invent a score when slides are missing or unreadable.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 15/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Minto (2009), Sweller (1988), and Shankar & Husain (2025). Locked 6-dimension 30-point pass bar (>= 27/30, none < 4/5, >= three 5/5, `試す` primary test) and added `evals/slide-quality-review-simulator-ja/cases.yaml`.
