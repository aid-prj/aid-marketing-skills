---
name: threads-organic-growth-ja
version: "1.0.3"
description: "Layer 1 brand-agnostic domain capability for planning and gating organic Japanese Threads posts and weekly Threads slot plans. Applies Threads-native format mechanics (multi-image carousels, planned link-free multi-part threads, author replies to comments, exactly 1 native Topic Tag, and the native Text Attachment as a controlled test), a KEEP / RESHAPE / MERGE / CUT format triage that rejects verbatim cross-posts from other feeds and bare link drops, and a zero-emoji humor tie-breaker that defaults any uncertain emoji or symbol to zero. All brand specifics enter through generic slots: Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, and Evidence Store. Halts with HOLD: Research Required when required inputs are missing. Produces DRAFT ONLY output. Strictly brand-agnostic, model-agnostic, and tool-agnostic."
---

# Threads Organic Growth (Japanese) / Threadsオーガニック成長設計（日本語）

## F1 Header block
Skill slug: threads-organic-growth-ja | Skill: Threads Organic Growth (Japanese) | Skill version: v1.0.3 (2026-12-29) | Layer: Layer 1 brand-agnostic domain capability (marketing and social content; usable by any brand or project) | Scope: planning, triaging, and gating organic Japanese Threads posts, replies, and weekly slot plans for any brand.
Scope statement: this skill produces only the Threads Organic Growth Packet at F3. It solves one problem: brands often treat Threads as a copy of another short-text feed, paste the same posts across, drop bare links, stack typed hashtags, and post back to back. Threads has its own format limits, ranking signals, and conversation habits. This skill chooses a Threads-native format for each slot, triages candidate formats with KEEP / RESHAPE / MERGE / CUT, applies the link, Topic Tag, spacing, reply, and emoji rules, and returns a DRAFT ONLY packet with gate results. It does not post, reply, follow, like, schedule, approve, or publish anything, does not define a brand's voice, and does not choose models or tools. Every brand, audience, or cadence specific enters only through explicit generic input slots: Brand Voice & House Style, Target Audience Cohort, Cadence Slots, Conversion Destination, Topic Tag List, Evidence Store, Candidate Formats, Source Posts From Other Feeds, Account Age, Platform Limits Record, and Brand Overlay Rules. Brand-level overrides, such as a brand that bans all emoji, enter through the Brand Voice & House Style slot. The skill names no brand, tagline, vendor, model, tool, monitored account, or internal path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

Complement rule: this skill plans and gates Threads format choices. It does not replace the Japanese social copy skill that writes native Threads copy, the visual packet skill that specifies carousel cards, or the pre-publish skepticism review for Japanese Threads posts. It hands off to them (see Handoff Contract).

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

## F2 Source pin and evidence discipline
- Basis: Japanese Threads ecosystem, format, and humor evidence review (2026-12-29). Threads is not a copy-paste mirror of other short-text feeds: it has its own length limits, a native Text Attachment, large swipe carousels, one native Topic Tag per post, standalone reply distribution, and same-account feed spacing.
- Evidence labels (working record only): `[SUPPLIED]` a dated record the requester provides; `[CITED]` a published source listed in Sources; `[OBSERVED]` a pattern seen on live posts, not causal; `[INFERRED]` a planning judgment; `[HYPOTHESIS]` an untested lift for this brand; `[UNVERIFIED]` a claim not confirmed by dated evidence; `[MISSING]` a required input not supplied.
- Platform limits (defaults; recheck against a current platform record before launch) `[CITED]`:
  - Main post or reply body: 500 characters. URLs, line breaks, and emoji all count.
  - Native Text Attachment: up to 10,000 characters, separate from the 500-character main post.
  - Carousel: up to 20 images or videos per post (video up to 5 minutes).
  - Links: up to 5 per post; the first URL renders the link card.
  - Native Topic Tag: 1 per post, at most 50 characters.
- Ranking and distribution signals `[CITED]`:
  - The For You feed models positive signals including Like, Reply, Repost, Quote, Screenshot (a save proxy), Profile Tap + Like, Follow Author, and Click / View, and negative signals including Scroll Past, Hide / Show Less, and Report. It also applies same-account feed spacing, so rapid back-to-back posts from one account are separated rather than stacked.
  - Replies can be recommended standalone in For You feeds to people who follow neither the original author nor the replier. Every outbound reply on another account's thread can therefore act as a discovery post for a cold audience.
- Format findings `[CITED]`, measured on other accounts and treated as `[HYPOTHESIS]` for any brand until measured on its own account:
  - Replying to comments on the account's own Threads posts: about +42% engagement (study of 128,000 Threads posts, February 2026).
  - Multi-image carousels: about 2.3x the engagement of text-only posts (East Asia and Japan study of about 6,000 posts, December 2026).
  - Planned, link-free multi-post threads: about 1.6x likes; threads of 3 or more parts about 2x. Putting an external link in part 2 underperformed single posts.
  - Main-post external links, measured before the December 20, 2026 link ranking change: about 40% fewer likes on average.
  - Typed `#` hashtags: no clear lift. The native Topic Tag (1 per post) was reported to lift views (March 2025).
  - External link ranking change (December 20, 2026): an early rollout to match posts with links to people likely to click. Japanese reach data after that change is `[UNVERIFIED]`, so direct links are a controlled test, never a default.
