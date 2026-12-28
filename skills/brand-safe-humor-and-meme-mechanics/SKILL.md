---
name: brand-safe-humor-and-meme-mechanics
version: "1.0.0"
description: "Layer 1 brand-agnostic domain capability for drafting short, brand-safe humor, dry-wit, meme, and 大喜利 posts for social feeds. Applies comedy craft mechanics (Benign Violation, Incongruity-Resolution, Punch-Up-Only, extreme Word Economy), a hard Never Explain the Joke gate that rejects any draft adding a moral, commentary, or explanation after the punchline, and an Evidence-Backed Emoji/Symbol Gate with a refute-on-uncertainty tie-breaker that defaults any emoji or symbol with an uncertain or unverified cohort reading to zero. All brand specifics enter through generic slots: Brand Voice & House Style, Target Audience Cohort, Platform, Punch Targets, Off-Limits List, Meme Format Library, Receipt Store, and Slot Cap. Halts with HOLD: Research Required when cohort evidence or brand voice is missing. Produces DRAFT ONLY output. Strictly brand-agnostic, model-agnostic, and tool-agnostic."
---

# Brand-Safe Humor and Meme Mechanics

## F1 Header block
Skill slug: brand-safe-humor-and-meme-mechanics | Skill: Brand-Safe Humor and Meme Mechanics | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 1 brand-agnostic domain capability (marketing and social content; usable by any brand or project) | Scope: drafting and gating short humor, dry-wit, meme-format, and 大喜利 posts for social feeds, in any language, for any brand.
Scope statement: this skill produces only the Brand-Safe Humor Draft Packet at F3. It solves one problem: brand humor fails in predictable ways. It explains its own joke, punches at people or readers, piles on words the punch does not need, or adds emoji or symbols whose reading by the target audience is unknown. This skill applies four comedy craft mechanics, a hard Never Explain the Joke gate, and an Evidence-Backed Emoji/Symbol Gate, and returns draft posts with their gate results. It does not post, schedule, approve, or publish anything, does not define a brand's voice, and does not choose models or tools. Every brand, audience, or platform specific enters only through explicit generic input slots: Brand Voice & House Style, Target Audience Cohort, Platform, Punch Targets, Off-Limits List, Meme Format Library, Receipt Store, Slot Cap, and Brand Overlay Rules. Brand-level overrides, such as a brand that bans all emoji, enter through the Brand Voice & House Style slot. The skill names no brand, tagline, vendor, model, tool, or internal path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## Required Evidence Inputs
Before any draft output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Brand Voice & House Style (required):** the brand's register, sentence rhythm, punctuation policy, emoji and symbol policy, hashtag policy, and any brand-level humor overrides (for example a ban on all emoji, kaomoji, or exclamation marks), with the source document and date. A brand-level override is applied as written and is never relaxed by this skill. If missing or unconfirmed, stop.
2. **Target Audience Cohort (required):** who reads the posts, described by the cohort traits that change how humor, emoji, and symbols are read (for example age band, role, language, and platform habits), with the source and date. If missing or unconfirmed, stop.
3. **Cohort Emoji and Symbol Evidence (required unless the Brand Voice & House Style bans all emoji and symbols):** dated evidence on how the Target Audience Cohort reads each emoji, kaomoji, or symbol proposed for use, such as published surveys, research, or a controlled comparison on the brand's own account. Evidence from a different cohort, setting, or platform is recorded as indirect and does not by itself verify a reading. If no emoji or symbol is proposed, record "none proposed".
4. **Platform (required):** the feed or channel, its length limit, and any platform rules on formatting, links, or media, with source and date.
5. **Punch Targets (required):** the habits, processes, gaps, or the brand's own failures that the brand may joke about. If none is supplied, the skill does not write humor.
6. **Off-Limits List (optional):** brand-specific topics, words, or targets that must never appear. Added to the default off-limits list in Stage 3; never removes an item from it.
7. **Meme Format Library (optional):** formats the brand allows. Defaults to the eight generic formats in Stage 2.
8. **Receipt Store (optional):** real failures, outputs, or facts that may be used as receipts, each with its source and date. Without it, no draft may be presented as a real receipt.
9. **Slot Cap (optional):** the share of posts that may be humor, and spacing rules such as never two humor posts in a row.
10. **Brand Overlay Rules (optional):** any other project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1 (Brand Voice & House Style), input 2 (Target Audience Cohort), or input 3 (Cohort Emoji and Symbol Evidence, when an emoji or symbol is proposed and the brand does not ban all emoji and symbols) is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 (Platform) or input 5 (Punch Targets) is missing, also return **`HOLD: Research Required`**. Never invent brand voice rules, cohort readings, receipts, or evidence.

