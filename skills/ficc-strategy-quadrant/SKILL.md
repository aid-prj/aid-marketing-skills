---
name: ficc-strategy-quadrant
legacy_id: ficc-strategy-quadrant
description: "From a brand's diagnosis, build its marketing strategy as FICC's Strategy Quadrant® (戦略クアドラント®): a purpose at the centre and four connected choices (source of sales growth, unique function or resource, benefit, target defined by 欲求 (desire)), each following from the last along FICC's arrows, each arrow argued, the whole checked via mandatory E1–E7 link audit, V1–V5 invariant audit, per-field source-and-claims audit, verdict block, and final summary table. A strategy-building job (decision). Not for diagnosis alone, and not for auditing statements without building."
metadata:
  version: "1.3.12"
---

# FICC Strategy Quadrant (戦略クアドラント)

## Changelog


- v1.3.12 (2026-12-29): Added Canonical Living-Doc Exit Save (`strategy-and-target-lock.md`) and Load -> Detect Delta -> Versioned Update contract with upstream-change cascade and STALE marker rule.
- v1.3.10 (2026-12-28): Applied Chain C1 V4 Round 3 final polish (`UX-C1-RV-005`, `R3-D5-001`, `R2-M-003`): folded in the Stage 0 routing from v1.3.8 on the root-problem strategy branch (Neighbour routing pre-entry note, Neighbour routing upstream wording, Inputs rule against inventing a provisional diagnosis to bypass Pre-Stage 0, Stage 0, or the Stage 0-to-1 Market Reality Bridge, and Step 0 upstream wording) while keeping the v1.3.9 plain-Japanese audit tables, verdict block, Dual-Layer Display Rule, and optional metadata footer, so the two divergent lines merge without losing either side; added a tagged provisional slide skeleton option (`【仮スライド骨子・要裏付け】`) in the Hand-off Contract, emitted beside the provisional text preview for same-day slide requests, with formal slide production still gated and the validated handoff to `corporate-slide-deck-architecture-and-design`; kept `legacy_id` as the canonical slug `ficc-strategy-quadrant`, because the legacy framework ID is an internal framework ID that the document check rejects inside skill files, and that ID stays mapped only in LEGACY_ID_MAP.csv, which is unchanged. Version set to 1.3.10 so it stays above both v1.3.8 and v1.3.9. All 13 mandatory sections, audit content, and verdict meanings unchanged.
- v1.3.9 (2026-12-28): Applied Chain C1 V4 Round 2 polish (`R2-M-003`, `UX-C1-RV-003` residual): restored the `legacy_id` frontmatter field as the canonical slug `ficc-strategy-quadrant` (the legacy framework ID stays mapped only in LEGACY_ID_MAP.csv, which is unchanged); added the Dual-Layer Display Rule; rendered the column headers, row labels, invariant questions, and section 8 verdict block of the three mandatory audit tables in plain Japanese in user-facing output, with the internal codes and English labels kept only in the optional metadata footer. Version set to 1.3.9 so this polish stays above the divergent v1.3.8 on the root-problem strategy branch at merge. All 13 mandatory sections, audit content, and verdict meanings unchanged.
- v1.3.7 (2026-12-28): Applied Chain C1 V4 UX polish (`UX-C1-RV-003`): replaced the coded mandatory audit headings of sections 5, 6, and 7 with plain-Japanese user-facing headings (つながりの点検, 全体の前提の点検, 項目ごとの出典と主張の点検) and moved the internal audit codes to an optional metadata footer; removed the internal framework ID from frontmatter and the terminal gate.
- v1.3.8 (2026-12-28): Resolved the Inputs and Neighbour routing contradiction so runs no longer invent a provisional diagnosis to bypass Stage 0; aligned pre-entry and Step 0 cleanly with Chain 1 Pre-Stage 0 (cynefin-problem-routing, front-door-triage, problem-framing, evidence intake), Stage 0 (current-reality-tree, double-loop-learning, meadows-leverage-points), and the Stage 0-to-1 Market Reality Bridge (jobs-based-competition, substitution-in-use, constraint-closest-to-sales, strategy-canvas, marketing-reality-check, porters-five-forces). No quadrant rule, audit, or output section removed.
- v1.3.7 (2026-12-28): Added the pre-entry routing note in Neighbour routing: when the underlying problem or governing assumption is not yet verified, run the Pre-Quadrant Root-Problem Skill Group (current-reality-tree, then double-loop-learning, then meadows-leverage-points) before entering the Strategy Quadrant. Replaced the internal framework ID in the frontmatter and in the terminal PNG gate with the skill name so the file passes the document check; the ID mapping stays in LEGACY_ID_MAP.csv. No quadrant rule, audit, or output section changed.
- v1.3.6 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
- v1.3.0 (2026-12-20): Rebuilt from the canonical base (v1.2.0 text) with the Gate 1 fixes applied: the Mandatory Output Format restored to the base's 13 sections in the base's exact order, with the Required Verdict Block back at section 8; the verdict labels carried word for word ("PROVISIONALLY COHERENT：COMMIT WITH CONDITIONS / COHERENT：READY TO EXECUTE / HOLD：DECISIVE GAP OR OWNER CONFLICT"); the Scope/Horizon row restored in the Per-Field Source-and-Claims Audit (section 7), so the audit covers Scope, P, C, R, B, T; the verdict block's strongest-link element restored per SC-4 (verdict, strongest link, weakest link, confidence, reopening trigger); the ヨルノマメ worked example restored in full, including Error 1, Error 2, and the corrected loop. Version bumped from 1.2.0. Nothing from the base dropped or condensed.

From a brand's diagnosis, build its marketing strategy as one connected set of choices (where its sales growth will come from, what lets the brand deliver better than those alternatives and cannot be copied by them, what the brand offers customers, and which customers to win, defined by the 欲求 (desire) that offer stimulates), with each choice following from the last and the whole checked for gaps: a strategy-building job (decision), not a diagnosis.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **FICC Strategy Quadrant (戦略クアドラント)** (`ficc-strategy-quadrant`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: From a brand's diagnosis, build its marketing strategy as FICC's Strategy Quadrant® (戦略クアドラント®): a purpose at the centre and four connected choices (source of sales growth,...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.

