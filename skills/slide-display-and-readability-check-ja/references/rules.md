# Rules and Governance (F4-F12) - slide-display-and-readability-check-ja

> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

Moved verbatim from `SKILL.md` under progressive disclosure (zero rules removed).

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SV1. Does Field 1 lock deck format, brand/palette, one-sentence promise, governing contrast, and full-deck image render status?
- SV1b. Do the colors, font and style match their stated basis in brand goals and strategy, existing identity or user input? Verify that unsupported roles use only neutral grayscale and logos are independent of slide themes.
- SV2. Does Field 2 map `強 / 中 / 静` page rhythm across every slide, check the never-two-consecutive-`強` rule, and audit the one-hero and anti-small-gray-text rules?
- SV3. Does Field 3 explicitly verify Japanese font stack, font-substitution slack (~10%), minimum sizes, weights, and contrast?
- SV4. Does Field 4 inspect rendered images against all 14 defect classes, checking overflow/clipping first and number-unit splits explicitly?
- SV5. Does Field 5 log every fix -> re-render -> re-inspect pass until 0 critical defects remain?
- SV6. Does Field 6 score all 6 dimensions on the 30-point rubric (>= 27/30, no dimension < 4/5, at least three at 5/5)?
- SV7. Does Field 7 block `PASS` whenever rendered images were not inspected, and end with the exact credit line?

## F5 Exclusions
Building slide decks before locking the one-page text persuasion flow (enforce `ficc-one-page-memo` Text-First Slide Gate first); certifying visual QA solely from PPTX XML, Markdown, or HTML code without inspecting rendered slide images; verifying external business claims (use `fact-checking-ja`); installing or coupling to vendor-specific slide SaaS plugins; sending or presenting the deck on the user's behalf.

## F6 No additions rule
Only the F3 output in F8 layers. No generic design theory essays or unsolicited rewrites of unrelated decks.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Slide-QA-specific: D9 binds on F5; D10 and D11 on the seven fields; D17 on claiming visual pass without rendered-image proof; D19 on every slide number and defect location.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: QA verdict + score, critical visual defects fixed or remaining, today's decision, at most 2 numbers), layer 2 (Fields 1 to 7 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before handoff; record with build; a failed gate never advances to release.

## F10 Test hooks
- T1: Inspect a 10-slide Japanese deck with three consecutive `強` slides, `26` / `億円` split across lines, and 18px gray card descriptions -> confirm Field 2 flags rhythm + small-gray-text, Field 4 catches the unit split, and Field 7 returns `REWORK - RE-RENDER REQUIRED` until re-rendered clean.
- T2: Inspect a deck where only PPTX text was supplied with zero rendered PNGs -> confirm Field 1 marks `RENDER_PENDING` and Field 7 issues `BLOCKED - IMAGES NOT RENDERED`.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Current version v1.1.2 (2026-12-30, verifies the run theme). Previous version v1.0.6 (2026-12-29; removed the hardcoded palette fallback and returns `HOLD: Brand Palette Missing` when the `Brand Voice & House Style` slot omits a palette). Previous version v1.0.5 (2026-12-29; replaced brand-specific names with generic wording). Previous version v1.0.4 (2026-12-29; routed QA failures to the delete and rebuild rule). Previous version v1.0.3 (2026-12-29; added cross-reference to `diagram-and-chart-review-ja` for diagrams and charts on slides, and removed an internal skill reference from Skills Executed for the public repo boundary). Previous version v1.0.1 (2026-12-28; removed external AI vendor repository name from Apache-2.0 `pptx` QA attribution for strict model/vendor agnosticism, `C16-V1-001`). Initial release v1.0.0 (2026-12-28).

## Skills Executed
- Progressive-disclosure companion file for `slide-display-and-readability-check-ja` v1.1.0.
