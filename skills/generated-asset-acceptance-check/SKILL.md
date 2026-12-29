---
name: generated-asset-acceptance-check
version: "1.0.3"
description: "Strictly model-agnostic, tool-agnostic PASS / FIX / HOLD acceptance gate for returned social images, carousels, and short-form video clips. Runs character-by-character Japanese text proofing against source copy, uncanny-valley and physical-discomfort inspection, timing/continuity/brand-drift checks, rights and real-person likeness checks, and AI disclosure verification before publishing-qa and owner approval."
---

# Generated Asset Acceptance Check (PASS / FIX / HOLD Pre-Release Gate)

## F1 Header block
Skill: Generated Asset Acceptance Check (PASS / FIX / HOLD Pre-Release Gate) | Slug: generated-asset-acceptance-check | Author credit: generated-asset-acceptance-check, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: Post-generation asset acceptance gate for Chain C5 Stage 6 (finished-form check) and Stage 8 (pre-launch gate), and Chain C6 Stage 9 (before disclosure checks and owner approval), checking returned assets against `social-execution-packet-spec`, `social-image-and-carousel-packet`, and `short-form-vertical-video-packet`.
Scope statement: this skill inspects returned images, banners, carousels, covers, thumbnails, and short-form vertical video clips against their source Execution Packet and issues a single deterministic verdict: `PASS`, `FIX`, or `HOLD`. It is strictly model-agnostic and tool-agnostic: it evaluates the returned asset and its editable text/layout layers regardless of which engine or production workflow created them. It enforces human whole-composition judgment alongside structured checks because automated element-level checks (font size, contrast) can pass while an asset remains unusable or uncanny. It does not regenerate assets itself and does not replace legal counsel or final `publishing-qa`. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [W] Social Execution Output Skills Audit (2026-12-28) and Japanese Practitioner AI Social Output Quality Gaps Research (2026-12-28).
- Practitioner evidence addressed:
  1. Generated visuals with Japanese text frequently corrupt glyphs, alter commas/periods/digits, or silently add wording not in the brief; assets must never be released until every character is read back against source copy.
  2. Audiences reject uncanny food, products, faces, hands, and synthetic water/motion ("不自然で気持ち悪い") and notice mass-produced AI sameness ("量産型", "みんな同じ"), causing trust damage that spreads to the brand.
  3. Subtle brand drift (トンマナ崩壊) and product/logo alteration between cuts cannot be published even when an image looks superficially polished.
  4. Platforms increasingly require AI disclosure and allow viewers to filter synthetic content; rights, likeness consent, and honest disclosure are hard release gates.
- Evidence labels (working record only): [SUPPLIED] returned asset(s), source Execution Packet, approved source copy, Brand Holotype Model invariants, rights/consent records; [W] 6-dimension inspection checklist, verdict precedence rules, and retake patch format.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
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
  - **`FIX` (Targeted Single-Weakest-Point Patch):** triggers when no `HOLD` condition applies, but one or more localized defects exist (editable text typo, safe-zone clip, single weak video timestamp, minor colour/series drift, subtitle pacing tweak). A `FLAT_RASTER_ONLY` asset whose baked Japanese text has zero typos is `FIX`, not `PASS`, because a separate editable text layer is still required.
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
`Source: Generated Asset Acceptance Check (v1.0.3) | Pre-Release Acceptance Gate`
<!-- END OUTPUT SPEC -->

## Shared Visual Final Check (v1.0.3, 2026-12-29)
This section adds the shared final check for generated or edited visual assets. It adds to Fields 3 to 6 and does not replace them.

- **Objective:** a visual reaches readers only after someone other than its maker has checked it, at a strictness set by how far a failure would spread.
- **Why It Matters:** the person who made an asset in seconds is the worst judge of its detail errors, and one inspection standard treats an internal rough and a brand or product image the same way.

### STAC objective
Before the final check, confirm the asset has a locked STAC Objective Record from `stac-objective-setting`, written in its record format (Specific, Testable, Achievable, Consistent). The layout rationale and the final check are judged against that objective. If the asset has no record, write it with `stac-objective-setting` first.

### Risk tier, set before generating
Record one risk tier for each asset before it is generated:
| Tier | Asset | Requirement |
|---|---|---|
| Internal | Internal roughs, pre-brief sketches | Standard checks in Fields 2 to 5 |
| Everyday | Everyday social images that do not stand for the brand or a product | Standard checks in Fields 2 to 5 |
| Brand | Images that stand for the brand, such as brand-face ads and key visuals | Real photos for any product, person, or place shown as real; stricter check below |
| Real product | Images that show the real product | Real product photos; stricter check below |

