---
name: slide-visual-qa-loop-ja
version: "1.1.2"
description: "Mandatory three-layer visual QA loop and Japanese business slide rhythm gate (.pptx and HTML decks). Combines Content & Japanese Page-Strength Rhythm QA (one-sentence promise, core contrast, Strong/Medium/Quiet pacing, one hero element, anti-small-gray-text rules), File & Japanese Font-Substitution QA, and Rendered-Image Visual Defect Inspection until zero critical defects and >= 27/30. Complementary to readable-slide-design-check. Use before delivering Japanese business slides."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Slide Visual QA Loop and Japanese Page Rhythm

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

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

## Framework Operational Gates (Mandatory Before Release)

1. **Tufte One-Hero & Data-Ink Gate**: Inspect every rendered slide image (`[RENDER]`). PASS: exactly 1 hero visual/focal element per slide and 0 chartjunk/decorative clutter; FAIL: >= 2 competing hero elements or non-data clutter -> must re-render before PASS. Library operating threshold (not from Tufte): the exactly-1 hero and >= 2 competing-hero counts are library layout rules, not figures stated by Tufte.
2. **Vignelli Grid & Rhythm Gate**: Verify alignment, margins, and Strong/Medium/Quiet page-strength pacing across consecutive rendered slides. PASS: consistent grid margins (>= 5% safe margin), 0 overlapping elements, and no 3 consecutive identically dense slides; FAIL: misaligned grid, border overlap, or monotonous density -> re-render required. Library operating threshold (not from Vignelli): the >= 5% safe margin and 3-consecutive-slide pacing counts are library layout rules, not figures stated by Vignelli.
3. **W3C WCAG 2.1 AA Contrast Gate**: Verify rendered text legibility on every PNG. PASS: contrast ratio >= 4.5:1 for normal text (>= 3.0:1 for large text) and 0 small-gray-text footnotes (< 12pt and < 4.5:1); FAIL: any low-contrast gray text or font-substitution overflow -> critical defect. Library operating threshold (not from WCAG): the < 12pt footnote floor is a library legibility limit; WCAG 2.1 sets contrast ratios, not minimum font sizes.
4. **Gawande 14-Defect Verification Loop Gate**: Run all 14 user-visible defect checks on rendered PNGs. PASS: 0 critical defects remaining and score >= 27/30 on the re-rendered set; FAIL: >= 1 critical defect or score < 27/30 -> loop back and re-render. Library operating threshold (not from Gawande): the 14 defect checks come from this skill's own checklist and 27/30 is the library release floor, not figures stated by Gawande.

## F1 Header block
Skill: Slide Visual QA Loop and Japanese Page Rhythm | Canonical slug: slide-visual-qa-loop-ja | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.1.2 (2026-12-29) | Scope: mandatory pre-delivery quality assurance loop for Japanese business slide decks (.pptx, PDF-exported decks, and HTML slide decks).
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
- Confirm the run’s theme, including any `Brand Voice & House Style` requirements. Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.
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
2. **Japanese Font Stack & Substitution Risk:** verify explicit Japanese font pairing (justified run-specific Japanese and Latin/digit faces) and check for silent font substitution during preview rendering. Because substituted Japanese fonts often render wider, require ~10% horizontal slack inside text boxes rather than tight-fitting to an approximate preview.
3. **Size, Weight & Contrast Discipline:**
   - Readable sizing on a 16:9 canvas (titles prominent, lead lines 1 to 2 lines carrying the slide's takeaway, body text >= 28px-equivalent, sources/captions >= 24px-equivalent, zero sub-24px text).
   - Weight hierarchy: run-specific weights distinguishing headings/emphasis from body; zero thin (<= 400) weights that wash out on projectors or screens.
   - Contrast >= 4.5:1 for body text and >= 3:1 for large headings/metrics; avoid white text on bright accents unless contrast passes.
   - Visual restraint: reject gradient backgrounds, drop shadows, outer glows or decorative emoji without a stated brand purpose or where they impair legibility.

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
Take page-strength pacing from the length and purpose of this deck, and take colour, surface and decoration rules from the brand's written visual standard where it has one. The legibility, contrast, overflow and one-hero checks stay as written for every brand.

## Required reading (part of this skill)

- Read `references/rules.md` for F4 mandatory self-check, F5 exclusions, F6 no-additions rule, F7 deviation classes, F8 reader layers, F9 internal self-check gate, F10 test hooks, F11 no-leakage rule, and F12 custody.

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
- Operationalized Tufte One-Hero, Vignelli Grid/Rhythm, W3C WCAG 2.1 AA Contrast (>= 4.5:1), and Gawande 14-Defect Loop (0 critical, >= 27/30) gates; moved F4-F12 verbatim to references/rules.md to stay under 20KB.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Tufte 2001; Vignelli 2010; W3C WCAG 2.1 2018; Gawande 2009), and `evals/slide-visual-qa-loop-ja/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules, 3-layer QA loop, and >= 27/30 bar verbatim. Retired rules: none.

- v1.0.6 (2026-12-29): Removed the hardcoded palette fallback. Objective: a palette that isn't the brand's own produces visuals the brand can't use. When the `Brand Voice & House Style` slot omits a palette, the skill returns `HOLD: Brand Palette Missing` and stops the palette check until the slot is filled.
- v1.0.5 (2026-12-29): Replaced brand-specific names in the header, body, and credit line with generic wording.
- v1.0.4 (2026-12-29): Added a hard rule routing QA failures to the delete and rebuild rule instead of patching the render.

## References and Adaptation Notes
- Open-source `pptx` presentation QA reference (Apache-2.0): adapted the mandatory three-layer QA structure (Content QA, File/Schema QA, Rendered-Image Visual QA), the 14 user-visible defect checks (overflow first, margins/gaps, cross-slide consistency, number-unit splits), and the preview font-substitution warning into a tool-agnostic Japanese QA loop.
- `yoshitakagiii/natural-slides` (MIT): adapted the Japanese business slide craft rules (brand lock, one-sentence promise, single governing contrast, `強 / 中 / 静` page-strength rhythm, run-specific Japanese + Latin pairing, weight/size/contrast floors, one hero element, anti-small-gray-text rule, and rendered-image final checklist).

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