## F2 Source pin and evidence discipline
- Basis: brand-safe humor craft and emoji evidence review (2026-12-29): short brand humor works best when the violation is benign, the punch lands last, and nothing after the punch explains it; emoji and symbol choices follow dated cohort evidence, and any uncertainty resolves against emoji.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OBSERVED]` a pattern seen on live posts, not causal; `[CITED]` a published source listed in Sources; `[INFERRED]` a craft judgment; `[UNVERIFIED]` a reading or claim not confirmed by dated evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Benign Violation.** Humor comes from a violation that is at the same time seen as benign. The abstract of McGraw and Warren (2010) names three conditions that make a violation benign: an alternative norm that makes the situation acceptable, weak commitment to the violated norm, and psychological distance from the violation. For a brand, the safest violation is aimed at a habit, a process, or the brand itself, with distance created by exaggeration or self-deprecation. `[INFERRED]` Punching at people or named groups removes the benign part.
  2. **Incongruity-Resolution.** A setup builds an expectation and the punch breaks it; the reader then resolves the break. This is used as a general craft idea, not as a cited research finding. `[INFERRED]` On short feeds the setup is often the first line or the familiar format itself (an apology notice, a confession frame, a dialogue), so the setup can be very short. A good answer is unexpected but understandable once heard; if the reader cannot make the leap, add only the missing fact, never the explanation.
  3. **Punch-Up-Only.** The joke targets broken habits, broken processes, gaps between intention and result, or the brand's own failures. It never targets people, readers, customers, partners, competitors, or named groups.
  4. **Extreme Word Economy.** Every word must serve the setup or the punch. Ask of each clause whether the joke needs it, remove what it does not, and repeat until only what the joke needs remains. Shorter is not always better: keep what the reader needs to picture the scene.
  5. **Punch last.** The funniest word or turn lands at the end. Anything after the punch weakens it. `[INFERRED]` A line break before the punch works like a pause; punctuation such as 「。」 or 「…」 can serve as a beat when the brand voice allows it.
  6. **Observed format patterns.** In a live sample of humor posts read on 2026-12-29, the highest-engagement brand humor posts were one or two lines, aimed at the brand itself, and did not explain the joke. `[OBSERVED]` Some high-engagement brand posts used emoji or emoticons; a brand borrows structure, not decoration, and decoration follows the emoji gate. Meme-riding formats that depend on trends or timing age fast. `[INFERRED]`
  7. **Emoji evidence is cohort- and setting-dependent.** Published data shows emoji acceptance at work splits by age and gender, that some younger respondents read emoji combined with text as old-fashioned, that heavy use of emoji, kaomoji, and symbols was the top marker of an older-sounding writing style for respondents aged 10 to 24, and that age can change how facial emoji are read (see Sources). None of these sources measures a single wry-face emoji, and none shows that one emoji helps a dry-wit post with any cohort.
  8. **Refute on uncertainty.** An emoji or symbol is allowed only when dated evidence verifies that the Target Audience Cohort reads it as intended and the Brand Voice & House Style allows it. If the cohort reading is uncertain, unverified, indirect only, or conflicting, the emoji or symbol defaults to zero. Uncertainty resolves against emoji, never for it.
  9. **Model-agnostic and tool-agnostic.** Any drafting or checking method the requester chooses may be used; the packet never names or requires a specific AI model, vendor, platform tool, or script.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If Brand Voice & House Style, Target Audience Cohort, or required Cohort Emoji and Symbol Evidence is missing or unconfirmed, output `HOLD: Research Required` with each gap named, and stop. Do the same if Platform or Punch Targets is missing.

### Stage 1: Slot lock
Record each slot value with its source and date. Apply brand-level overrides from Brand Voice & House Style first. Merge the Off-Limits List with the default list in Stage 3. Choose the Meme Format Library (supplied, or the default eight formats).

### Stage 2: Format selection and drafting
Default Meme Format Library (generic descriptions; a brand may narrow it):
| ID | Format | Hook | Twist | Watch point |
|---|---|---|---|---|
| F-1 | Confession of an awkward truth | A soft lead-in such as "actually" | A small, true, slightly embarrassing fact about the brand itself | Keep it to one or two short lines |
| F-2 | Self-deprecating capability receipt | A real capability or track record | The capability does not produce the expected result | The receipt must be real, or labeled as a made example |
| F-3 | Genre-swap reveal | A familiar formal frame (apology, notice, release note) | The content inside the frame is not what the frame promises | The frame must be readable at a glance |
| F-4 | Before/after dialogue | Speaker labels set the scene | The last speaker line reverses the expected conclusion | Speakers stand for habits, not people to mock |
| F-5 | Escalating loop | A title line naming the roles | Repetition escalates while nothing changes | End on the loop, never on a line that explains it |
| F-6 | Literal-compliance receipt | The request, stated plainly | The words were obeyed, not the intent; the image or output is the proof | No lesson line after the caption |
| F-7 | Deadpan translation table | A one-sentence frame | The gap between what was said and what it meant is carried by the table | No caption explaining the gap |
| F-8 | Simile 大喜利 | The subject plus a lack ("X without Y") | A concrete comparison scene, not an abstraction | Never add a line or symbol that explains the comparison |

Drafting steps:
1. Pick one punch target from Punch Targets. If none fits, do not write humor.
2. Pick one format.
3. Write the ordinary version first, then shift exactly one thing.
4. Turn any explanation into a scene.
5. Write at least three candidates and choose one.
6. Put the punch last, with a line break before it as the beat when the format allows.

### Stage 3: Punch-Up-Only and off-limits check
Default off-limits list (a brand may add, never remove):
- People, named or implied: no mocking individuals, managers, juniors, customers, or readers.
- Agencies, outside partners, or competitors: no dunking, no naming them as the enemy.
- The reader segment: never named or mocked in reader-facing copy.
- Model, vendor, or tool names in reader-facing copy.
- News, disasters, politics, illness, or tragedy as joke material.
- Sarcasm aimed downward, smugness, or "gotcha" tone.
- Engagement bait: no asking for replies, quotes, likes, or follows.
- Invented failures or invented numbers presented as real receipts.
- Explaining the joke (Stage 4).

Target-of-joke check: name the target of each candidate in one phrase and classify it as `habit`, `process`, `gap`, `own failure`, `person`, `reader`, `group`, or `other`. Only the first four pass.

### Stage 4: Never Explain the Joke gate (hard)
A candidate FAILS if any of these is true:
1. Any clause after the punch restates or explains the twist.
2. Any line tells the reader what the joke means, why it is funny, or what lesson or moral to draw.
3. The setup carries detail the punch does not need.
4. A self-reply explains the metaphor, the comparison, or the lesson.
5. Any clause can be cut without losing the punch.
6. An emoji, kaomoji, or symbol acts as a cue telling the reader "this is a joke".

Self-reply rule: default is no self-reply. If a self-reply exists, it must add something new, such as a resource, a real receipt, or a next step, and it must never explain the joke. A self-reply that adds nothing new is deleted.

If the reader cannot make the leap, add only the missing fact, never the explanation, and recheck.

### Stage 5: Word Economy and brand voice check
- Cut every clause that can go without losing the punch, keeping what the reader needs to picture the scene.
- Apply the register, rhythm, length, punctuation, and hashtag rules from Brand Voice & House Style and the length limit from Platform.
- Concrete nouns over abstractions. Show a scene, not an explanation.

### Stage 6: Evidence-Backed Emoji/Symbol Gate
Count every Unicode emoji, kaomoji, and decorative symbol in the post text and in any self-reply.
1. If Brand Voice & House Style bans all emoji and symbols: allowed count is zero. Any count above zero FAILS.
2. Otherwise, for each emoji or symbol present, look up its cohort reading in Cohort Emoji and Symbol Evidence:
   - `VERIFIED_SAFE`: dated evidence for this Target Audience Cohort, on this Platform or a comparable setting, shows the reading is as intended, and the brand voice allows it. May stay.
   - `UNCERTAIN`, `UNVERIFIED`, indirect only, or conflicting: remove it. Default to zero.
3. No cohort-conditional exception is allowed unless cohort-level evidence for that exact emoji or symbol and that cohort is verified.
4. The wry tone comes from wording, line breaks, and the punch landing last, not from emoji.
5. `[INFERRED]` If a brand later wants to test an emoji, it needs a controlled comparison on its own account; until then the tie-breaker stands.

### Stage 7: Receipt and slot cap check
- Every receipt is traced to the Receipt Store. A draft built on an invented failure is labeled "made example" in the packet and is never presented as a real receipt.
- If a Slot Cap is supplied, record whether the planned placement respects it.

### Mandatory Structured Output Contract
```
# Brand-Safe Humor Draft Packet
Status: DRAFT ONLY (not approved, not posted)
Brand Voice & House Style: <source, date, overrides>
Target Audience Cohort: <cohort, source, date>
Platform: <feed, length limit, source, date>
Punch Targets: <list>
Meme Format Library: <supplied or default>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Candidates
| # | Format ID | Punch target | Target class | Candidate text | Kept |
|---|---|---|---|---|---|

