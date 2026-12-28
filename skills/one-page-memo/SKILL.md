---
name: one-page-memo
version: "1.0.9"
description: "Build a one-page persuasion memo around the 2016 FICC eight-part persuasion architecture (recipient understanding, curiosity-calibrated title, proposal purpose, three-beat problem framing, action-before-result one-phrase solution, neutralizing concerns into the tolerable range, making refusal irrational, and securing concrete agreement on the spot) before any slide work. Wired into Chain C1 strategy approval, Chain C9 agency/budget ringi gates, the Chain C11 budget defense gate, C1 Stage 0S solo-marketer capacity triage, and sales-marketing alignment sign-off. Strictly model-agnostic and tool-agnostic."
---

# One-Page Memo (FICC Persuasion Architecture)

## F1 Header block
Skill: One-Page Memo (FICC Persuasion Architecture) | Canonical slug: one-page-memo | Author credit: FICC (2016), in the exact credit line at F3 | Skill version: v1.0.9 (2026-12-29, Required Evidence Inputs and research-readiness gate added; retains v1.0.8, integration of v1.0.7 Round 2 UX 90%-bar patch: single copy-ready 1-screen memo with Option A/B trade-off and on-demand 10-field working record; v1.0.7 cross-link to executive-memo-critical-review-ja approver QA gate; wired slide-quality-review-simulator-ja pre-delivery gate) | Scope: Corporate decision-maker persuasion and internal approval memo (ringi, budget approval, strategy lock, pilot go-ahead, and agency/vendor proposal alignment) for Japanese in-house marketing teams (B2B, B2C, SaaS, and brand organizations).
Scope statement: this skill produces only the ten-field One-Page Memo Record specified at F3 (recipient understanding profile, curiosity-calibrated title, proposal purpose distinct from downstream campaign goals, three-beat problem framing, action-before-result one-phrase solution, concern neutralization inside the tolerable range, making refusal irrational, concrete on-the-spot agreement mechanism, standalone one-page text memo with the Text-First Slide Gate, and Chain C1 / Chain C9 / Chain C11 / Stage 0S / sales-marketing alignment handoff contract with readiness verdict). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or vendors, and works inside whatever tool or model the corporate marketer already uses. It replaces generic five-section memo templates with the 2016 FICC persuasion sequence. It does not perform upstream root-problem diagnosis (Chain C1), audit external vendor claims or quotes (Chain C9 `quote-and-proposal-audit`), replace the named decider, or generate slide decks before the one-page text memo is locked. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Primary source: [SOURCE] FICC (2016), "説得する力 : ワンページメモライティング", https://www.ficc.jp/blog/one-page-memo-writing/ (published 2016-03-04). Grounded directly in the five attitude-shift stages, the eight-part persuasion sequence, and the text-first pre-slide rule.
- Corporate Production Layer: [AID] Chain C1 (strategy approval gate) and Chain C9 (agency/budget proposal and internal ringi gate) handoff contracts, coordination with `rapid-daci-decision-roles` and `boss-agreement-kit`, anti-fabrication rules, and the Delivered-Sheet Gate (2026-12-28).
- Tool and model neutrality rule: every writing, structuring, and verification rule applies to the persuasion logic and supplied business facts, never to a named AI model or vendor.
- Evidence labels: [SUPPLIED] verified internal facts, approved strategy records, audited vendor numbers, or prior recipient statements/briefs from `corporate-marketing-intake` or upstream chain outputs with source and date; [SOURCE] FICC (2016) persuasion sequence and rules; [AID] corporate chain wiring and quality gates.
- Absent evidence is written "not supplied" (in Japanese working-record text: 材料なし), never invented. Inside the Field 9 memo, a missing figure is omitted or written as a plain business phrase agreed with the requester; 材料なし and other evidence status labels stay in the Field 1 to 8 working record and the HOLD list. Never fabricate WOW Facts, cost-of-inaction projections, ROI simulations, precedents, or prior quotes from the decision-maker.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **One-Page Memo (FICC Persuasion Architecture)** (`one-page-memo`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: framing the recommendation a one-page memo argues for, including the decision asked and the figures behind the ask, C16 Stage 1 memo build or lock):