- Audience context for Japanese Threads `[CITED]`: about 20.78 million users in Japan (November 2026); about 70% of surveyed users spend under 30 minutes a day, in short gap-time sessions (survey of 536 users, April 2026). `[INFERRED]` Front-load the concrete scene or problem in line 1, and write in plain everyday Japanese.
- Humor and emoji evidence `[OBSERVED]`: in a live sample of 24 Japanese Threads humor, workplace observation, and 大喜利 posts (read 2026-12-29), 13 of 24 (54.2%) used no emoji, all 4 benchmark 大喜利 prompts from one large account used no emoji, and none contained a wry-face emoji. Logged-out post pages exposed no engagement counts, so emoji versus zero-emoji engagement on Japanese Threads is `[UNVERIFIED]`. Humor posts in the sample were short: median 92 characters, with 大喜利 prompts and the sharpest one-liners clustering at 17 to 53 characters.
- Refute on uncertainty: an emoji or symbol is allowed only when dated evidence verifies that the Target Audience Cohort reads it as intended and the Brand Voice & House Style allows it. If the cohort reading is uncertain, unverified, indirect only, or conflicting, the emoji or symbol defaults to zero. Uncertainty resolves against emoji, never for it.
- Planning ranges, not measured optima `[INFERRED]`: the character ranges, card counts, and reply windows in F3 are planning defaults from the review. They are not verified optima and may be changed by the brand's slots.
- Model-agnostic and tool-agnostic: any drafting, counting, or checking method the requester chooses may be used; the packet never names or requires a specific AI model, vendor, platform tool, or script.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If any required input is missing or unconfirmed, output `HOLD: Research Required` with each gap named, and stop. Before reusing any past hook, receipt, template, or post, including Source Posts From Other Feeds, run the reuse freshness check (gate 4 of Cross-Week Proof, Render, Reader Copy, and Reuse Gates). Before selecting any receipt or proof point, check the Series Receipt Ledger (gate 1). Before drafting, confirm that every cited long-form source exists and is verified (gate 9).

### Stage 1: Slot lock
Record each slot value with its source and date. Apply brand-level overrides from Brand Voice & House Style first. Record the Platform Limits Record, or the F2 defaults with their date. Record Account Age.

### Stage 2: Format triage (KEEP / RESHAPE / MERGE / CUT)
Triage formats, not topics. Topic scoring happens only inside surviving formats, in a separate step.
| ID | Format | Default verdict | Operational rule on Japanese Threads |
|---|---|---|---|
| T-1 | Framework carousel (planning default 6 to 10 cards, portrait 4:5) with a final execution card | KEEP | Card 1 states the problem or thesis at a glance; middle cards carry the steps or proof; the final card is a screenshot-ready reference with a short checklist and a copy-ready starter prompt, mirrored in the caption. Zero external link in the main post. Targets the Screenshot signal. |
| T-2 | Single proof or observation post (planning default 150 to 320 characters) | KEEP | One concrete scene, one process point, one takeaway. Zero link, or a searchable title cue for the Conversion Destination. |
| T-3 | Planned link-free multi-part thread (3 or more parts; planning default 180 to 300 characters per part) | KEEP | Each part stands alone. Zero external link in parts 1 and 2; an optional searchable title cue in the last part. |
| T-4 | Outbound practitioner reply on another account's thread (planning default 120 to 250 characters) | KEEP | Written as a standalone insight, because replies can be shown to non-followers. Zero self-promotion links. Manual only. |
| T-5 | Native Text Attachment (planning default 1,200 to 2,500 characters) with a direct link | RESHAPE (controlled test) | The main post (planning default 180 to 280 characters) gives standalone value and may carry the direct link to the Conversion Destination. The Text Attachment previews the full content natively. Run at the controlled-test frequency in Cadence Slots and compare with zero-link posts before scaling. |
| T-6 | Dry-wit, 大喜利, or warm observation (planning default 25 to 90 characters) | RESHAPE (cap and gate) | Humor slot share comes from Cadence Slots. Zero emoji unless the emoji gate allows one. Never explain the joke. Punch only at broken habits or processes. Craft rules come from the brand-safe humor and meme mechanics skill, named in prose because it is maintained separately from this library's main branch. |
| T-7 | Native poll or two-option craft pick (2 to 4 options, at most 25 characters per option, 24-hour duration) | RESHAPE | Used to collect real reader objections for the next review. Frequency comes from Cadence Slots. |
| T-8 | Verbatim cross-post from another feed | CUT | Text written for another feed's length and tone is not adapted to Threads. Rewrite natively or drop it. |
| T-9 | Generic tip lists or tool-specific hype | CUT | Fails the audience quality bar and tool-agnostic discipline. |
| T-10 | Bare link-drop post (headline plus URL only) | CUT | Carries no native value and invites Scroll Past. Merge the promotion into T-1 (profile cue or pinned post) or T-5 (Text Attachment preview). |

Verdict rules: KEEP means use as a core format. RESHAPE means use only with the stated cap, gate, or test. MERGE means fold into a surviving format. CUT means do not plan it. Every verdict records a one-line reason.

### Stage 3: Slot plan
1. Place only surviving formats into the Cadence Slots.
2. Check spacing: posts from the same account are at least the minimum spacing in Cadence Slots apart. If Cadence Slots gives no spacing, use a planning default of at least 3 hours and record it as a default.
3. Assign exactly 1 native Topic Tag from the Topic Tag List to each post. No typed `#` hashtag walls.
4. Plan the author reply loop: comments on the account's own posts get a manual reply within the author reply window in Cadence Slots (planning default 60 minutes).
5. Plan outbound replies as standalone insight posts within the daily reply time in Cadence Slots.
6. Place any humor slot within the humor slot share in Cadence Slots.
7. Place any T-5 controlled test at the controlled-test frequency in Cadence Slots, with its comparison format and review date.
8. Mark each slot as text-only or visual. A slot plan may reserve a visual for production, but before final review every visual slot must pass the visual render gate (gate 2); otherwise convert it to a standalone text-only slot.
9. Compare all planned slots for distinct reader problems, main points, proof, and structure (gate 8).

