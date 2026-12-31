---
name: perception-flow-three-stage-verification
version: "1.0.1"
description: "Run the three-stage verification loop for a Perception Flow Model: Pre-Launch (loyalist archetype and 4P stimulus quality tests), In-Flight ('1st Fish' early-signal reading and two-pillar Objective/Resource VUCA triage), and Post-Launch ('Mechanism vs Intervention' learning for the second repetition). Use across launch and post-launch review, or to choose between a customer journey map and a Perception Flow Model. For agency workflow step-8 post-report routing only, see workflow-iteration."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Perception Flow Three-Stage Verification

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Layer: Layer 1 brand-agnostic domain capability. Locked Perception Flow Model, KPIs, and campaign test/live data enter through generic input slots.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective

Turn campaign verification from a post-hoc blame-or-credit report into a three-stage organizational learning loop that catches weak stimuli before launch, adapts calmly to unexpected shocks in-flight, and extracts repeatable consumer causality for the next cycle.

Source basis: Daisuke Otobe, 『ブランディングの文法』 (Sendenkaigi, 2026), Chapter 7, pp. 307-321 (Pre-Launch verification pp. 308-311, In-Flight verification & "1st Fish" / VUCA two-pillar triage pp. 312-314, Post-Launch "Mechanism vs Intervention" learning pp. 315-321).

## Required Evidence Inputs

| Input Slot | Required | What Counts as Sufficient Evidence |
| --- | --- | --- |
| Locked Perception Flow Model & KPIs | Yes | Current locked Perception Flow Model with all 7 transitions, 3-type KPIs, and Learning Objective stated in the frame. |
| Stage Selection | Yes | Which stage is being executed: `PRE_LAUNCH`, `IN_FLIGHT`, or `POST_LAUNCH` (or full 3-stage verification plan before launch). |
| Stage-Specific Evidence | Yes | For Pre-Launch: loyalist/target concept & 4P stimulus test data. For In-Flight: early-buyer ("1st Fish") signals, live KPI readings, and any shock facts. For Post-Launch: full stage-by-stage KPI results and consumer-response data. |

### Failure Behaviour

If the Locked Perception Flow Model or the required Stage-Specific Evidence for an active evaluation is missing, stop and output `HOLD: Research Required` naming the missing records. Never declare a campaign "success" or "failure" from top-line sales alone without stage-level perception/behavior evidence. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

If the request is only to choose between a customer journey map and a Perception Flow Model, use the routing section below. This comparison needs the stakeholder objective and, if available, the existing map; it does not require a locked Perception Flow Model or campaign data.

## Core Rules

1. **Stage 1 - Pre-Launch Verification tests both Loyalist Archetype and 4P Stimulus Quality (pp. 308-311).**
   - Objective: catch broken logic or weak stimuli before spending full launch media and distribution budget.
   - Verify (a) whether the target perception flow holds against real loyalist/target consumer archetypes, and (b) whether each 4P perceptual stimulus (not only ads, but product, packaging, price cue, and retail/landing presentation) actually triggers its intended transition before release.
   - Output a clear Go / Fix-Stimulus / No-Go verdict tied to pre-agreed Action Standards.

2. **Stage 2 - In-Flight Verification uses "1st Fish" reading and Two-Pillar VUCA Triage (pp. 312-314).**
   - Objective: adjust stimuli early from real market signals without panicking or thrashing strategy.
   - **"1st Fish" Check (pp. 313-314):** like an angler reading the day's pattern from the first catch, inspect early adopters' and test-market reactions closely (who bought, what surprised them, which transition stalled) to tune stimuli before scaling spend.
   - **Two-Pillar VUCA Triage (pp. 312-314):** when an unexpected external shock or rival move hits, check the two pillars of Strategy first before touching tactics:
     1. **Did the Objective change?**
     2. **Did total available Resources change significantly?**
   - If neither pillar changed, keep Strategy locked and adjust 4P stimuli inside the Perception Flow Model; if either pillar shifted materially, escalate upstream to `strategic-syntax-model` before re-allocating.

