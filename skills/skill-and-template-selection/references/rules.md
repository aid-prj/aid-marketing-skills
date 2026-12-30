
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: skill-and-template-selection | Skill: Pre-Flight Skill Discovery | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the start of any non-trivial deliverable, revision, re-render, delegation, or new skill or rule proposal, in any domain.
Trigger: before building, revising, or re-rendering any non-trivial deliverable; before delegating such work to any worker, subagent, or external agent; and before proposing, authoring, or refactoring any skill or rule. Apply this skill before the first draft, the first delegation brief, or the first new skill proposal is written.
Scope statement: this skill produces only the Pre-Flight Skill Discovery Record at F3, whose core is the locked execution manifest. It solves two opposite failures: an agent builds from scratch, or improvises, when a proven skill or template already exists; and an agent proposes a new skill or rule when an existing skill already covers the need. Both failures waste proven work and leave the library with overlapping, drifting rules. This skill does not execute the listed skills, judge the quality of the finished deliverable, or approve a new skill; those belong to the listed skills, their quality gates, and the Owner for confirmation. Every project, brand, or domain specific enters only through explicit generic input slots: Request, Deliverable Objective / Target CTA, Skill Library Inventory, Template Library Inventory, Known Run Records, Proposed New Skill or Rule, Owner for confirmation, and Project Overlay Rules.
Companion processes: the delegation contract enforcement process carries the locked manifest into a handoff brief; the deliverable-root-cause-analysis triage process uses the inventory and run records to decide whether a flagged flaw came from a skipped, unwired, or missing skill; the meta-layer skill abstraction process decides the layer of a new skill that survives the duplicate check. This skill records their inputs and outputs but does not restate their rules.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-evidence-check` run; Request, Deliverable Objective / Target CTA, Skill Library Inventory, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Literal scan | Every available skill and template library searched with recorded terms; candidates listed with slug or path and version; memory alone not used |
| 3 | Match decisions | Every candidate marked governs, related, or not relevant, with a reason tied to the objective |
| 4 | Manifest locked | `skills_to_execute`, `templates_to_use`, and `qa_gates_required` listed with exact slugs or paths; locked before drafting or delegation |
| 5 | Exclusions recorded | Every matching candidate left out of the manifest has a one-line exclusion reason; zero silent omissions |
| 6 | Duplicate check | When a new skill or rule is proposed, closest existing skills and coverage recorded; no proposal that fully duplicates an existing skill |
| 7 | Proof of execution | Before delivery, every manifest entry checked against run records and marked executed, not executed, or unverifiable |
| 8 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not execute the skills in the manifest or judge the finished deliverable.
- Does not approve a new skill proposal; that decision stays with the Owner for confirmation.
- Does not classify a flagged flaw into root-cause buckets; that belongs to the deliverable-root-cause-analysis triage process.
- Does not invent skills, templates, versions, exclusion reasons, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Pre-Flight Skill Discovery Record at F3, in its section order, including the locked execution manifest. No deliverable draft, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a record while the Request, Deliverable Objective / Target CTA, Skill Library Inventory, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Relying on memory instead of a literal scan of every available library.
- D3: Starting the draft or delegation brief before the manifest is locked.
- D4: Leaving a matching skill or template out of the manifest without a recorded exclusion reason.
- D5: Proposing a new skill or rule that an existing skill already covers, or proposing one without a duplicate check.
- D6: Declaring the deliverable complete without checking proof of execution against the manifest.
- D7: Naming a skill or template in the manifest that does not exist in the inventory.
- D8: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Pre-Flight Skill Discovery Record with its seven sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Skill Library Inventory missing: returns `HOLD: Research Required` and produces no manifest.
- T2: A request to build a slide deck while a deck design skill and a deck template exist: both appear in the manifest, or the exclusion reason is recorded.
- T3: A proposal for a new taste rule while an existing taste gate covers it: the duplicate check decides do not propose, and recommends a cross-reference.
- T4: A candidate is left out with no reason: Step 5 fails.
- T5: The run record shows a manifest skill was never read: Step 7 marks it not executed.
- T6: Template Library Inventory missing and not declared "none available": the template part of the manifest returns `HOLD: Research Required`.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the manifest list names, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/skill-and-template-selection/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Building from memory.** Starting work from the skills the agent happens to remember. Skills outside memory are skipped. Scan the inventory literally.
- **Manifest after the fact.** Writing the list of skills used after the work is done. It records what happened, not what should have happened. Lock the manifest first.
- **Silent omission.** Leaving out a matching skill without saying why. Record the exclusion reason.
- **New skill for an execution gap.** Proposing a new skill because an existing one was not followed. Run the duplicate check and fix execution instead.
- **Named but not executed.** Listing skills in the manifest that were never read. Check proof of execution before delivery.
