---
name: workflow-iteration
legacy_id: WF-08
version: "0.4.6"
description: "Decide from a campaign report what to keep, adjust, or reopen for the next cycle, with clear ownership and boundaries. Use after reporting."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Workflow: Iteration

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

## F1 Header block
FW ID: WF-08 | Framework: Iteration Decision Step (corporate campaign iteration workflow) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v0.4.6 | Master: WF-08 Master v1.4 (2026-12-20; v1.1, v1.2 and v1.3 cures 2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field iteration record at F3 (decision and destination, route as received and its basis, the iteration set, what does not change and what is refused, the hand to the destination step, approval and next cycle start). The 3 line opening box and the plain block at F8 are chartered explanatory layers: separate containers, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observations and checks plus naming the owner's approval decision as the owner's. The destination ending is this line's chartered multiple-choice ending, tied to the chain. Boundaries: the reporting step's reports and routes; the strategy step reworks strategy and, with the plan step, sets observables; the plan step rewrites the plan; the launch step launches. This skill does none of those jobs.

## F2 Source pin
Pin: the WF-08 framework row drafted under the library workflow amendments of 2026-12-20 and the approved the reporting step row that hands work to this step, the library authoring records (approval record, drafted row, and sibling builds, local, see source-gate.md). library original: no external author, book, or framework, and no external source is claimed. Labels: [APPR] approved amendments and the reporting step row, [Local] library original design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Iteration** (`workflow-iteration`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Decide from a campaign report what to keep, adjust, or reopen for the next cycle, with clear ownership and boundaries. Use after reporting):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Opening box: must surface the section 13.3 exclusions early in the output.
Field 1. Decision and destination: the decision first, in one sentence, then exactly one destination step, which is the step the route received from the reporting step names: the strategy step when the route is reopen the strategy, the plan step when the route is adjust the plan, or the launch step when the route is keep. No second destination is chosen, and no work belonging to the destination step is done in this field or anywhere in the record.
Field 2. Route as received and its basis: the one route exactly as the reporting step's report states it, the recommendation inputs the report addresses to this step, and the result or stuck point each input rests on, all stated as received. No result is re-measured, no route is re-judged, and no number, measure, or target first appearing at this step enters this field or anywhere in the record. Where the report is not decidable (no route, or an input tied to no result or stuck point), this field names the gap and Field 1 returns the report to the reporting step.
Field 3. The iteration set: every approved change for the next cycle, one by one, each stating what changes, what stays the same, who does it, by when, and with what budget or effort, and the Field 2 input it rests on. On the keep route, the set states the continuation items instead: what continues unchanged, who runs it, and when the next cycle runs. An item with no owner, no time, or no basis in the report is not in the set; it is named in Field 4 instead.
Field 4. What does not change and what is refused: everything material that stays as it is, named; every requested or proposed change that is not approved, with the reason; and every new observable proposed at this step, refused as something this step can set and forwarded as a proposal to the strategy step or the plan step, which are the steps that set observables. Nothing refused here is carried into the set in Field 3 in a softer form.
Field 5. Hand to the destination step: the exact package the destination receives. On reopen the strategy: the findings package for the strategy step, carrying the report's results and stuck points that contradict the strategy, as received. On adjust the plan: the approved changes from Field 3, for the plan step to work into the plan. On keep: the continuation record for the launch step, carrying what continues, unchanged, with the observables as already written down before launch, carried unchanged and never rewritten here. The hand states what the destination is asked to do and what it is not asked to do.
Field 6. Approval and next cycle start: the owner named, the iteration set approved as a set or not, and the next cycle's start as gated on that approval. No approval means no hand is released and no next cycle starts. A change to the set after approval reopens this field and needs the owner's approval again.
Credit line, written exactly as the last line of every output: Credit: Library maintainers.
END OUTPUT SPEC

## F4 Mandatory self-check (verbatim from Master section 13.1; run at end of every output, recorded with build, never shown in output)
BEGIN SELF-CHECK
[Local] ID=IT1 | Yes/no question=Is Field 1 first, with the decision in one sentence and exactly one destination, the step the received route names? | Failure behavior=restore the destination the route names and remove any second destination
[Local] ID=IT2 | Yes/no question=Does Field 2 state the route, the recommendation inputs, and their basis exactly as received, with nothing re-measured, re-judged, or newly numbered? | Failure behavior=restore the report's wording and remove any judgment or number of this step's own
[Local] ID=IT3 | Yes/no question=Does every Field 3 item state what changes, what stays, who does it, by when, and with what budget or effort, and rest on a Field 2 input, or, on keep, state the continuation items the same way? | Failure behavior=complete the item from the report, or move it to Field 4 as not carried
[Local] ID=IT4 | Yes/no question=Does Field 4 name what does not change, every change not approved with its reason, and every new observable proposed here refused as settable here and forwarded to the strategy step or the plan step? | Failure behavior=state the refusal and the forwarding plainly, and remove the item from the set
[Local] ID=IT5 | Yes/no question=Does Field 5 hand only the package the one destination needs (findings to the strategy step, approved changes to the plan step, or the continuation record to the launch step), with the observables carried unchanged on keep and never rewritten? | Failure behavior=rebuild the hand for the one destination and restore any observable to its written form
[Local] ID=IT6 | Yes/no question=Does Field 6 name the owner, record the set approved as a set or not, and gate the hand's release and the next cycle's start on that approval? | Failure behavior=mark the hand not released and the cycle not started until the approval is recorded
[Local] ID=IT7 | Yes/no question=Is a report with no route, or an input tied to no result or stuck point, returned to the reporting step with the gap named, instead of decided here? | Failure behavior=write the return and name the gap; decide nothing on the incomplete report
[Local] ID=IT8 | Yes/no question=Do the reader layers claim no more than the framework output, does the output end with the plain block, then the destination ending with exactly one destination marked, then the credit line character exact as the last line? | Failure behavior=rewrite the ending in that order and restore the credit line
END SELF-CHECK

## F5 Exclusions
Re-judging, recalculating, or replacing the reporting step's route or results; setting, changing, or sharpening an observable at this step (forwarded as a proposal to the strategy step or the plan step only); reworking the strategy; rewriting the plan; launching or relaunching work; approving a change that rests on nothing in the report; releasing the hand or starting the next cycle without the owner's approval of the set as a set; more than one destination in a record; any personal name or internal ID in the credit line; any rule resting on the destination steps' own Masters (they receive the hand, they do not supply this output shape).

## F6 No additions rule
Only the F3 output in F8 order. No extra sections, no second destination, no destination step's work. A refusal of a mid-loop observable or of an unsupported change sits inside Field 4, not in an added note.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on every set item (it must rest on a Field 2 input), D18 on the boundaries between this step, the reporting step, and the destination steps, D19 on every number (must trace to the reporting step's report as received).

