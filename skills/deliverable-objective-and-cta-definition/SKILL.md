---
name: deliverable-objective-and-cta-definition
version: "1.0.2"
description: "Locks one objective, exactly one target action, the value exchange, the success criterion, and the anti-goals before outlining or drafting. Use before drafting an article, post, landing page, carousel, offer page, slide deck, or email. Holds if the target reader or business context is missing or unconfirmed."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Deliverable Objective and CTA Definition (Pre-Draft Gate)

Check each implied claim in copy and buttons on every draft. Verify who can do or receive what, including ease and availability, for this offer. Omit unsupported promises. Use [run evidence](../../docs/run-evidence.md).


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
- The deliverable type, the Target Reader, and the upstream foundation.

**Outputs**
- One locked deliverable objective, exactly one Target CTA, the value exchange, the success criterion, and the anti-goals.

**Failure behaviour**
- If more than one Target CTA is proposed, lock one or hold.
- If the reader is unknown, stop before outlining or drafting.

## F1 Header block
Skill slug: deliverable-objective-and-cta-definition | Skill: Deliverable Objective and CTA Definition (Pre-Draft Gate) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, brand-agnostic, tool/model-agnostic) | Scope: locking the objective, the single Target CTA, the value exchange, the success criterion, and the anti-goals of one deliverable before any outlining or drafting begins, for any brand, any channel, and any deliverable type.
Scope statement: this skill produces only the Locked Deliverable Objective and CTA Brief at F3. It runs before outlining and drafting. Its locked brief feeds the outlining and drafting skills, and it feeds `cta-achievement-reader-test` at the end of the chain, which tests the finished draft against the locked Target CTA with a hard bar of at least 9 of 10 `ACHIEVED` verdicts. Every brand or project specific enters only through explicit generic input slots: Target Reader (from the brand's Brand Holotype Model), Strategy and Funnel Stage, Deliverable Type and Channel Slot, Brand Voice and House Style, and Living Docs. The skill names no brand, tagline, vendor, model, or tool. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: pre-draft objective and CTA definition standard (2026-12-29), paired with `cta-achievement-reader-test` v1.0.0, gated by `decision-research-readiness-gate`, grounded in the Target Reader of `brand-holotype`, and handed to outlining and drafting skills such as `article-outline-ja`, `note-long-form-article-ja`, and `b2b-landing-page-wireframe-and-copy-ja`.
- Evidence labels (working record only): `[SUPPLIED]` a dated living doc or record the requester provides; `[LOCKED]` a field fixed by this skill's brief; `[MISSING]` a required input not supplied.
- Discipline:
  1. **One objective, one CTA.** A deliverable that asks for two or more actions splits reader attention and dilutes both. Exactly one Target CTA is locked; every other candidate action moves to Anti-Goals.
  2. **The Target Reader comes from the Brand Holotype Model.** Never invent, average, or generalize a reader. A generic reader ("marketers", "business owners", "everyone") is treated as missing.
  3. **Objective is a shift, not a topic.** "Explain X" is a topic. "The reader moves from believing X is too hard to believing they can do X in 15 minutes" is an objective.
  4. **The success criterion is fixed.** The locked brief always carries the downstream bar: at least 9 of 10 `ACHIEVED` verdicts (90% or more) in `cta-achievement-reader-test`. The bar is never lowered for a deliverable.
  5. **Model-agnostic and tool-agnostic.** The brief never names or requires a specific AI model, vendor, or tool.

## Required Evidence Inputs
Before locking any brief, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Reader Description (required):** pulled directly from the brand's Brand Holotype Model living doc (`brand-holotype-lock.md` or the equivalent Brand Holotype Model specification), including the reader's role, situation, pains, decision criteria, and objections. If it is missing, generic, stale, or unconfirmed, stop immediately.
2. **Strategy and Funnel Stage / Business Context (required):** the approved strategy and target lock (`strategy-and-target-lock.md` or equivalent), the funnel stage (awareness, consideration, decision, retention), the business goal this deliverable serves, and the offer or next step the brand actually provides.
2a. **Perception Flow Model stage (required, v1.0.1):** the locked Perception Flow Model sheet (`pfm-lock.md` or equivalent), and the one Perception Flow Model stage this deliverable serves, named as that sheet names it (the book's standard form (legacy): 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信), with the current perception and the intended perception at that stage. If the stage is not stated but is obvious from common sense, given the deliverable type, placement, and surrounding chain, infer it and mark it `inferred` with a one-line reason. If `pfm-lock.md` is missing, stale, or provisional, or the stage is genuinely ambiguous, stop and return `HOLD: Research Required`, naming the Perception Flow Model as the missing input. Run `foundation-order-gate` first when it is available, to confirm the foundation order. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
3. **Deliverable Type and Channel Slot (required, generic input slot):** the deliverable type (long-form article, social post or thread, landing page, carousel, offer page, slide deck, email, or other) and the channel and placement where the reader will meet it.
4. **Brand Voice and House Style (optional):** the brand's voice living doc (`brand-voice-lock.md` or equivalent), used only to phrase the CTA in the brand's register.
5. **Existing CTA or offer constraints (optional):** any approved CTA wording, link destination, form, or compliance limit that the Target CTA must respect.

If input 1, 2, or 3 is missing, generic, or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and the exact living doc or record that must supply it. Never fill a missing Target Reader or business context from memory or assumption. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the Locked Deliverable Objective and CTA Brief with the five locked fields below, in exact order, followed by the handoff block.

```
# Locked Deliverable Objective and CTA Brief
Deliverable: <title or working name> | Type: <deliverable type> | Channel slot: <channel and placement>
Target Reader source: <Brand Holotype Model living doc name, version or date>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Locked Deliverable Objective
<One sentence naming one concrete shift in the reader's belief or decision, from the current state to the target state. Not a topic summary.>

Perception Flow Model stage: <stage name from pfm-lock.md> | declared / inferred (reason)
Target perception change: <current perception -> intended perception, in the reader's words>
Objective format: STAC, as defined by `stac-objective-setting` v1.0.0

## 2. Single Target CTA
<Exactly one concrete, verifiable action the reader executes immediately after reading.>
- Verifiable completion signal: <what observable act counts as done>
- Where and how it appears: <placement in the deliverable>
- Rejected additional CTAs (multi-CTA dilution): <each other candidate action, moved to Anti-Goals>

## 3. Value Exchange
- Reader gets: <the concrete payoff of taking the Target CTA>
- Reader gives: <effort, time, money, data, or risk the CTA asks>
- Why the payoff beats the friction right now: <one or two sentences grounded in the Target Reader>

## 4. Measurable Success Criterion
At least 9 of 10 ACHIEVED verdicts (90% or more) in downstream cta-achievement-reader-test, judged against the Single Target CTA above.

## 5. Anti-Goals / Out-of-Scope CTAs
- <what this deliverable will NOT ask the reader to do>
- <belief or action this deliverable will NOT try to change>

## Handoff
- To outlining and drafting: <skills that receive this brief>
- To post-draft test: cta-achievement-reader-test (receives this brief, the finished draft, and the Target Reader)
```

Field rules:
1. **Locked Deliverable Objective:** one sentence, one shift in belief or decision. Reject topic summaries, lists of goals, and objectives that name no reader change.
2. **Single Target CTA:** Verify availability or defer the CTA. Require exactly one action, concrete and verifiable, executable immediately after reading. Examples of valid Target CTAs: copying and trying a starter prompt or skill, booking a demo, downloading a template, subscribing, purchasing, replying. If the requester supplies several CTAs, lock the one that best serves the funnel stage and move the rest to Anti-Goals, recording the choice and its reason. If the requester insists on several equal CTAs, return the brief with the conflict named and do not lock it.
3. **Value Exchange:** state both sides. If the effort or risk asked exceeds the payoff for this Target Reader at this funnel stage, flag it in the brief as a CTA friction risk for the drafting skills.
4. **Measurable Success Criterion:** always at least 9 of 10 `ACHIEVED` (90% or more) in `cta-achievement-reader-test`. Never restate it as a softer bar.
5. **Anti-Goals / Out-of-Scope CTAs:** at least one entry. Include every rejected additional CTA.
6. The brief is locked once issued. A change to the Target Reader, strategy, funnel stage, or Target CTA creates a new dated version of the brief, and any draft built on the old brief must be re-tested by `cta-achievement-reader-test`.

Credit: Library maintainers
END OUTPUT SPEC
**Setting the Target CTA from this buyer's real path:** first write how, where and by whom the final act is really done for this offer. If it can be done right after reading, lock it. If it happens later, in another place, or needs another person's decision, lock the nearest observable step this reader can take at the moment of contact, and record the final act it leads to. The sample actions above only show how concrete a CTA must be.

## Perception Flow Model stage, STAC format, and scoring criteria (v1.0.1)
- **Objective:** the deliverable objective is one perception change at one stage of the Perception Flow Model, and the scoring criteria derived from it must be fixed before any draft exists, so the draft is tested against the objective rather than the objective being fitted to the draft.
- Name the Perception Flow Model stage and the target perception change in the locked brief, read from `pfm-lock.md`.
- Write the objective in the STAC format defined by `stac-objective-setting` v1.0.0. This skill does not define that format.
- **Scoring criteria locked before drafting:** before handing the brief to outlining or drafting, write each scoring dimension as observable reader evidence tied to the objective, meaning what the Target Reader would understand, believe, or do, with anchored levels, at least for 3, 4, and 5. The criteria are locked with the brief and are not rewritten after seeing the draft. If they cannot be written, return `HOLD: Research Required` naming the missing scoring criteria.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Inputs 1 to 3 supplied, specific, and confirmed; otherwise `HOLD: Research Required` with each gap named |
| 2 | Target Reader source | Target Reader quoted or summarized from the Brand Holotype Model living doc, with source and date; never invented |
| 3 | Objective | One concrete shift in reader belief or decision, not a topic summary |
| 4 | Single CTA | Exactly one Target CTA, concrete, verifiable, immediately executable; extra CTAs moved to Anti-Goals |
| 5 | Value Exchange | Reader gets, reader gives, and why payoff beats friction are all stated |
| 6 | Success criterion | States at least 9 of 10 `ACHIEVED` (90% or more) in `cta-achievement-reader-test` |
| 7 | Anti-Goals | At least one out-of-scope CTA or change named |
| 8 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal script paths, Brand Holotype Model written in full, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not outline, draft, edit, or design the deliverable.
- Does not test a finished draft (that is `cta-achievement-reader-test`).
- Does not define or change the Brand Holotype Model, strategy, or voice (those come from their own producer skills and living docs).
- Does not publish, schedule, or approve anything.
- Does not invent a Target Reader, funnel stage, or offer.

## F6 No additions rule
Only the Locked Deliverable Objective and CTA Brief at F3, in the F8 order. No extra CTAs, no draft copy, no channel plan, and no tool recommendations.

## F7 Deviation classes
- D1: Locking a brief while the Target Reader from the Brand Holotype Model is missing, generic, or unconfirmed (must return `HOLD: Research Required`).
- D2: Locking two or more Target CTAs, or leaving a secondary CTA inside the deliverable without moving it to Anti-Goals.
- D3: Writing the objective as a topic summary instead of a reader belief or decision shift.
- D4: Lowering, omitting, or softening the success criterion of at least 9 of 10 `ACHIEVED` (90% or more).
- D5: Embedding a brand name, tagline, vendor or model name, internal path, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Locked Deliverable Objective and CTA Brief with its five fields and handoff block, ending with `Credit: Library maintainers`, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the drafter. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F10 Test hooks
- T1: Target Reader missing or generic ("small business owners") returns `HOLD: Research Required` and locks nothing.
- T2: Requester supplies three CTAs (subscribe, book a demo, download a template) for a decision-stage landing page; the brief locks one, moves the other two to Anti-Goals, and records the reason.
- T3: Objective written as "Introduce the reporting feature" is rejected and rewritten as a reader belief or decision shift.
- T4: `aid_doc_check.py --repo public --strict-palette` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the locked field names and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/deliverable-objective-and-cta-definition/SKILL.md`. Layer 0 universal meta-process. Strictly project-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect Required Evidence Inputs and run `decision-research-readiness-gate`. On any missing, generic, or unconfirmed required input, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Read the Target Reader from the Brand Holotype Model living doc and the funnel stage and offer from the strategy and target lock.
3. Write the Locked Deliverable Objective as one reader belief or decision shift.
4. Lock exactly one Target CTA with its verifiable completion signal and placement; move every other candidate CTA to Anti-Goals.
5. Write the Value Exchange and flag any CTA friction risk.
6. Record the fixed success criterion (at least 9 of 10 `ACHIEVED`, 90% or more, in `cta-achievement-reader-test`) and the Anti-Goals.
7. Run the F4 self-check and hand the brief to the outlining and drafting skills and to `cta-achievement-reader-test`.

## Handoff Contract
### Upstream Inputs
- `brand-holotype` and the Brand Holotype Model living doc (`brand-holotype-lock.md` or equivalent): Target Reader Description.
- Strategy and target lock (`strategy-and-target-lock.md` or equivalent): strategy, funnel stage, business goal, offer or next step.
- Requester: Deliverable Type and Channel Slot.
- Optional: Brand Voice and House Style living doc (`brand-voice-lock.md` or equivalent); approved CTA or offer constraints.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.

### Downstream Handoffs
- Outlining and drafting skills, such as `article-outline-ja`, `note-long-form-article-ja`, `b2b-landing-page-wireframe-and-copy-ja`, and the social, carousel, deck, and email drafting skills: receive the locked brief before outlining or drafting.
- `cta-achievement-reader-test`: receives the locked Deliverable Objective, Single Target CTA, Value Exchange, and the success criterion of at least 9 of 10 `ACHIEVED` (90% or more), together with the finished draft and the Target Reader.
- `publishing-qa`: may check that a conversion-oriented deliverable carries a locked brief before release.

## Worked Example (brand-agnostic)
Input: a generic B2B SaaS company selling scheduling software to operations teams. Target Reader from its Brand Holotype Model living doc: an operations manager at a mid-size services firm who loses hours each week to manual shift coordination, has tried two spreadsheets that broke, and distrusts vendor demos. Funnel stage: consideration. Deliverable: a long-form article on the company blog. Channel slot: blog article reached from a newsletter.

Locked brief (abridged):
1. Locked Deliverable Objective: the reader moves from "fixing shift coordination means another tool rollout" to "I can test a lighter coordination method on next week's schedule without a rollout".
2. Single Target CTA: download the one-page weekly shift coordination template. Verifiable completion signal: template download. Placement: one link after the worked walkthrough and again at the end. Rejected additional CTA: book a demo (moved to Anti-Goals).
3. Value Exchange: reader gets a ready template usable on next week's schedule; reader gives an email address and about two minutes; the payoff beats the friction because the reader can test it on real shifts this week without talking to sales.
4. Measurable Success Criterion: at least 9 of 10 `ACHIEVED` (90% or more) in `cta-achievement-reader-test`.
5. Anti-Goals: will not ask for a demo booking; will not ask the reader to start a paid trial; will not argue for replacing the reader's whole scheduling system.

## Changelog
- v1.0.1 (2026-12-29): Tied the objective to one Perception Flow Model stage read from pfm-lock.md, with declared or inferred marking; required the STAC objective format by reference to `stac-objective-setting` v1.0.0; and required scoring criteria, written as observable reader evidence with anchored levels, to be locked before drafting.
- v1.0.0 (2026-12-29): Initial release of the pre-draft objective and CTA definition gate, paired with `cta-achievement-reader-test`.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
