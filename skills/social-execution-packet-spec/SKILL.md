---
name: social-execution-packet-spec
version: "1.0.5"
description: "Strictly model-agnostic, tool-agnostic shared Execution Packet specification for social copy, social images and carousels, and short-form vertical video. Plugs into Chain C5 Stage 6 and Chain C6 Stage 9 with an explicit external-adapter boundary rule, observable-terms visual briefing, brand-lock invariants, deterministic Japanese text placement, and concrete keep/remove single-weakest-point retake criteria. Use when preparing a social copy, image or video brief for production."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).
[Ads](../../docs/ad-models.md)

# Social Execution Packet Spec (Shared Vendor-Neutral Output Contract)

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
- The social copy, image, carousel, or short-form video brief, and the brand locks.

**Outputs**
- An execution packet with the visual brief in observable terms, text placement, and retake criteria.

**Failure behaviour**
- If a brand lock or the source copy is missing, hold the packet.
- A packet that leaves text placement or retake criteria unspecified is not complete.

## F1 Header block
Skill: Social Execution Packet Spec (Shared Vendor-Neutral Output Contract) | Slug: social-execution-packet-spec | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: Shared output contract for Chain C5 Stage 6 (Production) and Chain C6 Stage 9 (Distribution), carrying locked brand guardrails from Chain C2 Stage 5 (Brand Holotype Model).
Scope statement: this skill defines and assembles the vendor-neutral Execution Packet that connects strategy, voice, and brand standards to finished social copy, social images and carousels, and short-form vertical video. It is strictly model-agnostic and tool-agnostic: the deliverable is a plain-text structured Execution Packet with zero engine syntax, zero reference-tag dialect, and zero vendor parameters. Engine-specific adapter notes live strictly outside core skills as optional runtime translation sheets. This skill does not write platform-specific copy (see `social-native-post-and-caption-writing`), build image/carousel slide specs (see `social-image-and-carousel-packet`), build short-video shot sheets (see `short-form-vertical-video-packet`), or run post-generation asset QA (see `generated-asset-acceptance-check`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] library original vendor-neutral Social Execution Output Layer specification (2026-12-28) and Japanese Practitioner AI Social Output Quality Gaps synthesis (2026-12-28).
- Core architectural principle: separate strategic and creative intent (core portable packet) from runtime rendering dialect (optional external adapter). A marketer can paste the same Execution Packet into any text, image, layout, or video engine they already use and compare returned assets side by side.
- Evidence labels (working record only; stripped from delivered sheets per Delivered-Sheet Gate): [SUPPLIED] brand definition from Brand Holotype Model, approved source article or campaign brief, primary facts, reference assets, and legal/compliance constraints; [Local] packet schema, adapter boundary rule, observable-terms translation, and retake discipline.
- Absent evidence is never invented: missing brand invariants, primary facts, or reference assets are marked "not supplied" (材料なし) in the working record and routed to open-item resolution before production.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Packet Envelope and Routing Header (`packet_envelope`):
- Packet ID (deterministic slug + date + sequence), source asset reference, chain and stage (`C5 Stage 6`, `C6 Stage 9`, or `C2 Stage 5 -> C5/C6`), target platform and placement, single campaign goal, target audience, and output track (`copy`, `image_carousel`, or `short_video`).

Field 2. Hook and Promise Contract (`hook_promise`):
- Exact first line (copy), first-slide headline (carousel), or first 1 to 2 seconds visual/spoken hook (video).
- One-sentence promise stating what the viewer or reader gets if they stop scrolling, verified to match the actual body or linked source (zero clickbait drift).

Field 3. Ordered Beat Sheet and Format Spec (`beat_sheet_and_format`):
- Ordered beats indexed by post number (thread), slide number (carousel), or timestamp in seconds (video).
- Exact format specification: aspect ratio (`1:1`, `4:5`, `9:16`, `16:9`), pixel dimensions where fixed, duration or slide/post count, and editable-source requirement (prefer deliverables that keep text and layout editable so one-word fixes never force full regeneration).

