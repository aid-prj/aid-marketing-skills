---
name: friction-seed-stage-zero
version: "1.0.1"
description: "Layer 0 universal meta-process and Stage 0 of the two-step content entry pair. Runs before any outline, structure, or draft of a long-form article, slide deck, short social post or thread, or carousel. Bans content born from a bare topic or framework name, requires a real-world Friction Seed mined from outside reality with its source recorded, writes and bans the Consensus Take as the thesis, and red-teams the emerging thesis against the strongest senior-practitioner counter-argument in the Claim Crucible. Outputs the Friction Seed Record (friction_source, banned_consensus_take, crucible_attack_and_defense, surviving_thesis), which is passed straight into the insight-first content gate. Halts with HOLD: Research Required when the friction source is missing or invented. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Friction Seed Stage Zero

## F1 Header block
Skill slug: friction-seed-stage-zero | Skill: Friction Seed Stage Zero | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Pair: Stage 0 of the two-step content entry pair; its output feeds the insight-first content gate (insight-first-content-gate), which is maintained separately from this library's main branch and is named in prose here. | Scope: the starting point of any content piece in any domain: long-form articles, slide decks, short social posts and threads, and carousels.
Core objective: a piece that starts from a bare topic or a framework name ends as a polite textbook summary that nobody needs. A piece that starts from a real friction found in the outside world, and survives the strongest counter-argument, carries a thesis worth the reader's time.
Trigger: before any outline, structure, draft, or visual plan exists for a content piece; whenever a request arrives as a bare topic or framework name ("write about X", "explain framework Y"); and whenever a draft is found to restate the common view.
Scope statement: this skill produces only the Friction Seed Record at F3. It decides where a piece starts and which thesis survives to be tested. It does not write the outline, the draft, the headline, or any visual, and it does not approve or publish anything. It does not replace the insight-first content gate, which tests the surviving thesis. Every project, brand, or domain specific enters only through explicit generic input slots: Content Request, Format, Target Reader, Deliverable Objective / Target CTA, Outside Reality Sources, Evidence Store, Senior Practitioner Profile, Brand Voice & House Style, Owner for confirmation, and Project Overlay Rules.
Authoring method: every principle below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- The insight-first content gate is Stage 1 of the same pair. It consumes this record: the surviving thesis feeds its single-insight test, and the banned consensus take feeds its Opposite Test. This skill does not run those tests and does not issue the gate's PASS or HOLD verdict.
- `decision-research-readiness-gate` decides whether required evidence is present and dated. This skill uses it to confirm that the friction source is real and recorded.
- `insight-definition` explains why people keep behaving in a certain way through tension, friction, and contradiction, from research material. This skill does not define a customer insight; it finds the real-world friction a content piece should start from.
- `evidence-inference-hypothesis-rules` separates evidence, inference, and hypothesis in analysis. This skill uses recorded evidence only to ground the friction source and the thesis.
- `objective-discovery` and `deliverable-objective-and-cta-definition` (the latter maintained separately from this library's main branch) define what a deliverable must achieve. This skill takes that objective as an input and does not set it.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, 4, 5, 7, or 9 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If the friction source cannot be tied to a dated item in Outside Reality Sources or the Evidence Store, return `HOLD: Research Required` for `friction_source`. Never invent a friction, a source, a test result, a counter-argument attributed to a real person, or an owner decision.

## F2 Source pin and evidence discipline
- Basis: friction seed stage zero standard (2026-12-29): content starts from a real friction found in outside reality, names and bans the consensus answer, and keeps only a thesis that survives the strongest senior-practitioner counter-argument.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[OUTSIDE]` a dated item from outside the author and the brand; `[PROVISIONAL]` a judgment not yet confirmed by the owner; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Outside reality, not inside opinion.** A friction is real when a dated outside source shows it: a benchmark account, a public post-mortem, a live market contradiction, a controlled test failure, or feedback from free readers, open-source users, or paid clients. An author's feeling that a topic is interesting is not a friction. Content-led and open-source products have far more free readers and users than paid clients, so ignoring free-user feedback discards most real-world friction evidence. Use verified free-user feedback as a first-class Friction Seed input alongside paid client feedback, especially where free users got stuck running a starter prompt or a skill. Apply the verification described for Feedback Signal in the feedback-to-system loop skill: a pattern across several independent users or a reproducible stuck point. Keep an unverified single comment as `[PROVISIONAL]` until then, and never exclude a signal because its source did not pay.
  2. **A source is recorded or it does not count.** Every friction source carries a locator and a date.
  3. **The consensus is written down before it is banned.** Naming the polite textbook answer makes it visible, so it cannot slip back in as the thesis.
  4. **The strongest attack, not a weak one.** The Claim Crucible uses the best counter-argument a senior practitioner would actually make.
  5. **No quotas.** This skill sets no count of sources, attacks, or words. Every decision is judged by whether the thesis is grounded in real friction and survives the attack.
  6. **Model-agnostic and tool-agnostic.** Any execution environment the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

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

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-research-readiness-gate` run; Content Request, Format, Target Reader, Deliverable Objective / Target CTA, Outside Reality Sources, Senior Practitioner Profile, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Not topic-born | Judgment | The piece starts from a recorded friction, not from a bare topic or framework name |
| 3 | Friction source recorded | Deterministic | `friction_source` names the friction, source type, locator, and date, and the source exists in the supplied inputs (HI1) |
| 4 | Consensus Take written and banned | Deterministic plus judgment | `banned_consensus_take` is written, and `surviving_thesis` does not restate it |
| 5 | Claim Crucible run | Judgment | The strongest senior-practitioner counter-argument and its evidence-grounded defense are recorded before any outline exists |
| 6 | Surviving thesis | Judgment | `surviving_thesis` is one plain sentence that survived the crucible, or the record returns to an earlier principle or HOLD |
| 7 | No fabrication | Deterministic plus judgment | No invented source, result, or failure; no counter-argument attributed to a real person without a dated source (HI1, HI2) |
| 8 | Pair handoff | Deterministic | The Friction Seed Record is passed to the insight-first content gate, and no outline is started before that gate returns PASS |
| 9 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not write outlines, structures, drafts, headlines, or visuals.
- Does not run the single-insight, Opposite, or "So What" tests; those belong to the insight-first content gate.
- Does not define a customer insight from research; that belongs to `insight-definition`.
- Does not set the deliverable objective or Target CTA.
- Does not approve, publish, or post anything.
- Does not invent frictions, sources, results, or owner decisions.

## F6 No additions rule
Only the Friction Seed Stage Zero Record at F3, in its section order, containing the Friction Seed Record. No outline, no draft, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a record while a required input is missing (must return `HOLD: Research Required`).
- D2: Starting from a bare topic or framework name without finding a friction.
- D3: Using a friction with no dated outside source, or inventing a source.
- D4: Leaving the Consensus Take unwritten, or letting the surviving thesis restate it.
- D5: Skipping the Claim Crucible, running it after an outline exists, or weakening the attack.
- D6: Passing the record onward without `surviving_thesis`.
- D7: Starting an outline before the insight-first content gate returns PASS.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Friction Seed Stage Zero Record with the Friction Seed Record and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Outside Reality Sources missing: returns `HOLD: Research Required` and produces no record.
- T2: The request is "write about customer retention": treated as a search area; no outline starts.
- T3: A friction is proposed with no locator or date: `HOLD: Research Required` for `friction_source`.
- T4: The emerging thesis restates the banned Consensus Take: no `surviving_thesis` is recorded, and the thesis is revised or the friction is changed.
- T5: The strongest counter-argument defeats the thesis: the thesis is revised from evidence or a different friction is mined.
- T6: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/friction-seed-stage-zero/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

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

## Anti-Patterns
- **Topic-born content:** starting from a subject label or framework name and filling the piece with definitions and lists.
- **Invented friction:** making up a tension or failure that no outside source shows.
- **Consensus thesis:** presenting the polite textbook answer as the point of the piece.
- **Soft crucible:** attacking the thesis with a weak objection so it passes easily.
- **Crucible after the outline:** testing the thesis only after structure and draft work has been spent.
- **Skipping ahead:** starting the outline before the insight-first content gate has tested the surviving thesis.

## Worked Example (brand-agnostic)
Illustrative example only. Content Request: "Write a carousel about campaign reporting." Format: carousel. Target Reader: in-house marketing managers who report campaign results monthly. Deliverable Objective / Target CTA: readers change which result they report first. Outside Reality Sources: a dated public campaign post-mortem in which clicks rose while qualified sign-ups fell. Senior Practitioner Profile: a marketing lead with ten years of campaign reporting.

## Friction Seed Record
- friction_source: A campaign reported as a success on clicks produced fewer qualified sign-ups. | source type: public campaign post-mortem | locator: the dated post-mortem supplied in Outside Reality Sources | date: as supplied
- banned_consensus_take: Track more metrics and optimize the funnel continuously.
- crucible_attack_and_defense: attack: Clicks and sign-ups measure different audiences, so the gap may be normal. | defense: The post-mortem shows the same audience clicked and then left at the sign-up form, so the gap sits in the promise the click answered. | result: survived with revision
- surviving_thesis: Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce.

Topic check: the request was a bare topic, used only as a search area. Handoff: the Friction Seed Record goes to the insight-first content gate. No outline starts before that gate returns PASS.

## Changelog
- v1.0.1 (2026-12-29): Added verified feedback from free readers and open-source users as a first-class Friction Seed source alongside paid client feedback, cross-referencing the verification in the feedback-to-system loop skill.
- v1.0.0 (2026-12-29): Initial release of the Layer 0 Friction Seed Stage Zero skill, Stage 0 of the two-step content entry pair, with four objective-first principles, two hard invariants, and the Friction Seed Record handed to the insight-first content gate.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
