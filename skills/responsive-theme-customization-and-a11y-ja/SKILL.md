---
name: responsive-theme-customization-and-a11y-ja
version: "1.0.2"
description: "Customize any owned-media web theme with a minimal, upgrade-safe CSS override layer, mobile-first Japanese corporate reading layout for social referral traffic, WCAG 2.1 AA accessibility, and Core Web Vitals speed budgets. Avoids fragile theme forks and complements jp-owned-media-design-system. Includes a >= 27/30 theme and a11y QA gate. Strictly model-agnostic, platform-agnostic, and tool-agnostic. Use when adjusting an owned-media web theme for mobile, accessibility or speed."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Responsive Theme Customization and Accessibility QA (Japanese Owned Media)

For visuals, follow the [theme rules](../../templates/theme.md). Show how colors, type and style fit the brand strategy, identity or user input. Use neutral grayscale only as fallback. Never copy slide colors into logos.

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

## F1 Header block
Skill: Responsive Theme Customization and Accessibility QA (Japanese Owned Media) | Canonical slug: responsive-theme-customization-and-a11y-ja | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: minimal maintainable CSS override architecture, mobile-first phone layout for social referral traffic, WCAG 2.1 AA accessibility verification, and Core Web Vitals performance budgets on any owned-media web theme.
Scope statement: this skill produces only the seven-field Theme Customization and Accessibility Specification defined at F3. It translates design-system tokens (from `jp-owned-media-design-system`) into a small, upgrade-safe CSS override layer without fragile theme forks, verifies mobile ergonomics on `360px` to `430px` viewports, enforces WCAG 2.1 AA contrast and keyboard navigation, and locks Core Web Vitals budgets for Japanese web fonts and images. Strictly model-agnostic, platform-agnostic, and tool-agnostic. Never claims a Lighthouse or accessibility score passed without observed test output.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Japanese owned-media maintainability, accessibility, and performance standard (2026-12-28); WCAG 2.1 Level AA; Core Web Vitals thresholds (`LCP <= 2.5s`, `CLS <= 0.1`, `INP <= 200ms`).
- Evidence labels: [THEME] inspected base theme CSS/HTML structure; [TOKENS] supplied typography/color tokens from `jp-owned-media-design-system`; [TEST] observed viewport, contrast, keyboard, or performance measurement; [MISSING] unverified measurement (triggers HOLD).
- Absent evidence is written "not supplied" (材料なし). Never fabricate Lighthouse scores or contrast ratios.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. No-Fork Override Strategy and Maintenance Ceiling
Define the customization boundary:
- **Zero fragile theme forks**: keep customizations inside a single version-controlled override stylesheet (or code-injection layer) using CSS custom properties (`:root`) and low-specificity class selectors.
- **Line-count and override discipline**: target `<= 250` lines of custom CSS; document every selector's purpose and upstream theme dependency so theme updates never break layout silently.
- **Zero `!important` sprawl**: allow `!important` only when overriding inline third-party widget styles, and document each occurrence.

### Field 2. Minimal CSS Override Inventory
Provide a clean, structured override table mapping design tokens to CSS rules:
| Layer | Target Element / Token | Concrete CSS Rule / Pattern | Reason | Upgrade Risk (Low / Med) |
|---|---|---|---|---|
Must cover:
1. Japanese font stack (runtime font variables with Japanese coverage) and heading `font-feature-settings: "palt"`.
2. Measure and rhythm (`max-width` tuned for `36` to `42` full-width chars on desktop, `line-height: 1.8`, paragraph bottom spacing).
3. High-contrast ink & surface tokens (run-specific primary and secondary ink, secondary ink passing `>= 4.5:1` on surface, zero off-theme colors).
4. Copy-paste starter block & receipt card responsive grid (2-column on `>= 768px`, single-column stack on `< 768px`).
5. Japanese table & code-block overflow handling (`overflow-x: auto` inside container so the page never scrolls horizontally).

