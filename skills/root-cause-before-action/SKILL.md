---
name: root-cause-before-action
version: "1.0.0"
description: "Layer 0 universal meta-process triage entry step that runs whenever a flaw is flagged in a deliverable, a quality gate fails, or an agent feels the impulse to add a new rule or skill. Requires a brief, bounded, file-level diagnostic pause before any patch, then classifies the failure into exactly one primary bucket: Missing Skill, Unwired Skill, Skipped Skill, or Wrong Objective, and routes strictly to the matching remedy. Stops knee-jerk patching and duplicate rule or skill creation. Hands systemic upgrades to the feedback-to-system loop. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Root Cause Before Action

## F1 Header block
Skill slug: root-cause-before-action | Skill: Root Cause Before Action | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the first response to any flagged flaw, rejected output, failed quality gate, or impulse to add a new rule or skill, in any domain.
Trigger: whenever a person points out a quality flaw, design weakness, or unexpected choice in a deliverable; whenever a quality gate fails or an output feels generic, thin, or off its intended voice; and whenever an agent feels the impulse to write a new rule or new skill to prevent a repeat. Apply this skill before any patch, new rule, or new skill proposal is written.
Scope statement: this skill produces only the Root Cause Triage Record at F3. It solves one problem: when a flaw is flagged, agents tend to patch the visible output or add a new rule immediately, without checking whether the system already had the right skill and whether it was used. The result is surface fixes that do not last, and duplicate rules that drift from the originals. A brief diagnostic pause that inspects the actual files and classifies the failure sends each flaw to the remedy that fixes its cause. This skill is the triage entry step. It does not itself rewrite skills, wire chains, correct upstream objectives, or verify rebuilt outputs; it names the bucket and routes to the remedy, and systemic upgrades continue in the feedback-to-system loop. Every project, brand, or domain specific enters only through explicit generic input slots: Flaw Signal, Affected Output, Deliverable Objective / Target CTA, Production Chain Map, Skill Library Inventory, Run Records, Owner for confirmation, and Project Overlay Rules.
Companion processes: the pre-flight skill discovery process supplies the inventory and the execution manifest used as evidence; the delegation contract enforcement process supplies the handoff brief and returned provenance manifest when the work was delegated; the feedback-to-system loop receives the triage result and carries a systemic lesson through refactoring, layering, paving, cascade, and verification; the objective-first rule refactoring process shapes any new or revised skill the Missing Skill remedy calls for; the upstream-change dependency cascade process orders the downstream updates the Wrong Objective remedy calls for. This skill records their inputs and outputs but does not restate their rules.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Flaw Signal (required):** the exact flaw, rejection, failed gate result, or question, quoted verbatim where possible, with its source and date. If missing, stop.
2. **Affected Output (required):** the deliverable, skill, template, or process where the flaw appeared, with its version or date, and access to the actual file.
3. **Deliverable Objective / Target CTA (required):** the outcome the affected output must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy, brief, or framework it serves. For an output with no reader action, state the intended system outcome and record Target CTA as not applicable.
4. **Production Chain Map (required):** the ordered list of skills, templates, checks, and handoffs that were supposed to produce the affected output. If the chain cannot be identified, classification returns `HOLD: Research Required`.
5. **Skill Library Inventory (required):** the literal list of skills and templates available to the run that produced the output, with slugs or paths and versions. The inventory or manifest from the pre-flight skill discovery process may serve as this input.
6. **Run Records (required, may be "none available"):** evidence of what the run actually did, such as which skills were read, which templates were used, which gates ran, the execution manifest, the delegation brief, and any returned provenance manifest. If none exist, the requester states "none available" explicitly; buckets that depend on run evidence are then marked `[UNKNOWN]` where they cannot be decided.
7. **Owner for confirmation (required):** the role authorized to confirm an unclear objective, confirm the bucket when evidence is incomplete, and approve the remedy. Record the role in the working record.
8. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 or 5 is missing, return `HOLD: Research Required` for classification and routing. If input 6 is declared "none available" and the bucket cannot be decided without it, record the candidate buckets, mark the decision `[UNKNOWN]`, and ask the Owner for confirmation. Never invent flaws, run records, causes, buckets, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: root-cause-before-action standard (2026-12-29): when a flaw is flagged, the agent pauses before acting, inspects the actual files and records of the failed run, classifies the failure into one of four buckets, and applies only the remedy that matches that bucket.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check, search, or file inspection; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a cause or bucket that cannot be decided from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Files over impressions.** The diagnosis reads the actual output file, brief, skills, templates, and run records, not a recollection of them.
  2. **Cause before remedy.** The remedy is chosen after the bucket is decided, never before.
  3. **One primary bucket.** Each flaw gets exactly one primary bucket. Secondary buckets may be recorded, but routing follows the primary one first.
  4. **Execution gaps are not library gaps.** A skill that exists but was skipped or not triggered is not evidence that a new skill is needed.
  5. **No blame language.** The record names the system location of the failure, not a person.
  6. **Model-agnostic and tool-agnostic.** Any execution environment, file system, or review process the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Pause Before Patching