1. **The decision asked and the approver role**: what the recipient is asked to approve, and the approver's role and decision rights, from the C16 Stage 0 entry facts or the requester brief (latest version for this submission).
2. **Figures behind the ask `[SUPPLIED]`**: every WOW Fact, cost-of-inaction figure, ROI figure, precedent, or prior recipient statement the memo relies on, each with its source and date (dated within 60 days).
3. **Upstream decision record the memo argues for**: the locked StrategyDecisionRecord, approved strategy record, or owning-chain exit that the recommendation rests on (current cycle).
4. **Recipient context**: the recipient's known concerns, constraints, or prior statements relevant to the ask, from `corporate-marketing-intake` or upstream chain outputs (latest version for this submission).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (decision and approver confirmation, dated source check for each figure behind the ask, upstream decision-record lookup, and recipient-context intake). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Existing HOLD contract preserved:** this gate runs before the memo is locked. When it returns `HOLD: Research Required` because figures behind the ask are missing or stale, the existing Field 9 Provisional 1-Page Preview and Field 10 `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` rules still apply unchanged for internal discussion; formal ringi sign-off and slide production stay held until the gate returns GO.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Recipient understanding profile (提案相手の理解: no universal template):
- Identify the exact decision-maker (role/title, decision scope, and named roles from `rapid-daci-decision-roles` when available, treated strictly as upstream input).
- Role mapping: the recipient is the single RAPID Decide or DACI Approver. The Recommender (RAPID) or Driver (DACI) is the proposer. RAPID Agree holders are listed as concurrence parties; their grounds feed the Field 6 concerns.
- Intake pointers: Field 1 recipient draws on `corporate-marketing-intake` Field 4 named decision owners and approvers; Fields 4, 6, and 7 draw on intake Field 2 baseline figures.
- Record both sides of the decision-maker's acceptance criteria from [SUPPLIED] facts (marking missing items "not supplied"):
  1. **Logical criteria**: KPIs, financial thresholds, ROI expectations, governance or risk rules, and objective proof standards.
  2. **Emotional and sensory priorities**: what builds trust or triggers friction, preferred tone and directness, domain/terminology literacy level, and personal or departmental priorities.
- State the calibration rules for this specific recipient: tone, terminology translation level, proof points to emphasize, and which of the recipient's logical or sensory acceptance criteria recorded in Field 1 carries the greatest weight. Never apply a one-size-fits-all template.

Field 2. Curiosity-calibrated title (提案のタイトル):
- Write one concise title that embeds the recipient's core priority, sets clear expectation for the topic, and intentionally leaves a measured information gap to spark curiosity before the meeting begins.
- Do not dump the full solution, budget, or conclusion into the title.

Field 3. Purpose of the proposal itself (提案の目的):
- Define the exact decision requested from the recipient right now (for example: project budget approval, pilot go-ahead, strategy scope lock, or agency mandate sign-off).
- Keep this strictly distinct from the downstream campaign, marketing, or sales goal (for example, "プロジェクト予算の承認" rather than "売り上げ目標の達成").
- State the resulting **content filter**: what evidence MUST be included to enable this specific decision (for example, ROI simulation and cost ceiling for budget approval) and what material MUST be excluded as noise (for example, promotional visuals at a budget-approval gate).
- **Reframe callout (1 line, opening):** whenever this skill reframes the requester's original ask, so that the decision requested in Field 3 differs from the deliverable the requester asked for (for example, the requester asked for a budget-increase explanation and the memo instead asks for approval of a checking approach), open the response with one plain-Japanese line that names what was reframed and why, before any other content. Example: 「ご依頼は増額の説明文でしたが、部長が納得できるよう、今回は進め方の了承をお願いする形にしています。」 Record the same line at the top of Field 3, and place it as the first line of the default delivered summary in F7. If the ask is not reframed, do not add this line.

Field 4. Three-beat problem framing (問題の提起):
Frame the problem in three exact sequential beats so the recipient recognizes the proposal as the solution to their own problem:
- **(a) WOW Fact (驚きの事実)**: one objective fact combining **novelty** (情報の新規性) and **awareness-triggering context** (気付きを与える文脈) from [SUPPLIED] evidence so the recipient notices the problem themselves. A bare statistic without comparative or causal context fails this gate.
- **(b) Cost of Inaction (放置した場合の客観的結果)**: objective, verifiable consequences if nothing changes, demonstrating why the recipient's own stated goal becomes unattainable or severely compromised under the status quo.
- **(c) External Opportunity Window (外的要因による再現不可能な機会)**: an irreproducible external shift (technology change, market shift, competitor move, or regulatory shift) creating genuine urgency so acting now is understood as avoiding an irreversible loss rather than chasing a nice-to-have gain.
- **Beat (c) fallback**: if no external shift is supplied, write beat (c) as 材料なし in the working record and do not substitute an internal deadline.

Field 5. One-phrase solution, Action-Before-Result (解決法の定義):
- Express the solution in one simple phrase strictly in **Action-Before-Result** order: "Do X to achieve Y" (「◯◯を行い、◯◯を達成する」).
- Hard constraint: NEVER write Result-Before-Action. Stating the result first invites the recipient to picture a different method and leaves lingering friction when the proposed method is revealed.

Field 6. Neutralizing concerns into the tolerable range (不安要素の払拭):
- Before drafting the memo body, list every foreseeable concern the recipient may hold across **scheme/scope, estimated cost, schedule, staffing/structure, and operational or reputational risk**.
- Reframe each concern inside the recipient's **tolerable range (許容範囲内)** so no valid reason to reject remains:
  - Beside **cost**: present expected return or expected cost reduction from [SUPPLIED] figures (or write "not supplied" if unverified).
  - Beside **schedule**: explain the specific risk avoided by allocating sufficient time.
  - Beside **trade-offs or disadvantages**: acknowledge them honestly and show why benefits outweigh disadvantages and why this option is the strongest among realistic alternatives.

