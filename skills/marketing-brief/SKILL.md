---
name: marketing-brief
version: "1.2.1"
description: "Write and check a single-minded, objective-first marketing brief for one reader-facing piece before drafting. Links business, behaviour, and communication objectives to locked upstream strategy and Perception Flow Model records, requires dated audience evidence (HOLD: Research Required if missing), locks success criteria before drafting, and requires receiver acceptance."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Marketing Brief

Before writing, carry the current objective, audience, actual approval state, source revisions, voice and exclusions into the brief. Check the final sample against each. If a premise changes, reopen the dependent decision and keep unrelated approvals. See [run evidence](../../docs/run-evidence.md).

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** Research the audience and give sources and dates. Preserve actual sign-offs. If pending, record the brief as a draft and the approval as deferred. Continue the working draft. Keep an unmet acceptance check open until real approval is recorded.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The request for one piece of work.
- The locked foundation records: strategy record, Canonical Quadrant, Brand Holotype Model, and Perception Flow Model lock, each with its version or date.
- The Perception Flow Model stage served, its current and intended reader perceptions, and its passing read-aloud record.
- The upstream objective cascade and `parent_objective_ref` linking Strategy -> Canonical Quadrant -> Brand Holotype Model -> Perception Flow Model -> brief -> output.
- Evidence about the audience: what they currently think, feel and do, with source and date (recorded in `Audience evidence:` in section 4 or section 3).
- The business result the work serves, and any later measure or benchmark.
- The roles that issue, approve and receive the brief.
- For a brief under the transition contract: the Perception Flow Model transition row the piece serves, the audience perception before and after contact, the Brand Holotype Model personality, the action standard agreed for judging the work, and the client and agency leads who sign.

**Outputs**
- One written brief in the section order of [assets/brief-template.md](assets/brief-template.md).
- When a client team briefs an agency or another creative specialist on one stimulus, the companion layout [assets/creative-brief-template.md](assets/creative-brief-template.md).
- A checker result from `scripts/check_marketing_brief.py`: PASS (exit 0), FAIL with each missing decision named (exit 1), unreadable/usage error (exit 2), or `HOLD: Research Required` with `HOLD_RESEARCH_REQUIRED` (exit 3) when audience evidence with source and date is missing.