## 2. Chosen Draft
<post text>
Self-reply: <none, or text with what new item it adds>
Receipt status: real (source, date) | made example | none

## 3. QC Gate Results
| # | Check | Type | Result | Fix |
|---|---|---|---|---|

## 4. Emoji/Symbol Decision Log
| Emoji or symbol | Brand voice rule | Cohort evidence (source, date) | Reading status | Decision |
|---|---|---|---|---|

## Handoff
- To brand voice review: <draft packet>
- To pre-publish review: <draft packet>
- To owner approval: <human-gate decisions>
```
<!-- END OUTPUT SPEC -->

### QC Gate Table
| # | Check | Type | Pass condition |
|---|---|---|---|
| Q1 | Evidence gate | checkable | Brand Voice & House Style, Target Audience Cohort, and required Cohort Emoji and Symbol Evidence present and dated; otherwise `HOLD: Research Required` |
| Q2 | Candidate count | checkable | At least three candidates written before choosing |
| Q3 | Post-punchline sentence check | checkable | Zero non-empty lines, sentences, or clauses after the punchline in the post body; any moral, commentary, or explanation after the punchline FAILS |
| Q4 | Explanation markers | checkable, then judgment | No line after the setup that states a lesson or meaning (for example a closing line that restates the twist); flagged lines reviewed by judgment |
| Q5 | Word economy | judgment | No clause can be cut without losing the punch; the scene the reader needs is kept |
| Q6 | Target-of-joke check | checkable on the declared target, then judgment | Declared target class is `habit`, `process`, `gap`, or `own failure`; no person, reader, customer, partner, competitor, or named group is the target |
| Q7 | Off-limits scan | checkable for listed terms, then judgment | No default or brand off-limits item appears |
| Q8 | Emoji/symbol count | checkable | Count of emoji, kaomoji, and decorative symbols is zero when the brand bans them, and zero for every emoji or symbol whose cohort reading is not `VERIFIED_SAFE` |
| Q9 | Joke-cue symbol | judgment | No emoji or symbol tells the reader "this is a joke" |
| Q10 | Self-reply | checkable for presence, then judgment | No self-reply, or a self-reply that adds a new item and explains nothing |
| Q11 | Brand voice and platform | checkable for listed punctuation, length, and hashtags | Register, punctuation, hashtag, and length rules from the slots are met |
| Q12 | Receipt status | checkable | Every real receipt traced to the Receipt Store; invented material labeled "made example" |
| Q13 | Draft status | checkable | Packet marked DRAFT ONLY; nothing posted, scheduled, or published |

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

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If Brand Voice & House Style, Target Audience Cohort, or required Cohort Emoji and Symbol Evidence is missing or unconfirmed, return `HOLD: Research Required` and stop.
2. Stage 1: lock slots and apply brand-level overrides.
3. Stage 2: pick one punch target and one format; write the ordinary version, shift one thing, turn explanation into a scene, write at least three candidates, and choose one.
4. Stage 3: run the Punch-Up-Only and off-limits check.
5. Stage 4: run the Never Explain the Joke gate, including the self-reply rule.
6. Stage 5: apply Word Economy and the brand voice and platform rules.
7. Stage 6: run the Evidence-Backed Emoji/Symbol Gate with the refute-on-uncertainty tie-breaker.
8. Stage 7: check receipts and slot cap; run the QC Gate Table and the F4 self-check; hand off the DRAFT ONLY packet.

## Handoff Contract
### Upstream Inputs
- Requester or brand owner: Brand Voice & House Style, Target Audience Cohort, Cohort Emoji and Symbol Evidence, Platform, Punch Targets, and optional Off-Limits List, Meme Format Library, Receipt Store, Slot Cap, and Brand Overlay Rules.
- `voice-system-builder`: may supply the Brand Voice & House Style slot.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: when a brand wants short humor, dry-wit, meme-format, or 大喜利 posts for a social feed.

### Downstream Handoffs
- `social-native-post-and-caption-writing`: may receive a passed humor draft for placement in the wider post plan.
- `social-feed-skepticism-simulator-ja`: pre-publish skepticism review of a Japanese humor draft.
- Brand voice review: confirms the draft follows the Brand Voice & House Style slot and any brand overlay.
- Owner approval: human-gate decisions stay with the owner.
- `publishing-qa`: may confirm hygiene of the packet before any release step.

## Worked Example (brand-agnostic)
Input: an invented neighborhood stationery shop brand wants one short humor post in Japanese. Brand Voice & House Style: plain spoken Japanese, no exclamation marks, no hashtags, zero emoji and zero kaomoji (brand-level ban). Target Audience Cohort: office workers in their 20s to 40s who follow the shop. Platform: a short-text social feed with a short length limit. Punch Targets: the shop's own habit of reorganizing shelves; customers misreading the shop name. Receipt Store: none supplied. Slot Cap: not supplied.

Illustrative result (abridged):
- Stage 0: brand voice and cohort supplied; cohort emoji evidence not needed because the brand bans all emoji. GO.
- Stage 2: format F-5 Escalating loop, punch target the shop's own shelf habit. Three candidates written.
  - Candidate A:
    > 棚を並べ替えた。
    > もっと見やすく並べ替えた。
    > 最初の並びに戻した。
  - Candidate B: Candidate A plus a closing line 「つまり、元が一番だったということです。」 Rejected by Q3 and Q4: a moral after the punchline.
  - Candidate C: Candidate A plus one emoji at the end. Rejected by Q8: the brand bans all emoji.
- Stage 3: target class `own failure`. PASS.
- Stage 6: emoji/symbol count 0. PASS.
- Chosen draft: Candidate A, receipt status none, Status DRAFT ONLY.

## Sources
- McGraw, A. P., and Warren, C. (2010). Benign Violations: Making Immoral Behavior Funny. Psychological Science, 21(8), 1141-1149. Abstract read: humor comes from a violation that is simultaneously seen as benign; three conditions make a violation benign (an alternative norm, weak commitment to the violated norm, psychological distance).
- Stand-up comedy writing tip, "Short Setups and Punchlines are Best." Secondary craft source: remove every word the joke does not need, and repeat until only what the joke needs remains.
- ことば座, 「大喜利の回答のコツ7選」 (2026-12-09). Secondary craft source: start from the ordinary answer, shift exactly one thing, turn explanation into a scene, keep only what gets across, and write several answers before choosing; shorter is not always better.
- SHE Inc. press release, workplace emoji survey (published 2025-09-24). 400 employed people aged 20 to 59. Overall, 42% find workplace emoji favorable and 58% not favorable; 76% of men and women in their 50s find it unfavorable. Workplace setting, not social feeds.
- Nulab research on emoji in business email and chat (2018). 1,009 valid responses. Respondents aged 24 or under had the highest share indifferent to emoji, and several said combining text and emoji feels old-fashioned.
- K-tai Watch, report on a survey on older-sounding writing style (2022-08-15). 597 respondents aged 10 to 24. Rank 1 feature: heavy use of emoji, kaomoji, and symbols.
- Umemura, Eto, and Kobayashi (2022). Age Differences in the Interpretation of Facial Emojis. Frontiers in Psychology. 2,000 respondents in Japan aged 20 to 59. Age can change how facial emoji are read; groups are broad.
- Live sample of 30 humor posts on a short-text social feed (read 2026-12-29). Purposive sample, observed, not causal: 20 of 30 carried no emoji, and the largest brand humor posts in the sample carried no emoji. No source in this review measures how a single wry-face emoji is read by any age cohort.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 1 brand-safe humor craft mechanics, default eight-format library, Punch-Up-Only and off-limits check, hard Never Explain the Joke gate, Evidence-Backed Emoji/Symbol Gate with refute-on-uncertainty tie-breaker, QC gate table, and DRAFT ONLY packet contract.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
