---
name: insight-first-content-gate
version: "1.0.0"
description: "Layer 0 universal meta-process and Stage 1 of the two-step content entry pair. Runs after the Friction Seed Stage Zero skill and before any structure, outline, or visual work on long-form articles, slide decks, short social posts and threads, and carousels. Consumes the Friction Seed Record as a required input: the surviving thesis feeds the single non-obvious insight test, and the banned consensus take feeds the Opposite Test. Requires one non-obvious, evidence-backed insight in one plain sentence, a passed So What action test, and structure that only carries and proves the insight. Returns PASS or HOLD. Halts with HOLD: Research Required when the Friction Seed Record or required evidence is missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Insight-First Content Gate

## F1 Header block
Skill slug: insight-first-content-gate | Skill: Insight-First Content Gate | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Pair: Stage 1 of the two-step content entry pair; it consumes the Friction Seed Record produced by the Friction Seed Stage Zero skill (friction-seed-stage-zero), which ships in the same change and is named in prose here until it is on the main branch. | Scope: the content depth of any piece before structure, outline, or visual work, in any domain: long-form articles, slide decks, short social posts and threads, and carousels.
Core objective: a piece earns the reader's time only when it carries one non-obvious, evidence-backed insight that changes what the reader does next. Structure, outline, and visuals exist to carry and prove that insight, so the insight is tested before any of them is built.
Trigger: as soon as a Friction Seed Record exists and before any structure, outline, draft skeleton, or visual plan; and whenever a draft or plan is found to restate a safe truism, tour a framework, or pad itself for completeness.
Scope statement: this skill produces only the Insight-First Content Gate Record at F3, ending in PASS or HOLD. It does not mine the friction, write the outline, draft the piece, design visuals, or approve or publish anything. It does not stand alone: without the Friction Seed Record it returns HOLD. Every project, brand, or domain specific enters only through explicit generic input slots: Friction Seed Record, Format, Target Reader, Deliverable Objective / Target CTA, Evidence Store, Senior Practitioner Profile, Brand Voice & House Style, Owner for confirmation, and Project Overlay Rules.
Authoring method: every rule below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- The Friction Seed Stage Zero skill is Stage 0 of the same pair. It finds the real-world friction, writes and bans the Consensus Take, and runs the Claim Crucible. This gate starts from its record and does not repeat that mining.
- `decision-research-readiness-gate` decides whether required evidence is present and dated. This gate uses it to confirm that the insight is evidence-backed, not invented.
- `insight-definition` explains why people keep behaving in a certain way, from research material. This gate does not produce a customer insight; it tests whether a content piece has one non-obvious insight worth building.
- `clear-useful-essay` audits a drafted essay for truth, importance, newness, and plain spoken language. This gate runs before any draft or outline exists and applies to every format.
- `idea-led-craft` gives craft direction so every visual and verbal choice serves one central idea. This gate decides earlier whether the insight is strong enough to build on.
- `content-type-optimizer` chooses which content types and formats to run. This gate does not choose formats; it tests the insight inside the chosen format.
- `output-quality-reader-simulator-ja` scores a drafted piece through simulated readers. This gate runs before drafting; the simulator checks the finished draft.
- The plain language intelligence test (maintained separately from this library's main branch) checks whether a claim can be said in plain words. This gate requires the insight sentence to be plain and points to that test for wording.

## Required Evidence Inputs
Before any verdict is produced, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Friction Seed Record (required):** the record from the Friction Seed Stage Zero skill, with `friction_source` (including its locator and date), `banned_consensus_take`, `crucible_attack_and_defense`, and `surviving_thesis`. If the record is missing, incomplete, or has no `surviving_thesis`, stop and return **HOLD**.
2. **Format (required):** long-form article, slide deck, short social post or thread, carousel, or another named format.
3. **Target Reader (required):** who the piece is for, their role and situation, and what they already believe. If missing, stop, because non-obviousness is judged from the reader's side.
4. **Deliverable Objective / Target CTA (required):** the outcome the piece must produce and the concrete action the reader should take next. If missing, stop, because the So What test needs the reader's next action.
5. **Evidence Store (required):** the recorded evidence that supports the insight, each item with a locator and a date. The insight must be evidence-backed, not invented. If missing, stop.
6. **Senior Practitioner Profile (required):** the experienced practitioner who must be surprised by the insight and who might defend the opposite.
7. **Brand Voice & House Style (optional):** register and terminology rules supplied by the requester, used only as input and never written into this skill.
8. **Owner for confirmation (required):** the role authorized to confirm the insight, accept a HOLD, and decide what happens next.
9. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If the Friction Seed Record is missing or incomplete, return **HOLD** and send the request back to the Friction Seed Stage Zero skill. If input 2, 3, 4, 5, 6, or 8 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Never invent the Friction Seed Record, evidence, the reader's next action, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: insight-first content gate standard (2026-12-29): before structure, outline, or visual work, a content piece must carry one non-obvious, evidence-backed insight in one plain sentence that changes the reader's next concrete action.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[SEED]` a field taken from the Friction Seed Record; `[PROVISIONAL]` a judgment not yet confirmed by the owner; `[MISSING]` a required input not supplied.
- Discipline:
  1. **The seed comes first.** The insight sentence is built from `surviving_thesis`. A new thesis that did not pass Stage 0 is sent back there.
  2. **Evidence before sharpness.** A surprising claim with no recorded evidence is not an insight.
  3. **Judged from the reader.** Non-obviousness is judged against what the Target Reader and a senior practitioner already believe.
  4. **Action decides value.** An insight that changes nothing the reader does next has no value for the piece.
  5. **No quotas.** This gate sets no word count, section count, or number of insights beyond one. Every decision is judged by the rules below.
  6. **Model-agnostic and tool-agnostic.** Any execution environment the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 1a: Evidence gate and seed intake
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If the Friction Seed Record is missing or incomplete, output HOLD and return the request to the Friction Seed Stage Zero skill. On any other missing or unconfirmed required input, output `HOLD: Research Required` with each gap named.

### Stage 1b: Apply the four rules
Each rule states Objective, Why It Matters, Guiding Principle, and Example Implementation.

#### Rule 1. Single Non-Obvious Insight in One Plain Sentence
- **Objective:** the piece carries one insight, stated in one plain sentence, that a senior practitioner would not already assume.
- **Why It Matters:** a piece with several competing points, or with a point everyone already accepts, gives the reader nothing to hold on to. A senior practitioner who is not surprised will not trust, save, or share the piece.
- **Guiding Principle:** start from `surviving_thesis` in the Friction Seed Record and state it as one plain sentence: the insight sentence. Keep one insight only; if several compete, choose the one that best serves the Deliverable Objective / Target CTA and record the others as supporting points or cuts. Ask whether a senior practitioner matching the Senior Practitioner Profile would be surprised, or would say "I had not put it that way, and it changes how I see this." Then run the **Opposite Test**: write the opposite statement, starting from `banned_consensus_take`, and ask who would defend it. If no smart person would defend the opposite, the insight is a truism: return **HOLD**. Check that the insight sentence is supported by the Evidence Store; if it is not, return `HOLD: Research Required` and name the evidence needed.
- **Example Implementation:** insight sentence: "Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce." Opposite statement, from the banned Consensus Take: "Report every metric, and more clicks always mean a better campaign." A practitioner who reports clicks as the headline result would defend the opposite, so the insight passes the Opposite Test.

#### Rule 2. Mandatory "So What" Action Test
- **Objective:** the insight changes what the reader does next.
- **Why It Matters:** an interesting claim that leaves the reader's next action unchanged is trivia. The piece then entertains without serving the Deliverable Objective / Target CTA.
- **Guiding Principle:** write the reader's next concrete action if the insight is true, and the next concrete action if it were removed or false. If the two actions are the same, removing the claim does not change the reader's next concrete action, and the piece fails: return **HOLD**. The action must be concrete enough to observe, such as changing a reported metric, a decision, or a first step.
- **Example Implementation:** with the insight, the reader puts qualified sign-ups, not clicks, at the top of the monthly report. Without it, the reader keeps reporting clicks first. The action changes, so the test passes.

#### Rule 3. Ban Framework-First and Completeness-First Patterns
- **Objective:** structure exists only to carry and prove the insight.
- **Why It Matters:** a piece organized as a tour of a framework, or padded to cover every part of a topic, buries the insight and spends the reader's attention on material that changes nothing.
- **Guiding Principle:** before any outline, record what the structure must do: carry the insight and prove it. Any planned section, slide, post, or card that neither carries nor proves the insight is textbook padding and is cut or moved out of the piece. A framework may appear only as a tool that proves the insight, never as the organizing spine by default. This rule is checked again on the outline when one exists; if the outline tours a framework or pads for completeness, return **HOLD**.
- **Example Implementation:** a carousel planned as "five parts of a reporting framework" is a framework tour. Replanned as the insight, the evidence from the post-mortem, and the changed reporting step, it carries and proves the insight.

#### Rule 4. Universal Scope
- **Objective:** the same depth test applies to every content format, so no format becomes a place where truisms pass.
- **Why It Matters:** short formats and visual formats are often excused as too small for an insight, and they then fill with safe generalities.
- **Guiding Principle:** apply Rules 1 to 3 to long-form articles, slide decks, short social posts and threads, and carousels. The format changes how the insight is carried, never whether it is required. A passing insight sentence looks like this in each format:
  - **Long-form article:** "Teams that review AI drafts line by line spend more time than teams that first check whether the draft answers the brief."
  - **Slide deck:** "The approval stalls at the handoff between teams, not at the analysis, so the deck asks for one named owner per handoff."
  - **Short social post or thread:** "Posting more often did not grow replies for us; replying to other people's posts did."
  - **Carousel:** "A checklist card gets saved when it names the decision it helps with, not when it lists more steps."
  Each example passes only when recorded evidence supports it.
- **Example Implementation:** a thread whose first post says "Consistency is key to growth" fails Rule 1, because no smart person defends the opposite.

#### Hard invariants (labeled with why)
- **HI1. No invented evidence.** Every evidence reference points to a dated item in the Evidence Store or the Friction Seed Record. Why non-negotiable: accuracy boundary; an invented insight presented as fact misleads the reader and every downstream step.
- **HI2. No verdict without the seed.** No PASS is issued without a complete Friction Seed Record. Why non-negotiable: system integrity; a standalone verdict would bypass Stage 0 and let topic-born or consensus content through.

### Stage 1c: Verdict
- **PASS:** the Friction Seed Record is complete, Rules 1 to 4 pass, and the insight is evidence-backed. Structure, outline, and visual work may start.
- **HOLD:** any rule fails, the insight is a truism, the So What test fails, or the Friction Seed Record is missing. Record which rule failed and what must change. Return to the Friction Seed Stage Zero skill when the thesis itself must change.
- **`HOLD: Research Required`:** a required input or the evidence for the insight is missing.

### Mandatory Structured Output Contract
```
# Insight-First Content Gate Record
Friction Seed Record: present / missing | friction_source: <from record> | surviving_thesis: <from record> | banned_consensus_take: <from record>
Format: <long-form article / slide deck / short social post or thread / carousel / other>
Target Reader: <role, situation, current belief>
Deliverable Objective / Target CTA: <outcome and next concrete action>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Gate Output
- insight sentence: <one plain sentence, built from surviving_thesis>
- opposite statement: <the opposite, starting from banned_consensus_take>
- who would defend it: <the smart person or group who would defend the opposite, or none>
- action changed: <reader's next concrete action with the insight> vs <without it> | changed: yes / no
- evidence refs: <locator and date for each supporting item>
- structure role: <how the planned structure carries and proves the insight; padding named>
- verdict: PASS / HOLD / HOLD: Research Required | failed rule: <rule, or none>

## 2. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- On PASS: to the outlining, structure, or design skill for the format: <insight sentence, evidence refs, structure role>
- On HOLD: to the Friction Seed Stage Zero skill or the Owner for confirmation: <failed rule and what must change>
```

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Seed intake | Deterministic | Complete Friction Seed Record present with `surviving_thesis` and `banned_consensus_take`; otherwise HOLD (HI2) |
| 2 | Evidence gate | Deterministic | `decision-research-readiness-gate` run; Format, Target Reader, Deliverable Objective / Target CTA, Evidence Store, Senior Practitioner Profile, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 3 | Single insight | Deterministic plus judgment | Exactly one insight sentence, in plain words, built from `surviving_thesis` |
| 4 | Non-obvious | Judgment | A senior practitioner would be surprised, and the Opposite Test names who would defend the opposite; otherwise HOLD |
| 5 | So What | Judgment | Removing the claim changes the reader's next concrete action; otherwise HOLD |
| 6 | Structure serves insight | Judgment | Planned structure carries and proves the insight; no framework tour or completeness padding |
| 7 | Evidence-backed | Deterministic | Every evidence ref has a locator and a date and exists in the supplied inputs (HI1) |
| 8 | Scope | Deterministic | The format is recorded and the same rules were applied |
| 9 | Verdict | Deterministic | PASS only when checks 1 to 8 pass; otherwise HOLD or `HOLD: Research Required` |
| 10 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not mine the friction, write the Consensus Take, or run the Claim Crucible; those belong to the Friction Seed Stage Zero skill.
- Does not write outlines, drafts, headlines, or visuals.
- Does not choose content formats; that belongs to `content-type-optimizer`.
- Does not score finished drafts; that belongs to reader simulation skills such as `output-quality-reader-simulator-ja`.
- Does not approve, publish, or post anything.
- Does not invent evidence, the seed record, or owner decisions.

## F6 No additions rule
Only the Insight-First Content Gate Record at F3, in its section order. No outline, no draft, and no extra commentary sections.

## F7 Deviation classes
- D1: Issuing PASS without a complete Friction Seed Record (HI2).
- D2: Producing a verdict while another required input is missing (must return `HOLD: Research Required`).
- D3: Passing a truism, or an insight whose opposite no smart person would defend.
- D4: Passing an insight that does not change the reader's next concrete action.
- D5: Allowing a framework tour or completeness padding to stand as the structure.
- D6: Passing an insight with no recorded evidence, or inventing evidence (HI1).
- D7: Relaxing the rules for short or visual formats.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Insight-First Content Gate Record with the gate output and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A HOLD output is complete only when the failed rule or missing input is named.

## F10 Test hooks
- T1: Friction Seed Record missing: returns HOLD and sends the request back to the Friction Seed Stage Zero skill.
- T2: Insight sentence "Good reporting helps teams make better decisions": Opposite Test finds nobody who defends the opposite; HOLD as a truism.
- T3: A surprising insight that leaves the reader's next action unchanged: So What test fails; HOLD.
- T4: A planned outline that walks through every part of a framework: Rule 3 fails; HOLD.
- T5: A sharp insight with no dated evidence: `HOLD: Research Required`.
- T6: A short post is proposed as exempt because it is short: Rule 4 applies the same rules.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names and the PASS, HOLD, and `HOLD: Research Required` verdicts.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/insight-first-content-gate/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs, including the Friction Seed Record, and run `decision-research-readiness-gate`. Stop on a missing seed record or any other missing required input.
2. Rule 1: build the insight sentence from `surviving_thesis`, check that it is single, plain, and surprising, and run the Opposite Test from `banned_consensus_take`.
3. Rule 2: run the So What action test.
4. Rule 3: record what the structure must carry and prove, and name padding.
5. Rule 4: confirm the same rules were applied for the format.
6. Issue PASS, HOLD, or `HOLD: Research Required`, run the F4 self-check, and hand off.

## Handoff Contract
### Upstream Inputs
- The Friction Seed Stage Zero skill: the Friction Seed Record (`friction_source`, `banned_consensus_take`, `crucible_attack_and_defense`, `surviving_thesis`).
- Requester: Format, Target Reader, Deliverable Objective / Target CTA, Evidence Store, Senior Practitioner Profile, optional Brand Voice & House Style, Owner for confirmation, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.

### Downstream Handoffs
- On PASS, the outlining, structure, or design skill for the format: receives the insight sentence, evidence refs, and structure role before any outline or layout.
- `output-quality-reader-simulator-ja`: later checks the finished draft, including whether it stayed true to the passed insight.
- On HOLD, the Friction Seed Stage Zero skill or the Owner for confirmation: receives the failed rule and what must change.

## Anti-Patterns
- **Truism:** a safe, polite claim whose opposite no smart person would defend.
- **Listicle completeness:** covering every part of a topic so the piece feels complete, while the insight disappears.
- **Framework tour:** organizing the piece as a walk through a framework instead of a proof of the insight.
- **Contrarian for show:** a surprising claim made to look bold, with no recorded evidence behind it.
- **Standing alone:** issuing a verdict without the Friction Seed Record.
- **Format exemption:** skipping the gate because the piece is short or visual.

## Worked Example (brand-agnostic)
Illustrative example only. Format: carousel. Target Reader: in-house marketing managers who report campaign results monthly. Deliverable Objective / Target CTA: readers change which result they report first. Friction Seed Record from Stage 0:
- friction_source: a dated public campaign post-mortem in which clicks rose while qualified sign-ups fell.
- banned_consensus_take: Track more metrics and optimize the funnel continuously.
- crucible_attack_and_defense: attack: clicks and sign-ups measure different audiences. defense: the post-mortem shows the same audience clicked and left at the sign-up form. result: survived with revision.
- surviving_thesis: Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce.

## 1. Gate Output
- insight sentence: Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce.
- opposite statement: Report every metric, and more clicks always mean a better campaign.
- who would defend it: a marketing manager who puts clicks at the top of the monthly report.
- action changed: with the insight, the reader puts qualified sign-ups at the top of the next report; without it, the reader keeps reporting clicks first. changed: yes.
- evidence refs: the dated public campaign post-mortem named in friction_source.
- structure role: card 1 states the insight; middle cards show the post-mortem evidence; the final card gives the changed reporting step. A planned card listing every common reporting metric is padding and is cut.
- verdict: PASS.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 insight-first content gate, Stage 1 of the two-step content entry pair, consuming the Friction Seed Record, with four objective-first rules, the Opposite Test, the So What action test, two hard invariants, and a PASS / HOLD gate output.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
