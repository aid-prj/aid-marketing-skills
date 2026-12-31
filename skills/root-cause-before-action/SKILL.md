---
name: root-cause-before-action
version: "1.0.3"
description: "Pauses for a file-level diagnosis before any patch when a flaw is flagged, a quality gate fails, or someone wants to add a new rule or skill. Use when an output fails or a fix is proposed. Classifies the failure as Missing Skill, Unwired Skill, Skipped Skill, or Wrong Objective, and routes to the matching remedy."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Root Cause Before Action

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
- The flagged flaw or failed gate, and the work record showing which skills ran.

**Outputs**
- One primary class: Missing Skill, Unwired Skill, Skipped Skill, or Wrong Objective, and the matching remedy.
- The four classes divide failures by where they sit inside the skill system. If the files show that the cause sits outside it, in the facts supplied to the run or in what the tool running it could do, write the bucket as `[UNKNOWN]`, name that location as the cause, and route it to whoever supplies the facts or the tool. Do not force it into one of the four.

**Failure behaviour**
- If the work record is missing, hold. Do not add a new rule or skill before the cause is classified.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 or 5 is missing, return `HOLD: Research Required` for classification and routing. If input 6 is declared "none available" and the bucket cannot be decided without it, record the candidate buckets, mark the decision `[UNKNOWN]`, and ask the Owner for confirmation. Never invent flaws, run records, causes, buckets, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Ask Which Objective Was Missed and at Which Stage, Then Pause Before Patching
- **Objective:** Trace every flaw to the exact chain objective it missed and stop rule-patching before the cause is known.
- **First Question (Mandatory):** Before inspecting rules or proposing any edit, answer: **which objective was missed, at which stage?** Name the missed `objective_id` and stage (`Strategy`, `Canonical Quadrant`, `Brand Holotype Model`, `Perception Flow Model`, `brief`, or `output`) using the cascade schema in `dispatch-quality-gate` (`references/objective-cascade.md`).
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

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Story checks

Call one only when its condition is true of this material and the finding could change the result. Do not rerun it on an unchanged version or name it to the person. Then resume this step; a check-only request stays check-only. Priority and overlap: [story checks](../../docs/story-checks.md).

- [heider-simmel-self-test](../heider-simmel-self-test/SKILL.md) when the same evidence supports rival explanations, or a cause is stated beyond it.
