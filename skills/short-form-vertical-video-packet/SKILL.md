---
name: short-form-vertical-video-packet
version: "1.0.4"
description: " Locks the first-2-second hook, builds a real story arc so clips are not pretty footage with no narrative, times every beat with start/end states, enforces on-screen Japanese text safe zones and sound-off subtitle pacing, locks voice/sound and product/logo continuity across cuts, and outputs concrete keep/remove retake criteria. Use when planning a short vertical video for Reels, TikTok or Shorts."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).
For ads, apply [model and connection rules](../../docs/ad-models.md) outside the neutral packet before generation, retries or acceptance.

# Short-Form Vertical Video Packet (6-30s 9:16 Hook, Story Arc, Beats & Continuity)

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
Skill: Short-Form Vertical Video Packet (6-30s 9:16 Hook, Story Arc, Beats & Continuity) | Slug: short-form-vertical-video-packet | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28) | Scope: Track C short-form vertical video execution for Chain C5 Stages 4 to 6 (after `communication-design-for-video`, `product-video-plan`, and `storyboard-and-shot-list`, which are existing upstream input skills; listing them in the chain router is maintained separately and does not change this input contract) and Chain C6 Stage 9 (organic short vertical video), adhering to `social-execution-packet-spec`.
Scope statement: this skill produces a generation-ready, vendor-neutral Execution Packet for 6 to 30 second `9:16` vertical videos (Reels, TikTok, YouTube Shorts, and short corporate/PR clips). It is strictly model-agnostic and tool-agnostic: it writes the script, first-2-second hook, narrative arc, timed beat sheet, continuity lock list, Japanese text safe zones, sound-off subtitle pacing, voice/sound direction, and concrete retake criteria in plain structured fields that any video engine or shooting/editing team can execute via an optional external adapter note. It never names AI video models, voice vendors, or editing apps, and never outputs engine-specific reference-tag syntax. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Social Execution Output Skills Audit (2026-12-28) and Japanese Practitioner AI Social Output Quality Gaps Research (2026-12-28).
- Practitioner evidence addressed:
  1. Viewers decide whether to keep watching in the first 1 to 2 seconds based on the script and opening hook, not raw picture quality ("再生を分けているのは台本、とくに最初の2秒").
  2. Generated clips frequently fail because they are pretty footage with no narrative structure ("画質ではなく「番組になっていない」").
  3. Product shape, logo, colour, or character identity drifts between cuts; uncanny motion (water, hands, faces) breaks trust; uniform cut and subtitle rhythm feels mechanical.
  4. Vague retake notes ("もっと高級感を") trap teams in endless regeneration loops instead of fixing the single weakest timestamp.
- Evidence labels (working record only): [SUPPLIED] Brand Holotype Model guardrails, approved source brief/article, verified product facts, real product/logo/spokesperson reference assets; [Local] 6-30s story-arc structure, beat timing, continuity lock, safe zones, and retake protocol.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Video Envelope and Hybrid Capture Decision (`video_envelope_and_capture`):
- Platform(s) (Reels, TikTok, Shorts), aspect ratio (`9:16`, `1080x1920` target), total target duration (6 to 30 seconds; state exact length and note clip-segment sweet spot of roughly 6 to 10 seconds per continuous shot to reduce unplanned cuts and drift), campaign goal, and audience.
- **Hybrid Real-vs-Generated Decision:** explicitly declare whether the human spokesperson/performer whom viewers identify with, the real product, and the exact logo are filmed/composited for real, reserving generation strictly for backgrounds, conceptual metaphors, or non-product atmospheric B-roll.

Field 2. First-2-Second Hook Lock (`first_two_second_hook`):
- MUST be locked BEFORE any shot generation or filming:
  1. **0.0s to 2.0s Visual Action:** exact opening frame and motion that stops the thumb (never open with a static logo card, slow fade-in, or generic product/price slide).
  2. **0.0s to 2.0s Spoken / On-Screen Hook Line:** exact Japanese hook (max 12 to 18 characters on screen) stating the tension, contrast, or specific problem.
  3. **Promise Match:** confirm the hook promise is paid off before the end of the clip (zero clickbait).

