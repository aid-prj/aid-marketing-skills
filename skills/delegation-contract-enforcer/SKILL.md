---
name: delegation-contract-enforcer
version: "1.2.0"
description: "Layer 0 universal meta-process that governs every handoff of work to a worker, subagent, teammate, or external agent. Requires every handoff brief to specify five parts: the objective and Target CTA, the exact SKILL.md paths to read and execute verbatim rather than hand-written summaries, the exact template paths, the mandatory quality and taste gates, and the Proof-of-Execution provenance manifest required on return. Checks the brief before dispatch, checks the returned manifest and artifact on return, and rejects and redirects any return that lacks its manifest or skipped a required skill, template, or gate. Eliminates execution drift in delegated work. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Delegation Contract Enforcer

## F1 Header block
Skill slug: delegation-contract-enforcer | Skill: Delegation Contract Enforcer | Skill version: v1.2.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every non-trivial handoff of work to any worker, subagent, teammate, contractor, or external agent, and the return of that work, in any domain.
Trigger: before dispatching any non-trivial delegation brief, and again when the delegated work is returned. Apply this skill before the brief is sent and before the returned artifact is shown to its owner or reviewer.
Scope statement: this skill produces only the Delegation Contract Record at F3, which includes the checked handoff contract and the checked return manifest. It solves one problem: delegated work drifts when the worker receives a paraphrase of the governing skills, a vague goal, or no named templates and gates, and then improvises. Requiring exact skill and template paths, named gates, and a provenance manifest on return keeps the worker on the same instructions the delegator intended and makes skipped steps visible. This skill does not perform the delegated work, judge the craft of the returned artifact beyond the contract, or approve delivery; craft judgment belongs to the named gates, and delivery decisions stay with the Owner for confirmation. Every project, brand, or domain specific enters only through explicit generic input slots: Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, Skill Library Inventory, Template Library Inventory, Required Quality and Taste Gates, Worker Access Conditions, Owner for confirmation, and Project Overlay Rules.
Companion processes: the pre-flight skill discovery process produces the locked execution manifest of skills, templates, and gates that this contract carries; the first-glance taste and craft critique process and the domain taste and design gates are typical gates named in part (d); `handoffs` covers the transfer of a work item and its state between people and asks the receiver to confirm; the root-cause-before-action triage process uses the returned manifest as evidence when a delegated output is later flagged. This skill records their inputs and outputs but does not restate their rules.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 8 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4, 6, or 7 is missing, return `HOLD: Research Required` for the dispatch check. Never invent skill paths, template paths, gate results, worker actions, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: delegation contract standard (2026-12-29): every non-trivial handoff specifies the objective and Target CTA, the exact skill files to read and execute verbatim, the exact template paths, the mandatory quality and taste gates, and the Proof-of-Execution provenance manifest required on return; a return without its manifest, or that skipped a required item, is rejected and redirected before it is shown as ready.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted request the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or run; `[PROVISIONAL]` a claim not yet verified; `[UNKNOWN]` a claim that cannot be verified from the return; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Verbatim sources over summaries.** A hand-written summary drops conditions, exceptions, and reasons. The worker reads the governing skill files themselves.
  2. **Exact paths.** Skills, templates, and gates are named by exact path or slug and version, so there is no doubt which file governs.
  3. **Templates before improvisation.** When a template exists, the worker builds from it rather than improvising a substitute.
  4. **Proof on return.** A claim that a skill was followed is accepted only with the provenance manifest and evidence that supports it.
  5. **Reject before showing.** A non-conforming return is redirected before it is presented to the owner or reviewer as ready.
  6. **Model-agnostic and tool-agnostic.** Any worker, agent, or execution environment the requester chooses may be used; the contract names roles, not products.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Write the Five-Part Handoff Contract
- **Objective:** Give the worker everything needed to produce the intended deliverable without guessing or improvising.
- **Why It Matters:** Drift begins in the brief. A brief that paraphrases skills, omits templates, or leaves gates unnamed invites the worker to fill the gaps with its own habits.
- **Guiding Principle:** Every handoff brief specifies all five parts:
  - **(a) Objective and Target CTA:** the deliverable, who it is for, the outcome it must produce, and the Target CTA.
  - **(b) Exact skill files to read and execute verbatim:** the exact `SKILL.md` paths of every governing skill, with versions, and an instruction to read and execute them verbatim. Never a hand-written summary or bullet paraphrase. If the worker cannot open the paths, embed the full text of each file. For any reader-facing or visual deliverable (in a chain or a one-off route), part (b) must include `foundation-order-gate` and `research-skills-before-iterating-output` (pre-design research step).
  - **(c) Exact template paths:** the exact paths of the templates, design systems, or reference assets to build from. When a template exists, state that ad-hoc substitutes are not allowed.
  - **(d) Mandatory quality and taste gates:** every review, critique, taste, or mechanical gate that must pass before return, with pass conditions where defined. For any reader-facing or visual deliverable, part (d) must name `foundation-order-gate`, the pre-design research record, and a final check by someone other than the maker (for visuals: `generated-asset-acceptance-check`). For platform visuals, part (d) must also require live visible-area measurement and live-render verification at desktop and mobile widths (per `social-image-and-carousel-packet` and `headers-thumbnails-social-cards`).
  - **(e) Required Proof-of-Execution provenance manifest on return:** the manifest the worker must return, listing the skills read and applied, the template used, the gates run with their results, the maker identity, the independent final reviewer identity, and the output files. A return whose final score or pass verdict was issued by the maker is rejected and redirected.