**Failure behaviour**
- If the upstream strategy is missing or undated, return \`HOLD: Research Required\` and name the strategy record needed. Do not invent a strategy inside the brief.
- If the audience's current state is unknown or `Audience evidence:` lacks a source and date, `scripts/check_marketing_brief.py` returns `HOLD: Research Required` (exit 3, `HOLD_RESEARCH_REQUIRED`). Do not substitute an assumption for evidence.
- If the receiver has not accepted the brief, the brief stays at status issued, and drafting does not start.

## Objective of this skill

Every piece of creative work starts from a short, written brief that states the change it must cause in a named audience, links that change to the business result it serves, and fixes before drafting how the work will be judged. Then the maker aims at the right outcome, and reviewers judge the work against the brief rather than taste.

Test: the brief passes \`scripts/check_marketing_brief.py\`, its success criteria were locked before the first draft, and the receiver accepted it before drafting.

Why: industry research finds objectives are "the most critical yet most poorly defined element of every brief", and a good brief "act[s] as a neutral reference point for assessing the work" (IPA and BetterBriefs, 2022). Sources are listed in [references/sources.md](references/sources.md).

## Sections, in order, each with the objective it serves

Write the brief in this reading order. You may think in any order, but the finished brief records every decision.

| # | Section | Objective this section serves | What a passing section contains |
|---|---|---|---|
| 1 | Why this brief exists | The maker solves the real problem, not a guessed one. | The background, the problem or opportunity, and why now. |
| 2 | Upstream strategy this brief serves | The brief inherits direction instead of inventing it. | The strategy record name and the Perception Flow Model lock, each with its version or date, and the line it serves. |
| 3 | Objectives, linked | Success is defined at each level, and the levels agree. | Business objective; behaviour objective; communication objective written as a shift from the audience's current state to the intended state. Few, linked, consistent. |
| 4 | Audience | The work speaks to someone specific. | Who, beyond demographics, with the attitude or behaviour that matters; who it is not for; and `Audience evidence:` with source and date. |
| 5 | Audience problem or insight | The message has a reason to work for this audience. | The tension or truth that links the audience to the objective. |
| 6 | Single-minded message and proof | The work has one job. | One message, not a tagline and not an execution; the proof points behind it. |
| 7 | Desired response | The maker knows what the audience should think, feel and do. | Think, feel, and the one target action. |
| 8 | Success criteria, locked before drafting | The work is judged by a yardstick agreed before drafting. | Criteria derived from the communication objective, the lock time, and a later measure or benchmark where one exists. |
| 9 | Boundaries and mandatories | Constraints are known without dictating the solution. | Deliverables, channels, tone, mandatories, timing, budget. Keep production rules apart from direction. |
| 10 | Brand and previous learning | The work fits the brand and learns from earlier work. | The brand reference; what worked or failed before. |
| 11 | Sign-off and acceptance | The brief is agreed before work starts, and the receiver owns the outcome. | Issued by, approved by, accepted by the receiver, accepted at. |
| 12 | Change log | Changes after issue are visible and trigger a re-brief. | Each change, its date and reason, and whether drafts were rebuilt. |

| 13 | Perception Flow Model transition | The maker knows the one perception change this piece must cause, the tone it keeps, and the standard it will be judged by. | Under the transition contract: the transition row, before and after perception, personality tone, action standards, and the no-unbriefed-rework rule. Section 11 then also records the client and agency sign-offs with dates. |

Put extra background in an appendix, so the brief itself stays short.

## Perception Flow Model transition fields (brief contract 1.2)

Objective: a brief for one stimulus states the one perception change it must cause, from the perception before contact to the perception after it, keeps the tone tied to the Brand Holotype Model personality, fixes the go or no-go standard before anyone judges the work, and is signed by both the client and the agency, so a request that was never briefed cannot restart the work after the proposal (『ブランディングの文法』, figure 6-2 and its notes, pp. 289 to 293).

A brief enters this contract when its header says `Brief contract: transition 1.2`, or when it records any of the fields below. The template writes the header line, so every brief written from marketing-brief 1.2.1 onward is under this contract. Once a brief is under it, every field below is required, and `scripts/check_marketing_brief.py` fails each missing field with the code named here.

| Field | Where | Objective this field serves | Checker code when missing |
|---|---|---|---|
| Perception Flow Model transition | section 13 | The maker knows which one transition row the piece serves. | `TRANSITION_MISSING` |
| Before perception | section 13 | The audience's perception and behaviour before contact is the written starting point (pp. 290 to 291). | `BEFORE_PERCEPTION_MISSING` |
| After perception | section 13 | The perception and behaviour the stimulus must produce is written, so the work is judged by the change it causes (pp. 290 to 291). | `AFTER_PERCEPTION_MISSING` |
| Personality tone | section 13 | The tone comes from the Brand Holotype Model personality, written as a person, so expression stays consistent across touchpoints (pp. 291 to 293). | `PERSONALITY_TONE_MISSING` |
| Action standards | section 13 | The go or no-go standard is agreed before the work is judged, so the decision after presentation follows the brief (pp. 291, 293). | `ACTION_STANDARDS_MISSING` |
| Client sign-off and Agency sign-off, each with its date | section 11 | The brief takes effect only when both the client lead and the agency lead have signed it (p. 293). | `DUAL_SIGNOFF_MISSING`, `DUAL_SIGNOFF_UNDATED` |
| Unbriefed rework | section 13 | Requests not written in the brief are not added after the proposal; a real change goes through a revised brief that both leads sign again (p. 290). | `UNBRIEFED_REWORK_RULE_MISSING`, `UNBRIEFED_REWORK_RULE_WEAK` |

If Before perception and After perception say the same thing, the checker fails `PERCEPTION_NO_SHIFT`.
**When no outside agency is involved:** the two sign-offs stand for the side that asks for the work and the side that makes it. Put the role that owns the result on the client line and the role that makes the piece on the agency line, keep both labels so the checker can read them, and date both. If one person holds both roles, record that person on both lines and say so.

**Briefs written under marketing-brief 1.1.x:** they carry none of these fields and no contract line, so they stay under the 1.1 contract. They **pass** when they meet every 1.1 requirement, and fail only for a 1.1 problem. They are not put on HOLD for lacking the transition fields. Add the fields and the contract line when the brief is next reissued.

**Insight in a brief (section 5):** in a brief, the insight is the dominant motive that drives the audience's action. Marketers develop it; audiences rarely state it themselves. Do not paste a survey quote in its place (pp. 291, 292).

**Action standards and KPI types:** when the action standard uses a Perception Flow Model KPI, tag it as one of three types: the audience's perception or behaviour shift (the most important), the quality of the stimulus, or the volume, frequency or reach of the stimulus. Check that meeting the KPIs would mean meeting the objective, and that the KPIs can show which stage failed (pp. 284, 288).

Layer note: these fields are Layer 1 and brand-agnostic. The personality text, the client and agency names, and any house brief format come from the project's Brand Holotype Model and project overlay (Layer 2).

## Procedure

### Commissioning a creative stimulus

Use [the Ver.4.0 companion](assets/creative-brief-template.md) for each commissioned stimulus (音部大輔『ブランディングの文法』第6章, 図表6-2). Keep the chain brief and its existing contract. Carry the same project ID, model version, stimulus number, adjacent perceptions and observable actions into both records. Verify the numbers and meaning against the source flow. A single purpose for one piece does not mandate identical wording at different touchpoints. Express the personality as how a person would behave and speak in this situation. Brief the outcome and constraints while leaving room for the specialist to choose the execution.

Check the companion with `python3 skills/marketing-brief/scripts/check_creative_brief_v4.py FILE.md` from the repository root. Use `--require-approved` when checking for recorded acceptance. This checks structure only. Verify the actual approvals against their records. Keep the existing marketing brief checker and dispatch checks for the chain brief. Complete the draft with missing evidence or signatures recorded as pending. Neither the draft nor a structural pass gives permission to start commissioned work, send anything or promise payment.

1. Confirm the upstream strategy record exists and is current. If not, hold.
2. Write section 1 and section 2 first, so the brief starts from the problem and the strategy.
3. Write the three objectives in section 3, and check that each lower level serves the one above it.
4. Write sections 4 to 7: audience, insight, one message with proof, desired response.
5. Derive the success criteria from the communication objective and lock them before any drafting. Record the lock time.
6. Write sections 9 and 10.
7. Issue the brief. The receiver reads it, asks until it is clear, and accepts it. Record section 11.
8. Run the checker:

       python3 skills/marketing-brief/scripts/check_marketing_brief.py <brief.md> --first-draft-at "<YYYY-MM-DD HH:MM>" --require-cascade --strategy-lock <strategy-lock> --pfm-lock <pfm-lock>

   This is the MB-02 command (Router v6 Section 7.12). Exit 0 is required before the brief goes to dispatch.

9. If the brief changes after acceptance, add a change log entry, re-lock the criteria if the objective changed, and rebuild any draft made on the old brief.

## Judging the work against the brief

When the work comes back, judge it against section 3 (did it serve the objectives), section 7 (did the audience respond as intended) and section 8 (the locked criteria). A disagreement about taste goes back to the brief.

## Checks and tests

- Structural check: \`scripts/check_marketing_brief.py\`. Exit 0 PASS, exit 1 FAIL with each problem named (including `UPSTREAM_LOCK_MISMATCH`, `UPSTREAM_LOCK_UNVERSIONED`, `CASCADE_MISSING` and `CASCADE_WAIVER_UNDOCUMENTED`), exit 2 unreadable file, exit 3 `HOLD: Research Required` (`HOLD_RESEARCH_REQUIRED`) when audience evidence with source and date is missing. It checks that each decision is recorded; judgement of content stays with the reviewer.
- Tests: \`python3 -m unittest discover -s skills/marketing-brief/tests -v\`. Fixtures include a good brief that passes and a known-bad brief that must fail.
- Behaviour evals: [evals/evals.md](evals/evals.md).
- The dispatch gate (\`dispatch-quality-gate\`) runs this checker when a run manifest names \`marketing_brief.path\`.

## Backstop rules

These checks are backstops for the objective above. Each one protects a decision the brief must record.
- Backstop: one key message. Protects "the work has one job".
- Backstop: audience not "everyone". Protects "the work speaks to someone specific".
- Backstop: criteria lock time before the first draft. Protects "judged by a yardstick agreed before drafting".

## Changelog

See [references/HISTORY.md](references/HISTORY.md).
