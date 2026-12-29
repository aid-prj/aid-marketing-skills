---
name: sales-marketing-handoff-alignment
version: "1.0.3"
description: "Two-mode corporate sales and marketing alignment skill selected at Step 1 Intake: Mode A (B2B Lead-to-Revenue Handoff, Conditional Stage 5H in Chain C3) co-defines MQL/SAL/SQL criteria, two-way SLA, fixed rejection-reason codes, and shared post-handoff outcome metrics; Mode B (B2C/FMCG Brand-to-Sales and Trade Alignment, Chain C2/C1 execution bridge) translates brand strategy into a 1-page buyer/trade pitch sheet, resolves brand-equity vs. price-promo/rebate tension, builds pre-launch sales briefings and objection Q&A, and establishes a structured field-feedback loop. Both modes share Step 1 alignment-stage diagnosis and Step 5 executive sign-off via boss-agreement-kit and one-page-memo. Strictly model-agnostic and tool-agnostic."
---

# Sales and Marketing Handoff Alignment (Two-Mode: B2B Lead-to-Revenue & B2C/FMCG Brand-to-Sales)

## F1 Header block
Skill: Sales and Marketing Handoff Alignment | Canonical slug: sales-marketing-handoff-alignment | Author credit: Kotler, Rackham and Krishnaswamy (2006), Forrester Revenue Waterfall principles (2021), and Japanese revenue-process handoff practice (2019), in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-29) | Scope: Two-mode corporate sales and marketing alignment for Japanese in-house teams, selected at Step 1 Intake: Mode A (B2B Lead-to-Revenue Handoff, Conditional Stage 5H inside Chain C3) and Mode B (B2C / FMCG Brand-to-Sales and Trade Alignment, Chain C2 / Chain C1 launch and campaign execution bridge).
Scope statement: this skill produces only the Handoff Alignment Pack specified at F3 for the selected mode (shared Step 1 AlignmentStageRecord, mode-specific operational agreements in Steps 2 to 4, shared Step 5 ExecutiveSignOffRecord when leadership sign-off is required, and Field 7 chain handoff contract with readiness verdict). It is strictly model-agnostic and tool-agnostic: it names no AI model, recommends no AI model or vendor, and depends on no CRM, SFA, marketing automation, retail-audit, spreadsheet, or messaging product. Every record can be maintained in whatever system the company already uses, including a shared sheet or existing lead and trade records. It does not re-audit funnel tracking (`funnel-measurement-trust-check`), re-diagnose landing page or response-time mechanics (`landing-page-conversion-diagnosis` Branch C), judge one individual inquiry (`lead-qualification`), relocate the funnel constraint (`constraint-closest-to-sales`), or replace the named executive decider. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Primary sources:
  - [SOURCE] Philip Kotler, Neil Rackham, and Suj Krishnaswamy, "Ending the War Between Sales and Marketing", Harvard Business Review, July 2006 (reprint R0607E): economic and cultural friction sources, the four relationship stages (Undefined, Defined, Aligned, Integrated), the 20-statement dual-side diagnostic, stage-transition structural fixes, and the explicit caution not to force integration where separation works.
  - [SOURCE] Forrester B2B Revenue Waterfall and Demand Waterfall principles (May 2021): two-sided handoff acceptance step (SAL), explicit accept-or-reject accountability, and mutual service-level agreement (SLA) governance.
  - [SOURCE] Yasutaka Fukuda, *THE MODEL* (2019) and Japanese B2B/B2C corporate handoff practice: connecting divided marketing, inside sales, field sales (`営業本部`), and trade teams through observable criteria, closed-loop reason codes, pre-launch trade translation, and joint commercial review rhythms.
- Corporate Production Layer: [Local] Two-mode intake router (Mode A B2B Lead-to-Revenue as Chain C3 Conditional Stage 5H; Mode B B2C/FMCG Brand-to-Sales and Trade Alignment for Chain C2/C1), executive sign-off handoff to `boss-agreement-kit` and `one-page-memo`, anti-fabrication discipline, and the Delivered-Sheet Gate (2026-12-28).
- Tool and model neutrality rule: every definition, SLA term, pitch sheet, promo guardrail, feedback code, and review rule applies to commercial facts and organizational roles inside whatever system the company already uses, never to a named AI model, CRM, SFA, or software vendor.
- Evidence labels: [SUPPLIED] verified funnel counts, won/lost deal records, current stage definitions, retail/buyer feedback, margin/rebate floors, or stakeholder inputs from `corporate-marketing-intake` or upstream chain records with source and date; [SOURCE] canonical frameworks above; [Local] corporate chain wiring and quality gates.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし or 要確認), never invented. Never fabricate funnel counts, conversion rates, response deadlines, sales objections, retail lift projections, or margin figures.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Sales and Marketing Handoff Alignment (Two-Mode: B2B Lead-to-Revenue & B2C/FMCG Brand-to-Sales)** (`sales-marketing-handoff-alignment`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Two-mode corporate sales and marketing alignment skill selected at Step 1 Intake: Mode A (B2B Lead-to-Revenue Handoff, Conditional Stage 5H in Chain C3) co-defines MQL/SAL/SQL...):

