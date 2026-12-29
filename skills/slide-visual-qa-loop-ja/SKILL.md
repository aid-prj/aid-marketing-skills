---
name: slide-visual-qa-loop-ja
version: "1.1.0"
description: "Mandatory three-layer visual QA loop and Japanese business slide rhythm gate (.pptx and HTML decks). Combines Content & Japanese Page-Strength Rhythm QA (one-sentence promise, core contrast, Strong/Medium/Quiet pacing, one hero element, anti-small-gray-text rules), File & Japanese Font-Substitution QA, and Rendered-Image Visual Defect Inspection until zero critical defects and >= 27/30. Complementary to readable-slide-design-check. Use before delivering Japanese business slides."
---

# Slide Visual QA Loop and Japanese Page Rhythm

## Objective and Test (STAC)

- **Specific:** Execute the mandatory three-layer visual QA loop (Content & Japanese Page-Strength Rhythm QA, File/Typography/Japanese Font-Substitution QA, and Rendered-Image Visual Defect Loop) on Japanese business slide decks until zero critical visual defects remain and the deck clears >= 27/30.
- **Testable:** Output passes when (1) all seven F3 Slide Visual QA Loop Record fields are populated, (2) every slide is inspected as a rendered image (labeled `[RENDER]`), never passed from source XML/HTML alone, (3) Strong/Medium/Quiet rhythm, one-hero-element, and anti-small-gray-text checks pass with zero critical defects and >= 27/30, and (4) unrendered decks or missing slide images trigger `[MISSING]` / `HOLD`.
- **Achievable:** Model-agnostic, tool-agnostic pre-delivery visual QA loop for .pptx, PDF, and HTML decks.
- **Consistent:** Preserves every existing F1-F12 rule, 30-point bar (>= 27/30), and handoff to `diagram-clarity-and-taste-gate-ja` verbatim.

## Primary Frameworks

1. **Data-Ink Ratio & Visual Honesty** - Edward R. Tufte, *The Visual Display of Quantitative Information* (2nd ed.), Graphics Press, 2001. *Governs:* one-hero-element discipline and eliminating chartjunk and decorative clutter.
2. **Grid Discipline & Typographic Hierarchy** - Massimo Vignelli, *The Vignelli Canon*, Lars Müller Publishers, 2010. *Governs:* alignment, whitespace rhythm (Strong/Medium/Quiet pacing), and typographic contrast.
3. **WCAG 2.1 Contrast & Legibility** - W3C, *Web Content Accessibility Guidelines (WCAG) 2.1*, World Wide Web Consortium, 2018. *Governs:* anti-small-gray-text contrast rules and rendered-image legibility verification.
4. **Verification Checklists** - Atul Gawande, *The Checklist Manifesto: How to Get Things Right*, Metropolitan Books, 2009. *Governs:* the 14 user-visible defect checks and re-inspection loop until zero critical defects remain.
5. **When Not to Use:** Never declare visual QA passed from source code, XML, or Markdown alone; render every slide to an image first.

## F1 Header block
Skill: Slide Visual QA Loop and Japanese Page Rhythm | Canonical slug: slide-visual-qa-loop-ja | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.1.0 (2026-12-29) | Scope: mandatory pre-delivery quality assurance loop for Japanese business slide decks (.pptx, PDF-exported decks, and HTML slide decks).
Scope statement: this skill produces only the seven-field Slide Visual QA Loop Record specified at F3. It enforces a three-layer inspection: (1) Content & Japanese Page-Strength Rhythm QA, (2) File, Typography & Japanese Font-Substitution QA, and (3) Rendered-Image Visual Defect Loop: and requires fixing and re-inspecting rendered slide images until zero critical visual defects remain and the deck clears this skill's 30-point bar (>= 27/30). It complements `readable-slide-design-check` and `corporate-slide-deck-architecture-and-design`. For any diagram, architecture map, or data chart placed on a slide, also run the clarity, honesty, and visual taste checks of `diagram-clarity-and-taste-gate-ja` on that graphic. It is strictly model-agnostic and tool-agnostic: it never names, ranks, or recommends specific AI models or vendor presentation tools, and works with any deck builder capable of exporting slide images for visual inspection.