Field 4. Observable-Terms Visual Direction (`visual_direction_observable`):
- Strictly forbids abstract adjectives alone (such as "高級感", "洗練された", "映画のように綺麗に", "いい感じ"). Every aesthetic intent MUST be translated into observable production conditions:
  1. Subject and action (who or what is in frame, exact pose or state).
  2. Composition and framing (shot size, foreground/background separation, negative space reserved for text).
  3. Lighting and colour palette (light direction, colour temperature, exact hex or physical palette).
  4. Material and surface texture (paper, matte ceramic, natural daylight skin, etc.).
  5. Camera movement and continuity notes (where applicable).
  6. Reference asset needs described in plain words (what real product photo, layout template, or colour reference must accompany the packet).
- Hybrid real-vs-generated decision per element: explicitly state which elements MUST use real capture (actual product, exact logo, real human spokesperson whom viewers identify with) and which elements may use generation (backgrounds, atmospheric variations, conceptual metaphors).

Field 5. Brand-Lock Invariants ("Lock What Must Not Change") (`brand_lock_invariants`):
- Exactly 3 to 5 non-negotiable invariants carried from `brand-holotype` (Brand Holotype Model) and corporate visual/voice standards:
  1. Product shape, packaging, and logo geometry (never altered or redrawn by generation).
  2. Brand colour palette and tone register.
  3. Recurring character/spokesperson identity or photographic realism standard.
  4. Locked positioning claim and banned-claim boundary.
  5. Fixed human-owned template slots (what stays fixed vs. which named slots vary across a series).

Field 6. Deterministic Text, Safe Zones, and Audio/Caption Slots (`text_and_audio_contract`):
- Separate Picture from Text rule: Japanese text, numbers, dates, prices, and logos MUST NOT be baked into generated raster images. Specify text-free visual generation plus deterministic real-text placement in a separate layout step, followed by character-by-character proofing against source copy.
- Safe zones: explicit margins kept clear of platform UI overlays (top status bar, right-side action icons, bottom caption/username bar).
- Voice, sound, and subtitles (when applicable): exact spoken lines or "no speech", tone and pace, ambient/music direction, timed subtitle lines verified for sound-off viewing.
- Caption, CTA, and hashtag slot: exact copy or pointer to `social-native-post-and-caption-writing`.

Field 7. External-Adapter Boundary Rule (`external_adapter_boundary`):
- Explicit separation statement:
  - Core Execution Packet = plain text + structured fields, zero engine names, zero model versions, zero proprietary tag syntax, zero vendor flags.
  - Optional External Adapter Note = stored strictly outside core skills, labelled as an external runtime translation note, never required to execute the skill, and freely swappable across engines without editing the core packet.