Field 3. Story Arc ("番組になっている" Narrative Spine) (`story_arc`):
- Prevents "pretty footage with no story" by locking a 4-part micro-program structure sized to the chosen duration:
  1. **Hook (0-2s):** concrete tension, lived problem, or surprising verified fact.
  2. **Setup / Turn (2-10s):** why the usual approach fails or what actually happens in real life (15-second curiosity hold for 20-30s clips).
  3. **Payoff / Proof (10-22s):** observable demonstration, concrete number, or real-world shift.
  4. **Reason to Save & End Card (final 3-5s):** one memorable takeaway + single low-friction next action.

Field 4. Timed Beat Sheet and Shot List (`timed_beat_sheet`):
- Table with one row per beat/cut:
  - `Beat #` and exact `Timestamp` (e.g., `0.0-2.0s`, `2.0-5.5s`, `5.5-9.0s`; intentionally **varied cut lengths** to avoid uniform mechanical pacing).
  - `Start State -> End State` (explicit visual beginning and end of each shot so motion is grounded).
  - `Observable Visual Direction` (subject, framing, light, palette, material, camera move; zero standalone abstract adjectives; explicitly keep fragile details such as hands, small text, water surfaces, and food close-ups out of generated close-ups).
  - `Capture Mode` (`REAL_CAPTURE`, `GENERATED_BG`, or `COMPOSITED_OVERLAY`).

Field 5. Product, Logo, and Character Continuity Lock Across Cuts (`continuity_lock`):
- 3 to 5 non-negotiable invariants carried across every cut from `brand-holotype` (Brand Holotype Model):
  1. **Product geometry, colour, and label:** exact real-product reference; never redraw product shape between scenes.
  2. **Logo placement and lockup:** composited deterministically in post-layout, never generated inside footage.
  3. **Character / spokesperson consistency:** locked wardrobe, lighting direction, and identity (real capture preferred for lead human).
  4. **Colour & lighting continuity:** consistent colour temperature and daily-life realism across cuts ("生活感から浮いていないか").

Field 6. On-Screen Japanese Text Safe Zones and Subtitle Pacing (`text_safe_zones_and_subtitles`):
- **Separate Picture from Text (Video Rule):** never ask a video engine to render small Japanese body text, numbers, prices, or logos inside generated frames. Composite all Japanese telops, titles, and end-card copy deterministically as editable text layers in the edit step.
- **9:16 Safe Zones:** keep all telops, subtitles, and logos strictly inside the safe box: clear of top 14% (status/tabs), bottom 22% (caption/username/audio bar), and right 15% (like/comment/share buttons).
- **Sound-Off Subtitle Pacing:**
  - Timed subtitle table (`Timestamp | Exact JA Line | Char Count`).
  - Max 13 to 16 Japanese characters per line (max 2 lines per beat), readable comfortably at smartphone width with sound off.
  - Intentional rhythm shifts (short punchy emphasis on key beats rather than uniform robotic intervals).
  - Character-by-character proofing against approved source copy (zero added impressions or altered numbers).

Field 7. Voice, Sound, and Audio Direction (`voice_and_sound`):
- Spoken narration or dialogue script (exact Japanese wording with natural spoken cadence, or explicit `NO SPEECH`).
- Tone, speaking pace (characters per second target), pause markers, and music/ambient sound direction (energy curve matching the 4-part story arc, keeping music under speech clarity).
- Audio-visual sync notes (where a visual beat or sound effect accentuates a turn without overwhelming speech).