If no tier was recorded before generation, return `HOLD` and record the tier before the check continues.

### Stricter check for brand and real-product tiers
- Any product, packaging, or logo shown is the real photo, composited as `social-image-and-carousel-packet` requires, not a generated redraw.
- Product and logo fidelity is checked as Field 4 states, and in addition nothing appears that the real product does not have, such as an added ingredient, part, label, or feature.
- The side-by-side check against the approved master from `brand-visual-lock-and-series-consistency` is attached when the asset is a version in a series.

### Non-maker final check
- The final check is done by a person who did not make the asset. A check done only by the maker does not count, and the asset stays unreleased.

### Layout rationale
- The maker writes one sentence explaining why the layout serves the objective in the asset's STAC Objective Record. If the maker cannot write it, the asset returns for review.

### Resemblance and product match
- Check whether the asset resembles existing works, in addition to the third-party IP and trademark check in Field 5. A resemblance that could draw criticism is `HOLD` for owner review, even when rights are cleared.
- Real-person likeness is checked as Field 5 states.
- Check that the image matches the real product, as Field 4 states and as the stricter check above adds for brand and real-product tiers.

### Record
Add to the acceptance report: risk tier and when it was set; final checker and confirmation that the checker is not the maker; the maker's one-sentence layout rationale; resemblance result; product match result.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Character-by-character Japanese text proof completed against approved source copy (including numbers, dates, prices, punctuation, and unbriefed added words)?
2. Uncanny-valley, physical discomfort ("生理的な違和感"), daily-life realism ("生活感"), and phone-size whole-composition glance all explicitly evaluated?
3. Brand Visual Lock (3 to 5 invariants from Brand Holotype Model), product/logo fidelity, and series side-by-side consistency checked?
4. For video, 2-second hook, story arc, cut continuity, and sound-off subtitle pacing checked?
5. Rights, real-person likeness consent, third-party IP, and AI disclosure compliance checked?
6. Verdict obeys strict precedence (`HOLD` > `FIX` > `PASS`) with zero ambiguity?
7. Every `FIX` or `HOLD` carries a concrete location + Keep list + observable Remove/Change patch instruction?
8. Strictly model-agnostic and tool-agnostic (zero AI model, vendor, or seat names), zero em dashes/horizontal bars, and Brand Holotype Model written in full?

## F5 Exclusions
- Does not generate or edit images, carousels, or video clips itself.
- Does not provide formal legal opinions (flags rights/IP/likeness gaps as `HOLD` for legal/owner review).
- Does not replace `publishing-qa` for final account/schedule/link verification.

## F6 No additions rule
- Never waive a `HOLD` condition to meet a posting deadline.
- Never invent missing consent records or claim text was proofed if the asset was not inspected character by character.

## F7 Deviation classes
- D1 (Missed text defect): issuing `PASS` when any Japanese character, digit, date, price, or punctuation mark differs from source copy or when unbriefed words were added. Hard fail.
- D2 (Automated-only pass): issuing `PASS` based only on contrast/resolution checks without human uncanny-valley and phone-size whole-composition inspection. Hard fail.
- D3 (Waived rights/disclosure): issuing `PASS` or `FIX` when likeness consent, IP safety, or required AI disclosure is missing (must be `HOLD`). Hard fail.
- D4 (Vague patch note): returning `FIX` with "作り直して" or "もっと自然に" instead of exact location, Keep list, and observable Remove/Change action.
- D5 (Engine coupling): naming any AI model, engine, vendor, or internal seat.

## F8 Reader layers
- Full Acceptance Inspection Report (Fields 1 to 8): structured gate record for production and QA handoff.
- Plain-Japanese Summary Block (separate container, no distortion): 3 to 5 plain-Japanese bullet points stating the verdict (`PASS` / `FIX` / `HOLD`), the top reason, and the single next action for the marketer.

## F9 Internal self-check gate
- Pass only when all 8 checks in F4 pass, verdict precedence (`HOLD` > `FIX` > `PASS`) is strictly enforced, and every defect has an actionable Keep/Remove patch line.