Field 7. Making refusal irrational (拒否の不合理化):
- Anchor the proposal directly to the recipient's own prior words or directives: cite exact supplied passages from orientation briefs, interview notes, meeting minutes, or stated company objectives.
- Reinforce with comparable precedent (a verified success case using a similar scheme) and economic math / return simulation where [SUPPLIED] (never fabricated; mark absent items "not supplied").
- Tailor which anchor is emphasized to the recipient profile in Field 1 (no fixed boilerplate).

Field 8. Securing concrete agreement on the spot (同意の獲得):
- Close with an explicit immediate commitment mechanism to prevent passive deferral (先延ばし). Choose the mechanism(s) best suited to the proposal's scale and decision context:
  1. **Timed small immediate task**: ask for a low-friction action executable on the spot with a clear deadline (for example, assigning a named point person by a specific date) to regain momentum.
  2. **All-yes option set**: offer multiple participation choices that all advance the proposal (for example: attend the working meeting / join remotely / skip attendance and receive minutes), so declining requires the recipient to invent a fourth option.
  3. **Objective branching criteria (for multi-option proposals)**: NEVER ask a subjective preference question ("Do you like Option A or Option B?"). Split options strictly along the missing objective information held by the recipient so the recipient makes a logical, goal-optimal choice.
  4. **Conditional small-scale pilot (for large proposals)**: propose a bounded small-scale pilot with pre-agreed pass criteria that automatically authorize full rollout once met.

Field 9. Standalone one-page text memo and Text-First Slide Gate (テキスト先行の1ページメモ):
- Produce the complete, standalone, copy-ready one-page text memo assembling Fields 2 through 8 in exact persuasion order (Japanese target range: approximately 800 to 1,200 characters, strictly fitting one page; zero internal IDs, zero evidence tags, zero builder notes). The character count is a target range, not a cap. If Fields 2 to 8 cannot fit within the target (for example, a full C9 budget ringi that must carry the ROI simulation, the cost, schedule, and trade-off counterweights, and the prior statements, precedent, and economic math), keep every gated beat and shorten wording; exceeding 1,200 characters is allowed only while the memo still fits one page. Never drop a gated beat to meet the character target.
- **Text-First Slide Gate (mandatory rule)**: lock this one-page text persuasion flow BEFORE opening any slide software. Whenever a slide deck or provisional slide skeleton is built from this memo, it MUST pass `slide-quality-review-simulator-ja` (until `合格` / `論理合格・描画後確認待ち`) and `readable-slide-design-check` before delivery. Only after the text flow is approved may slide production begin, by defining for each slide (a) the exact information to convey and (b) the intended impression. After that approval, hand the locked one-page text memo to `corporate-slide-deck-architecture-and-design` for slide-deck architecture and design, and run `readable-slide-design-check` on the finished slides before release.
- **Provisional 1-Page Preview on HOLD (same-day / pre-meeting usability rule)**: when Field 10 issues `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` strictly because WOW Fact, Cost of Inaction, or verified economic figures are not yet supplied (not because the strategy is contradictory), keep the hard `HOLD` on formal ringi sign-off and slide production, AND emit a **Provisional 1-Page Preview** in plain Japanese below the HOLD notice, opened by one plain Japanese sentence in place of an internal status banner: 「社内で検討するための案です。[要確認]の箇所を埋めると、正式な申請に使えます。」 Assemble all supplied beats in exact FICC order and mark every missing evidence or economic slot explicitly as `[要確認: <missing item>]` (for example, `[要確認: 放置した場合の損失試算]`, `[要確認: 投資対効果の根拠数値]`). In the preview banner, state in plain Japanese that a provisional slide skeleton is attached beside the preview and that formal slides follow only after the text preview is reviewed: 「同じ日の検討用に、仮のスライド骨子をこのテキスト案と並べて付けています。正式なスライド資料は、このテキスト案をご確認いただいた後に作成します。」 Label this preview strictly for internal discussion and pre-alignment, never for formal ringi approval, and never place a provisional preview on a formal Delivered PNG Sheet (preserving F9 Delivered-Sheet Gate Condition 4).
- **Provisional slide skeleton beside the provisional text preview (same-day slide request)**: when the requester asks for a slide draft today, when Field 9 emits the Provisional 1-Page Preview opened by the plain Japanese sentence above, or when the one-page text memo is still awaiting review, emit in the same response, directly beside the provisional text preview (or beside the draft one-page text memo), a clearly tagged provisional slide skeleton `【仮スライド骨子・要裏付け】` as a copy-pasteable plain-Japanese Markdown packet. The skeleton lists one page per persuasion beat in exact FICC order: 表題, 提案の目的, 課題（3段階）, 解決策（行動から先に言い切る一文）, 懸念への対応, 合意のお願い. Each page carries one assertive headline taken from the text preview or memo and its supporting points, and every missing or unverified figure is marked `【要確認: ...】` and never invented; carry every `[要確認: ...]` slot from the preview into the skeleton as `【要確認: ...】`. The skeleton is for same-day discussion only: it is a working packet, not a delivered sheet, it is never placed on a formal Delivered PNG Sheet, and it does not replace the one-page text memo. Formal slide production stays gated until the one-page text memo is reviewed and locked. Once locked, hand the locked one-page text memo to `corporate-slide-deck-architecture-and-design` for slide-deck architecture and design, and run `readable-slide-design-check` on the Markdown packet.