- **Objective:** Stop the reflex to fix the visible output or add a rule before the cause is known.
- **Why It Matters:** The first remedy that comes to mind usually targets the symptom. A patch applied to the symptom leaves the cause in place, and a new rule added for an execution gap duplicates guidance that already exists.
- **Guiding Principle:** When a flaw is flagged, take a brief, bounded diagnostic pause before proposing any edit, rule, or skill. The pause is short and time-boxed, for example about 15 seconds to start the inspection and decide what to read, and it ends when the file-level evidence for classification has been gathered. During the pause, do not edit the output, draft a rule, or propose a skill.
- **Example Implementation:** Record the time the pause began, the files opened, and the statement "no patch proposed yet".

### Step 2: Inspect the Files of the Failed Run
- **Objective:** Gather file-level evidence about what the run was supposed to do and what it actually did.
- **Why It Matters:** The four buckets differ in where the failure sits: in the library, in the chain, in the run, or in the objective. Only the files and records show which one it is.
- **Guiding Principle:** Inspect, at file level:
  - the Affected Output itself, to confirm the flaw as described;
  - the brief or objective record, to see what the output was meant to achieve;
  - the Skill Library Inventory, to see whether a skill or template covering the flaw exists;
  - the Production Chain Map, to see whether that skill is referenced or triggered;
  - the Run Records, execution manifest, delegation brief, and provenance manifest, to see whether that skill was read and applied.
  Record each finding with its evidence label.
- **Example Implementation:** A file inspection table with file, question answered, finding, and evidence label.

### Step 3: Classify into Exactly One Primary Bucket
- **Objective:** Name where the failure sits, so the remedy matches the cause.
- **Why It Matters:** The same visible flaw can come from four different causes, and each cause needs a different fix. Treating them all as missing guidance inflates the rule set.
- **Guiding Principle:** Decide the primary bucket by answering these questions in order:
  1. **Wrong Objective:** Did the skills and templates work as written, while the upstream objective, audience, brief, or format decision was wrong for the intended outcome? If yes, the bucket is Wrong Objective.
  2. **Missing Skill:** Does no available skill cover the objective the flaw concerns, or does the covering skill exist but give genuinely defective guidance? If yes, the bucket is Missing Skill.
  3. **Unwired Skill:** Does a covering skill exist, while the upstream chain, orchestrator, producing skill, or gate does not reference or trigger it? If yes, the bucket is Unwired Skill.
  4. **Skipped Skill:** Does a covering skill exist and is it referenced or available, while the builder or worker did not load, read, or follow it? If yes, the bucket is Skipped Skill.
  If more than one applies, choose as primary the bucket whose remedy must happen first for the others to work, and record the others as secondary. If the evidence cannot decide, mark the bucket `[UNKNOWN]` and ask the Owner for confirmation.
- **Example Implementation:** A classification table with bucket, question answered, evidence, and primary or secondary.

### Step 4: Route Strictly to the Matching Remedy
- **Objective:** Apply only the remedy that fixes the cause named by the primary bucket.
- **Why It Matters:** Applying a remedy from another bucket, such as writing a new skill for a skipped skill, adds clutter without removing the cause.
- **Guiding Principle:** Route by bucket:
  - **Missing Skill remedy:** design a new skill, or refactor the defective skill, at the right meta layer, written objective-first. Do not patch only the output, and do not add a mechanical rule without its objective. Hand the change to the feedback-to-system loop for layering, paving, wiring, cascade, and verification.
  - **Unwired Skill remedy:** add a clean cross-reference or a mechanical trigger so the chain, orchestrator, producing skill, or gate calls the existing skill at the right stage. Do not duplicate the existing skill's content in the calling file.
  - **Skipped Skill remedy:** enforce pre-flight skill discovery so the manifest lists the skill, enforce the delegation contract so the handoff names its exact path, and require proof of execution on return. Do not write a duplicate skill or rule.
  - **Wrong Objective remedy:** correct the upstream objective, audience, brief, or format decision with the Owner for confirmation, then cascade the correction top-down through the upstream-change dependency cascade process. Do not add a skill to compensate for a wrong objective.
  State the primary bucket plainly in one sentence. Record the remedy chosen and confirm that no remedy from another bucket was applied.