### Stage 4: Drafting rules per format
**Mandatory content entry pair before drafting (v1.0.1):** before any slot is drafted, outlined, or briefed for copy, run the two-step content entry pair in order: the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the Layer 0 insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Their rules are not restated here. Drafting starts only when the insight-first content gate returns PASS; on HOLD, or when the Friction Seed Record is missing, return to that pair. Format triage and slot planning may run before the pair.

- Line 1 carries the concrete scene or problem.
- Plain everyday Japanese; no internal jargon.
- Run the pre-flight duration scan before finalizing drafts. Reader copy contains no unverifiable time claims, no raw skill slugs, and no internal chain or skill codes (gate 3). Follow the `self_reference_policy` (gate 5), keep internal QA scores and audit numbers out of public copy (gate 6), and match every stated word or character count to the actual text (gate 10). This applies to the main post, thread parts, replies, Text Attachments, and carousel cards.
- Use only proof points that passed the Series Receipt Ledger check, and record each new use in the ledger before handoff (gate 1).
- Run the automated exact-substring check on every verbatim quote or real-output block (gate 7).
- Compare every finished slot with every other slot in the packet for duplication in substance or structure (gate 8).
- Every number, result, or failure is traced to the Evidence Store, or labeled "made example".
- Carousel cards: specify card count, card order, and the final execution card; hand the visual specification to the visual packet skill. A card specification is not a rendered visual; the final slot needs every rendered PNG and its text twin (gate 2).
- Copy drafting for each post may be handed to the Japanese social copy skill; this skill keeps the format, link, tag, and gate decisions.

### Stage 5: Link and conversion bridge
- Zero bare links. A direct link appears only in a T-5 controlled test, or where the brand's Conversion Destination rules explicitly allow it.
- Otherwise, bridge through the profile link, a pinned post, the final execution card, or a searchable title cue for the Conversion Destination.
- No engagement bait, such as offers to distribute material in exchange for likes, replies, or follows.

### Stage 6: Humor and emoji gate
- Humor drafts follow the brand-safe humor and meme mechanics skill: punch at broken habits or processes, never at people or readers, and never explain the joke.
- `[INFERRED]` Japanese Threads humor tends toward warm recognition and participatory 大喜利 prompts that invite a one-line reply.
- Count every Unicode emoji, kaomoji, and decorative symbol in each post, reply, and self-reply.
  1. If Brand Voice & House Style bans all emoji and symbols, the allowed count is zero.
  2. Otherwise, each emoji or symbol stays only if dated cohort evidence marks its reading `VERIFIED_SAFE` for the Target Audience Cohort and the brand voice allows it.
  3. `UNCERTAIN`, `UNVERIFIED`, indirect only, or conflicting: remove it. Default to zero.
- Apply the brand's punctuation policy, including any ban on exclamation marks.

### Stage 7: Account hygiene
- Manual human posting, replies, follows, and likes only. No automation, bots, or follow-for-follow loops.
- For a new account or its first week, apply conservative ceilings on daily posts, follows, outbound replies, and likes, and keep external links out of post bodies in the first days, unless the brand supplies its own dated hygiene record.
- **Threads API account check (v1.0.3).** Objective: find, before planning starts, every Threads account whose scheduling or analytics connection through the Threads API stops on 2027-03-22, so the break is planned for instead of discovered later. Platform record [CITED]: the official Threads API changelog post of 2026-12-22 says that, starting March 22, 2027, only public 18+ profiles will be able to use the Threads API; on that date, existing access tokens and app installs for profiles that do not meet this requirement will be revoked, and those profiles will not be able to authorize apps; public 18+ profiles are unaffected. Before Stage 1, list every Threads account in scope, including test and regional accounts, and record for each: public or private profile setting, whether the profile meets the 18+ requirement (as confirmed by the account owner, never guessed), and each connected scheduling or analytics tool that uses the Threads API. An account that is private or not 18+ and relies on such a tool is flagged API ACCESS ENDS 2027-03-22, with the owner and the date of the check. An unconfirmed setting is recorded 未確認, not assumed. Whether switching a profile back to public restores access, and what happens to manual posting in the Threads app, are not stated in that official post: record them as HOLD: Research Required until a current platform record confirms them. This skill connects, reconnects, and changes no account.

### Stage 8: Closed-loop review
- Record the review day from Cadence Slots.
- Track three signal layers: Threads signals (replies, reposts, quotes, profile taps, screenshots where visible), visits or saves at the Conversion Destination, and completed actions further down the brand's path.
- Compare each T-5 controlled test with zero-link posts over the same window.
- Rebalance rule `[INFERRED]`: if Threads reach rises while Conversion Destination results lag across two consecutive reviews, move one awareness slot to a proof or adoption format.
- Cut rule `[INFERRED]`: review a format for cutting after three clean runs in the bottom quartile.

