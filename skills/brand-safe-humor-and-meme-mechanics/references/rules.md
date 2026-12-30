
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: brand-safe-humor-and-meme-mechanics | Skill: Brand-Safe Humor and Meme Mechanics | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 1 brand-agnostic domain capability (marketing and social content; usable by any brand or project) | Scope: drafting and gating short humor, dry-wit, meme-format, and 大喜利 posts for social feeds, in any language, for any brand.
Scope statement: this skill produces only the Brand-Safe Humor Draft Packet at F3. It solves one problem: brand humor fails in predictable ways. It explains its own joke, punches at people or readers, piles on words the punch does not need, or adds emoji or symbols whose reading by the target audience is unknown. This skill applies four comedy craft mechanics, a hard Never Explain the Joke gate, and an Evidence-Backed Emoji/Symbol Gate, and returns draft posts with their gate results. It does not post, schedule, approve, or publish anything, does not define a brand's voice, and does not choose models or tools. Every brand, audience, or platform specific enters only through explicit generic input slots: Brand Voice & House Style, Target Audience Cohort, Platform, Punch Targets, Off-Limits List, Meme Format Library, Receipt Store, Slot Cap, and Brand Overlay Rules. Brand-level overrides, such as a brand that bans all emoji, enter through the Brand Voice & House Style slot. The skill names no brand, tagline, vendor, model, tool, or internal path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Brand Voice & House Style and Target Audience Cohort supplied and confirmed; cohort emoji evidence supplied when needed; otherwise `HOLD: Research Required` with each gap named |
| 2 | Slots | Every slot value recorded with source and date; brand-level overrides applied first |
| 3 | Craft | Benign Violation, Incongruity-Resolution, Punch-Up-Only, and Word Economy applied to the chosen draft |
| 4 | Never Explain the Joke | Post-punchline sentence check passed; no moral, commentary, explanation, or joke-cue symbol |
| 5 | Emoji/Symbol Gate | Every emoji or symbol logged with brand rule, cohort evidence, reading status, and decision; uncertain defaults to zero |
| 6 | Receipts | Real receipts traced; invented material labeled |
| 7 | Output contract | Packet follows the F3 section order and is marked DRAFT ONLY |
| 8 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal paths, Brand Holotype Model written in full if mentioned, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not post, schedule, approve, or publish; output is DRAFT ONLY.
- Does not define or change a brand's voice, house style, or emoji policy; it applies them from the slot.
- Does not research cohort emoji readings itself; it names the gap and returns `HOLD: Research Required`.
- Does not write long-form comedy, scripts, or stand-up material.
- Does not claim engagement lift for any format; format lift stays untested until measured on the brand's own account.
- Does not invent brand voice rules, cohort readings, receipts, or evidence.

## F6 No additions rule
Only the Brand-Safe Humor Draft Packet at F3, in its section order. No posted content, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing drafts while Brand Voice & House Style, Target Audience Cohort, or required Cohort Emoji and Symbol Evidence is missing or unconfirmed (must return `HOLD: Research Required`).
- D2: Keeping a moral, commentary, explanation, or lesson after the punchline, in the post or in a self-reply.
- D3: Keeping an emoji or symbol whose cohort reading is uncertain or unverified, or overriding a brand-level emoji ban.
- D4: Punching at a person, reader, customer, partner, competitor, or named group.
- D5: Presenting an invented failure or number as a real receipt.
- D6: Relaxing a brand-level override supplied through Brand Voice & House Style.
- D7: Embedding a brand name, tagline, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Brand-Safe Humor Draft Packet with its four sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the reviewer. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Target Audience Cohort missing: returns `HOLD: Research Required` and produces no drafts.
- T2: Brand Voice & House Style missing: returns `HOLD: Research Required` naming Brand Voice & House Style.
- T3: A candidate ends with a line that restates the twist: Q3 and Q4 fail; the line is cut and the draft rechecked.
- T4: A simile 大喜利 candidate ends with one wry-face emoji, the brand voice is silent on emoji, and no dated cohort evidence covers that emoji: the reading is `UNVERIFIED`, the emoji is removed, and the decision is logged.
- T5: Brand Voice & House Style bans all emoji, and cohort evidence is not supplied: no HOLD is needed for cohort emoji evidence, and any emoji FAILS Q8.
- T6: A dialogue candidate makes the manager the butt of the joke: Q6 fails; rewrite so the habit, not the person, is the target.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the packet field names, the reading status tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Maintained at `skills/brand-safe-humor-and-meme-mechanics/SKILL.md` in the brand-agnostic marketing skills library. Layer 1 brand-agnostic domain capability. Strictly brand-agnostic, model-agnostic, and tool-agnostic. New version beside old, never shorter.
