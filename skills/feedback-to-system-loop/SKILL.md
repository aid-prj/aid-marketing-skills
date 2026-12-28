---
name: feedback-to-system-loop
version: "1.0.1"
description: "Layer 0 universal meta-process that turns every piece of human feedback or output flaw into a permanent, compounding system upgrade instead of a one-off hand-patch. Captures the signal, traces root cause and underlying objective, refactors the lesson objective-first, classifies it by meta layer at the level of distribution, paves and wires it into the production chain through a feature-branch pull request, cascades the change top-down and rebuilds affected outputs, and closes only after independent verification and a ledger entry. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Feedback-to-System Loop

## F1 Header block
Skill slug: feedback-to-system-loop | Skill: Feedback-to-System Loop | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: handling any piece of human feedback, review correction, or output flaw in any domain, team, or deliverable type.
Trigger: whenever a person gives feedback, flags a quality flaw, corrects tone, structure, or visuals, or surfaces a reusable insight during a review or working session, and whenever an output flaw is found by a check. Apply this skill before closing the feedback as handled.
Scope statement: this skill produces only the Feedback-to-System Loop Record at F3, including its feedback ledger entry. It solves one problem: a correction applied only to the one output in front of the agent fixes that output once, while the process that produced the flaw stays unchanged and repeats it. Routing each correction through the system that produced the output makes every correction benefit later work. This skill does not merge pull requests, publish, or approve adoption; those decisions stay with the Owner for confirmation and the owner's own release process. Every project, brand, or domain specific enters only through explicit generic input slots: Feedback Signal, Affected Output, Deliverable Objective / Target CTA, Production Chain Map, Skill Library Map, Feedback Ledger, Owner for confirmation, Independent Verifier, Change Control Rules, and Project Overlay Rules.
Companion processes: the objective-first rule refactoring process rewrites a lesson so agents reason from its objective; the meta-layer skill abstraction process decides whether a lesson belongs in a universal, domain, or project layer; the upstream-change dependency cascade process maps and orders every downstream item affected by a change. This skill calls those three processes at Steps 3, 4, and 6 and records their results. Where a companion process is not yet available in the shared skill library, this skill applies the companion rules stated in the relevant step directly.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Feedback Signal (required):** the exact feedback or flaw, quoted verbatim where possible, with its source, date, and the context in which it was given. If missing, stop. Content-led and open-source products have far more free readers and users than paid clients, so most real-world friction evidence comes from people who do not pay. Treat feedback from free readers and open-source users as first-class primary evidence, on equal footing with paid client feedback. Examples are article comments, social replies and quote-posts, repository issues and discussions, and short feedback forms. Give special weight to cases where free users got stuck while running a starter prompt or a skill, because those points stop users at the start. A free-user signal meets the same source-quality bar as any other source: record its locator and date, and verify it through a pattern across several independent users or by reproducing the stuck point. A single anonymous comment that is not yet verified stays `[PROVISIONAL]` in the Feedback Ledger until it is corroborated; it is never excluded just because the person did not pay.
2. **Affected Output (required):** the deliverable, skill, template, or process where the flaw appeared, with its version or date.
3. **Deliverable Objective / Target CTA (required):** the outcome the affected output must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For an output with no reader action, state the intended system outcome and record Target CTA as not applicable.
4. **Owner for confirmation (required):** the role authorized to confirm an unclear objective, approve a change to a shared skill, approve removal of a rule, and accept or reject the closure of a ledger entry. Record the role in the working record.
5. **Production Chain Map (required):** the ordered list of skills, checks, and handoffs that produced the affected output, and the other outputs that use the same chain. If the chain cannot be identified, root cause tracing and wiring return `HOLD: Research Required`.
6. **Skill Library Map (required):** the list of shared skills and their layers (Layer 0 universal, Layer 1 brand-agnostic domain, Layer 2 thin project overlay), used to classify the lesson and to find where it should be paved.
7. **Feedback Ledger (required, may be "none yet"):** the existing ledger of earlier signals, used to detect repeats. If no ledger exists, the requester states "none yet" and this run creates the first entry from the template at F3.
8. **Independent Verifier (required before Step 7):** the role or process that checks the rebuilt output and the paved change, and that did not author either. If none is named, Step 7 returns `HOLD: Research Required`.
9. **Change Control Rules (optional):** the repository, branch, and review rules that govern changes to the shared skill library. When not supplied, the default applies: changes go on a feature branch and are proposed through a pull request, never pushed directly to the default branch.
10. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 4 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 5 or 6 is missing, return `HOLD: Research Required` for Steps 2, 4, 5, and 6; the signal may still be captured in the ledger. If input 8 is missing, return `HOLD: Research Required` for verification and closure. Never invent feedback, root causes, objectives, owner decisions, pull request links, or verification results.