### Mandatory Structured Output Contract
```
# Threads Organic Growth Packet
Status: DRAFT ONLY (not approved, not posted)
Brand Voice & House Style: <source, date, overrides>
Target Audience Cohort: <cohort, source, date>
Cadence Slots: <days, posts per day, spacing, reply time, reply window, humor share, test frequency>
Conversion Destination: <destination, cue, source, date>
Topic Tag List: <tags>
Evidence Store: <records, dates>
Platform Limits Record: <supplied record or F2 defaults, date>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Format Triage
| ID | Format | Verdict | Reason |
|---|---|---|---|

## 2. Slot Plan
| Slot | Day and time | Format ID | Topic Tag | Link rule | Spacing from previous post |
|---|---|---|---|---|---|

## 3. Drafts
| Slot | Main post text | Parts or cards | Text Attachment | Characters (main) | Emoji count | Evidence traced |
|---|---|---|---|---|---|---|

## 4. QC Gate Results
| # | Check | Type | Result | Fix |
|---|---|---|---|---|

## 5. Emoji/Symbol Decision Log
| Emoji or symbol | Brand voice rule | Cohort evidence (source, date) | Reading status | Decision |
|---|---|---|---|---|

## 6. Controlled Test Log
| Test slot | Comparison slot | Window | Metrics | Review date | Decision rule |
|---|---|---|---|---|---|

## Handoff
- To copy drafting: <slot plan and format decisions>
- To visual packet: <carousel card specifications>
- To pre-publish review: <draft packet>
- To owner approval: <human-gate decisions>
```
<!-- END OUTPUT SPEC -->

### QC Gate Table
| # | Check | Type | Pass condition |
|---|---|---|---|
| Q1 | Evidence gate | checkable | All required inputs, including the Series Receipt Ledger, present and dated; otherwise `HOLD: Research Required` |
| Q2 | Main post length | checkable | Every main post, reply, and thread part is at most 500 characters, counting URLs, line breaks, and emoji |
| Q3 | Text Attachment length | checkable | Every Text Attachment is at most 10,000 characters |
| Q4 | Carousel size | checkable | Every carousel has 2 to 20 media items; the final execution card is present when the format is T-1 |
| Q5 | Topic Tag count | checkable | Exactly 1 native Topic Tag per post, at most 50 characters, taken from the Topic Tag List |
| Q6 | Typed hashtags | checkable | Zero typed `#` hashtag strings |
| Q7 | Link count | checkable | At most 5 links per post; zero links in T-1, T-2, T-4, T-6, and T-7 posts; zero links in parts 1 and 2 of T-3 |
| Q8 | Bare link drop | checkable, then judgment | No post consists of a headline plus a URL only |
| Q9 | Verbatim cross-post | checkable | No Threads draft is identical to a supplied Source Post From Other Feeds |
| Q10 | Multi-part thread | checkable | T-3 has 3 or more parts |
| Q11 | Spacing | checkable | Consecutive posts from the same account meet the minimum spacing |
| Q12 | Humor share | checkable | Humor slots do not exceed the humor slot share in Cadence Slots |
| Q13 | Controlled test frequency | checkable | T-5 slots do not exceed the controlled-test frequency, and each has a comparison and review date |
| Q14 | Emoji and symbol count | checkable | Zero for every emoji or symbol whose reading is not `VERIFIED_SAFE`, and zero when the brand bans them |
| Q15 | Punctuation policy | checkable for listed marks | Brand punctuation rules met, including any exclamation mark ban |
| Q16 | Engagement bait | checkable for listed phrases, then judgment | No exchange of material for likes, replies, or follows |
| Q17 | Evidence trace | checkable | Every number, result, or failure traced to the Evidence Store, or labeled "made example" |
| Q18 | Never explain the joke | judgment | No humor draft adds a moral, commentary, or explanation after the punchline |
| Q19 | Native tone | judgment, hard fail for self-reference | Conversational, plain Japanese suited to Threads, not a stiff announcement; public copy follows the `self_reference_policy` in Brand Voice & House Style (gate 5) |
| Q20 | Draft status | checkable | Packet marked DRAFT ONLY; nothing posted, replied, scheduled, or published |
| Q21 | Series receipt ledger | checkable, hard fail | Required Series Receipt Ledger checked before every use; each proof point used once per series except as gate 1 allows; every use recorded. Missing ledger or insufficient fresh, verified receipts: `HOLD: Research Required` |
| Q22 | Visual render gate | checkable, hard fail | Every slot pointing to a visual has a rendered PNG and its text twin; otherwise the slot is text-only (gate 2) |
| Q23 | Reader copy claims and language | checkable, hard fail | Pre-flight duration scan run; zero unverifiable time claims, zero raw skill slugs, and zero internal chain or skill codes in cold reader copy (gate 3); overrides the made-example allowance in Q17 for time claims |
| Q24 | Reuse freshness | checkable, hard fail | Every reused hook, receipt, template, or post passed the reuse freshness gate before use (gate 4) |
| Q25 | Internal QA leakage | checkable, hard fail | No internal QA scores or audit numbers in public copy (gate 6) |
| Q26 | Verbatim quote integrity | checkable, hard fail | Every verbatim quote or real-output block passed the automated exact-substring check; every cut is marked (gate 7) |
| Q27 | Distinct slots | checkable, then judgment, hard fail | No two slots in the packet duplicate each other in substance or structure (gate 8) |
| Q28 | Verified long-form sources | checkable, hard fail | Every receipt cited from a long-form piece comes from an existing verified piece; otherwise `HOLD: Research Required` (gate 9) |
| Q29 | Word and character counts | checkable, hard fail | Every stated word or character count matches the actual count (gate 10) |