## Job

* [Local] The line above is the job. The answer is the strategy itself: a purpose and four filled quadrants, each link argued, audited against E1–E7, V1–V5, a per-field source-and-claims audit, a required verdict block, and a final summary table, with explicit unknowns preserved. It is not a diagnosis, an audit of someone's statements alone, or a list of open questions.
* [Local] Job type: strategy-building (decision). Use this skill when the user asks to set, build, choose, revise or decide a brand's strategy.
* [Local] Outside the job: budgets, media plans, creative, organisation design, implementation schedules, and quantified causal revenue lift forecasts. Do not write them unless the user asks. Everything inside the loop (the purpose and the four choices) is asked for by definition, so make those choices.
* [Local] If the user asks only to check whether an existing stated strategy hangs together, that is the audit job of the earlier builds; its text is in "Reference: carried from v0.2". This runtime does not do it.
* [I] Routing boundary: do not use this skill when organizational scope is unidentified, when there is no legitimate decision owner, for a request for ad copy alone, or when selecting purely on cost between already coherent costed options (route to simpler financial evaluation).

## Neighbour routing

* [Local] Pre-entry routing (Pre-Stage 0, Stage 0, and Stage 0-to-1 Market Reality Bridge): before entering the Strategy Quadrant, clear Pre-Stage 0 (cynefin-problem-routing, front-door-triage, problem-framing, and primary evidence intake), complete Stage 0 (current-reality-tree, then double-loop-learning, then meadows-leverage-points; or safe-to-fail probes first if Complex) for any Clear or Complicated unverified problem, and run the Stage 0-to-1 Market Reality Bridge (jobs-based-competition, substitution-in-use, constraint-closest-to-sales, strategy-canvas, marketing-reality-check, porters-five-forces). Enter Step 0 only after the root problem and market reality diagnosis are established.
* [Local] Do not substitute the unrelated internal/external × limited/reusable resource matrix for this quadrant. The quadrant's four boxes are joined by four directed arrows around a purpose; a two-by-two of internal and external factors is a different tool.
* [Local] If the user needs the root-problem or market diagnosis itself (industry structure, jobs-based competition, substitution-in-use, constraint closest to sales), route upstream to Pre-Stage 0, Stage 0, and the Stage 0-to-1 Market Reality Bridge first rather than inventing a provisional diagnosis inside Step 0.
* [Local] If the user needs the brand definition or the customer's perception journey, those are the next skills (see Hand-off), not this one.

## Source boundary

### Credit

