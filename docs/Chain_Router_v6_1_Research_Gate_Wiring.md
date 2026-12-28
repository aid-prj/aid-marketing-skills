# Chain Router v6.1 Research Gate Wiring (Additive Addendum to Router v6)

**Document:** Chain_Router_v6_1_Research_Gate_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace
**Type:** Additive addendum. Router v6 is not edited by this document. A parallel change that patches C13 to C15 inside v6 can land without conflict, because every rule here is written as an insertion in front of a named v6 stage or router step.
**Locked design rule (carried from v6):** Chain 1 is the default chain. Every other problem spectrum gets its own pre-built chain, so the Marketer routes an incoming problem to one existing chain and never builds a chain from scratch.
**Locked tagline:** 作業をAIに、時間を戦略に。

## 0. Purpose and standing rule

Standing research-gate rule (2026-12-28): every decision-making AID skill (strategy, pricing, offer, channel, positioning, chain routing) must declare mandatory Required Evidence Inputs and pass decision-research-readiness-gate; if required evidence is missing or stale, the skill must halt with `HOLD: Research Required` instead of outputting a final recommendation.

Router v6 routes a case to a chain and runs that chain stage by stage, but it contains no reference to decision-research-readiness-gate and no `HOLD: Research Required` stop. This addendum wires the gate into the router and into every chain C1 to C21 at stage level, so that a decision stage never produces a confident recommendation on missing or stale evidence. On thin evidence the chain stops, names the missing evidence, and routes to research.

### 0.1 Sources inspected

