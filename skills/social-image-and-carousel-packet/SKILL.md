---
name: social-image-and-carousel-packet
version: "1.1.3"
description: " Enforces Separate Picture from Text (never bake Japanese text into raster images; deterministic real-text layer + character-by-character proofing), phone-size readability checks, and Brand Visual Lock to prevent tone-and-manner collapse and uncanny food/product drift. Use when preparing social banners, images, carousels, covers or thumbnails."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).
[Ads](../../docs/ad-models.md)

# Social Image and Carousel Packet (Banners, Single Images, Carousels, Covers & Thumbnails)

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
- The social banner, image, carousel, cover, or thumbnail brief, the source text, and the brand visual lock.

**Outputs**
- A packet that keeps the picture separate from the text, with phone-size readability checks.

**Failure behaviour**
- Japanese text baked into the raster image fails.
- If the brand visual lock is missing, hold.
- Text that is not readable at phone size fails.

## F1 Header block
Skill: Social Image and Carousel Packet (Banners, Single Images, Carousels, Covers & Thumbnails) | Slug: social-image-and-carousel-packet | Author credit: social-image-and-carousel-packet, in the exact credit line at F3 | Skill version: v1.1.3 (2026-12-29) | Scope: Track B visual execution for Chain C5 Stage 6 (Production, beside `headers-thumbnails-social-cards`) and Chain C6 Stage 9 (Organic social visuals), taking locked brand inputs from Chain C2 Stage 5 (`brand-holotype`, Brand Holotype Model) and adhering to `social-execution-packet-spec`.
Scope statement: this skill produces a complete, vendor-neutral visual Execution Packet for social banners, single images, multi-slide carousels and swipe-picture sequences, vertical Story/Reel cover images, and short-video thumbnails. It is strictly model-agnostic and tool-agnostic: it outputs structured visual briefs, fixed template slots, and deterministic Japanese text layers that work with any image generator or layout tool the marketer already uses. It never renders pixels itself, never names AI models or design vendors, and never instructs an image generator to bake Japanese text into raster pixels. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [W] Social Execution Output Skills Audit (2026-12-28) and Japanese Practitioner AI Social Output Quality Gaps Research (2026-12-28).
- Practitioner evidence addressed:
  1. Asking image generators to draw Japanese text causes broken glyphs, altered numbers/punctuation (such as commas turning into periods), and unbriefed added wording; over 70% of first-pass text-baked diagrams fail review. Separating picture from text eliminates garbled-text rework.
  2. Fully generated food, products, and generic stock-like thumbnails trigger audience revulsion ("不自然で気持ち悪い", "みんな同じ") and tone-and-manner collapse (トンマナ崩壊).
  3. Passing element-level metrics (contrast, font size) does not guarantee whole-composition quality at smartphone width; thumbnails must also match the content promise.
- Evidence labels (working record only): [SUPPLIED] Brand Holotype Model visual/positioning record, approved source copy, real product/brand reference photos, locked template specs; [W] carousel sequencing, text-separation protocol, phone-size check, and brand visual lock.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Format, Placement, and Asset Inventory (`format_and_placement`):
- Deliverable type: `banner`, `single_image`, `carousel_swipe`, `story_reel_cover`, or `short_video_thumbnail`.
- Target platform(s), aspect ratio (`1:1`, `4:5`, `9:16`, `16:9`), pixel dimensions, slide count (size carousels to the message and platform limit), and editable-source requirement (keep text, logo, and colour layers editable so a one-word change never triggers image regeneration).

Field 2. Brand Visual Lock ("Preventing トンマナ崩壊 & Product Drift") (`brand_visual_lock`):
- Check every category below for locked invariants drawn from `brand-holotype` (Brand Holotype Model) and corporate guidelines:
  1. **Palette & Colour Role Lock:** exact ground, primary text, and single accent colour roles (zero drift toward generic saturated AI stock palettes).
  2. **Product, Packaging, & Logo Lock:** real product photo and vector logo MUST be composited deterministically; never let a generator redraw packaging, labels, food close-ups, or logos.
  3. **Human-Owned Template Lock:** fix margins, typography hierarchy, grid alignment, and recurring header/footer anchors across the series; name the exact variable slots (subject image, headline, body line) that swap per post.
  4. **Photographic Realism / Uncanny-Food Guard:** state explicitly which shots MUST use real photography (food, actual products, real staff/customers) vs. where clean generated backgrounds or abstract metaphors are allowed.
  5. **Series Side-by-Side Consistency Rule:** new assets must be reviewed side by side against the previous 3 to 6 published posts for colour, light, material, composition, and attitude.

