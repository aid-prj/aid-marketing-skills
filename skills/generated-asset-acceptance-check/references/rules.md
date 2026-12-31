
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill: Generated Asset Acceptance Check (PASS / FIX / HOLD Pre-Release Gate) | Slug: generated-asset-acceptance-check | Author credit: generated-asset-acceptance-check, in the exact credit line at F3 | Skill version: v1.0.7 (2026-12-29) | Scope: Acceptance gate for Chain C5 Stage 6 (finished-form check) and Stage 8 (pre-launch gate), and Chain C6 Stage 9 (before disclosure checks and owner approval), checking returned assets against `social-execution-packet-spec`, `social-image-and-carousel-packet`, and `short-form-vertical-video-packet`.
Scope statement: this skill inspects returned images, banners, carousels, covers, thumbnails, and short-form vertical video clips against their source Execution Packet and issues a single deterministic verdict: `PASS`, `FIX`, or `HOLD`. It is strictly model-agnostic and tool-agnostic, evaluating the returned asset and its editable text/layout layers regardless of the engine or production workflow. It requires human whole-composition judgment alongside structured checks, because automated checks (font size, contrast) can pass an unusable or uncanny asset. It does not regenerate assets itself and does not replace legal counsel or final `publishing-qa`. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## Shared Visual Final Check (v1.0.3, 2026-12-29)
This check applies to every generated or edited visual asset, including one-off visuals outside the numbered chains (profile headers, banners, covers, avatars), and adds to Fields 3 to 6 without replacing them.

- **Objective:** a visual reaches readers only after someone other than its maker has checked it, at a strictness set by how far a failure would spread.
- **Why It Matters:** makers often miss detail errors, and a single inspection standard ignores the difference between an internal rough and a brand or product image.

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
The tiers are set by one question: how far would harm spread if this asset were wrong? When an asset fits more than one tier, use the strictest. When it fits none, answer that question for this business, its rules and the people shown or affected, and use the tier whose check is strict enough.

### Stricter check for brand and real-product tiers
- Any product, packaging, or logo shown is the real photo, composited as `social-image-and-carousel-packet` requires, not a generated redraw.
- Product and logo fidelity is checked as Field 4 states; in addition, the image shows nothing the real product lacks, such as an added ingredient, part, label, or feature.
- The side-by-side check against the approved master from `brand-visual-lock-and-series-consistency` is attached when the asset is a version in a series.

### Non-maker final check
- The final check is done by a person who did not make the asset. Record both maker identity and final checker identity and confirm they differ. A maker self-check or self-score never counts as the final check, and the asset stays unreleased.
- Where the maker works alone, ask someone outside the making of it to view it cold, and record who they are. A separate AI review may add findings but does not replace that person.

### Layout rationale
- The maker writes one sentence explaining why the layout serves the objective in the asset's STAC Objective Record. If the maker cannot write it, the asset returns for review.

### Resemblance and product match
- Check whether the asset resembles existing works, in addition to the third-party IP and trademark check in Field 5. A resemblance that could draw criticism is `HOLD` for owner review, even when rights are cleared.
- Real-person likeness is checked as Field 5 states.
- Check that the image matches the real product, as Field 4 states and as the stricter check above adds for brand and real-product tiers.

### Live-render verification
- For platform visuals (profile headers, banners, covers, thumbnails, social cards), before the final check the checker views the final asset on the live rendered page (or a live-page composite built from measured live screenshots) at desktop and mobile widths, confirming no clipping or UI overlap. Help-page upload sizes are inputs, never proof. Missing live-render verification is `HOLD`.

### Record
Add to the acceptance report: risk tier and when it was set; maker identity, final checker identity, and confirmation they differ; maker's one-sentence layout rationale; resemblance result; product match result; and desktop/mobile live-render verification evidence for platform visuals.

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

## Elements
Fields 1 to 8 in F3: `asset_and_packet_id`, `ja_text_proof`, `uncanny_and_composition_check`, `timing_continuity_brand_check`, `rights_likeness_disclosure`, `verdict_and_precedence`, `patch_list`, `release_handoff`.

## Behaviour evals
See [evals/evals.md](../evals/evals.md).

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When presenting a campaign asset QA batch result for approval, accompany the Markdown report with a 1-page visual summary card (PNG) in this run’s theme (`ink`, `accent` strictly for the `PASS`/`FIX`/`HOLD` verdict badge, `bg`) displaying the 6-check scorecard and top patch items.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
1. **Condition 1 (No Internal Jargon / F11 No-Leakage):** Never leak internal project terms, skill IDs, or internal working tags onto a delivered client sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks):** Never place `（案）`, `（仮説）`, `未確認`, `材料なし`, or `【要確認】` on a delivered sheet.
3. **Condition 5 (No Clutter):** Keep delivered acceptance reports concise and directly actionable.
4. **Design:** Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.
