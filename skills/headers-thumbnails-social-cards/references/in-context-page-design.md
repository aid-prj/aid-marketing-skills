# In-Context Page Design and Verification Stage (Layer 1 — Brand-Agnostic)

## Objective
Ensure profile headers and banners read as native parts of the live page around them—aligned to real page grid lines and proportioned below the profile name in on-screen visual weight—rather than oversized standalone graphics pasted onto the screen.

## Why It Matters
Designing and reviewing a banner on a standalone canvas ignores platform CSS cropping (`object-fit: cover`), responsive viewport scaling, and surrounding typography (profile name, handle, bio, avatar). Banners that look balanced on a standalone image file routinely render 2x–4x larger than the page's own headings and float unaligned to page columns once uploaded.

## Mandatory 6-Step Stage
1. **Live page capture:** Capture real live screenshots of the target profile page (logged-out where possible) via headless browser automation across desktop widths (e.g. 1280, 1440, laptop full-screen, 1920) and mobile (390).
2. **Page geometry measurement:** Measure rendered banner box, avatar position/size, profile name font size/weight and x-coordinate, bio font size and x-coordinate, and canvas-to-screen scale factor. Store measurements with an ISO capture date.
3. **Page-derived grid and scale:** Derive horizontal alignment lines from real page edges (content-column left edge, avatar edge/centre, bio start) and derive banner type scale from on-screen rendered pixels relative to the profile name and bio—never from "largest that fits" on the standalone canvas.
4. **Candidate in-page composites:** Render at least 3 distinct `(scale, alignment)` candidates and composite them directly into the real live page screenshots at every target viewport.
5. **Composite-only non-maker review:** An independent non-maker reviewer judges only the full in-page composites, never standalone banner files.
6. **Mechanical release gate:** Refuse release automatically if any required viewport screenshot, dated geometry token, candidate composite, final in-page composite, or composite-only non-maker verdict is missing.
