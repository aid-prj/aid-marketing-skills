---
name: generated-asset-acceptance-check
version: "1.0.7"
description: "Strictly model-agnostic, tool-agnostic PASS / FIX / HOLD acceptance gate for returned social images, carousels, and short-form video clips. Runs character-by-character Japanese text proofing against source copy, uncanny-valley and physical-discomfort inspection, timing/continuity/brand-drift checks, rights and real-person likeness checks, and AI disclosure verification before publishing-qa and owner approval."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.
For ads, apply [model and connection rules](../../docs/ad-models.md) outside the neutral packet before generation, retries or acceptance.

# Generated Asset Acceptance Check (PASS / FIX / HOLD Pre-Release Gate)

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
- The returned social image, carousel, or short-form video, and the source copy it must match.
- Rights, likeness, and AI disclosure information.

**Outputs**
- PASS, FIX, or HOLD, with the defects found.

**Failure behaviour**
- A text mismatch, likeness or rights problem, or missing required disclosure is not PASS.
- If the source copy is missing, HOLD rather than proof against memory.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Asset and Packet Identification (`asset_and_packet_id`):
- Asset ID/filename, deliverable type (`banner`, `single_image`, `carousel_swipe`, `cover_thumbnail`, or `short_video`), linked Execution Packet ID, target platform/placement, and editable-source status (`EDITABLE_LAYER_PRESENT` vs. `FLAT_RASTER_ONLY`).

Field 2. Character-by-Character Japanese Text Proofing (`ja_text_proof`):
- Read back EVERY visible Japanese character, kanji, kana, number, date, price, unit, percentage, URL, and punctuation mark in the returned asset (all slides or all video timestamps) against the approved source copy:
  - `PASS`: 100% exact match, zero broken glyphs, zero swapped punctuation (e.g., comma vs. period), zero unbriefed added words, and cleanly readable at smartphone width (320px-390px) inside platform UI safe zones.
  - `FAIL_FIXABLE`: typo, line-break error, or safe-zone clip on an editable text layer (fix text layer without regenerating picture).
  - `FAIL_HOLD`: Japanese text was baked into raster pixels with garbling/added wording and no clean text-free layer exists (must separate picture from text before re-submission).
  - `FAIL_FIX`: `FLAT_RASTER_ONLY` with baked Japanese text and zero typos still triggers `FIX` (a separate editable text layer is required for editable maintenance), not `PASS`.

Field 3. Uncanny-Valley and Whole-Composition Inspection (`uncanny_and_composition_check`):
- Explicit human judgment pass (never delegated solely to automated contrast/resolution checks):
  1. **Physical discomfort check ("生理的な違和感がないか"):** inspect faces, eyes, hands/fingers, food texture, liquid/water motion, shadows, reflections, and gravity/physics.
  2. **Daily-life realism check ("生活感から浮いていないか"):** flag overly glossy synthetic lighting, plastic skin, or "量産型AI" generic stock look that triggers audience distrust.
  3. **Whole-composition phone-size glance:** view at actual phone width for 2 seconds; confirm visual hierarchy and promise match the content without exaggeration.

Field 4. Timing, Continuity, and Brand-Drift Check (`timing_continuity_brand_check`):
- **Brand Visual Lock & Series Check (vs. `brand-holotype`, Brand Holotype Model):** verify palette, typography, margins, and tone match the 3 to 5 locked invariants AND align side by side with the previous 3 to 6 published posts (zero トンマナ崩壊).
- **Product & Logo Fidelity:** verify actual product shape, packaging, colour, and logo geometry are 100% faithful to the real product (a distorted product or logo is `FIX` only when an editable layer plus a clean real product or logo asset exist for deterministic replacement; otherwise it is an automatic `HOLD`).
- **Video-Specific Timing & Continuity (when `short_video`, else N/A):**
  - First-2-second hook lands visually and verbally before 2.0s.
  - Story arc ("番組になっている") is intact across beats; no unplanned cuts or robotic uniform pacing.
  - Sound-off subtitle readability and audio-visual sync verified across all timestamps.
  - Character/product/lighting continuity holds across every cut.