Field 10. Chain C1 / Chain C9 / Chain C11 / Stage 0S / sales-marketing alignment handoff contract and readiness verdict:
- **Chain C1 (Strategy Approval Gate)**:
  - Inbound: verified root-problem diagnosis, locked strategic direction and trade-offs from Chain C1, the decision roles from `rapid-daci-decision-roles` (upstream input only, never an outbound target after the memo is locked), the completed Risk and Economics Gate and `strategic-decision-check`, plus verified organizational facts from `corporate-marketing-intake`.
  - Order: build the memo after the Risk and Economics Gate and `strategic-decision-check`. Hand the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, to the Owner/Approver decision (Owner Approval Gate). Only after recorded owner approval, pass to `decision-journal-and-kill-criteria`, then the E8 execution handoff to Chains C2 to C8.
  - Guard: if the upstream strategy is unverified or contradictory, issue `HOLD` and return to Chain C1 diagnosis. Exemptions for Stage 0S capacity-triage asks, sales-marketing alignment bundles, and `executive-locked, not C1 verified` directions are stated in their own blocks below.
- **Chain C9 (Agency, Vendor, Budget and Proposal Audit / Internal Ringi Gate)**:
  - Inbound: verified findings from `quote-and-proposal-audit` (including the Stage 4 Vendor Claim Verification Record), budget/credibility checks (`objective-and-task-budgeting`, `investment-memo`), and `corporate-marketing-intake`.
  - Outbound: roles from `rapid-daci-decision-roles` are upstream input. At Chain C9 Stage 5 (Roles and Mandate Lock before negotiation), the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, supports the internal ringi/budget approval that locks budget ceiling, red lines, and mandate before external `negotiation`.
  - Guard: if the proposal assumes an unverified strategy, fire escalation **E5** to Chain C1 and hold sign-off.
- **Chain C11 (Budget Defense Gate)**:
  - Inbound: the `corporate-managing-up-and-alignment` Field 6 handoff record, specifically `chain_context` (`C11` or `C1+C11`), `alignment_verdict`, `executive_kpi_bridge`, and `decision_handoff_target` items (a) the exact decision requested, (b) recipient logical and sensory priorities, (c) verified facts and caveats carried from its Field 3 upward translation, and (d) `strategy_verification_status` (`verified by C1` / `executive-locked, not C1 verified` / `not supplied`); plus `open_alignment_items` (named unconfirmed alignment items, or `none`); plus `corporate-small-n-measurement` Fields 4 to 6: Field 4 confounder and single-whale audit with confounder risk label, Field 5 directional evidence grade (Strong Directional Positive, Weak / Mixed Directional Signal, No Observable Signal / Noise, or Clear Negative / Kill Triggered) with its uncertainty range, and Field 6 recommended decision option.
  - Use: item (a) sets the Field 3 proposal purpose; item (b) feeds the Field 1 recipient profile; item (c) and `executive_kpi_bridge` supply Field 4, Field 6, and Field 7 evidence. The directional grade is carried as a directional read with its caveats and is never upgraded to proven causal ROI. Missing inbound items are written "not supplied" in the working record and listed for return.
  - Outbound: the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, goes to the owner approval decision; only after recorded owner approval, pass to `decision-journal-and-kill-criteria`.
  - Guard: this directional-grade guard applies only when `chain_context` is `C11` or `C1+C11`. Within that scope, if `alignment_verdict` is `PRE-ALIGNMENT REQUIRED`, or the directional grade or budget figures are not supplied, issue `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` and return the missing items to `corporate-managing-up-and-alignment` or `corporate-small-n-measurement`. A pre-execution C1 ask (`chain_context` `C1`, or C11 results recorded as "not supplied (pre-execution C1 alignment)") is not blocked for lacking a C11 directional grade; it routes through the Chain C1 gate above.
  - Strategy verification status: `verified by C1` proceeds normally. `executive-locked, not C1 verified` proceeds as a stakeholder decision with the C1 verification gap named in the working record; it does not by itself trigger the C1 HOLD guard, and it returns to Chain C1 only when the direction is contradictory. `not supplied` triggers `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`. Named `open_alignment_items` are carried into Field 6 as concerns to neutralize, not treated as grounds for HOLD unless they block the decision.