Field 3. Separate Picture from Text Protocol (Hard Gate) (`picture_text_separation`):
- **Step A (Text-Free Picture Layer):** Specify the background or visual subject with an explicit negative constraint: **zero text, zero letters, zero numbers, zero logos, zero watermarks inside the generated picture**. Reserve clean, low-clutter negative space where Japanese text will sit.
- **Step B (Deterministic Real-Text Layer):** Specify exact Japanese text strings, line breaks, font weight/size hierarchy, and safe-zone coordinates to be placed as real editable text in a layout step.
- **Step C (Character-by-Character Proofing Table):** Provide a 1-to-1 proofing table listing every headline, subhead, number, date, price, unit, and punctuation mark from the source copy so the marketer verifies zero garbling, zero dropped digits, and zero unbriefed added words before release.

Field 4. Observable-Terms Visual Brief (`observable_visual_brief`):
- Written strictly in observable conditions (no standalone abstract adjectives):
  - Subject and physical state (avoiding fragile close-ups of hands, small text, or glossy synthetic food).
  - Composition, focal point, and exact negative-space zone for text overlay.
  - Lighting direction, colour temperature, and material/texture.
  - Real reference asset list (product photo, real scene frame, brand colour swatch).
- For thumbnails and social cards: require at least **one real asset or authentic content frame** (where available) to break the uniform "量産型AIサムネ" look, and lock a **Promise-Match Check** confirming the thumbnail headline/visual does not exaggerate beyond the actual post or video.

Field 5. Carousel / Swipe Sequence Plan (when `carousel_swipe`, else mark N/A) (`carousel_sequence`):
- Fix message, slide order, and one-line takeaway BEFORE writing slide copy.
- Slide-by-slide table:
  - **Slide 1 (Hook Cover):** stops the scroll with one clear promise and strong visual focal point; readable at small feed/grid size.
  - **Slides 2 to N-1 (Progression):** ONE idea or verified fact per slide (max 30 to 50 Japanese characters of main copy per slide to prevent text-heavy skip); zero added impressions or quotes beyond source material (Facts-First rule).
  - **Final Slide (Takeaway & Action):** concise summary + single clear action (save, check profile, read full article).
- Explicit visual progression note (how each slide signals swipe continuity without cluttering the locked template).

Field 6. Phone-Size Readability and Safe-Zone Check (`phone_readability_and_safe_zones`):
- Safe-zone diagram in plain text/percentages: keep critical text and focal subjects clear of platform UI overlays (e.g., for `9:16` Story/Reel covers: top 14%, bottom 22%, right 15%; for `4:5` grid thumbnails: verify the central `1:1` crop holds the complete headline and focal subject).
- Smartphone-width glance test (320px to 390px viewport):
  1. Can the main headline be read in under 2 seconds at actual phone size without pinching to zoom?
  2. Does the whole composition feel natural and on-brand at a glance (not just passing individual contrast checks)?
  3. Are numbers, prices, and dates visually unmistakable?

Field 7. Retake Criteria and Chain Handoff (`retake_and_handoff`):
- Concrete keep/remove single-weakest-point retake template (inherited from `social-execution-packet-spec`): name the exact slide/zone, Keep list, and single observable variable to change.
- Downstream handoff: `generated-asset-acceptance-check` (character-by-character JA text proof, uncanny-valley check, brand visual lock check, AI disclosure) -> `platform-disclosure-rules` -> `honesty-and-ai-disclosure` -> `publishing-qa` -> Owner approval.
- Companion copy handoff: link to `social-native-post-and-caption-writing` for matching caption copy.

Credit line (verbatim at bottom of working record):
`Source: Social Image and Carousel Packet (v1.0.4) | Track B Execution Output`
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Separate Picture from Text enforced (zero Japanese text baked into raster generation; real editable text layer specified)?
2. Character-by-character proofing table included for every Japanese string, number, date, and price?
3. Brand Visual Lock specifies all relevant invariants including real product/logo compositing and uncanny-food/product guard?
4. Visual brief written in observable conditions (zero standalone abstract adjectives)?
5. Phone-size readability check and platform UI safe zones (including 1:1 grid crop for 4:5/9:16 covers) explicitly specified?
6. For carousels, message and slide order fixed first with one fact per slide and zero added wording?
7. Strictly model-agnostic and tool-agnostic (zero AI model, image engine, design vendor, or seat names)?
8. Zero em dashes (U+2014) or horizontal bars (U+2015), and Brand Holotype Model written in full?