## F8 Reader layers
Order in every output: the 3 line opening box first, then Fields 1 to 6 in order (Field 1 is the decision, first in the framework output), then the plain block as a separate closing container, then the destination ending with exactly one destination marked as this record's destination, then the credit line exact and last. Plain block shape, standard form: 結論 / なぜ / 次にやること (up to 3, this week, in scope as observations and checks, with who, when, what, effort and money) / スタッフへの伝え方. At most 2 numbers in the opening box and at most 3 numbers in the plain block. Plain block claims nothing Fields 1 to 6 do not support.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, gate language, rule numbers, or builder commentary in reader output. Internal step codes appear only where the chain hand itself requires them (the destination step of a route), never as apparatus.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: read the report exactly as written, check it is decidable (one route, inputs tied to results or stuck points) or return it to the reporting step with the gap named, write Field 2 as received, build the iteration set with owner, time, and budget or effort per item, write Field 4 with the unchanged items, the unapproved changes, and the mid-loop observable refusals and forwardings, write Field 5 for the one destination, write Field 6 gating release on the owner's approval of the set, set Field 1 first in the finished record, close with the plain block, the destination ending, and the credit line.

## Solo mode (the library extension, chartered by Master v1.4 amendment 2026-12-21)

This section is the runtime form of the Master amendment named in its heading. It is the library's extension, not an external author's doctrine, and it does not add to, remove from, or reorder F3, F4, or F5, which stand exactly as issued in this version.