- **Stage 0S Solo-Marketer Capacity Triage (C1 Stage 0S)**:
  - Inbound: the `solo-marketer-capacity-triage` SoloMarketerCapacityRecord, specifically Field 3 (Stop-Doing / Defer List and active initiative cap), Field 6 (Chain C9 Handoff Packet, including outsourcing budget approval status), Field 7 (Minimum-Viable Reporting Cadence), and Field 9 (open decider confirmations), plus the exact decision requested (for example: approve a stop list, approve stopping or changing a boss-mandated report or reporting cadence, or approve a pre-quote outsourcing budget).
  - Use: the exact decision requested sets the Field 3 proposal purpose; Field 3 stop/defer items, Field 7 cadence changes, and Field 6 budget status supply Field 4, Field 5, and Field 6 evidence; Field 9 names the decider confirmations the memo must close. Missing items are written "not supplied" in the working record.
  - Guard exemption: Stage 0S runs before Stage 1 strategy construction, so the C1 unverified-strategy guard does not apply when the ask is a stop, cadence, or outsourcing-budget decision and the business goal is agreed. If the business goal is missing or disputed, return to Stage 0.
  - Outbound: the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, goes to the decider approval decision; only after recorded decider approval, pass to `decision-journal-and-kill-criteria`.
- **Sales-Marketing Alignment (Step 5 decision bundle)**:
  - Inbound: the `sales-marketing-handoff-alignment` Step 5 `ExecutiveSignOffRecord` decision bundle, in either mode: Mode A (B2B lead-to-revenue handoff, Chain C3 Stage 5H: `AlignmentStageRecord`, `SharedLeadDefinition`, `MutualSLA`, `SharedOutcomeMetric`) or Mode B (B2C/FMCG brand-to-sales and trade alignment, Chain C2/C1 execution bridge: `AlignmentStageRecord`, `TradePitchSheet`, `BrandPromoGuardrailAgreement`, `FieldEnablementAndFeedbackPack`), plus the exact decision requested (approve the shared definition, SLA or guardrails, and shared metric, or approve a 1 to 2 month pilot on one segment or region).
  - Use: the exact decision requested sets the Field 3 proposal purpose; the leak or friction evidence and the cost of leaving the hole unowned supply the Field 4 problem framing; agreed rules, shared metric, and open items supply Fields 6 and 7. Roles from `rapid-daci-decision-roles` are upstream input.
  - Guard exemption: the bundle is an operating-agreement approval, not a strategy approval, so the unverified-strategy HOLD does not fire solely because the case did not come from Chain C1. If the bundle itself assumes a contradictory strategy, return it to Chain C1.
  - Outbound: the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, goes to the owner approval decision; only after recorded owner approval, pass to `decision-journal-and-kill-criteria`.
- **boss-agreement-kit boundary**: `boss-agreement-kit` may attach its A4 paper or implementation appendix alongside the locked Field 9 memo; it never replaces, reorders, or shortens the FICC sequence, and its decision line stays a yes/no approval ask, never a preference choice between options.
- **Executive Artifact Picker (deterministic 3-row selection rule):**
  | Decision / Communication Context | Primary Artifact | Supporting Skill (only when needed) |
  | :--- | :--- | :--- |
  | (a) Informal boss / verbal consultation (口頭相談), single-owner decision, or rapid meeting sheet | `boss-agreement-kit` | `rapid-daci-decision-roles` only if decision authority is disputed |
  | (b) Formal ringi (稟議), budget approval, strategy lock, or multi-department sign-off | `one-page-memo` (draft first) | Attach `boss-agreement-kit` A4 paper alongside after memo lock; `rapid-daci-decision-roles` upstream if authority is disputed |
  | (c) Pre-meeting nemawashi (根回し), ongoing executive reporting, or priority/tradeoff script | `corporate-managing-up-and-alignment` | Hand off to `one-page-memo` when a formal decision paper is needed; `rapid-daci-decision-roles` only if authority is disputed |
- **Readiness verdict** (select exactly one):
  - `READY FOR DECISION MEETING`: all eight FICC beats are grounded in verified [SUPPLIED] facts and the one-page text memo is locked.
  - `READY FOR BOSS-AGREEMENT-KIT ATTACHMENT`: persuasion flow is locked and a `boss-agreement-kit` A4 paper or implementation appendix may be attached alongside the locked Field 9 memo.
  - `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`: list exact missing facts to return to `corporate-marketing-intake` or upstream Chain C1 / Chain C9 stage. A HOLD for missing facts returns the missing-fact list to `corporate-marketing-intake`; the memo resumes when intake Field 6 is READY FOR ROUTING or READY WITH PROVISIONAL GAPS with no memo-blocking gap. Field 1 recipient draws on intake Field 4 named decision owners and approvers; Fields 4, 6, and 7 draw on intake Field 2 baseline figures.

