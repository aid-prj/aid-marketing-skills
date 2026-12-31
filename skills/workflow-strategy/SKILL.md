---
name: workflow-strategy
legacy_id: WF-02
version: "0.5.1"
description: "Step 2 of the campaign workflow: decide the approach from an approved brief and hand it to planning. Use when a brief is approved and creative work has not begun."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Workflow: Strategy

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Apply S-E6 and every approval stop below to cleared creative work and formal handoff. Keep the HOLD, return record, named approver and all sign-off requirements. In parallel continue the internal draft from supported premises. Label it provisional. A draft, executive mandate or assumed input cannot grant approval, dispatch, publishing, sending, spending or consent.

**In this skill:** write the approval point into the output and go on. A missing brief or approval does not stop the step: build the brief from what was given, and ask for approval on the finished result.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Execute Step 2 of the campaign workflow: translate an approved brief and verified intake bottleneck into a coherent strategic approach (diagnosis, guiding policy, target/channel/creative direction) and hand it cleanly to planning before creative work begins, under the F3 contract.
- **Testable:** Output passes when (1) Required Evidence Inputs (verified intake facts and current business bottleneck dated within 30 days) and an approved brief are confirmed, (2) strategic choices explicitly name trade-offs and measurable success/kill criteria before creative begins, (3) handoff to planning is explicit, and (4) an unapproved brief or missing bottleneck evidence triggers `HOLD`.
- **Achievable:** Coherent Step 2 strategy packet bridging intake/brief and campaign planning.
- **Consistent:** Preserves every existing Required Evidence Input, F3 rule, Procedure step, and `references/` file verbatim.

## Primary Frameworks

1. **The Strategy Kernel (Diagnosis, Guiding Policy, Coherent Action)** - Richard Rumelt, *Good Strategy Bad Strategy: The Difference and Why It Matters*, Crown Business, 2011. *Governs:* grounding Step 2 in the real business bottleneck diagnosis before choosing actions.
2. **Where to Play & How to Win (Strategy Cascade)** - A. G. Lafley and Roger L. Martin, *Playing to Win: How Strategy Really Works*, Harvard Business Review Press, 2013. *Governs:* making explicit, integrated choices on target audience, channel focus, and competitive advantage rather than wish-list goals.
3. **Long-Term Brand Building vs. Short-Term Activation Balance** - Les Binet and Peter Field, *The Long and the Short of It: Balancing Short and Long-Term Marketing Strategies*, Institute of Practitioners in Advertising (IPA), 2013. *Governs:* aligning campaign horizon and KPIs with whether the approved brief targets mental availability or immediate conversion.
4. **When Not to Use:** Do not run before the brief is approved or after creative execution has already started without resetting upstream (issue `HOLD` if intake/brief inputs are missing).

## Framework Operational Gates (Mandatory Before Release)