## F5 Exclusions
- Does not render images, write engine-specific prompt syntax, or recommend design software.
- Does not write long-form captions or multi-platform copy sets (handled by `social-native-post-and-caption-writing`).
- Does not build video shot sheets (handled by `short-form-vertical-video-packet`).
- Does not execute post-generation asset QA (handled by `generated-asset-acceptance-check`).

## F6 No additions rule
- Never add promotional claims, prices, dates, or customer quotes onto slides or banners that are absent from the approved source copy.

## F7 Deviation classes
- D1 (Baked Japanese text): instructing an image engine to render Japanese copy, prices, or dates as raster pixels. Hard fail.
- D2 (Uncanny product/food substitution): allowing a generator to redraw the real product, logo, or appetizing food close-up instead of compositing real photography. Hard fail.
- D3 (Tone-and-manner collapse): omitting Brand Visual Lock invariants or fixed human-owned template slots across a series.
- D4 (Phone-size failure): packing dense body text onto slides or placing key text inside platform UI overlay zones or outside the 1:1 grid crop.
- D5 (Engine coupling): naming any image model, design vendor, or internal seat.

## F8 Reader layers
- Full Visual Execution Packet (Fields 1 to 7): ready for image generation (text-free layer) and deterministic layout assembly.
- Plain-Japanese Summary Block (separate container, no distortion): concise bullet points summarizing the asset format, what stays real vs. generated, and the exact text-proofing and phone-size checks before release.

## F9 Internal self-check gate
- Pass only when all 8 checks in F4 pass, every slide/text string is traceable to source copy, and safe zones plus Brand Visual Lock are complete.

## F10 Test hooks
- T1 (Text-separation test): request a Japanese promotional banner with date and price; confirm Step A specifies a text-free visual with negative space, Step B specifies deterministic real text, and Step C provides the exact character-by-character proofing table.
- T2 (Carousel test): supply a 5-point verified article; confirm a 6-slide carousel (Hook -> 4 single-fact slides -> Takeaway/CTA) with zero added impressions and locked template slots.
- T3 (Thumbnail promise & real-asset test): request a short-video thumbnail; confirm one real frame/asset is specified, hype is stripped to match content promise, and 320px phone readability is verified.

## F11 No leakage
- Strip all internal working tags (`[SUPPLIED]`, `[W]`, `材料なし`, `【要確認】`) from delivered visual brief sheets.

## F12 Custody
- Owner: the skill library maintainers. Maintained in the public marketing skills repository.

## Procedure
1. **Lock Format & Brand Invariants:** First run the written brand sheet check in Required Evidence Inputs and stop if it returns `HOLD: Research Required`. Confirm deliverable type, aspect ratio, dimensions, and all relevant Brand Visual Lock invariants from `brand-holotype` (Brand Holotype Model). Decide real-capture vs. generated elements. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. **Sequence Message First (for Carousels/Covers):** Fix the core promise, slide order, and one verified takeaway per slide before writing visual directions.
3. **Split Picture from Text:** Write the observable-terms brief for the text-free visual layer with reserved negative space, then specify the deterministic real-text layer separately.
4. **Build Proofing & Safe-Zone Checks:** Generate the character-by-character Japanese proofing table, safe-zone margins (including 1:1 crop check), and phone-width glance test.
5. **Attach Retake & QA Handoff:** Include single-weakest-point retake rules and route returned assets to `generated-asset-acceptance-check`.

## Elements
- Format, Placement, and Asset Inventory (`format_and_placement`)
- Brand Visual Lock (`brand_visual_lock`)
- Separate Picture from Text Protocol (`picture_text_separation`)
- Observable-Terms Visual Brief (`observable_visual_brief`)
- Carousel / Swipe Sequence Plan (`carousel_sequence`)
- Phone-Size Readability and Safe-Zone Check (`phone_readability_and_safe_zones`)
- Retake Criteria and Chain Handoff (`retake_and_handoff`)

## Changelog
- v1.0.1 (2026-12-28): Aligned the 9:16 bottom safe zone to 22% so Story/Reel covers and short-form vertical video frames share one margin.
- v1.0.0 (2026-12-28): Initial release of vendor-neutral social image, banner, carousel, cover, and thumbnail Execution Packet skill.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When presenting a campaign visual series or carousel plan for approval, accompany the Markdown packet with a 1-page visual summary card (PNG) in this run’s theme (`ink`, `accent`, `bg`) showing the Brand Visual Lock (all applicable items), slide/asset map, and safe-zone/proofing gate.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
1. **Condition 1 (No Internal Jargon / F11 No-Leakage):** Never leak internal project terms, skill IDs, or working tags onto a delivered sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks):** Never place `（案）`, `（仮説）`, `未確認`, `材料なし`, or `【要確認】` on a delivered sheet.
3. **Condition 5 (No Clutter):** Keep delivered sheets strictly to the visual brief, text layer, and proofing table.
4. Apply the [theme rules](../../templates/theme.md) per run. Explain the design. Only grayscale by default. Keep logos independent.

