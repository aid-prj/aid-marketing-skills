---
name: solo-marketer-capacity-triage
version: "1.0.5"
description: "Run Solo-Marketer Mode (conditional Stage 0S in Chain C1, with a narrow entry check from Chain C9) to triage workload for solo, dual-role (兼務), or 1-2 person Japanese corporate marketing teams. Produces a ten-field SoloMarketerCapacityRecord covering full Capacity Inventory and single binding bottleneck, explicit Stop-Doing / Defer List with pull-based new-request rule, Core-in-house vs. Context split with Chain C9 handoff packet, one-page Minimum-Viable Reporting Cadence, and structured Solo Decision Sanity-Check (assumption check plus pre-mortem). Strictly model-agnostic and tool-agnostic."
---

# Solo-Marketer Capacity Triage (ひとりマーケター業務トリアージ)

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Solo-Marketer Capacity Triage (ひとりマーケター業務トリアージ)** (`solo-marketer-capacity-triage`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Run Solo-Marketer Mode (conditional Stage 0S in Chain C1, with a narrow entry check from Chain C9) to triage workload for solo, dual-role (兼務), or 1-2 person Japanese corporate...):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.

## Procedure
1. Read [SUPPLIED] inputs from RouteRecord or `corporate-marketing-intake` (role type, team size, 兼務 duties, agreed business goal, decider, 2-4 week task/request log, recurring report list, pending decisions, any vendor quote already received). Do not apply E4 in this step.
2. Complete Field 1 (role classification, entry path, observation window, and any existing quote carried as a Field 1 input). If the business goal is missing or disputed, trigger E1 (`RETURN TO STAGE 0`). After Field 1 is recorded, apply E4: bypass Stage 0S to Chain C9 Stage 1 only when the request is framed strictly as a vendor quote, proposal, or media-plan audit and no capacity, intake, reporting, or reviewer bottleneck is stated or found. Otherwise continue Stage 0S, including when a solo or 兼務 marketer happens to hold an agency quote.
3. Run Step 1 (Field 2): inventory every active task, meeting, confirmation wait, report prep, ad-hoc request, and 兼務 fixed load; classify each item (protecting `mandatory maintenance`); compute the six-type weekly time split; name the single binding bottleneck with evidence status.
4. Run Step 2 (Fields 3 and 4): sort items into keep, hand off, systematize, or stop using the four criteria and the blank-page question; cap active initiatives at 1-2 with locked continue/stop conditions; write the Stop-Doing / Defer List with concrete restart conditions and decider tags; set the pull-based new-request rule routed to `corporate-managing-up-and-alignment` Field 4; name the freed-time destination before freeing hours; set the confirmation-wait rule if confirmation waits are the bottleneck.
5. Run Step 3 (Fields 5 and 6): separate Core-in-house from Context; choose disposition for each Context item without outsourcing stop/keep judgement; assemble the Field 6 Chain C9 Handoff Packet only when outsourcing is chosen, routing budget approval to `corporate-managing-up-and-alignment` and `one-page-memo`.
6. Run Step 4 (Field 7): audit all recurring reports by decision use; propose the fixed one-page minimum-viable report; separate information-only updates from `one-page-memo` decision asks; flag boss-required reports for decider confirmation.
7. Run Step 5 (Field 8): for each pending solo decision, run the assumption check with explicit basis labels, run `pre-mortem`, identify one missing perspective, route budget/priority/stop decisions to the decider with the three-item packet, and set the review date for `decision-journal-and-kill-criteria`.
8. Complete Field 9 (open decider confirmations, "awaiting vendor quote" when applicable, and wellness boundary check) and Field 10 (upstream/downstream handoff contract and single verdict from the five-value set, using the stated precedence order).
9. Run all F9 quality gates (G1-G10), confirming zero fabrication, zero AI model or tool names, zero em dashes or horizontal bars, and clean F11 no-leakage compliance.
10. Package the final output in the three-part F7 format (①, ②, ③).

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Stop-and-ask and escalation gates; F5 Exclusions; F6 Corporate Production Layer additions (v1.0.1); F7 Output packaging; F8 Plain explanation layer (chartered); F9 Quality gates and Delivered-Sheet Gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
