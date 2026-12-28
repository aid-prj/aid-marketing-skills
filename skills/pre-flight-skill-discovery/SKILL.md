---
name: pre-flight-skill-discovery
version: "1.0.0"
description: "Layer 0 universal meta-process that runs before building, revising, or delegating any non-trivial deliverable and before proposing any new skill or rule. Scans every available skill and template library literally, matches candidates to the deliverable objective, locks an explicit execution manifest of skills_to_execute, templates_to_use, and qa_gates_required, records a reason for every matching skill that is excluded, and checks for duplicates before any new skill is proposed. Prevents both skipping existing skills and creating duplicate skills. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Pre-Flight Skill Discovery

## F1 Header block
Skill slug: pre-flight-skill-discovery | Skill: Pre-Flight Skill Discovery | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the start of any non-trivial deliverable, revision, re-render, delegation, or new skill or rule proposal, in any domain.
Trigger: before building, revising, or re-rendering any non-trivial deliverable; before delegating such work to any worker, subagent, or external agent; and before proposing, authoring, or refactoring any skill or rule. Apply this skill before the first draft, the first delegation brief, or the first new skill proposal is written.
Scope statement: this skill produces only the Pre-Flight Skill Discovery Record at F3, whose core is the locked execution manifest. It solves two opposite failures: an agent builds from scratch, or improvises, when a proven skill or template already exists; and an agent proposes a new skill or rule when an existing skill already covers the need. Both failures waste proven work and leave the library with overlapping, drifting rules. This skill does not execute the listed skills, judge the quality of the finished deliverable, or approve a new skill; those belong to the listed skills, their quality gates, and the Owner for confirmation. Every project, brand, or domain specific enters only through explicit generic input slots: Request, Deliverable Objective / Target CTA, Skill Library Inventory, Template Library Inventory, Known Run Records, Proposed New Skill or Rule, Owner for confirmation, and Project Overlay Rules.
Companion processes: the delegation contract enforcement process carries the locked manifest into a handoff brief; the root-cause-before-action triage process uses the inventory and run records to decide whether a flagged flaw came from a skipped, unwired, or missing skill; the meta-layer skill abstraction process decides the layer of a new skill that survives the duplicate check. This skill records their inputs and outputs but does not restate their rules.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Request (required):** the deliverable, revision, delegation, or new skill or rule proposal, quoted as supplied, with its requester and date. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable or process must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For a process with no reader action, state the intended system outcome and record Target CTA as not applicable.
3. **Skill Library Inventory (required):** the literal list of every skill available to this run, across every skill library, catalog, or repository the requester can reach, with each skill's slug or path, version, and one-line purpose. If the inventory cannot be listed, stop.
4. **Template Library Inventory (required, may be "none available"):** the literal list of every template, design system, or reference asset available, with paths. If none exist, the requester states "none available" explicitly.
5. **Known Run Records (optional):** records of earlier runs of the same deliverable type, such as which skills were read, which templates were used, and which gates passed. Used to detect earlier skips.
6. **Proposed New Skill or Rule (required when a new skill or rule is proposed):** the proposed slug or name, its objective, and its intended scope.
7. **Owner for confirmation (required):** the role authorized to confirm an unclear objective, accept an exclusion reason, and approve or reject a new skill proposal. Record the role in the working record.
8. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 is missing and not declared "none available", return `HOLD: Research Required` for the template part of the manifest. If a new skill or rule is proposed and input 6 is missing, return `HOLD: Research Required` for the duplicate check. Never invent skills, templates, versions, exclusion reasons, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: pre-flight skill discovery standard (2026-12-29): before work begins, the agent proves from a literal inventory which existing skills and templates govern the work, locks them in a manifest, and explains every exclusion; a new skill is proposed only after the inventory shows that no existing skill covers its objective.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted request the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded search or check; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a match or purpose that cannot be established from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Inventory over memory.** Memory of the library is a hypothesis. The inventory is the evidence.
  2. **Literal search.** Search by the words that name the deliverable type, domain, stage, and quality bar, including synonyms, and record the search terms used.
  3. **Manifests are explicit.** A skill or template that governs the work is named in the manifest by its exact slug or path, or it is listed as excluded with a reason.
  4. **No silent omission.** Leaving a matching skill out without a recorded reason is a failure, even if the deliverable later looks fine.
  5. **Reuse before creation.** A gap in execution is not a gap in the library. When an existing skill covers the objective, reference or wire it instead of proposing a new one.
  6. **Model-agnostic and tool-agnostic.** Any search tool, file system, or catalog the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Define the Search Frame
- **Objective:** Know what the work must achieve and what kinds of skills and templates could govern it, so the inventory scan looks for the right things.
- **Why It Matters:** A scan framed only by the requested format misses skills that govern the objective, the audience, or the quality bar, and those are often the skills that get skipped.
- **Guiding Principle:** From the Request and the Deliverable Objective / Target CTA, list the deliverable type, the domain, the production stages (planning, drafting, rendering, review), and the quality bars that apply. Turn each into search terms, including synonyms and related words.
- **Example Implementation:** For a request to produce a comparison chart for a report, search terms might include chart, diagram, visual, comparison, data, template, design, review, quality, and taste. These are examples, not a fixed list.

