---
name: workflow-creative
legacy_id: WF-03
description: "Step 3 of the campaign workflow: turn an approved strategy into draft creative and hand it to production. Use when the strategy is fixed."
version: "0.4.9"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Workflow: Creative

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Apply C-E1 and every approval stop below to cleared creative work and formal handoff. Keep the HOLD, return record, named approver and all sign-off requirements. In parallel continue the internal draft from supported premises. Label it provisional. A draft, executive mandate or assumed input cannot grant approval, dispatch, publishing, sending, spending or consent.

**In this skill:** write the approval point into the output and go on. A missing brief or approval does not stop the step: build the brief from what was given, and ask for approval on the finished result.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The approved strategy, audience, promise, and target action.

**Outputs**
- Draft creative that follows the approved strategy, and a handoff to production.

**Failure behaviour**
- If the strategy is not fixed, hold and send the work back to the strategy step.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Creative** (`workflow-creative`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Step 3 of the campaign workflow: turn an approved strategy into draft creative and hand it to production. Use when the strategy is fixed):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).
5. **Written brand sheet**: The brand's written Brand Holotype Model sheet, as defined by [brand-holotype](../brand-holotype/SKILL.md), or an equivalent written brand sheet supplied by the brand owner (current cycle).
   - **Objective:** Every draft is recognizably on-brand from the first version.
   - **Why It Matters:** Drafts made without a written brand sheet come out generic and off-brand, and have to be redone.
   - **Guiding Principle:** Before generating any draft, including creative ideas, headlines, body text, pictures, and layouts, read the written brand sheet and confirm that it contains voice, visual identity, do's and don'ts, and target. A blank field, a placeholder, or an oral description counts as missing. If the sheet is absent or any field is missing, stop and return `HOLD: Research Required`, name every missing field, and point to `brand-holotype` to build or complete the sheet. Do not infer missing brand decisions. This check applies to standard runs, solo mode, and the Lightweight Campaign Entry Bridge. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
   - **Example Implementation:** A client with a font and UI product requested ad drafts before any brand sheet existed. The request returned `HOLD: Research Required` and listed voice, visual identity, do's and don'ts, and target as missing, with a referral to `brand-holotype`. No ad draft was generated. Drafting could begin only after the client supplied a written brand sheet containing all four fields.

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
[W] Table=Output specification | Field=Received strategy check | Type=the strategy hand named as received, with the owner's approval of the strategy confirmed as recorded in it, and each gap in it named, or none | Allowed unknowns=a gap is named and returned to the strategy step, never filled by guessing; a hand without the owner's strategy approval recorded is not received, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off | Dependencies=the strategy hand as handed over | Next decision=a hand without the recorded strategy approval stops this step at HOLD and goes back to the strategy step, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off
[W] Table=Output specification | Field=Decision carried in | Type=the strategy decision restated exactly as received from the strategy step, in one line; this step does not change it | Allowed unknowns=none: where the decision cannot be expressed as received, the decision line reads return to the strategy step, or stop, or refuse, with the reason | Dependencies=received strategy check | Next decision=production works from this decision and from no other; the creative product serves it and never replaces it
[W] Table=Output specification | Field=Exclusions surfaced | Type=the work this step never does, stated from section 13.3 as guidance early: re-deciding the strategy, the decision, the target perception, or the observable; filling a strategy hand gap by guessing, or starting creative work on a hand whose strategy approval is not recorded, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off; production; applying the plan-layer model as this step's framework, or writing the media plan; media selection and buying in detail; measurement, reporting, and launching; invented facts and promises; reviving a stopped or refused item; softening a refusal; a verdict that one route is cheaper or faster; never absorbed into the creative hand | Allowed unknowns=none: the exclusions are always stated | Dependencies=section 13.3 exclusions and the received strategy hand | Next decision=excluded work is decided by its own step or by the owner; this hand contains the creative product only
[W] Table=Output specification | Field=Creative idea | Type=the one creative idea, in one line, that carries the decision to the audience | Allowed unknowns=none where a creative hand is made; not applicable where the hand is a HOLD return | Dependencies=decision carried in and the gap | Next decision=the single idea the expression develops; a second idea is a second hand, not an addition to this one
[W] Table=Output specification | Field=Expression (the creative product) | Type=the expression in producible draft detail: the exact words of every headline and body text, each picture described in words, and the layout or sequence written in words, in the form and size the strategy hand names | Allowed unknowns=a detail the hand does not fix may read not supplied; production is never left to invent words, pictures, or claims | Dependencies=creative idea | Next decision=the production step produces from this field without inventing; anything not written here is not produced
[W] Table=Output specification | Field=Perception move | Type=how the expression moves the audience from current perception to target perception across the gap, element by element, worked from the Perception Flow Model as the plan-layer reference the hand carries | Allowed unknowns=not supplied, or provisional marked provisional, where the hand carries no basis for an element's move | Dependencies=decision carried in, current and target perception, and the gap, all as received | Next decision=shows why each element of the expression exists; an element with no move is removed
[W] Table=Output specification | Field=Stop or refuse check | Type=every item in the strategy's stop or refuse field checked by name against the expression, in words, in pictures, and in implication, with the result stated item by item; plus any element this step itself refuses, carried as a refusal | Allowed unknowns=none | Dependencies=the strategy hand's stop or refuse field and the finished expression | Next decision=nothing stopped or refused reaches production in any form; a refusal here is lifted only by the strategy step or by the owner at the approval point, recorded in the hand
[W] Table=Output specification | Field=Claim check | Type=every claim in the expression listed and traced to the fact in the brief or the strategy hand that carries it; a claim no fact carries is removed, or the element carrying it is refused | Allowed unknowns=none: an untraced claim never passes silently | Dependencies=the brief facts as carried in the strategy hand | Next decision=production may use only the claims that pass this check, in the words this check passed
[W] Table=Output specification | Field=Observable carried forward | Type=the observable measurement will check, restated from the strategy step unchanged, with its unit, its comparison point, and its measurement window; plus any element of the expression that would change what will be counted, named, or none | Allowed unknowns=parts may read not supplied exactly as they arrived; no part is completed by invention here | Dependencies=the strategy hand | Next decision=measurement later reports against this observable and no other; an element named here is removed before production
[W] Table=Output specification | Field=Rejected directions | Type=the creative directions considered for this hand and not used, named one by one with the reason in one line, or none | Allowed unknowns=none where directions were considered | Dependencies=creative idea | Next decision=production and later steps do not revive a rejected direction without returning to this step
[W] Table=Output specification | Field=Human approval point | Type=the owner approves the creative product in this draft form before production starts; no approval means no production | Allowed unknowns=none allowed to pass silently: if no approver is named in the hand, the creative hand is marked HOLD and returned to the strategy step | Dependencies=whole hand | Next decision=production starts only after this approval
[W] Table=Output specification | Field=Time and cost (agency vs own route) | Type=deadline, and the time and money for each route as stated in the strategy hand or the brief; temporary input alias for this version only: accept the previous parenthetical label, namely the earlier Time and cost label that compared an agency with the originating organization, and read that field as Time and cost (agency vs own route); always write Time and cost (agency vs own route) in output, matching the strategy, creative, and production steps; this alias will be removed in the next minor version, v0.5.0 | Allowed unknowns=not supplied, route by route | Dependencies=the hand's stated limits | Next decision=a route is chosen on stated facts, never on an invented saving
[W] Item=Decision trail | Value=Every fact in the hand traces to the strategy hand or is marked not supplied or provisional. A change to the decision, the target perception, or the observable reopens the strategy step, not this step; a change to the expression reopens this step and its approval.
Credit: workflow-creative.
END OUTPUT SPEC

