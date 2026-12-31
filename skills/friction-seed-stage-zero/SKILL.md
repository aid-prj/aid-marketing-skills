---
name: friction-seed-stage-zero
version: "1.0.2"
description: "Starts content from a real-world friction, not from a bare topic. Use before outlining an article, slide deck, social post, thread, or carousel. Records the source, bans the consensus take, and tests the thesis against a strong counter-argument. Passes the record to insight-first-content-gate. Holds if the friction source is missing or invented."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Friction Seed Stage Zero

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** look for a real, dated friction first. If you find none, take the most likely one, list it as assumed, and write the piece without claiming it happened.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs
Before any record is produced, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Content Request (required):** the request as received, with its source and date, including any topic or framework name it names. If missing, stop.
2. **Format (required):** the intended format: long-form article, slide deck, short social post or thread, carousel, or another named format. If missing, stop.
3. **Target Reader (required):** who the piece is for, their role and situation, and what they already believe about the subject. If missing, stop, because the Consensus Take is judged from the reader's side.
4. **Deliverable Objective / Target CTA (required):** the outcome the piece must produce and the concrete action the reader should take next.
5. **Outside Reality Sources (required):** dated material from outside the author and the brand that can hold a real friction: benchmark accounts and their posts, public campaign post-mortems, live market contradictions, controlled empirical test results and failures, reader questions, feedback from free readers and open-source users, paid client feedback, or field observations. Each item carries a locator and a date. If none is supplied, stop.
6. **Evidence Store (required, may be the same as input 5):** the recorded evidence that can support or refute a thesis, each item with a locator and a date.
7. **Senior Practitioner Profile (required):** the experienced practitioner whose strongest counter-argument the Claim Crucible will use, described by role and experience. If missing, stop.
8. **Brand Voice & House Style (optional):** register and terminology rules supplied by the requester, used only as input and never written into this skill.
9. **Owner for confirmation (required):** the role authorized to confirm the friction source, accept or reject the surviving thesis, and decide what happens on HOLD.
10. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, 4, 5, 7, or 9 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If the friction source cannot be tied to a dated item in Outside Reality Sources or the Evidence Store, return `HOLD: Research Required` for `friction_source`. Never invent a friction, a source, a test result, a counter-argument attributed to a real person, or an owner decision. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
Name the piece's job first. Where its job is to argue or explain, run every step below. Where its job is something else, such as informing, offering, instructing, warning or giving pleasure, the seed is the dated real fact or occasion that makes the piece worth the reader's time now; record it as `friction_source`, and run the Consensus Take and Claim Crucible only on any claim the piece makes. Write "no thesis needed" in `surviving_thesis` with the reason when it makes none.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0a: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Stage 0b: Apply the four principles
Each principle states Objective, Why It Matters, Guiding Principle, and Example Implementation.

#### Principle 1. No Topic-Born Content
- **Objective:** every piece starts from a problem the reader actually meets, not from a subject label.
- **Why It Matters:** a piece that starts from a bare topic ("content marketing", "pricing") or a framework name has no tension to resolve. It drifts into definitions, lists, and a tour of the framework, and the reader learns nothing they did not already assume.
- **Guiding Principle:** if the Content Request is a bare topic or framework name, do not start outlining or drafting. Treat the topic as a search area only, and look for a real friction inside it (Principle 2). A topic may stay as the subject area of the piece; it may never be the reason the piece exists.
- **Example Implementation:** the request "write a post about onboarding" is a topic. The piece starts only when a real friction inside onboarding is found, such as new users who finish setup and still never reach the first useful result.

#### Principle 2. Real-World Friction Seed
- **Objective:** the piece is anchored in a real tension, failure, or contradiction that exists outside the author's head.
- **Why It Matters:** friction found in outside reality gives the piece something true and specific to explain. Friction invented to fit a topic produces claims that sound sharp but cannot be backed, and the reader loses trust when the claim is checked.
- **Guiding Principle:** mine the Friction Seed from Outside Reality Sources: benchmark accounts, public campaign post-mortems, live market contradictions, controlled empirical test failures, or verified feedback from free readers, open-source users, or paid clients (F2). Record the friction in one or two plain sentences, and record `friction_source` with its locator and date. If no dated outside source supports a friction, return `HOLD: Research Required` and name what source would supply it. Never invent a source, a result, or a failure.
- **Example Implementation:** a public post-mortem in which a campaign raised clicks but lowered qualified sign-ups is a Friction Seed. "Many marketers struggle with campaigns" is not, because no outside source shows it.