### Step 2: Run the Literal Inventory Scan
- **Objective:** Produce a complete, evidence-backed list of every available skill and template that could govern the work.
- **Why It Matters:** Agents that rely on memory skip skills they forgot, and agents that scan only one library miss skills held in another.
- **Guiding Principle:** Search every library listed in the Skill Library Inventory and Template Library Inventory with the search terms from Step 1, using literal keyword or text search. Do not rely on memory alone when a library is large enough that no one can recall every entry. Record the libraries searched, the terms used, and every candidate found with its slug or path and version.
- **Example Implementation:** A table of candidates with columns for slug or path, library, version, one-line purpose, and the search term that found it.

### Step 3: Match Candidates to the Objective
- **Objective:** Decide, for each candidate, whether it governs this work.
- **Why It Matters:** Listing every search hit without judging relevance produces a manifest nobody follows. Judging relevance without the objective favors familiar skills over the right ones.
- **Guiding Principle:** For each candidate, ask whether following it changes how the deliverable reaches its Deliverable Objective / Target CTA, or whether it is a required gate for this deliverable type. Mark each candidate as governs, related but not governing, or not relevant, with a one-line reason.
- **Example Implementation:** A producing skill for the deliverable type is marked governs. A review gate for that deliverable type is marked governs as a quality gate. A skill for a different channel is marked not relevant, with the reason.

### Step 4: Lock the Execution Manifest
- **Objective:** Give the builder, or the worker who receives the work, one explicit list of the skills to execute, the templates to build from, and the gates to pass.
- **Why It Matters:** Without a locked manifest, the choice of skills and templates is made implicitly during the work, and skipped skills cannot be detected afterwards.
- **Guiding Principle:** Write the manifest with three explicit lists:
  - `skills_to_execute`: exact slugs or paths of the skills that govern the work, in execution order.
  - `templates_to_use`: exact paths of the templates, design systems, or reference assets to build from.
  - `qa_gates_required`: exact slugs or paths of the review, critique, or mechanical gates that must pass before delivery.
  Lock the manifest before the first draft or delegation brief is written. A change to the manifest after locking is recorded with its reason.
- **Example Implementation:** A manifest block in the brief or a sidecar file, listing each entry with its version.

### Step 5: Record Exclusions
- **Objective:** Make every decision not to use a matching skill or template visible and reviewable.
- **Why It Matters:** Silent omission looks the same as forgetting. A recorded reason lets the owner see whether the exclusion was justified.
- **Guiding Principle:** For every candidate marked governs or related but not governing that is not placed in the manifest, record a one-line exclusion reason, such as superseded by another listed skill, out of scope for this deliverable type, or conflicts with an owner decision. Exclusion reasons that rest on owner decisions are labeled `[OWNER CONFIRMED]`.
- **Example Implementation:** An exclusion table with candidate, match type, and reason.

### Step 6: Duplicate Check Before Any New Skill or Rule Proposal
- **Objective:** Prevent a new skill or rule from duplicating one that already exists.
- **Why It Matters:** Duplicate skills drift apart over time, and agents then follow different versions of the same rule. A duplicate also hides the real problem when the existing skill was merely skipped or unwired.
- **Guiding Principle:** Before proposing a new skill or rule, compare the Proposed New Skill or Rule against every candidate from Step 2. If an existing skill already covers the objective, do not propose the new one; record the existing skill and recommend a cross-reference, wiring fix, or execution fix instead. If an existing skill partly covers it, propose only the uncovered part and name the overlap. If no existing skill covers it, the proposal may proceed to layer classification by the meta-layer skill abstraction process and to owner review.
- **Example Implementation:** A duplicate check table with proposed skill, closest existing skills, coverage (full, partial, none), and decision (do not propose, propose uncovered part only, proceed).

### Step 7: Verify Proof of Execution Before Delivery
- **Objective:** Confirm that the locked manifest was actually followed, not only written.
- **Why It Matters:** A manifest that is written and then ignored gives false confidence. The skip is only visible when the run is compared with the manifest.
- **Guiding Principle:** Before the deliverable is declared complete, compare the run records, or the returned provenance manifest when the work was delegated, against every entry in `skills_to_execute`, `templates_to_use`, and `qa_gates_required`. Record each entry as executed, not executed, or unverifiable. Any entry not executed is reported, not hidden.
- **Example Implementation:** A proof table with manifest entry, evidence of execution, and status.

### Execution Manifest Template
```
Execution Manifest
Request: <quoted request>
Deliverable Objective / Target CTA: <outcome and target action>
Locked at: <date and time> | Locked by: <role>

skills_to_execute:
  1. <slug or path> <version> | <why it governs>
  2. ...

templates_to_use:
  1. <path> | <what it is used for>
  (or: none available, stated by <requester>)

qa_gates_required:
  1. <slug or path> <version> | <what it checks>

Excluded matches:
  | Candidate | Match type (governs / related) | Exclusion reason | Evidence label |
  |---|---|---|---|
```