Any failed Q21 to Q29 check, or a failed self-reference check in Q19, fails the affected slot. The packet cannot be handed to owner approval until that slot is fixed or removed. A `HOLD: Research Required` result stops the packet.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | All required inputs supplied and confirmed; otherwise `HOLD: Research Required` with each gap named |
| 2 | Slots | Every slot value recorded with source and date; brand-level overrides applied first; no fixed brand cadence inserted |
| 3 | Triage | Every candidate format has a KEEP / RESHAPE / MERGE / CUT verdict and a reason; verbatim cross-posts and bare link drops are CUT |
| 4 | Format mechanics | Length, carousel, Topic Tag, link, spacing, and reply rules checked |
| 5 | Humor and emoji | Humor routed to the humor craft rules; every emoji or symbol logged; uncertain defaults to zero |
| 6 | Evidence | Receipts traced; invented material labeled; cited format findings labeled as hypotheses for this brand |
| 7 | Output contract | Packet follows the F3 section order and is marked DRAFT ONLY |
| 8 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero monitored account handles, zero internal paths, Brand Holotype Model written in full if mentioned, zero em dashes (U+2014) or horizontal bars (U+2015) |
| 9 | Cross-week proof, render, copy, and reuse | Q19 and Q21 to Q29 recorded for every slot; any hard fail stops handoff to owner approval |

## F5 Exclusions
- Does not post, reply, follow, like, schedule, approve, or publish; output is DRAFT ONLY.
- Does not define or change a brand's voice, house style, cadence, or emoji policy; it applies them from the slots.
- Does not set a fixed posting cadence, humor share, or test frequency for any brand.
- Does not write the final native copy or render carousel images; it hands those off.
- Does not claim that any cited format lift will hold for a brand; each lift stays a hypothesis until measured on the brand's own account.
- Does not invent brand voice rules, audience traits, receipts, numbers, or evidence.

## F6 No additions rule
Only the Threads Organic Growth Packet at F3, in its section order. No posted content, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing drafts while a required input is missing or unconfirmed (must return `HOLD: Research Required`).
- D2: Planning a verbatim cross-post from another feed or a bare link-drop post.
- D3: Using more or fewer than 1 native Topic Tag, or typed hashtag walls.
- D4: Putting an external link in a zero-link format, or in parts 1 or 2 of a multi-part thread, outside a declared controlled test.
- D5: Keeping an emoji or symbol whose cohort reading is uncertain or unverified, or overriding a brand-level emoji ban.
- D6: Inserting a fixed brand cadence, brand name, tagline, palette, or monitored account list into this skill.
- D7: Presenting an invented number or result as real, or presenting a cited format lift as proven for the brand.
- D8: Embedding a vendor or model name, internal path, internal ID, em dash, or horizontal bar.
- D9: Repeating a proof point within a series outside the exceptions in gate 1, or using one without checking the Series Receipt Ledger.
- D10: Pointing a slot to a visual without a rendered PNG and its text twin.
- D11: Writing an unverifiable time claim or a raw skill slug into reader copy.
- D12: Reusing a past hook, receipt, template, or post without a passing reuse freshness check.
- D13: Violating the `self_reference_policy` in public copy.
- D14: Putting internal QA scores or audit numbers in public copy.
- D15: Presenting a quote as verbatim without a passing automated exact-substring check, or cutting it without a truncation marker.
- D16: Duplicating another slot in the same packet in substance or structure.
- D17: Citing a receipt from a long-form piece that does not exist or is not verified.
- D18: Stating a word or character count that differs from the actual count.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Threads Organic Growth Packet with its six sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the reviewer. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Cadence Slots missing: returns `HOLD: Research Required` naming Cadence Slots and produces no plan.
- T2: A supplied X post is proposed unchanged for Threads: T-8 verdict CUT, and Q9 fails if the identical text appears in Drafts.
- T3: A post carries two native Topic Tags: Q5 fails.
- T4: A 3-part thread places the destination URL in part 2: Q7 fails.
- T5: A 大喜利 draft ends with one emoji, the brand voice is silent on emoji, and no dated cohort evidence covers it: the reading is `UNVERIFIED`, the emoji is removed, and the decision is logged.
- T6: A Text Attachment of 10,400 characters: Q3 fails.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the packet field names, the verdict tokens, the reading status tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Maintained at `skills/threads-organic-growth-ja/SKILL.md` in the brand-agnostic marketing skills library. Layer 1 brand-agnostic domain capability. Strictly brand-agnostic, model-agnostic, and tool-agnostic. New version beside old, never shorter.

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

## Worked Example (brand-agnostic)
Input: an invented regional public library account wants a one-week Japanese Threads plan. Brand Voice & House Style: calm plain Japanese, no exclamation marks, zero emoji (brand-level ban). Target Audience Cohort: local residents and office workers in their 20s to 50s. Cadence Slots: weekdays, 1 to 2 posts per day, at least 3 hours apart, 15 minutes a day for outbound replies, author replies within 60 minutes, humor at most 1 slot a week, controlled tests at most 1 a week. Conversion Destination: the library's event calendar page, cued by its searchable page title. Topic Tag List: `図書館`, `読書`. Evidence Store: the library's dated event list and lending records. Source Posts From Other Feeds: one short post written for another feed.