## Required Evidence Inputs
Before building a visual Execution Packet, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Approved source copy and verified claim sheet:** exact Japanese headlines, body points, numbers, and dates traceable to an approved source draft.
2. **Locked Brand Holotype Model and palette specification:** run-specific ground (`bg`), foreground (`ink`), single accent (`accent`), typography hierarchy, and real product/logo asset references.
   - **Whose values:** read the ground, foreground, accent and type from the written brand sheet of the brand this packet is for.
   - **Objective:** Every social image, carousel, cover, or thumbnail a reader sees is recognizably on-brand from the first version.
   - **Why It Matters:** Drafts made without a written brand sheet come out generic and off-brand, and have to be redone.
   - **Guiding Principle:** Before choosing brand visual lock invariants or writing any visual direction or text layer, read the written Brand Holotype Model sheet, as defined by [brand-holotype](../brand-holotype/SKILL.md), or an equivalent written brand sheet supplied by the brand owner, and confirm that it contains voice, visual identity, do's and don'ts, and target. A blank field, a placeholder, or an oral description counts as missing. If the sheet is absent or any field is missing, stop and return `HOLD: Research Required`, name every missing field, and point to `brand-holotype` to build or complete the sheet. Do not infer missing brand decisions from the approved source copy or from product photos alone. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
3. **Live visible-area measurement and live-render verification:** before designing any platform visual, measure each platform's actual visible area on the live rendered page at desktop and mobile widths (visible width/height, safe zone vs. upload canvas, measured date, live source URL). Help-page upload sizes are inputs, never proof. Verify the final asset on the live page with desktop and mobile screenshots before the non-maker final check (`generated-asset-acceptance-check`).

If any required input is missing or stale, stop and return **`HOLD: Research Required`** naming the missing asset or spec before drafting the packet. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Must-Follow Card 1 Promise, Uniform Anatomy, and 4-Card Teardown Specimen (v1.0.2, 2026-12-28)
1. **Card 1 Deliverable-Promise Title:**
   - Card 1 MUST carry a **6-to-12 full-width character bold Japanese headline** paired with a **1-line concrete asset subtitle** naming the exact deliverable (checklist, teardown, matrix, or worksheet) rather than an abstract essay title.
2. **Uniform Card Anatomy and Dual-Coded Spatial Layout:**
   - **Zero text walls:** pair every diagram or spatial structure with concise plain-Japanese labels (dual coding) inside the run-specific theme.
   - **Recurring series stamps (from Card 2 onward):** stamp account handle (locked brand handle from the Brand Voice & House Style slot) top-left, series code top-right, and page number (`1 / N`, `2 / N`, ...) bottom-right inside consistent template margins.
   - **Audience fit:** check specimen examples and visual comparisons (headlines, LP hero blocks, Brand Holotype Model sheets) against the brief’s verified audience and task. Flag mismatches.
3. **4-Card `1536 x 2048` Teardown Specimen Blueprint:**
   - Size the packet to the task and platform. Combine or split these functions as needed. For a requested four-card vertical teardown (`1536 x 2048`, 3:4 portrait), use:
     - **Card 1:** Hook + 6-to-12 char deliverable-promise title + 1-line asset subtitle.
     - **Card 2:** Core constraint or diagnostic problem structure (visual diagram + short JA labels).
     - **Card 3:** Underlying mechanism or framework breakdown (filled Brand Holotype Model or structural comparison; zero text wall).
     - **Card 4:** actionable takeaway for the intended reader + calm attribution line (zero bare external URL baked into the image).
4. **When this section applies:** use the card count, size, title form, audience lock and card order above only for a teaching carousel aimed at marketers. For any other offer or reader, first set the change this piece must cause and what the reader needs to see for it, then set card count, order, title and closing action from that, from the placement's current specification, and from strong examples found in the offer's own category; draw examples from that reader's world.

## Changelog
- v1.1.0 (2026-12-29): Required live visible-area measurement and desktop/mobile live-render verification before final check; help-page sizes are inputs, never proof.
- v1.0.4 (2026-12-29): Required a written brand sheet before generating creative; neutralized organization wording.
- v1.0.2 (2026-12-28): Added Required Evidence Inputs, Card 1 title/subtitle, uniform stamps, and 4-card blueprint.