- **Example Implementation:** A routing line: "Primary bucket: Unwired Skill. Remedy: add a cross-reference from the producing skill to the existing gate. No new rule written."

### Step 5: Hand Off and Verify the Result
- **Objective:** Make sure the routed remedy is carried out and the rebuilt output no longer shows the flaw.
- **Why It Matters:** A correct diagnosis that is not followed through leaves the flaw in place, and a remedy that is not checked may not have fixed it.
- **Guiding Principle:** Hand the triage record to the owner of the chosen remedy. When the remedy changes a shared skill, chain, or upstream objective, hand it to the feedback-to-system loop so the change is paved, cascaded, and independently verified. After the remedy, check the rebuilt output against the Flaw Signal and the Deliverable Objective / Target CTA. If the flaw remains, return to Step 2 and reclassify.
- **Example Implementation:** Record the receiver, the remedy status, and the verification result of the rebuilt output.

### Mandatory Structured Output Contract
```
# Root Cause Triage Record
Flaw Signal: <verbatim, source, date>
Affected Output: <name, version or date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Diagnostic Pause
Pause started: <time> | Files opened: <list> | Patch proposed during pause: none

## 2. File Inspection
| File or record | Question answered | Finding | Evidence label |
|---|---|---|---|

## 3. Classification
| Bucket (Wrong Objective / Missing Skill / Unwired Skill / Skipped Skill) | Question answered | Evidence | Primary / Secondary / No |
|---|---|---|---|
Primary bucket: <bucket or UNKNOWN>

## 4. Routing
Primary bucket statement: <one sentence>
Matching remedy: <remedy>
Remedies from other buckets avoided: <list>

## 5. Hand Off and Verification
Receiver: <role or process> | Remedy status: <status> | Rebuilt output check: PASS / FAIL / HOLD: Research Required

## 6. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To remedy owner: <bucket and remedy>
- To feedback-to-system loop: <systemic change to pave, cascade, and verify>
- To Owner for confirmation: <unknown bucket, objective correction, remedy approval>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Flaw Signal, Affected Output, Deliverable Objective / Target CTA, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Pause before patching | Brief bounded diagnostic pause recorded; no edit, rule, or skill proposed before inspection |
| 3 | File-level inspection | Output, brief or objective record, skill inventory, chain map, and run records inspected, with findings and evidence labels |
| 4 | One primary bucket | Exactly one primary bucket chosen from Missing Skill, Unwired Skill, Skipped Skill, Wrong Objective, or marked `[UNKNOWN]` with an owner question |
| 5 | Matching remedy | Remedy matches the primary bucket exactly; no duplicate skill or rule for an Unwired or Skipped Skill; no skill added to compensate for a Wrong Objective |
| 6 | Plain statement | Primary bucket stated in one sentence, naming the system location, without blame |
| 7 | Hand off and verify | Remedy handed to its owner; systemic changes routed to the feedback-to-system loop; rebuilt output checked against the flaw |
| 8 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not itself rewrite skills, wire chains, correct upstream objectives, or verify rebuilt outputs; it routes to the processes that do.
- Does not replace the feedback-to-system loop; it is the triage entry step that decides which remedy that loop or another owner carries out.
- Does not run root-cause analysis of business or market problems; it diagnoses why a deliverable or process produced a flagged flaw.
- Does not invent flaws, run records, causes, buckets, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Root Cause Triage Record at F3, in its section order. No patched deliverable presented as final, no new rule text, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a triage record while the Flaw Signal, Affected Output, Deliverable Objective / Target CTA, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Proposing a patch, new rule, or new skill before the diagnostic pause and file inspection.
- D3: Classifying from impressions or recollection instead of file-level evidence.
- D4: Recording more than one primary bucket, or a bucket outside the four.
- D5: Writing a new skill or rule when the primary bucket is Unwired Skill or Skipped Skill.
- D6: Adding a skill or rule to compensate for a Wrong Objective instead of correcting the objective.
- D7: Applying a remedy from a bucket other than the primary bucket.
- D8: Closing the triage without handing off the remedy or checking the rebuilt output.
- D9: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Root Cause Triage Record with its six sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Flaw Signal missing: returns `HOLD: Research Required` and produces no triage record.
- T2: A reviewer flags a flaw that an existing, referenced skill covers, and the run record shows the skill was never read: primary bucket Skipped Skill; remedy enforces discovery, delegation contract, and proof of execution; no new skill.
- T3: A covering skill exists but no chain or producing skill references it: primary bucket Unwired Skill; remedy adds a cross-reference without duplicating content.
- T4: No skill covers the objective: primary bucket Missing Skill; remedy designs a skill objective-first at the right layer and hands it to the feedback-to-system loop.
- T5: All skills were followed, but the brief named the wrong audience: primary bucket Wrong Objective; remedy corrects the objective and cascades.
- T6: Run Records declared "none available" and Skipped versus Unwired cannot be decided: bucket `[UNKNOWN]`, owner question recorded.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the four bucket names, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/root-cause-before-action/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: pause before patching.
3. Step 2: inspect the files and records of the failed run.
4. Step 3: classify into exactly one primary bucket.
5. Step 4: route strictly to the matching remedy.
6. Step 5: hand off the remedy and verify the rebuilt output.
7. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester, reviewer, or maintainer: Flaw Signal, Affected Output, Deliverable Objective / Target CTA, Production Chain Map, Skill Library Inventory, Run Records, Owner for confirmation, optional Project Overlay Rules.
- Pre-flight skill discovery process: may supply the inventory and execution manifest.
- Delegation contract enforcement process: may supply the handoff brief and returned provenance manifest.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: any flagged flaw, rejected output, failed quality gate, or impulse to add a new rule or skill.

### Downstream Handoffs
- Feedback-to-system loop: receives the triage result when the remedy changes a shared skill, chain, or upstream objective, and carries it through refactoring, layering, paving, cascade, and verification.
- Pre-flight skill discovery process and delegation contract enforcement process: receive the Skipped Skill remedy as an enforcement action.
- Chain or skill maintainer: receives the Unwired Skill remedy as a cross-reference or trigger change.
- Objective-first rule refactoring process and meta-layer skill abstraction process: receive the Missing Skill remedy.
- Upstream-change dependency cascade process: receives the corrected objective from the Wrong Objective remedy.
- Owner for confirmation: receives unknown-bucket questions, objective corrections, and remedy approval.

## Anti-Patterns
- **Knee-jerk patching.** Editing the flagged output immediately. The output looks fixed once, and the cause produces the same flaw again. Pause and inspect first.
- **Rule inflation.** Adding a new rule for every flagged flaw. The rule set grows, duplicates appear, and agents follow rules without knowing why. Classify first; add guidance only for Missing Skill.
- **Duplicate skill for a skipped skill.** Writing a new skill because an existing one was not followed. Enforce discovery, delegation, and proof of execution instead.
- **Copying an unwired skill.** Pasting an existing skill's content into the chain that failed to call it. Add a cross-reference or trigger instead.
- **Compensating for a wrong objective.** Adding checks to force an output toward the right outcome while the brief still states the wrong one. Correct the objective and cascade.
- **Diagnosis from memory.** Classifying without opening the files and run records. Inspect at file level.

## Worked Example (brand-agnostic)
Illustrative example only. Flaw Signal: a reviewer writes "The process diagram is a set of plain boxes with thin black borders and looks unfinished." Affected Output: a process diagram in an onboarding guide, version 2. Deliverable Objective: new team members understand the process well enough to follow it. Target CTA: new team members complete their first process run without asking for help. Owner for confirmation: the onboarding owner.

1. **Diagnostic Pause.** The agent pauses before editing, opens the diagram file, the brief, and the run records, and proposes no patch.
2. **File Inspection.** The diagram confirms the flaw. The brief asks for a clear, finished diagram. The Skill Library Inventory shows a diagram clarity and taste gate that covers framing and surface restraint. The Production Chain Map shows the guide-writing skill does not reference that gate. The Run Records show the gate was never run.
3. **Classification.** Wrong Objective: no, the brief asked for a finished diagram. Missing Skill: no, the gate exists and its guidance is sound. Unwired Skill: yes, the producing skill does not reference or trigger the gate. Skipped Skill: the gate was not run, but because nothing referenced it, this is secondary. Primary bucket: Unwired Skill.
4. **Routing.** "Primary bucket: Unwired Skill. Remedy: add a cross-reference from the guide-writing skill to the existing diagram clarity and taste gate as a required review step. No new rule written."
5. **Hand Off and Verification.** The change is handed to the feedback-to-system loop, which proposes the cross-reference on a feature branch. The diagram is rebuilt through the wired chain, and an independent check confirms the flaw no longer appears.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 triage entry step: bounded diagnostic pause, file-level inspection, four-bucket classification, and strict routing to the matching remedy.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
