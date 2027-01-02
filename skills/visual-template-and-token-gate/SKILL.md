---
name: visual-template-and-token-gate
version: "1.0.4"
description: "Layer 1 brand-agnostic mechanical pipeline and quality gate that prevents off-standard visuals structurally. Use before rendering, reviewing, or showing any HTML/CSS visual, profile header, carousel card, slide, framework sheet, diagram, or OGP card. Enforces a single design-token file, template-only rendering from a registry, measured live safe-zone crop overlays, side-by-side exemplar comparison, automated checks, and a 5-field visual manifest gate."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Visual Template and Token Gate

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The visual, its template id, the design-token file, and the template registry.
- The stage: dispatch or show. For show, the token lint report, safe-zone evidence, and non-maker review.

**Outputs**
- Token lint, template render, and visual gate results, with the rendered image and check reports when rendering runs.

**Failure behaviour**
- An unregistered, deprecated, or blocked template is refused.
- A missing manifest, token file, or input file is a usage error.
- A failed token lint, safe-zone check, or missing show-stage evidence fails the gate. The visual is not shown as ready.

## F1 Header block
Skill slug: visual-template-and-token-gate | Skill: Visual Template and Token Gate | Skill version: v1.0.4 (2026-12-31) | Layer: Layer 1 brand-agnostic domain capability (brand-agnostic, model-agnostic, tool-agnostic) | Scope: structural enforcement of design tokens, registered templates, measured platform safe zones, side-by-side exemplar comparison, and non-maker visual review across all programmatic visual deliverables.

Core objective: make it structurally impossible to produce or show an off-standard visual, so brand consistency and real-page legibility are guaranteed by code rather than by memory or prose reminders.

Companion skills (referenced, not duplicated):
- `brand-visual-lock-and-series-consistency` (single approved master and series consistency)
- `generated-asset-acceptance-check` v1.0.3 (non-maker visual final check, Japanese text proofing, rights/likeness, AI disclosure)
- `carousel-and-diagram-sequence-brief` (one point per slide and sequence brief)
- `visual-copy-conciseness` (copy density and aspect-ratio conventions)

## STAC Objective
- **Specific:** Every programmatic visual is rendered exclusively from a registered template ID importing a single `design_tokens.json`, checked against measured live desktop and mobile safe zones, compared side by side with the relevant approved reference images registered for its template, and verified by an independent non-maker reviewer before being shown.
- **Testable:** Four mechanical checks run with deterministic exit codes (0 PASS, 1 FAIL): `scripts/token_lint.py`, `scripts/template_render.py`, automated geometry/palette/mobile-legibility checks, and `scripts/visual_gate.py`.
- **Achievable:** Uses standard-library Python 3.9+, Pillow, and headless Chromium; any brand supplies its own Layer 2 overlay (`design_tokens.json`, `template_registry.json`, templates, and exemplars).
- **Consistent:** Shares the 5-field visual manifest contract (`template_id`, `exemplars_compared`, `token_lint_pass`, `safe_zone_evidence`, `non_maker_review`) with the dispatch quality gate and never contradicts the companion skills above.

## Required Evidence Inputs
Before running this skill, the caller must supply:
1. `design_tokens.json` (single source of truth for colors, fonts, type scale, spacing, and approved logo asset paths). Fill it at run time. In `reason`, explain how each choice follows from this brand's objective and strategy, existing identity or user input. Show that explanation with the result. With no basis for a choice, use neutral grayscale and the device's default type, and explain why. Preserve supplied logo assets. For logo work use `surface_mode: logo` and a separate `logo_design` object with its own tokens and reason. Never inherit slide colors, type or styling.
2. `template_registry.json` (registered deliverable template IDs, canvas dimensions, exemplar image paths, and live-measured desktop/mobile safe-zone rectangles).
3. Structured slot payload JSON for the chosen registered `template_id`.
4. Live-page safe-zone measurement evidence (URL, viewport, rendered bounding box, and `object-fit` / crop behavior) for any platform surface that crops uploaded images.

If any required input is missing, or if a platform safe zone is marked `unmeasured`, return **HOLD: Research Required** and stop before showing the deliverable. Never substitute upload-dimension guesses or hand-coded freehand HTML. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Workflow (4 Mechanical Stages)

### Stage 1: Token Discipline (`scripts/token_lint.py`)
All visual HTML/CSS must import the brand's single `design_tokens.json` via CSS custom properties (`var(--...)`). The linter fails any file that:
- omits token imports / `var(--...)` usage,
- supplies visual tokens without a `reason`, or leaves color placeholders unfilled,
- hard-codes raw hex, `rgb()`, `rgba()`, or `hsl()` colors outside the generated `:root` token block,
- uses any color outside the approved palette for the surface mode (`standard`, `framework_sheet`, or `logo`),
- hard-codes raw `font-family` stacks or uses unapproved fonts (a brand with another face for its logo or tagline declares it as `typography.<role>` with `css_variable` and `stack`, and that variable passes only while it holds that stack), or
- fakes a brand logo using typed text instead of an `<img>` or `<svg>` asset from `design_tokens.json`.

### Stage 2: Template-Only Render Pipeline (`scripts/template_render.py`)
Freehand HTML/CSS authoring is blocked. `template_render.py` refuses to run unless `--template-id` exists in `template_registry.json` and is active. It:
1. Replaces `/*__DESIGN_TOKENS_ROOT__*/` in the template stylesheet with the `:root` token block and injects the design reason (`--design-reason`) and logo `file://` URI from `design_tokens.json`.
2. Runs `token_lint.py` and aborts on any violation.
3. Renders the PNG at exact canvas dimensions in headless Chromium and measures every visible text and logo DOM bounding box.
4. Auto-generates desktop and mobile crop previews with the measured safe zone and any avatar/UI exclusion zones overlaid.
5. Auto-generates a side-by-side exemplar comparison sheet placing the candidate next to all registered approved exemplars.
6. Runs automated checks: rendered PNG palette conformity, all text/logo bounding boxes inside the safe zone and outside exclusion zones, and minimum text size at mobile display width (default `>= 12px` at 390px viewport). Any failure exits 1.

A single approved reference supports a real side-by-side comparison. Record every reference actually used. Never duplicate a reference to fill space. When no approved reference exists, keep the comparison open, continue the draft and use first-of-type onboarding. A draft cannot serve as its own approved exemplar.

### Stage 3: Independent Non-Maker Visual Check
Pass the rendered PNG, the safe-zone crop previews, and the side-by-side exemplar comparison sheet to a reviewer who did not produce the visual, using `generated-asset-acceptance-check` v1.0.3. Self-scoring is rejected mechanically.

### Stage 4: Manifest Gate (`scripts/visual_gate.py`)
Run `visual_gate.py MANIFEST --stage dispatch|show --registry REG --tokens TOK`.
- `--stage dispatch` verifies a valid active `template_id` is locked before work starts.
- `--stage show` verifies all 5 required fields: `template_id`, `exemplars_compared` (a nonempty list of distinct approved references and the actual comparison sheet), `token_lint_pass` (true + existing JSON report with `pass: true`), `safe_zone_evidence` (desktop and mobile measured, existing crop previews, no clipping, mobile text size pass), and `non_maker_review` (reviewer != maker, `is_maker != true`, verdict `PASS`).

See `references/registry-schema.json` for the token and registry schemas and `references/dispatch-gate-wiring.md` for wiring into the dispatch quality gate manifest.

## F3 Credit Line
Framework / Skill credit: Visual Template and Token Gate (visual-template-and-token-gate v1.0.1).
