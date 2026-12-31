---
name: delegation-contract-enforcer
version: "1.2.2"
description: "Checks every handoff to a worker, subagent, teammate, or external agent. Use before dispatch and when delegated work comes back. The brief must name the objective and target action, the exact skill and template paths, the quality gates, and the proof-of-execution record required on return. Rejects a return that lacks that record or skipped a required step."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

On a creative handoff require both an actual dispatch receipt and CREATIVE_CHOICE: CHECKED from the same record. Refuse a diagnostic or HOLD, even if a manifest check passed. Confirm the matching board selection and recheck the transformed work at show.

The team owns research and tactical decisions. The receipt verifies that work. Present complete alternatives together for one client choice, with a recommendation, rationale and evidence for each. Keep that choice separate from the reference board, strategic decisions and approval to act. If no answer is available, advance the recommended draft as unapproved, preserving all holds on external actions. Apply the [shared decision rules](../../docs/creative-decisions.md) to each revision and [check the packet](../dispatch-quality-gate/references/manifest-format.md) before handoff.

# Delegation Contract Enforcer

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
- The handoff brief for a worker, subagent, teammate, or external agent.

**Outputs**
- A pass or fail on the five required parts: objective and Target CTA, exact skill paths, exact template paths, mandatory quality gates, and the proof-of-execution manifest.

**Failure behaviour**
- A brief missing any required part is refused. The receiver does not start from a summary in place of the skill files.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Delegation Request (required):** the work to be delegated, quoted as supplied, with the delegator, the intended worker or worker type, and the date. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the delegated deliverable must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For a deliverable with no reader action, state the intended system outcome and record Target CTA as not applicable.
3. **Execution Manifest (required):** the locked list of `skills_to_execute`, `templates_to_use`, and `qa_gates_required` for this work, normally produced by the pre-flight skill discovery process. If missing, stop and request it.
4. **Skill Library Inventory (required):** the available skills with exact `SKILL.md` paths and versions, used to confirm that every path in the contract exists.
5. **Template Library Inventory (required, may be "none available"):** the available templates and reference assets with exact paths. If none exist, the requester states "none available" explicitly.
6. **Required Quality and Taste Gates (required):** the gates that must pass before return, with their pass conditions where they define them.
7. **Worker Access Conditions (required):** whether the worker can open the named paths directly. If the worker cannot, the contract must embed the full text of each named `SKILL.md` and template instead of a summary.
8. **Owner for confirmation (required):** the role authorized to approve dispatch, accept a return, or accept a recorded exception. Record the role in the working record.
9. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 8 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4, 6, or 7 is missing, return `HOLD: Research Required` for the dispatch check. Never invent skill paths, template paths, gate results, worker actions, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Write the Five-Part Handoff Contract
- **Objective:** Give the worker everything needed to produce the intended deliverable without guessing or improvising.
- **Why It Matters:** Drift begins in the brief. A brief that paraphrases skills, omits templates, or leaves gates unnamed invites the worker to fill the gaps with its own habits.
- **Guiding Principle:** Every handoff brief specifies all five parts:
  - **(a) Objective and Target CTA (Lead with Objective):** open the brief with the objective it serves (a `parent_objective_ref` into the chain per `dispatch-quality-gate` `references/objective-cascade.md`), the observable test that shows the objective is met, who the deliverable is for, the Target CTA, and (for fixes) which objective the failed output missed and at which stage. Mechanical rules or bans are allowed only as labelled backstops subordinate to the objective.
  - **(b) Exact skill files to read and execute verbatim:** the exact `SKILL.md` paths of every governing skill, with versions, and an instruction to read and execute them verbatim. Never a hand-written summary or bullet paraphrase. If the worker cannot open the paths, embed the full text of each file. For any reader-facing or visual deliverable (in a chain or a one-off route), part (b) must include `foundation-order-gate` and `research-skills-before-iterating-output` (pre-design research step).
  - **(c) Exact template paths:** the exact paths of the templates, design systems, or reference assets to build from. When a template exists, state that ad-hoc substitutes are not allowed.
  - **(d) Mandatory quality and taste gates:** every review, critique, taste, or mechanical gate that must pass before return, with pass conditions where defined. For any reader-facing or visual deliverable, part (d) must name `foundation-order-gate`, the pre-design research record, and a final check by someone other than the maker (for visuals: `generated-asset-acceptance-check`). For platform visuals, part (d) must also require live visible-area measurement and live-render verification at desktop and mobile widths (per `social-image-and-carousel-packet` and `headers-thumbnails-social-cards`).
  - **(e) Required Proof-of-Execution provenance manifest on return:** the manifest the worker must return, listing the skills read and applied, the template used, the gates run with their results, the maker identity, the independent final reviewer identity, and the output files. A return whose final score or pass verdict was issued by the maker is rejected and redirected.
- **Example Implementation:** The Handoff Contract Template below, filled from the Execution Manifest.

### Step 2: Check the Contract Before Dispatch
- **Objective:** Send only briefs that meet the five-part contract.
- **Why It Matters:** A missing part is easier to fix before dispatch than after the worker returns drifted work.
- **Guiding Principle:** Check that the brief opens with a chain-linked objective and observable test (never rules or bans alone), that all five parts are present and specific; that every skill, template, and gate path exists in the inventories; that the skills and templates match the locked Execution Manifest, or that any difference has a recorded reason; that part (b) contains paths or full embedded text, not summaries; and that part (e) requires the return manifest. Do not dispatch a brief that fails any check, unless the Owner for confirmation records an exception.
- **Example Implementation:** A dispatch check table with part, present, specific, path verified, and note.

