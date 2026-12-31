---
name: pre-flight-skill-discovery
version: "1.0.1"
description: "Scans existing skills and templates before building, revising, or delegating a deliverable, and before proposing a new skill. Use before starting non-trivial work. Locks which skills, templates, and gates will be used, and records why a matching skill was excluded. Holds if required inputs are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Pre-Flight Skill Discovery

Before proposing a new method compare the nearest existing procedure, its verified scope and the specific uncovered need. Carry the applicable method and the evidence for any extension into the brief before choosing a direction. See [run evidence](../../docs/run-evidence.md).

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The deliverable objective, and the available skill and template libraries.

**Outputs**
- An execution manifest of skills, templates, and gates, with reasons for excluded matches.

**Failure behaviour**
- If required inputs are missing, hold. Do not propose a new skill before checking for duplicates.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 is missing and not declared "none available", return `HOLD: Research Required` for the template part of the manifest. If a new skill or rule is proposed and input 6 is missing, return `HOLD: Research Required` for the duplicate check. Never invent skills, templates, versions, exclusion reasons, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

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

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