- Includes a 3-row Runtime Translation Checklist (how a marketer maps packet fields into any engine's prompt box, reference upload slot, and aspect/duration controls without polluting the packet).

Field 8. Concrete Keep/Remove Single-Weakest-Point Retake Criteria (`retake_criteria`):
- Forbids vague retake instructions ("もっと高級感を", "いい感じに直して").
- Every retake note MUST be written in three concrete parts:
  1. **Single weakest point** (exact timestamp, slide number, or frame zone).
  2. **Keep list** (elements that already work and must not change).
  3. **Remove / Change instruction** (exact observable defect to remove or single variable to change, judged against "生活感から浮いていないか" and "生理的な違和感がないか").
- Change-one-variable-per-iteration rule: never regenerate everything when one editable layer or one beat can be fixed.

Field 9. Brand Guardrails, Rights, and AI Disclosure Carry-Over (`guardrails_and_disclosure`):
- Locked positioning inputs from Brand Holotype Model, banned claims, real-person likeness/consent status, third-party IP/trademark check, and required AI disclosure wording wired to `platform-disclosure-rules` and `honesty-and-ai-disclosure`.

Field 10. Acceptance Checklist and Chain Handoff (`acceptance_and_handoff`):
- Pre-wired acceptance checklist: Track A copy is checked by the Japanese copy QA chain; Tracks B/C visual and video assets are checked by `generated-asset-acceptance-check` (`PASS` / `FIX` / `HOLD`).
- Exact chain handoff map:
  - Inbound: C2 Stage 5 (`brand-holotype`), C5 Stage 4-5 (creative brief, video/image plan), C6 Stage 8 (approved long-form article or campaign asset).
  - Specialist packet builders: `social-native-post-and-caption-writing` (Track A), `social-image-and-carousel-packet` (Track B), `short-form-vertical-video-packet` (Track C).
  - Downstream QA, split by track:
    - Track A (`copy`, `social-native-post-and-caption-writing`): `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `platform-disclosure-rules` -> `honesty-and-ai-disclosure` -> `publishing-qa` -> Owner approval.
    - Tracks B/C (`image_carousel`, `short_video`): `generated-asset-acceptance-check` -> `platform-disclosure-rules` -> `honesty-and-ai-disclosure` -> `publishing-qa` -> Owner approval.
  - Chain C6 Stage 9 queue: `weekly-social-content-loop` supplies the weekly slot plan / queue before packet assembly; after Owner approval, cleared items go to `scheduled-queue-qa` (post-owner-approval scheduling gate).

Credit line (verbatim at bottom of working record):
`Source: Library maintainers Social Execution Packet Spec (v1.0.2) | Vendor-Neutral Output Contract`
END OUTPUT SPEC
In Field 8, judge a retake against this brand's written visual standard and the reader's expectation in this category; the everyday-life test applies only where that standard asks for it. In Field 3, take the ratio, size and length from the current specification of the actual placement, including ones not listed. In Field 5, choose the invariants from what buyers use to recognise and trust this offer; if it has no physical product or spokesperson, lock what plays that part.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Zero AI model, engine, vendor, or seat names anywhere in the packet?
2. Every visual instruction translated into observable conditions (zero standalone abstract adjectives)?
3. Brand-lock invariants capped at 3 to 5 concrete items with reference-asset requirements stated?
4. Picture-vs-text separation explicitly enforced for all Japanese text, numbers, dates, prices, and logos?
5. Retake criteria formatted as single weakest point + keep list + concrete remove/change rule?
6. External-adapter boundary clearly stated so engine dialect stays outside core skills?
7. Brand Holotype Model written in full everywhere?
8. Zero em dashes (U+2014) or horizontal bars (U+2015)?

## F5 Exclusions
- Does not write engine-specific prompt strings, parameter flags, or vendor reference-tag syntax.
- Does not replace specialist track builders (`social-native-post-and-caption-writing`, `social-image-and-carousel-packet`, `short-form-vertical-video-packet`).
- Does not execute final asset inspection (handled by `generated-asset-acceptance-check`) or legal/publishing clearance (handled by `publishing-qa`).

## F6 No additions rule
- Do not add brand claims, statistics, or product features not present in the supplied brief or Brand Holotype Model record.
- Do not add engine recommendations, pricing claims, or vendor comparisons.

## F7 Deviation classes
- D1 (Engine coupling): naming any AI model, image/video engine, design vendor, or internal seat inside the core packet. Hard fail; strip immediately.
- D2 (Abstract briefing): leaving visual direction as unmeasured adjectives ("おしゃれ", "高級感") without observable conditions. Must translate before handoff.
- D3 (Baked Japanese text): instructing an image or video generator to draw Japanese body copy, prices, or dates as pixels instead of deterministic real text. Hard fail.
- D4 (Vague retake): writing retake notes without a named single weakest point, keep list, and observable remove/change instruction.
- D5 (Invariant bloat): listing more than 5 brand-lock invariants or omitting product/logo realism rules.

## F8 Reader layers
- Core Execution Packet (Fields 1 to 10): structured operational contract for marketers, designers, and specialist packet builders.
- Plain-Japanese Summary Block (separate container, no distortion): 3 to 5 plain-Japanese bullet points explaining what this packet locks, what stays editable, and what the marketer hands to their chosen production tool next.

## F9 Internal self-check gate
- Pass only when all 8 checks in F4 pass, every missing upstream input is explicitly logged in the working record without fabrication, and the packet is ready to hand off directly to Track A, B, or C builders and `generated-asset-acceptance-check`.

## F10 Test hooks
- T1 (Multi-engine portability): take one approved Japanese note article and emit a complete Execution Packet; confirm zero engine names or proprietary syntax appear and that two different engines could consume the same packet via separate external adapter notes.
- T2 (Abstract-adjective rejection): feed a brief saying "高級感があって映画みたいに綺麗なバナー"; confirm Field 4 translates it into observable light, palette, material, framing, and negative space.
- T3 (Retake precision): feed a failed clip with uncanny water movement; confirm Field 8 emits a single-weakest-point retake with explicit Keep list and Remove/Change instruction.

## F11 No leakage
- Never expose internal working tags (`[SUPPLIED]`, `[Local]`, `材料なし`, `【要確認】`), internal skill IDs, or prompt mechanics onto a delivered sheet.

## F12 Custody
- Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills`. Changes require feature-branch review and repository hygiene verification.

## Procedure
1. **Intake & Routing:** Confirm chain/stage (C5 Stage 6 or C6 Stage 9), platform, placement, goal, audience, and track. Pull locked brand inputs from `brand-holotype` (Brand Holotype Model).
2. **Lock Invariants First:** Define 3 to 5 brand-lock invariants (product, logo, palette, tone, fixed template slots) and decide real-capture vs. generated elements.
3. **Translate to Observable Terms:** Convert all tone and style requests into observable subject, framing, light, palette, material, and safe-zone conditions.
4. **Enforce Text Separation:** Split text-free visual generation from deterministic Japanese real-text placement; lock exact source copy and safe zones.
5. **Attach Retake & Acceptance Contract:** Write single-weakest-point keep/remove retake rules, AI disclosure carry-over, and acceptance checklist for `generated-asset-acceptance-check`.
6. **External Adapter Boundary Check:** Verify zero engine/vendor/model names remain inside the packet; hand off to the specialist track skill or external runtime adapter.

## Elements
- Packet Envelope (`packet_envelope`)
- Hook and Promise Contract (`hook_promise`)
- Ordered Beat Sheet and Format Spec (`beat_sheet_and_format`)
- Observable-Terms Visual Direction (`visual_direction_observable`)
- Brand-Lock Invariants (`brand_lock_invariants`)
- Deterministic Text, Safe Zones, and Audio/Caption Slots (`text_and_audio_contract`)
- External-Adapter Boundary Rule (`external_adapter_boundary`)
- Concrete Keep/Remove Retake Criteria (`retake_criteria`)
- Brand Guardrails, Rights, and AI Disclosure Carry-Over (`guardrails_and_disclosure`)
- Acceptance Checklist and Chain Handoff (`acceptance_and_handoff`)

## Changelog
- v1.0.2 (2026-12-28): Field 10 Track A copy QA restored to `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` for native Japanese copy. `line-editing-je` and `fact-checking-je` stay reserved for English written by Japanese writers. `line-editing-ja` and `fact-checking-ja` must land before or together with this skill so both slugs resolve.
- v1.0.1 (2026-12-28): Field 10 downstream QA split by track. Track A copy routes to `ja-en-anti-slop` -> `line-editing-je` -> `fact-checking-je`; Tracks B/C route to `generated-asset-acceptance-check`. Added Chain C6 Stage 9 handoffs to `weekly-social-content-loop` and `scheduled-queue-qa`.
- v1.0.0 (2026-12-28): Initial release of vendor-neutral Social Execution Packet Spec for C5 Stage 6 and C6 Stage 9.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When delivering a client-ready or executive summary sheet for an Execution Packet, accompany the Markdown packet with a clean 1-page visual summary card (PNG) using this run’s theme (`ink`, `accent` strictly for the core lock/verdict, `bg`), showing Packet Envelope, 3 to 5 Brand-Lock Invariants, Text-Separation Rule, and Acceptance Gate with zero internal tags.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record rules intact.
1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, evidence tags (`[SUPPLIED]`, `[Local]`, `HOLD`), or prompt mechanics onto a delivered sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `材料なし`, `【要確認】`, confidence badges, or caveat footnotes on a delivered sheet. Keep all knowledge-state marks strictly in the internal working record.
3. **Condition 5 (No Clutter) and Bare-Label Gate:** Keep the delivered sheet strictly to the Execution Packet's own clean fields and credit line.
4. Use the [theme rules](../../templates/theme.md). Show why. Only grayscale by default. Keep logos independent. Reserve the accent for the core answer or key lock.
