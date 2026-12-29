---
name: readable-slide-design-check
legacy_id: SK-EX-READABLE-SLIDES
version: "1.1.0"
description: "Audit finished corporate marketing slides and return PASS, FIX, or HOLD grounded in Tufte Data-Ink Ratio, Sweller Cognitive Load Theory, and WCAG 2.1 contrast/legibility standards. Checks storyline, proof, standalone clarity, layout density, grouping, and Japanese text overflow. Use when reviewing a finished slide deck. Do not use for initial deck planning (use corporate-slide-deck-architecture-and-design)."
---

# Readable Slide Design Check (PASS / FIX / HOLD Acceptance Gate)

## 1. Objective and Test (STAC)

- **Specific Objective:** Catch readability, cognitive-overload, contrast, and proof defects in finished 16:9 corporate slides before delivery, returning an evidence-backed `PASS`, `FIX`, or `HOLD` verdict.
- **Testable Pass/Fail Gate:**
  1. Verdict is strictly one of `PASS` (zero critical defects, every slide passes legibility and logic), `FIX` (concrete slide-by-slide rewrite instructions), or `HOLD` (uninspectable input or missing required evidence).
  2. Every slide is checked against 4 anchored dimensions: Storyline/Action Title, Proof/Standalone Clarity, Cognitive Load/Density (Sweller), and Visual Legibility/Contrast (Tufte + WCAG 2.1 AA >= 4.5:1 normal text, >= 3.0:1 large text, body font >= 14pt projected / >= 10.5pt read-ahead).
  3. Every finding cites the exact slide number, observed defect, and concrete fix.
  4. **Refusal condition:** Return `HOLD` (never `PASS`) if the slides cannot be inspected, if Japanese text clips/overflows boxes, or if body contrast fails WCAG 2.1 AA.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Data-Ink Ratio and Chartjunk Elimination**
   - **Primary Source:** Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed., Graphics Press, 2001).
   - **Application:** Flag non-data ink (heavy boxes, redundant legends, decorative icons, 3D charts) that competes with the slide's single evidence point.
2. **Cognitive Load Theory (Extraneous Load Reduction)**
   - **Primary Source:** John Sweller, "Cognitive Load During Problem Solving: Effects on Learning," *Cognitive Science*, Vol. 12, No. 2 (1988), pp. 257 to 285.
   - **Application:** Split attention (forcing the reader to jump between detached legends and data) and walls of text overload working memory. Limit each slide to one core message, clear proximity grouping, and generous whitespace.
3. **WCAG 2.1 Contrast and Legibility**
   - **Primary Source:** W3C, *Web Content Accessibility Guidelines (WCAG) 2.1*, Success Criterion 1.4.3 Contrast (Minimum) (2018).
   - **Application:** Require >= 4.5:1 luminance contrast for body text and >= 3.0:1 for large headings/UI graphics; reject light-gray micro-text on white backgrounds.
4. **When Not to Use:** Do not use before a deck exists (use `corporate-slide-deck-architecture-and-design`) or as a substitute for rendered-image pixel inspection (pair with `slide-visual-qa-loop-ja`).

## 3. Input and Output Contract

### Required Inputs
- **Finished slide deck or inspectable slide packet** (rendered PNGs/PDF, PowerPoint text/layout dump, or structured slide JSON/Markdown).
- **Reading Mode** (Projected/Live vs Read-Ahead/Approval; if omitted, enter Provisional Audit Mode and state the inferred mode explicitly).
- **Missing-Input Rule:** If slides are unreadable or absent, return `HOLD` immediately. Never guess visual quality without inspecting the slides.

### Required Output Contract
1. **Verdict Header:** `PASS`, `FIX`, or `HOLD` + Reading Mode (confirmed or provisional) + Credit line.
2. **Mechanical Check Output:** Result of `scripts/check_slide_packet.py` (font floor, contrast ratio, word/char density, action-title check, overflow flag).
3. **Slide-by-Slide Defect Table:** Slide #, Severity (P0/P1/P2), Framework Violated (Tufte/Sweller/WCAG), Observed Evidence, Exact Fix.
4. **Supporting References:** See `references/rules.md`, `references/background.md`, and `references/HISTORY.md`.

## 4. Execution Steps

1. **Inspectability Check:** Confirm slides are readable. If not, stop and emit `HOLD`.
2. **Run Mechanical Screen:** Execute `python3 skills/readable-slide-design-check/scripts/check_slide_packet.py <deck.json>`.
3. **Audit Logic and Proof:** Verify action titles, standalone readability, and cited sources.
4. **Audit Cognitive Load and Legibility:** Check whitespace, grouping, Japanese line breaks/overflow, font floor, and WCAG 2.1 contrast.
5. **Emit Verdict:** Any P0 defect (overflow, < 4.5:1 body contrast, missing proof, topic-only titles) forces `FIX` or `HOLD`.

## 5. Quality Checks and Refusal Conditions

- **No Blind PASS:** Cannot return `PASS` with any unresolved P0 defect or uninspected slide.
- **Evidence Citation:** Every score/defect must cite the exact slide number and text/measurement.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, lacked primary citations, zero evals, and linked to real-output slide shortfalls). Grounded in Tufte (2001), Sweller (1988), and W3C WCAG 2.1 (2018). Added mechanical checker `scripts/check_slide_packet.py`, unit tests, and `evals/readable-slide-design-check/cases.yaml`.
