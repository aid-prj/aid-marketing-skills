# Router Addendum: Threads Organic Growth

**Document:** Router_Addendum_Threads_Organic_Growth
**Date:** 2026-12-29 (JST)
**Applies to:** [Marketer Problem-Spectrum Chain Router v6](Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace. The same insertions apply to the corresponding stages of Router v6.1 when that version is present.
**Decision:** EXISTING CHAIN UPGRADE PROPOSED, under skill-to-chain-expansion-audit v1.0.1. No new chain. No chain, stage, routing row, or existing contract is renumbered.
**Base:** aid-marketing-skills main 396336b.
**Verification status:** Unverified. The routing test cases in Section 5 are written and have not been run end to end.

## 1. Why this wiring exists

A marketer who wants readers on Japanese Threads needs posts that are worth reading there, and needs to know which of those posts bring readers closer to the next useful action. The existing router already writes social copy, specifies images, and reviews drafts for skeptical readers. It does not decide which Threads format suits each slot or check the finished post against Threads-specific rules. Without that decision, teams tend to paste another feed's post, drop a bare link, or post too close together.

The Threads skill states the problem in its F1: "brands often treat Threads as a copy of another short-text feed, paste the same posts across, drop bare links, stack typed hashtags, and post back to back."

This addendum wires [threads-organic-growth-ja](../skills/threads-organic-growth-ja/SKILL.md) v1.0.1 (Layer 1, brand-agnostic) into existing chains. Its rules are applied from that skill and are not duplicated here. The skill is usable by any brand, with any model or tool the requester chooses. Brand specifics enter only through its generic input slots.

| Chain and stage | Previous state | Upgrade | Why it improves the marketer's job |
|---|---|---|---|
| C6 Stage 9, social execution suite, Track A | weekly-social-content-loop v0.2.1 supplies the weekly slot plan, then social-execution-packet-spec v1.0.2, then social-native-post-and-caption-writing v1.0.2. No Threads-specific planning or format gate | Add conditional Stage 9a: threads-organic-growth-ja v1.0.1, which plans before packet assembly and gates the finished Threads drafts before disclosure checks | The marketer gets a weekly Threads plan whose posts fit Threads conversations and lead readers to a known destination |
| C19 Stage 3, conditional X or Threads | x-hook-and-post-scorer-ja v1.0.1 scores the hook and post | Add conditional Stage 3a: threads-organic-growth-ja v1.0.1 after Stage 3 and before Stage 4, for Japanese Threads posts | A Threads post can have a good opening and still be copied from another feed, mistagged, or carry a bare link. The marketer catches that before publishing |
| C5 Stage 6, social execution suite, Track A | Same social execution suite as C6, starting from the approved campaign creative | Add conditional Stage 6a: threads-organic-growth-ja v1.0.1, same two-part placement as C6 Stage 9a | The marketer can turn approved campaign creative into Threads posts that give readers something useful, instead of repeating the campaign announcement |

Existing skills stay in place. For Threads variants, the format, link, Topic Tag, spacing, reply, and emoji decisions of threads-organic-growth-ja govern where a general social copy default differs. Other channels keep their own rules.

## 2. When the Threads stages run

The front-door router (Section 2.3) keeps its first-match order. After a chain is selected, apply this addendum per channel:

1. Japanese Threads is a target channel, and the case is in C6 or C5: run the conditional planning and gate stage of that chain for the Threads variants only.
2. A finished or nearly finished Japanese Threads post is in C19: run C19 Stage 3a.
3. Threads is not a target channel, or the Threads post is not in Japanese: skip every stage in this addendum and follow the existing router unchanged.
4. A Threads-only organic plan, weekly Threads slot plan, or Threads format decision, with strategy and audience approved, routes through Row 11 to C6. It uses the C6 Stage 2 conversion bridge, Stage 3 voice, and Stage 4 calendar, or confirmed equivalent records supplied by the requester, and may then enter Stage 9a directly. It does not need to create an article only to distribute it. If strategy is missing or stale, the existing routing rules still apply.

## 3. Inserted stages

### 3.1 C6 Stage 9a: Threads planning and gate (conditional, Japanese Threads)

**Reader need:** Readers who open Threads briefly should find a post that makes sense on its own, invites a conversation, and shows them where to go next. The marketer needs a week of such posts that fits the team's actual capacity.

1. **Plan (C6 Stage 9a):** After weekly-social-content-loop supplies the weekly slot plan, and before social-execution-packet-spec assembles the Threads packet, run threads-organic-growth-ja skill Stages 0 to 3. It checks the required inputs with decision-research-readiness-gate, locks the slots, triages formats, and builds the Threads slot plan.
2. **Content entry:** Before any slot is drafted, outlined, or briefed for copy, run friction-seed-stage-zero, then insight-first-content-gate on its Friction Seed Record. Drafting starts only on PASS. Both skills are on main (merged in PR #55). Reuse an existing PASS only when it covers the same content and its source inputs have not changed.
3. **Produce:** social-execution-packet-spec assembles the Threads packet. social-native-post-and-caption-writing writes Track A copy, and social-image-and-carousel-packet builds Track B visuals when the plan includes images. Humor drafts go to brand-safe-humor-and-meme-mechanics. Track A copy QA remains stop-ai-slop-jp, line-editing-ja, fact-checking-ja.
4. **Gate (return to C6 Stage 9a):** threads-organic-growth-ja completes its skill Stages 5 to 8 and returns the Threads Organic Growth Packet, marked DRAFT ONLY. Because this gate runs after copy editing, an edit cannot quietly undo a Threads format decision.
5. **Continue:** The existing C6 Stage 9 path continues with platform-disclosure-rules, honesty-and-ai-disclosure, publishing-qa, owner approval, and scheduled-queue-qa. A finished Threads piece that needs a separate anti-slop pre-flight may go to C19 through E16 and returns to C6.
6. **Learn:** After the owner has posted manually, the Threads review record goes to C6 Stage 10 and on to C11. When the v6.1 C6 Stage 9b weekly scorecard runs, attach the Threads review record to it as separate Threads data. That scorecard requires X and Note metrics, so a Threads-only plan does not have to run it.

### 3.2 C5 Stage 6a: campaign Threads planning and gate (conditional, Japanese Threads)

**Reader need:** A campaign should start a conversation on Threads without losing the message the owner approved.

Run the same sequence as Section 3.1, steps 1 to 4, inside C5 Stage 6. The campaign brief and approved creative from C5 Stages 4 and 5, together with the C2 Stage 5 Brand Holotype Model, replace the C6 article as source material. The campaign's Cadence Slots come from the requester. The gated packet returns to the remaining C5 Stage 6 checks and continues to C5 Stages 7 and 8. If the finished campaign post also needs anti-slop pre-flight, it may go to C19 and returns to C5. Campaign Threads results go to C11 with the CampaignPack, and to the C5 Stage 9 weekly creative review.

### 3.3 C19 Stage 3a: Threads format gate (conditional, Japanese Threads)

**Reader need:** Before publishing a finished Threads post, the marketer wants to know both that the opening holds attention and that the post itself belongs on Threads.

C19 Stage 3 keeps x-hook-and-post-scorer-ja for X and Threads. For Japanese Threads, Stage 3a then checks the current draft with threads-organic-growth-ja, including its required inputs, the content entry pair, and its QC Gate Table Q1 to Q20. Stage 3a advances to C19 Stage 4 social-feed-skepticism-simulator-ja. For X-only posts, Stage 3 still advances directly to Stage 4. For Note articles and pages, Stages 3, 3a, and 4 are skipped as before.

If the same unchanged packet already passed C6 Stage 9a or C5 Stage 6a and its inputs are still current, C19 Stage 3a reuses that record. If any text, visual, or input changed, it runs again.

The C19 exit artifact AntiSlopPreflightPack carries the Threads Organic Growth Packet when Stage 3a ran.

### 3.4 Shared stops and boundaries

- **Missing evidence:** If any of Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, or Evidence Store is missing or unconfirmed, return `HOLD: Research Required`, naming each gap and the record that must supply it. The requester or brand owner supplies it. Resume at the held stage.
- **Changed upstream inputs:** If strategy, audience, brand voice, cadence, destination, or evidence changed after a packet was made, recheck the affected inputs and gates before reusing the packet.
- **Failed quality gate:** Hold the Threads variant and apply delete-and-rebuild-rule v1.0.0. Regenerate from the original inputs after the upstream cause is fixed. At most 2 fix passes per gate; then hold and escalate to the owner. Other channels may continue.
- **Owner gate:** Every Threads packet remains DRAFT ONLY. The owner approves before any post, reply, or schedule. Posting and replying are done manually by a person. No stage in this addendum publishes anything.

## 4. Stage-to-stage handoff contracts

Same columns as Router v6 Sections 7.4 to 7.7. The output artifact and fields are what the upstream stage must produce. The acceptance check names what the downstream stage needs and decides whether it may start. The reject route is the Stop or Hold path, and names the skip route for conditional stages. Owner gates are named in the acceptance check or reject route; where none is named, no additional owner decision is required at that handoff.

**Threads Input Record:** Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, and Evidence Store, each with source and date, plus any supplied Candidate Formats, Source Posts From Other Feeds, Account Age, Platform Limits Record, and Brand Overlay Rules.

### 4.1 C6 contracts

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C6-TH-01 | C6 Stage 9 weekly-social-content-loop, with C6 Stages 2, 3, 4, and 8 (or confirmed equivalents for a Threads-only plan) | C6 Stage 9a threads-organic-growth-ja (planning) | Weekly slot plan, approved source content when an article exists, conversion bridge, Threads Input Record | Japanese Threads is a target channel; all six required inputs are specific and confirmed; decision-research-readiness-gate returns GO | HOLD: Research Required: requester or brand owner supplies the named inputs. Skip to the existing C6 Stage 9 path when Japanese Threads is not a target channel |
| C6-TH-02 | C6 Stage 9a threads-organic-growth-ja (planning) | C6 Stage 9a friction-seed-stage-zero | Threads slot plan (locked slots, Format Triage with KEEP / RESHAPE / MERGE / CUT verdicts and reasons, Slot Plan, reply plan, controlled tests) | Every candidate format has a verdict and reason; no verbatim cross-post or bare link drop is planned; slots fit Cadence Slots; each post has exactly 1 native Topic Tag | Back to C6 Stage 9a planning. If no format survives, hold and return to the requester |
| C6-TH-03 | C6 Stage 9a friction-seed-stage-zero | C6 Stage 9a insight-first-content-gate | Friction Seed Record (friction_source, banned_consensus_take, crucible_attack_and_defense, surviving_thesis) | Friction Seed Record present and based on a recorded real-world source | HOLD: Research Required: back to friction-seed-stage-zero to find a sourced friction |
| C6-TH-04 | C6 Stage 9a insight-first-content-gate | C6 Stage 9 social-execution-packet-spec | Insight gate result (PASS or HOLD), Friction Seed Record, Threads slot plan, Threads Input Record | insight-first-content-gate returns PASS for the content; shared packet inputs from C2 Stage 5 and the source content are present | HOLD: back to the content entry pair; no outline, copy brief, or draft is produced. Missing shared packet input: hold and request it |
| C6-TH-05 | C6 Stage 9 social-execution-packet-spec | C6 Stage 9 social-native-post-and-caption-writing (Track A) | Threads Execution Packet, Threads slot plan and format decisions, passed insight, Brand Voice & House Style, Evidence Store | Packet identifies Threads and carries the format, link rule, and Topic Tag for each slot; insight gate PASS is attached | Back to social-execution-packet-spec if the packet is incomplete, or to C6 Stage 9a if the format decision is missing |
| C6-TH-06 | C6 Stage 9 social-native-post-and-caption-writing (Track A) | C6 Stage 9 social-image-and-carousel-packet (Track B, conditional) | Threads copy and carousel card specifications (card count, card order, final execution card), verified claims, target placement | Copy and claims are traceable; visual inputs required by social-image-and-carousel-packet are supplied and dated | HOLD: Research Required: supply the missing copy, claim, brand, or placement record. Skip Track B for text-only posts |
| C6-TH-07 | C6 Stage 9 Track A copy QA (stop-ai-slop-jp, line-editing-ja, fact-checking-ja), with Track B generated-asset-acceptance-check when images exist | C6 Stage 9a threads-organic-growth-ja (gate) | Checked Threads copy, carousel packet when present, fact-check ledger, Threads slot plan, insight gate result | Existing copy QA passed; Track B is PASS or not needed; every number, result, or failure is traced or labeled "made example" | Back to the stage that owns the defect, under delete-and-rebuild-rule |
| C6-TH-08 | C6 Stage 9a threads-organic-growth-ja (gate) | C6 Stage 9 platform-disclosure-rules, then honesty-and-ai-disclosure, then publishing-qa; or C19 through E16 | Threads Organic Growth Packet (all F3 sections and handoff block, DRAFT ONLY), brand voice review | Q1 to Q20 pass; F4 self-check passes; brand voice review confirms Brand Voice & House Style and any supplied overrides | Failed check: hold the Threads variant and apply delete-and-rebuild-rule, returning to C6 Stage 9a. Missing input: HOLD: Research Required to the requester |
| C6-TH-09 | C6 Stage 9 publishing-qa | C6 Stage 9 owner approval, then scheduled-queue-qa | Publishing gate record and Threads Organic Growth Packet | Publishing gate passed; platform limits rechecked against a current platform record before launch; owner approval recorded for the Threads packet | Back to the stage that owns the defect. No owner approval: hold; nothing is posted or scheduled |
| C6-TH-10 | C6 Stage 9, after manual posting by the owner | C6 Stage 10 measures (and v6.1 C6 Stage 9b when that scorecard runs), then C11 | Threads review record (review day, Threads signals, Conversion Destination visits or saves, later completed actions, Controlled Test Log, reader feedback) | Dated results are recorded for the review window; each controlled test is compared with zero-link posts over the same window; cited format lifts remain hypotheses until measured on the brand's own account | HOLD: Research Required: the requester supplies missing results; do not cut or rebalance a format without them. Next-week changes return to C6 Stage 4 and Stage 9a under owner approval |

### 4.2 C5 contracts

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C5-TH-01 | C5 Stage 5 creative pre-test, with C5 Stage 4 brief and C2 Stage 5 Brand Holotype Model | C5 Stage 6a threads-organic-growth-ja (planning) | Approved campaign brief and creative, owner approval of the creative, Brand Holotype Model, Threads Input Record | Campaign includes Japanese Threads; creative approval recorded; all six required inputs confirmed; decision-research-readiness-gate returns GO | HOLD: Research Required: requester or brand owner supplies the named inputs. Creative not approved: back to C5 Stage 5. Skip to the existing C5 Stage 6 path when Japanese Threads is not a target channel |
| C5-TH-02 | C5 Stage 6a threads-organic-growth-ja (planning) | C5 Stage 6a friction-seed-stage-zero, then insight-first-content-gate | Campaign Threads slot plan (locked slots, Format Triage, Slot Plan, reply plan, controlled tests) and source material for the Friction Seed Record | Format triage is complete; the plan preserves the approved campaign message under the C5 Brief Reconciliation Rule | Back to C5 Stage 6a. Unresolved conflict with locked strategy: return to the strategy owner |
| C5-TH-03 | C5 Stage 6a insight-first-content-gate | C5 Stage 6 social-execution-packet-spec | Friction Seed Record, insight gate result, campaign Threads slot plan, Threads Input Record | friction-seed-stage-zero ran first; insight-first-content-gate returns PASS; shared packet inputs are present | HOLD: Research Required or insight HOLD: back to the content entry pair; no drafting |
| C5-TH-04 | C5 Stage 6 social-execution-packet-spec | C5 Stage 6 social-native-post-and-caption-writing (Track A), and social-image-and-carousel-packet (Track B, conditional) | Campaign Threads Execution Packet, format decisions, carousel card specifications when images are planned, passed insight | Packet carries the Threads format, link rule, and Topic Tag for each slot; Track B receives its required dated inputs after the copy and claims are available | Back to social-execution-packet-spec or C5 Stage 6a, depending on which record is missing. Skip Track B for text-only posts |
| C5-TH-05 | C5 Stage 6 Track A copy QA, with Track B generated-asset-acceptance-check when images exist | C5 Stage 6a threads-organic-growth-ja (gate) | Checked campaign Threads copy, carousel packet when present, fact-check ledger, slot plan, insight gate result | Existing C5 copy QA passed; Track B is PASS or not needed | Back to the stage that owns the defect, under delete-and-rebuild-rule |
| C5-TH-06 | C5 Stage 6a threads-organic-growth-ja (gate) | C5 Stage 6 remaining production checks, then C5 Stage 7 and C5 Stage 8 pre-launch gate; or C19 when separate pre-flight is requested | Threads Organic Growth Packet (all F3 sections and handoff block, DRAFT ONLY), brand voice review | Q1 to Q20 pass; F4 self-check passes; brand voice review confirms Brand Voice & House Style; packet matches the approved creative | Failed check: hold the Threads variant and apply delete-and-rebuild-rule, returning to C5 Stage 6a. Change to approved creative: back to C5 Stage 5 for owner approval |
| C5-TH-07 | C5 Stage 8 pre-launch gate | C5 Stage 9 launch and commitment, then C11 | Pre-launch record, Threads Organic Growth Packet, Threads review plan | C5 Stage 8 passed; platform limits rechecked against a current platform record; owner approval recorded before any manual posting | Back to the stage that owns the defect. No owner approval: hold. Results missing at review: HOLD: Research Required at C11 |

### 4.3 C19 contracts

For Japanese Threads, C19-TH-01 replaces the destination of C19-05 with Stage 3a. C19-05 remains unchanged for X-only posts.

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C19-TH-01 | C19 Stage 3 x-hook-and-post-scorer-ja | C19 Stage 3a threads-organic-growth-ja | Hook and post score record, current Threads draft, Threads Input Record, Friction Seed Record and insight gate result | Stage 3 PASS: >= 27/30, no dimension below 4/5, Trial Intent >= 4/5, zero BLOCK. For Threads, the six required inputs are confirmed and the content entry pair passed | Stage 3 failure: existing C19-05 route. Missing Threads input: HOLD: Research Required to the requester. Missing or failed content entry: back to the content entry pair. X-only: follow C19-05 to Stage 4 |
| C19-TH-02 | C19 Stage 3a threads-organic-growth-ja | C19 Stage 4 social-feed-skepticism-simulator-ja | Threads Organic Growth Packet (drafts, QC Gate Results, Emoji/Symbol Decision Log, DRAFT ONLY) and the current Threads draft | Q1 to Q20 pass on the current draft, or an unchanged earlier PASS from C6 Stage 9a or C5 Stage 6a is reused with current inputs | Failed check: hold and apply delete-and-rebuild-rule; return to the drafting stage of the owning chain or to the author. At most 2 fix passes, then escalate to the owner |
| C19-TH-03 | C19 Stage 4 social-feed-skepticism-simulator-ja, through C19 Stage 5 when planned | C19 Stage 6 publishing-qa, then owner approval and exit to the owning chain | AntiSlopPreflightPack with the Threads Organic Growth Packet attached | Existing C19 Stage 4, Stage 5, and Stage 6 checks pass; the Threads packet matches the final draft; owner approval recorded before publishing | If the draft changed after Stage 3a, rerun Stage 3a before Stage 6 clears it. Other failures follow existing C19-06 to C19-08 routes. No owner approval: hold |

## 5. Routing test cases

Same columns as Router v6 Section 8. These cases are test data and are written, not yet run.

| Chain | Scenario (short) | Expected router result |
|---|---|---|
| C6 | Corporate marketer, strategy and readers decided, approved article ready, wants a weekly Japanese Threads plan instead of reposting X posts, all six Threads inputs supplied | Row 11, C6. Stage 9a plans the Threads slots; the X post proposed unchanged is CUT as a verbatim cross-post; content entry pair runs before drafting; gated DRAFT ONLY packet goes to disclosure checks and owner approval. Boundary check: the same request with Cadence Slots missing returns HOLD: Research Required naming Cadence Slots and produces no plan |
| C6 | Same marketer wants organic distribution on X only | Row 11, C6. Stage 9a is skipped; existing C6 Stage 9 path runs unchanged |
| C5 | Housing equipment maker, strategy and campaign creative approved, campaign includes Japanese Threads posts | Row 13, C5. Stage 6a runs inside Stage 6; gated packet continues to C5 Stages 7 and 8 |
| C19 | Corporate marketer, finished Japanese Threads post drafted, worried readers will scroll past it, draft and all six Threads inputs supplied | Row 10G, C19. Stage 3, then Stage 3a, then Stage 4. Boundary check: a finished X-only post goes from Stage 3 directly to Stage 4; a Threads post with two native Topic Tags fails Q5 at Stage 3a and does not advance |

## 6. Compatibility with other router changes

This addendum adds one file and edits no existing router file. It can merge independently of the open router changes: PR #34 (research-gate addendum), PR #35 (Router v6.1), PR #40 (chain gates and living documents), and PR #41 (CTA achievement test). The Threads stages carry their own decision-research-readiness-gate check, which is consistent with PR #34. If a later router version consolidates addenda, carry these stages, contracts, and test cases into it. PR #47 (the Threads skill) and PR #55 (the content entry pair) are already on main.

## Changelog

- 2026-12-29: Added this addendum. Wired threads-organic-growth-ja v1.0.1 as conditional C6 Stage 9a, C5 Stage 6a, and C19 Stage 3a, with the content entry pair before drafting, handoff contracts C6-TH-01 to C6-TH-10, C5-TH-01 to C5-TH-07, and C19-TH-01 to C19-TH-03, and four routing test cases.

## Skills Executed

- skill-to-chain-expansion-audit v1.0.1, aid-marketing-skills: PASS: existing chains already serve the job, so the skill is wired as a conditional upgrade without a new chain.
- threads-organic-growth-ja v1.0.1, aid-marketing-skills: PASS: inputs, outputs, gates, and handoffs read from main and used for the contracts.
- decision-research-readiness-gate v1.0.1, aid-marketing-skills: PASS: current router, skill inventory, open pull requests, and contract schema were available for this wiring decision.