- **Example Implementation:** The Handoff Contract Template below, filled from the Execution Manifest.

### Step 2: Check the Contract Before Dispatch
- **Objective:** Send only briefs that meet the five-part contract.
- **Why It Matters:** A missing part is easier to fix before dispatch than after the worker returns drifted work.
- **Guiding Principle:** Check that all five parts are present and specific; that every skill, template, and gate path exists in the inventories; that the skills and templates match the locked Execution Manifest, or that any difference has a recorded reason; that part (b) contains paths or full embedded text, not summaries; and that part (e) requires the return manifest. Do not dispatch a brief that fails any check, unless the Owner for confirmation records an exception.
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

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Five parts present | Contract specifies (a) objective and Target CTA, (b) exact skill paths, (c) exact template paths, (d) mandatory gates, (e) required return manifest |
| 3 | Verbatim skills | Part (b) gives exact `SKILL.md` paths, or full embedded text when paths cannot be opened; zero hand-written summaries or paraphrases |
| 4 | Paths verified | Every skill, template, and gate path exists in the inventories and matches the locked Execution Manifest, or differences have recorded reasons |
| 5 | Return manifest checked | Manifest present and complete; skills, template, gates, and output files checked against evidence; unverifiable claims marked `[UNKNOWN]` |
| 6 | Reject and redirect | A return missing its manifest, or with a skipped or failed required item, is rejected and redirected before being shown as ready |
| 7 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not perform the delegated work or judge craft beyond contract conformance; craft judgment belongs to the named gates.
- Does not approve delivery; that stays with the Owner for confirmation.
- Does not replace `handoffs`, which covers transferring a work item and its state and confirming receipt.
- Does not choose domain-specific skills, templates, or gates beyond the mandatory reader-facing and visual gates required at Step 1; all other items come from the locked Execution Manifest.
- Does not invent skill paths, template paths, gate results, worker actions, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Delegation Contract Record at F3, in its section order, including the handoff contract and return manifest. No deliverable content, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a contract while the Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Dispatching a brief that omits any of the five parts.
- D3: Giving the worker a hand-written summary or paraphrase of a governing skill instead of its exact path or full text.
- D4: Naming a skill, template, or gate path that does not exist, or departing from the locked Execution Manifest without a recorded reason.
- D5: Accepting a return without its provenance manifest, or accepting unverifiable claims as proof.
- D6: Showing a non-conforming return to the owner or reviewer as ready instead of rejecting and redirecting it.
- D7: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Delegation Contract Record with its five sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold clearly stated.

## F10 Test hooks
- T1: Execution Manifest missing: returns `HOLD: Research Required` and produces no contract.
- T2: A brief that says "follow the usual slide rules" instead of listing skill paths: dispatch check fails on part (b).
- T3: A worker that cannot open repository paths: part (b) embeds the full text of each skill file.
- T4: A return with an artifact but no provenance manifest: rejected and redirected.
- T5: A return whose manifest lists a required taste gate as not run: rejected and redirected with the gate named.
- T6: A manifest that claims a template was used, with no evidence: marked `[UNKNOWN]` and checked before acceptance.
- T7: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the manifest list names, the dispatch and return decision tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/delegation-contract-enforcer/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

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

## Anti-Patterns
- **Summarized skills.** Briefing the worker with a paraphrase of the governing skills. Conditions and reasons are lost, and the worker follows the paraphrase. Give exact paths or full text.
- **Vague goal.** Delegating with "make it good" instead of the objective and Target CTA. State both.
- **Unnamed templates.** Leaving templates unnamed when they exist. The worker improvises a substitute. Name exact template paths.
- **Gates left implicit.** Assuming the worker knows which checks apply. Name every mandatory gate and its pass condition.
- **Trusting the claim.** Accepting "all skills followed" without a provenance manifest and evidence. Require the manifest and check it.
- **Showing drifted work.** Passing a non-conforming return to the reviewer to save a round. Reject and redirect first.