Illustrative result (abridged):
- Stage 0: all required inputs supplied and dated. GO.
- Stage 2: T-1 KEEP, T-2 KEEP, T-3 KEEP, T-4 KEEP, T-5 RESHAPE (controlled test), T-6 RESHAPE (cap and gate), T-8 CUT (verbatim cross-post), T-10 CUT (bare link drop).
- Stage 3: Monday carousel of 6 cards on how to reserve a study seat, Topic Tag `図書館`, zero link, final card with a short checklist. Tuesday 3-part link-free thread on finding books by theme, Topic Tag `読書`, title cue in part 3. Thursday T-5 controlled test with a Text Attachment preview of the monthly event list and the calendar link, compared with the Monday carousel.
- Stage 6: one humor candidate ended with an emoji. The brand bans emoji, so it was removed and logged.
- QC: Q5 exactly 1 Topic Tag per post, Q7 zero links outside the controlled test, Q9 no identical cross-post. Status DRAFT ONLY.

## Sources
- Platform transparency documentation on Threads feed ranking (December 14, 2026): modeled signals include Like, Reply, Repost, Quote, Screenshot, Profile Tap + Like, Follow Author, Click / View, Scroll Past, Hide / Show Less, and Report, plus same-account feed spacing.
- Platform guide on replies (December 7, 2026): replies can be recommended standalone in For You feeds to non-followers.
- Study of 128,000 Threads posts (February 2026): replying to comments on one's own Threads posts associated with about +42% engagement.
- East Asia and Japan format study of about 6,000 posts (December 2026): multi-image carousels about 2.3x text-only engagement; planned link-free multi-post threads about 1.6x likes, 3 or more parts about 2x; an external link in part 2 underperformed single posts; main-post external links about 40% fewer likes on average before December 20, 2026; typed hashtags no clear lift.
- Platform announcement on the native Topic Tag (March 2025): 1 Topic Tag per post, reported to lift views.
- Report on the external link ranking change (December 20, 2026): early rollout to match posts with links to people likely to click. Japanese reach data after the change not yet published.
- Platform developer and newsroom limits, as summarized by a Japanese Threads specification guide (updated 2026-12-10): 500 characters per post or reply; Text Attachment up to 10,000 characters; up to 20 carousel media; up to 5 links; 1 Topic Tag of at most 50 characters.
- Audience measurement for Japan (November 2026): about 20.78 million Threads users in Japan.
- Japanese user survey (April 2026, 536 respondents): about 70% spend under 30 minutes a day on Threads.
- Japanese guide on Threads actions that limit growth (read 2026-12-29): burst follows, mass likes, and repetitive posting can trigger spam restrictions; manual operation recommended.
- Official Threads API changelog post (December 22, 2026): starting March 22, 2027, only public 18+ profiles will be able to use the Threads API; existing access tokens and app installs for other profiles will be revoked, and those profiles will not be able to authorize apps; public 18+ profiles are unaffected.
- Live sample of 24 Japanese Threads humor, observation, and 大喜利 posts (read 2026-12-29): purposive sample, observed, not causal; 13 of 24 used no emoji; 4 of 4 benchmark 大喜利 prompts from one large account used no emoji; 0 of 24 contained a wry-face emoji; engagement counts not visible logged out.

## Cross-Week Proof, Render, Reader Copy, and Reuse Gates
Apply these ten gates to every Threads slot, including main posts, replies, thread parts, attachments, and text inside visuals. Record each gate result per slot. A high score never overrides a hard fail.

### 1. Series receipt ledger
- **Objective:** Readers of a series receive new proof in each slot and each week.
- **Why It Matters:** Genuine output quotes and research figures lose their value when readers see them again. In weekly reviews, receipts repeated between several pairs of weeks, including weeks after the first, and readers who recognized them doubted the breadth of the proof.
- **Guiding Principle:** The Series Receipt Ledger is a required input for every packet. Check it before using any receipt or proof point. Each proof point reaches the reader only once per series. Compare every week against every other week in the series, earlier and later, including planned and drafted weeks, not only against the first week. A receipt is the underlying output passage, source figure, or observed fact, not just its wording. Changing whitespace, line breaks, quotation marks, character width, or punctuation, shortening the excerpt, splitting the same passage, or paraphrasing the same proof point still counts as the same proof point.
- **Callback exception:** Apart from the primary-source statistic rule below, the only exception for a repeated proof point is one deliberate callback per week. The reader copy must explicitly frame it as a callback, for example 「先週紹介した例に戻ると」. A callback must also pass gate 4.
- **Primary-source statistics:** A primary-source stat may be cited again only as support for a new point that the series has not made before. It must never be the week's headline, meaning the main theme of the week or the opening hook, title, or lead visual that presents that theme. Record the new point in the ledger.
- **Example Implementation:** Keep one ledger per series, shared across channels read by the same audience. Keep one row per receipt and list every use within that row. Use these fields:
  - `receipt_id`: unique identifier.
  - `series_id`: the series covered by the ledger.
  - `receipt_type`: AI-output excerpt, primary-source quote or stat, or other proof.
  - `proof_point`: the claim the receipt proves.
  - `excerpt`: exact quoted text or figure.
  - `fingerprint`: hash of the normalized excerpt.
  - `source_ref` and `source_date`: where the receipt came from and when.
  - `verification_status` and `verification_ref`: whether the source is verified, and the record that confirms it.
  - `first_use_week`: the first week the receipt was used or assigned; empty if unused.
  - `uses`: list of every use, each with week, channel, slot or post identifier, the point supported in that use, and status (draft, approved, published, or withdrawn).
  - `callback_flag`: yes or no for each use, with the callback wording shown to the reader.
  - `headline_flag`: yes or no for each use, indicating whether the receipt is the week's headline.
  - `recorded_at`: date the entry was last updated.
  Keep unused verified receipts in the same ledger with no uses, separate from receipts that are not yet verified. Before adding a use, compare the candidate against all rows and all uses. After a use passes, record it before handoff. The first packet of a new series still supplies a ledger, which the requester may confirm contains no previous uses.