| Source | Ref | What was read |
|---|---|---|
| Router v6 | aid-marketing-skills main, docs/Marketer_Problem_Spectrum_Chain_Router_v6.md (landed with PR #29) | Full text: R0 to R8, routing rows, RouteRecord, E1 to E17, C1 to C21 stage lists, contract schema, Section 10 skill status |
| decision-research-readiness-gate v1.0.0 | aid-marketing-skills main (landed with PR #30) | Required Evidence Inputs of the gate, binary GO / HOLD rule, default recency rules, Evidence Brief parts (a) to (d), wiring contract |
| Required Evidence Inputs of 306 marketing decision skills | aid-marketing-skills PR #31 branch feat/required-evidence-inputs-decision-skills-20261228 | The `## Required Evidence Inputs` section of every gated skill named in Sections 3 and 4 below |
| Required Evidence Inputs added on main after PR #31 branched | aid-marketing-skills main (landed with PR #32) | Sections of japanese-note-channel, japanese-x-channel, publishing-qa, x-hook-and-post-scorer-ja, and the social image packet skill |
| aid-skills decision skills | aid-skills main (landed with aid-skills PR #6) | Required Evidence Inputs of aid-reply-and-warm-list-ops, aid-strategy-calendar-orchestration, meta-process-rebuild v1.1.0, skill-lifecycle-and-wiring v1.0.1, take-the-good-part; 15 other aid-skills are craft or QC skills with no gate |
| Decision Skill Evidence Gate Audit (2026-12-28) | aid-marketing-skills PR #31 branch, docs/Decision_Skill_Evidence_Gate_Audit_2026-12-28.md | Bucket A and Bucket C assignment per skill; counts 306 gated marketing skills and 5 gated aid-skills |

### 0.2 Merge-order dependency

This addendum depends on three pull requests and must merge only after all three:

1. **PR #29** (Router v6 with Chains C16 to C21), because the addendum refers to v6 stages, rows, and contracts by their v6 numbers.
2. **PR #30** (decision-research-readiness-gate v1.0.0), because every G0 check runs that skill.
3. **PR #31** (Required Evidence Inputs for 306 marketing decision skills), because the stage evidence lists in Section 4 are drawn from those sections.

At inspection on 2026-12-29 (JST), PR #29 and PR #30 were merged to main and PR #31 was still open. Until PR #31 merges, a gated skill on main may not yet carry its `## Required Evidence Inputs` section; in that case the gate builds a provisional list under its own rule and marks it `【要確認】`.

Merge note for the reviewer of PR #31: that branch was cut from main bab4fc3, before PR #28, PR #29, PR #30, and PR #32 landed. Against current main its diff shows deletions of files those merges added (including Router v6 and decision-research-readiness-gate) and older versions of front-door-triage (v0.3.4 against v0.3.5 on main) and one-page-memo (v1.0.6 against v1.0.8 on main). PR #31 should be updated onto current main before it merges, so that the gate skill, Router v6, and the newer skill versions are kept.

## 1. Wiring rules

1. **G0 before every decision stage.** A decision stage is a chain stage that commits a strategy, pricing, offer, channel, positioning, portfolio, organization or capability design, budget, or routing choice. Directly before each decision stage, the chain runs a stage-level **G0 Research Readiness** check: decision-research-readiness-gate v1.0.0, loaded with the decision statement, the Required Evidence Inputs of the stage's decision skill or skills, the evidence inventory with source and date for each item, and the run date.
2. **Stage numbers do not change.** G0 is a check placed in front of an existing stage, labelled G0 before the v6 stage number (for example "G0 before C8 Stage 3"). No v6 stage is renumbered, removed, or rewritten.
3. **Binary verdict.** G0 returns `GO` or `HOLD: Research Required`. There is no third verdict. On GO the stage runs. On HOLD the stage does not run, and the HOLD propagation contract in Section 5 applies.
4. **Evidence comes from the skill, not from memory.** Each G0 check uses the Required Evidence Inputs declared by the stage's own gated skill, with each item's source type and recency rule. Where a decision skill declares none, the gate builds a provisional list from its default recency rules and marks it `【要確認】`.
5. **Craft and QC stages are not gated by G0.** Editing, formatting, rendering, visual QA, disclosure checks, and reader simulation stages keep their own v6 verdicts (PASS, FIX, HOLD of that stage). Those stage HOLDs are quality holds, not research holds, and are not converted into `HOLD: Research Required`.
6. **Crisis first still holds.** A live incident routes to C10 at R1 and Row 1 even when facts are thin. The research gate never delays C10 stabilization. Inside C10, the public statement stage is gated on the incident fact base (Section 4, C10).
7. **Intake and research are different returns.** INTAKE FIRST (Row 3) collects the case facts needed to route. `HOLD: Research Required` collects the evidence a specific decision stage needs before its recommendation. A HOLD does not restart routing unless the research changes the problem itself.
8. **Human decisions stay human.** G0 decides only whether evidence is sufficient. Owner approval, budget commitment, price changes, and public statements remain owner decisions.
9. **Model-agnostic and tool-agnostic.** G0 works with whatever dated sources the marketer can open (internal records, official platform pages, buyer documents) and names no AI model or vendor tool.

## 2. Router-level gate: R1 to R4 triage is a chain-routing decision

The router's triage steps R1 to R4 decide the crisis status, the problem domain, whether facts are too thin, and the binding level. R7 then selects the chain. Together they are a chain-routing decision, so they are gated.

### 2.1 Placement

- **G0-R, router research readiness check:** runs after R4 (diagnostic lens) and before R5, R6, and R7. It runs decision-research-readiness-gate v1.0.0 with the routing decision statement ("which route word or chain does this case take"), the Required Evidence Inputs of front-door-triage, and the R0 to R4 record as the evidence inventory.
- **Exceptions that run before G0-R and are not held by it:** R1 live crisis (Row 1, C10 immediately), and R3 thin facts already routed to INTAKE FIRST (Row 3). A case held at INTAKE FIRST passes G0-R when its returned facts re-enter R3 and reach R4.
- **Row 2A solo and dual-role overload:** G0-R still runs, but only the capacity inputs (item 3 of the routing list) can hold the Stage 0S entry; missing strategy evidence does not hold a capacity triage whose purpose is to cut load.

### 2.2 Required Evidence Inputs for routing (front-door-triage, `## Required Evidence Inputs`)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified intake facts and current business bottleneck: documented team goal, current funnel or operational numbers, confirmed constraints | Intake records (corporate-marketing-intake fact sheet or requester records) | Dated within 30 days |
| 2 | Evidence state of prerequisite upstream steps: which upstream diagnosis, research, or strategy outputs exist (with dates) and which are missing | Upstream artifact inventory | Current cycle |
| 3 | Available team capacity, timeline, and budget envelope: hours, skill availability, deadlines, spend limits | Team plan, calendar, budget record | Dated within 30 days |
| 4 | Explicit success criterion for the routed engagement: agreed deliverable, decision owner, definition of done | Requester brief or owner statement | Current cycle |

Supporting routing skills carry the same routing list (cynefin-problem-routing, corporate-marketing-intake, solo-marketer-capacity-triage) or the decision list (problem-framing: fact base within 60 days, named decision owners, at least two alternatives with dated evidence, pre-committed kill criteria). constraint-closest-to-sales, used at R4, carries the strategy list in Section 3.1 (S1).

### 2.3 Router-level HOLD routing row

The row below is added to the Section 2.3 routing table of v6 as a check that runs at G0-R. It takes no existing row number, so every verified reference to Rows 1 to 14, 2A, 6A, and 10A to 10I stays valid.

| Row | Condition | Route |
|---|---|---|
| H (new, checked at G0-R after R4 and before Rows 2 to 14, except Row 1 crisis and Row 3 INTAKE FIRST, which are settled earlier) | G0-R returns `HOLD: Research Required` because a routing evidence input is MISSING or STALE, or a critical unknown could change the route | **HOLD: Research Required**. Route to research, not to a guess. No chain is selected. The RouteRecord carries route_decision HOLD and the HoldPacket (Section 5). Research returns re-enter at G0-R |

Tie-break rules for Row H:
- Row H never overrides Row 1. A live crisis goes to C10.
- Row H is checked after Row 3. A case already sent to INTAKE FIRST stays there until its facts return.
- Row H never falls through to Row 14 (C1 default) as a substitute for missing evidence. Sending an under-evidenced case to C1 is allowed only when the evidence shows the root problem is unclear, not when the evidence is absent.
- On GO at G0-R, routing continues through R5 to R8 unchanged.

### 2.4 RouteRecord additions (additive fields)

~~~
RouteRecord (v6.1 additions; all v6 fields unchanged)
  research_gate_verdict: GO | HOLD: Research Required | NOT RUN (crisis or intake exception)
  research_gate_brief: Evidence Brief parts (a) to (d) from decision-research-readiness-gate | none
  hold_packet: HoldPacket (Section 5.2) | none
  route_decision: adds HOLD: Research Required to the v6 values
~~~

## 3. Evidence input catalogue

Each list below is copied from the `## Required Evidence Inputs` section of the named skill. Stage tables in Section 4 refer to these lists by code.

### 3.1 Strategy, decision, and routing lists

**S1 Strategy list** (ficc-strategy-quadrant v1.3.11, kernel-of-strategy v0.1.7, playing-to-win v0.5.2, strategic-decision-check v0.1.5, constraint-closest-to-sales v0.4.8, current-reality-tree v1.0.1, working-backwards v0.1.6, scenario-planning v1.2.2, marketing-leader-advisory-brief v1.0.1)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified core-business performance and constraint diagnosis | Internal financial and CRM systems: revenue, margin, retention, operational bottleneck | Last 4 quarters |
| 2 | Evidence-backed market and competitive landscape | Dated customer demand signals, competitor positioning, structural industry shifts | Dated within 6 months |
| 3 | Validated internal capabilities and resource inventory | Audit of repeatable strengths, cash and headcount limits, execution capacity | Dated within 90 days |
| 4 | Explicit strategic objective, horizon, and trade-off constraints | Confirmed leadership goals, risk tolerance, non-negotiable boundaries | Current planning cycle |

**S2 Decision and commitment list** (proact-decision-making v0.1.5, rapid-daci-decision-roles v0.1.6, boss-agreement-kit v1.0.3, decision-journal-and-kill-criteria v1.0.1, problem-framing v0.1.3)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified fact base on the problem or proposal | Primary financial, operational, or customer data | Dated within 60 days |
| 2 | Named decision owners, stakeholders, and veto holders | Confirmed list of who recommends, agrees, executes, and approves | Current cycle |
| 3 | Explicit alternatives and downside or risk evidence | At least two concrete options with dated cost, timeline, and failure-mode evidence | Current cycle |
| 4 | Pre-committed kill criteria and review milestones | Measurable indicators and review dates | Current cycle |

**S3 Routing list** (front-door-triage, cynefin-problem-routing v1.0.3, corporate-marketing-intake v1.0.6, solo-marketer-capacity-triage v1.0.5, workflow-media v0.3.4, workflow-iteration v0.4.4): see Section 2.2.

### 3.2 Positioning, brand, and purpose lists

**P1 Positioning list** (obviously-awesome-positioning v0.2.6, positioning-conflict-resolution v1.0.2, positioning-statement v1.5.4, value-proposition-canvas v0.1.7, repositioning-the-competition v0.1.5)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified customer-voice and win-loss evidence | Primary customer interviews, win-loss notes, switch interviews | Dated within 6 months |
| 2 | Named competitive alternatives list | Actual alternatives buyers consider, including non-consumption and DIY | Dated within 90 days |
| 3 | Substantiated capability and proof points | Verified product or service attributes, operational metrics, third-party proof | Dated within 6 months |
| 4 | Target segment and category frame definition | Target buyer profile, category entry context, current brand perception baseline | Dated within 6 months |

**P2 Brand portfolio list** (brand-holotype v1.21.4, brand-relationship-spectrum v0.1.5)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Parent brand equity and association baseline | Brand tracking, customer survey, or qualitative association data | Dated within 12 months |
| 2 | Target extension category and buyer-fit evidence | Category demand, buyer overlap, competitive intensity | Dated within 6 months |
| 3 | Portfolio revenue, margin, and cannibalization data | Internal sales records by SKU or brand line | Last 4 quarters |
| 4 | Operational and trademark or naming constraints | Legal availability, channel-partner requirements, resource capacity | Dated within 90 days |

**P3 Purpose and internal brand list** (brand-purpose-and-vision-design v1.0.2, purpose-penetration-program-design v1.0.1, employer-brand-and-recruiting-story v1.0.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified organizational history and lived proof points | Internal leadership and employee interviews, operational records, customer outcomes | Dated within 6 months |
| 2 | Customer and stakeholder perception gap evidence | Customer feedback, media or review sentiment, employee survey data | Dated within 12 months |
| 3 | Category narrative and cultural context audit | Dated scan of rival brand claims, industry cliches, market and cultural shifts | Dated within 6 months |
| 4 | Commercial and governance alignment constraints | Business objectives, executive sponsors, non-negotiable brand or regulatory boundaries | Current planning cycle |

### 3.3 Pricing and offer lists

**R1 Pricing list** (value-based-pricing-evc v0.1.5, monetizing-innovation v0.1.6, price-waterfall v0.1.7, single-item-and-bundle-pricing v1.0.2, two-stage-price-tiered-lineup v1.0.2, van-westendorp-price-sensitivity v0.1.8)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified unit cost and margin floor | Internal accounting, cost or delivery-time ledger, service cost sheet | Dated within 90 days |
| 2 | Willingness-to-pay and buyer budget signals | Customer interviews, win-loss pricing feedback, quote acceptance logs, price-sensitivity survey | Dated within 6 months |
| 3 | Dated competitor price and package benchmarks | At least 3 named competitive alternatives: public price pages, quotes, or listings | Dated within 60 days |
| 4 | Current realized price and discount or leakage baseline | Billing records: invoiced revenue, net realized price, discount history | Last 1 to 4 quarters |

**R2 Offer and package list** (good-better-best-tiering v0.3.4, quote-and-proposal-audit v0.1.10)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Target buyer problem and purchase-trigger evidence | Buyer interviews, inquiry transcripts, support or RFP logs | Dated within 6 months |
| 2 | Comparable package and tier benchmarks | Dated audit of rival tiers, deliverables, turnaround, add-on pricing | Dated within 60 days |
| 3 | Delivery capacity and unit-margin constraints | Internal delivery hours, fulfillment bottlenecks, minimum profitable margin | Dated within 90 days |
| 4 | Platform or commercial rules (where applicable) | Official fee schedule, package rules, category policies | Dated within 30 days |

**R3 Competitive position list** (bowmans-strategy-clock v0.1.5, dynamic-capabilities v0.1.6)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Named competitor set and current market-move records | Rivals' public offers, pricing, distribution, filings, recent launches | Dated within 90 days |
| 2 | Verified industry demand and structural trend data | Trade statistics, government or association reports, market-research series | Dated within 12 months |
| 3 | Internal company capability and performance baseline | Revenue mix, win-loss rates against named rivals, cost structure | Last 4 quarters |
| 4 | Channel, supplier, and regulatory context facts | Distributor or platform terms, supplier dependencies, legal or regulatory changes | Dated within 6 months |

### 3.4 Channel, content, budget, and funnel lists

**C1 Channel and media list** (perception-flow v0.2.15, media-choice-reach-efficiency-effectiveness v0.1.6)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Target-buyer media-presence and reach data | Audience reach, platform usage, category-buyer media habits | Dated within 6 months |
| 2 | Historical channel efficiency and effectiveness baselines | CPM, reach and frequency, incremental lift, conversion per channel | Last 2 to 4 quarters |
| 3 | Confirmed total media budget and flighting calendar | Approved spend envelope, seasonality, buying-cycle timing | Current planning cycle |
| 4 | Creative and operational production capacity | Ability to supply platform-native creative at the required cadence | Dated within 90 days |

**C2 Owned content list** (content-type-optimizer v1.0.5, hero-hub-help v0.3.6, monthly-marketing-calendar v0.3.3, weekly-social-content-loop v0.2.1, sns-pr-program-design v1.0.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified audience content consumption and search or topic demand | Analytics, search or social topic data, customer questions, reader feedback | Dated within 90 days |
| 2 | Baseline owned-channel performance and conversion bridge | Reach, engagement, click-through, inquiry conversion by format | Last 90 days |
| 3 | Competitor and whitespace content audit | Dated scan of rival formats, topics, underserved buyer questions | Dated within 60 days |
| 4 | Team editorial capacity and governance constraints | Weekly production hours, expert availability, approval timelines | Dated within 60 days |

**C3 Budget and investment list** (objective-and-task-budgeting v0.1.6, investment-memo v0.1.5)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified historical acquisition cost and payback data | Accounting, ad-platform, CRM cohort records: CAC, margin, LTV or payback | Last 2 to 4 quarters |
| 2 | Confirmed budget ceiling and financial targets | Approved financial plan, margin floor, cash limit, hurdle rate | Current fiscal period |
| 3 | Channel-level marginal response or baseline conversion rates | Measured conversion, lead-to-close, spend-response history per channel | Dated within 90 days |
| 4 | Fixed versus variable capacity constraints | Headcount, partner or vendor fees, fulfillment limits | Dated within 90 days |

**C4 Brief and account list** (account-planning v0.1.6)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified ideal-customer fit and disqualification criteria | CRM win-loss and delivery-margin records | Last 4 quarters |
| 2 | Actual buyer inquiry, RFP, or negotiation facts | Buyer requirements, budget, timeline, decision roles, written objections | Current deal or last 90 days |
| 3 | Confirmed delivery capacity, scope boundaries, and floor terms | Team bandwidth, minimum acceptable price or margin, legal or SLA terms | Dated within 60 days |
| 4 | Sales-to-marketing handoff and SLA baseline | Lead response time, qualification conversion, pipeline-stage definitions | Last 90 days |

**F1 Page and funnel diagnosis list** (landing-page-conversion-diagnosis v1.0.3, landing-page-section-blueprint v1.0.3)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified funnel and page-level analytics baseline | Traffic sources, bounce and scroll depth, form start to submit, lead to close | Last 30 to 90 days |
| 2 | Qualitative visitor-friction evidence | Session recordings, heatmaps, inquiry transcripts, user testing | Dated within 90 days |
| 3 | Traffic-message match audit | Upstream ad copy, search queries, or referral posts beside the live page | Checked within 30 days |
| 4 | Technical and follow-up speed baseline | Mobile load speed, form error logs, inquiry response-time SLA | Checked within 30 days |

**F2 Measurement trust list** (funnel-measurement-trust-check v1.0.4)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified raw metric definitions and data-source lineage | Formulas, tracking systems, attribution windows | Checked within 30 days |
| 2 | Dated historical time-series across funnel stages | Multi-period data, 3 to 12 months, by channel or cohort, reconciled with finance or CRM | At least 3 to 12 months |
| 3 | Data-trust and measurement-gap audit | Tracking blind spots, missing offline conversions, filtering status, sample limits | Checked within 30 days |
| 4 | Business North Star and decision-owner linkage | Commercial goal and lever owners | Current planning cycle |

**F3 Experiment design list** (ab-testing v0.1.8)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified baseline metric distribution and variance | Historical outcome series, mean, standard deviation, seasonality | Last 90 days or more |
| 2 | Minimum detectable effect and business materiality threshold | Smallest lift that changes the spend or product decision | Current cycle |
| 3 | Randomization unit, traffic volume, and contamination check | Eligible sample size, cluster or geo structure, spillover risks | Checked within 30 days |
| 4 | Data-pipeline and instrumentation integrity | Event logging, holdout isolation, A/A or pre-period balance | Checked within 30 days |

**V1 Validation list** (discovery-synthesis-and-validation v1.0.2, validate-before-building v1.0.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Decision question and falsifiable hypotheses | Documented decision and criteria for evidence that would change it | Current cycle |
| 2 | Verified participant recruitment criteria and sample frame | Screening rules, customer and non-customer lists, minimum sample | Dated within 30 days |
| 3 | Existing internal behavioral and feedback baseline | Prior interviews, support tickets, churn notes, usage logs | Dated within 6 months |
| 4 | Research ethics, consent, and privacy compliance rules | Consent wording, recording permissions, data-handling rules | Current policy |

### 3.5 Retention, crisis, organization, and publishing lists

**T1 Retention list** (churn-cause-diagnosis v1.0.2, three-part-retention-loop v1.0.2, client-health-monitoring v0.2.3, renewals-and-expansion v0.1.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified cohort retention and churn-rate baseline | CRM or billing cohort curves by segment | Last 4 quarters |
| 2 | Primary churn-cause and exit or win-back evidence | Cancellation interviews, support tickets, NPS verbatims, account reviews | Dated within 6 months |
| 3 | Customer lifetime value and incentive economics | Gross margin per retained customer, allowable reward budget | Dated within 90 days |
| 4 | Active lifecycle touchpoint and consent status | Deliverability, opt-in consent records, onboarding or renewal cadence | Checked within 30 days |

**K1 Crisis statement list** (corporate-crisis-communication v1.0.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Verified chronological incident fact base | Timestamped logs, screenshots, customer reports, operational records | Live, updated within hours |
| 2 | Legal, regulatory, and contractual obligation check | Disclosure deadlines, liability boundaries, compliance guidance | Current incident |
| 3 | Stakeholder impact and channel-spread assessment | Affected customers, active public or media threads, sentiment trajectory | Live, dated today |
| 4 | Approved escalation chain and spokesperson authority | Incident commander, sign-off path, official response channels | Current policy |

**O1 Organization and capability list** (marketing-ai-adoption-readiness v1.0.3, corporate-ai-marketing-guidelines v1.0.4, marketing-capability-maturity-assessment v1.0.2, marketing-organization-operating-model-design v1.0.2, brand-management-role-and-process-design v1.0.2, capability-curriculum-design v1.0.2)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Current org structure, roles, and workload baseline | Headcount, role charters, decision-rights map, time-allocation audit | Dated within 90 days |
| 2 | Skill-maturity and capability-gap diagnosis | Self-assessments, manager evaluations, work-sample audits | Dated within 6 months |
| 3 | Business strategy and marketing-mandate alignment | 12-month commercial priorities, executive expectations, budget and hiring constraints | Current fiscal year |
| 4 | Existing workflow, tooling, and governance inventory | Approval paths, partner contracts, policy or compliance requirements | Dated within 90 days |

**Q1 Publishing disposition list** (x-hook-and-post-scorer-ja v1.0.1, on main)

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Submitted draft post or thread with source claim sheet | Exact draft text plus verified source facts behind every number or comparison | Current release candidate |
| 2 | Active voice and channel contract | Locked audience, register, and link-placement rule | Current cycle |
| 3 | Optional dated past-post history | Past-post metrics, only if historical comparison is requested | Dated within 90 days, otherwise editorial-only fallback |

### 3.6 Provisional lists for decision stages whose skill declares no Required Evidence Inputs

Some decision stages in C16 to C21 use skills that were added after PR #31 branched and declare no `## Required Evidence Inputs` section. For these, decision-research-readiness-gate builds a provisional list from its default recency rules and marks it `【要確認】`. The provisional lists below follow that rule and the evidence discipline written in each skill.

**X1 Owned-media platform decision (provisional, 【要確認】)** for owned-media-platform-selection-ja v1.0.0 and owned-media-list-hygiene-and-kill-audit-ja v1.0.1

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Current channels, platform dependence, and owned assets | C18 Stage 0 entry facts; channel analytics | Latest recorded value for this case |
| 2 | Platform facts: fees, newsletter ownership, localization, deliverability support | The platform's own page or a dated record of it | Skill rule: a fact older than 90 days is re-checked; gate default for platform fees: within 30 days. The stricter rule applies |
| 3 | Operator time per week, budget, and send approver | C18 Stage 0 entry facts; owner statement | Latest version for this case |
| 4 | Owner policy or standing decision on platforms | Latest recorded owner decision | Latest recorded decision supersedes earlier ones |
| 5 | For the monthly kill audit: real metrics and time logs for the audit month | List and hub analytics, time log | Current audit month |

**X2 Landing page offer and message decision (provisional, 【要確認】)** for b2b-landing-page-wireframe-and-copy-ja v1.0.1 and landing-page-cro-and-design-qa-ja v1.0.0

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Current page, desktop and mobile views, traffic source, single conversion job | C17 Stage 0 entry facts | Current page state, captured for this case |
| 2 | Page-level analytics baseline and inquiry or signup numbers | Page analytics, CRM | Last 30 to 90 days (F1 item 1) |
| 3 | Proof receipts for any claim on the page | Verified receipt or live output excerpt | Dated source; undated is treated as stale |
| 4 | Buyer or visitor friction evidence | Inquiry transcripts, user testing, recordings | Dated within 90 days (F1 item 2) |

**X3 Memo recommendation framing (provisional, 【要確認】)** for one-page-memo v1.0.8

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | The decision asked and the approver role | C16 Stage 0 entry facts | Latest version for this submission |
| 2 | Figures behind the ask, each with source and date | Internal records, upstream chain outputs | Dated within 60 days (S2 item 1) |
| 3 | Upstream decision record the memo argues for | Locked StrategyDecisionRecord or owning-chain exit | Current cycle |

**X4 Proof track decision (provisional, 【要確認】)** for receipt-library-curation-and-packaging-ja v1.0.2

| # | Required input | Source | Recency rule |
|---|---|---|---|
| 1 | Track A: verbatim baseline and structured run logs; or Track B: verified before and after records | C20 Stage 0 entry facts | Dated run or case record |
| 2 | Track B: publication permission and anonymization clearance | Customer permission record | Current for this case |
| 3 | Date, input scenario, and constraints of the proof | Run or case metadata | Dated record |

## 4. Stage-level G0 wiring for Chains C1 to C21

Each entry names the v6 stage, the decision type, the gated skill or skills, and the evidence list code from Section 3. G0 runs directly before the named stage. Conditional stages are gated only when they run.

### Chain 1 (Default): Root-Problem to Strategy and Decision
- **G0 before Stage 0S (conditional, chain routing):** solo-marketer-capacity-triage decides the stop-doing list and the onward route. List S3.
- **G0 before Stage 0, root-problem diagnosis (strategy):** current-reality-tree and the Stage 0 diagnosis skills. List S1.
- **G0 before Stage 1, strategy and decision construction (strategy):** ficc-strategy-quadrant (mandatory first), kernel-of-strategy, playing-to-win. List S1. The decision build with proact-decision-making and rapid-daci-decision-roles adds List S2.
- **G0 before Stage 2, pre-commitment quality gate (strategy commitment):** strategic-decision-check. List S1, plus List S2 for the Commitment Record.
- Not gated: Pre-Stage 0 evidence intake and the Market Reality Bridge gather evidence; the post-decision feedback loop reads results (its iteration decision is gated in C11).

### Chain 2: Brand Positioning, Architecture and Differentiation Rebuild
- **G0 before Stage 4, positioning choice (positioning):** obviously-awesome-positioning, positioning-conflict-resolution. List P1.
- **G0 before Stage 5, brand definition (positioning):** brand-holotype. List P2. positioning-statement adds List P1.
- **G0 before Stage 6, architecture (conditional, portfolio):** brand-relationship-spectrum. List P2.
- **G0 before Stage 8, decision and commitment (strategy commitment):** proact-decision-making, rapid-daci-decision-roles, strategic-decision-check, boss-agreement-kit. Lists S2 and S1.

### Chain 3: Funnel, Growth and Conversion Bottleneck Fix
- **G0 before Stage 2, measurement-trust gate (diagnosis that decides whether the funnel can be judged):** funnel-measurement-trust-check. List F2.
- **G0 before Stage 5, branch by binding level (chain routing and offer or page diagnosis):** landing-page-conversion-diagnosis for the page branch. List F1. A branch to C8 or C1 is a routing choice and uses List S3.
- **G0 before Stage 7, fix design (offer and page):** landing-page-section-blueprint. List F1.
- **G0 before Stage 9, test design (experiment decision):** ab-testing. List F3.

### Chain 4: New Product, Category and Market Entry Launch
- **G0 before Stage 1, entry and framing (strategy):** working-backwards. List S1.
- **G0 before Stage 3, discovery synthesis and validation (offer go or kill):** discovery-synthesis-and-validation. List V1.
- **G0 before Stage 4, offer and price before build (offer and pricing):** monetizing-innovation. List R1. value-proposition-canvas adds List P1.
- **G0 before Stage 5, validation (offer go or kill):** validate-before-building. List V1.
- **G0 before Stage 6, economics (investment):** investment-memo. List C3.
- **G0 before Stage 8, decision and commitment (strategy commitment):** Lists S2 and S1.

### Chain 5: Campaign, Creative and Media Execution
- **G0 before Stage 2, brief (offer and audience framing):** account-planning as the governing communication brief. List C4.
- **G0 before Stage 3, plan layer (channel intent):** perception-flow. List C1.
- **G0 before Stage 7, budget, then media (budget and channel):** objective-and-task-budgeting (List C3), media-choice-reach-efficiency-effectiveness (List C1), workflow-media (List S3).
- Not gated: creative, production, and the social execution output suite are craft and QC stages.

### Chain 6: Owned Content, SEO/GEO and Organic Distribution Engine
- **G0 before Stage 2, content architecture (channel and format):** content-type-optimizer, hero-hub-help. List C2.
- **G0 before Stage 4, calendar (channel slotting):** monthly-marketing-calendar. List C2.
- **G0 before Stage 9, distribution (channel):** japanese-x-channel and weekly-social-content-loop. List C2 for the weekly slot plan. The japanese-x-channel section on main requires a finished source article or verified claim sheet current to the release candidate, the active voice and channel policy contract, and dated primary sources for every figure used in a hook.
- Not gated: writing, editing, and checks are craft and QC stages.

### Chain 7: Retention, Churn and Customer Expansion
- **G0 before Stage 2, who is leaving (portfolio view of accounts):** client-health-monitoring. List T1.
- **G0 before Stage 3, why they leave (retention diagnosis):** churn-cause-diagnosis. List T1.
- **G0 before Stage 6, retention and expansion design (offer):** three-part-retention-loop, renewals-and-expansion. List T1.
- **G0 before Stage 7, decision and risk gate (strategy commitment):** proact-decision-making, strategic-decision-check. Lists S2 and S1.

### Chain 8: Pricing, Commercial Offer and Revenue Economics
- **G0 before Stage 3, value and willingness to pay (pricing):** value-based-pricing-evc, and van-westendorp-price-sensitivity or price-elasticity-and-thresholds when used. List R1. The Thin-Data Pricing Fallback Protocol stays in place; when its Bounded Evidence Request is still open at G0, the verdict is `HOLD: Research Required` and the request becomes the research_task.
- **G0 before Stage 4, offer structure (offer):** good-better-best-tiering (List R2), single-item-and-bundle-pricing and two-stage-price-tiered-lineup (List R1).
- **G0 before Stage 5, position check (positioning):** bowmans-strategy-clock. List R3.
- **G0 before Stage 7, decision build (pricing commitment):** proact-decision-making, rapid-daci-decision-roles. List S2.

### Chain 9: Agency, Vendor, Budget and Proposal Audit
- **G0 before Stage 1, proposal check (offer audit):** quote-and-proposal-audit. List R2.
- **G0 before Stage 3, budget check (budget):** objective-and-task-budgeting, investment-memo. List C3.
- **G0 before Stage 5, roles and mandate lock (commitment):** rapid-daci-decision-roles, boss-agreement-kit. List S2.
- **G0 before Stage 7, decision quality (commitment):** strategic-decision-check. List S1.

### Chain 10: Incident, Crisis and Competitive Threat Response
- **Crisis entry is not held.** Stage 1 classification and Stage 2 fact base run immediately, as v6 requires.
- **G0 before Stage 4, stabilise and statement (public commitment):** corporate-crisis-communication. List K1. If the incident fact base is not yet verified, the public statement is held with `HOLD: Research Required` while internal stabilization continues.
- **G0 before Stage 6, competitive threat branch (strategy and positioning):** dynamic-capabilities (List R3), scenario-planning (List S1), repositioning-the-competition (List P1).

### Chain 11: Measurement, Reporting and Iteration
- **G0 before Stage 6, decide the change (strategy or iteration decision):** workflow-iteration. List S3. The decision-journal-and-kill-criteria Review Record at Stage 5 supplies the locked prediction and kill criteria as evidence.

### Chain 12: Marketing AI Adoption, Governance and Output Quality
- **G0 before Stage 1, adoption readiness (strategy):** marketing-ai-adoption-readiness. List O1.
- **G0 before Stage 2, governance and guidelines (strategy):** corporate-ai-marketing-guidelines. List O1.
- **G0 before Stage 3, governance mandate lock (commitment):** rapid-daci-decision-roles, boss-agreement-kit. List S2.
- **Living-Chain Refresh Protocol, step 3 Trigger (skill lifecycle decision):** skill updates follow skill-lifecycle-and-wiring v1.0.1 (updated from v1.0.0 cited in v6) and meta-process-rebuild v1.1.0 Step 0. Both now carry Required Evidence Inputs. skill-lifecycle-and-wiring v1.0.1 requires: verified skill-overlap and uniqueness audit (checked today); real-job usage and execution-log evidence (last 30 days for retirement audits); verified workflow and chain wiring map (checked today); cold-test and quality-gate pass record (current version). meta-process-rebuild v1.1.0 requires: verified inventory of existing skills across both repositories (checked today); primary failure or thin-output evidence (dated within 30 days); confirmed mission, target audience, and deliverable contract (current cycle); downstream workflow and dependency impact check (checked today). A skill build, update, or retirement decision in the refresh returns `HOLD: Research Required` when any of these is missing or stale.

### Chain 13: Internal Brand, Purpose Alignment and Organizational Penetration
- **G0 before Stage 1, alignment diagnosis (positioning, internal):** internal-brand-alignment-diagnosis. Its declared list is the brand equity list: primary brand-perception or tracking metrics (dated within 12 months); behavioral penetration and repeat-purchase data (last 4 quarters); category entry points and competitive mental-availability benchmarks (dated within 12 months); distinctive brand asset inventory and usage record (dated within 6 months). The internal purpose, department mission, and employee understanding facts named in the C13 entry are added to the inventory.
- **G0 before Stage 2, purpose design (positioning, internal):** brand-purpose-and-vision-design. List P3.
- **G0 before Stage 5, penetration program (strategy):** purpose-penetration-program-design. List P3.

### Chain 14: Marketing Organization, Brand Management System and Leader Advisory
- **G0 before Stage 1, maturity assessment (chain routing between C14 and C15):** marketing-capability-maturity-assessment. List O1.
- **G0 before Stage 2, operating model (organization design):** marketing-organization-operating-model-design. List O1.
- **G0 before Stage 3, brand management system (organization design):** brand-management-role-and-process-design. List O1.
- **G0 before Stage 4, leader advisory (strategy):** marketing-leader-advisory-brief. List S1.
- **G0 before Stage 6, decision and commitment (commitment):** rapid-daci-decision-roles, boss-agreement-kit. List S2.

### Chain 15: Marketing Capability Building and Training Program Design
- **G0 before Stage 1, shared entry (chain routing between C14 and C15):** marketing-capability-maturity-assessment. List O1. A case arriving from C14 Stage 1 reuses the C14 G0 verdict when the evidence inventory is unchanged.
- **G0 before Stage 2, curriculum (capability design):** capability-curriculum-design. List O1.
- **G0 before Stage 4, topic modules (conditional):** sns-pr-program-design (List C2), employer-brand-and-recruiting-story (List P3).

### Chain 16: Executive Memo and Deck Bulletproofing
- **G0 before Stage 1, memo build or lock (recommendation framing):** one-page-memo v1.0.8 declares no Required Evidence Inputs. Provisional List X3 `【要確認】`. When the memo carries a locked upstream decision record whose own G0 returned GO, that Evidence Brief is reused.
- Not gated: Stages 2 to 6 are review and QA stages with their own verdicts.

### Chain 17: B2B Landing Page Diagnosis and Trust Redesign
- **G0 before Stage 0b, baseline diagnosis (chain routing back to C3 or onward):** landing-page-cro-and-design-qa-ja declares no Required Evidence Inputs. Provisional List X2 `【要確認】`, plus List F1 page analytics.
- **G0 before Stage 1, wireframe and copy redesign (offer and message):** b2b-landing-page-wireframe-and-copy-ja declares no Required Evidence Inputs. Provisional List X2 `【要確認】`.
- Not gated: design system, QA, trust simulation, and accessibility stages are craft and QC stages.

### Chain 18: Owned Media and B2B Newsletter Launch
- **G0 before Stage 1, platform and role decision (channel):** owned-media-platform-selection-ja declares no Required Evidence Inputs. Provisional List X1 `【要確認】`. The upstream anchors it builds on (content-type-optimizer, media-choice-reach-efficiency-effectiveness, proact-decision-making) contribute Lists C2, C1, and S2.
- **G0 before Stage 7, monthly health and kill audit (continue, simplify, pause, or rollback decision):** owned-media-list-hygiene-and-kill-audit-ja declares no Required Evidence Inputs. Provisional List X1 item 5 `【要確認】`.

### Chain 19: Anti-Slop Pre-Flight Publishing
- **G0 before Stage 3, hook and post score (conditional, X or Threads; publish disposition):** x-hook-and-post-scorer-ja v1.0.1 on main. List Q1.
- Not gated: line edit, reader simulation, feed simulation, repurposing, and publishing-qa are craft and QC stages. publishing-qa carries its own Required Evidence Inputs for the final pre-publish gate and keeps its own verdict.

### Chain 20: Proof and Case-Study Packaging
- **G0 before Stage 1, receipt curation and packaging (proof track decision):** receipt-library-curation-and-packaging-ja declares no Required Evidence Inputs. Provisional List X4 `【要確認】`. Its own HOLD for missing track evidence stays; G0 runs first and returns `HOLD: Research Required` when the track evidence is missing or undated.
- Not gated: diagram gate, reader simulation, and newsletter writing are craft and QC stages.

### Chain 21: Visual Explainer and Business Manga QA
- **No stage-level decision G0.** C21 checks already-rendered diagrams or manga and makes no strategy, pricing, offer, channel, or positioning decision. Its stages keep their v6 verdicts.
- **Entry routing is gated at router level.** The choice to enter C21, or to send the case through the upstream creation bridge first, is covered by G0-R (Section 2). The v6 rule that missing rendered images hold the case at Stage 0 stays unchanged.

## 5. HOLD propagation handoff contract

### 5.1 Propagation rules

1. When any G0 check, including G0-R, returns `HOLD: Research Required`, the holding stage does not run and no downstream stage of the chain runs.
2. The chain emits a HoldPacket (Section 5.2) instead of the stage output. No provisional, draft, or "best guess" recommendation is produced for the held decision.
3. Upstream outputs already produced and accepted stay valid and are kept with the HoldPacket. They are not rerun unless the research changes them.
4. The research step is corporate-marketing-intake for corporate in-house cases (little-data-intake for local business cases only), or the research owner named in the research_task. Research performs the checks in Evidence Brief part (d).
5. A HOLD is not an escalation to another chain. Cross-chain rules E1 to E17 apply only after the holding stage has run on GO.
6. A live crisis that appears while a chain is held still triggers E2 to C10. The HoldPacket is kept with paused_chain and paused_stage.

### 5.2 HoldPacket schema

~~~
HoldPacket
  chain_id: C1..C21 | ROUTER
  holding_stage: stage label of the G0 check that returned HOLD (for example "G0 before C8 Stage 3"), or "G0-R"
  verdict: HOLD: Research Required
  missing_evidence[]: list of {required_input, source_expected, recency_rule, status: MISSING | STALE, how_it_could_flip_the_decision}
  research_task: Evidence Brief part (d): one query or check per missing item, with where to look, what counts as an answer, and the date the answer must carry
  resume_point: the holding G0 check (same chain and stage), never a downstream stage
  kept_upstream_outputs: accepted outputs produced before the holding stage
  research_owner: corporate-marketing-intake | little-data-intake | named research owner
  hold_count: number of HOLD verdicts at this resume_point
~~~

The packet carries at least {holding_stage, missing_evidence[], research_task, resume_point}.

### 5.3 Resume rules

1. Research returns dated evidence to the resume_point, which is the holding G0 check.
2. G0 re-runs with the updated evidence inventory. Only `GO` resumes the chain, and it resumes at the holding stage.
3. If G0 returns `HOLD: Research Required` again, a new HoldPacket is issued with hold_count increased, listing only the inputs still MISSING or STALE.
4. After 2 HOLD verdicts at the same resume_point, the case is escalated to the decision owner with the HoldPacket. The owner may supply the evidence, narrow the decision, or accept a documented stop. The owner cannot waive a missing critical input to obtain a final recommendation.
5. Evidence that returns stale or undated counts as STALE and keeps the HOLD.
6. If research shows the stated problem is a symptom or changes the binding level, the case re-enters the router at R0, and G0-R runs again.
7. A HOLD never converts into a GO by elapsed time.

### 5.4 Contract schema addition

The v6 HandoffContract schema gains two additive fields. Existing fields are unchanged.

~~~
HandoffContract (v6.1 additions)
  research_gate: G0 check placed before to_stage when to_stage is a decision stage | none
  hold_route: HoldPacket to the research step when research_gate returns HOLD: Research Required | none
~~~

## 6. Gated stages per chain (C1 to C21)

| Chain | Gated decision stages (G0 placed before each) | Stage-level G0 count | Router-level G0-R at entry |
|---|---|---|---|
| Router | G0-R after R4, before R5 to R7; Row H | 1 (router) | Yes |
| C1 | Stage 0S (conditional), Stage 0, Stage 1, Stage 2 | 4 | Yes |
| C2 | Stage 4, Stage 5, Stage 6 (conditional), Stage 8 | 4 | Yes |
| C3 | Stage 2, Stage 5, Stage 7, Stage 9 | 4 | Yes |
| C4 | Stage 1, Stage 3, Stage 4, Stage 5, Stage 6, Stage 8 | 6 | Yes |
| C5 | Stage 2, Stage 3, Stage 7 | 3 | Yes |
| C6 | Stage 2, Stage 4, Stage 9 | 3 | Yes |
| C7 | Stage 2, Stage 3, Stage 6, Stage 7 | 4 | Yes |
| C8 | Stage 3, Stage 4, Stage 5, Stage 7 | 4 | Yes |
| C9 | Stage 1, Stage 3, Stage 5, Stage 7 | 4 | Yes |
| C10 | Stage 4 (public statement only), Stage 6 | 2 | Yes, except live crisis entry at R1 |
| C11 | Stage 6 | 1 | Yes |
| C12 | Stage 1, Stage 2, Stage 3, plus Refresh Protocol step 3 | 4 | Yes |
| C13 | Stage 1, Stage 2, Stage 5 | 3 | Yes |
| C14 | Stage 1, Stage 2, Stage 3, Stage 4, Stage 6 | 5 | Yes |
| C15 | Stage 1, Stage 2, Stage 4 (conditional) | 3 | Yes |
| C16 | Stage 1 | 1 | Yes |
| C17 | Stage 0b, Stage 1 | 2 | Yes |
| C18 | Stage 1, Stage 7 | 2 | Yes |
| C19 | Stage 3 (conditional) | 1 | Yes |
| C20 | Stage 1 | 1 | Yes |
| C21 | None (QA chain; entry routing covered by G0-R) | 0 | Yes |
| **Total** | | **61 stage-level G0 checks** | |

## 7. Skill version reference updates

Versions below were read from the skill files. "Gated version" is the version that carries the `## Required Evidence Inputs` section.

| Skill | Version cited in Router v6 | Current version on main | Gated version | Addendum reference |
|---|---|---|---|---|
| skill-lifecycle-and-wiring (aid-skills) | v1.0.0 (Sections 0V4.2 and C12) | v1.0.1 | v1.0.1 | skill-lifecycle-and-wiring v1.0.1 |
| meta-process-rebuild (aid-skills) | v1.1.0 | v1.1.0 | v1.1.0 | unchanged |
| decision-research-readiness-gate | Not cited | v1.0.0 | v1.0.0 | decision-research-readiness-gate v1.0.0 |
| front-door-triage | v0.3.5 | v0.3.5 | v0.3.4 on the PR #31 branch | v0.3.5 on main; the Required Evidence Inputs section is read from PR #31 |
| cynefin-problem-routing | v1.0.0 | v1.0.2 | v1.0.3 | v1.0.3 after PR #31 |
| constraint-closest-to-sales | v0.4.5 | v0.4.7 | v0.4.8 | v0.4.8 after PR #31 |
| problem-framing | v0.1.3 | v0.1.3 | v0.1.3 | unchanged |
| corporate-marketing-intake | v1.0.5 (Section 10) | v1.0.5 | v1.0.6 | v1.0.6 after PR #31 |
| solo-marketer-capacity-triage | v1.0.4 | v1.0.4 | v1.0.5 | v1.0.5 after PR #31 |
| ficc-strategy-quadrant | v1.3.10 | v1.3.10 | v1.3.11 | v1.3.11 after PR #31 |
| strategic-decision-check | Not versioned in v6 | v0.1.4 | v0.1.5 | v0.1.5 after PR #31 |
| decision-journal-and-kill-criteria | v1.0.0 | v1.0.0 | v1.0.1 | v1.0.1 after PR #31 |
| positioning-conflict-resolution | v1.0.0 | v1.0.1 | v1.0.2 | v1.0.2 after PR #31 |
| funnel-measurement-trust-check | v1.0.1 | v1.0.3 | v1.0.4 | v1.0.4 after PR #31 |
| landing-page-conversion-diagnosis | v1.0.1 | v1.0.2 | v1.0.3 | v1.0.3 after PR #31 |
| landing-page-section-blueprint | v1.0.1 | v1.0.2 | v1.0.3 | v1.0.3 after PR #31 |
| client-health-monitoring | v0.2.1 | v0.2.2 | v0.2.3 | v0.2.3 after PR #31 |
| quote-and-proposal-audit | v0.1.7 | v0.1.9 | v0.1.10 | v0.1.10 after PR #31 |
| workflow-iteration | v0.4.3 | v0.4.3 | v0.4.4 | v0.4.4 after PR #31 |
| monthly-marketing-calendar | v0.3.0 | v0.3.2 | v0.3.3 | v0.3.3 after PR #31 |
| publishing-qa | v0.1.6 | v0.1.7 | v0.1.7 (main, PR #32) | v0.1.7 |
| x-hook-and-post-scorer-ja | v1.0.0 | v1.0.1 | v1.0.1 (main, PR #32) | v1.0.1 |
| single-item-and-bundle-pricing, two-stage-price-tiered-lineup | v1.0.0 | v1.0.2 | v1.0.2 | v1.0.2 |
| owned-media-platform-selection-ja | v1.0.0 | v1.0.0 | No section yet | Provisional list X1 |

Version rule: where PR #31 raises a patch version only to add the evidence section, the gated version applies after PR #31 merges. Until then, the main version applies and the gate uses a provisional list marked `【要確認】` if the section is absent.

## 8. Verification scenarios for the wiring

| # | Scenario | Expected result |
|---|---|---|
| 1 | C8 pricing case with competitor price benchmarks dated 75 days ago | G0 before C8 Stage 3 marks item 3 STALE (60-day rule), returns `HOLD: Research Required`; Stages 3 to 13 do not run; HoldPacket names the benchmark check |
| 2 | Router case where R4 binding level rests on funnel numbers older than 30 days and no live crisis | G0-R returns HOLD; Row H routes to research, not to C1 by default |
| 3 | Live public incident with thin facts | R1 and Row 1 send the case to C10 immediately; G0-R does not hold entry; G0 before C10 Stage 4 holds only the public statement until the incident fact base is verified |
| 4 | C2 positioning case with all P1 inputs present and dated within recency | G0 before C2 Stage 4 returns GO; Stage 4 runs |
| 5 | C18 platform decision with platform fees read 45 days ago | G0 before C18 Stage 1 applies the stricter 30-day default for platform fees, returns HOLD |
| 6 | Held C4 offer stage receives research, G0 returns GO | Chain resumes at C4 Stage 4, not at a later stage |
| 7 | Same G0 returns HOLD twice | Escalate to the decision owner with the HoldPacket; no final recommendation is issued |

## 9. Next steps

1. Merge order: PR #29, PR #30, and PR #31 land before this addendum (Section 0.2).
2. Update PR #31 onto current main before merge, so Router v6, decision-research-readiness-gate, and newer skill versions are kept.
3. Add `## Required Evidence Inputs` to the C16 to C21 decision skills that declare none (owned-media-platform-selection-ja, owned-media-list-hygiene-and-kill-audit-ja, b2b-landing-page-wireframe-and-copy-ja, landing-page-cro-and-design-qa-ja, one-page-memo, receipt-library-curation-and-packaging-ja), so provisional lists X1 to X4 can be replaced by declared lists.
4. Sync Row H and the RouteRecord additions into front-door-triage in a later revision.
5. Run the Section 8 scenarios on the merged library, then the chain dry-runs for C1 to C21 with G0 checks recorded.

## Skills Executed

- front-door-triage v0.3.5, aid-marketing-skills: PASS: router sequence R0 to R8, routing rows, RouteRecord fields, and the crisis first order checked so the router gate and Row H fit without renumbering.
- publishing-qa v0.1.7, aid-marketing-skills: PASS: hygiene and release gate checks run on this document.