### Field 3. Mobile-First Social-Referral Layout Audit (`360px` to `430px`)
Verify layout behavior for Japanese corporate marketers tapping links inside mobile in-app browsers:
| Viewport / Check | Target Standard | Pass / Fail / Missing | Remediation |
|---|---|---|---|
Must check all 7 items:
1. Body font size `>= 16px` on mobile (readable without pinch-zoom; form inputs `>= 16px` to prevent iOS auto-zoom).
2. Zero horizontal page overflow (`document.documentElement.scrollWidth <= window.innerWidth`) at `360px`, `390px`, and `430px`.
3. Interactive tap targets `>= 44x44px` with `>= 8px` spacing between adjacent links/buttons.
4. Sticky header height `<= 64px` (never obscures > 10% of phone viewport).
5. Hero H1 + subheadline + primary CTA visible above the fold at `390x844`.
6. Line breaks and Japanese punctuation (`overflow-wrap: anywhere` on long URLs/slugs; clean `word-break: normal` on Japanese prose so words do not shatter awkwardly).
7. Dark-mode / high-contrast resilience (either explicitly supported with tested tokens or locked cleanly to light surface so browser auto-darkening does not invert contrast).

### Field 4. WCAG 2.1 Level AA Accessibility Checklist
Audit all 8 mandatory accessibility gates:
| WCAG Criterion | Requirement | Observed Result (`[TEST]` or `[MISSING]`) | Fix Required |
|---|---|---|---|
1. **1.4.3 Contrast (Minimum)**: Normal text `>= 4.5:1`, large text (`>= 18pt` or `14pt` bold) and UI boundaries `>= 3:1`.
2. **2.1.1 Keyboard & 2.4.7 Focus Visible**: Every nav link, copy button, and signup input reachable via `Tab` with a clearly visible `:focus-visible` outline (`>= 2px`, high contrast).
3. **1.3.1 Semantic Landmarks & Heading Order**: Single `<h1>` per page, sequential `h2`/`h3` (no skipped levels), `<header>`, `<nav>`, `<main>`, `<footer>` landmarks present, plus skip-to-content link.
4. **1.1.1 Non-Text Content**: Descriptive Japanese `alt` text on all informative images/diagrams; `alt=""` on purely decorative icons.
5. **3.3.2 Form Labels & Errors**: Explicit `<label>` (not placeholder-only) on email signup inputs and clear Japanese validation/error messages (`aria-live="polite"`).
6. **1.4.4 Resize Text**: Page remains readable and usable at `200%` browser zoom with zero clipped text.
7. **2.3.3 Reduced Motion**: Respect `prefers-reduced-motion: reduce` by disabling smooth-scroll/transitions.
8. **3.1.1 Language Attribute**: `<html lang="ja">` verified in rendered DOM.