The twelve fields are produced in the block's order: Received strategy check; Decision carried in; Exclusions surfaced; Creative idea; Expression (the creative product); Perception move; Stop or refuse check; Claim check; Observable carried forward; Rejected directions; Human approval point; Time and cost (agency vs own route). After the framework output, every output carries the plain explanation block, then the multiple-choice next steps tied to the chain, and the credit line as the output's last element, character exact.

## Procedure (how the skill runs; Master section 7 order)

Step 1: first run the written brand sheet check in Required Evidence Inputs and stop if it returns `HOLD: Research Required`. Then read the strategy step's strategy hand as received, confirm the owner's strategy approval is recorded in it, and check it for gaps. A missing approval stops the step at HOLD: write the HOLD return and end, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off. A decisive gap returns the same way. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
Step 2: restate the decision exactly as received, in one line. If it cannot be expressed as received, return to the strategy step with the reason.
Step 3: write the one creative idea in one line, serving the decision.
Step 4: write the expression in producible draft detail: exact words, pictures described, layout or sequence in words, form and size as the hand names.
Step 5: write the perception move, element by element, from the hand's perceptions and gap; remove any element with no move.
Step 6: run the stop or refuse check by name against the expression, then the claim check against the brief facts. Remove or refuse what fails; never soften a refusal.
Step 7: carry the observable forward unchanged, name and remove any element that changes the counting, and write the rejected directions, the approval point, and time and cost as stated. Assemble in the section 2S order, run the F4 self-check, and record it through F9.
Working rules that bind every run:
- A strategy hand without its approval recorded stops at HOLD (Master edge C-E1); no creative work starts on it, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- The expression serves the decision exactly as received (Master edge C-E2); re-deciding is a return to the strategy step.
- Nothing stopped or refused appears in the expression in any form (Master edge C-E3).
- Every claim traces to a brief fact (Master edge C-E4).
- The observable is carried unchanged, and no element changes the counting (Master edge C-E5).
- No approval of the creative, no production (Master edge C-E6).
- Time and cost are recorded facts. No route is ever declared cheaper or faster.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output); F5 Exclusions (named; from the Master, section 13.3); F6 No additions rule; F7 Deviation classes (carried verbatim; checked on every build and every output); F8 Reader layers (fixed shape; Master sections 15 and 16); F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements (labels and definitions carried from Master section 3); Conflicts register; Solo mode (workflow extension, chartered by Master v1.3 amendment 2026-12-21).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