Field 8. Concrete Keep/Remove Single-Weakest-Point Retake Criteria (`retake_criteria`):
- Review strictly by timestamp and diagnose which of the 3 retention zones failed: (a) first 2-3 seconds hook, (b) mid-clip curiosity/story turn, or (c) reason to save/end card.
- Write retake instructions as:
  1. **Exact timestamp & single weakest point** (fix only the weakest point; never regenerate passing cuts).
  2. **Keep list** (shots, pacing, audio, or colour that already pass).
  3. **Remove / Change instruction** (observable defect to remove, judged by "生活感から浮いていないか" and "生理的な違和感がないか").

Field 9. Acceptance & Chain Handoff (`acceptance_and_handoff`):
- Inbound: `communication-design-for-video`, `product-video-plan`, `storyboard-and-shot-list`, and C2 Stage 5 (`brand-holotype`).
- Companion skills: `social-native-post-and-caption-writing` (TikTok/Reels caption), `social-image-and-carousel-packet` (9:16 cover/thumbnail).
- Downstream QA: `generated-asset-acceptance-check` -> `google-abcd` / `rule-of-six-editing` (when ad/edit audit applies) -> `platform-disclosure-rules` -> `honesty-and-ai-disclosure` -> `publishing-qa` -> Owner approval.

Credit line (verbatim at bottom of working record):
`Source: Library maintainers Short-Form Vertical Video Packet (v1.0.1) | Track C Execution Output`
END OUTPUT SPEC
Story shape: decide first what this video must change in the viewer's perception and why they would watch to the end. Then choose the shape that does it. The four parts in Field 3 are one shape, for a video that works by raising a problem and proving an answer. Whatever the shape, keep a reason to stay in the opening, one development, and an ending that delivers what the opening promised, and scale the times to the chosen length.
Opening frame: the ban on opening with the product applies to a static or generic product slide. If the product or its use is itself what stops this viewer, it may open the video.
Safe zones: before layout, look up the current overlay areas for each chosen platform and ad format, record the date, and use those in place of the percentages in Field 6.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. First-2-second hook locked (visual action + spoken/on-screen line + promise match) before any generation instructions?
2. 4-part story arc present so the clip is a real micro-program ("番組になっている") rather than pretty footage?
3. Timed beat sheet covers exact 6 to 30 second total with varied cut lengths and explicit Start State -> End State?
4. Product, logo, and character continuity invariants locked across cuts, with fragile close-ups (hands, water, small text, food) kept out of generation?
5. On-screen Japanese text and subtitles separated from generated pixels, inside 9:16 UI safe zones, and verified for sound-off viewing?
6. Voice, pace, pauses, and sound/music direction explicitly specified (or marked NO SPEECH)?
7. Concrete timestamp-based keep/remove single-weakest-point retake criteria included?
8. Strictly model-agnostic and tool-agnostic (zero AI video/voice model, vendor, or seat names), zero em dashes/horizontal bars, and Brand Holotype Model written in full?

## F5 Exclusions
- Does not output engine-specific video prompt syntax, reference-tag dialects, or vendor parameter flags.
- Does not replace long-form direct-response scripts or full film storyboards.
- Does not render video files or execute post-generation clip inspection (handled by `generated-asset-acceptance-check`).

## F6 No additions rule
- Never add product claims, testimonials, or statistics absent from the approved brief or source asset.

## F7 Deviation classes
- D1 (Missing 2-second hook): opening with a logo bumper, slow fade, or generic product/price card. Hard fail.
- D2 (No narrative arc): assembling visually pleasing cuts with no problem-turn-payoff-takeaway spine. Hard fail.
- D3 (Baked Japanese text / safe-zone breach): instructing a video engine to render small Japanese telops or placing subtitles under platform UI icons. Hard fail.
- D4 (Continuity drift risk): omitting product/logo/character lock list or putting real product packaging/hands into unguarded generated close-ups.
- D5 (Engine coupling): naming any video model, voice vendor, editing app, or internal seat.

