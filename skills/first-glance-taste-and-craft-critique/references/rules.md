
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: first-glance-taste-and-craft-critique | Skill: First-Glance Taste and Craft Critique | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the last inspection before any rendered visual, slide, diagram, chart, carousel, graphic, or long-form document is presented to its owner, reviewer, or audience, in any domain.
Trigger: before presenting any rendered visual, slide, diagram, chart, or long-form deliverable, and again after every rebuild. Apply this skill after the domain quality and taste gates have run, and before the deliverable is shown as ready.
Scope statement: this skill produces only the First-Glance Critique Record at F3. It solves one problem: a deliverable can pass every mechanical check and still look like a generic wireframe, a prototype, or a bloated draft to a discerning human reader. Mechanical checks confirm that rules were followed; they do not confirm that the result earns trust at first glance. A cold inspection of the rendered artifact, from the viewpoint of the target reader or a senior creative director, catches what checklists miss. This skill does not define detailed design, typography, or copy criteria, does not approve publication, and does not replace domain gates; it decides whether the artifact is ready to present. Every project, brand, or domain specific enters only through explicit generic input slots: Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, Brand Voice & House Style, Domain Taste and Design Gates, Gate Results, Owner for confirmation, and Project Overlay Rules.
Companion processes: domain taste and design gates hold the detailed criteria for their deliverable types, such as `diagram-clarity-and-taste-gate-ja`, `corporate-slide-deck-architecture-and-design`, `readable-slide-design-check`, `slide-visual-qa-loop-ja`, `slide-quality-review-simulator-ja`, and `output-quality-reader-simulator-ja`; the visual copy conciseness process removes prose bloat from visual copy before rendering; `publishing-qa` runs the final pre-publication check. This skill points to those gates for criteria and records their results, and does not restate their rules. When a failed critique reveals a system gap, the root-cause-before-action triage process decides whether the cause is a missing, unwired, or skipped skill, or a wrong objective.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Rendered artifact inspected | Actual render viewed at every named viewing condition; not judged from source files or exit codes alone |
| 3 | Cold reader viewpoint | Inspected as a first-time viewer from the Target Reader or senior creative director viewpoint |
| 4 | Three questions answered | All three questions answered yes, maybe, or no, each with observed evidence from the render |
| 5 | Clear yes rule | Any maybe or no recorded as FAIL; artifact not presented as ready on FAIL |
| 6 | Criteria by reference | Detailed criteria taken from the Domain Taste and Design Gates and referenced, not restated |
| 7 | Rebuild and re-inspect | On FAIL, bottlenecks named, artifact rebuilt from real templates and governing skills, and re-inspected cold until all three are yes or an owner exception is recorded |
| 8 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not define detailed design, typography, layout, or copy criteria; those live in the domain taste and design gates.
- Does not approve publication or release; that stays with the Owner for confirmation and `publishing-qa`.
- Does not judge artifacts that have no rendered form; for unrendered drafts, record that the critique waits for the render.
- Does not invent gate results, reader reactions, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the First-Glance Critique Record at F3, in its section order. No redesigned artifact presented inside the record, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a critique while the Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Judging from source files, markup, or check exit codes instead of the rendered artifact.
- D3: Judging with credit for effort, intent, or earlier versions instead of a cold inspection.
- D4: Recording a maybe as a pass.
- D5: Presenting an artifact as ready while any question lacks a clear yes.
- D6: Restating domain design or copy criteria instead of referencing the domain gates.
- D7: Hand-patching the render instead of rebuilding from real templates and governing skills, or skipping re-inspection after a rebuild.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the First-Glance Critique Record with its six sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Rendered Artifact missing, only source markup supplied: returns `HOLD: Research Required`.
- T2: An artifact passes all mechanical checks but looks like a wireframe at first glance: Question 1 is no, verdict FAIL.
- T3: A diagram whose labels repeat the surrounding text: Question 2 is no, verdict FAIL, rebuild note points to the visual copy conciseness process or the domain gate.
- T4: Question 3 answered maybe: verdict FAIL.
- T5: A rebuilt artifact is presented without a new cold inspection: Step 5 fails.
- T6: The record copies detailed criteria from a domain gate: QC check 6 fails.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the three question names, the PASS / FAIL verdict, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/first-glance-taste-and-craft-critique/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Checklist equals quality.** Treating passed mechanical checks as proof that the artifact is good. Checks confirm compliance, not craft. Inspect the render cold.
- **Judging the source.** Reviewing markup, scripts, or exit codes instead of the rendered output. Open the render.
- **Maker's eye.** Judging with knowledge of intent and effort. Inspect as a first-time target reader or senior creative director.
- **Maybe means fine.** Accepting a hesitant answer. Only a clear yes passes.
- **Cosmetic patching.** Nudging a failed render by hand instead of rebuilding from real templates and governing skills.
- **Restating domain criteria.** Copying detailed design rules from domain gates into this critique. Reference the gates.
