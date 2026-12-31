---
name: brand-safe-humor-and-meme-mechanics
version: "1.0.1"
description: "Drafts short, brand-safe humor, dry wit, meme, and 大喜利 posts for social feeds. Use when writing a joke post that must not explain itself after the punchline, and when an emoji's reading is uncertain. Holds if audience evidence or brand voice is missing. Drafts only."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Brand-Safe Humor and Meme Mechanics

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

If input 1 (Brand Voice & House Style), input 2 (Target Audience Cohort), or input 3 (Cohort Emoji and Symbol Evidence, when an emoji or symbol is proposed and the brand does not ban all emoji and symbols) is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 (Platform) or input 5 (Punch Targets) is missing, also return **`HOLD: Research Required`**. Never invent brand voice rules, cohort readings, receipts, or evidence. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If Brand Voice & House Style, Target Audience Cohort, or required Cohort Emoji and Symbol Evidence is missing or unconfirmed, output `HOLD: Research Required` with each gap named, and stop. Do the same if Platform or Punch Targets is missing. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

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
5. Write distinct supported candidates and choose one.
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
END OUTPUT SPEC
**How to use the default formats:** the eight formats are samples of two choices: the familiar frame the reader recognises, and the one thing that shifts inside it. Before choosing, look for the frames this Target Audience Cohort already uses about this category, and pair them with the supplied punch targets. A frame found this way may be used even if it is not in the table; describe it in the same columns.
**How to read the off-limits line on names:** it covers names used as the target or as decoration. The brand's own offer, and words the reader needs to know what the post is about, may be named.

### QC Gate Table
| # | Check | Type | Pass condition |
|---|---|---|---|
| Q1 | Evidence gate | checkable | Brand Voice & House Style, Target Audience Cohort, and required Cohort Emoji and Symbol Evidence present and dated; otherwise `HOLD: Research Required` |
| Q2 | Candidate range | checkable | Distinct alternatives examined against the same criteria before choosing |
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

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If Brand Voice & House Style, Target Audience Cohort, or required Cohort Emoji and Symbol Evidence is missing or unconfirmed, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Stage 1: lock slots and apply brand-level overrides.
3. Stage 2: pick one punch target and one format; write the ordinary version, shift one thing, turn explanation into a scene, write distinct supported candidates, and choose one.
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

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic); Sources.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
