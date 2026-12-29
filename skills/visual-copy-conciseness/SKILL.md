---
name: visual-copy-conciseness
version: "1.1.0"
description: "Tighten visual copy for slides, diagrams, charts, carousel cards, and framework sheets so every element is scannable on desktop and phone width, grounded in Tufte Data-Ink Ratio, Sweller Cognitive Load Theory, and Nielsen Norman Group concise web writing. Holds if required inputs are missing. Use before rendering any visual asset. Do not use for long-form prose articles (use line-editing-ja or structural-editing)."
---

# Visual Copy Conciseness

## 1. Objective and Test (STAC)

- **Specific Objective:** Cut redundant, dense, or repetitive copy inside visual zones (headlines, boxes, callouts, axes, footers) so a busy reader grasps the visual's single point in 3 seconds on both desktop and phone width (390px) without losing factual precision.
- **Testable Pass/Fail Gate:**
  1. Zero sentences repeated across headline, subhead, and body boxes (each zone does one distinct job).
  2. Every zone stays within phone-readable character budgets (slide/card headline <= 18 JP chars or <= 8 EN words; box body <= 45 JP chars or <= 20 EN words; zero walls of prose).
  3. Every concrete number, mechanism, or causal distinction required by the visual's objective is preserved (never dumb down by deleting proof).
  4. **Refusal condition:** Hold and refuse to edit if the visual copy by zone, visual type, or deliverable objective/CTA is missing; refuse to approve copy that duplicates the headline in the subhead or fails phone-width legibility.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Data-Ink Ratio (Text as Visual Ink)**
   - **Primary Source:** Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed., Graphics Press, 2001).
   - **Application:** Every word on a graphic spends visual ink. Delete filler framing ("Here we can see that...", "以下の図が示すように") so only meaning-bearing labels remain.
2. **Cognitive Load Theory (Redundancy Effect)**
   - **Primary Source:** John Sweller, "Cognitive Load During Problem Solving: Effects on Learning," *Cognitive Science*, Vol. 12, No. 2 (1988), pp. 257 to 285.
   - **Application:** Sweller's redundancy effect shows that repeating the same information in two places degrades comprehension. Headline states the takeaway; visual zones show the mechanism/proof; footer cites the source.
3. **Concise and Scannable Writing (50% Word-Count Reduction)**
   - **Primary Source:** Jakob Nielsen, "How Users Read on the Web" (Nielsen Norman Group, 1997) and *Designing Web Usability* (New Riders, 1999).
   - **Application:** Cutting word count by 50% while keeping concrete facts increases measured usability and recall on small screens.
4. **When Not to Use:** Do not use for long-form articles, legal disclosures, or narrative essays (use `line-editing-ja` or `structural-editing`).

## 3. Input and Output Contract

### Required Inputs (Gated by Readiness)
1. **Visual Under Review (required):** Drafted copy split by zone (headline, subhead, boxes, labels, footer), visual type, and display surfaces (desktop + phone width).
2. **Deliverable Objective / Target CTA (required):** The reader perception change or action the visual must cause.
- **Missing-Input Rule:** If either required input is missing, **HOLD** and ask for the missing item. Never guess the visual's objective or invent labels.

### Required Output Contract
1. **Zone-by-Zone Conciseness Table:** Zone, Before copy (char/word count), After copy (char/word count), Compression %, and Principle Applied (Tufte / Sweller Redundancy / NN/g).
2. **Phone-Width Readability Check (390px):** Explicit PASS/FAIL on line wrap, font-size feasibility, and zero repetition across zones.
3. **Preserved Proof Check:** Confirmation that zero required facts, numbers, or qualifiers were dropped.
4. **Required Reading:** Follow `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Gate Inputs:** Confirm both zone-split copy and deliverable objective exist; if missing, emit `HOLD`.
2. **Eliminate Redundancy (Sweller):** Delete any subhead or box line that repeats the headline's claim.
3. **Cut Filler Ink (Tufte & NN/g):** Strip throat-clearing, nominalizations, and decorative adjectives until each zone hits its phone-readable budget.
4. **Verify Mechanical Budgets:** Run `skills/readable-slide-design-check/scripts/check_slide_packet.py` to confirm zone budgets and zero headline/subhead duplication.

## 5. Quality Checks and Refusal Conditions

- **Missing-Input Gate:** Hard HOLD if objective or zone-split copy is absent.
- **Proof-Preservation Gate:** Hard fail if cutting words removed the key number or condition that proves the claim.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 13/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Tufte (2001), Sweller (1988), and Nielsen Norman Group (1997/1999). Added mechanical budget checker integration and `evals/visual-copy-conciseness/cases.yaml`.