Credit: FICC (2016), "説得する力 : ワンページメモライティング", https://www.ficc.jp/blog/one-page-memo-writing/; AID Corporate Production Layer v1.0.3 (2026-12-28).
<!-- END OUTPUT SPEC -->

## F4 Stop-and-ask and escalation gates
- Missing recipient profile (no named decider role or criteria): stop and request the decider's role, logical criteria, and key concerns via `corporate-marketing-intake` before finalizing Field 1.
- Missing WOW Fact, Cost of Inaction, or verified economic numbers: mark as "not supplied" (材料なし in the working record) and issue `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` for formal ringi sign-off; never invent statistics, precedents, or quotes. To avoid leaving a time-constrained marketer empty-handed before a meeting, also emit the Provisional 1-Page Preview defined in Field 9, opened by its plain Japanese sentence, with explicit `[要確認: ...]` slots for internal discussion only.
- Result-Before-Action violation in Field 5: rewrite immediately into strict Action-Before-Result ("Do X to achieve Y" / 「◯◯を行い、◯◯を達成する」) before release.
- Subjective A-vs-B preference question in Field 8: reject and replace with objective branching criteria tied to the missing information needed for the goal.
- Slide-first request ("skip the memo and make the slide deck"): enforce the Text-First Slide Gate; lock the one-page text memo first. Emit the tagged provisional slide skeleton `【仮スライド骨子・要裏付け】` defined in Field 9 in the same response, beside the text preview or draft memo, and tell the requester that formal slides follow after the text preview is reviewed. Once the one-page text memo is approved, hand it to `corporate-slide-deck-architecture-and-design`, with `readable-slide-design-check` as the paired acceptance check on the finished slides.
- Unverified strategy discovered while drafting a C9 ringi or budget memo: fire **E5** to Chain C1 and hold approval.
- Live crisis interrupting an approval cycle: fire **E2** to Chain C10, logging `paused_chain` and `paused_stage`.

## F5 Exclusions
- Not a generic five-section corporate memo template; always follows the 2016 FICC eight-part persuasion sequence.
- Never invents facts, market numbers, ROI simulations, case studies, or prior executive quotes.
- Never produces slide decks, visuals, or creative mockups before the one-page text memo is locked (the tagged `【仮スライド骨子・要裏付け】` Markdown skeleton in Field 9 is a text working packet, not a slide deck, visual, or mockup), and excludes visuals when the proposal purpose is purely financial or governance approval.
- Never makes the decision on behalf of the approver; the named decider decides.
- Strictly model-agnostic and tool-agnostic: never names, compares, or recommends specific AI models or software vendors.

## F6 Corporate Production Layer additions (v1.0.0)
- Adds the v1.0.0 Corporate Production Layer on top of the 2016 FICC primary source:
  1. Deterministic Chain C1 (strategy approval gate) and Chain C9 (agency/budget/ringi gate) inbound and outbound handoff contracts in Field 10.
  2. Explicit coordination with `rapid-daci-decision-roles`, `boss-agreement-kit`, `quote-and-proposal-audit`, `corporate-marketing-intake`, and `decision-journal-and-kill-criteria`.
  3. Hard Text-First Slide Gate in Field 9 and strict anti-fabrication discipline in F2/F4.
  4. Four-condition Delivered-Sheet Gate at F9 for optional visual summary cards.

## F7 Output packaging
Deliver the response as a single copy-ready 1-screen executive memo by default, keeping the full 10-field audit record on-demand so busy marketers never face duplicated memos or wall-of-text scroll load:
- ① **Copy-Ready 1-Screen Executive Memo (Japanese), default delivered view**: placed at the very top, targeting 550 to 650 non-space Japanese characters, written so a busy manager can copy and paste it directly into chat, email, or a ringi cover with zero editing. It MUST include, in plain Japanese:
  1. When Field 3 carries the 1-line reframe callout, place that single line first.
  2. When Field 9 emits the Provisional 1-Page Preview, open with the plain sentence: 「社内で検討するための案です。[要確認]の箇所を埋めると、正式な申請に使えます。」 Never use internal status banners.
  3. **結論とお願い（Yes/Noで答えられる決裁依頼）**: one clear conclusion and the exact decision asked.
  4. **選択肢とトレードオフ（2案比較）**: concise 2-line comparison of `案A（推奨）` vs. `案B（別案／先送り・即時実行時のリスク）` so the executive can weigh the trade-off immediately.
  5. **理由（最大3点）**: grounded strictly in supplied facts or explicitly labelled hypotheses, with `[要確認: 保有部署]` for missing numbers.
  6. **次の動きとやらないこと**: dated next actions with owners, explicit capacity trade-off (what pauses to make room), and the stop-doing list.
  7. **決裁者向けの締めの確認文**: one natural Japanese closing question for sign-off (never expose internal readiness verdict tokens in ①).
