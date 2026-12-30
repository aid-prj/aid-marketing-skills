---
name: strategic-syntax-model
version: "1.0.1"
description: "Connect a business objective to brand meaning and 4P using the Strategic Syntax Model: reinterpret monetary targets into consumer units, mine resources across 4P, brand equity, and target consumers, and select the highest resource-advantage path. Use before campaign or annual planning when translating revenue goals into brand strategy. For campaign step-2 execution from an approved brief, see workflow-strategy."
---

# Strategic Syntax Model

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Layer: Layer 1 brand-agnostic domain capability. All brand specifics enter through generic input slots (Business Objective, Brand Context Pack, Resource Inventory, Market Evidence).

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective

Prevent teams from jumping directly from an annual sales or profit target to disconnected 4P tactics. This skill connects the six steps of strategy to the Brand Syntax Model so every 4P action traces back to a consumer-unit objective reinterpretation and a verifiable resource advantage.

Source basis: Daisuke Otobe, 『ブランディングの文法』 (Sendenkaigi, 2026), Chapter 3, pp. 126-156 (including the Strategic Syntax Model structure on p. 137 and the unified model relationship map on p. 155).

## Required Evidence Inputs

| Input Slot | Required | What Counts as Sufficient Evidence |
| --- | --- | --- |
| Business Objective | Yes | Dated higher-level business goal stated in SMAC terms (Specific, Measurable, Achievable, Consistent; pp. 129-130) with explicit gap between current and desired state. |
| Brand Context Pack | Yes (for existing brands) | Current locked Brand Holotype Model (or explicit statement that this is a new brand launch). |
| Resource Inventory | Yes | Factual list of internal and external tangible and intangible assets across 4P capabilities, existing brand equity, and target consumer base (pp. 131-132, 143-145). |
| Market and Competitor Reality | Yes | Dated baseline figures for current target headcount, purchase/usage frequency, and price/willingness-to-pay proxies, plus named competitors. |

### Failure Behaviour

If any required evidence input is missing, undated, or contradicts the locked Brand Holotype Model, stop and output `HOLD: Research Required` naming the exact missing evidence slots and the specific questions needed to proceed. Never fabricate headcount, frequency, or resource claims.

## Core Rules

1. **State strategy as a resource-utilization guideline, not a wish list (p. 128).**
   - Objective: keep strategy focused on closing the gap between desired state and current state under finite resources, rather than reacting passively to past numbers or rivals.
   - Backstop: reject any strategy draft that omits either the current-to-desired gap or the finite resource constraint.

2. **Translate monetary objectives into consumer units before touching 4P (pp. 139-140).**
   - Objective: make business goals actionable through brand meaning and consumer behavior instead of financial abstractions.
   - Reinterpret the monetary target into three consumer levers: Benefit Attractiveness (in monetary willingness-to-pay), Target Consumer Headcount, and Purchase or Usage Frequency.
   - Backstop: block any plan that jumps straight from a monetary objective to ad, price, or product tactics without showing the consumer-unit reinterpretation (the Objective-to-4P jump anti-pattern, pp. 150-151).

3. **Mine resources across three buckets, including the brand-equity feedback loop (pp. 143-145).**
   - Objective: uncover overlooked advantages instead of defaulting to media budget alone.
   - Audit (a) 4P capabilities (R&D, sourcing, distribution, creative/media), (b) existing Brand Meaning and Equity (which compound upward as a strategic resource for future cycles, pp. 144-145), and (c) Target Consumers (loyal users and their networks).

4. **Establish verifiable Resource Advantage and check scale dynamics (pp. 132-133, 146-149).**
   - Objective: choose the reinterpretation where your resources win most efficiently.
   - Evaluate whether the competitive arena follows localized one-on-one competition (Lanchester First Law, where focused concentration wins) or broad mass reach (Lanchester Second Law, where force scales with the square of resources, pp. 148-149).
   - Backstop: if a smaller challenger selects a broad mass-reach arena without a concentrated resource advantage, flag `FAIL: RESOURCE_DISADVANTAGE` and require reinterpretation.

5. **Respect non-waterfall entry modes (pp. 141-143, 151-153).**
   - Objective: protect long-term brand DNA while allowing genuine product breakthroughs to surface.
   - **New Brand or Strategy Cascade Mode:** run top-down from Objective to Brand Syntax Model to 4P.
   - **Annual Plan Mode (existing brand):** do not rewrite Brand Holotype Model DNA to chase a short-term annual target; if the target exceeds what current DNA can support, escalate for a portfolio or new-brand decision (p. 142).
   - **Upward Discovery Mode:** when a breakthrough 4P or product innovation appears, climb upward through the syntax to verify what new Benefit, Target, and Strategy it enables before scaling (pp. 142-143, 151).

6. **Write the strategy in shareable prose and plan organizational deployment (pp. 133-134).**
   - Objective: ensure cross-functional teams understand and execute the same guideline, because reading a slide does not equal understanding or execution.
   - Cross-reference `coup-marketing-document-set` for the one-page strategy prose memo.

## Procedure