### Step 3: Check the Return Manifest
- **Objective:** Confirm from evidence that the worker followed the contract.
- **Why It Matters:** A returned artifact can look finished while the governing skills were never read. The manifest makes the process visible, and checking it against the artifact makes false claims visible.
- **Guiding Principle:** On return, check that the Proof-of-Execution provenance manifest is present and complete; that every skill in part (b) is listed as read and applied, with evidence; that the template in part (c) is listed as used; that every gate in part (d) is listed with its result and that each result meets its pass condition; and that the output files listed exist. Mark any claim that cannot be verified as `[UNKNOWN]`.
- **Example Implementation:** A return check table with contract item, manifest entry, evidence, and status.

### Step 4: Accept, or Reject and Redirect
- **Objective:** Keep non-conforming returns from reaching the owner or reviewer as ready work.
- **Why It Matters:** Showing drifted work as ready shifts the cost of checking to the reviewer and hides the skipped steps.
- **Guiding Principle:** If the manifest is missing, incomplete, shows that the maker issued the final score or pass verdict, or shows that a required skill, template, or gate was skipped or failed, reject the return and redirect the worker with the specific missing or skipped items and the same contract. If the manifest conforms, pass the artifact and manifest to the named gates and the Owner for confirmation. Record the decision.
- **Example Implementation:** A decision line: "Rejected and redirected: manifest missing gate results for the taste gate."

### Handoff Contract Template
```
Delegation Handoff Contract
Delegator: <role> | Worker: <role or worker type> | Date: <date>

(a) Objective and Target CTA
Deliverable: <what is produced>
For: <target reader or user>
Objective: <outcome the deliverable must produce>
Target CTA: <action the reader or user should take next, or not applicable>

(b) Skill files to read and execute verbatim
Read and execute each file below verbatim. Do not rely on any summary.
1. <exact SKILL.md path> <version>
2. ...
(If paths cannot be opened: full text of each file embedded below.)

(c) Template paths
1. <exact template path> | <what to build from it>
(or: none available, stated by <requester>)
When a template is listed, build from it; do not substitute an ad-hoc version.

(d) Mandatory quality and taste gates
1. <gate slug or path> <version> | Pass condition: <condition>
2. ...

(e) Required Proof-of-Execution provenance manifest on return
Return the manifest in the Return Manifest Template, with evidence for each entry.

Output location and format: <path and format>
Return by: <date or condition, if any>
```

### Return Manifest Template
```
Proof-of-Execution Provenance Manifest
Worker: <role or worker type> | Returned: <date> | Contract date: <date>

skills_executed:
| SKILL.md path | Version | Read (yes/no) | Applied (yes/no) | Evidence |
|---|---|---|---|---|

template_used:
| Template path | Used (yes/no) | Evidence |
|---|---|---|

qa_gates_passed:
| Gate | Result (PASS / FAIL / HOLD) | Score, exit code, or record | Evidence |
|---|---|---|---|

output_files:
| Path | Format | Version |
|---|---|---|

Deviations from the contract: <none, or each deviation and its reason>
Open questions for the delegator: <none, or list>
```

### Mandatory Structured Output Contract
```
# Delegation Contract Record
Delegation Request: <quoted, delegator, worker, date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Handoff Contract
<Handoff Contract Template, filled>

## 2. Dispatch Check
| Part | Present | Specific | Path verified | Note |
|---|---|---|---|---|
Dispatch decision: DISPATCH / FIX BEFORE DISPATCH / HOLD: Research Required

## 3. Return Check
<Return Manifest Template, as returned>
| Contract item | Manifest entry | Evidence | Status (conforms / skipped / failed / unknown) |
|---|---|---|---|

## 4. Return Decision
ACCEPTED FOR REVIEW / REJECTED AND REDIRECTED | Missing or skipped items: <list>

## 5. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To worker: <contract, or redirect with missing items>
- To named gates: <returned artifact and manifest>
- To Owner for confirmation: <exceptions, delivery decision>
```

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: write the five-part handoff contract from the locked Execution Manifest.
3. Step 2: check the contract before dispatch.
4. Dispatch only when the check passes or an owner exception is recorded.
5. Step 3: on return, check the provenance manifest against the contract and the evidence.
6. Step 4: accept for review, or reject and redirect with the missing or skipped items.
7. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Delegator or maintainer: Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, Skill Library Inventory, Template Library Inventory, Required Quality and Taste Gates, Worker Access Conditions, Owner for confirmation, optional Project Overlay Rules.
- Pre-flight skill discovery process: supplies the locked Execution Manifest.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before dispatching any non-trivial delegation brief, and when the delegated work is returned.

### Downstream Handoffs
- Worker: receives the five-part handoff contract, and any redirect with missing items.
- Named quality and taste gates, including the first-glance taste and craft critique process: receive the returned artifact and manifest.
- Root-cause-before-action triage process: receives the contract and returned manifest as evidence when a delegated output is later flagged.
- `handoffs`: may carry the transfer of the returned work item and its state.
- Owner for confirmation: receives exceptions and the delivery decision.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns; Dispatch Quality Gate and Receiver Refusal Rule (v1.2.0); Anti-Excuse Table; Questions to the Owner.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Drafting continues under a hold

A HOLD or refusal from this check holds release, publication, spend and the final verdict. Concepts, roughs, rewrites and retests continue, as set out in [which rule wins](../../docs/creative-decisions.md#agency-decisions-take-precedence). Never issue a false lock to get past it.