## F2 Source pin and evidence discipline
- Basis: feedback-to-system loop standard (2026-12-29): every piece of human feedback or output flaw is treated as a signal about the system that produced the output, and is closed only when the system has been upgraded, affected outputs have been rebuilt from the upgrade, and an independent verifier has confirmed the result.
- Evidence labels (working record only): `[SUPPLIED]` a dated document, record, or quoted feedback the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[MEASURED]` a result from a recorded check or run; `[PROVISIONAL]` a candidate not yet verified; `[UNKNOWN]` a root cause or objective that cannot be reconstructed from evidence; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Signals are evidence, not noise.** Record every signal, including small ones and ones that look like one-off edge cases. A signal dismissed as one-off is lost as evidence of a system gap.
  2. **Fix the cause, not only the symptom.** A corrected output is a by-product of the loop, never its completion.
  3. **Objectives are outcomes.** An objective names a change for a user, reader, or system. Restating the requested edit is not an objective.
  4. **No invented causes.** If the root cause or objective cannot be reconstructed from evidence, record it as unknown and ask the Owner for confirmation.
  5. **Layer by distribution.** Classify a lesson by who can reuse it, not by where the feedback happened.
  6. **Separation of duties.** The author of a change does not verify it.
  7. **Model-agnostic and tool-agnostic.** Any execution environment, repository host, or review process the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Capture the Signal
- **Objective:** Every piece of feedback or output flaw is preserved as a durable, traceable record that the system can learn from.
- **Why It Matters:** Feedback that lives only in a conversation or in the memory of one run disappears, and the same flaw returns without anyone noticing it is a repeat.
- **Guiding Principle:** Treat every signal as evidence about the system, never as a one-off to be quietly fixed. Record it before changing anything.
- **Example Implementation:** Add a ledger row with the verbatim signal, source, date, and affected output. Search the Feedback Ledger for earlier signals with the same flaw or cause, and link them as repeats. Repeats raise priority because they show the system still allows the flaw.

### Step 2: Trace Root Cause and Underlying Objective
- **Objective:** Identify where in the production chain the flaw was allowed to happen, and name the user, reader, or system outcome the feedback protects.
- **Why It Matters:** Without the root cause, the fix lands on the symptom and the flaw recurs in the next output. Without the objective, the fix becomes a mechanical instruction that fails in new situations.
- **Guiding Principle:** Ask why the flaw was possible, not only what is wrong with this output. Walk back through the Production Chain Map to the first step, skill, or missing check that allowed it. Then state the outcome the feedback protects, such as faster comprehension, richer user experience, earned trust, dual-audience utility, lower friction to the Target CTA, or safety.
- **Example Implementation:** Record the root cause with its location in the chain (for example, a skill that never states the objective, or a check that does not exist), and record the underlying objective with its evidence label. If either cannot be reconstructed, mark it `[UNKNOWN]` and write a question for the Owner for confirmation.

### Step 3: Refactor Objective-First
- **Objective:** Turn the lesson into a rule that future agents can reason from, so they make good decisions in situations the feedback did not cover.
- **Why It Matters:** Pasting the feedback verbatim as a new checklist item teaches agents to comply with one case. They then miss similar cases, or apply the fix where it does not help.
- **Guiding Principle:** Run the objective-first rule refactoring process on the lesson. Rewrite it as Objective, Why It Matters, Guiding Principle, and Example Implementation. Keep a mechanical rule only when it is a true hard invariant: a legal or compliance requirement, a platform technical constraint, or a safety or security boundary. Even then, label why the invariant is non-negotiable. Drop or flag for owner confirmation any lesson that has no valid current objective.
- **Example Implementation:** Feedback "the diagram repeats the headline" becomes an objective-derived principle: every element in a visual should add meaning the reader does not already have, because repeated text uses space and attention without adding understanding. It does not become "never repeat the headline in a diagram".

### Step 4: Classify the Meta Layer
- **Objective:** Place the lesson in the layer where everyone who can benefit from it will receive it, without leaking project-specific rules into shared layers.
- **Why It Matters:** A universal lesson buried in one project's overlay never reaches other projects. A project-specific value written into a shared layer contaminates every project that reuses that layer.
- **Guiding Principle:** Run the meta-layer skill abstraction process and decide at the level of distribution:
  - **Layer 0, universal meta-process:** the lesson applies to any project, team, or domain.
  - **Layer 1, brand-agnostic domain capability:** the lesson applies to any organization working in one domain, and project specifics can enter through generic input slots.
  - **Layer 2, thin project or brand overlay:** the lesson is true only for one project or brand, such as its identity, voice, palette, or locked values.
  When a fix inside Layer 2 solves a recurring structural problem, extract the reusable mechanism up into Layer 0 or Layer 1 and leave only the project-specific configuration in Layer 2.
- **Example Implementation:** Feedback that a checklist was pasted without its reasons is a Layer 0 lesson. Feedback that a domain article format confuses readers of that domain is a Layer 1 lesson. A correction to one brand's locked wording is a Layer 2 value, while the general rule it illustrates may still be extracted upward.

### Step 5: Pave and Wire into the Production Chain
- **Objective:** Make the lesson part of the system that produces future outputs, so it applies automatically without anyone remembering the feedback.
- **Why It Matters:** A lesson saved in a memo or a ledger but not wired into the chain is not used. The next run repeats the flaw even though the lesson exists.
- **Guiding Principle:** Write the refactored lesson into the skill at the layer chosen in Step 4, as a new version beside the old one. Propose the change on a feature branch through a pull request, and never push directly to the default branch. Then wire the lesson into the production chain where it prevents the flaw: as an automatic pre-step before the stage that produced it, or as a check at the stage that should have caught it. Wiring is itself a change and follows the same feature-branch and pull request rule.
- **Example Implementation:** Add the principle to the producing skill, and add a matching check to the review skill that follows it. Open one pull request per repository, list the ledger entry it closes, and leave merging to the Owner for confirmation.

### Step 6: Cascade and Rebuild
- **Objective:** Bring every output and document affected by the upgraded system into line with it, in an order that prevents stale drift.
- **Why It Matters:** Upgrading a skill while downstream outputs still reflect the old version leaves the library and the outputs inconsistent, and hand-patching those outputs one by one recreates the original problem.
- **Guiding Principle:** Run the upstream-change dependency cascade process. Halt premature reruns until the full impact is listed. Map every affected item top-down: Tier 1 foundational documents, Tier 2 system documents derived from Tier 1, Tier 3 production deliverables. Mark each item as high impact, targeted align, or no change needed. Lock Tier 1 first, then Tier 2, then Tier 3. Rebuild affected outputs by rerunning them through the upgraded skill instead of hand-patching them.
- **Example Implementation:** Record the tier list with each item's impact mark, the order in which tiers were locked, and the rebuilt outputs with their new versions. If the lesson changes nothing downstream, record "no cascade needed" with the reason.

### Step 7: Independent Verification and Knowledge Capture
- **Objective:** Confirm that the upgrade prevents the flaw and that the lesson is stored where future work can find it.
- **Why It Matters:** An author checking their own change tends to confirm their intent rather than the result. A lesson that is verified but not recorded cannot be reused or checked for repeats.
- **Guiding Principle:** The Independent Verifier, who is not the author of the change or the rebuild, checks the paved change and the rebuilt outputs against the underlying objective, the Deliverable Objective / Target CTA, and any hard invariant. The verifier also checks that the original signal no longer appears when the upgraded chain is run on the same or a similar case. Record the lesson, its layer, and the result in the Feedback Ledger. Close the entry only when verification passes and the Owner for confirmation accepts closure.
- **Example Implementation:** The verifier reruns the upgraded chain on the original case and on one similar case, records PASS or FAIL with evidence, and updates the ledger status. A FAIL returns the entry to the step where the failure began.

### Feedback Ledger Template
| Entry | Date | Signal (verbatim) | Source | Affected output | Repeat of | Root cause and chain location | Underlying objective | Layer | Paved change and PR | Cascade tiers | Rebuilt outputs | Verifier | Verification result | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <id> | <date> | <quote> | <who or what, where> | <name, version> | <entry id or none> | <cause, step or skill> | <outcome protected> | Layer 0 / Layer 1 / Layer 2 | <skill, version, pull request link> | <Tier 1 / Tier 2 / Tier 3 items and impact marks> | <outputs and versions> | <role, not the author> | PASS / FAIL / HOLD: Research Required | CAPTURED / ANALYZED / PAVED / CASCADED / VERIFIED / CLOSED / HOLD: Research Required |

### Mandatory Structured Output Contract
```
# Feedback-to-System Loop Record
Feedback Signal: <verbatim, source, date>
Affected Output: <name, version or date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Independent Verifier: <role, not the author>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Signal Capture
<ledger row created; repeats found or none>

