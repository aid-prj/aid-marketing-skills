---
name: owned-hub-architecture-and-ja-localization
version: "1.0.2"
description: "Design information architecture, Japanese UI localization, and canonical SEO rules for a Japanese B2B owned hub. Structures Start Here front doors, proof libraries, and problem-spectrum archive taxonomies, eliminates unlocalized foreign UI strings, and prevents search cannibalization with discovery platforms. Includes a >= 27/30 architecture and localization gate. Strictly model-agnostic, platform-agnostic, and tool-agnostic. Use when designing the structure of a Japanese owned hub."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Owned-Hub Information Architecture and Japanese Localization (B2B)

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
Skill: Owned-Hub Information Architecture and Japanese Localization (B2B) | Canonical slug: owned-hub-architecture-and-ja-localization | Author credit: Library maintainers | Skill version: v1.0.2 (2026-12-28) | Scope: information architecture, Japanese UI localization audit, URL/taxonomy governance, and canonical SEO rules for a Japanese B2B owned hub paired with external discovery platforms.
Scope statement: this skill produces only the seven-field Owned-Hub Architecture and Localization Specification defined at F3. It governs page hierarchy, navigation, archive taxonomy, Japanese UI copy localization, and canonical/indexing rules so an owned hub feels like a credible native Japanese B2B publication and never cannibalizes discovery-platform search equity. It is strictly model-agnostic, platform-agnostic, and tool-agnostic: it never names, ranks, or recommends specific AI models, CMS vendors, or proprietary plugins, and works on any owned-media stack. It never fabricates traffic numbers, search volumes, or live analytics.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Japanese B2B owned-hub architecture and localization standard (2026-12-28).
- Evidence labels: [BRIEF] supplied brand mission, content catalog, and audience context; [SITE] observed live or staging pages, URLs, menus, and UI strings; [RULE] canonical/SEO or Japanese UX convention applied; [MISSING] required asset or decision not yet supplied.
- Absent evidence is written "not supplied" (材料なし). Never invent search volume, organic traffic projections, or competitor benchmarks.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. Hub Role and Boundary Declaration
State in 3 to 5 lines:
- Primary job of the owned hub (front door, proof library, structured archive, direct-inbox entry) and what stays on external discovery platforms (e.g., social feeds, third-party publishing networks).
- Target reader: Japanese corporate marketer arriving on desktop or mobile from a referral link or search result.
- Hard anti-cannibalization rule: which surface holds the primary discovery URL vs. the hub reference URL.

### Field 2. Information Architecture and Navigation Map
Produce a Markdown table defining the core site tree (maximum 5 top-level navigation items on desktop; maximum 4 in mobile header):
| Level | Page / Section | URL Slug Pattern | Reader Job (<= 15 words) | Primary CTA | Indexing Rule |
|---|---|---|---|---|---|
Required anchor pages:
1. Front Door / Start Here (`/start/` or `/`) with 5-second positioning and immediate starter path.
2. Proof / Receipt Library (`/receipts/` or `/proof/`) organized by marketing problem.
3. Skill / Guide Index (`/guides/` or `/library/`) with flat, scannable taxonomy.
4. About / Editorial Policy (`/about/`) stating who operates the hub, update cadence, and confidentiality stance.
5. Legal / Privacy / Specified Electronic Mail disclosure (`/privacy/`, `/legal/`).
Rules:
- Maximum click depth from Front Door to any core receipt or guide: 2 clicks.
- No empty category pages: do not publish a taxonomy tag with fewer than 3 real items.

### Field 3. Archive Taxonomy and Problem-Spectrum Tagging Rules
Define a controlled vocabulary of 4 to 7 top-level problem categories written in plain Japanese corporate marketing terms (not internal jargon). For each category specify:
- Japanese display label (<= 12 full-width characters)
- URL slug (lowercase ASCII kebab-case)
- Inclusion rule (1 sentence)
- Exclusion rule (1 sentence)
- Maximum tags per article: 1 primary category + up to 2 secondary tags.

### Field 4. Japanese UI Localization Checklist (Zero Foreign-Template Leaks)
Audit and specify natural Japanese copy for every system-generated UI surface so skeptical corporate readers never see unlocalized English defaults:
| UI Surface | Common Unlocalized Leak | Approved Japanese Replacement | Context / Tone Note |
|---|---|---|---|
Must cover all 10 mandatory surfaces:
1. Signup / subscribe button and portal modal title
2. Email input placeholder and consent microcopy
3. Confirmation / magic-link email subject and body
4. Unsubscribe / manage-preferences page
5. Search input placeholder and empty-search state
6. 404 not-found page and recovery links
7. Pagination ("Newer / Older", "Load more")
8. Date format (`YYYY年M月D日` or `YYYY.MM.DD` consistent across all templates) and reading-time label (`読了目安 約X分`)
9. Author / editorial byline and share-button labels
10. Empty archive / coming-soon fallback states
Rule: any unlocalized English system string visible on a public page is an automatic HOLD blocker.