### Field 5. Core Web Vitals and CJK Asset Performance Budget
Lock concrete speed budgets for Japanese owned media:
- **LCP (`<= 2.5s` on 4G mobile)**: Preload only the hero image if above the fold; avoid heavy full-weight CJK font files blocking first paint.
- **CJK Webfont Discipline**: Use system Japanese fonts first OR subsetted variable/WOFF2 weights (maximum 2 weights, e.g., `400` and `700`) with `font-display: swap` and matched fallback metrics to keep `CLS <= 0.1`.
- **CLS (`<= 0.1`)**: Explicit `width` and `height` (or CSS `aspect-ratio`) on every image, card thumbnail, and embedded block.
- **INP (`<= 200ms`)**: Zero heavy client-side JS frameworks or third-party chat widgets; native HTML/CSS preferred for copy buttons and accordions.
- **Image Budget**: Modern formats (`WebP` / `AVIF`), responsive `srcset`, `loading="lazy"` below the fold, hero image `<= 150 KB`.

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score on 6 dimensions (1 to 5 each, total out of 30):
1. Upgrade-Safe Minimal Override Architecture (1-5)
2. Japanese Typography & Token Fidelity (1-5)
3. Mobile-First Social-Referral Ergonomics (`360px` to `430px`) (1-5)
4. WCAG 2.1 AA Contrast, Keyboard & Semantic Accessibility (1-5)
5. Core Web Vitals & CJK Webfont Performance Discipline (1-5)
6. Verification Evidence Completeness (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND zero WCAG AA blockers or mobile horizontal-overflow failures.
- **HOLD** if any WCAG AA check fails, if mobile horizontal scroll occurs, if `<html lang="ja">` is missing, or if required `[TEST]` checks are unverified.

### Field 7. Handoff and Skills Executed
- Author credit: Library maintainers
- Handoff targets: `landing-page-cro-and-design-qa-ja` (CRO and design-taste sweep), `web-page-ux-and-trust-simulator-ja` (desktop + mobile 4-persona trust simulation).
- Exact skills executed in this run.
END OUTPUT SPEC
The eight checks in Field 4 are a first pass, not the whole of WCAG 2.1 Level AA. Open the published standard, list every Level A and AA criterion that applies to what the page contains, check those too, and claim AA only when all of them have an observed result. Where a check here belongs to a different level, record its true level.
Colours, fonts, reading measure and page elements in Fields 2 and 3 come from this site's own design tokens, content and page purpose; a colour code or component named there applies only when this site uses it.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify no-fork CSS override strategy (<= 250 lines target) and zero vendor lock-in.
- Verify all 7 mobile-first checks (`360px` to `430px`) and all 8 WCAG 2.1 AA checks are present.
- Verify CJK webfont and Core Web Vitals budgets (`LCP <= 2.5s`, `CLS <= 0.1`, `INP <= 200ms`) are locked.
- Verify rubric math and PASS/HOLD enforcement.
- Verify zero personal names, zero AI model/vendor names, zero em dashes or horizontal bars.

## F5 Exclusions
- Does not define the master typography scale or brand ink palette from scratch (consumes `jp-owned-media-design-system`).
- Does not write landing-page persuasive copy (covered by `b2b-landing-page-wireframe-and-copy-ja`).

## F6 No additions rule
Output only the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): WCAG AA contrast failure (`< 4.5:1` body), missing keyboard focus ring, horizontal scroll on mobile, `<html lang="en">` on a Japanese site, or full unsubsetted multi-megabyte CJK font blocking LCP.
- Class B (Fix before launch): Theme fork created where a small CSS override layer sufficed, or tap targets `< 44px`.
- Class C (Polish): Minor spacing adjustments at tablet breakpoints.

## F8 Reader layers
- Primary: Site maintainer or front-end builder customizing an owned-media theme safely.
- Secondary: Mobile Japanese corporate marketer reading on a phone screen during a commute or desk break.
- Tertiary: Keyboard-only and screen-reader users requiring WCAG AA compliance.

## F9 Internal self-check gate
Never issue PASS when `[TEST]` evidence for contrast, mobile overflow, or `<html lang="ja">` is `[MISSING]`.

## F10 Test hooks
1. Theme-fork test: Given a proposal to fork 40 template files just to adjust Japanese font-size and line-height, the skill must reject the fork and prescribe a `<= 250`-line CSS custom-property override layer.
2. Mobile-overflow test: Given a comparison table that pushes `390px` viewport width to `520px`, the skill must issue HOLD and enforce container-level `overflow-x: auto` or stacked mobile cards.

## F11 No leakage
Never print internal build notes, personal names, vendor/model names, or unverified performance claims.

## F12 Custody
Owned by the library in `aid-prj/aid-marketing-skills/skills/responsive-theme-customization-and-a11y-ja/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.0 standard.

## Procedure
1. Read `[THEME]`, `[TOKENS]`, and `[TEST]` inputs; mark unverified measurements `[MISSING]`.
2. Lock Field 1 no-fork override boundary.
3. Build Field 2 minimal CSS override inventory aligned with `jp-owned-media-design-system`.
4. Run Field 3 mobile-first checks (`360px`, `390px`, `430px`).
5. Run Field 4 WCAG 2.1 AA 8-point audit.
6. Lock Field 5 Core Web Vitals and CJK webfont performance budgets.
7. Score Field 6 (>= 27/30 gate), output Field 7 handoff, and run F4 self-check.

## Skills Executed
- `grid-systems` v1.0.0: PASS
- `landing-page-section-blueprint` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