## F2 Source pin and evidence discipline
- Basis: [ORIGINAL] Japanese executive slide craft standard of this skill library (2026-12-28), paired with `readable-slide-design-check` (`skills/readable-slide-design-check/SKILL.md`) and `one-page-memo` Text-First Slide Gate (`skills/one-page-memo/SKILL.md`).
- External craft principles adapted (strictly QA methodology and Japanese slide design rules, zero vendor coupling; see References and Adaptation Notes below): three-layer Content / File / Rendered-Image Visual QA loop and 14 user-visible defect checks including font-substitution warning (open-source Apache-2.0 `pptx` presentation QA reference), and Japanese business slide rhythm, typography, contrast, one-hero-element, and anti-small-gray-text rules (`yoshitakagiii/natural-slides`, MIT).
- Evidence labels: [DECK] observed slide number (`S##`) from the deck text/file; [RENDER] observed defect on the rendered slide image (`S##.png`); [MISSING] unrendered slide or absent brand/source data.
- Never declare visual QA passed from source code or XML/HTML inspection alone. Every slide must be rendered to an image and inspected with fresh eyes.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Deck Scope, Brand Lock, and One-Sentence Promise (adapted from `natural-slides`):
- Deck format (.pptx / HTML / PDF), total slide count, and target audience.
- Brand & palette lock confirmed. Objective: a palette that isn't the brand's own produces visuals the brand can't use. Read the brand palette only from the `Brand Voice & House Style` slot. If that slot omits a palette, return `HOLD: Brand Palette Missing`, stop the palette check, and do not substitute any other palette until the slot is filled.
- One-sentence deck promise (`誰に、何を約束する資料か`) and single governing contrast (`資料全体を貫く対比`, for example: 現状 vs. 導入後, 施策先行 vs. 顧客起点).
- Render status confirmation: confirm whether every slide (`S01` to `S##`) has been exported to a full-resolution image for Layer 3 visual inspection. If images are not yet rendered, mark `RENDER_PENDING` and block `SHIP`.

Field 2. Layer 1: Content & Japanese Page-Strength Rhythm Audit (adapted from `natural-slides` and `pptx`):
1. **Placeholder & Copy Hygiene:** zero lorem ipsum, zero leftover template text, zero unresolved `[TBD]` / `【要確認】` on a final deck, and zero em dashes (U+2014) or horizontal bars (U+2015).
2. **Page-Strength Rhythm Map (`強 / 中 / 静`):** label every slide:
   - `強` (climax / decisive assertion / giant single metric / single-sentence pivot): 2 to 3 slides per 10 slides, and NEVER two `強` slides in a row.
   - `中` (main argument with diagram or chart as the single hero element): majority of the deck; diagrams/visuals on at least 50% of body slides.
   - `静` (TOC, section dividers, comparison/pricing tables, appendix): table or numbered list as hero, zero marker highlights or decorative pills.
3. **One Hero Element & Metric Hierarchy:** verify one hero element per slide (diagram, chart, or single big number). For big numbers, keep clear scale hierarchy (primary hero metric large vs. comparison baseline ~35-45% smaller beside/below); never line up two equal-sized giant numbers on one slide.
4. **Anti-Small-Gray-Text Rule:** eliminate `太字の見出し＋灰色の2行の説明` card patterns; put only one concise assertion or headline per box/step, or write explanation in body ink at full body size (1 line). Remove tiny decorative eyebrow labels (`STEP 1`, `01 認知`, decorative English translations above Japanese headings). Move caveats/disclaimers (`※あくまで一例です`) to speaker notes. Reserve small muted text strictly for sources (max 1 line per slide), table notes, and page numbers.