3. **Stage 3 - Post-Launch Verification prepares for the 2nd repetition, not individual blame or credit (pp. 315-316).**
   - Objective: accumulate organizational capability so every subsequent cycle performs better than the last.
   - Backstop: reject any post-launch review that stops at "sales +X% = success" or "share -Y% = failure" without explaining *why* through consumer perception and behavior shifts (pp. 317-318).

4. **Separate "Mechanism" from "Intervention" in every Post-Launch learning record (pp. 316-321).**
   - Objective: produce portable knowledge that transfers across seasons, channels, and brands instead of one-off anecdotes.
   - **Mechanism (how the consumer/market works):** the underlying consumer perception-and-behavior causality (e.g., why households stock up before long holidays to avoid running out).
   - **Intervention (how the team acted to move it):** the specific 4P stimulus, media, timing, and execution craft used to trigger that mechanism.
   - Backstop: every post-launch learning item must explicitly separate `Mechanism` (reusable consumer causality) from `Intervention` (repeatable or improvable team lever) and state the exact change for Cycle 2.

## Procedure

### Evidence to collect for each phase

Apply 音部大輔『ブランディングの文法』第7章 to the marketing activity. Keep the same model revision, learning objective and transition identifiers across phases. Start with available records and prepare the complete plan. For a phase that has not happened, specify what to observe, who will check it, when, the decision threshold and the action it would change. Never turn a plan into a measured finding or require a reply to finish the draft.

- **Before.** Reconstruct the path of actual loyal users, from prior habit and the episode that started the search, through first interest, media encountered, purchase trigger, first impression and use, to satisfaction, attachment, what losing the brand would change and what they shared with whom. Compare the sequences across people. Look for a common perception change and the closest non-users by situation, motivation and desired benefit. Separate what people experienced from the stimuli the team must still design. Treat logs as observable behaviour and mark inferred motives. With no loyal users, specify the test and leave the hypothesis unverified. For a large commitment, pretest comprehension, change in intention, delayed recall and the relevant product, price and distribution experience. Before execution exists, test the proposed motive, benefit and price together.
- **During.** Identify the earliest responders and compare their expected and observed path against the same denominator and time window. Separate delivery, quality and response before changing volume or clarity. Specify a warning threshold, the person acting on it and what to change. Check whether a local signal holds for later responders. Revisit the strategy if the objective or total available resources changed materially.
- **After.** For each supported result, connect the stimulus actually delivered to the perception, observed action and outcome. Identify evidence for each link, plausible competing explanations and how to distinguish them. Do not infer causation from sequence alone. Compare delivery with the brief. Record the reusable mechanism separately from the team's intervention, then record what to keep, what to change, who will try it next and the next test. Feed lessons into procedures without assigning personal credit or blame.

A campaign result, a reader simulation and an independent inspection of the artifact answer different questions. None substitutes for either of the others.

1. **Validate inputs and select stage(s)** (`PRE_LAUNCH`, `IN_FLIGHT`, `POST_LAUNCH`, or `FULL_PLAN`). Return `HOLD: Research Required` if required evidence is missing.
2. **If Pre-Launch:** check loyalist archetype fit, score 4P stimulus quality per transition against Action Standards, and issue Go / Fix-Stimulus / No-Go report.
3. **If In-Flight:** inspect "1st Fish" early-buyer evidence to pinpoint the first stalling transition; if an unexpected event occurred, run the Two-Pillar VUCA Triage (Objective changed? Resources changed?) and output an In-Flight Triage Card.
4. **If Post-Launch:** trace actual results across all 7 transitions using the 3 KPI types (perception/behavior shift, stimulus quality, stimulus volume) to locate the exact causal break; separate every finding into **Mechanism** vs **Intervention** and write the Cycle 2 Playbook.
5. **Hand off:** route upstream strategy changes to `strategic-syntax-model`, stimulus patches to `perception-flow`, and agency step-8 routing decisions to `workflow-iteration`.

## Output Template

