---
name: market-creation-attribute-rank-shift
version: "1.0.1"
description: "Diagnose whether a mature category's definition of a 'good product' has stagnated (10-year cycle check), map Product Category, Benefit, and Cross-Category (Time, Stomach, Wallet) competitors, and design an Attribute Rank Conversion hypothesis. Use when trapped in a price war or copying the category leader. For Category Entry Points, see category-entry-points; for positioning map execution, see ries-trout-positioning."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Market Creation via Attribute Rank Conversion

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Layer: Layer 1 brand-agnostic domain capability. Category history, consumer evaluation data, and competitor lists enter through generic input slots.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective

Help marketers escape mature-category price wars by diagnosing static evaluation criteria and proposing a new definition of a "good product" through Attribute Rank Conversion, instead of chasing the category leader on the leader's own top attributes.

Source basis: Daisuke Otobe, 『ブランディングの文法』 (Sendenkaigi, 2026), Chapter 2-1, pp. 58-70 (including the 10-year market re-creation cycle on p. 70), and Chapter 3 column pp. 157-162 (cross-referenced to positioning skills).

## Required Evidence Inputs

| Input Slot | Required | What Counts as Sufficient Evidence |
| --- | --- | --- |
| Category History & Leader Attributes | Yes | Dated summary of how long the current top evaluation attributes ("good product" definition) have dominated the category, plus top 2-3 category leaders and what they win on. |
| Consumer Usage & Dissatisfaction Evidence | Yes | Observed usage behaviors, unspoken frictions, or workarounds (not merely survey rankings of existing features). |
| Candidate Competitor Set | Yes | Named rivals in the conventional shelf category plus plausible substitutes competing for the same benefit or finite consumer budget/time. |

### Failure Behaviour

If Category History or Consumer Usage Evidence is missing, stop and output `HOLD: Research Required` listing the missing facts. Never declare a category ripe for re-creation without dated attribute history. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Core Rules

1. **Treat Marketing as Market Creation, not a bag of tactics (pp. 58-60).**
   - Objective: direct marketing effort toward redefining the criteria by which consumers judge a "good product," rather than optimizing isolated ads or promotions.

2. **Diagnose Attribute Rank Conversion as the engine of rank change (pp. 60-65).**
   - Objective: prevent wasted investment trying to outscore the #1 brand on the #1 brand's own top five attributes (which merely reflect the current leader's strengths).
   - Identify an under-ranked or newly relevant attribute that can move into the top tier and change what counts as a "good product."
   - Backstop: if a plan only proposes beating the category leader on the leader's existing #1-#2 attributes without a resource advantage, flag `ME_TOO_LEADER_TRAP`.

3. **Reject the illusion that consumers already know the answer (pp. 62-64, 70).**
   - Objective: stop teams from expecting survey respondents to invent the next market definition.
   - Consumers can evaluate existing objects ("this feels outdated"), but marketers must synthesize a concrete proposal for the next "good product" definition and test consumer response to that proposal.

4. **Apply the 10-Year Market Re-creation Cycle diagnostic (p. 70).**
   - Objective: gauge structural readiness for market re-creation.
   - Empirically, a category's definition of a "good product" shifts roughly every 10 years.
   - Diagnostic: if the top evaluation attributes have remained unchanged for 10 or more years, flag `RIPE_FOR_RECREATION` and prioritize an Attribute Rank Conversion hypothesis; if a major shift occurred within the last 2-3 years, assess whether the new standard is still consolidating.
   - Category pace: list this category's own past shifts in what counted as a "good product" and the years between them, and set that interval beside the author's figure. Where they differ, base the status on the category's interval and state why. Use `TRANSITIONING` for any age between the two marks above, with the evidence for which way it is moving.

5. **Map competition across three concentric lenses, including Cross-Category Competition (pp. 65-69).**
   - Objective: capture the real Source of Business rather than looking only at adjacent shelf SKUs.
   - **Lens 1 - Product Category Market (pp. 65-66):** conventional shelf or industry category.
   - **Lens 2 - Benefit Market (pp. 65-66):** brands competing over the same consumer job or benefit.
   - **Lens 3 - Cross-Category Competition (pp. 66-69):** brands with different benefits competing for finite consumer resources:
     - **Time Competition:** competing for the same minutes or occasions.
     - **Stomach Competition:** competing for finite physical intake or capacity.
     - **Wallet Competition:** competing for discretionary spend (where all consumption ultimately converges).