1. **Rumelt Strategy Kernel Gate**: Verify the Step 2 strategy output explicitly states all 3 Kernel components: (a) Diagnosis of the real bottleneck from dated intake data, (b) Guiding Policy, and (c) Coherent Actions. PASS: all 3 Kernel components present and directly addressing the verified bottleneck; FAIL: wish-list goals or tactics disconnected from the diagnosed bottleneck.
2. **Lafley & Martin Where-to-Play / How-to-Win Gate**: Confirm explicit integrated choices and what is excluded. PASS: names target segment, primary channel(s), competitive advantage, and >= 1 explicit 'will not do' trade-off; FAIL: 'target everyone on every channel' with 0 exclusions. Library operating threshold (not from Lafley & Martin): the >= 1 exclusion minimum is a library rule, not a count stated by Lafley & Martin.
3. **Binet & Field Brand-vs-Activation Balance Gate**: Align campaign KPI horizon and budget split with the approved brief's objective (mental availability vs. short-term conversion). PASS: explicitly states brand-building vs. activation split (citing Binet & Field 60/40 baseline or justified B2B/bottleneck deviation) with horizon-matched KPIs; FAIL: measuring long-term brand work only on 7-day clicks or skipping activation on a 4% funnel leak. Library operating threshold (not from Binet & Field): the 7-day and 4% figures are library examples of mismatched KPIs, not figures stated by Binet & Field.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Strategy** (`workflow-strategy`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Step 2 of the campaign workflow: decide the approach from an approved brief and hand it to planning. Use when a brief is approved and creative work has not begun):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
[W] Table=Output specification | Field=Received brief check | Type=the approved 01 Brief named as received, with each gap in it named, or none | Allowed unknowns=a gap is named and returned to 01, never filled by guessing | Dependencies=the approved brief as handed over | Next decision=a brief with a decisive gap stops this step and goes back to 01
[W] Table=Output specification | Field=Decision | Type=the approach decided, in one line, before any creative exists | Allowed unknowns=none: where no approach can be decided on the brief as received, the decision line reads return to 01, or stop, or refuse, with the reason | Dependencies=received brief check and route taken | Next decision=the plan step works from this decision and from no other
[W] Table=Output specification | Field=Route taken | Type=the FICC quadrant loop first, then targeting, JTBD, and positioning, each marked used or not needed for this case, with the reason in one line | Allowed unknowns=none | Dependencies=the brief's facts | Next decision=shows which existing strategy skills did the work; no new framework is defined here
[W] Table=Output specification | Field=Current perception | Type=how the audience thinks of the business now, from brief facts only | Allowed unknowns=not supplied, or provisional marked provisional, where the brief carries no perception evidence | Dependencies=brief facts | Next decision=the starting point the plan must move from
[W] Table=Output specification | Field=Target perception | Type=how the audience is to think of the business after the work, in one line | Allowed unknowns=none where a decision is made; not applicable where the decision is return, stop, or refuse | Dependencies=decision | Next decision=the aim the plan step builds toward
[W] Table=Output specification | Field=Gap | Type=the distance between current perception and target perception, stated as what has to change in the audience's mind | Allowed unknowns=not applicable where the decision is return, stop, or refuse; there the gap field states the brief gap or the reason instead | Dependencies=current and target perception | Next decision=the plan step sizes its work against this gap
[W] Table=Output specification | Field=What to stop or refuse | Type=every current activity, claim, or direction this strategy stops or refuses, named one by one; where nothing is stopped, the field says so and why | Allowed unknowns=none | Dependencies=decision and route taken | Next decision=nothing stopped or refused is revived by the plan or by creative work
[W] Table=Output specification | Field=Observable measurement will check | Type=the one observable named before any work starts, with its unit, its comparison point, and its measurement window; target kept separate from anything already observed | Allowed unknowns=any of unit, comparison point, or window may read not supplied; no number is invented to complete the field | Dependencies=decision and target perception | Next decision=measurement later reports against this observable and no other
[W] Table=Output specification | Field=Plan-layer reference carried in the hand | Type=the Perception Flow Model named as the plan-layer reference the plan step works from | Allowed unknowns=none | Dependencies=whole hand | Next decision=the plan step, not this step, applies that model; this step only hands it in
[W] Table=Output specification | Field=Human approval point | Type=the owner approves the strategy before creative work starts; no approval means no creative work | Allowed unknowns=none allowed to pass silently: if no approver is named in the brief, the hand is marked HOLD and returned to 01 | Dependencies=whole hand | Next decision=creative work starts only after this approval
[W] Table=Output specification | Field=Time and cost (agency vs own route) | Type=deadline, and the time and money for each route as stated in the brief; temporary input alias for this version only: accept the previous parenthetical label, namely the earlier Time and cost label that compared an agency with the originating organization, and read that field as Time and cost (agency vs own route); always write Time and cost (agency vs own route) in output, matching the strategy, creative, and production steps; this alias will be removed in the next minor version, v0.5.0 | Allowed unknowns=not supplied, route by route | Dependencies=the brief's stated limits | Next decision=a route is chosen on stated facts, never on an invented saving
[W] Item=Decision trail | Value=Every fact in the hand traces to the approved brief or is marked not supplied or provisional. A change to the decision, the target perception, or the observable reopens this step; a change to wording alone does not.
Credit: workflow-strategy.
END OUTPUT SPEC

**Steps 01 and plan:** the library has no separate workflow skill for these two steps. For 01, use the brief the person already has, or build one from what was given in the form that fits the job. For the plan step, use `perception-flow` and carry its record forward as the plan. "Return to 01" means repairing that brief, then continuing.

The eleven fields are produced in the block's order: Received brief check; Decision; Route taken; Current perception; Target perception; Gap; What to stop or refuse; Observable measurement will check; Plan-layer reference carried in the hand; Human approval point; Time and cost (agency vs own route). After the framework output, every output carries the plain explanation block, then the multiple-choice next steps tied to the chain, and the credit line as the output's last element, character exact.

## Procedure (how the skill runs; Master section 7 order)

Step 1: read the approved 01 Brief as received and check it for gaps. A decisive gap stops the step: write the return hand and end.
Step 2: run the FICC quadrant loop first, through the existing FICC skill. Record its reading in the route field.
Step 3: run targeting, JTBD, and positioning only as the case needs, through the existing skills; mark each used or not needed, with the reason.
Step 4: write the decision in one line, then current perception, target perception, and the gap, from brief facts only.
Step 5: write what to stop or refuse, named one by one; a refusal is written as a refusal.
Step 6: name the observable, the plan-layer reference, the approval point, and time and cost as stated in the brief. Assemble in the section 2S order, run the F4 self-check, and record it through F9.
Working rules that bind every run:
- A decisive brief gap returns the hand to 01 (Master edge S-E1); nothing is guessed.
- The FICC quadrant loop runs first (Master edge S-E2); later routes follow only as needed.
- Target perception and gap follow from the decision (Master edge S-E3).
- Nothing stopped or refused is revived downstream (Master edge S-E4).
- Measurement reports against the observable named here and no other (Master edge S-E5).
- No approval, no creative work (Master edge S-E6).
- Time and cost are recorded facts. No route is ever declared cheaper or faster.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master sections 15 and 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (labels and definitions carried from Master section 3); Conflicts register; Solo mode (workflow extension, chartered by Master v1.1 amendment 2026-12-21); Root-Problem & Strategic Decision Skill Group (workflow routing layer, v0.4.0, 2026-12-28); Canonical Living-Doc Exit Save and Delta-Update Contract.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v0.5.0 (2026-12-29)
- Operationalized Rumelt Strategy Kernel (3 components), Lafley & Martin Where-to-Play/How-to-Win (>= 1 exclusion), and Binet & Field Brand-vs-Activation Balance gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Rumelt 2011; Lafley & Martin 2013; Binet & Field 2013), and `evals/workflow-strategy/cases.yaml` + `assertions.json`.
- Preserved all existing Required Evidence Inputs, F3 rules, Procedure steps, and `references/` files verbatim. Retired rules: none.