* [Local] Credit: FICC (戦略クアドラント® is FICC's registered trademark and framework; 森 啓子 / Keiko Mori, 2025-06-23 article).
* [Local] Brand Holotype Model and the Perception Flow Model, named in Hand-off, are by 音部大輔. He is credited for those two only.

### Sources and locators (used in the tags below)

* [Local] Q = FICC blog, 「戦略クアドラント®」とは？ 組織の戦略への協働を可能にし、持続的な成長につなげるフレームワーク, 2025.6.23, https://www.ficc.jp/blog/strategy-quadrant/ . Locators: Q-intro (text before the first heading); Q-s1 (first headed section, what the quadrant is); Q-s2 (second headed section, the knowledge the quadrant values); Q-s3 (third headed section, solving companies' problems); Q-s4 (fourth headed section, why companies adopt it); Q-s5 (closing section).
* [Local] P6 = FICC blog, ブランドの大義を強化する上で目指すべき「6つの成立要件」, 2025.10.23, https://www.ficc.jp/blog/brand-purpose-six-principles/ . Locators: P6-intro, P6-r1 to P6-r6 (the six numbered requirements).
* [Local] VL = FICC blog, ビジョンラダー article, 2023.10.4, https://www.ficc.jp/blog/vision-ladder/ . It does not describe the quadrant; it is not used for any rule here.
* [Local] E/SB-n = the nth bullet of "What the FICC article itself says" in "Reference: carried from v0.2", where v0.2 carries fuller quotes from Q.
* [Local] Source pins Q1–Q5 (from Master v0.3):
   * [A] Q1: 「模倣できない」 (FICC2025, four-arrow list, line 84)：competitive relation is expressed as a non-imitation test on distinctive resources/functions.
   * [A] Q2: 「提供可能にする」 (FICC2025, four-arrow list, line 85)：resource-to-benefit relation concerns ability to provide the benefit.
   * [A] Q3: 「欲求を刺激する」 (FICC2025, four-arrow list, line 86)：benefit-to-target relation concerns eliciting desire.
   * [A] Q4: 「購入・検討する」 (FICC2025, four-arrow list, line 87)：target-to-alternatives/revenue relation concerns what is bought or considered.
   * [A] Q5: 「大義・ビジネス目的」 (FICC2025, central-purpose paragraph, line 88)：purpose/business intent sits at the center and changes interpretation of the surrounding choices.
* [Local] Quote handling in this build: FICC's own labels are given in 「」 exactly as FICC writes them. Beyond labels, this build carries one sentence-level quote per FICC article. Where a line rests on FICC's text and its fuller quote is already in v0.2, the line is tagged [A] with the label, the locator and an E/SB pointer. Where a line rests on FICC's text but no quote is carried, it is tagged [I] with the locator and is not presented as FICC's wording.

### What FICC states

* [A] The quadrant has four elements: 「独自機能・資源」「ベネフィット」「ターゲット」「競合・収益源」. (Q-s1, Q-s2; E/SB-2)
* [A] The centre holds 「大義・ビジネス目的」. (Q-s2; E/SB-3; Q5)
* [A] Four elements are structurally related, rather than four isolated entries: 「相互に強固な関係」. (SC001-A02-01)
* [A] The same resource is read differently under a different purpose, and the market and the 「競合・収益源」 change with it. (Q-s2; E/SB-3, second quoted sentence; SC001-A02-04)
* [A] The competitor is not limited to competitors inside the category. (Q-s2; E/SB-3, third quoted sentence)
* [A] The arrows between the elements are what the quadrant treats as its key knowledge. (Q-s2; label "矢印"; E/SB-4)
* [A] The four arrows and their labels (Q-s2; E/SB-4; Q1–Q4; SC001-A02-02, SC001-A02-03):
   * [A] 競合・収益源 → 「模倣できない」 → 独自機能・資源
   * [A] 独自機能・資源 → 「提供可能にする」 → ベネフィット
   * [A] ベネフィット → 「欲求を刺激する」 → ターゲット
   * [A] ターゲット → 「購入・検討する」 → 競合・収益源
* [A] Which element to optimise first is not fixed; it depends on the thinking about the 「事業ポートフォリオ」. (Q-s3; E/SB-5; SC001-A02-05)
* [A] The quadrant is used at management, business and product or service layers; at the management layer 「競合・収益源」 and 「独自機能・資源」 are defined first, and the business layer raises the resolution from them. (Q-s3; E/SB-6)
* [A] The quadrant defines strategy elements on the premise that brand strategy and marketing strategy are linked and not split (「分断」). (Q-s1; E/SB-1)

### What FICC does not state (so nothing below on these points is FICC's)

* [I] Q gives the label on each arrow and no further sentence explaining any single arrow. The four link questions and E1–E7 edge audits in this skill are the library's wording and operational reconstruction of FICC's labels.
* [I] Q gives no numbered build steps.
* [I] Q gives no quantitative step: the words 数値, 重要指標 and 売上 do not appear in it. The numbers rule in this skill is the library's.
* [I] Q does not use the word ニーズ. FICC ties the target to the benefit through 「欲求を刺激する」. This skill defines the target by 欲求 (desire), the word in 「欲求を刺激する」.
* [I] Q does not state a contrast between function and benefit; it joins them with 「提供可能にする」. Keeping them apart is common practice.
* [I] Q names no company as a case. FICC's downloadable case material was not read: HOLD.
* [I] Q gives no universal time horizon or quantified causal lift formula.

### Where FICC and working order stand

* [A] FICC: no fixed starting box; the start depends on the 「事業ポートフォリオ」. The arrows run 競合・収益源 → 独自機能・資源 → ベネフィット → ターゲット → 競合・収益源. (Q-s2, Q-s3; E/SB-4, E/SB-5)
* [Local] Build order: follow FICC's arrows from 競合・収益源: 競合・収益源 → 独自機能・資源 → ベネフィット → ターゲット. Each step closes the arrow into the box it chooses; the last arrow, ターゲット → 「購入・検討する」 → 競合・収益源, closes the loop. Then check the whole loop forwards with FICC's four labels. When the portfolio context gives a stated reason to start from another box (E7), start there and say so in one line.
* [Local] The job line says "where its sales growth will come from". FICC's term is 「競合・収益源」; reading it as the source of sales growth is the library's operational reading.

## Forbidden / Excluded Language & Illegal Moves

The following are strictly FORBIDDEN in every output of this skill:

* [Local] Generic strategy narratives that skip the Master's output specification: Any output omitting the E1–E7 link audit, V1–V5 invariant audit, per-field source-and-claims audit, required verdict block, or final summary table is an automatic fail.
* [Local] Bare unresolved labels without usable answers: Writing "unresolved", "needs research", "cannot determine", or "pending" by itself without the best-supported conditional choice, its exact condition, and the smallest settling observation (except where the Master explicitly permits a hold on an owner-purpose conflict or absent evidence).
* [Local] Hedging instead of deciding: Using "the brand could", "might consider", or listing options without committing to the strategy supported by the evidence (unless there is zero basis to prefer one option, in which case branch explicitly as "if A then loop 1, if B then loop 2").
* [Local] Unexplained jargon in the the library plain-explanation block: Leaving パーパス／大義, 競合・収益源, 独自機能・資源, ベネフィット, ターゲット, 欲求, 模倣できない, リンク監査, or ポートフォリオ untranslated or unexplained in the closing plain-explanation block.
* [Local] Process-code leaks in the strategic narrative: Placing internal builder IDs, raw database/native revision strings, or status codes (such as DRAFT_UNRESOLVED, BLOCKED_CONTRADICTION, READY_FOR_SOURCE_REVIEW) inside the strategic narrative choices themselves. Put evidence in plain words next to each choice (fact, date, figure), and keep the required Master audit labels (E1–E7, V1–V5, A/C/I/the library) strictly inside their designated audit tables/sections.
* [Local] Demographic-only targets: Defining ターゲット purely by age, gender, job title, or income without 欲求 (desire) and a use situation (NM-T).
* [Local] Function written as benefit: Restating what the product has/does inside ベネフィット instead of what the customer gets (NM-B, BR-E2).
* [Local] Difference taken for non-imitation: Treating "we are different", "careful roasting", "a lease", or visually distinctive advertising as proven non-imitation without naming what stops the named competitors from copying it (BR-E1).
* [Local] Collapsing payer, user, and beneficiary: Assuming the user is the payer without evidence (BR-E4).
* [Local] Same-category-only blinders: Assuming competitors are only same-category suppliers without checking substitutes, alternatives, or non-consumption (NM-C).
* [Local] Invented figures or guarantees: Inventing numbers, segment sizes, conversion rates, or claiming guaranteed outcomes / quantified causal sales lift.
* [Local] Silently choosing or merging conflicting purposes: Silently inventing an authorized purpose, merging incompatible owner purposes, or treating a slogan / awareness target as a purpose (NM-P, BR-E5).
* [Local] Fixed-box-order dogma: Claiming FICC mandates one universal starting box regardless of portfolio context (BR-E7).
* [Local] Claiming unverified PFM integration: Presenting the proposed PFM intake adapter as an official or verified PFM specification.

## Inputs

* [Local] The diagnosis that comes before this skill, when it exists: industry structure (Five Forces), 3C, the constraint closest to sales, the objective. Say which finding each choice uses.
* [Local] Do not invent a provisional diagnosis to bypass Pre-Stage 0, Stage 0, or the Stage 0-to-1 Market Reality Bridge. If no verified root-problem diagnosis and market diagnosis are supplied, hold and route upstream to Pre-Stage 0 (cynefin-problem-routing, front-door-triage, problem-framing, evidence intake), Stage 0 (current-reality-tree, double-loop-learning, meadows-leverage-points), and the Market Reality Bridge first. Only if the decision owner explicitly authorizes a time-boxed exploratory sketch on an already-framed problem may Step 0 carry a clearly bounded working diagnosis, and such a sketch cannot clear Stage 2 (strategic-decision-check) for commitment until the upstream diagnosis is completed.
* [Local] The case facts, with their dates. Reason as of the date the case gives. Use only what the case supplies; do not add outside facts about the brand.
* [Local] The brand's authorised purpose, if supplied. If none is supplied, this skill proposes one (Step 1) and labels it "proposed".
* [Local] The layer the decision sits at (management, business, product or service), the parent/portfolio context, and horizons (short and medium/long declared separately), if supplied.
* [Local] Decision owner, horizon and as-of date: print them only when supplied. Do not ask for them and do not print empty fields.

## Numbers rule

* [Local] Use every figure the case gives. A figure that is not used in a choice or an arrow is named, with the reason it does not bear on the loop.
* [Local] Show the arithmetic: the inputs, the operation and the result, so a reader can redo it.
* [Local] Never invent a figure. An estimate is labelled as an estimate, with the figures it is built from.
* [Local] Retain original monetary/physical units and source dates; do not convert silently.
* [Local] When a link has no figures, name the numbers that link needs (list below) and give the conditional answer anyway.
* [Local] Numbers each link needs:
   * Purpose and growth: the sales objective, current sales and their trend. Gap = objective minus where the current trend lands.
   * 競合・収益源: the size of each candidate source of spend, who holds it now, how it is moving. Share needed = gap divided by the source's size.
   * 競合・収益源 → 「模倣できない」 → 独自機能・資源 (E1): the time and cost for the named competitors to copy, and the length of any exclusivity, patent or contract.
   * 独自機能・資源 → 「提供可能にする」 → ベネフィット (E2): test or performance figures showing the function produces the benefit, and the cost of delivering it.
   * ベネフィット → 「欲求を刺激する」 → ターゲット (E3): trial, repeat, retention, preference or willingness-to-pay figures for the target against what they buy now.
   * ターゲット → 「購入・検討する」 → 競合・収益源 (E4): how many people in the target, what they spend on the source now, how often, and what they considered.

## Build procedure (Steps 0–9)

* [Local] The steps are the library's, in FICC's arrow order (or portfolio-led starting point per E7). Each step makes one choice and closes one arrow against the choice before it.

### Step 0. Diagnosis in & Scope record

* Declare layer, horizon (short and medium/long separately when supplied), parent/portfolio dependencies, and decision owner (if supplied).
* State in a few lines what the upstream Stage 0 and Stage 0-to-1 Market Reality Bridge diagnosis says: the verified root problem and chosen intervention level, where the category's money and growth are, which constraint is closest to sales, and what objective is wanted. Name the source of each point. Do not substitute an invented provisional diagnosis for missing upstream Stage 0 or Market Reality Bridge work.
* List every case figure once, so the numbers rule can be checked against the list at the end.

### Step 1. Purpose at the centre (P: 大義・ビジネス目的)

* State the purpose as a condition in the world the brand works toward, together with the business objective it serves. It is not a slogan and not a sales target alone.
* If an authorised purpose is supplied, use it as given. If none is supplied, propose one from the case evidence, label it "proposed", and keep building.
* Test the purpose, authorised or proposed, with four questions:
   1. Is it a condition in the world, not a slogan or a number?
   2. [A] Is it something only this brand has reason to say? FICC: 「他社でも語れる言葉ではなく」. (P6-r2)
   3. [I] Does it line up with the business objective and management strategy? (P6-r1)
   4. [I] Does it stand on a function or resource that competitors cannot imitate, and define a market of the brand's own? (P6-r4)
* If a proposed purpose fails a question, rewrite it once and say what changed. If an authorised purpose fails one, keep it as given and name the failure as a gap.
* Say in one or two lines how this purpose changes which market, which competitors and which source of sales the brand should read (E5). If it changes nothing, it is not doing the centre's work; sharpen it.

### Step 2. 競合・収益源 (C: where the sales growth will come from)

* Choose whose spending, time or consideration the brand will take: named competitors, alternatives outside the category, substitutes, people not buying at all, or the brand's own other offers.
* [A] Look outside the category as well as inside it. (Q-s2; E/SB-3)
* Size each candidate source with the case's numbers and do the gap arithmetic: objective, current trend, gap, share of each source the gap needs.
* [C] A good source is: large enough to close the gap at a share the brand can plausibly win; held by providers the brand can be preferred over; reachable with the brand's distribution; and moving in a direction that helps.
* Choose one main source. Add one secondary source only if the arithmetic needs it. Say why this source fits the purpose and the diagnosis better than the obvious other one.

### Step 3. 独自機能・資源 (R: what lets the brand deliver better than alternatives, and what providers in Step 2 cannot copy)

* Choose the function or resource that lets the brand serve the source chosen in Step 2 better than the providers who hold it now. Name it concretely: a technology, a contract, data, a process, a network, a culture, an installed base.
* Close arrow C → R 「模倣できない」 (E1): can the providers named in Step 2 not copy this function or resource, under what conditions, and for how long? A difference, ownership, or difficulty is not yet non-imitation; say what stops them.
* If they could copy it, choose another function or resource, or change Step 2.

### Step 4. ベネフィット (B: what the brand offers, made deliverable by that function or resource)

* Choose the benefit that this function or resource makes deliverable and that will move people away from what they buy now in the source chosen in Step 2. State it as what the customer gets, in a use situation.
* [C] Keep the benefit apart from the function. A function is what the product or company does or has; a benefit is what the customer gets from it.
* Close arrow R → B 「提供可能にする」 (E2): does this function really produce the benefit under stated capability/capacity limits, or is it a feature that does not reach the customer?

### Step 5. ターゲット (T: which customers to win, defined by the 欲求 the benefit stimulates)

* Choose who, among the people now buying or considering the chosen source, the brand is for: the people whose 欲求 (desire) this benefit stimulates. Define them by that 欲求 and a use situation. Demographics may describe them; they do not define them. Separate user, payer, and beneficiary if they differ.
* [C] A good target definition lets you tell, for any one person, whether they are in or out; names the situation in which the 欲求 arises; and can be counted or estimated.
* Close arrow B → T 「欲求を刺激する」 (E3): is there evidence of desire (behaviour, repeat, willingness to pay, stated preference against the alternative), or only of relevance? Say which. Relevance alone is a conditional answer (holds if), not a holds.

### Step 6. Close the loop & execute mandatory audits (E1–E7, V1–V5, Per-Field Source-and-Claims)

* Close the last arrow, T → C 「購入・検討する」 (E4): does this target in fact buy or consider the source chosen in Step 2? Keep purchase evidence, consideration evidence and assumption apart. If the target does not buy or consider that source, change Step 2 or Step 5.
* Walk all four arrows forwards with FICC's labels and audit E1–E7 (status: holds / holds if [named condition] / broken, so [choice] was changed to [new choice] / unknown - [conditional answer + settling observation]):
   * E1 (C → R 「模倣できない」, constrains): If the relevant alternative set changes, non-imitation must be rechecked.
   * E2 (R → B 「提供可能にする」, enables): If a required capability changes, feasible benefit scope must be rechecked.
   * E3 (B → T 「欲求を刺激する」, must-match): If the proposed outcome changes, recipient desire must be rechecked.
   * E4 (T → C 「購入・検討する」, defines): If the chooser or purchase context changes, considered options and revenue sources must be reopened.
   * E5 (P → {C,R,B,T}, defines): If substantive purpose changes, review interpretation of all four elements without rewriting unchanged facts.
   * E6 (enterprise context → business configuration, must-match): If parent strategy or portfolio meaning changes, recheck business-level alignment (or state not applicable - single autonomous layer).
   * E7 (portfolio context → starting element, sequence): Confirm whether discovery starting point followed portfolio context and decisive uncertainty.
* Evaluate V1–V5 Invariants (Yes / No / Hold):
   * V1: Does one explicit scope and horizon govern the whole map?
   * V2: Can all four surrounding choices be defended under the same approved/proposed purpose without contradiction?
   * V3: Do the delivery, relevance and competitive explanations form one evidence-consistent configuration?
   * V4: Does the map distinguish an observed fact, an interpretation and an unresolved assumption throughout?
   * V5: Can a reviewer identify a reversible next step and the observation that would reopen the decision?
* Complete the Per-Field Source-and-Claims Audit covering every field (Scope/Layer/Horizon, P, C, R, B, T): exact claim, origin/tag ([A]/[C]/[I]/[Local]), source/date/scope, fact vs. interpretation vs. assumption, and uncertainty/contradiction note.
* If an arrow breaks, change the weakest choice and walk the loop again. Stop when a full pass changes nothing.
* Selective reopening rule: a cosmetic label change with unchanged facts does not rebuild the map; changed capability reopens delivery support (E2/E3) while retaining valid demand/choice facts unless affected.

### Step 7. The option not chosen

* If the evidence supports a second loop (most often a different source of sales), give it in a few lines and say why the first was chosen, with the figures that decided it.

### Step 8. Action, Uncertainty & Gaps

* Every gap gets a usable answer: the choice the evidence supports best, the condition it depends on, and the smallest reversible observation that would confirm or overturn it.
* Name the one arrow most likely to break.
* List the numbers still needed, by link.
* Only when the case gives no basis at all to prefer one option over another, give both as "if A then loop 1, if B then loop 2", each complete.

### Step 9. Layers

* [A] If the decision spans layers, define the management layer's 「競合・収益源」 and 「独自機能・資源」 first, then build the business or product loop from them. (Q-s3; E/SB-6)
* Keep each layer's loop separate and say in one line how they connect (E6).

## Mandatory Output Format (Required Sections in Required Order)

Every output MUST include all 13 sections in this exact order. Do NOT skip, merge, or turn them into a generic strategy narrative. Length follows the case.

**Dual-Layer Display Rule:** in user-facing output, including ①, ③, and any delivered sheet, write the column headers, row labels, questions, and verdict labels of sections 5, 6, 7, and 8 in the plain Japanese shown below. Keep the internal audit codes (E1 to E7, V1 to V5), the English column headers, and the English verdict labels only in the optional metadata footer, which stays separate from user-facing output and never appears on a delivered sheet. The Japanese labels carry the same meaning as the codes they replace; the audit content, the five elements of the verdict, and the three verdict outcomes are unchanged.

1. **Header & Scope Record:** brand or offering; layer; horizons (short / medium-long, if supplied); and, only when supplied, decision owner and as-of date.
2. **Diagnosis Used:** the findings the strategy rests on, each with its source; "provisional" if written here; plus the Step-0 list of case figures.
3. **P：Purpose (大義・ビジネス目的):** the purpose, marked authorised or proposed; the result of the four test questions; how it changes the market and competitors read (E5).
4. **The Four Choices (in build order),** each with case facts, figures, plain-word provenance, and one sentence saying how it follows from the choice before:
   * C：競合・収益源: the source of sales growth, sized, with the gap arithmetic.
   * R：独自機能・資源: what makes it deliverable and non-imitable against C.
   * B：ベネフィット: what the customer gets in a use situation (kept distinct from R).
   * T：ターゲット: who, defined by 欲求 and use situation (with payer/user distinction if applicable), with count or estimate.
5. **つながりの点検（必須の表）:**

| つながりの番号 | 関係（戦略クアドラントの呼び方） | 状態（成り立つ / 条件つきで成り立つ / 崩れて変更 / 不明・条件つき） | 根拠・理由 | 例外・見直しの条件 |
|---|---|---|---|---|
| つながり1 | 競合・収益源 → 独自機能・資源 「模倣できない」（制約する） |  |  |  |
| つながり2 | 独自機能・資源 → ベネフィット 「提供可能にする」（可能にする） |  |  |  |
| つながり3 | ベネフィット → ターゲット 「欲求を刺激する」（必ず一致させる） |  |  |  |
| つながり4 | ターゲット → 競合・収益源 「購入・検討する」（定める） |  |  |  |
| つながり5 | 大義 → 4つの選択（競合・収益源、独自機能・資源、ベネフィット、ターゲット）（定める） |  |  |  |
| つながり6 | 全社 → 事業（必ず一致させる） |  |  |  |
| つながり7 | 事業の集まり全体 → 組み立てを始める要素（順序） |  |  |  |

6. **全体の前提の点検（必須の表）:**

| 前提の番号 | 確かめる問い | 結果（はい / いいえ / 保留） | 理由・条件 |
|---|---|---|---|
| 前提1 | 全体を通じて、対象範囲と期間が一つに定まっているか |  |  |
| 前提2 | 4つの選択はすべて、大義のもとで矛盾なく説明できるか |  |  |
| 前提3 | 提供できる理由、お客さまにとっての意味、競合に対する説明が、証拠と矛盾しない一つの組み合わせになっているか |  |  |
| 前提4 | 観察された事実、解釈、まだ解けていない仮定が、全体を通じて区別されているか |  |  |
| 前提5 | やり直せる次の一手と、見直しのきっかけになる観察が、はっきり示されているか |  |  |

7. **項目ごとの出典と主張の点検（必須の表）:**

| 項目 | 記載した文・主張 | 出典の区分 | 出典・日付・範囲 | 種類（事実 / 解釈 / 仮定） | 不確かさ・矛盾 |
|---|---|---|---|---|---|
| 対象範囲・期間 |  |  |  |  |  |
| P |  |  |  |  |  |
| C |  |  |  |  |  |
| R |  |  |  |  |  |
| B |  |  |  |  |  |
| T |  |  |  |  |  |

8. **判定（必須）:**
   * 戦略全体の判定: 条件つきで一貫している（条件を付けて進める） / 一貫している（実行してよい） / 保留（決定的な欠け、または責任者の食い違い）（いずれか一つを選ぶ）。
   * 最も強いつながり: つながりの番号と、理由を一文で書く。
   * 最も弱い、または崩れやすいつながり: つながりの番号、条件、確かめるための最小の観察を書く。
   * 判断の確からしさ（平易な言葉）: 高い / 中くらい / 低い と、理由を一文で書く。
   * 見直しのきっかけ: どのつながりを見直すことになるか、その観察または変化を具体的に書く。
9. **The Strategy in One Paragraph:** the purpose and the four choices read as one sentence chain, so the reader can see it is one strategy.
10. **The Option Not Chosen, and Why:** the runner-up loop and the figures/facts that decided against it.
11. **Action, Uncertainty, Gaps & Final Summary Table:**
   * Reversible next step; each conditional answer with its condition and smallest disconfirming/settling observation; numbers still needed by link.
   * Final Summary Table (MANDATORY):

| Element | Chosen Content | Key Evidence / Figures | Audit Status | Decisive Condition / Next Check |
|---|---|---|---|---|
| P (大義・ビジネス目的) |  |  |  |  |
| C (競合・収益源) |  |  |  |  |
| R (独自機能・資源) |  |  |  |  |
| B (ベネフィット) |  |  |  |  |
| T (ターゲット) |  |  |  |  |

12. **Hand-off (with provenance, dates, and unverified adapter notice):**
   * To Brand Holotype Model (by 音部大輔): P, T (by 欲求 & situation), B, R (+ non-imitation reason), C, each with status and conditions.
   * To Perception Flow Model (by 音部大輔：note explicitly that any PFM intake mapping is an unverified the library proposal): T & situation, starting state (what they buy/consider now), B & 欲求 to stimulate, desire evidence in hand, arrow most likely to break, sales objective & gap arithmetic.
   * To Objective Setting: the implied objective in the case's own units with arithmetic.
13. **Plain-Explanation Block (the library) - ALWAYS LAST, NEVER INSTEAD OF SECTIONS 1–12:**
Must have exactly these four parts, with zero unexplained jargon:
   * 結論 (1 sentence): what to do.
   * なぜ (2 to 3 sentences): the real cause, in everyday words.
   * 次にやること (up to 3 concrete actions, this week).
   * スタッフへの伝え方 (2 to 3 sentences the reader can say as is, to staff or a boss).
(Translate or explain any needed term once in plain words using: パーパス／大義→何のためにやるか, 競合・収益源→売り上げは誰の財布から来るか, 独自機能・資源→ライバルにまねできない自分の店だけの強み, ベネフィット→お客さんが受け取る良いこと, ターゲット→その良いことがほしくてたまらない人, 欲求→ほしくなる気持ち, 模倣できない→ライバルが簡単にはまねできない, リンク監査→つながりの点検, ポートフォリオ→店や事業の集まり全体. Say the same thing as Sections 1–12: no new claims, no softening, and keep unknowns explicit in plain words.)

## Internal Self-Check Gate (MANDATORY - Execute Before Presenting Output)

Before returning any output, run this gate internally on your draft:

1. Draft the complete output following all 13 Mandatory Sections in exact order.
2. Check every fatal and checklist item one by one:
   * SC-1 (Stay in job): Commits to one strategy (no hedging/"could"); no unasked budgets, media plans, creative, schedules, or causal lift forecasts.
   * SC-2 (Purpose & scope - SC001-OUT-01): Explicit layer/horizon; P is a condition in the world (not a slogan/number), marked authorised or proposed, tested with all 4 questions, distinct from B, shown to change market/competitor reading (E5).
   * SC-3 (Four concrete choices：SC001-OUT-02): C names whose spend is taken (outside category checked); R is concrete and non-imitation argued against C; B is customer outcome (not function); T is defined by 欲求 and situation (not demographic alone; payer/user separated if different).
   * SC-4 (Mandatory Master Audits & Tables): Are ALL five previously missing elements physically present and completely filled?
      * [ ] E1–E7 Link Audit Table (Section 5)
      * [ ] V1–V5 Invariant Audit Table (Section 6)
      * [ ] Per-Field Source-and-Claims Audit Table covering Scope, P, C, R, B, T (Section 7)
      * [ ] Required Verdict Block with verdict, strongest link, weakest link, confidence, reopening trigger (Section 8)
      * [ ] Final Summary Table covering P, C, R, B, T (Section 11)
   * SC-5 (Numbers & provenance - SC001-OUT-04): Every case figure used or accounted for; arithmetic shown step-by-step; zero invented figures; needed numbers named for figureless links; plain-word provenance attached; no banned process codes in the strategic narrative.
   * SC-6 (Gaps, option not chosen & hand-off - SC001-OUT-05): No bare "unresolved" / "needs research"; every gap has conditional choice + condition + smallest settling observation; weakest arrow named; option not chosen given; hand-off complete with PFM adapter labelled unverified.
   * SC-7 (Plain-explanation check - the library): Read Section 13 alone as a small shop owner with zero marketing background: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match Sections 1–12 with zero new claims or softened unknowns? (4) Are all 4 parts present and jargon-free?
3. Rewrite any failing or missing part immediately.
4. Re-check all items until every single item passes (Yes). Only then present the final output.

## Failure modes

### FICC's own (the states the quadrant is meant to prevent)

* [A] F1. Marketing investment goes on without the company re-recognising its strengths: 「自社の強みや独自性を再認識することなく」. (Q-intro)
* [A] F2. Brand strategy and marketing strategy are split (「分断」). (Q-s1; E/SB-1)
* [I] F3. Each layer runs strategy and execution while strategy elements are insufficiently defined. (Q-intro)
* [I] F4. Investment becomes inefficient and does not build up as a resource. (Q-intro, Q-s4)
* [I] F5. Competitor is read only inside the category. (Q-s2; E/SB-3)
* [I] F6. Purpose stays as words, apart from management and brand activity, or reads as an outward slogan. (P6-intro, P6-r3)

### the library's (seen in earlier builds and tests)

* [Local] F7. Unlinked boxes.
* [Local] F8. Everything unresolved.
* [Local] F9. Diagnosis instead of decision.
* [Local] F10. Demographic target (NM-T).
* [Local] F11. Function written as benefit (NM-B, BR-E2).
* [Local] F12. Difference taken for non-imitation (BR-E1).
* [Local] F13. Numbers left on the table.
* [Local] F14. Process labels in the strategic narrative.
* [Local] F15. Generic strategy narrative skipping E1–E7, V1–V5, Per-Field Source-and-Claims Audit, Verdict Block, or Final Summary Table.

## Worked example (架空の例：teaching only, never a test case)

Case facts: ヨルノマメ is a decaffeinated drip-bag coffee sold by online subscription. 20,000 subscribers pay ¥1,000/month. Decaf coffee category: ¥20.0bn/year, growing 8%/year. Evening non-coffee hot drinks (herbal tea, rooibos, barley tea bags): ¥60.0bn/year, flat. 60% of subscribers drink it after 8 pm (12-month retention: 65%). 45% joined during pregnancy/nursing (70% cancel within 12 months). Before subscribing, evening drinkers were: 55% herbal/barley tea at night, 30% regular coffee given up at night, 15% another decaf. Holds a 5-year exclusive contract with the only domestic water-process decaffeination plant; others import pre-decaffeinated beans. Blind test (n=300 regular-coffee drinkers): 62% could not tell it from regular coffee. Objective: ¥480m sales in 3 years. No purpose supplied.

Error 1 (F7, F10–F13, F15): 競合・収益源: other decaf brands. ターゲット: health-conscious women 30s–40s. ベネフィット: caffeine-free peace of mind. 独自機能・資源: careful roasting. (Fails: unlinked, generic, demographic, ignores 70% churn group, no figures, skips all audits/verdict/summary table.)

Error 2 (F8, F9): "Source of growth: unresolved; research needed. Target: unresolved..." (Fails: refuses to decide despite sufficient facts.)

Corrected loop (abbreviated model showing all required blocks):

* Arithmetic: Current sales = 20,000 × ¥1,000 × 12 = ¥240m (1.2% of ¥20.0bn). Decaf in 3 years = ¥20.0bn × 1.08³ = ¥25.19bn. Holding 1.2% = ¥302m. Gap = ¥480m − ¥302m = ¥178m (~14,800 net new subscribers beyond category growth at ¥12,000/yr).
* E1–E7: E1 holds if exclusivity renewed / no 2nd plant opens (weakest); E2 holds (62% blind-test parity); E3 holds for base / holds if tea cohorts match 65% retention; E4 holds (55% tea + 30% foregone coffee = 85%); E5 holds (P shifts market to "evening cup"); E6 N/A (single autonomous layer); E7 holds (started at C to size ¥178m gap).
* V1–V5: V1 Yes; V2 Yes; V3 Yes; V4 Yes; V5 Yes.
* Verdict: PROVISIONALLY COHERENT - COMMIT WITH CONDITIONS. Strongest: E2 (62% blind test). Weakest: E1 (5-year exclusivity expiry). Confidence: Medium. Reopening trigger: contract renewal terms or evening-tea cohort month-3 retention.
* Final Summary Table: Summarizes P (proposed), C (evening hot drinks, 0.30% of ¥60.0bn), R (5-year water-process contract), B (real coffee taste at night, sleep intact), T (stopped drinking coffee after 8 pm due to sleep).
* Plain-explanation block (the library):
   * 結論： 夜のコーヒーを我慢している人に向けて、「睡眠を邪魔しない本物のコーヒー」を、夜のお茶の市場から取りにいく。
   * なぜ： カフェインレス市場の中で戦うより、夜の温かい飲み物全体（600億円）の方が大きく、0.3%取るだけで目標に届くため。また、妊娠中の顧客は1年以内に7割が辞めるのに対し、夜に飲む顧客は65%が続けているため。
   * 次にやること： ①国内唯一の抽出工場との5年独占契約の更新条件を確認する。②夜にお茶を買っている人向けに初回募集を行い、3か月後の継続率を測る。③夜に飲む顧客の12か月以降の継続率データを出す。
   * スタッフへの伝え方： 「うちは『カフェインレスがほしい人』ではなく、『夜でも本物のコーヒーを飲みたいのに我慢している人』に売ります。強みは国内唯一の工場との独占契約による味で、比べる相手は他のカフェインレスではなく夜のお茶です。まずは契約の更新条件と、お茶から移ってきた人の継続率を確かめます。」

## Hand-off Contract

* [Local] This skill hands the chosen loop to Brand Holotype Model (音部大輔), Perception Flow Model (音部大輔：proposed intake adapter is an unverified the library design, not an official PFM specification), and Objective Setting.
* [Local] What travels with every handed field: exact statement, source, date, scope, uncertainty/condition, and original units. Downstream edits to any field reopen the touching edges (E1–E6) here.
* [Local] Provisional slide skeleton beside the provisional text preview (same-day slide request): when the requester asks for a slide draft today, or the strategy is still provisional or awaiting review, emit in the same response, directly beside the provisional text preview (the 13-section text output, or the bannered `【仮ドラフト・要裏付け】` 1-page preview carried from `one-page-memo`), a clearly tagged provisional slide skeleton `【仮スライド骨子・要裏付け】` as a copy-pasteable plain-Japanese Markdown packet. The skeleton lists one page per block: 結論（戦略を一文で）, 大義, 競合・収益源, 独自機能・資源, ベネフィット, ターゲット, 選ばなかった案, 次の一手. Each page carries one assertive headline taken from the text output and its supporting points, and every missing or unverified figure is marked `【要確認: ...】` and never invented. The skeleton is for same-day discussion only: it is a working packet, not a delivered sheet, and it does not replace the terminal output. Formal slide production stays gated until the text output is reviewed and validated. Once validated, hand the locked text output to `corporate-slide-deck-architecture-and-design` for slide-deck architecture and design, and run `readable-slide-design-check` on the Markdown packet.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 小規模事業者が「うちの戦略を1枚にまとめたい」と相談した場合、本体の手順に入る前に次の4点だけを短い1往復で確認する（入力の確認）。欠けている項目は「未確認（not supplied）」として進め、推測で埋めない：
1. お店・ブランドの名前と、何を売っているか。
2. 今どこから売上が来ているか（誰が、何と比べて買っているか）。分かる範囲でよい。
3. 他のお店にはまねしにくいと思う強み（作り方、立地、人、品ぞろえなど）と、その根拠。
4. これから決めたいこと（例：新しいお客さんをどこから増やすか）と、判断する日。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 前の診断やお客さんの声がない場合、売上の出どころや欲求を事実のように書いてはならない。その場合は「暫定」または「未確認」と書き、確かめ方を添える。 手元にない数字・回答・記録は「未確認」または「not supplied」と書き、推測値を実測のように見せない。未確認の項目がある場合は、それを確かめる今週の小さな確認手順（誰に・何を・いつまで）を1つ添える。

## Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: v1.3.3)
Bumped from v1.3.2 to v1.3.3. Replaced 17 em dashes on lines containing Japanese text with a colon (：). Glossed the bare acronym K.P.I. on the one Japanese-containing line as 重要指標. Added a 4-question Solo-Owner Minimum Intake and an Unverified & Honesty Gate. The frontmatter version 1.3.2 and the final amendment note v1.3.2 agreed; older versions named in the changelog are history, not a mismatch. All Master output rules, exclusions, credit lines, and earlier amendment notes are preserved.
---

## Version note (2026-12-27)
- v1.3.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Optional metadata footer (not user-facing)

Custody codes for the three mandatory audit tables. Keep this footer optional and separate from user-facing output. Never print these codes as the headings of sections 5, 6, and 7, and never place them on a delivered sheet.

- Section 5 つながりの点検 = E1-E7 Link Audit
- Section 6 全体の前提の点検 = V1-V5 Invariant Audit
- Section 7 項目ごとの出典と主張の点検 = Per-Field Source-and-Claims Audit

Code and English-label map for the Dual-Layer Display Rule (internal record only):

- Section 5 column つながりの番号 = Edge ID; 関係（戦略クアドラントの呼び方） = Relation / FICC Label; 状態 = Status; 根拠・理由 = Evidence / Reason; 例外・見直しの条件 = Exception / Reopen Condition
- つながり1 = E1 (C → R); つながり2 = E2 (R → B); つながり3 = E3 (B → T); つながり4 = E4 (T → C); つながり5 = E5 (P → {C, R, B, T}); つながり6 = E6 (Enterprise → Business); つながり7 = E7 (Portfolio → Starting element)
- Section 6 column 前提の番号 = ID; 確かめる問い = Invariant Question; 結果 = Result; 理由・条件 = Justification / Condition
- 前提1 = V1; 前提2 = V2; 前提3 = V3; 前提4 = V4; 前提5 = V5
- Section 7 column 項目 = Field; 記載した文・主張 = Exact Statement / Claim; 出典の区分 = Authority / Tag; 出典・日付・範囲 = Source, Date & Scope; 種類 = Type; 不確かさ・矛盾 = Uncertainty / Contradiction; 対象範囲・期間 = Scope/Horizon
- Section 8 判定（必須） = Required Verdict Block (MANDATORY)
- 条件つきで一貫している（条件を付けて進める） = PROVISIONALLY COHERENT - COMMIT WITH CONDITIONS
- 一貫している（実行してよい） = COHERENT - READY TO EXECUTE
- 保留（決定的な欠け、または責任者の食い違い） = HOLD - DECISIVE GAP OR OWNER CONFLICT

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `ficc-strategy-quadrant` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** FICC Strategy Quadrant® / FICC戦略クアドラント®
- **Subject:** Strategy
- **Core question:** Whose wish do we answer, and why us?
- **Template slide count:** 3
- **Visual layout and drawing structure:** four boxes round a purpose, four arrows that go round

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`strategy-and-target-lock.md`):** Save the locked Strategy Quadrant (purpose, growth source, unique function/resource, benefit, and target desire) to `strategy-and-target-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `strategy-and-target-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `strategy-and-target-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `strategy-and-target-lock.md` changes, show the user the existing dependent canonical outputs (`positioning-statement`, `brand-holotype-lock.md`, `pfm-lock.md`, `cep-map-lock.md`, `brand-voice-lock.md`, `pricing-and-economics-lock.md`, `content-type-optimizer`, and `monthly-marketing-calendar`), ask which ones to cascade-update now, apply dated versioned updates to approved docs, and mark every deferred dependent doc `STALE (upstream strategy-and-target-lock.md changed YYYY-MM-DD)`.