6. **Cross-reference rather than duplicate downstream positioning and CEP skills (pp. 157-162).**
   - Objective: keep each skill single-purpose and avoid conflicting rules.
   - Hand off buying-situation cues to `category-entry-points` and dynamic axis-movement positioning maps to the positioning skills (`ries-trout-positioning`, `positioning-statement`).

## Procedure

1. **Validate inputs.** Issue `HOLD: Research Required` if category history or consumer usage evidence is absent.
2. **Run the 10-Year Cycle Diagnostic (p. 70):** record when the category's current "good product" definition became dominant and assign status (`RIPE_FOR_RECREATION`, `TRANSITIONING`, or `RECENTLY_SHIFTED`).
3. **Audit Current Attribute Ranking (pp. 60-65):** list the current top 3-5 attributes owned by the category leader and check whether the brand is caught in `ME_TOO_LEADER_TRAP`.
4. **Build the Three-Lens Competition Map (pp. 65-69):** map Product Category rivals, Benefit Market rivals, and Cross-Category rivals (Time, Stomach, Wallet) to locate the true Source of Business.
5. **Formulate Attribute Rank Conversion Hypothesis (pp. 60-64, 70):** propose the candidate attribute to elevate, the consumer evidence supporting why it matters now, and the new "good product" definition to propose to consumers.
6. **Define Handoff:** route the WHERE shift into `brand-syntax-model`, buying-moment cues into `category-entry-points`, and competitive map axes into positioning skills.

## Output Template

```markdown
# Market Creation & Attribute Rank Conversion Diagnosis
- **10-Year Cycle Check:** Current criteria age = [X years] | Status: RIPE_FOR_RECREATION | TRANSITIONING | RECENTLY_SHIFTED
- **Current Leader Attribute Ranking:** [Top 3-5 attributes + leader ownership; ME_TOO_LEADER_TRAP: YES/NO]
- **Three-Lens Competition Map:**
  - Product Category Market: [...]
  - Benefit Market (Source of Business): [...]
  - Cross-Category Competition:
    - Time: [...]
    - Stomach (if applicable): [...]
    - Wallet: [...]
- **Attribute Rank Conversion Hypothesis:**
  - Attribute to Elevate: [...]
  - Proposed New "Good Product" Definition: [...]
  - Consumer Friction / Usage Evidence (not raw survey wish-list): [...]
- **Downstream Handoff:** -> `brand-syntax-model` (WHERE), `category-entry-points`, positioning skills
```

## Worked Example (Generic)

- **Input:** Mid-tier commuter backpack maker ("Kaze Pack") stuck in a discount war. For 12 years, category leaders have competed on "maximum liter capacity" and "waterproof nylon." Observational research shows hybrid workers carry lighter laptops but struggle with quick transitions from crowded trains to cafe tables without spilling cables.
- **Diagnosis:** 10-year cycle status = `RIPE_FOR_RECREATION` (12 years static). Three-lens map: Product Category (luggage brands), Benefit Market (work totes, tech pouches), Cross-Category Wallet Competition (ergonomic desk accessories).
- **Hypothesis:** Elevate "5-second standing desk access in tight spaces" above "maximum liter capacity," proposing a new "good commuter bag" definition built around instant upright workstation transition.

## Cross-References

- [Page-cite verification](references/sources.md): records the printed pages checked for this skill.
- `brand-syntax-model`: consumes the WHERE (Market Creation) output directly.
- `category-entry-points`: maps specific buying and usage occasions without duplicating CEP methodology here.
- `ries-trout-positioning` / `positioning-statement`: executes dynamic positioning maps (moving axes rather than fighting on the leader's axes, pp. 157-162).
- `workflow-strategy`: calls this diagnosis when a mature category shows flat growth or price erosion.

## Layer 2 Overlay Note

A project overlay supplies only the brand's proprietary category history, syndicated share data, and customer interview transcripts through the input slots.
