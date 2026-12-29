---
name: jp-owned-media-design-system
version: "1.0.2"
description: "Specifies Japanese web typography and design rules for owned-media publications and hubs: line length, line height, font stack, ink hierarchy, whitespace, mobile reading, semantic HTML and WCAG AA contrast. Use when setting typography and design rules for a Japanese owned-media site."
---

# Japanese Owned-Media Design System (Typography and Editorial Ergonomics)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Skill slug: jp-owned-media-design-system | Skill: Japanese Owned-Media Design System (Typography and Editorial Ergonomics) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-28) | Scope: complete Japanese web typography, color/ink hierarchy, spacing rhythm, mobile-first corporate reading ergonomics, and semantic HTML structure specification for owned B2B marketing hubs, editorial sites, and resource libraries.
Scope statement: this skill produces only the seven-field Japanese Owned-Media Design System Specification at F3 (publication intake and platform-agnostic token contract, Japanese web typography and measure rules, ink/color hierarchy and contrast lock, vertical rhythm and whitespace architecture, mobile-first corporate reading ergonomics, copy-paste starter and receipt-card component patterns, and semantic HTML plus WCAG AA verification checklist). It is strictly model-agnostic and tool-agnostic: every token and CSS rule works on any owned-media CMS, static site generator, or custom HTML/CSS stack without requiring any specific platform vendor, theme marketplace, or AI tool. It does not write site copy (handled by landing-page and editorial skills) and does not replace live user-trust simulation (handled by `web-page-ux-and-trust-simulator-ja`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. W3C Requirements for Japanese Text Layout (JLREQ): full-width Japanese line length (measure), generous inter-line leading for kanji/kana density, and Japanese punctuation/kinsoku line-break ergonomics.
  2. WCAG 2.2 Level AA contrast and touch-target ergonomics (`>= 4.5:1` body text contrast, `>= 3:1` large headings and UI borders, `>= 44x44px` tap targets).
  3. `grid-systems`, `landing-page-section-blueprint`, `seo-writing-ja`, `geo-writing-for-ai-answers`, and `publishing-qa` (live the library skills): grid discipline, conversion-clear section structure, and dual-audience semantic clarity.
- Evidence labels: `[SUPPLIED]` the target site's brand tokens, existing theme constraints, and content types (articles, starter blocks, receipt cards, newsletter signup); `[Local]` Japanese B2B web typography and trust-first design tokens in this skill.
- Missing brand tokens default to the locked library editorial baseline (`#111111` primary ink, `#FFFFFF` / `#FAFAFA` paper, restrained single editorial accent) and are labeled `[Local: default]`.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order as an implementation-ready, platform-agnostic design-system specification (CSS custom properties + concrete layout rules).

Field 1. Publication intake and platform-agnostic token contract:
- Record publication role (e.g., B2B marketing skill hub, receipt library, and newsletter archive), primary referral path (e.g., mobile X readers + desktop corporate search), and core page templates (Home / Start Here, Long-Form Article, Receipt Card / Library, Archive).
- **Minimal-override architecture rule:** specify all visual tokens as clean CSS custom properties (`--ink-primary`, `--paper-bg`, `--measure-ja`, `--lh-body`, `--space-section`) so any CMS theme or static site can apply the design system via a single maintainable stylesheet without fragile theme forks.

Field 2. Japanese web typography and measure specification:
Lock every value below to eliminate "unlocalized foreign template" friction:
- **Font stack (system-fast, Japanese-native):**
  - Body & Headings: `"Noto Sans JP", "Hiragino Kaku Gothic ProN", "Hiragino Sans", "Yu Gothic", "Meiryo", sans-serif`.
  - Monospace (code, copy-paste prompt blocks, URLs only): `ui-monospace, "SFMono-Regular", Menlo, Consolas, "Noto Sans Mono", monospace`.
  - Latin / digits: inherit clean proportional Latin numerals or pair with a restrained neo-grotesque Latin face (`Inter` / `system-ui`) loaded before `Noto Sans JP` via `unicode-range` if desired; never mix decorative serif headlines with unrelated monospace body text.
- **Line length (measure) lock:**
  - Desktop reading column: **36 to 42 full-width Japanese characters per line** (`max-width: 38em` to `42em`, typically `640px` to `720px` at `16px` to `17px` body size). Never let Japanese prose stretch across `900px+` wide desktop screens.
  - Mobile reading column (375px to 430px viewport): **20 to 24 full-width Japanese characters per line** with `16px` to `20px` horizontal side padding.
- **Line-height and font-size ramp:**
  - Body text: `16px` to `17px` (`1rem` to `1.0625rem`), `line-height: 1.8` (strictly inside **`1.75 to 1.9`** range to accommodate dense kanji/kana strokes).
  - H1 (Page title): `28px` to `34px` desktop / `22px` to `26px` mobile, `line-height: 1.35 to 1.45`, `font-weight: 700`.
  - H2 (Major section): `22px` to `25px` desktop / `19px` to `21px` mobile, `line-height: 1.4 to 1.5`, `font-weight: 700`.
  - H3 (Sub-section): `18px` to `19px` desktop / `17px` mobile, `line-height: 1.5`, `font-weight: 700`.
  - Captions / metadata / timestamps: `13px` to `14px` (`>= 12px` hard floor), `line-height: 1.6`.
- **Japanese kerning and line-break craft:**
  - Apply `font-feature-settings: "palt" 1` **only** to headings (H1 to H3) and short UI labels for tight editorial balance; keep body prose at standard full-width spacing (or subtle `letter-spacing: 0.02em to 0.04em`) so long paragraphs remain effortless to scan.
  - Apply `line-break: strict;` and `overflow-wrap: anywhere;` (plus `word-break: normal;`) so Japanese kinsoku rules prevent orphaned punctuation at line starts while long URLs never break mobile layout.

Field 3. Ink discipline, color hierarchy, and contrast lock:
- **Primary ink:** `#111111` (crisp editorial black; never muddy gray body text, never retired legacy palette hexes or harsh neon red).
- **Secondary ink (metadata, dates, captions):** `#4A4A4A` to `#555555` (verified `>= 7:1` on white).
- **Paper surface:** `#FFFFFF` primary canvas, `#F7F7F5` subtle warm-neutral surface for callouts, receipt cards, and copy-paste starter blocks.
- **Hairline rules and borders:** `#E2E2DF` (1px solid; borders over drop shadows).
- **Editorial accent (strictly restrained):** at most 1 muted accent token reserved exclusively for primary CTA buttons, active focus rings, and text links (never used as a rainbow highlight across cards or headings).
- **WCAG AA contrast lock:** every text/surface pair documented with explicit contrast ratio (`>= 4.5:1` normal text, `>= 3:1` large text and interactive boundaries).

Field 4. Whitespace rhythm and editorial section architecture:
- **Base spacing scale:** 8px grid (`8 / 16 / 24 / 32 / 48 / 64 / 80px`).
- **Paragraph and heading spacing (Japanese scannability):**
  - Between paragraphs: `1.25em` to `1.5em` (20px to 24px).
  - Above H2: `48px` to `64px` (clear visual chapter break); below H2: `16px` to `20px` (tightly bound to its opening paragraph).
  - Above H3: `32px` to `40px`; below H3: `12px` to `16px`.
  - Between major landing-page sections: `64px` to `96px` desktop / `48px` to `64px` mobile.
- **Editorial restraint rules:** zero floating decorative blobs, zero heavy drop shadows, zero auto-playing carousels, zero sticky multi-bar header clutter covering reading area on small corporate laptops (1366x768).

Field 5. Mobile-first corporate reading ergonomics:
Design for two real Japanese corporate marketer environments: (a) 375px smartphone opened from an X referral during a commute, and (b) 1366x768 or 1440x900 work laptop at a desk:
- **5-second above-the-fold clarity:** site title, plain-Japanese value proposition, and 1 primary action visible without scrolling on both 375px mobile and 1366x768 desktop.
- **Zero horizontal scroll:** tables, code/prompt blocks, and comparison cards either stack cleanly on mobile or scroll horizontally inside their own bounded container with a visible border cue.
- **Japanese UI localization check:** 100% Japanese interface chrome (navigation labels, search placeholder, "次へ / 前へ", date format `2026年12月28日` or `2026.12.28`, signup button, and confirmation copy; zero leftover English theme strings like "Subscribe", "Sign in", "Read more", or "No posts found").
- **Tap-target and performance floor:** all buttons, nav links, and copy buttons `>= 44x44px` touch area; system-font fallback renders readable text immediately (`font-display: swap`) with fast Core Web Vitals (LCP `<= 2.5s`, CLS `<= 0.1`).

Field 6. Core owned-hub component patterns (Starter Block and Receipt Card):
Specify clean, reusable CSS/HTML patterns for the two highest-trust B2B marketing hub blocks:
1. **One-Click Copy-Paste Starter Block:** subtle `#F7F7F5` surface, `1px solid #E2E2DF` border, `#111111` monospace or clean sans prompt text, visible top-right "コピーする" button (`>= 44px` tap height, clear "コピーしました" feedback), and an integrated plain-Japanese NDA reminder directly beneath ("社外秘の数字・顧客名は伏せてお試しください").
2. **Side-by-Side Receipt Card (Plain Output vs. Structured Skill Output):** 2-column comparison on desktop (`>= 768px`) stacking cleanly to vertical Before -> After on mobile, clear column headers, identical font size for honest comparison, and a source/date stamp at the bottom.

Field 7. Semantic HTML, dual-audience readability, and release checklist:
- **Semantic HTML5 structure:** single `<h1>` per page, strict heading order (`h1 -> h2 -> h3`, never skipping levels for styling), `<main>`, `<article>`, `<nav aria-label="...">`, `<time datetime="...">`, and clean `<table>` markup for structured comparisons so both human assistive tech and AI answer engines parse every fact accurately.
- **Print and reader-mode resilience:** core content remains 100% intact with CSS animations disabled (`prefers-reduced-motion: reduce`) and in browser Reader View.
- **Final 10-point design-system gate and 30-point rubric (`C17-05` contract):**
  - Pass/fail 10-point checklist covering measure (36 to 42 chars), line-height (1.75 to 1.9), font stack, `#111111` ink, WCAG AA contrast, zero leftover English UI chrome, mobile 375px zero-overflow, copy-paste block ergonomics, semantic HTML, and Core Web Vitals readiness.
  - Score 6 dimensions (`1 to 5` each, total out of `30`): (1) Japanese Typography & Measure Discipline, (2) `#111111` Ink & WCAG AA Contrast Lock, (3) Editorial Spacing & Rhythm Restraint, (4) Mobile 375px & Desktop 1366px Ergonomics, (5) 100% Japanese UI Chrome & Core Component Usability, (6) Semantic HTML5 & Platform-Agnostic Cleanliness.
  - **Passing bar & exact disposition token:** emit **`PASS`** only when total `>= 27/30`, zero dimension `< 4/5`, at least three dimensions at `5/5`, and all 10 checklist items pass; otherwise emit **`HOLD`** with ordered fixes before handing off to downstream CRO/design QA.

Credit: Library maintainers
END OUTPUT SPEC
Where the site has its own brand colours, typefaces or surfaces, use them in place of the fixed values above and hold them to the same contrast, measure and line-height checks. Set the reading situations in Field 5 and the components in Field 6 from this site's real readers, referral paths and content types, and score the 10-point gate and the rubric against those recorded values.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Desktop Japanese measure locked strictly at `36 to 42` full-width characters per line.
- Body line-height locked strictly at `1.75 to 1.9` with `16px+` mobile body size.
- Font stack explicitly includes Noto Sans JP / Hiragino / Yu Gothic and applies `palt` only to headings/short UI labels.
- Primary ink locked to `#111111` with WCAG AA contrast ratios verified.
- 100% Japanese UI chrome localization rule included (zero untranslated foreign template strings).
- Strictly platform-agnostic and tool-agnostic (works on any CMS, static site, or HTML stack; zero AI model/vendor/seat names, zero personal names, zero em dashes U+2014 or horizontal bars U+2015, zero internal IDs).
- Field 7 includes the 6-dimension 30-point rubric (`>= 27/30`, floor `>= 4/5`, `>= 3` dims at `5/5`) and emits an explicit `PASS` or `HOLD` disposition token.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not lock the site into any single CMS, hosting provider, or JavaScript framework.
- Does not write marketing copy or value propositions (handled by landing-page and copywriting skills).
- Does not perform 4-persona trust simulation on a live page (handled by `web-page-ux-and-trust-simulator-ja`).

## F6 No additions rule
No vendor theme lock-in, no dark-mode neon gimmicks, no drop-shadow clutter, no wide 80-character Japanese prose columns, and no untranslated English UI boilerplate.

## F7 Deviation classes
- D1: Allowing desktop Japanese body text wider than 45 full-width characters per line or tighter than `1.7` line-height.
- D2: Applying `font-feature-settings: "palt"` across long body paragraphs (causes uneven Japanese body rhythm).
- D3: Leaving untranslated English theme strings ("Subscribe", "Read more", "Sign in") on a Japanese B2B hub.
- D4: Using outdated palette tokens or failing WCAG AA `4.5:1` text contrast.
- D5: Coupling CSS or layout rules to one proprietary CMS vendor.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 concrete CSS/template steps) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a 960px-wide Japanese article template with `line-height: 1.4` is corrected to `36 to 42` chars/line and `1.75 to 1.9` leading, (b) leftover English "Subscribe / Sign in" chrome is flagged, (c) copy-paste starter block includes `>= 44px` tap target and NDA note, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Changelog
- v1.0.1 (2026-12-28): Added explicit 30-point gate (`>= 27/30`) and deterministic `PASS` / `HOLD` disposition token in Field 7 (`C17-V2-002`); aligned Skills Executed slug to canonical `seo-writing-ja` (`C17-V1-001`).
- v1.0.0 (2026-12-28): Initial release.

## Procedure
1. Lock Field 1 publication role, referral paths, page templates, and CSS custom-property token contract.
2. Specify Field 2 Japanese typography (Noto Sans JP / Hiragino / Yu Gothic stack, `36 to 42` chars/line desktop, `1.75 to 1.9` line-height, heading-only `palt`, `line-break: strict`).
3. Lock Field 3 `#111111` ink hierarchy, neutral paper surfaces, single restrained accent, and WCAG AA contrast ratios.
4. Define Field 4 8px spacing scale, paragraph/heading rhythm, and editorial restraint rules.
5. Verify Field 5 mobile 375px + corporate 1366x768 ergonomics, 100% Japanese UI chrome, and tap-target/speed floors.
6. Specify Field 6 Copy-Paste Starter Block (with NDA note) and Side-by-Side Receipt Card components.
7. Complete Field 7 semantic HTML5, 10-point release checklist, 30-point rubric (`>= 27/30`), and explicit `PASS` / `HOLD` disposition token, then run the F4 self-check.

## Skills Executed
- `grid-systems` v1.0.0: PASS
- `landing-page-section-blueprint` v1.0.0: PASS
- `seo-writing-ja` v1.0.0: PASS
- `geo-writing-for-ai-answers` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