### Mandatory Structured Output Contract
```
# Pre-Flight Skill Discovery Record
Request: <quoted, requester, date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Search Frame
Deliverable type: <type> | Domain: <domain> | Stages: <list> | Quality bars: <list> | Search terms: <list>

## 2. Inventory Scan
Libraries searched: <list> | Candidates found: <count>
| Candidate (slug or path) | Library | Version | Purpose | Found by term |
|---|---|---|---|---|

## 3. Match Decisions
| Candidate | Decision (governs / related / not relevant) | Reason |
|---|---|---|

## 4. Execution Manifest
<Execution Manifest Template, locked>

## 5. Duplicate Check (only when a new skill or rule is proposed)
| Proposed skill or rule | Closest existing skills | Coverage (full / partial / none) | Decision |
|---|---|---|---|

## 6. Proof of Execution (before delivery)
| Manifest entry | Evidence of execution | Status (executed / not executed / unverifiable) |
|---|---|---|

## 7. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To builder or worker: <locked manifest>
- To delegation contract: <manifest entries to carry into the handoff brief>
- To Owner for confirmation: <exclusion questions, new skill proposal decision>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Request, Deliverable Objective / Target CTA, Skill Library Inventory, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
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
- Does not classify a flagged flaw into root-cause buckets; that belongs to the root-cause-before-action triage process.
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
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/pre-flight-skill-discovery/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: define the search frame and search terms from the request and objective.
3. Step 2: run the literal inventory scan across every available skill and template library.
4. Step 3: match candidates to the objective.
5. Step 4: lock the execution manifest.
6. Step 5: record an exclusion reason for every matching candidate left out.
7. Step 6: if a new skill or rule is proposed, run the duplicate check.
8. Step 7: before delivery, verify proof of execution against the manifest.
9. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester or maintainer: Request, Deliverable Objective / Target CTA, Skill Library Inventory, Template Library Inventory, optional Known Run Records, Proposed New Skill or Rule when relevant, Owner for confirmation, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: the start of any non-trivial deliverable, revision, re-render, delegation, or new skill or rule proposal.

### Downstream Handoffs
- Builder or worker: receives the locked execution manifest.
- Delegation contract enforcement process: receives the manifest and carries its entries into the handoff brief as exact skill and template paths and required gates.
- Root-cause-before-action triage process: receives the inventory and proof-of-execution table when a flaw is later flagged.
- Meta-layer skill abstraction process: receives a new skill proposal that survived the duplicate check.
- Owner for confirmation: receives exclusion questions and the new skill proposal decision.
- `publishing-qa`: may confirm that a released deliverable carries its manifest and proof of execution.

## Anti-Patterns
- **Building from memory.** Starting work from the skills the agent happens to remember. Skills outside memory are skipped. Scan the inventory literally.
- **Manifest after the fact.** Writing the list of skills used after the work is done. It records what happened, not what should have happened. Lock the manifest first.
- **Silent omission.** Leaving out a matching skill without saying why. Record the exclusion reason.
- **New skill for an execution gap.** Proposing a new skill because an existing one was not followed. Run the duplicate check and fix execution instead.
- **Named but not executed.** Listing skills in the manifest that were never read. Check proof of execution before delivery.

## Worked Example (brand-agnostic)
Illustrative example only. Request: "Prepare a short comparison chart for the quarterly operations report, and propose a new skill for chart readability." Deliverable Objective: readers of the report can compare three options at a glance. Target CTA: readers choose one option at the review meeting. Owner for confirmation: the reporting owner.

1. **Search Frame.** Deliverable type: comparison chart. Domain: operations reporting. Stages: data preparation, drafting, rendering, review. Search terms: chart, diagram, visual, comparison, data, template, design, review, readability, taste.
2. **Inventory Scan.** Two libraries searched: the shared skill library and the template directory. Candidates found: a chart and figures skill, a diagram clarity gate, a report template, a chart template, and a slide review gate.
3. **Match Decisions.** The chart and figures skill governs drafting. The diagram clarity gate governs review. The chart template governs rendering. The report template is related, because the chart sits inside the report. The slide review gate is not relevant, because the deliverable is not a slide.
4. **Execution Manifest.** `skills_to_execute`: chart and figures skill. `templates_to_use`: chart template. `qa_gates_required`: diagram clarity gate. Locked before drafting.
5. **Exclusions.** Report template: related, excluded because the chart is delivered as a standalone image for the meeting; reason recorded.
6. **Duplicate Check.** Proposed new chart readability skill: closest existing skill is the diagram clarity gate, which already covers label legibility and chart honesty. Coverage: full. Decision: do not propose; recommend confirming that the diagram clarity gate is wired into the report review.
7. **Proof of Execution.** Before delivery, the run record shows the chart and figures skill and the chart template were used, and the diagram clarity gate passed. All entries executed.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 pre-flight inventory scan, locked execution manifest, exclusion record, and duplicate check.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
