
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: insight-first-content-gate | Skill: Insight-First Content Gate | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Pair: Stage 1 of the two-step content entry pair; it consumes the Friction Seed Record produced by the Friction Seed Stage Zero skill (friction-seed-stage-zero), which ships in the same change and is named in prose here until it is on the main branch. | Scope: the content depth of any piece before structure, outline, or visual work, in any domain: long-form articles, slide decks, short social posts and threads, and carousels.
Core objective: a piece earns the reader's time only when it carries one non-obvious, evidence-backed insight that changes what the reader does next. Structure, outline, and visuals exist to carry and prove that insight, so the insight is tested before any of them is built.
Trigger: as soon as a Friction Seed Record exists and before any structure, outline, draft skeleton, or visual plan; and whenever a draft or plan is found to restate a safe truism, tour a framework, or pad itself for completeness.
Scope statement: this skill produces only the Insight-First Content Gate Record at F3, ending in PASS or HOLD. It does not mine the friction, write the outline, draft the piece, design visuals, or approve or publish anything. It does not stand alone: without the Friction Seed Record it returns HOLD. Every project, brand, or domain specific enters only through explicit generic input slots: Friction Seed Record, Format, Target Reader, Deliverable Objective / Target CTA, Evidence Store, Senior Practitioner Profile, Brand Voice & House Style, Owner for confirmation, and Project Overlay Rules.
Authoring method: every rule below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- Current location of the paired skill: `friction-seed-stage-zero` is in this library; open it by that slug.
- The Friction Seed Stage Zero skill is Stage 0 of the same pair. It finds the real-world friction, writes and bans the Consensus Take, and runs the Claim Crucible. This gate starts from its record and does not repeat that mining.
- `decision-research-readiness-gate` decides whether required evidence is present and dated. This gate uses it to confirm that the insight is evidence-backed, not invented.
- `insight-definition` explains why people keep behaving in a certain way, from research material. This gate does not produce a customer insight; it tests whether a content piece has one non-obvious insight worth building.
- `clear-useful-essay` audits a drafted essay for truth, importance, newness, and plain spoken language. This gate runs before any draft or outline exists and applies to every format.
- `idea-led-craft` gives craft direction so every visual and verbal choice serves one central idea. This gate decides earlier whether the insight is strong enough to build on.
- `content-type-optimizer` chooses which content types and formats to run. This gate does not choose formats; it tests the insight inside the chosen format.
- `output-quality-reader-simulator-ja` scores a drafted piece through simulated readers. This gate runs before drafting; the simulator checks the finished draft.
- The plain language intelligence test (maintained separately from this library's main branch) checks whether a claim can be said in plain words. This gate requires the insight sentence to be plain and points to that test for wording.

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

## Anti-Patterns
- **Truism:** a safe, polite claim whose opposite no smart person would defend.
- **Listicle completeness:** covering every part of a topic so the piece feels complete, while the insight disappears.
- **Framework tour:** organizing the piece as a walk through a framework instead of a proof of the insight.
- **Contrarian for show:** a surprising claim made to look bold, with no recorded evidence behind it.
- **Standing alone:** issuing a verdict without the Friction Seed Record.
- **Format exemption:** skipping the gate because the piece is short or visual.

## 1. Gate Output
The lines below are one filled example that shows the form of each field. Fill every field from this run's own record; never carry over the example's subject, reader, evidence or verdict.
- insight sentence: Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce.
- opposite statement: Report every metric, and more clicks always mean a better campaign.
- who would defend it: a marketing manager who puts clicks at the top of the monthly report.
- action changed: with the insight, the reader puts qualified sign-ups at the top of the next report; without it, the reader keeps reporting clicks first. changed: yes.
- evidence refs: the dated public campaign post-mortem named in friction_source.
- structure role: card 1 states the insight; middle cards show the post-mortem evidence; the final card gives the changed reporting step. A planned card listing every common reporting metric is padding and is cut.
- verdict: PASS.
