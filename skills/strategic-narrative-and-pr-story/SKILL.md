---
name: strategic-narrative-and-pr-story
version: "1.0.4"
description: "Builds one master strategic narrative and PR story above individual campaigns, decks, press releases, and posts. Use when a brand needs one coherent story across PR, executive communications, sales, and content. Covers the world shift, the structural enemy, the promised land, proof points, and how each channel tells the story."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Strategic Narrative and PR Story Architecture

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

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Strategic Narrative and PR Story Architecture** (`strategic-narrative-and-pr-story`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Build a master strategic narrative and PR story architecture sitting above individual campaigns, decks, press releases, and social posts so a Japanese corporate brand or...):

1. **Verified organizational history and lived proof points**: Internal leadership/employee interviews, operational records, and customer outcomes showing what the organization demonstrably delivers (dated within 6 months).
2. **Customer and stakeholder perception gap evidence**: External customer feedback, media/review sentiment, or employee survey data showing how the brand is actually perceived versus intended (dated within 12 months).
3. **Category narrative and cultural context audit**: Dated scan of rival brand claims, industry clichés, and relevant market/cultural shifts (dated within 6 months).
4. **Commercial and governance alignment constraints**: Confirmed business objectives, executive sponsors, and non-negotiable brand or regulatory boundaries (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (internal proof-point and employee-narrative interviews, customer perception-gap review, and competitor claim audit). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Strategic anchor and narrative mandate (上位戦略との接続・ナラティブの射程):
- Record the locked inbound anchors: Chain C1 strategy lock (strategic positioning and value quadrant from `ficc-strategy-quadrant`, and Stage 0 Root-Problem diagnosis), Chain C2 Stage 5 Brand Holotype Model core (`brand-holotype`, after `brand-holotype-check`), and verified organizational facts from `corporate-marketing-intake`.
- Entry point: run this skill after Chain C2 Stage 5 Brand definition. For an executive or movement narrative only, it may run after the Chain C1 strategy lock; in that case record the Brand Holotype Model as "not supplied" until Chain C2 Stage 5 locks it, and do not invent brand definition content.
- Optional upstream consistency anchor: where a `strategy-as-a-story` strategy story exists for the named business, record its concept and causal links here; the narrative must not contradict them.
- Define the narrative scope (corporate brand, flagship product line, or category movement), primary audiences (trade/business media, internal executives and teams, buyers and customers), and planning horizon.
- State the single overarching question this master narrative must answer consistently across PR, executive communications, sales, and content.
- Guard: if the Chain C1 strategy lock is unverified, contradictory, or missing, stop and fire escalation **E5** to Chain C1 before drafting downstream fields. If the Brand Holotype Model is required and not yet locked at Chain C2 Stage 5, hold until it is locked.

Field 2. World Shift: Old Game vs. New Game (世界の変化・旧ゲームと新ゲーム):
- Grounded in Andy Raskin's Strategic Narrative and Japanese corporate PR 社会課題・時流接続 (why media, executives, and buyers care right now).
- State the undeniable external shift first (structural, regulatory, demographic, economic, or buyer-behavior change backed strictly by [SUPPLIED] facts with source and date). Never open with "our company" or "our product".
- Contrast **Old Game** (the rules, playbooks, and assumptions that used to work) against **New Game** (the new operating rules now emerging and what separates winners from laggards).
- Explain the **Now Factor (時流接続)**: why ignoring this shift is no longer neutral for Japanese corporate buyers, executives, or society today.

Field 3. Structural Enemy / Broken Status Quo (構造的な敵・機能不全の前提):
- Name the exact broken system, outdated industry incentive, structural bottleneck, or obsolete assumption that traps customers and slows progress.
- Show how this structural enemy creates concrete friction or waste in the buyer's and society's daily reality (grounded in [SUPPLIED] observations).
- **Hard Dignity Guardrail**: NEVER attack individuals, named competitors, or customers personally. Frame the enemy strictly as a broken structure, incentive mismatch, or old assumption so journalists, executives, and buyers can align against the problem without legal or reputational risk.

Field 4. Promised Land (約束の地・検証可能な未来像):
- Define the concrete, verifiable future state for the customer and society once the New Game is adopted.
- State observable success indicators (what changes in workflow, customer experience, decision quality, or social outcome that an outside observer can actually verify).
- **Hype Separation Box**: explicitly list vague superlatives, guaranteed outcomes, or unsubstantiated transformation claims that are excluded from external messaging.

Field 5. Obstacles and Verifiable Proof Points (障壁と検証済み根拠・反誇大広告ガードレール):
- List the 3 to 5 real obstacles preventing customers or the industry from reaching the Promised Land on their own.
- For each obstacle, document:
  1. **Obstacle**: specific structural or operational barrier.
  2. **Operating Mechanism**: how the brand, product, or movement concretely resolves or reduces it.
  3. **Verifiable Proof Point**: real [SUPPLIED] evidence (measured outcome, operational record, third-party citation, or dated milestone with source).
  4. **Verification Status**: `VERIFIED [SUPPLIED]` or `HOLD - UNVERIFIED CLAIM`.
- **Anti-Hype Guardrail**: every external claim must map to a `VERIFIED [SUPPLIED]` proof point. Any claim marked `HOLD - UNVERIFIED CLAIM` is held out of press releases, executive decks, and social copy until verified through `fact-checking-ja`.

Field 6. Narrative-to-Channel Translation Matrix - Part A: PR and Media Angle (広報・メディア切り口):
- Translate the master narrative into Japanese trade and business press angles using the four press-worthiness lenses:
  1. **社会性 (Social Relevance)**: how the story connects to a broader Japanese social, industry, or regulatory challenge (社会課題・時流接続).
  2. **新規性 (Novelty)**: what is genuinely new, counter-intuitive, or structurally distinct (verified only, never exaggerated).
  3. **当事者性 (Human and Practitioner Stakes)**: who experiences the problem firsthand and whose real voice or field record anchors credibility.
  4. **ニュースフック (News Hook and Timing)**: the concrete dated trigger, milestone, research release, or seasonal/industry window that makes coverage timely now.
- Produce 2 to 3 concrete PR Angle Cards, each specifying: Target Media Tier (trade press, business press, specialist/industry outlet), Headline Hook, Required Verified Proof Asset, Spokesperson/Practitioner Voice, and Red-Line Phrasing to Avoid.

Field 7. Narrative-to-Channel Translation Matrix - Part B: Executive and Internal Alignment Narrative (経営・社内整合ナラティブ):
- Translate the master narrative into internal management language (strategic coherence, revenue/margin resilience, risk reduction, and cross-functional focus).
- Define exact handoff triggers into:
  - `one-page-memo`: whenever a narrative initiative, PR program, or brand investment needs a specific executive decision, budget approval, or internal ringi lock.
  - `corporate-managing-up-and-alignment`: for ongoing upward alignment cadence, early-involvement rules, and defending brand/PR budgets in management reviews.
- List the 3 internal alignment talking points every team (marketing, sales, product, PR) must repeat consistently so external PR never contradicts internal operations.

Field 8. Narrative-to-Channel Translation Matrix - Part C: Customer and Brand Story Handoffs (顧客・ブランドストーリー展開):
- Translate the master narrative into buyer-facing story briefs with clean downstream handoffs:
  - `storybrand-sb7`: hand one customer, one want, and one offer per brief; Field 3 Structural Enemy as the single villain candidate; Field 5 obstacles as external problem candidates; internal and philosophical problem levels only from supplied customer evidence; Field 5 verified proof points as guide authority.
  - `story-spine`: hand the verified facts for one named founder or customer story (protagonist and setting, everyday state, one inciting change, caused consequences, resolution, new state) as story material; `story-spine` writes its own eight lines and checks causation; finished keynote, film, or long-form text is written downstream in C5 or C6 from that spine. Do not pass the master narrative frame or a pre-built beat list.
  - `strategy-as-a-story`: optional upstream consistency check. Where a strategy story exists, Field 1 records its concept and causal links as anchors; the narrative must not contradict them. Do not send the master narrative to `strategy-as-a-story` for communication drafting.

Field 9. Narrative-to-Channel Translation Matrix - Part D: Build-in-Public / Editorial Beat Map and Master Summary (検証済みマイルストーン編集ビートマップ):
- Build a recurring **Editorial Beat Map** turning real, verified milestones (operational decisions, research findings, customer field lessons, governance updates, or lessons learned from resolved setbacks) into non-promotional narrative beats.
- For each beat record: Narrative Pillar Connected (World Shift / Structural Enemy / Promised Land / Proof Point), Verified Milestone or Evidence Source, Non-Promotional Reader Takeaway, Trigger/Cadence, and Pre-Release QA Route (`stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`, applying the `ai-output-quality-and-voice-control` team standard where a C12 standard is approved).
- **Standalone One-Page Master Narrative Summary (社内・広報共通1ページ基準文)**: provide a clean, copy-ready Japanese summary block (World Shift, Structural Enemy, Promised Land, Verified Proof Spine, and Channel Alignment Rules) with zero internal tags or builder notes, ready to circulate as the single source of truth for all downstream writers and spokespeople.

Field 10. Chain wiring, handoff contracts, and readiness verdict (チェーン接続・引き継ぎ契約・判定):
- **Inbound (Chain C1 strategy lock plus Chain C2 Stage 5 Brand Holotype Model)**:
  - Placement: this skill runs after Chain C2 Stage 5 Brand definition (`brand-holotype` and `brand-holotype-check`). Optionally, for an executive or movement narrative, it may run after the Chain C1 strategy lock, before Chain C2 Stage 5.
  - Receives the Chain C1 strategy lock (strategic positioning from `ficc-strategy-quadrant` and Stage 0 Root-Problem diagnosis), the Chain C2 Stage 5 Brand Holotype Model (`brand-holotype`), and verified organizational facts from `corporate-marketing-intake`.
  - Guard: if the Chain C1 strategy lock is unverified or contradictory, fire escalation **E5** to Chain C1 and issue `HOLD`. If a required Brand Holotype Model is not yet locked, hold until Chain C2 Stage 5 completes.
- **Outbound (C5 and C6 content and PR execution, and downstream skills)**:
  - **Chain C2 (Brand Positioning, Architecture and Differentiation Rebuild)**: supplies the Stage 5 Brand Holotype Model inbound; it has no content or PR execution stage. Where leadership sign-off is pending, the narrative returns to Chain C2 Stage 8 (Decision and commitment) for that decision.
  - **C5 and C6 content and PR execution**: hands the locked Master Narrative Summary, PR Angle Cards, and Editorial Beat Map to the C5 brief stage and the C6 voice and calendar stages.
  - **Executive Alignment & Approval**: hands specific budget/program asks to `one-page-memo` (and `boss-agreement-kit` / `rapid-daci-decision-roles` for formal approval) and ongoing upward reporting to `corporate-managing-up-and-alignment`.
  - **Customer & Brand Story Execution**: hands buyer story briefs to `storybrand-sb7` and verified facts for one named story to `story-spine`. `strategy-as-a-story` is an upstream consistency anchor recorded in Field 1, not a downstream receiver.
  - **Japanese Writing, Fact-Checking & Voice QA**: routes every external draft through `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` (verifying every claim against Field 5 proof points) -> `publishing-qa`. `ai-output-quality-and-voice-control` is the team standard-setter whose approved standard this route applies; it is not a per-draft pass.
- **Crisis Interruption Guard**: if an active incident or reputation crisis occurs while narrative or PR work is in flight, fire escalation **E2** to Chain C10, logging `paused_chain` and `paused_stage`.
- **Readiness verdict** (select exactly one):
  - `READY FOR C5 AND C6 CHANNEL EXECUTION`: all narrative spine elements and all four channel translations are grounded in verified [SUPPLIED] facts with zero unverified hype claims, and leadership sign-off for external PR rollout is recorded.
  - `READY FOR EXECUTIVE ALIGNMENT`: master narrative is locked and ready to pass to `one-page-memo` and `corporate-managing-up-and-alignment` for leadership sign-off prior to external PR rollout.
  - `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`: list exact missing proof points or unverified strategy anchors to resolve before release.
  - **Precedence rule**: if leadership sign-off for external PR rollout is not recorded, issue `READY FOR EXECUTIVE ALIGNMENT` even when all pillars and channel translations are verified; issue `READY FOR C5 AND C6 CHANNEL EXECUTION` only after that sign-off is recorded. Any open `HOLD - UNVERIFIED CLAIM` or missing anchor takes precedence over both READY verdicts.
  - **HOLD return and resume**: `HOLD` returns the missing-anchor list to `corporate-marketing-intake`; the narrative resumes when intake Field 6 is `READY FOR ROUTING` or `READY WITH PROVISIONAL GAPS` and the Chain C1 strategy lock (and the Chain C2 Stage 5 Brand Holotype Model where required) is locked. If intake Field 6 is `TOO THIN TO ROUTE`, the narrative stays on `HOLD`.

Credit: Andy Raskin (2016-2018), Strategic Narrative architecture; Japanese Corporate Public Relations practice (社会課題・時流接続); the library Corporate Production Layer v1.0.0 (2026-12-28).
END OUTPUT SPEC
In Field 6, choose the outlets and people to approach from where this brand's audiences actually learn about and judge its category, in the markets it serves, and name the tier by that role; the tiers listed do not cover every kind of brand. Keep the four press lenses, and test each against what those outlets have recently run. In Fields 2, 4 and 7, name the buyers, users and internal readers this organisation really has, including where buyer and user differ or one person fills several roles.

## Procedure
1. Read verified inputs from `corporate-marketing-intake`, the Chain C1 strategy lock (`ficc-strategy-quadrant` and Stage 0 Root-Problem), and the Chain C2 Stage 5 Brand Holotype Model (`brand-holotype`); for an executive or movement narrative, entry after the Chain C1 strategy lock is allowed. If the strategy lock is unverified, fire **E5** to Chain C1 and hold.
2. Complete Field 1 (Strategic Anchor and Narrative Mandate) defining scope, audiences, and overarching question.
3. Construct Field 2 (World Shift: Old Game vs. New Game) opening with the undeniable external shift and Japanese 社会課題・時流接続 strictly from [SUPPLIED] facts.
4. Define Field 3 (Structural Enemy / Broken Status Quo), enforcing the Hard Dignity Guardrail (zero personal or competitor attacks).
5. Define Field 4 (Promised Land) with observable future-state criteria and an explicit Hype Separation Box.
6. Build Field 5 (Obstacles and Verifiable Proof Points) mapping every claim to [SUPPLIED] proof or marking `HOLD - UNVERIFIED CLAIM`.
7. Complete Fields 6, 7, 8, and 9 (Narrative-to-Channel Translation Matrix: PR 4-lens angle cards, Executive alignment handoffs, Customer story handoffs, and Build-in-Public Editorial Beat Map plus standalone Master Narrative Summary).
8. Complete Field 10 (inbound and outbound chain wiring, downstream skill handoffs, E2 crisis guard, readiness verdict, precedence rule, and HOLD return and resume rule).
9. Run every F9 quality gate and confirm zero leakage per F11.
10. Package the final output in the three-part F7 format.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Stop-and-ask and escalation gates; F5 Exclusions; F6 Corporate Production Layer additions (v1.0.0); F7 Output packaging; F8 Plain explanation layer (chartered); F9 Quality gates and Delivered-Sheet Gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