```markdown
# Perception Flow Three-Stage Verification Record
- **Stage:** PRE_LAUNCH | IN_FLIGHT | POST_LAUNCH | FULL_PLAN
- **Locked Perception Flow Model Version & Learning Objective:** [...]

## 1. Pre-Launch Go / No-Go Report (if applicable)
- Loyalist Archetype Fit: PASS | WARN | FAIL
- 4P Stimulus Quality by Transition (1-7): [Transition, Action Standard, Result, Fix]
- Verdict: GO | FIX_STIMULUS | NO_GO

## 2. In-Flight VUCA & "1st Fish" Triage Card (if applicable)
- "1st Fish" Early-Signal Read: [Who responded, what moved, first stalling transition]
- Two-Pillar VUCA Triage:
  - Pillar 1 (Objective changed?): YES | NO
  - Pillar 2 (Total Resources changed significantly?): YES | NO
- Action: TUNE_STIMULUS (stay inside Perception Flow Model) | ESCALATE_STRATEGY (-> `strategic-syntax-model`)

## 3. Post-Launch Mechanism vs Intervention Playbook (if applicable)
| Transition / Finding | Mechanism (Consumer Causality) | Intervention (Team 4P Lever) | Cycle 2 Reuse / Change |
| --- | --- | --- | --- |
- **Next-Cycle Handoff:** -> `perception-flow` / `workflow-iteration` / `strategic-syntax-model`
```

## Worked Example (Generic)

- **Input (Post-Launch):** Household dish-detergent brand ("Kira Dish") ran a year-end jumbo-refill campaign. Sales rose 14%, and Transition 3 (Interest -> Purchase) spiked in week 2, while Transition 6 (Usage -> Attachment) stayed flat.
- **Mechanism vs Intervention:**
  - *Mechanism:* Before multi-day holidays, households increase pantry stock to avoid the hassle of running out mid-holiday (reusable across Golden Week and summer holidays).
  - *Intervention:* In-store "holiday backup" shelf talkers triggered Transition 3 effectively, but the refill spout spilled during pouring, stalling Transition 6.
- **Cycle 2 Action:** Replicate the holiday-backup Mechanism for summer break; fix the Intervention by upgrading the refill pouch nozzle before Cycle 2.

## Routing: Customer Journey Map vs Perception Flow Model

Source: Daisuke Otobe, 『ブランディングの文法』 (Sendenkaigi, 2026), pp. 187-194.

Objective: choose the right mapping tool in under 30 seconds when stakeholders ask how a customer journey map differs from a Perception Flow Model.

- **Three Similarities (pp. 188-189):** both support consumer-centric management, provide a holistic end-to-end view, and align measurement with each touchpoint's role.
- **Three Differences (pp. 190-194):**
  1. **Behavior vs Perception:** Customer journey maps track observable behavior at brand touchpoints; Perception Flow Models center on the **perception shifts** that motivate and cause each behavior change.
  2. **Present Floorplan vs Future Blueprint:** Customer journey maps diagnose an existing building (current typical buying process); Perception Flow Models act as an architectural blueprint for a future perception flow to be built.
  3. **Existing-Market Efficiency vs Market Creation & Differentiation:** Customer journey maps optimize efficiency inside an existing category (so rivals' maps look nearly identical); Perception Flow Models design unique market creation and differentiation (every brand's flow is distinct).
- **Routing Rule:** Stay in `consumer-decision-journey` to diagnose drop-offs and improve touchpoint efficiency in an existing category. Route to `perception-flow` when you need to engineer new perception shifts, differentiate, or create a market.

## Cross-References

- [Page-cite verification](references/sources.md): records the printed pages checked for this skill.
- `consumer-decision-journey`: diagnoses drop-offs and improves touchpoint efficiency in an existing category.
- `perception-flow`: holds the locked transitions, stimuli, KPIs, and Learning Objective verified here.
- `workflow-iteration`: Step 8 agency workflow routing after campaign reporting (cross-linked to this skill's Mechanism vs Intervention rule).
- `competitive-perception-flow-wargame`: supplies Early-Warning KPIs monitored during Stage 2 (In-Flight).
- `strategic-syntax-model`: escalation target when Stage 2 VUCA Triage shows Objective or total Resources changed.

## Layer 2 Overlay Note

A project overlay supplies only the brand's locked Perception Flow Model, live analytics exports, and internal pre-test/post-test research files through the input slots.