## F8 Reader layers
- Full Video Execution Packet (Fields 1 to 9): ready for real capture, vendor-neutral generation via an external adapter, and deterministic edit/subtitle assembly.
- Plain-Japanese Summary Block (separate container, no distortion): 3 to 5 bullet points summarizing the 2-second hook, story arc, what is filmed for real vs. generated, and the exact safe-zone and retake rules.

## F9 Internal self-check gate
- Pass only when all 8 checks in F4 pass, beat timestamps sum cleanly to the target duration, and continuity lock + safe-zone rules are complete.

## F10 Test hooks
- T1 (15s vertical product story): confirm 0.0-2.0s hook lock, 4-part story arc, varied beat timings summing to 15.0s, real-capture lock on the actual product/logo, and 9:16 safe-zone subtitle table.
- T2 (Uncanny-water / drift retake): given a 15s returned clip with uncanny water ripple at 6.0-8.5s and logo distortion at 12.0-15.0s; confirm Field 8 isolates the single weakest timestamp with explicit Keep and Remove/Change instructions.
- T3 (Engine neutrality): verify zero video/voice vendor names or proprietary tag syntax appear anywhere in the packet.

## F11 No leakage
- Strip all internal working tags (`[SUPPLIED]`, `[Local]`, `材料なし`, `【要確認】`) from delivered production packets.

## F12 Custody
- Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills`.

## Procedure
1. **Lock Duration & Hybrid Capture Mode:** Confirm 6-30s 9:16 spec and decide which elements require real capture (product, logo, lead human) vs. generation.
2. **Write the First-2-Second Hook & Story Arc:** Lock the thumb-stopping 0-2s hook and 4-part micro-program narrative before planning shots.
3. **Build Timed Beat Sheet:** Write varied-length beats with explicit Start -> End states and observable visual conditions; avoid fragile generated close-ups.
4. **Lock Continuity Across Cuts:** Specify 3 to 5 non-negotiable product, logo, character, and lighting invariants from Brand Holotype Model.
5. **Specify Deterministic Japanese Telops, Subtitles & Audio:** Place all Japanese text inside 9:16 safe zones for sound-off readability; write exact voice/sound direction.
6. **Attach Retake Criteria & QA Handoff:** Include timestamp-based single-weakest-point retake rules and route returned clips to `generated-asset-acceptance-check`.

## Elements
- Video Envelope and Hybrid Capture Decision (`video_envelope_and_capture`)
- First-2-Second Hook Lock (`first_two_second_hook`)
- Story Arc (`story_arc`)
- Timed Beat Sheet and Shot List (`timed_beat_sheet`)
- Product, Logo, and Character Continuity Lock (`continuity_lock`)
- On-Screen Japanese Text Safe Zones and Subtitle Pacing (`text_safe_zones_and_subtitles`)
- Voice, Sound, and Audio Direction (`voice_and_sound`)
- Concrete Keep/Remove Single-Weakest-Point Retake Criteria (`retake_criteria`)
- Acceptance & Chain Handoff (`acceptance_and_handoff`)

## Changelog
- v1.0.1 (2026-12-28): Clarified that `communication-design-for-video`, `product-video-plan`, and `storyboard-and-shot-list` are existing upstream inputs; router listing is maintained separately.
- v1.0.0 (2026-12-28): Initial release of vendor-neutral 6-30s 9:16 short-form vertical video Execution Packet skill.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When presenting a short-form video plan for executive sign-off, accompany the Markdown packet with a 1-page visual summary card (PNG) in this run’s theme (`ink`, `accent` strictly for the 2-second hook/key turn, `bg`) displaying the 4-part story timeline, hybrid real-vs-generated map, and 9:16 safe-zone box.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
1. **Condition 1 (No Internal Jargon / F11 No-Leakage):** Never leak internal project terms, skill IDs, or working tags onto a delivered production sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks):** Never place `（案）`, `（仮説）`, `未確認`, `材料なし`, or `【要確認】` on a delivered sheet.
3. **Condition 5 (No Clutter):** Keep delivered sheets clean and directly shootable/executable.
4. **Design:** Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.
