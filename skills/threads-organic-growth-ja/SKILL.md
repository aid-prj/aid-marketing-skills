---
name: threads-organic-growth-ja
version: "1.0.3"
description: "Layer 1 brand-agnostic domain capability for planning and gating organic Japanese Threads posts and weekly Threads slot plans. Applies Threads-native format mechanics (multi-image carousels, planned link-free multi-part threads, author replies to comments, exactly 1 native Topic Tag, and the native Text Attachment as a controlled test), a KEEP / RESHAPE / MERGE / CUT format triage that rejects verbatim cross-posts from other feeds and bare link drops, and a zero-emoji humor tie-breaker that defaults any uncertain emoji or symbol to zero. All brand specifics enter through generic slots: Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, and Evidence Store. Halts with HOLD: Research Required when required inputs are missing. Produces DRAFT ONLY output. Strictly brand-agnostic, model-agnostic, and tool-agnostic."
---

# Threads Organic Growth (Japanese) / Threadsオーガニック成長設計（日本語）

## Required Evidence Inputs
Before any draft output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Brand Voice & House Style (required):** the brand's `self_reference_policy` (gate 5), register, sentence endings, punctuation policy, emoji and symbol policy, hashtag policy, banned words, and any brand-level overrides (for example a ban on all emoji or exclamation marks), with the source document and date. A brand-level override is applied as written and is never relaxed by this skill. If missing or unconfirmed, stop.
2. **Target Audience Cohort (required):** who reads the account on Threads, described by the traits that change format, tone, and emoji reading (for example role, age band, language, and session habits), with the source and date. If missing or unconfirmed, stop.
3. **Cadence Slots (required):** the brand's own weekly slot plan inputs: posting days, posts per day, minimum spacing between posts from the same account, daily time for manual outbound replies, author reply window, humor slot share, and controlled-test frequency. This skill sets no fixed cadence; it only checks the supplied plan against platform spacing behavior and account hygiene. If missing or unconfirmed, stop.
4. **Conversion Destination (required):** where a reader should go after a Threads post (for example a profile link, a pinned post, or a long-form article), with the exact searchable title or profile cue to use, and the source and date. If missing or unconfirmed, stop.
5. **Topic Tag List (required):** the native Topic Tags the brand may use, each specific to its content. If missing, stop.
6. **Evidence Store (required):** real receipts, dated logs, primary sources, and approved assets that posts may cite. Without it, no post may present a number, result, or failure as real.
7. **Candidate Formats (optional):** formats the brand wants triaged. Defaults to the ten formats in Stage 2.
8. **Source Posts From Other Feeds (optional):** posts written for another feed that someone proposes to reuse on Threads. Used by the verbatim cross-post check.
9. **Account Age (optional):** whether the account is new or in its first week. New accounts get the conservative hygiene ceilings in Stage 7.
10. **Platform Limits Record (optional):** a dated record of current Threads limits. Defaults to the limits in F2, which must be rechecked against a current platform record before a launch.
11. **Series Receipt Ledger (required):** the ledger for the whole series, covering every week and every proof point, with the fields defined in Cross-Week Proof, Render, Reader Copy, and Reuse Gates.
12. **Rendered Visuals (required when any slot is ready for final review and points to a visual):** the rendered PNG and its text twin for each visual.
13. **Current Upstream Strategy (required when any past material is reused):** the current strategy and the origin of each past hook, receipt, template, or post proposed for reuse.
14. **Brand Overlay Rules (optional):** any other project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1 (Brand Voice & House Style), input 2 (Target Audience Cohort), input 3 (Cadence Slots), input 4 (Conversion Destination), input 5 (Topic Tag List), input 6 (Evidence Store), or input 11 (Series Receipt Ledger) is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Never invent brand voice rules, audience traits, cadence, receipts, numbers, or evidence.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If any required input is missing or unconfirmed, return `HOLD: Research Required` and stop.
2. Stage 1: lock slots and apply brand-level overrides.
3. Stage 2: triage candidate formats with KEEP / RESHAPE / MERGE / CUT.
4. Stage 3: build the slot plan inside the Cadence Slots, with spacing, Topic Tags, reply loops, humor share, and controlled tests.
5. Stage 4: draft or brief each slot by format, tracing every receipt.
6. Stage 5: apply the link and conversion bridge rules.
7. Stage 6: run the humor and emoji gate.
8. Stage 7: apply account hygiene.
9. Stage 8: set the closed-loop review; run the QC Gate Table, including hard-fail checks Q19 and Q21 to Q29, and the F4 self-check; hand off the DRAFT ONLY packet.

## Handoff Contract
### Upstream Inputs
- Requester or brand owner: Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, Evidence Store, and optional Candidate Formats, Source Posts From Other Feeds, Account Age, Platform Limits Record, and Brand Overlay Rules.
- `content-type-optimizer`: may supply the format survival verdicts and conversion bridge for the brand's content program.
- `voice-system-builder`: may supply the Brand Voice & House Style slot.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: when a brand wants an organic Japanese Threads plan, a weekly Threads slot plan, or a Threads format decision.

### Downstream Handoffs
- `social-native-post-and-caption-writing`: writes the native Japanese Threads copy for each planned slot.
- `social-image-and-carousel-packet`: builds the visual packet for carousel cards.
- `social-feed-skepticism-simulator-ja`: pre-publish skepticism review of Japanese Threads drafts.
- `social-weekly-scorecard-and-resequencing-ja`: weekly review of results and slot resequencing.
- `publishing-qa`: may confirm hygiene of the packet before any release step.
- Brand voice review: confirms the drafts follow the Brand Voice & House Style slot and any brand overlay.
- Owner approval: human-gate decisions stay with the owner.
- Humor drafts: routed to the brand-safe humor and meme mechanics skill for craft and emoji gating.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Cross-Week Proof, Render, Reader Copy, and Reuse Gates.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic); Sources.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