#### Principle 3. Write and Ban the Consensus Take
- **Objective:** the piece does not end up saying what the reader already believes or what any polite consultant would say.
- **Why It Matters:** the consensus answer is easy to write and feels safe, but it gives the reader no new reason to act. If it is not written down, it tends to return as the thesis in softer words.
- **Guiding Principle:** write the Consensus Take: the polite, textbook, consultant answer that the Target Reader would expect on this friction. Record it as `banned_consensus_take`. The thesis may answer, narrow, or overturn the Consensus Take, but it may not restate it. If the emerging thesis says the same thing as the Consensus Take, it is not a surviving thesis.
- **Example Implementation:** for the friction above, the Consensus Take might be "Track more metrics and optimize the funnel continuously." It is recorded and banned as the thesis.

#### Principle 4. Claim Crucible
- **Objective:** only a thesis that survives the strongest informed objection reaches the next gate.
- **Why It Matters:** a thesis that has not met its best counter-argument often fails later, in front of the reader or a reviewer, after outline and draft work has been spent on it.
- **Guiding Principle:** before any outline exists, state the emerging thesis in one plain sentence. Then write the strongest counter-argument a senior practitioner matching the Senior Practitioner Profile would make, and the defense, grounded in the Evidence Store. Record both as `crucible_attack_and_defense`. If the thesis survives, record it as `surviving_thesis`, revised if the attack exposed a needed condition or limit. If it does not survive, revise the thesis from the evidence or return to Principle 2 for a different friction. Never weaken the attack to let the thesis pass.
- **Example Implementation:** attack: "Clicks and sign-ups measure different audiences, so the gap may be normal." Defense: the post-mortem shows the same audience clicked and then left at the sign-up form, so the gap is in the promise, not the audience. The thesis survives with that condition.

#### Hard invariants (labeled with why)
- **HI1. No invented sources.** `friction_source` and every evidence reference point to a dated item that exists in Outside Reality Sources or the Evidence Store. Why non-negotiable: accuracy boundary; an invented source presents a fabrication as reality and misleads every downstream step.
- **HI2. No fabricated attribution.** A counter-argument is never attributed to a real named person unless a dated source records that person making it. Why non-negotiable: accuracy and fairness boundary.

### Stage 0c: Hand the record to the insight-first content gate
Pass the completed Friction Seed Record straight into the insight-first content gate. Do not start an outline, structure, draft, or visual plan before that gate returns PASS.

### Mandatory Structured Output Contract
```
# Friction Seed Stage Zero Record
Content Request: <request as received, source, date>
Format: <long-form article / slide deck / short social post or thread / carousel / other>
Target Reader: <role, situation, current belief>
Deliverable Objective / Target CTA: <outcome and next concrete action>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 0. Topic Check
Request is a bare topic or framework name? yes / no | Search area used: <topic>

## Friction Seed Record
- friction_source: <the friction in one or two plain sentences> | source type: <benchmark account / public campaign post-mortem / live market contradiction / controlled empirical test failure / free reader or open-source user feedback / paid client feedback / other outside source> | locator: <document, URL, or record> | date: <date>
- banned_consensus_take: <the polite textbook consultant answer, in one sentence>
- crucible_attack_and_defense: attack: <strongest senior-practitioner counter-argument> | defense: <defense grounded in the Evidence Store> | result: survived / survived with revision / did not survive
- surviving_thesis: <one plain sentence, or none>

## 1. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To the insight-first content gate: <the Friction Seed Record, unchanged>
- To Owner for confirmation: <open questions, or the HOLD and its missing source>
```

END OUTPUT SPEC

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Principle 1: check whether the request is a bare topic or framework name, and treat it as a search area only.
3. Principle 2: mine and record the Friction Seed with its dated outside source.
4. Principle 3: write and ban the Consensus Take.
5. Principle 4: run the Claim Crucible and record the surviving thesis.
6. Run the F4 self-check and pass the Friction Seed Record to the insight-first content gate.

## Handoff Contract
### Upstream Inputs
- Requester: Content Request, Format, Target Reader, Deliverable Objective / Target CTA, Outside Reality Sources, Evidence Store, Senior Practitioner Profile, optional Brand Voice & House Style, Owner for confirmation, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before any outline, structure, draft, or visual plan of a content piece.

### Downstream Handoffs
- The insight-first content gate: receives the Friction Seed Record unchanged. `surviving_thesis` feeds its single-insight test, and `banned_consensus_take` feeds its Opposite Test.
- Owner for confirmation: receives open questions and any HOLD with its missing source.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns; Friction Seed Record.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