## Worked Example (brand-agnostic)
Illustrative example only. Delegation Request: "Have a worker produce a comparison chart for the quarterly operations report." Deliverable Objective: readers can compare three options at a glance. Target CTA: readers choose one option at the review meeting. Worker: a background worker that can open repository paths. Owner for confirmation: the reporting owner.

1. **Handoff Contract.** (a) Objective and Target CTA as above. (b) Exact `SKILL.md` paths of the chart and figures skill, to be read and executed verbatim. (c) Exact path of the chart template, with no ad-hoc substitute. (d) The diagram clarity gate and the first-glance taste and craft critique, with their pass conditions. (e) The Proof-of-Execution provenance manifest required on return.
2. **Dispatch Check.** All five parts present; paths verified in the inventories; skills and template match the locked Execution Manifest. Decision: DISPATCH.
3. **Return Check.** The worker returns the chart image and a manifest. The manifest lists the chart and figures skill as read and applied, but lists the chart template as not used, and lists no result for the first-glance critique.
4. **Return Decision.** REJECTED AND REDIRECTED. Missing or skipped items: chart template not used; first-glance critique not run. The worker receives the same contract with those items named. The chart is not shown to the reporting owner as ready.

## Dispatch Quality Gate and Receiver Refusal Rule (v1.2.0)

Before a brief is sent, build it with `dispatch-quality-gate`'s `scripts/aid_brief_build.py` from an `aid-run-manifest.yaml` that passes `aid_dispatch_gate.py --stage dispatch`. The orchestrator sends only generated briefs. The generated brief embeds the full current `SKILL.md` text of every listed skill and attaches a `DISPATCH_GATE_RECEIPT: PASS` block.

**Receiver Refusal Rule (hard stop).** Any worker, subagent, or teammate receiving a delegation brief must check for the attached `DISPATCH_GATE_RECEIPT: PASS` block before starting work. If the receipt is missing, stale, or failed, the receiver refuses the brief with `REFUSED: MISSING_DISPATCH_GATE_PASS` and returns it to the orchestrator. Never start work from a hand-written brief.

When the work comes back, run `aid_dispatch_gate.py --stage show` before it is shown to its owner. A non-zero exit means the work is not ready: return it with the missing steps named. Do not edit the manifest to fake a PASS; do the missing step.

## Anti-Excuse Table

| Excuse | Why it fails | Required action |
|---|---|---|
| "It is just a small one-off visual." | Profile headers, banners, and avatars are highly visible brand surfaces. | Route through Row 13A and pass `dispatch-quality-gate` in full. |
| "The mock or upload preview is close enough to the live page." | Platforms crop and scale uploads, which can hide text. | Measure and capture the real page at desktop and mobile widths. |
| "I already know the skill rules from memory." | Older copies silently drop later fixes. | Generate the brief with the current full skill texts. |
| "The Perception Flow Model stage is obvious, so we can infer it before the sheet is locked." | Guessing invents strategy on the spot. | Hold until the Perception Flow Model sheet is locked. |
| "We are in a hurry, so the maker can score it themselves." | Makers see what they intended, not what the reader sees. | Get a separate review file from a non-maker reviewer. |
| "We can backfill the research record after showing the draft." | Post-hoc research justifies an existing draft instead of shaping it. | Record research first; a missing research record holds the output. |
| "Let me just ask the owner which tagline or layout they prefer." | Creative choices can be tested with the target readers. | Decide with a reader test against the locked STAC criteria and a non-maker check. |

## Questions to the Owner

Bring the owner only decisions about strategy, money, legal matters, or irreversible actions. Never ask the owner to choose a tagline, sub-line, banner content, layout, or any other creative option. List every planned question under `owner_questions` in the run manifest or packet; `dispatch-quality-gate` rejects creative questions.

## Changelog
- v1.2.0 (2026-12-29): Added generated briefs, the receiver refusal rule, the anti-excuse table, and the owner-question filter, on top of the v1.1.0 one-off handoff requirements.
- v1.1.0 (2026-12-29): Required every brief for a reader-facing or visual deliverable to name `foundation-order-gate`, `research-skills-before-iterating-output`, and a non-maker final check (plus live visible-area measurement and live-render verification for platform visuals). Required the return manifest to record maker and final reviewer identities and reject any return whose final score was issued by the maker.
- v1.0.1 (2026-12-29): Requires the dispatch-quality-gate run manifest at dispatch and at return.
- v1.0.0 (2026-12-29): Initial release of the Layer 0 five-part delegation contract, dispatch check, return manifest check, and reject-and-redirect rule.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
