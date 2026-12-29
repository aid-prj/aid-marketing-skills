---
name: slide-visual-qa-loop-ja
version: "1.1.0"
description: "Three-layer visual QA loop and Japanese business slide rhythm gate (.pptx, PDF, and HTML 16:9 decks) grounded in Tufte Visual Integrity, Vignelli Canon grid/typography, and Gawande Verification Checklists. Inspects page-strength rhythm, Japanese font substitution, and rendered-image pixel defects until zero critical defects and >= 27/30. Use before delivering rendered Japanese business slides. Do not use for text-only outlines (use corporate-slide-deck-architecture-and-design)."
---

# Slide Visual QA Loop and Japanese Page Rhythm

## 1. Objective and Test (STAC)

- **Specific Objective:** Eliminate visual defects, Japanese font-substitution breakage, and monotonous page pacing in rendered 16:9 Japanese business slides so every delivered slide passes rendered-image inspection with zero P0 visual defects and >= 27/30 visual craft quality.
- **Testable Pass/Fail Gate:**
  1. **Layer 1 (Content & Page-Strength Rhythm):** Every slide has one hero element, clear Strong/Medium/Quiet pacing across the deck, and zero small low-contrast gray prose.
  2. **Layer 2 (File & Japanese Font-Substitution QA):** Embedded/verified Japanese sans-serif fonts (e.g., Noto Sans JP, Hiragino, Yu Gothic), zero tofu/missing glyphs, zero accidental serif fallback, body >= 14pt projected (>= 10.5pt read-ahead).
  3. **Layer 3 (Rendered-Image Pixel Inspection):** Every slide rendered to PNG/PDF and visually inspected for text clipping, box overlap, margin crowding, and misaligned grids.
  4. **Refusal condition:** Refuse `PASS` if rendered images were not inspected, if any text overlaps/clips, or if any P0 defect remains open.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Visual Integrity and Data-Ink Discipline**
   - **Primary Source:** Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed., Graphics Press, 2001).
   - **Application:** Remove decorative clutter, align visual weight with analytical importance, and ensure charts/diagrams remain crisp at projection and mobile-preview scales.
2. **Grid Systems and Typographic Hierarchy**
   - **Primary Source:** Massimo Vignelli, *The Vignelli Canon* (Lars Muller Publishers, 2010).
   - **Application:** Discipline every 16:9 slide to a consistent underlying grid, generous outer margins, at most two typefaces, and clear size contrast between headline, subhead, and body.
3. **Verification Checklists for Defect Elimination**
   - **Primary Source:** Atul Gawande, *The Checklist Manifesto: How to Get Things Right* (Metropolitan Books, 2009).
   - **Application:** Use a short, mandatory "pause-point" three-layer checklist (Content Rhythm -> Font/File -> Rendered Pixels) before sign-off so routine rendering defects never slip past human or agent fatigue.
4. **When Not to Use:** Do not use for unrendered Markdown outlines (use `corporate-slide-deck-architecture-and-design`) or non-slide social graphics without a deck structure.

## 3. Input and Output Contract

### Required Inputs
- **Rendered slide images (PNG/JPEG) or PDF-exported slides** plus source file metadata (PowerPoint or HTML/CSS).
- **Target surface and aspect ratio** (16:9 default for slides; 4:5 1080x1350 for standalone diagrams).
- **Missing-Input Rule:** If rendered images are missing, stop and refuse Layer 3 sign-off (`HOLD: Rendered Images Required`).

### Required Output Contract (7-Field QA Loop Record)
1. **Inspection Scope & Aspect Ratio Check:** Slide count, format, confirmed 16:9 (or 4:5 diagram) dimensions.
2. **Layer 1 Rhythm Audit:** Strong/Medium/Quiet pacing map + hero element per slide.
3. **Layer 2 Font & Typography Check:** Font family verification, minimum pt size, WCAG 2.1 contrast pass/fail.
4. **Layer 3 Rendered-Pixel Defect Log:** Slide #, defect type (clipping/overlap/alignment/margin), severity (P0/P1/P2), exact fix.
5. **Mechanical Check Result:** Output from `skills/readable-slide-design-check/scripts/check_slide_packet.py`.
6. **Loop Verdict:** `PASS` (0 P0 defects and >= 27/30) or `FAIL -> Delete/Rebuild or Re-render`.
7. **Sign-off Evidence:** Exact filenames/paths of inspected renders.

## 4. Execution Steps

1. **Verify Renders Exist:** Confirm every slide has a rendered image; if not, emit `HOLD`.
2. **Audit Layer 1 (Rhythm):** Check that consecutive slides vary visual density (Strong/Medium/Quiet) and each slide has one unmistakable hero element.
3. **Audit Layer 2 (Fonts & Contrast):** Check Japanese glyph rendering, font sizes, and contrast against Vignelli hierarchy and WCAG 2.1 AA.
4. **Audit Layer 3 (Pixels):** Inspect each render for clipping, overlaps, and margin violations.
5. **Enforce Rebuild Loop:** If any P0 defect exists, fail the deck, fix the template/source, re-render, and re-inspect before PASS.

## 5. Quality Checks and Refusal Conditions

- **No Render, No PASS:** Never approve a PowerPoint or HTML deck from source code alone without inspecting rendered images.
- **Zero P0 Rule:** Any overlapping text, clipped Japanese characters, or missing glyphs blocks delivery.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 12/30 (missed Objective+Test gate, zero primary framework citations, zero evals, and linked to rendered-slide QA shortfalls). Grounded in Tufte (2001), Vignelli (2010), and Gawande (2009). Added explicit render-required refusal gate and `evals/slide-visual-qa-loop-ja/cases.yaml`.