1. **Verified ideal-customer fit and disqualification criteria**: Historical CRM win-loss and delivery-margin records showing which account profiles succeed versus churn or overrun scope (last 4 quarters).
2. **Actual buyer inquiry, RFP, or negotiation facts**: Documented buyer requirements, stated budget/timeline, decision-maker roles, and written objections from the active deal or recent deals (current deal / last 90 days).
3. **Confirmed delivery capacity, scope boundaries, and floor terms**: Verified team bandwidth, minimum acceptable price/margin, and non-negotiable legal or SLA terms (dated within 60 days).
4. **Sales-to-marketing handoff and SLA baseline**: Measured lead response time, qualification conversion rate, and pipeline-stage definitions across teams (last 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM win-loss fit review, deal/objection fact-base check, and internal capacity/floor-terms confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Mode Selection and Step 1 Alignment Stage Diagnosis (`AlignmentStageRecord`, shared by Mode A and Mode B):
- **Mode selection at Intake** (select exactly one; if both B2B lead handoff and B2C/FMCG trade alignment exist in separate business units, run one mode per unit):
  - **Mode A (B2B Lead-to-Revenue Handoff)**: Conditional Stage 5H inside Chain C3. Runs only when Stage 2 `funnel-measurement-trust-check` verdict is `TRUSTED` or `PROVISIONAL` (hard stop if `UNTRUSTED`), Stage 4 or `landing-page-conversion-diagnosis` Branch C confirms the binding drop sits between inquiry/lead and meeting/deal, and at least one **Handoff Trigger** fires:
    1. Sales and marketing use different meanings of "qualified" or "lead quality".
    2. Handed-over leads are neither accepted nor rejected.
    3. Rejection or loss reasons are not recorded or not returned to marketing.
    4. Marketing is measured on lead or MQL counts while sales is measured on orders.
    5. Sales reports it does not know who the lead is or what to say.
    6. The two sides blame each other for the same pipeline drop.
    (If Branch C found only an operational delay or routing break with agreed definitions already recorded, do NOT run Mode A; stay in Branch C.)
  - **Mode B (B2C / FMCG Brand-to-Sales and Trade Alignment)**: Chain C2 / Chain C1 launch and campaign execution bridge. Runs when brand marketing faces friction with field sales (`営業本部`) or trade/distributor channels: brand stories or campaign decks are ignored in buyer meetings, sales demands price cuts or rebates instead of brand pull, pre-launch messaging is not adopted by field reps, or store/buyer feedback never returns to marketing.
- **Dual-side alignment stage diagnosis (Kotler 4-stage model)**:
  - Record marketing's description and sales's (`営業本部` / inside sales / field sales) description separately across the four plain-language stages: **Undefined** (groups work independently and meet mainly in conflict), **Defined** (rules and shared definitions exist to prevent disputes), **Aligned** (flexible boundaries, joint planning and training), **Integrated** (shared metrics, systems, and rewards).
  - Where both sides answer the 20-statement diagnostic, record each side's score and band (20 to 39 Undefined, 40 to 59 Defined, 60 to 79 Aligned, 80 to 100 Integrated). If only one side answered, mark the stage **provisional** and record the view gap as a finding.
  - **Kotler separation caution**: explicitly test whether tighter alignment is warranted. If the organization is small, informal cooperation works, and no conflict, duplication, or dropped work is present, recommend keeping the current stage and stop with that finding.
- **Leak or friction classification**:
  - In **Mode A**: map supplied counts across Inquiry -> MQL -> SAL -> SQL/Meeting -> Deal (marking each transition `working`, `leaking`, or `unknown`; missing counts written "not supplied"), classify against Patterns **P1 to P5** (P1 undefined lead quality; P2 unowned gap between handoff and meeting; P3 every download pushed to sales without nurture return; P4 sales non-follow across the five stated reasons: "they will not buy", "we do not know who they are", "we do not know what to say", "no time to follow", "following them is not rewarded"; P5 specialty/KPI/horizon split or weak offer/message base), and record which reasons sales actually stated.
  - In **Mode B**: classify the brand-to-sales friction across four patterns: **B1** brand strategy not translated into buyer/retailer win logic; **B2** brand-equity vs. price-promo/rebate conflict ("give us discounts instead of brand stories"); **B3** pre-launch messaging and objection handling not adopted by field reps; **B4** broken or informal store/buyer feedback loop back to marketing.
- **Proceed or Stop/Escalate decision**: state `PROCEED (Mode A)`, `PROCEED (Mode B)`, `STOP - KEEP CURRENT STAGE (Kotler caution)`, or `ESCALATE TO C1/C2 (Root cause is positioning, offer, or product-market fit)`.

Field 2. Step 2 Co-Created Commercial Artifact (Mode-Specific):
- **If Mode A (`SharedLeadDefinition`)**:
  - **Joint-session rule**: marketing never writes definitions alone. Require input from the marketing owner and sales owner (plus inside sales owner if present). If sales input is not supplied, stop and request sales input, outputting only a clearly labeled **Hypothesis Draft (要営業合意)** with a 1 to 2 month review date.
  - **Evidence basis**: derive traits from supplied recent won deals and rejected/lost leads (industry, company size, role, problem, timing, behavior). If no records exist, label criteria as hypotheses with a 1 to 2 month review date.
  - **Observable stage definitions** (show Japanese and English on first use; never use vague words like "temperature" or "high quality"):
    1. **問い合わせ・リード（Inquiry）**: raised a hand (form, download, event, contact). Not yet for sales.
    2. **マーケティング認定リード（MQL: Marketing Qualified Lead）**: explicit firm/person attribute conditions PLUS explicit behavior conditions, both stated as observable facts.
    3. **営業受理リード（SAL: Sales Accepted Lead）**: sales explicitly accepts to work the lead or rejects with a reason code within the SLA acceptance deadline. **Silence is a recorded SLA breach, never acceptance.**
    4. **営業認定リード・商談化（SQL: Sales Qualified Lead / Meeting）**: confirmed problem, timing, and decision involvement stated as observable facts.
  - **Rejection and nurture return path**: rejected or not-yet-ready leads return to marketing nurture with a defined re-contact condition, never into a dead list.
  - **Required handoff context fields** (answering "we do not know who they are" and "we do not know what to say"): source and content engaged, stated problem, buyer role, timing cue, and one concrete suggested opening point.
- **If Mode B (`TradePitchSheet`, 商談用1枚バイヤー提案シート)**:
  - **Joint-input rule**: brand marketing never locks the Trade Pitch Sheet alone. Require input from the field-sales (`営業本部`) owner before locking the sheet. If that input is not supplied, stop and request field-sales input, and label the sheet `HYPOTHESIS DRAFT - AWAITING FIELD-SALES AGREEMENT` (要営業本部合意) with a 1 to 2 month review date.
  - Translate approved brand strategy and campaign assets into one copy-ready, buyer-facing 1-page pitch sheet for field sales (`営業本部`) that answers **"Why the retailer/channel buyer and end-customer win without just cutting price"**:
    1. **Buyer/Category Problem**: the concrete shelf, category, or shopper issue from [SUPPLIED] market or trade facts (no marketing jargon).
    2. **Why Retailer Wins Without Discounting**: shopper pull mechanism, basket/traffic or category-growth logic, and margin-protection rationale grounded strictly in supplied facts (mark missing proof "not supplied").
    3. **Turn-Key Store Execution**: exact display, POP, launch calendar, and operational support required from the store/buyer, sized to retail reality.
    4. **Proof Points**: supplied test results, repeat/velocity facts, or campaign reach commitments (zero invented lift numbers).
    5. **Clear Commercial Ask**: the exact listing, facing, end-cap, or order action requested from the buyer.

Field 3. Step 3 Mutual Contract and Guardrails (Mode-Specific):
- **If Mode A (`MutualSLA`)**:
  - Fill all nine mutual SLA rows with named Marketing and Sales owners and a start date (deadlines set strictly from the company's own sales cycle and capacity, never copied from generic benchmarks):
    1. Lead conditions (MQL entry criteria from Step 2; owner: Marketing).
    2. Handoff context (required fields passed with each lead; owner: Marketing).
    3. Notification and assignment (announcement method and assignment owner; owner: Both).
    4. First-contact deadline (time limit per lead priority based on company capacity; owner: Sales).
    5. Follow-up cadence (number and spacing of contact attempts before return/nurture; owner: Sales).
    6. Acceptance deadline (time within which sales accepts or rejects with a code; silence = breach; owner: Sales).
    7. Rejection and return (fixed codes and nurture return destination; owner: Sales records, Marketing receives).
    8. Closed-loop feedback (acceptance, meeting outcome, win/loss reason codes recorded and reviewed; owner: Sales records, Marketing reviews).
    9. Review rhythm (monthly joint review of the same numbers; quarterly review of definitions and SLA terms, with executive present when disputes persist; owner: Both).
  - **Fixed closed-list rejection and loss reason codes** (optional free-text note only; company may rename or trim, but list stays closed so counts work):
    - Rejection: `R1` out of target industry or size; `R2` wrong role or no decision involvement; `R3` no current problem; `R4` timing not yet; `R5` no budget; `R6` existing customer or duplicate; `R7` competitor, student, or vendor inquiry; `R8` unreachable after agreed attempts.
    - Loss: `L1` price; `L2` competitor; `L3` timing; `L4` missing function or fit; `L5` no decision.
- **If Mode B (`BrandPromoGuardrailAgreement`, ブランド価値と販促・リベートの両立ルール)**:
  - Resolve the tension between brand equity and short-term price discounting/rebates through an explicit **Tradeoff and Guardrail Matrix** agreed by Brand Marketing and Field Sales (`営業本部`):
    1. **Brand-Pull Protected Zone**: core positioning, everyday price integrity, and brand-building claims that field sales will not undercut with unconditioned discounts.
    2. **Bounded Tactical Trade-Support Zone**: specific conditions where time-boxed promotional allowances, trial packs, or trade rebates are permitted (e.g., new listing slotting, seasonal end-cap display, co-op feature commitment).
    3. **Give-Get Rule (交換条件)**: every tactical trade concession is paired with a verifiable retailer commitment (display space, feature slot, minimum order, or sell-through data share).
    4. **Floor Margin and Frequency Cap**: explicit margin floor and promo-frequency ceiling from [SUPPLIED] finance/commercial rules (mark "not supplied" if finance input is missing; escalate to Step 5 if unresolved).
    5. **Joint Promo Review Cadence**: monthly review of promo-driven volume vs. baseline full-price velocity so both teams see whether discounting built repeat demand or only shifted timing.

Field 4. Step 4 Shared Post-Handoff Outcome Metric and Enablement Loop (Mode-Specific):
- **If Mode A (`SharedOutcomeMetric`)**:
  - **Primary shared headline metric** (sits AFTER the handoff, replacing lead or MQL count as marketing's headline): choose one outcome both sides own and can influence (e.g., qualified meetings created from marketing-sourced leads, pipeline value accepted by sales, or won revenue from marketing-sourced pipeline).
  - **Supporting measures**: sales acceptance rate (SAL/MQL), MQL-to-SQL conversion rate, SLA compliance rate (first contact and acceptance within deadline), and share of rejections with a recorded code.
  - **Diagnostic separation**: keep separate activity counts for marketing or sales strictly as diagnostic measures, never as the shared headline.
  - **Evaluation and reward link**: answer "following them is not rewarded" by stating how the shared outcome connects to team evaluation. If people in the room cannot change evaluation or rewards, log it explicitly as an executive decision for Step 5.
  - **Baseline, target, review date, and revise/kill criterion**: baseline strictly from [SUPPLIED] counts ("not supplied" if missing), realistic pilot target, review date (typically 1 to 2 months for initial hypothesis validation), and explicit revise/kill criterion for SLA terms.
- **If Mode B (`FieldEnablementAndFeedbackPack`, 営業事前ブリーフィング・想定問答・現場フィードバック回収ループ)**:
  - **Pre-Launch Sales Briefing Plan**: concise briefing agenda (before buyer meetings start, not after launch) covering the 1-page Trade Pitch Sheet, key shopper insight in plain sales language, and the Give-Get promo guardrails.
  - **Buyer and Store Objection Q&A (`想定問答集`)**: top 5 to 8 real buyer/store pushbacks (price/margin pushback, "no shelf space", "competitor has higher rebate", "brand story does not move units", timing/MOQ concerns) with short, factual field-ready answers grounded in [SUPPLIED] proof.
  - **Structured Field-Feedback Loop (`現場フィードバック回収ルール`)**: fixed closed-list codes for field reps, stores, and buyers to return structured signals to marketing (optional short note only): `F1` price or margin pushback; `F2` shelf-space or listing barrier; `F3` competitor promo or rebate pressure; `F4` shopper comprehension or display friction; `F5` supply, timing, or MOQ issue; `F6` positive buyer/shopper pull signal. Name the collection owner, submission cadence, and monthly joint marketing-sales review meeting where marketing reports back what changed based on field feedback.
  - **Shared commercial outcome metric**: one post-handoff metric owned jointly by brand marketing and field sales (e.g., target-account listing/distribution rate, full-price sell-through velocity on featured SKUs, or campaign pitch adoption rate with margin-protected volume) replacing vanity reach or unconditioned rebate spend, with baseline, target, review date, and revise criterion.

Field 5. Step 5 Executive Sign-Off Package (`ExecutiveSignOffRecord`, shared by Mode A and Mode B):
- **Sign-off trigger**: run Step 5 whenever the agreement changes targets, evaluation, rewards, budget or rebate split, or reporting lines; whenever marketing and sales owners cannot agree; or whenever an executive has stated the functions should stay separate. If none of these apply and both owners hold authority to run a pilot, record `SIGN-OFF NOT REQUIRED (LOCAL PILOT AUTHORIZED)` and log the pilot review date.
- **Step 5 ordering** (run in this exact order; do not skip ahead):
  1. Package the completed Mode A (`AlignmentStageRecord`, `SharedLeadDefinition`, `MutualSLA`, `SharedOutcomeMetric`) or Mode B (`AlignmentStageRecord`, `TradePitchSheet`, `BrandPromoGuardrailAgreement`, `FieldEnablementAndFeedbackPack`) outputs as one decision bundle.
  2. **`rapid-daci-decision-roles`** names exactly one executive decider and the roles around that decision before any memo is written.
  3. **Decision check**: run `strategic-decision-check` where the chain requires it, and confirm the named decider, decision scope, and supplied evidence are clear enough to request approval.
  4. **`one-page-memo`** (2016 FICC persuasion structure) locks the one-page executive decision request: exact decision requested (approve the shared definition, SLA/guardrails, and shared metric, or approve a 1 to 2 month pilot on one segment/region), three-beat problem framing (leak/friction evidence and cost of leaving the hole unowned), Action-Before-Result one-phrase solution, cost/risk kept inside the tolerable range, and concrete immediate agreement.
  5. **`boss-agreement-kit`** is attached alongside the one-page memo for internal approval-sheet packaging and meeting alignment. Use **`corporate-managing-up-and-alignment`** for the ongoing upward alignment rhythm around that request; it does not replace the named decider.
  6. **Owner approval**: the named decider records approval, conditional approval, or rejection. Do not treat a drafted memo as approval.
  7. **`decision-journal-and-kill-criteria`** records the executive decision, review date, and revise/kill criterion only after that owner approval is recorded. If approval details are missing, hold the journal entry.
- **Output**: signed or pending approval record naming the executive decider, exact decision scope, pilot boundaries, and next review date.

One-Page Internal Decision Sheet (v1.0.3, cross-reference): when a buyer-side contact must carry a proposal into an internal decision meeting that the sales or marketing team does not attend, use the optional One-Page Internal Decision Sheet defined in `boss-agreement-kit` (v1.0.4), including its draft-trial-first condition. This skill does not restate that sheet. It is separate from the Mode B `TradePitchSheet`, which is a buyer-facing pitch for field sales.

Field 6. Handoff Alignment Pack Summary (`HandoffAlignmentPack`):
- Consolidated one-screen summary listing: selected mode (Mode A or Mode B), named owners (Marketing, Sales / Inside Sales / Field Sales, Executive Decider if Step 5 ran), key agreed rules, primary shared metric, open items explicitly marked "not supplied" (要確認), and exact next review date.

Field 7. Chain Wiring and Handoff Contract (Field 10 Compliance):
- **Mode A -> Chain C3 (Funnel, Growth and Conversion Bottleneck Fix, Conditional Stage 5H)**:
  - Inbound: `RouteRecord`, Stage 2 `funnel-measurement-trust-check` verdict (`TRUSTED` or `PROVISIONAL`; hard stop on `UNTRUSTED`), Stage 3 `constraint-closest-to-sales` binding level, Stage 4 bottleneck confirmation, and Stage 5 `landing-page-conversion-diagnosis` Branch C diagnosis when a handoff trigger fires.
  - Outbound: passes `SharedOutcomeMetric` to Stage 6 `behaviour-first-kpi-rules`; passes `SharedLeadDefinition`, `MutualSLA`, and reason codes to Stage 7 fix design (no page blueprint unless the page is also binding); passes Step 5 sign-off to `one-page-memo`, `boss-agreement-kit`, `rapid-daci-decision-roles`, `corporate-managing-up-and-alignment`, and `decision-journal-and-kill-criteria`; hands ongoing tracking to Chain C11.
  - Escalation guard: preserve E1 (repeat-fix guard) and E10 (C1-to-C3 return rule). Escalate to Chain C1 (E1) or Chain C2 only for the weak-offer or message subset of P5: weak positioning, weak offer, or low close rate rooted in message or value proposition. A specialty, KPI, or horizon split inside P5 stays in Mode A and is handled by the shared post-handoff metric, plus Step 5 if evaluation must change. STOP and route only when the recorded evidence shows the offer or message subset.
- **Mode B -> Chain C2 / Chain C1 (Brand, Launch, Campaign & Field-Sales Execution Bridge)**:
  - Inbound: approved positioning (`Brand Holotype Model`, `ficc-strategy-quadrant`), Chain C1 strategy lock, or Chain C2 campaign/launch plan plus `corporate-marketing-intake` commercial facts before field-sales briefing and trade sell-in.
  - Outbound: deploys `TradePitchSheet`, `BrandPromoGuardrailAgreement`, and `FieldEnablementAndFeedbackPack` to field sales (`営業本部`); passes Step 5 promo/KPI/authority decisions to `one-page-memo`, `boss-agreement-kit`, `rapid-daci-decision-roles`, `corporate-managing-up-and-alignment`, and `decision-journal-and-kill-criteria`; hands ongoing commercial tracking to Chain C11.
  - Escalation guard: if structured field feedback (`F1` to `F5`) proves the core product value proposition or positioning is broken rather than a sales-translation or promo-guardrail gap, STOP and route back to Chain C1.
- **Readiness verdict** (select exactly one):
  - `READY FOR STAGE 6 / FIELD DEPLOYMENT`: both sides' inputs are verified, definitions/SLA or trade pitch/guardrails are locked, and shared metric is set.
  - `READY FOR EXECUTIVE SIGN-OFF (ONE-PAGE-MEMO + BOSS-AGREEMENT-KIT)`: operational agreement is drafted and requires Step 5 leadership lock on targets, rewards, rebates, or authority.
  - `HYPOTHESIS DRAFT - AWAITING SALES OWNER INPUT`: marketing-side draft prepared; sales owner input is required before execution.
  - `HOLD - STOP OR ESCALATE`: Stage 2 `UNTRUSTED`, Kotler separation caution recommends keeping current stage, or root cause belongs in Chain C1/C2.
- **Readiness verdict precedence** (apply in this order and select exactly one): (1) `HOLD - STOP OR ESCALATE` if Stage 2 is `UNTRUSTED`, the Kotler caution stops the run, or the root cause belongs in Chain C1/C2; (2) otherwise `HYPOTHESIS DRAFT - AWAITING SALES OWNER INPUT` if sales owner input is missing in Mode A, or `HYPOTHESIS DRAFT - AWAITING FIELD-SALES AGREEMENT` if field-sales input is missing in Mode B, even if Step 5 will later be required; (3) otherwise `READY FOR EXECUTIVE SIGN-OFF (ONE-PAGE-MEMO + BOSS-AGREEMENT-KIT)` if a Step 5 trigger is true; (4) otherwise `READY FOR STAGE 6 / FIELD DEPLOYMENT`.

Credit: Kotler, Rackham and Krishnaswamy (2006), "Ending the War Between Sales and Marketing", Harvard Business Review (R0607E); Forrester B2B Revenue Waterfall principles (2021); Japanese corporate revenue-handoff practice (2019); the library Corporate Production Layer v1.0.0 (2026-12-28).
<!-- END OUTPUT SPEC -->

## F4 Stop-and-ask and escalation gates
- **Stage 2 UNTRUSTED (Mode A)**: hard stop. Do not run Mode A until `funnel-measurement-trust-check` reaches `TRUSTED` or `PROVISIONAL`.
- **Marketing-only definition attempt (Mode A)**: stop and request sales owner input. Never let marketing lock MQL/SAL/SQL definitions unilaterally; label any preliminary draft explicitly as `HYPOTHESIS DRAFT - AWAITING SALES OWNER INPUT`.
- **Pure operational/routing break with existing agreed definitions (Mode A)**: stop and stay in `landing-page-conversion-diagnosis` Branch C; do not run Stage 5H unnecessarily.
- **Kotler separation caution triggered (Mode A or Mode B)**: if the company is small, informal cooperation works, and no conflict, duplication, or dropped work exists, recommend keeping the current stage and stop.
- **Missing baseline counts, margin floors, or sales capacity data**: mark "not supplied" (要確認) and never invent numbers, conversion rates, deadlines, or lift claims.
- **Positioning, offer, or product-market fit root cause**: stop and route to Chain C1 (E1) or Chain C2 with recorded reasons only when the cause is the weak-offer or message subset of P5 (weak positioning, weak offer, or low close rate rooted in message or value proposition). A specialty, KPI, or horizon split stays in Mode A and is handled by the shared post-handoff metric and Step 5 if evaluation must change.
- **Field-sales input missing (Mode B)**: stop and request field-sales (`営業本部`) input before locking the Trade Pitch Sheet. Label any preliminary sheet `HYPOTHESIS DRAFT - AWAITING FIELD-SALES AGREEMENT`.
- **Executive authority conflict (targets, rewards, rebates, reporting lines)**: trigger Step 5 and route to `one-page-memo` + `boss-agreement-kit` + `rapid-daci-decision-roles`.
- **Live crisis interrupting alignment rollout**: fire **E2** to Chain C10, logging `paused_chain` and `paused_stage`.

## F5 Exclusions
- Never re-audits tracking, CRM sync lag, or denominator math (`funnel-measurement-trust-check`).
- Never re-diagnoses landing page copy, form friction, or raw routing mechanics (`landing-page-conversion-diagnosis` Branch C).
- Never judges one individual inquiry for delivery fit (`lead-qualification`) or relocates the funnel constraint (`constraint-closest-to-sales`).
- Never recommends, names, or requires any specific AI model, CRM, SFA, marketing automation, retail-audit, or messaging software vendor.
- Never invents funnel counts, sales objections, response-time benchmarks, or retail sell-through lift projections.
- Never replaces the named executive decider when targets, evaluation, or rebate authority must be locked.

## F6 Corporate Production Layer additions (v1.0.0)
- Unifies B2B Lead-to-Revenue Handoff (Mode A, Chain C3 Conditional Stage 5H) and B2C/FMCG Brand-to-Sales & Trade Alignment (Mode B, Chain C2/C1 execution bridge) under one shared Kotler alignment diagnosis (Step 1) and one shared executive sign-off gate (Step 5).
- Enforces two-sided SAL acceptance (silence = recorded breach), closed-list rejection/loss codes (Mode A: `R1` to `R8`, `L1` to `L5`) and closed-list field-feedback codes (Mode B: `F1` to `F6`), and post-handoff shared outcome metrics.
- Wires Step 5 directly to both `one-page-memo` (FICC persuasion structure) and `boss-agreement-kit`, plus `rapid-daci-decision-roles`, `corporate-managing-up-and-alignment`, and `decision-journal-and-kill-criteria`.
- Enforces strict model-agnostic, tool-agnostic, and anti-fabrication discipline across both modes, plus the four-condition Delivered-Sheet Gate at F9.

## F7 Output packaging
Deliver the response in Japanese for Japanese corporate users (showing stage names in both Japanese and English on first use) in three clean parts:
- ① **Plain executive summary (Japanese)**: 3 to 5 lines stating the selected mode (Mode A or Mode B), current alignment stage per side, primary leak/friction point, core agreement/metric, and readiness verdict.
- ② **Handoff Alignment Pack**: Fields 1 to 7 from F3 in exact order for the selected mode, ending with the exact F3 credit line.
- ③ **Immediate next action**: one concrete step (for example: hold the 60-minute joint marketing-sales working session to ratify the Hypothesis Draft, run Step 5 executive sign-off via `one-page-memo` and `boss-agreement-kit`, or proceed to C3 Stage 6 / pre-launch sales briefing).

## F8 Plain explanation layer (chartered)
Why this two-mode structure stops sales-marketing friction in Japanese companies:
- **原因は「人」ではなく「境界と指標の設計」**: B2Bでは「リード数」と「受注数」の間に誰も責任を持たない空白が生まれ、B2C/FMCGでは「ブランド価値」と「値引き・リベート」の間で翻訳が途切れます。まず双方の認識のズレを可視化します。
- **B2B（Mode A）は「受理（SAL）」と「差し戻しコード」が鍵**: 渡したリードに営業が期限内に受理・却下を返し、無反応を違反として記録するだけで、「質が悪い vs 追わない」の水掛け論が終わります。
- **B2C/FMCG（Mode B）は「値引きなしで小売が勝つ1枚シート」と「交換条件」が鍵**: ブランド論を商談で使える1枚のバイヤー提案に変換し、販促費の交換条件と現場フィードバックの回収コードを決めると、営業本部が動く仕組みになります。
- **決裁が必要な変更は1ページで通す**: 評価・目標・リベート権限に踏み込む場合は、感情論ではなく漏れと放置コストの事実をそろえて `one-page-memo` と `boss-agreement-kit` で経営合意を取ります。

## F9 Quality gates and Delivered-Sheet Gate
Before releasing any output, verify every gate:
- Mode A or Mode B is explicitly selected at Step 1 Intake, and both marketing and sales views are recorded separately (or marked provisional if one side is missing).
- Kotler separation caution was checked before recommending tighter integration.
- In Mode A: Stage 2 verdict is `TRUSTED` or `PROVISIONAL`; MQL/SAL/SQL criteria are observable facts (no vague "temperature"); SAL treats silence as a recorded SLA breach; rejection/loss codes form a closed list; shared headline metric sits after the handoff; zero tracking or Branch C duplication.
- In Mode B: 1-page Trade Pitch Sheet answers how the retailer/customer wins without cutting price; Brand vs. Promo Guardrail Matrix sets explicit Give-Get conditions and floor margins; Pre-launch briefing, Objection Q&A, and closed-list Field-Feedback codes (`F1` to `F6`) are complete; shared commercial outcome metric sits after handoff.
- In Step 5: executive sign-off follows the Field 5 order: `rapid-daci-decision-roles` names one decider, decision check (`strategic-decision-check` where the chain requires it), `one-page-memo`, `boss-agreement-kit` attached alongside, owner approval, then `decision-journal-and-kill-criteria`. `corporate-managing-up-and-alignment` is used for the ongoing upward alignment rhythm and is named in this gate.
- Readiness verdict follows the Field 7 precedence: HOLD, then hypothesis draft if sales or field-sales input is missing, then executive sign-off if a Step 5 trigger is true, then stage 6 or field deployment.
- In Mode B, the Trade Pitch Sheet is not locked without field-sales (`営業本部`) input.
- Zero AI model names, zero CRM/SFA/MA/retail-tool vendor names, and zero fabricated counts, deadlines, or lift figures.
- **Delivered-Sheet Gate** (whenever a 1-page visual summary or Trade Pitch Sheet PNG is produced):
  1. Visual hierarchy fits one clean sheet with readable Japanese text and zero clipping or overlap.
  2. Exact locked palette: `#FFFFFF` ground, `#111111` text, and single `#C62128` accent.
  3. Zero internal skill IDs, evidence labels, or builder commentary on the delivered sheet.
  4. **Resolved facts only / zero open unknowns on delivered sheet**: every figure, owner, deadline, and guardrail shown on a delivered sheet is resolved and verified; unresolved items stay in the working `HOLD` list until verified.
- Terminal PNG image gate (when a visual sheet is requested): the PNG exists on disk and passes visual inspection; if rendering fails, stop and report `BLOCKED/INCOMPLETE`.

## F10 Test hooks
- T1 (Mode A, Chain C3 Stage 5H happy path): `funnel-measurement-trust-check` is `TRUSTED`, `landing-page-conversion-diagnosis` Branch C finds leads stall before meetings with mutual blame ("poor quality" vs "no follow-up") -> Step 1 selects Mode A and diagnoses Undefined/Defined gap; Step 2 co-defines observable MQL/SAL/SQL + handoff context; Step 3 locks Mutual SLA with silence-as-breach and `R1` to `R8` / `L1` to `L5` codes; Step 4 sets marketing-sourced pipeline/meetings as shared metric; Field 7 hands to Stage 6 `behaviour-first-kpi-rules`.
- T2 (Mode A, Stage 2 UNTRUSTED or marketing-only input): Stage 2 verdict is `UNTRUSTED` -> F4 hard stops immediately (`HOLD - STOP OR ESCALATE`). If Stage 2 is `TRUSTED` but only marketing supplied input -> Step 2 outputs `HYPOTHESIS DRAFT - AWAITING SALES OWNER INPUT` and refuses to lock definitions unilaterally.
- T3 (Mode A, P5 positioning/offer root cause): Diagnosis reveals sales is following leads promptly with clear criteria, yet close rate collapses because the offer and message fail buyer comparison -> Field 1 and Field 7 stop Stage 5H and escalate to Chain C1 (E1) or Chain C2.
- T4 (Mode B, B2C/FMCG Brand-to-Sales and Trade Alignment): Brand marketing launches a refreshed line while field sales (`営業本部`) ignores the brand deck and demands deeper trade rebates -> Step 1 selects Mode B and diagnoses B1/B2/B3/B4 friction; Step 2B creates the 1-page Trade Pitch Sheet showing retailer category/margin win without discounting; Step 3B locks Brand-Promo Give-Get guardrails; Step 4B delivers pre-launch briefing, Objection Q&A, `F1` to `F6` field-feedback codes, and shared sell-through/listing metric; Step 5 routes promo-authority lock to `one-page-memo` + `boss-agreement-kit`.
- T5 (Kotler separation caution): Small team with informal daily coordination, zero dropped leads, and no conflict requests a heavy SLA -> Step 1 invokes Kotler caution, recommends keeping the current stage, and stops without imposing bureaucracy.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, the Field 2 Mode B buyer-facing Trade Pitch Sheet, or any delivered PNG sheet. Canonical skill slugs appear in ② only where F1, F4, F6, Field 5, or Field 7 handoff contracts require them.

## F12 Custody
Every change is saved as a new version beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs are added or changed, with zero duplicate IDs or slugs.

## Procedure
1. **Confirm entry and select mode (Step 1 Intake)**: verify whether the case is **Mode A** (B2B lead-to-meeting/deal drop inside Chain C3; confirm Stage 2 `funnel-measurement-trust-check` is `TRUSTED` or `PROVISIONAL` and a handoff trigger fired) or **Mode B** (B2C/FMCG brand-to-field-sales and trade alignment for Chain C2/C1).
2. **Run dual-side alignment diagnosis**: record marketing's and sales's descriptions separately across Kotler's four stages, check the Kotler separation caution, locate the exact leak (Mode A) or friction pattern (Mode B), and verify whether the root cause belongs in Chain C1/C2 instead.
3. **Execute Mode A (Steps 2A to 4A) or Mode B (Steps 2B to 4B)**:
   - Mode A: co-define observable Inquiry/MQL/SAL/SQL criteria, nurture return path, and handoff context fields (`SharedLeadDefinition`); draft the 9-item Mutual SLA with silence-as-breach and closed-list `R1` to `R8` / `L1` to `L5` codes (`MutualSLA`); set the shared post-handoff outcome metric, supporting measures, evaluation link, and pilot review terms (`SharedOutcomeMetric`).
   - Mode B: translate brand strategy into the 1-page buyer-facing `TradePitchSheet`; resolve brand-equity vs. price-promo/rebate tension in the `BrandPromoGuardrailAgreement` with Give-Get rules and margin floors; deliver the pre-launch briefing plan, buyer/store Objection Q&A, closed-list `F1` to `F6` field-feedback loop, and shared commercial outcome metric (`FieldEnablementAndFeedbackPack`).
4. **Evaluate Step 5 executive sign-off**: if targets, rewards, rebate/budget authority, or reporting lines change (or owners cannot agree), run Step 5 in this order: `rapid-daci-decision-roles` names one decider; decision check (`strategic-decision-check` where the chain requires it); `one-page-memo`; `boss-agreement-kit` attached alongside, with `corporate-managing-up-and-alignment` for the ongoing upward alignment rhythm; owner approval; then `decision-journal-and-kill-criteria` only after that approval is recorded.
5. **Verify F9 quality gates and package output**: confirm zero invented numbers, zero model/vendor names, zero em dashes or horizontal bars, and emit ①, ② (Fields 1 to 7 + exact F3 credit line), and ③.

## Changelog
- v1.0.3 (2026-12-29): Added a cross-reference to the optional One-Page Internal Decision Sheet in `boss-agreement-kit` v1.0.4, for a buyer-side contact who carries a proposal into an internal decision meeting the team does not attend. No rule is duplicated here.
