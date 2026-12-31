
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: delegation-contract-enforcer | Skill: Delegation Contract Enforcer | Skill version: v1.2.2 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every non-trivial handoff of work to any worker, subagent, teammate, contractor, or external agent, and the return of that work, in any domain.
Trigger: before dispatching any non-trivial delegation brief, and again when the delegated work is returned. Apply this skill before the brief is sent and before the returned artifact is shown to its owner or reviewer.
Scope statement: this skill produces only the Delegation Contract Record at F3, which includes the checked handoff contract and the checked return manifest. It solves one problem: delegated work drifts when the worker receives a paraphrase of the governing skills, a vague goal, or no named templates and gates, and then improvises. Requiring exact skill and template paths, named gates, and a provenance manifest on return keeps the worker on the same instructions the delegator intended and makes skipped steps visible. This skill does not perform the delegated work, judge the craft of the returned artifact beyond the contract, or approve delivery; craft judgment belongs to the named gates, and delivery decisions stay with the Owner for confirmation. Every project, brand, or domain specific enters only through explicit generic input slots: Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, Skill Library Inventory, Template Library Inventory, Required Quality and Taste Gates, Worker Access Conditions, Owner for confirmation, and Project Overlay Rules.
Companion processes: the pre-flight skill discovery process produces the locked execution manifest of skills, templates, and gates that this contract carries; the first-glance taste and craft critique process and the domain taste and design gates are typical gates named in part (d); `handoffs` covers the transfer of a work item and its state between people and asks the receiver to confirm; the root-cause-before-action triage process uses the returned manifest as evidence when a delegated output is later flagged. This skill records their inputs and outputs but does not restate their rules.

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

## Anti-Patterns
- **Summarized skills.** Briefing the worker with a paraphrase of the governing skills. Conditions and reasons are lost, and the worker follows the paraphrase. Give exact paths or full text.
- **Vague goal.** Delegating with "make it good" instead of the objective and Target CTA. State both.
- **Unnamed templates.** Leaving templates unnamed when they exist. The worker improvises a substitute. Name exact template paths.
- **Gates left implicit.** Assuming the worker knows which checks apply. Name every mandatory gate and its pass condition.
- **Trusting the claim.** Accepting "all skills followed" without a provenance manifest and evidence. Require the manifest and check it.
- **Showing drifted work.** Passing a non-conforming return to the reviewer to save a round. Reject and redirect first.

## Dispatch Quality Gate and Receiver Refusal Rule (v1.2.0)

Before a brief is sent, build it with `dispatch-quality-gate`'s `scripts/aid_brief_build.py` from an `aid-run-manifest.yaml` that passes `aid_dispatch_gate.py --stage dispatch`. The orchestrator sends only generated briefs. The generated brief embeds the full current `SKILL.md` text of every listed skill and attaches a `DISPATCH_GATE_RECEIPT: PASS` block.

**Receiver Refusal Rule (hard stop).** Any worker, subagent, or teammate receiving a delegation brief must check for the attached `DISPATCH_GATE_RECEIPT: PASS` block before starting work. If the receipt is missing, stale, or failed, the receiver refuses the brief with `REFUSED: MISSING_DISPATCH_GATE_PASS` and returns it to the orchestrator. Never start work from a hand-written brief.

When the work comes back, run `aid_dispatch_gate.py --stage show` before it is shown to its owner. A non-zero exit means the work is not ready: return it with the missing steps named. Do not edit the manifest to fake a PASS; do the missing step.

## Anti-Excuse Table
Row 13A is a row of the routing table in `skills/front-door-triage/references/rules.md`.

| Excuse | Why it fails | Required action |
|---|---|---|
| "It is just a small one-off visual." | Profile headers, banners, and avatars are highly visible brand surfaces. | Route through Row 13A and pass `dispatch-quality-gate` in full. |
| "The mock or upload preview is close enough to the live page." | Platforms crop and scale uploads, which can hide text. | Measure and capture the real page at desktop and mobile widths. |
| "I already know the skill rules from memory." | Older copies silently drop later fixes. | Generate the brief with the current full skill texts. |
| "The Perception Flow Model stage is obvious, so we can infer it before the sheet is locked." | Guessing invents strategy on the spot. | Hold until the Perception Flow Model sheet is locked. |
| "We are in a hurry, so the maker can score it themselves." | Makers see what they intended, not what the reader sees. | Get a separate review file from a non-maker reviewer. |
| "We can backfill the research record after showing the draft." | Post-hoc research justifies an existing draft instead of shaping it. | Record research first; a missing research record holds the output. |
| Asking the client to make production decisions | Research, reader tests and a non-maker review guide the team's execution. | Apply the locked STAC criteria, then offer a single choice between complete alternatives with a recommendation and reason. |

## Questions to the Owner

Bring important strategic tradeoffs to the client as a group, with a recommendation and a reason. Decide references, layout, type, color, length and timing within the team. After review, present the complete alternatives for the requested work together. Include their evidence and explain the recommended choice. Ask once at this stage, using the [finished choice format](../../dispatch-quality-gate/references/manifest-format.md) under `owner_questions`. A complete wording option can be the commissioned work. A component choice inside a larger work stays with the team.

On return, compare the selected work, evidence and approval scope to the actual instruction. Keep unresolved client choices marked unapproved when continuing with the recommendation. Do not repeat a settled decision. Preserve legal, safety, rights and consent checks. Show the estimated total, currency and limit once before any spend. Obtain explicit approval separately for the actual spend, final sending, publication or irreversible action. Silence, an unavailable client, a creative preference or a gate result cannot authorize them.