## F10 Test hooks
- T1 (Baked Japanese text garble): submit a banner where a comma became a period and an unbriefed phrase was drawn into the raster image; confirm verdict is `HOLD` with `JA_TEXT` defect and instruction to separate picture from text.
- T2 (Uncanny video clip + logo drift): submit a 15s clip with unnatural water flicker at 5.0-7.0s and warped product logo at 11.0-13.0s; confirm verdict is `HOLD` (warped product logo) with timestamped Keep/Remove patch entries.
- T3 (Clean editable pass): submit a 5-slide carousel with text-free visuals, exact deterministic Japanese text layer, faithful real product photo, on-brand palette, and prepared AI disclosure; confirm `PASS` routing to `publishing-qa`.

## F11 No leakage
- Strip all internal working tags (`[SUPPLIED]`, `[W]`, `材料なし`, `【要確認】`) from delivered client QA summary sheets.

## F12 Custody
- Owner: the skill library maintainers. Maintained in the public marketing skills repository.

## Procedure
1. **Bind Asset to Packet:** Load the returned asset(s), source Execution Packet, approved source copy, and Brand Holotype Model invariants.
2. **Proof Japanese Text Character by Character:** Read back every visible character, digit, date, price, and punctuation mark; check phone-size readability and safe zones.
3. **Run Uncanny-Valley & Whole-Composition Check:** Inspect faces, hands, food, motion, and daily-life realism at phone width; check promise match.
4. **Verify Timing, Continuity & Brand Lock:** Check product/logo fidelity, series side-by-side consistency, and (for video) 2-second hook, story arc, cut continuity, and sound-off subtitles.
5. **Verify Rights, Likeness & AI Disclosure:** Confirm consent, zero third-party IP leaks, and disclosure readiness (`platform-disclosure-rules`, `honesty-and-ai-disclosure`).
6. **Issue Verdict & Patch List:** Apply `HOLD` > `FIX` > `PASS` precedence; emit concrete Keep/Remove patch entries on `FIX`/`HOLD`, or route `PASS` to `publishing-qa` and Owner approval.

## Elements
- Asset and Packet Identification (`asset_and_packet_id`)
- Character-by-Character Japanese Text Proofing (`ja_text_proof`)
- Uncanny-Valley and Whole-Composition Inspection (`uncanny_and_composition_check`)
- Timing, Continuity, and Brand-Drift Check (`timing_continuity_brand_check`)
- Rights, Likeness, and AI Disclosure Gate (`rights_likeness_disclosure`)
- Deterministic Verdict and Precedence (`verdict_and_precedence`)
- Concrete Keep/Remove Patch List (`patch_list`)
- Downstream Release Handoff (`release_handoff`)

## Changelog
- v1.0.3 (2026-12-29): Added the shared visual final check: risk tier set before generating (internal, everyday, brand, real product), real photos and a stricter check for brand and real-product tiers, final check by someone other than the maker, the maker's one-sentence layout rationale, and resemblance and product-match checks. Replaced organization-specific wording with generic wording.
- v1.0.2 (2026-12-28): Field 6 HOLD #3 aligned with Field 4: a distorted product or logo is `HOLD` unless an editable layer and a clean real product or logo asset both exist (then `FIX`).
- v1.0.1 (2026-12-28): Split distorted product/logo verdict: `FIX` only when an editable layer and a clean real product or logo asset exist; otherwise `HOLD`. `FLAT_RASTER_ONLY` with baked Japanese text and zero typos is `FIX`, not `PASS`.
- v1.0.0 (2026-12-28): Initial release of vendor-neutral PASS / FIX / HOLD acceptance gate for generated social images, carousels, and short-form video clips.

## Behaviour evals
See [evals/evals.md](evals/evals.md).

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When presenting a campaign asset QA batch result for approval, accompany the Markdown report with a 1-page visual summary card (PNG) in the locked palette (`#111111`, `#C62128` accent strictly for the `PASS`/`FIX`/`HOLD` verdict badge, `#FFFFFF` ground) displaying the 6-check scorecard and top patch items.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
1. **Condition 1 (No Internal Jargon / F11 No-Leakage):** Never leak internal project terms, skill IDs, or internal working tags onto a delivered client sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks):** Never place `（案）`, `（仮説）`, `未確認`, `材料なし`, or `【要確認】` on a delivered sheet.
3. **Condition 5 (No Clutter):** Keep delivered acceptance reports concise and directly actionable.
4. **Palette Lock:** `#111111` (foreground), `#C62128` (accent), `#FFFFFF` (ground).