- **Hard fail:** The ledger is missing or incomplete, a proof point was used without checking it, or a proof point repeats within the series outside the callback exception or the primary-source statistic rule. A second callback in the same week, a callback not framed as one, or a repeated primary-source stat used as the week's headline also fails. If the ledger is missing, return **`HOLD: Research Required`**.
- **Insufficient receipts:** When there are not enough fresh, verified receipts for the planned slots, stop and return **`HOLD: Research Required`**, naming how many receipts are missing. The writer must not fall back to reusing old receipts.

### 2. Visual render gate
- **Objective:** Readers receive every visual that a post or slot promises.
- **Why It Matters:** A post that describes an attached comparison sheet without the image leaves readers looking for something that is not there, and they stop before acting.
- **Guiding Principle:** Any slot that points to a visual, whether in reader copy or in the slot plan, must have a rendered PNG plus its text twin. Otherwise the slot must be text-only, with no reference to a missing visual.
- **Example Implementation:** Open the actual PNG and confirm it matches the current slot. The text twin is a plain-text record of everything the image shows, including its words and the meaning of its layout. A visual brief, a placeholder, a planned filename, or a text twin alone does not satisfy this gate. If either part is missing, produce both or rewrite the slot so the text stands on its own, and remove the visual from the slot plan.
- **Hard fail:** Any slot points to a visual without both the rendered PNG and a matching text twin.

### 3. Verifiable time claims and plain reader language
- **Objective:** Readers can trust what the post promises and understand it without knowing internal terminology.
- **Why It Matters:** An unsupported speed promise such as 「30秒で」 or 「10分で」 makes skeptical readers doubt the whole post. A raw skill slug or an internal chain code inside reader copy means nothing to a cold reader.
- **Guiding Principle:** Reader copy contains no unverifiable time claims, no raw skill slugs, and no internal chain or skill codes. Every claim about duration, speed, or time saved needs a dated measurement or primary source that supports that exact claim under the stated conditions. Describe any process, category, or resource in plain words the reader understands.
- **Pre-flight duration block:** Before drafting is finalized and before scoring or final QC, scan all reader copy for `\d+分|\d+秒|数分`, including full-width digits. Also check other duration, speed, and time-saving claims that this pattern does not catch. Every unverified match fails. Run the scan again on the final copy after any rewrite.
- **Example Implementation:** Remove an unsupported 「30秒で」 or replace the phrase with wording that makes no time promise, such as 「その場で作る入力文」. Replace a hyphenated or underscored skill identifier, and any internal chain or skill code such as C1 or C9, with a plain Japanese description of what it does. Check the post, every reply and thread part, attachments, text inside images, and text twins. Internal working records may still name skills and codes.
- **Hard fail:** Reader copy contains any time claim without supporting evidence, or the pre-flight duration scan was not run. Reader copy contains any raw skill slug, or cold reader copy contains any internal chain or skill code. Labeling a time claim as a made example does not make it pass.

### 4. Reuse freshness check
- **Objective:** Anything carried over from the past still matches the current strategy.
- **Why It Matters:** A hook, receipt, template, or post that was correct when it was made can contradict a later change in mission, audience, positioning, or voice.
- **Guiding Principle:** Before reusing any past hook, receipt, template, or post, run the Layer 0 reuse freshness gate (reuse-freshness-gate). It is maintained separately from this library and is named in prose here. Apply its check against the current upstream strategy; its procedure is not restated here. This check happens at the moment of reuse. Updating dependent work after an upstream change belongs to the upstream change dependency cascade (upstream-change-dependency-cascade), and rebuilding an output that failed review belongs to the delete and rebuild rule (delete-and-rebuild-rule). Passing the freshness check does not permit a receipt that fails gate 1.
- **Example Implementation:** Record the freshness result for each reused item in the internal working record, including previously approved or locked items. If nothing is reused, record that no past material was reused.
- **Hard fail:** A reused item has no freshness check, is possibly stale, or cannot be checked because the current upstream strategy is unavailable. Hold it until it is revalidated or replaced with new material.

### 5. Self-reference policy
- **Objective:** The speaker in public copy sounds the way the house style says the brand speaks.
- **Why It Matters:** When a brand chooses an anonymous peer voice, naming itself in the third person makes the post sound like an organization talking about itself, and readers lose the sense of a peer sharing experience.
- **Guiding Principle:** Brand Voice & House Style supplies a `self_reference_policy` field. The field states the mode (anonymous peer voice, first-person voice, or named voice), the allowed self-reference expressions, the names and aliases that identify the speaker, and any explicit exceptions. Check every piece of public copy against that field. In anonymous peer voice, public copy does not name the brand, its accounts, or its aliases, and uses only the allowed expressions.
- **Example Implementation:** With an anonymous peer voice, write 「手元の公開前検証では」 instead of naming the brand followed by 「自身の公開前検証では」. Record the policy and the result in the internal working record.
- **Hard fail:** Public copy violates the supplied `self_reference_policy`. If the policy is missing or unconfirmed, stop and return **`HOLD: Research Required`**.