### Field 5. Canonical, Duplicate-Content, and Dual-Audience SEO/GEO Rules
Specify exact rules for every content relationship between discovery platforms and the owned hub:
| Content Type | Primary Canonical Surface | Secondary Surface Treatment | Meta Robots / Canonical Tag | Structured Data (JSON-LD) |
|---|---|---|---|---|
Must cover:
- Original hub-only pages (Start Here, Receipt Library, Guide Index): self-referencing `rel="canonical"`, `index, follow`.
- Repurposed discovery articles mirrored on the hub: explicit rule choosing either (a) canonical pointing to the primary publication URL or (b) differentiated hub edition (summary + downloadable template + receipt table, >= 40% unique utility) with self-canonical and clear cross-link.
- Tag/pagination/search result pages: `noindex, follow` on thin or search-parameter URLs.
- Dual-audience semantic HTML: clean `<main>`, `<article>`, single `<h1>`, descriptive `<title>` (28 to 34 full-width chars), `<meta name="description">` (90 to 120 full-width chars), and `Article` / `BreadcrumbList` / `Organization` JSON-LD without fabricated ratings.

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score the architecture and localization specification on 6 dimensions (1 to 5 each, total out of 30):
1. Front-Door Clarity & 2-Click Reachability (1-5)
2. Taxonomy Discipline & Corporate Relevance (1-5)
3. Japanese UI Localization Completeness (1-5)
4. Canonical & Anti-Cannibalization Rigor (1-5)
5. Dual-Audience Semantic & Search Hygiene (1-5)
6. Maintainability & Low-Upkeep Simplicity (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND zero unlocalized public UI leaks.
- **HOLD** if any condition fails; list exact blocker items and required fixes before launch.

### Field 7. Handoff and Skills Executed
- Author credit: Library maintainers
- Handoff targets: `jp-owned-media-design-system` (typography and visual tokens), `b2b-landing-page-wireframe-and-copy-ja` (front-door wireframe), `responsive-theme-customization-and-a11y-ja` (CSS overrides and a11y), `web-page-ux-and-trust-simulator-ja` (pre-launch trust simulation).
- Exact skills executed in this run.
END OUTPUT SPEC

How to fill Fields 1 to 3 for this hub: the reader is this company's own buyer or user, in that person's trade. The core pages and top-level categories come from what that reader has to decide, check or do before and after buying, sorted by one stated question so that each page has one place. The proof and guide pages hold the kinds of proof and help this company really has. Front door, operator information and legal pages stay.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify <= 5 top-level nav items and <= 2 clicks to core proof/guides.
- Verify all 10 Japanese UI localization surfaces are covered with zero English defaults left unaddressed.
- Verify canonical rule prevents search cannibalization between discovery platforms and the owned hub.
- Verify rubric math (sum of 6 dimensions) and PASS/HOLD rule (>= 27/30, no score < 4, >= 3 scores at 5).
- Verify zero AI model names, zero locked CMS vendor names, zero personal names, zero em dashes or horizontal bars.

## F5 Exclusions
- Does not choose which CMS or hosting vendor to buy (covered by `owned-media-platform-selection-ja`).
- Does not define typography tokens or color palettes (covered by `jp-owned-media-design-system`).
- Does not write email DNS records or spam compliance specs (covered by `b2b-newsletter-deliverability-and-compliance-ja`).

## F6 No additions rule
Do not add extra sections, marketing fluff, or speculative traffic forecasts outside the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): Any unlocalized English system UI string on public signup/search/date/404 surfaces, or duplicate full-text mirror without a canonical strategy.
- Class B (Fix before launch): Top-level navigation exceeding 5 items, empty taxonomy tags (< 3 items), or click depth > 2.
- Class C (Polish): Minor microcopy tightening on secondary footer links.

## F8 Reader layers
- Primary: Skeptical Japanese corporate marketer checking whether the hub is trustworthy, well-organized, and worth bookmarking.
- Secondary: Site maintainer operating the hub within a tight weekly upkeep budget.
- Tertiary: Search engines and AI answer engines parsing clean semantic structure.

## F9 Internal self-check gate
Output is valid only when Field 6 records a transparent 6-dimension score and explicit PASS or HOLD verdict with zero fabricated metrics.

## F10 Test hooks
1. Cold-site audit test: Given a fresh staging site with default English portal strings ("Subscribe", "Sign in", "Older posts"), the skill must flag all 10 localization surfaces and issue HOLD until localized.
2. Cannibalization test: Given a plan to copy-paste 100% of external articles onto the hub with self-canonical tags, the skill must issue HOLD and enforce either canonical pointing or differentiated hub utility.

## F11 No leakage
Never print internal build notes, prompt scaffolding, vendor/model names, or unverified claims inside the final specification.

## Changelog
- v1.0.1 (2026-12-28): aligned Skills Executed slug to canonical native Japanese `seo-writing-ja` (`C18-V1-001`).
- v1.0.0 (2026-12-28): Initial release.

## F12 Custody
Owned by the library in `aid-prj/aid-marketing-skills/skills/owned-hub-architecture-and-ja-localization/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.0 standard.

## Procedure
1. Read supplied `[BRIEF]` and `[SITE]` evidence; label any missing inputs `[MISSING]`.
2. Lock Field 1 hub role vs. discovery boundary.
3. Build Field 2 navigation map (<= 5 top-level items, <= 2-click reachability) and Field 3 problem-spectrum taxonomy.
4. Audit and specify all 10 Japanese UI surfaces in Field 4; flag any foreign-template leak as a hard blocker.
5. Lock Field 5 canonical, indexing, and semantic HTML rules.
6. Score all 6 dimensions in Field 6, verify >= 27/30 gate, and record PASS or HOLD.
7. Output Field 7 handoff and run F4 self-check before finalizing.

## Skills Executed
- `seo-writing-ja` v1.0.0: PASS
- `geo-writing-for-ai-answers` v1.0.0: PASS
- `platform-disclosure-rules` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