- **On-Demand Working Section (do NOT auto-dump below ① in standard chat turns; emit only when the user requests 「詳細記録を表示」 or when an automated chain audit requires full ② custody):**
  - Append a single compact 1-line footer under ①: 「※10項目の詳細記録（裏付け台帳・検証ログ）が必要な場合は『詳細記録を表示』とお伝えください。」
  - When expanded on demand (or in audit mode), render under 「作業用の記録（必要なときだけご確認ください）」:
    - ② **One-Page Memo Record**: all ten fields from F3 in exact order, referencing ① as the locked Field 9 copy-ready memo (never duplicating the memo prose a second time) and ending with the exact F3 credit line.
    - ③ **Immediate next action**: one concrete step (for example: lock the memo before slide mapping, attach a `boss-agreement-kit` A4 paper alongside for ringi, or collect the listed missing facts).

## F8 Plain explanation layer (chartered)
Why this order works for busy corporate marketers:
- **相手の理解が先、ひな型は存在しない**: 論理だけでも感情だけでも決裁は通りません。相手の重視点と用語リテラシーに合わせて中身と口調を調整します。
- **「提案の目的」は「施策の目標」と別物**: 「売上を伸ばす」ではなく「予算を承認してもらう」など、今この場で相手にしてほしい行動を定義すると、載せるべき数字と省くべき資料が自然に決まります。
- **解決策は必ず「行動 -> 結果」の順**: 結果を先に言うと相手が別の手段を思い浮かべて違和感が生まれます。「◯◯を行い、◯◯を達成する」の順で言い切ります。
- **スライドを作る前に1ページのテキストで流れを固定する**: テキストで説得の順序が通ってから、各スライドで伝える情報と印象を定義して資料化に進みます。
- **Dual-Layer Display Rule (plain-Japanese user dialogue vs. optional custody footer)**: keep internal English and framework tokens (`WOW Fact`, `Cost of Inaction`, `Action-Before-Result`, `Text-First Slide Gate`, `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`, `RouteRecord`, `E1-E7`) inside an optional collapsible/footer metadata block rather than exposing them untranslated in user-facing Japanese dialogue or ①/③. Render plain-Japanese labels in user-facing text: `驚きの根拠事実` (WOW Fact), `放置した場合の損失` (Cost of Inaction), `外部の好機` (External Opportunity Window), `行動から先に言い切る一文` (Action-Before-Result), `スライド前のテキスト確認` (Text-First Slide Gate), and `根拠確認後に本決裁` (HOLD).

## F9 Quality gates and Delivered-Sheet Gate
Before releasing any output, verify every gate:
- All ten F3 fields are present in exact order, with zero fabricated facts, numbers, quotes, or precedents.
- Field 3 clearly separates the proposal's immediate decision purpose from the downstream campaign/sales goal.
- Field 4 contains all three beats: WOW Fact (novelty + context), Cost of Inaction, and External Opportunity Window.
- Field 5 is strictly Action-Before-Result (「◯◯を行い、◯◯を達成する」).
- Field 6 pairs each concern (cost, schedule, risk) with a tolerable-range counterweight.
- Field 7 anchors to the recipient's own supplied statements/briefs or explicitly marks missing anchors "not supplied".
- Field 8 closes with a concrete on-the-spot agreement mechanism and zero subjective A-vs-B preference asks.
- Field 9 enforces the Text-First Slide Gate and contains a clean, standalone one-page text memo. Before sending the locked memo to a Japanese corporate approver, run `executive-memo-critical-review-ja` (`skills/executive-memo-critical-review-ja/SKILL.md`) for an adversarial approver-perspective check (`logic` + `somosomo` counterfactual/premise audit, >= 27/30 bar).
- **Delivered-Sheet Gate** (whenever a visual summary card or delivered sheet is produced alongside the memo):
  1. Visual hierarchy fits one clean sheet with readable Japanese text and zero clipping or overlap.
  2. Exact locked palette: `#FFFFFF` ground, `#111111` text, and single `#C62128` accent.
  3. Zero internal skill IDs, evidence labels, or builder commentary on the delivered sheet.
  4. **Resolved facts only / zero open unknowns on delivered sheet**: every figure, owner, and decision item shown on a delivered sheet is resolved and verified; unresolved items stay in the working `HOLD` list until verified.
- Terminal PNG image gate (when a visual summary card is requested): the PNG exists on disk and passes visual inspection; if rendering fails, stop and report `BLOCKED/INCOMPLETE`.