Run solo mode when the reader is the owner and the worker in one person: a small shop owner, a person about to open a business, or a staffer running marketing alone, deciding what changes in their next cycle. In solo mode:
1. Receive only the reader's written measurement note for the cycle just ended. If it states no route, or more than one route, return it and name that as the gap.
2. Carry the route from that note exactly as written, with its basis. Never re-judge it, recalculate it, or swap in a better-sounding one.
3. Build the change list one change at a time, each resting on a named item in the note. A change resting on nothing in the note is refused, and what does not change is listed too.
4. Never set, change, or sharpen an observable here. Send any such proposal back to the reader's strategy or plan page as a separate dated decision, and record the owner, the dated approval line, and the next cycle's start.

The output in this mode keeps the fixed reader order: the 3-line box first, then the full framework output at F3, then the plain block (conclusion, why, next steps up to 3 this week, how to tell the staff), with the credit line exact and last.

## Changelog

v0.4.0 (2026-12-21): reissued against Master v1.4 under the value fix (governed partly read: the settled step reached the solo reader mainly as pipeline paperwork). One addition: the solo mode section, the runtime form of the Master v1.4 amendment of 2026-12-21, marked as the library's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

## Changelog (v0.4.3)
- v0.4.3 (2026-12-28, UX-C11-01): Scrubbed AI-seat authoring name at F2 and neutralized internal workflow labels for corporate marketer onboarding.

## Post-Decision Feedback Loop (the library routing layer, v0.4.3, 2026-12-28)

This section is a library routing layer added in v0.4.3. It does not add to, remove from, or reorder the F3 six-field output, F4 self-check, or F5 exclusions, which stand as issued.

When processing a reporting hand in Chain 1:
1. Receive the outcome report from workflow-reporting together with the locked Commitment Record in decision-journal-and-kill-criteria (and any after-action-review or pdca-pdsa-cycle learning notes).
2. Complete or trigger the Review Record in decision-journal-and-kill-criteria so actual outcomes are compared against the locked pre-commitment prediction without retroactive edits.
3. Whenever the outcome review invalidates a load-bearing governing assumption or triggers a pre-agreed kill/rollback criterion, do NOT settle for a single-loop tactical tweak: carry the reopen-strategy route directly back to workflow-strategy Stage 0 double-loop-learning with the broken assumption, triggered kill criterion, and observed evidence attached in the destination hand.

## Changelog

v0.4.0 (2026-12-21): reissued against Master v1.4 under the value fix (governed partly read: the settled step reached the solo reader mainly as pipeline paperwork). One addition: the solo mode section, the runtime form of the Master v1.4 amendment of 2026-12-21, marked as the library's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

v0.4.3 (2026-12-28): added frontmatter version field in parity with F1, replaced the reviewer seat name in the F2 source pin with "the recorded WF amendments" so the file passes the document check, and added the Post-Decision Feedback Loop routing layer handing invalidated governing assumptions and triggered kill criteria directly to decision-journal-and-kill-criteria (Review Record) and workflow-strategy Stage 0 double-loop-learning. F3, F4, and F5 unchanged; no earlier content removed.

## Post-Launch Mechanism vs Intervention Learning Cross-Link (Additive, 2026-12-29)

Source: 『ブランディングの文法』 (Daisuke Otobe, Sendenkaigi, 2026), pp. 315-321. See [Page-cite verification](references/sources.md).

- **Prepare for the Second Repetition:** Objective: turn iteration into cumulative organizational learning rather than blame/credit reporting. Before locking the WF-08 iteration set, invoke `perception-flow-three-stage-verification` (Stage 3 Post-Launch) whenever a Perception Flow Model governed the campaign, and separate every learning into **Mechanism** (reusable consumer/market causality) vs **Intervention** (the team's 4P lever to repeat or fix in Cycle 2).

v0.4.5 (2026-12-29): Added cross-link to `perception-flow-three-stage-verification` for Post-Launch Mechanism vs Intervention learning (pp. 315-321). F3, F4, and F5 unchanged.