## 2. Root Cause and Underlying Objective
Root cause and chain location: <cause, evidence label>
Underlying objective: <outcome protected, evidence label>

## 3. Objective-First Lesson
- Objective: <outcome>
- Why It Matters: <what breaks without it>
- Guiding Principle: <decision principle>
- Example Implementation: <example, not a quota>
Hard invariant, if any: <exact rule and why it is non-negotiable>

## 4. Meta Layer
Layer: Layer 0 / Layer 1 / Layer 2 | Reason at the level of distribution: <reason> | Extracted upward from Layer 2: <yes/no>

## 5. Pave and Wire
Changed skill and version: <skill, version> | Branch: <feature branch> | Pull request: <link or pending> | Wiring point: <pre-step or check, and where>

## 6. Cascade and Rebuild
| Tier | Item | Impact (high impact / targeted align / no change needed) | Action | Status |
|---|---|---|---|---|

## 7. Independent Verification and Knowledge Capture
Verifier: <role> | Checks run: <list> | Result: PASS / FAIL / HOLD: Research Required | Ledger status: <status>

## 8. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To Owner for confirmation: <open questions, merge decision, closure decision>
- To Independent Verifier: <paved change and rebuilt outputs to check>
- To maintainer: <ledger entry and changed skills>
```

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Feedback Signal, Affected Output, Deliverable Objective / Target CTA, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Signal captured | Ledger entry exists with verbatim signal, source, date, and affected output; ledger searched for repeats |
| 3 | Root cause and objective | Root cause names its location in the production chain; underlying objective names an outcome, not the requested edit; unknowns are marked and sent to the owner |
| 4 | Objective-first lesson | Lesson written as Objective, Why It Matters, Guiding Principle, and Example Implementation; no feedback pasted as a mechanical checklist item; hard invariants limited to legal/compliance, platform, or safety/security and labeled with their reason |
| 5 | Layer classification | Layer chosen at the level of distribution; zero project-specific values in Layer 0 or Layer 1 |
| 6 | Pave and wire | Change on a feature branch proposed by pull request; nothing pushed to the default branch; lesson wired as a pre-step or check in the production chain |
| 7 | Cascade and rebuild | Affected items listed Tier 1, then Tier 2, then Tier 3 with impact marks; tiers locked top-down; affected outputs rebuilt through the upgraded skill, not hand-patched |
| 8 | Independent verification | Verifier is not the author; result recorded with evidence; ledger status updated; closure accepted by the Owner for confirmation |
| 9 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not merge pull requests, publish, or approve adoption or closure.
- Does not collect feedback from channels or operate notification systems; it starts once a signal is in hand.
- Does not replace the companion processes it calls; it records their results.
- Does not invent feedback, root causes, objectives, owner decisions, pull request links, or verification results.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Feedback-to-System Loop Record at F3, in its section order, including the feedback ledger entry. No merged change presented as final, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a loop record while the Feedback Signal, Affected Output, Deliverable Objective / Target CTA, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Dismissing a signal as a one-off, or fixing only the affected output and closing the feedback.
- D3: Recording a root cause that names the symptom, or an objective that restates the requested edit.
- D4: Pasting feedback verbatim as a mechanical checklist item, or adding a numeric quota in place of a principle.
- D5: Placing a universal or domain lesson only in a project overlay, or writing a project-specific value into Layer 0 or Layer 1.
- D6: Pushing a change directly to the default branch, or saving a lesson without wiring it into the production chain.
- D7: Rebuilding Tier 3 outputs before Tier 1 and Tier 2 are locked, or hand-patching affected outputs instead of rerunning them through the upgraded skill.
- D8: The author verifying their own change, closing an entry without a recorded verification result, or claiming a pull request or verification that does not exist.
- D9: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Feedback-to-System Loop Record with its eight sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold and current ledger status clearly stated.

## F10 Test hooks
- T1: Feedback Signal missing: returns `HOLD: Research Required` and produces no loop record.
- T2: A reviewer says "this section is confusing": the signal is logged, not fixed silently, and the loop continues to root cause.
- T3: Feedback asks for "3 examples in every guide": the lesson becomes an objective-derived principle about comprehension, not a quota.
- T4: Feedback corrects one brand's locked wording: the value stays in Layer 2, and any reusable mechanism is extracted upward.
- T5: A lesson is saved to a skill but no pre-step or check uses it: Step 5 fails.
- T6: The author reports verification of their own change: Step 7 fails.
- T7: No Independent Verifier is named: Step 7 returns `HOLD: Research Required`.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the layer names, the ledger status tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/feedback-to-system-loop/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: capture the signal in the Feedback Ledger and search for repeats.
3. Step 2: trace the root cause in the production chain and the underlying objective.
4. Step 3: refactor the lesson objective-first.
5. Step 4: classify the lesson by meta layer at the level of distribution.
6. Step 5: pave the lesson into the chosen layer on a feature branch, propose it by pull request, and wire it into the production chain.
7. Step 6: cascade Tier 1, then Tier 2, then Tier 3, and rebuild affected outputs through the upgraded skill.
8. Step 7: have an independent verifier check the result, and update the ledger.
9. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester, reviewer, or maintainer: Feedback Signal, Affected Output, Deliverable Objective / Target CTA, Owner for confirmation, Production Chain Map, Skill Library Map, Feedback Ledger, Independent Verifier, optional Change Control Rules, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: any human feedback, review correction, reusable insight, or output flaw found by a check.

### Downstream Handoffs
- Objective-first rule refactoring process: receives the lesson at Step 3 and returns the refactored principle or hard invariant.
- Meta-layer skill abstraction process: receives the refactored lesson at Step 4 and returns its layer.
- Upstream-change dependency cascade process: receives the paved change at Step 6 and returns the tier list and lock order.
- Owner for confirmation: receives open questions, the pull request for merge, and the closure decision.
- Independent Verifier: receives the paved change and rebuilt outputs.
- Maintainer: receives the ledger entry and changed skills.
- `publishing-qa`: may confirm that a released skill version carries its ledger entry.

## Anti-Patterns
- **Hand-patching the output.** Editing only the deliverable that drew the feedback, then closing it. The output looks right once, and the next output repeats the flaw. Correct the output if needed, but continue the loop until the system is upgraded and verified.
- **Mechanical checklist pasting.** Copying the feedback wording into a skill as a new rule, quota, or fixed placement. The agent learns one case and cannot judge similar ones. Refactor the lesson objective-first instead.
- **Overlay leakage into Layer 1.** Writing one project's name, voice, palette, tagline, or locked values into a shared domain or universal skill while paving a lesson. Keep project values in Layer 2 and pass them through generic input slots.
- **Dismissing repeats.** Treating a recurring signal as a new one-off each time. Link repeats in the ledger; recurrence shows the system still allows the flaw.
- **Self-verification.** The author confirming their own change. Use an Independent Verifier.
- **Direct writes to the default branch.** Bypassing review. Use a feature branch and a pull request.

## Worked Example (brand-agnostic)
Illustrative example only. Feedback Signal: a reviewer writes "The guide explains the setup steps, but I could not tell which step depends on which, so I gave up halfway." Source: review notes, dated. Affected Output: a setup guide, version 3. Deliverable Objective: readers complete the setup themselves. Target CTA: readers finish setup and start using the product. Owner for confirmation: the documentation owner. Independent Verifier: a reviewer who did not write the guide or the skill change.

1. **Capture the Signal.** A ledger entry records the verbatim comment. The ledger shows one earlier entry where readers said a multi-step guide was hard to follow. The new entry is linked as a repeat.
2. **Root Cause and Underlying Objective.** The Production Chain Map shows the guide-writing skill asks for numbered steps but never asks the writer to show dependencies between steps, and the review check looks only at completeness. Root cause: the producing skill and its review check do not address step dependencies. Underlying objective: readers understand how the steps relate well enough to finish setup.
3. **Objective-First Lesson.**
   - **Objective:** Readers can see which steps depend on earlier steps and follow the sequence without guessing.
   - **Why It Matters:** When dependencies are hidden, readers stall or make errors partway through and abandon the setup before the Target CTA.
   - **Guiding Principle:** Where the order or dependency between steps affects whether readers can proceed, make that relationship visible in the form that shows it most clearly.
   - **Example Implementation:** A short dependency diagram, or step labels that name the earlier step each one requires. These are examples, not quotas.
   No hard invariant applies.
4. **Meta Layer.** The lesson applies to any organization writing procedural guides in this domain, and project specifics can enter through generic slots. Layer 1, brand-agnostic domain capability.
5. **Pave and Wire.** The principle is added to the guide-writing skill as a new version, and a dependency check is added to the review skill. Both changes go on a feature branch and are proposed in one pull request. Nothing is pushed to the default branch.
6. **Cascade and Rebuild.** Tier 1: no foundational document changes. Tier 2: the guide template is marked targeted align to add a place for dependencies. Tier 3: the setup guide and two other procedural guides are marked high impact and rebuilt by rerunning them through the upgraded skill.
7. **Independent Verification and Knowledge Capture.** The Independent Verifier reads the rebuilt guides against the objective, confirms that dependencies are visible, and asks one fresh reader to follow the setup guide. The result is recorded as PASS, the ledger entry is marked VERIFIED, and the documentation owner accepts closure.

## Changelog
- v1.0.1 (2026-12-29): Recognized feedback from free readers and open-source users as first-class primary evidence in Required Evidence Inputs, with the same verification bar as other sources.
- v1.0.0 (2026-12-29): Initial release of the Layer 0 seven-step loop for turning feedback and output flaws into verified, compounding system upgrades.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
