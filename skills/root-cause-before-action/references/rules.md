
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: deliverable-root-cause-analysis | Skill: Root Cause Before Action | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: the first response to any flagged flaw, rejected output, failed quality gate, or impulse to add a new rule or skill, in any domain.
Trigger: whenever a person points out a quality flaw, design weakness, or unexpected choice in a deliverable; whenever a quality gate fails or an output feels generic, thin, or off its intended voice; and whenever an agent feels the impulse to write a new rule or new skill to prevent a repeat. Apply this skill before any patch, new rule, or new skill proposal is written.
Scope statement: this skill produces only the Root Cause Triage Record at F3. It solves one problem: when a flaw is flagged, agents tend to patch the visible output or add a new rule immediately, without checking whether the system already had the right skill and whether it was used. The result is surface fixes that do not last, and duplicate rules that drift from the originals. A brief diagnostic pause that inspects the actual files and classifies the failure sends each flaw to the remedy that fixes its cause. This skill is the triage entry step. It does not itself rewrite skills, wire chains, correct upstream objectives, or verify rebuilt outputs; it names the bucket and routes to the remedy, and systemic upgrades continue in the feedback-to-system loop. Every project, brand, or domain specific enters only through explicit generic input slots: Flaw Signal, Affected Output, Deliverable Objective / Target CTA, Production Chain Map, Skill Library Inventory, Run Records, Owner for confirmation, and Project Overlay Rules.
Companion processes: the pre-flight skill discovery process supplies the inventory and the execution manifest used as evidence; the delegation contract enforcement process supplies the handoff brief and returned provenance manifest when the work was delegated; the feedback-to-system loop receives the triage result and carries a systemic lesson through refactoring, layering, paving, cascade, and verification; the objective-first rule refactoring process shapes any new or revised skill the Missing Skill remedy calls for; the upstream-change dependency cascade process orders the downstream updates the Wrong Objective remedy calls for. This skill records their inputs and outputs but does not restate their rules.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-evidence-check` run; Flaw Signal, Affected Output, Deliverable Objective / Target CTA, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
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
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/deliverable-root-cause-analysis/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Knee-jerk patching.** Editing the flagged output immediately. The output looks fixed once, and the cause produces the same flaw again. Pause and inspect first.
- **Rule inflation.** Adding a new rule for every flagged flaw. The rule set grows, duplicates appear, and agents follow rules without knowing why. Classify first; add guidance only for Missing Skill.
- **Duplicate skill for a skipped skill.** Writing a new skill because an existing one was not followed. Enforce discovery, delegation, and proof of execution instead.
- **Copying an unwired skill.** Pasting an existing skill's content into the chain that failed to call it. Add a cross-reference or trigger instead.
- **Compensating for a wrong objective.** Adding checks to force an output toward the right outcome while the brief still states the wrong one. Correct the objective and cascade.
- **Diagnosis from memory.** Classifying without opening the files and run records. Inspect at file level.