1. **Validate inputs and select mode** (New Brand, Annual Plan, or Upward Discovery). Issue `HOLD: Research Required` if required evidence is missing.
2. **Step 1 - Confirm SMAC Objective (pp. 129-130):** verify Specific, Measurable, Achievable, and Consistent criteria against higher-level corporate goals.
3. **Step 2 - Reinterpret Objective into Consumer Units (pp. 130-131, 139-140):** generate at least two alternative consumer-unit paths (Benefit Attractiveness x Target Headcount x Frequency) plus any Market Creation shift (WHERE) that raises relative value.
   - Ask: "The project succeeded and the goal was met. What happened?" Describe the future success as already done, then restate the goal in people, times of use or price. Each restatement is a candidate strategy; set out several (the book suggests three to five) so they can be compared (Chapter 3).
4. **Step 3 - Search Three Resource Buckets (pp. 131-132, 143-145):** map internal and external assets across 4P, Brand Equity, and Target Consumers, noting overlooked assets that can be reframed.
   - Count time, experience, technology, past work, channel relations, loyal users and even a competitor's activity as possible resources; a resource often does not look like one (Chapter 3).
5. **Step 4 - Select Resource-Advantage Path (pp. 132-133, 146-149):** compare candidate reinterpretations against competitors using resource concentration and Lanchester First/Second Law dynamics. Pick one path and state why alternatives were rejected.
   - Before picking, multiply out each path and compare the result with the gap in the objective, showing the sum and the period. A path that does not close the gap is not the answer yet: change a lever within what the evidence supports, combine paths, or report the shortfall. The worked example below shows the form of the record only; do not reuse its levers or conclusion.
   - If no candidate has a resource advantage, do not force one: go back to the reinterpretations, look for resources not yet seen, or build them (Chapter 3).
6. **Step 5 - Draft Strategy Prose (pp. 133-134):** write a concise one-paragraph strategy statement connecting Objective, Consumer-Unit Reinterpretation, and Resource Advantage.
   - A drafting shape from the book: "By [when], to achieve [higher purpose], to make [reinterpreted purpose] happen, concentrate on [the resource that gives the advantage]." It is a tool for drafting, not a substitute for thinking: if the sentence reads wrong, go back to the reinterpretation or the resources.
7. **Step 6 - Define Deployment and 4P Handoff (pp. 134, 149-150, 155):** state how the strategy hands off to `brand-syntax-model`, `brand-holotype` (Concept and Target), and `perception-flow` (4P Embodiment), and name the cross-functional alignment checks.
   - Deployment means people make the strategy their own: give each a role, tie their measures to evaluation, and involve them in making it. Sending or announcing it is not deployment (Chapter 3).

## Output Template

```markdown
# Strategic Syntax Model Record
- **Mode:** New Brand | Annual Plan | Upward Discovery
- **SMAC Objective:** [Specific, Measurable, Achievable, Consistent statement + gap]
- **Consumer-Unit Reinterpretation Table:**
  | Option | Benefit Attractiveness (WTP) | Target Headcount | Frequency | Market Creation (WHERE) | Verdict |
  | --- | --- | --- | --- | --- | --- |
- **Three-Bucket Resource Audit:**
  - 4P Capabilities: [...]
  - Brand Meaning / Equity Feedback Assets: [...]
  - Target Consumer Assets: [...]
- **Resource Advantage & Scale Check:** [Chosen path, Lanchester 1st/2nd Law rationale, rejected paths]
- **Strategy Prose (Step 5):** [One concise paragraph]
- **Organizational Deployment & Downstream Handoff (Step 6):**
  - Concept & Target handoff -> `brand-syntax-model` / `brand-holotype`
  - 4P Embodiment handoff -> `perception-flow`
  - Objective-to-4P Jump Guard: PASS | FAIL
```

## Worked Example (Generic)

- **Input:** Regional specialty coffee roaster ("Harbor Roast") aims to add JPY 120M in annual recurring revenue within 12 months (SMAC). Existing direct-to-consumer subscribers = 1,800; monthly spend = JPY 3,200. Assets: 24-hour roast-to-ship fulfillment, 42% repeat rate among remote workers, zero mass-TV budget.
- **Reinterpretation:** Option A (broad mass awareness to add 4,000 casual buyers) fails the Lanchester Second Law check against national chains. Option B (increase monthly frequency from 1.0 to 1.4 packs via weekday morning ritual bundles + add 1,100 remote-worker subscribers via employer-perk referrals, keeping Benefit Attractiveness at JPY 3,400) wins on localized resource advantage (Lanchester First Law) using fresh-roast speed and loyal subscriber networks.
- **Handoff:** Locks strategy prose and passes Concept/Target to `brand-syntax-model` and 4P orchestration to `perception-flow`.

## Cross-References

- [Page-cite verification](references/sources.md): records the printed pages checked for this skill.
- `brand-syntax-model`: lower block of the unified model map (Concept, Embodiment, Target; p. 155).
- `brand-holotype`: specifies the Concept and Target blocks.
- `perception-flow`: orchestrates the 4P Embodiment block.
- `workflow-strategy`: campaign-level Step 2 strategy execution from an approved brief.
- `coup-marketing-document-set`: one-page strategy memo format.
- `foundation-order-gate`: enforces mode-appropriate sequencing across strategy and brand layers.

## Layer 2 Overlay Note

A project overlay may supply only the brand's locked corporate SMAC targets, approved Brand Context Pack, and confidential resource inventory through the input slots above.