### 6. Internal QA scores and audit numbers
- **Objective:** Public copy gives readers information they can understand and use.
- **Why It Matters:** Internal review scores are opaque to cold readers and shift attention from the reader's problem to the producer's own checks.
- **Guiding Principle:** Keep internal QA scores, review averages, audit counts, and audit identifiers in internal working records. If the underlying finding helps the reader, describe that finding in plain language without exposing the internal scoring.
- **Example Implementation:** Replace an internal score such as 「CTA平均6.43/10」 or 「UX平均25.14/30」 with a plain, verified description of what readers experienced, or remove it. This extends the rule against inward process framing to every slot, reply, attachment, and visual.
- **Hard fail:** Public copy contains any internal QA score or internal audit number.

### 7. Verbatim quote integrity
- **Objective:** Readers can trust that text presented as a quote or real output is exactly what the source says.
- **Why It Matters:** A silent cut or rewrite inside quotation marks can change the meaning and removes conditions the source included.
- **Guiding Principle:** Before any block is labeled verbatim or real output (for example 「実出力より」), and before any other verbatim quote is used, run an automated exact-substring check against the source file. Any available method may run the check. Normalize only whitespace in both texts, then require the quoted text to occur as one contiguous substring of the source. Do not change punctuation, characters, or words.
- **Example Implementation:** If the quote is cut at the beginning, middle, or end, mark each cut with an ellipsis (「…」 or 「...」) or another clear truncation marker (「（中略）」). Split the quote at the markers and check that every remaining segment is an exact substring of the source, in the original order, and that each marker corresponds to omitted source text. If the source itself contains an ellipsis, a full exact match passes without splitting. A quote that only takes a complete sentence from a longer passage is still exact when that sentence is contiguous; if the quote stops before the source sentence ends, mark the cut. Record the source location and check result internally.
- **Hard fail:** The check was not run, the source is unavailable, or the quote does not match and no truncation marker identifies the cut. A truncation marker never permits rewritten words, reordered segments, or removal of a condition that changes the meaning.

### 8. Distinct slots within one packet
- **Objective:** Every slot in a packet gives the reader something new.
- **Why It Matters:** Readers who see the same point, proof, or pattern again within one week skip later posts.
- **Guiding Principle:** Compare every slot in a packet with every other slot, whether or not they are consecutive. No two slots may duplicate each other in substance or in structure. Different formats do not make the same content distinct. This extends the anti-formulaic check from consecutive posts and replies to the whole packet; gate 1 covers proof across the series.
- **Example Implementation:** Record for each slot its reader problem, main point, proof, and structural sequence. If two slots share the same point and proof, or follow the same sequence of opening, body, and closing moves, merge them or rebuild one around a distinct point and structure. Sharing a platform format alone is not duplication.
- **Hard fail:** Two slots in one packet duplicate each other in substance or in structure.

### 9. Verified long-form sources
- **Objective:** Every receipt attributed to a long-form piece can be traced to that piece.
- **Why It Matters:** A brief, a planned title, or a raw draft may never become the finished piece, and its contents may change before verification.
- **Guiding Principle:** When a packet cites a receipt from a long-form piece, that piece must already exist and be verified, and the cited receipt must appear in the verified version. Check this before drafting and again before handoff.
- **Example Implementation:** Record the long-form piece, its verified version, and the location of the receipt. A brief, outline, planned filename, placeholder, or unverified draft does not satisfy this gate. A made-example label does not replace a missing cited source.
- **Hard fail:** The cited long-form piece does not exist or is not verified, or the receipt is absent from it. Stop immediately and return **`HOLD: Research Required`**, naming the missing or unverified piece.

### 10. Accurate word and character counts
- **Objective:** Readers can rely on any count the copy states.
- **Why It Matters:** A stated count that differs from the actual text makes even small details look unchecked.
- **Guiding Principle:** Any word or character count stated in copy must match the actual count of the text it describes.
- **Example Implementation:** Count the final text after all edits, using the unit and counting convention the copy states, such as 「172文字」. If the convention for spaces or line breaks affects the result, make that convention clear. Update or remove the count if the text changes.
- **Hard fail:** A stated word or character count differs from the actual count, or was not checked against the final text.

## Changelog
- v1.0.3 (2026-12-29): Added the Threads API account check to Stage 7. From 2027-03-22 only public 18+ profiles can use the Threads API (official Threads API changelog post, 2026-12-22). Each Threads account in scope, including test and regional accounts, is checked for its public setting, the 18+ requirement, and connected scheduling or analytics tools before planning. Points not stated in the official post stay HOLD: Research Required.
- v1.0.2 (2026-12-29): Added objective-first hard fails Q21 to Q24, wired into inputs, evidence, slot planning, drafting, and self-check, for cross-week verbatim AI-output receipts, unrendered visuals, unverifiable time claims and raw skill slugs, and reuse without a freshness check. Extended the ledger to a required series-wide receipt ledger, and added hard fails for self-reference policy, internal QA leakage, automated verbatim checks, duplicate slots, unverified long-form sources, internal codes, and incorrect counts.
- v1.0.1 (2026-12-29): Wired the two-step Layer 0 content entry pair, the Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0 followed by the insight-first content gate (insight-first-content-gate) v1.0.0, as a mandatory step before Stage 4 drafting. Cross-reference only, no duplicated rules.
- v1.0.0 (2026-12-29): Initial release of the Layer 1 Japanese Threads organic growth mechanics, KEEP / RESHAPE / MERGE / CUT format triage, link and Topic Tag rules, Text Attachment controlled test, humor and emoji tie-breaker, generic cadence slots, QC gate table, and DRAFT ONLY packet contract.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