Field 3. Layer 2: File, Typography, and Japanese Font-Substitution Audit (adapted from `pptx` and `natural-slides`):
1. **File/Schema Integrity:** confirm clean open/export without repair warnings, orphaned media, or broken layouts.
2. **Japanese Font Stack & Substitution Risk:** verify explicit Japanese font pairing (e.g., clean Latin/digit sans + `Noto Sans JP` or approved corporate Japanese sans) and check for silent font substitution during preview rendering. Because substituted Japanese fonts often render wider, require ~10% horizontal slack inside text boxes rather than tight-fitting to an approximate preview.
3. **Size, Weight & Contrast Discipline:**
   - Readable sizing on a 16:9 canvas (titles prominent, lead lines 1 to 2 lines carrying the slide's takeaway, body text >= 28px-equivalent, sources/captions >= 24px-equivalent, zero sub-24px text).
   - Weight hierarchy: bold (700) for headings/emphasis, medium (500) for body; zero thin (<= 400) weights that wash out on projectors or screens.
   - Contrast >= 4.5:1 for body text and >= 3:1 for large headings/metrics; avoid white text on bright accents unless contrast passes.
   - Visual restraint: zero gradient backgrounds, drop shadows, outer glows, or decorative emoji.

Field 4. Layer 3: Rendered-Image Visual Defect Scan (Mandatory Fresh-Eyes Loop, adapted from `pptx`):
Inspect EVERY rendered slide image (`S01` through `S##`) and log every defect by slide number (`S##`) across all 14 user-visible defect classes:
1. Text overflow or clipping at any box or slide edge (CHECK FIRST: highest priority)
2. Overlapping elements (text crossing shapes, lines crossing words, stacked layers)
3. Source citations or footers colliding with body content above
4. Cramped spacing (< 0.3 inch / ~22px equivalent between adjacent elements or cards)
5. Insufficient outer slide margins (< 0.5 inch / ~36px equivalent from slide edges)
6. Uneven whitespace (large dead void in one quadrant, cramped cluster in another)
7. Misaligned columns, cards, or baselines
8. Low-contrast text or icons (e.g., muted gray on off-white, dark icons on dark fills)
9. Template decoration drift after text wrap (e.g., single-line title underline colliding with a wrapped 2-line title)
10. Narrow text boxes causing jagged excessive wrapping in Japanese
11. Cross-slide inconsistency (titles jumping vertically, inconsistent chart label styles across same-type slides)
12. Broken words or number-unit splits across lines (e.g., `26` on line 1 and `億円` or `%` on line 2, or mid-word Latin splits)
13. Leftover placeholder text, broken glyphs (`□` tofu), or unintended font fallback
14. Visual clutter violating the one-hero-element or anti-small-gray-text rule

Field 5. Fix -> Re-Render -> Re-Inspect Loop Log:
Record each QA iteration (`Pass 1`, `Pass 2`, ...): defects found -> exact structural/layout/copy fix applied -> re-rendered slide images verified -> remaining critical defect count. A deck CANNOT advance while any Critical defect (Classes 1, 2, 3, 8, 12, 13) remains open.
Hard rule: whenever this QA loop fails or a reviewer gives substantive feedback, apply the delete and rebuild rule (the delete-and-rebuild-rule skill) instead of patching the render, and log the regenerated slides and their provenance here.

Field 6. 30-Point Slide Visual QA Rubric (6 dimensions x 5 points; passing bar >= 27/30, no dimension < 4/5, at least three at 5/5):
1. Promise, Contrast & Page-Strength Rhythm (1-5)
2. One-Hero Clarity & Anti-Small-Gray-Text Restraint (1-5)
3. Japanese Typography, Font Safety & Contrast (1-5)
4. Rendered-Image Visual Cleanliness (Zero Overflow/Overlap/Unit-Splits) (1-5)
5. Cross-Slide Consistency & Margin/Alignment Discipline (1-5)
6. Executive Usability ("Could a Japanese corporate marketer present this deck in a real meeting today without apologizing for the slides?") (1-5)

Field 7. Release Verdict and Handoff:
- Verdict: `PASS - READY TO PRESENT` (all slides rendered & visually inspected, 0 critical defects, >= 27/30), `REWORK - RE-RENDER REQUIRED` (defects logged in Field 4/5 must be fixed and re-inspected), or `BLOCKED - IMAGES NOT RENDERED` (cannot certify visual QA from code/text alone).
- One sentence stating what this pass did not do (it did not verify external business data sources, did not rewrite the upstream persuasion strategy from `one-page-memo`, and did not distribute the deck).

Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：「slide-visual-qa-loop-ja Slide Visual QA Loop and Japanese Page Rhythm」v1.0.0、2026-12-28。このスキルライブラリ独自の手法であり、外部の著者の理論ではない。
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SV1. Does Field 1 lock deck format, brand/palette, one-sentence promise, governing contrast, and full-deck image render status?
- SV1b. Palette QC: is the palette taken only from the `Brand Voice & House Style` slot, with `HOLD: Brand Palette Missing` returned and the palette check stopped whenever that slot omits a palette, and with no substitute palette used?
- SV2. Does Field 2 map `強 / 中 / 静` page rhythm across every slide, check the never-two-consecutive-`強` rule, and audit the one-hero and anti-small-gray-text rules?
- SV3. Does Field 3 explicitly verify Japanese font stack, font-substitution slack (~10%), minimum sizes, weights, and contrast?
- SV4. Does Field 4 inspect rendered images against all 14 defect classes, checking overflow/clipping first and number-unit splits explicitly?
- SV5. Does Field 5 log every fix -> re-render -> re-inspect pass until 0 critical defects remain?
- SV6. Does Field 6 score all 6 dimensions on the 30-point rubric (>= 27/30, no dimension < 4/5, at least three at 5/5)?
- SV7. Does Field 7 block `PASS` whenever rendered images were not inspected, and end with the exact credit line?

## F5 Exclusions
Building slide decks before locking the one-page text persuasion flow (enforce `one-page-memo` Text-First Slide Gate first); certifying visual QA solely from PPTX XML, Markdown, or HTML code without inspecting rendered slide images; verifying external business claims (use `fact-checking-ja`); installing or coupling to vendor-specific slide SaaS plugins; sending or presenting the deck on the user's behalf.

## F6 No additions rule
Only the F3 output in F8 layers. No generic design theory essays or unsolicited rewrites of unrelated decks.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Slide-QA-specific: D9 binds on F5; D10 and D11 on the seven fields; D17 on claiming visual pass without rendered-image proof; D19 on every slide number and defect location.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: QA verdict + score, critical visual defects fixed or remaining, today's decision, at most 2 numbers), layer 2 (Fields 1 to 7 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before handoff; record with build; a failed gate never advances to release.

## F10 Test hooks
- T1: Inspect a 10-slide Japanese deck with three consecutive `強` slides, `26` / `億円` split across lines, and 18px gray card descriptions -> confirm Field 2 flags rhythm + small-gray-text, Field 4 catches the unit split, and Field 7 returns `REWORK - RE-RENDER REQUIRED` until re-rendered clean.
- T2: Inspect a deck where only PPTX text was supplied with zero rendered PNGs -> confirm Field 1 marks `RENDER_PENDING` and Field 7 issues `BLOCKED - IMAGES NOT RENDERED`.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Current version v1.0.6 (2026-12-29; removed the hardcoded palette fallback and returns `HOLD: Brand Palette Missing` when the `Brand Voice & House Style` slot omits a palette). Previous version v1.0.5 (2026-12-29; replaced brand-specific names with generic wording). Previous version v1.0.4 (2026-12-29; routed QA failures to the delete and rebuild rule). Previous version v1.0.3 (2026-12-29; added cross-reference to `diagram-clarity-and-taste-gate-ja` for diagrams and charts on slides, and removed an internal skill reference from Skills Executed for the public repo boundary). Previous version v1.0.1 (2026-12-28; removed external AI vendor repository name from Apache-2.0 `pptx` QA attribution for strict model/vendor agnosticism, `C16-V1-001`). Initial release v1.0.0 (2026-12-28).

## Procedure
1. Lock deck scope, brand/palette, one-sentence promise, governing contrast, and image render status (Field 1).
2. Run Layer 1 Content & Japanese Page-Strength Rhythm QA (`強 / 中 / 静`, one-hero, anti-small-gray-text, zero placeholders) (Field 2).
3. Run Layer 2 File, Typography & Japanese Font-Substitution QA (font stack, ~10% slack, min sizes, weights, contrast) (Field 3).
4. Render every slide to an image and run Layer 3 Fresh-Eyes Visual Defect Scan across all 14 defect classes (Field 4).
5. On any failure, follow the delete and rebuild rule named in Field 5, then re-render and re-inspect until 0 critical defects remain (Field 5).
6. Score the 30-point Slide Visual QA Rubric (Field 6).
7. Issue the release verdict and handoff (Field 7) and run the F4 self-check.

## Changelog

### v1.1.0 (2026-12-29)
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Tufte 2001; Vignelli 2010; W3C WCAG 2.1 2018; Gawande 2009), and `evals/slide-visual-qa-loop-ja/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules, 3-layer QA loop, and >= 27/30 bar verbatim. Retired rules: none.

- v1.0.6 (2026-12-29): Removed the hardcoded palette fallback. Objective: a palette that isn't the brand's own produces visuals the brand can't use. When the `Brand Voice & House Style` slot omits a palette, the skill returns `HOLD: Brand Palette Missing` and stops the palette check until the slot is filled.
- v1.0.5 (2026-12-29): Replaced brand-specific names in the header, body, and credit line with generic wording.
- v1.0.4 (2026-12-29): Added a hard rule routing QA failures to the delete and rebuild rule instead of patching the render.

## References and Adaptation Notes
- Open-source `pptx` presentation QA reference (Apache-2.0): adapted the mandatory three-layer QA structure (Content QA, File/Schema QA, Rendered-Image Visual QA), the 14 user-visible defect checks (overflow first, margins/gaps, cross-slide consistency, number-unit splits), and the preview font-substitution warning into a tool-agnostic Japanese QA loop.
- `yoshitakagiii/natural-slides` (MIT): adapted the Japanese business slide craft rules (brand lock, one-sentence promise, single governing contrast, `強 / 中 / 静` page-strength rhythm, Noto Sans JP + Latin pairing, weight/size/contrast floors, one hero element, anti-small-gray-text rule, and rendered-image final checklist).

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