Field 5. Rights, Likeness, and AI Disclosure Gate (`rights_likeness_disclosure`):
- **Real-person likeness & consent:** confirm no unconsented real person's face, voice, or recognizable likeness appears; verify talent/employee consent status.
- **Third-party IP & trademark check:** confirm no unintended third-party logos, copyrighted characters, or restricted stock elements crept into generated backgrounds.
- **AI disclosure compliance:** verify required disclosure wording and platform AI-label setting are prepared and aligned with `platform-disclosure-rules` and `honesty-and-ai-disclosure`. Missing consent, IP conflict, or undisclosed synthetic realism where required triggers automatic `HOLD`.

Field 6. Deterministic Verdict and Precedence (`verdict_and_precedence`):
- Issue exactly ONE verdict using strict precedence: **`HOLD` > `FIX` > `PASS`**.
  - **`HOLD` (Hard Stop - Do Not Publish):** triggers if ANY of the following holds:
    1. Rights, likeness consent, or third-party IP violation / unverified status.
    2. Missing required AI disclosure or deceptive synthetic depiction of a real product/person.
    3. Product shape, packaging, or logo is visibly altered/distorted, unless an editable layer and a clean real product or logo asset both exist for deterministic replacement (then `FIX`).
    4. Baked garbled Japanese text with no editable text layer.
    5. Severe uncanny-valley defect ("気持ち悪い") or promise-breaking clickbait mismatch.
  - **`FIX` (Targeted Single-Weakest-Point Patch):** triggers when no `HOLD` condition applies, but one or more localized defects exist (editable text typo, safe-zone clip, single weak video timestamp, minor colour/series drift, subtitle pacing tweak). `FLAT_RASTER_ONLY` with typo-free baked Japanese text is `FIX`, not `PASS`, per Field 2.
  - **`PASS` (Cleared for Final Publishing Gate):** zero `HOLD` triggers, zero `FIX` defects, 100% character-by-character text match, Brand Visual Lock intact, and disclosure ready.

Field 7. Concrete Keep/Remove Patch List (when `FIX` or `HOLD`, else "None") (`patch_list`):
- For every flagged defect, emit a concrete single-weakest-point retake/patch entry:
  - `Location` (slide #, timestamp, or frame zone)
  - `Defect Class` (`JA_TEXT`, `UNCANNY`, `BRAND_DRIFT`, `PRODUCT_LOGO`, `TIMING_HOOK`, `SAFE_ZONE`, `RIGHTS_DISCLOSURE`)
  - `Keep List` (what already works and MUST NOT be regenerated)
  - `Remove / Change Action` (exact observable fix; prefer editing the real text/layout layer over regenerating the visual)
  - `Return Route` (back to `social-image-and-carousel-packet`, `short-form-vertical-video-packet`, or layout step).

Field 8. Downstream Release Handoff (`release_handoff`):
- On `PASS`: route immediately to `platform-disclosure-rules` -> `honesty-and-ai-disclosure` -> `publishing-qa` -> Owner approval.
- On `FIX` / `HOLD`: block release, return Field 7 Patch List to production, and require re-inspection of the updated asset before any publishing gate.

Credit line (verbatim at bottom of working record):
`Source: Generated Asset Acceptance Check (v1.0.5) | Pre-Release Acceptance Gate`
END OUTPUT SPEC
Field 2 applies in full to every language and script that appears in the asset; the field and defect names stay as they are. Judge size and distance where people will actually see the asset. Where there are no earlier published pieces, compare with the approved brand references, or record this piece as the first of its series.

## Procedure
1. **Bind Asset to Packet:** Load the returned asset(s), source Execution Packet, approved source copy, and Brand Holotype Model invariants.
2. **Proof Japanese Text Character by Character:** Field 2.
3. **Run Uncanny-Valley & Whole-Composition Check:** Field 3.
4. **Verify Timing, Continuity & Brand Lock:** Field 4.
5. **Verify Rights, Likeness & AI Disclosure:** Field 5.
6. **Issue Verdict & Patch List:** Fields 6 to 8.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; Shared Visual Final Check (v1.0.3, 2026-12-29); F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Behaviour evals; Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