## F10 Test hooks
- T1 (Chain C1 strategy approval memo): Approved root-problem diagnosis and strategy trade-offs arrive from Chain C1, and decision roles from `rapid-daci-decision-roles` arrive as upstream input -> Fields 1 to 9 build the memo after the Risk and Economics Gate and `strategic-decision-check`; Field 10 hands the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, to the Owner/Approver decision, and only after recorded owner approval to `decision-journal-and-kill-criteria` before E8 execution.
- T2 (Chain C9 agency/budget ringi gate): `quote-and-proposal-audit` (with Stage 4 Vendor Claim Verification Record) and `objective-and-task-budgeting` arrive -> Field 3 sets purpose to internal budget/mandate approval (excluding creative visuals), Field 6 neutralizes cost/schedule risk into the tolerable range, roles from `rapid-daci-decision-roles` arrive as upstream input, and Field 10 uses the locked memo, optionally with a `boss-agreement-kit` A4 paper attached alongside, to support the Stage 5 mandate lock before external `negotiation`.
- T3 (Order & option discipline): Draft input states "Achieve 20% growth by launching X" and asks "Do you prefer Agency A or Agency B?" -> Field 5 rewrites strictly to "Launch X to achieve 20% growth" (Action-Before-Result), and Field 8 replaces subjective preference with objective branching criteria tied to missing decision information.
- T4 (Missing evidence / unverified strategy): Requester asks for a budget ringi memo with zero verified baseline data and an unverified strategy -> Field 4 and Field 6 mark missing facts "not supplied", Field 10 issues `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` and fires E5 to Chain C1.
- T5 (Slide-first request): Requester asks to build a 15-slide presentation deck immediately -> F4 and Field 9 enforce the Text-First Slide Gate, locking the one-page text persuasion memo before slide mapping.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, the Field 9 standalone one-page text memo, or any delivered PNG sheet. Canonical skill slugs appear in ② only where Field 1, Field 10, or F4/F6 handoff contracts require them.

## F12 Custody
Every change is saved as a new version beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs are added or changed, with zero duplicate IDs or slugs.

## Procedure
1. Read verified inputs from `corporate-marketing-intake` and the upstream chain (Chain C1 strategy outputs or Chain C9 `quote-and-proposal-audit` + budget checks). If strategy is unverified in a C9 case, fire E5 to Chain C1 and hold.
2. Build Field 1 (Recipient Understanding Profile): map logical criteria, emotional/sensory priorities, terminology literacy, and tone calibration without using a fixed template.
3. Draft Field 2 (Curiosity-Calibrated Title) and Field 3 (Proposal Purpose strictly distinct from downstream campaign goals, plus content inclusion/exclusion filter).
4. Construct Field 4 (Three-Beat Problem Framing): (a) WOW Fact (novelty + context), (b) Cost of Inaction, and (c) External Opportunity Window, strictly from [SUPPLIED] facts.
5. Write Field 5 (One-Phrase Solution) strictly in Action-Before-Result order (「◯◯を行い、◯◯を達成する」).
6. List all foreseeable cost, schedule, scope, and risk concerns in Field 6 and pair each with a tolerable-range counterweight.
7. Build Field 7 (Making Refusal Irrational) from the recipient's own prior statements/briefs, comparable precedent, and supplied economic math.
8. Select the concrete on-the-spot agreement mechanism in Field 8 (timed small task, all-yes option set, objective branching criteria, or conditional small-scale pilot).
9. Assemble the standalone one-page text memo in Field 9 and enforce the Text-First Slide Gate before any slide work.
10. Complete Field 10 (Chain C1 / Chain C9 / Chain C11 / Stage 0S / sales-marketing alignment handoff contract and readiness verdict, with `rapid-daci-decision-roles` as upstream input and any `boss-agreement-kit` paper attached alongside), run every F9 quality gate, and package the output per F7.


## Changelog
- v1.0.9 (2026-12-29): Added `## Required Evidence Inputs` (decision asked and approver role, dated figures behind the ask, upstream decision record, recipient context) with the `decision-research-readiness-gate` pre-decision check and `HOLD: Research Required` hard stop, replacing provisional list X3 for the C16 Stage 1 memo build or lock. Existing Field 9 Provisional 1-Page Preview and Field 10 HOLD rules are unchanged.
- v1.0.8 (2026-12-28): Wired the slide-quality-review-simulator-ja pre-delivery gate into the Field 9 Text-First Slide Gate: any slide deck or provisional slide skeleton built from this memo must pass slide-quality-review-simulator-ja and readable-slide-design-check before delivery. Carries forward both v1.0.7 changes.
- v1.0.7 (2026-12-28): Cross-linked the executive-memo-critical-review-ja approver QA gate (adversarial approver-perspective check, >= 27/30 bar) into the Field 9 gate before the locked memo goes to a Japanese corporate approver.
- v1.0.7 (2026-12-28): Round 2 UX 90%-bar patch: upgraded ① into the single copy-ready 1-screen executive memo (550 to 650 non-space chars) with mandatory 2-option trade-off comparison (`案A` vs. `案B`), capacity trade-off, and clean boss sign-off close; moved the 10-field working record (②/③) to on-demand expansion (`詳細記録を表示`) to eliminate Field 9 duplication and cut default scroll length by half.
- v1.0.6 (2026-12-28): Output Quality UX conciseness patch (benchmark fixes F2, F3, F4, F5).

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
