
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: friction-seed-stage-zero | Skill: Friction Seed Stage Zero | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Pair: Stage 0 of the two-step content entry pair; its output feeds the insight-first content gate (insight-first-content-gate), which is maintained separately from this library's main branch and is named in prose here. | Scope: the starting point of any content piece in any domain: long-form articles, slide decks, short social posts and threads, and carousels.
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
- `insight-first-content-gate` and `deliverable-objective-and-cta-definition` are both in this library now; run them from `skills/`.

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

## Anti-Patterns
- **Topic-born content:** starting from a subject label or framework name and filling the piece with definitions and lists.
- **Invented friction:** making up a tension or failure that no outside source shows.
- **Consensus thesis:** presenting the polite textbook answer as the point of the piece.
- **Soft crucible:** attacking the thesis with a weak objection so it passes easily.
- **Crucible after the outline:** testing the thesis only after structure and draft work has been spent.
- **Skipping ahead:** starting the outline before the insight-first content gate has tested the surviving thesis.

## Friction Seed Record
- friction_source: A campaign reported as a success on clicks produced fewer qualified sign-ups. | source type: public campaign post-mortem | locator: the dated post-mortem supplied in Outside Reality Sources | date: as supplied
- banned_consensus_take: Track more metrics and optimize the funnel continuously.
- crucible_attack_and_defense: attack: Clicks and sign-ups measure different audiences, so the gap may be normal. | defense: The post-mortem shows the same audience clicked and then left at the sign-up form, so the gap sits in the promise the click answered. | result: survived with revision
- surviving_thesis: Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce.

Topic check: the request was a bare topic, used only as a search area. Handoff: the Friction Seed Record goes to the insight-first content gate. No outline starts before that gate returns PASS.
