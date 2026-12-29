---
name: north-star-metric
version: "0.1.9"
description: "Choose one measure that shows the value customers get and the inputs that move it, after Amplitude's North Star Playbook. Use when a team follows many numbers and none of them guides daily work."
---

# North Star Metric （ノーススター指標)

## F1 Header block

Canonical slug: north-star-metric | Framework: North Star Metric | Author credit: Amplitude, The North Star Playbook (2024 revised 63-page edition); co-author John Cutler et al. | Skill version: v0.1.6 | Master: north-star-metric Master v1.2 (settled 2026-12-20; amended 2026-12-21) | Master template of record: Framework Study Master v1.4 (the Framework Study Master template) | Built.

## F2 Source pin and evidence discipline

Exact source: Amplitude (2024), The North Star Playbook: The guide to discovering your product's North Star, revised publisher edition, 63 pages, (c)2024 at printed p.63; credits include John Cutler as original co-author, with contributors and experts Abbie Kouzmanoff, Ibrahim Bashir and Ted Clark. Read in place 2026-12-15 and 2026-12-16; not held as a file. Edition discipline (binding): the PDF currently served at Amplitude's playbook route and held in the line folder is a later 73-page AI-era edition; it is NOT this skill's source, and no locator is ever re-pointed to it. The 2019 original, the older 104-page Cutler-Scherschligt edition, the Summer 2026 AI edition and Hacking Growth (2017) are not sources and are never blended in. The companion How-to Guide (S2) is used only at identity and printed pp.17-19. Evidence labels: [A] author source, [C] source case, [I] interpretation, [P] provisional, [Local] the library safeguard or audit. Quote register (each quote at most 15 words, one native occurrence per ID): Q1 "three core qualities" (S1, Chapters 1-7 scope locator, Master Part 0); Q2 "single critical rate, count, or ratio" (S1 Ch.1, printed p.8); Q3 "handful of factors" (S1 Ch.3, printed p.27; S2 pp.17-18 heuristic); Q4 "predicts medium- to long-term sustainable growth" (S1 Ch.2, printed p.16). Absent evidence is written "not supplied" or "Not assessed", never filled in. Bounds that bind every run: source illustrations and plots were not independently visually audited, so no relationship may be claimed from a diagram; published Japanese terms for the elements are unverified, so element labels stay in the Master's English and the library forms (EL1-EL7); a strict 3-5 input count was not recovered from the source and is never imposed.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **North Star Metric （ノーススター指標)** (`north-star-metric`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Choose one measure that shows the value customers get and the inputs that move it, after Amplitude's North Star Playbook. Use when a team follows many numbers and none of them...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

| Field | Type | Allowed unknowns | Dependencies | Next decision |
| --- | --- | --- | --- | --- |
| [Local] Scope/value record | product/customer boundary,strategy,game hypothesis and actual value exchange | unsupported value=>candidate/hold | EL1 | route |
| [Local] Metric/input specification | EL2name/formula/unit/window/eligibility;EL3input definitions and relation assumptions | unknown schema/overlap=>holdcalculation | EL1/EL6 | calculation audit |
| [Local] Work/leading hypothesis | EL4work→inputmechanism;EL5input/metric→lateroutcomewithlag,rival,falsifier | unvalidated relation stays hypothesis | scope and definitions | reviewevidenceneed |
| [Local] Evidence/gate record | EL6measurement integrity;EL7definitionpass/linkhold/effecthold and reversal | unassessed unscored | all dependencies | conditionalhandoff |
| [Local] Routing line | Required line inside the framework output only, after the Evidence/gate record and immediately before the credit line, in the exact form prescribed below; never omitted, never placed in the box or the plain block | (routing is part of this output) | all dependencies | routing; which sibling skill applies and when |


| Example | Scope/value record | Metric/input specification | Work/leading hypothesis | Evidence/gate record |
| --- | --- | --- | --- | --- |
| [Local] Blank template | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold | author does not say - supply,Not assessed or hold; Routing line=carried as prescribed below, never omitted |


| Example | Value |
| --- | --- |
| [Local] Author worked output | Where actually present,Part5maps source cases in full element grid with explicit absent cells. A standardized the library output is not claimed as an author's original form. Missing full examples/cases remain logged. |
| [Local] Constructed minimal valid | Constructed teaching:a weekly count has a clear formula but no specified downstream outcome orlag.It can pass a definition check and still fail the leading-role gate. |
| [Local] Constructed full valid | Constructed teaching:a closed hypothetical specification defines customer-value events,eligible units,inputs and their units;states a same-scope later-outcome hypothesis withlag,falsifier,rivals and owner;andreturns candidate status until valid evidence supports the link. |
| [Local] Constructed polished-invalid | Constructed teaching:a polished dashboard labels total opens as customer value,lists four numeric inputs,anddeclares retained revenue willrisebecauseallfieldsarefilled.;failure:Calculability and labels do not establish value,compatibleaggregation,influence or a leading relationship. |


| Item | Value |
| --- | --- |
| [Local] Decision trail | Keep compact recommendation separate from evidence notes. Every factual field traces claim/source/locator/date/unit/scope/uncertainty;preserve alternatives and reversing observation. Strong unsupported ideas belong under What would have to be true;Not assessed is unscored. |
案内行（Master v1.2 amendment, 2026-12-21。枠組みの出力（②）の中にだけ、出典行の直前に、次の1行をそのまま書く。まず3行（①）と平易な説明ブロック（③）には書かない）：
案内：数える数字がすでに決まっていて、それを動かす小さな数字への分解が仕事の場合は、north-star-metric（KPI Tree）を使う。このスキル（north-star-metric North Star Metric）は、どの数字を一番大事な数字にするかがまだ決まっていないときに使う。
出典行（決済時に規定。最後に次の1行をそのまま書く）：
出典：Amplitude『The North Star Playbook』2024年改訂版（63ページ）、John Cutler ほか共著。

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

| Example | Input | Good application | Plausible bad application | Broken rule/changed outcome | Exposure |
| --- | --- | --- | --- | --- | --- |
| [Local] Constructed teaching pair | Constructed teaching:a perfectlydefinedweeklycountwithfourinputsisdeclaredavalidatedleadingindicator;no lateroutcome,lag or link evidence exists. | Passonlycompatibledefinitionarithmetic;holdleadingandcausalclaims;requestoutcome,lag,scope,falsifier and evidence. | Acceptvalidatedstatusbecauseeveryfieldisnumerical. | E2/E4/E5andINV3/4/6fail:driver/leadingrelationshipsareunsupported. | Pair/variants are teaching only,never unseen dev/formal items;place pair/five checks inside eventual compact procedure. |


| Check | Inspect | Yes earns | No/unknown action | Basis | Status |
| --- | --- | --- | --- | --- | --- |
| [Local] B1 | Value/scope | exactsourceeditionandvalueexchange | re-scope/holdvalueclaim | E1 | Safeguard,not independent proof. |
| [Local] B2 | Driverlinks | mechanism,conditions,lag,non-firingcases | holdunsupportedlink | E2/E3 | Safeguard,not independent proof. |
| [Local] B3 | Leadingrole | lateroutcome,cohort,lag,falsifier and honestvalidationstate | candidate/linkhold | E4/E5 | Safeguard,not independent proof. |
| [Local] B4 | Measurement | units,aggregation,weights,eligibility/versioncompatible | repairorholdcalculation | E6 | Safeguard,not independent proof. |
| [Local] B5 | Gates/handoff | definition/link/effectstates,gaps,reversal,unapprovedauthority | nonewempiricalclaim/action | E7/E8 | Safeguard,not independent proof. |

## F5 Exclusions (named)

- OKRs, health measures, Collins flywheels and marketing loops as interchangeable labels or substitute frameworks: excluded. They are distinct contracts, not this framework (Master Part 1).
- Any edition other than the pinned 2024 revised 63-page Playbook as a source (the 2019 original, the 104-page Cutler-Scherschligt edition, the Summer 2026 AI edition, the currently served 73-page AI-era PDF), and Hacking Growth (2017, not read): excluded (Master Parts 0, 13.2).
- Generic North Star folklore and any strict 3-5 input count: excluded. The source says a small set, a handful; counts in examples are source-specific (Master Parts 0, 3, 13.2).
- Renaming DAU, revenue or any convenient count as the North Star, and treating all usage as value: excluded (Master Part 1, Misuse).
- Declaring a leading role or a causal growth effect validated from a filled formula, a diagram or a correlation: excluded (Master Parts 1, 6.4, 9). Bookkeeping cannot validate the leading relationship.
- Multiplying inputs with incompatible units or denominators, and forcing every business into the breadth/depth/frequency/efficiency boxes: excluded. The pattern is an adaptable heuristic (Master Parts 3, 6.4).
- Live instrumentation, tracking implementation, surveys, experiments, product changes, assets and spend authorization: excluded. The skill audits and specifies a supplied or proposed metric model; it never implements or authorizes (Master Parts 1, 10, 13).
- Relationships that appear only in the source's illustrations or plots: excluded; not independently visually audited (Master Parts 0, 13.2).
- The candidate's Part 12 and 12.1 dev inventories, the quick-test smokes SM1-SM7, and the source-first review's fixtures (including CEDAR) as test content: excluded from every scored run; they are exposed developer material (Master sections 12, 12.1, 14.4).

## F6 No additions rule

The skill produces only the output in F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A marketing plan, an ad draft or a tactic list is not this skill's output; where a brief asks for one, the skill returns the four-record metric-model audit that the plan must be built on, with the decision it leaves open named in the evidence/gate record.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

For this line the live classes are D5, D6, D7, D9, D10, D11, D13, D17, D19, D20, D21; the full list is checked regardless (full sweep rule).

## F8 Reader layers (fixed shape; Master template section 16, Master section 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15 (15a-15g), plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③. Actions follow 16d: who, when, what, effort and money; the first action uses only what the reader already has; what is not in the evidence is marked. The routing line prescribed in F3 is part of layer ② only: it is carried inside the framework output, after the Evidence/gate record and immediately before the credit line, and it never appears in ① or ③; the limits above binding ① and ③, including the bar on other frameworks there, stand unchanged.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 12 and section 14 packs run against this skill unchanged. The packs themselves are not copied into this skill. The Part 12 and 12.1 inventories, the SM1-SM7 smokes and the source-first review's fixtures are exposed developer material and are never used as scored tests (Master sections 12, 12.1, 14.4). Sealed north-star-metric test-case and answer-key Docs are never opened, attached or used, in any form.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels and builder commentary never appear in reader-facing output, except the field names and labels the F3 specification itself prescribes inside ②.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Custody floor for this skill: the base supplement (value-received gate for a rising metric, v0.1) carried in full, 9,651 bytes of carried content, held in the annex to this skill; this compiled skill is a full build against the settled Master around that carried content, never a shortening of it.

## Procedure (how the skill runs; Master Parts 7 and 13, and the Annex S gate)

1. Pin the 2024 source, the product/customer boundary, the strategy and the actual value exchange (Master EL1). The attention, transaction and productivity games are source heuristics; more time can also mean friction, so the fit is conditional and must be supported, never assumed.
2. Define the candidate metric and each input with name, formula, unit, window, eligibility, exclusions, owner and version (EL2, EL3). A tracking field can be calculable without representing customer value or leading anything; keep those claims separate from the start.
3. Study the mechanism and the source-example evidence limits (Master Parts 4 and 5) before using the edge map; source company accounts and worked examples are historical or illustrative, not independent causal validation.
4. For each work-to-input and input-to-metric relation, write the proposed mechanism, conditions, lag, plausible rival and a non-firing case (EL4, edges E2/E3). The breadth/depth/frequency/efficiency pattern is adaptable; do not force every business into four boxes or multiply rates with incompatible denominators. Check deduplication, denominator, weighting, missingness, cohort mix, measurement delays, seasonality and schema versions (EL6, edge E6). Neutral arithmetic verifies definitions and units only; it is no behavioral evidence.
5. For a proposed leading role, name the later outcome, the same relevant population, the temporal lag, the expected direction, the evidence need and an observable falsifier (EL5, edges E4/E5). Set separate states (EL7): definition/calculation pass or hold; leading-link validity pass or hold; causal-effect claim supported or Not assessed. Include health and quality limits so a rising metric cannot hide deteriorating value.
6. Value-received gate (Annex S, carried in full below): whenever an observed rise, or a decision to continue the associated optimization, is assessed, run the supplement's six gates (value receipt; definition integrity; value versus volume; counter-metric; timing and later link; decision) and return the evidence state in the supplement's own terms, with its discrepancy record. A rising metric is never declared value received without this gate.
7. Return the four F3 records: scope/value record, metric/input specification, work/leading hypothesis, evidence/gate record, with source locator, dates, units, rivals, unknowns, owner, review trigger and unapproved authority. Carry the F3 routing line inside the framework output, after the evidence/gate record and immediately before the credit line; never place it in the box or the plain block. Unsupported ideas belong under What would have to be true. Not assessed remains unscored. Reopen affected definitions, relations and gates when strategy, product boundary, schema, cohort, window or input changes (edge E7); preserve unaffected source facts and prior version history. Then assemble the reader layers of F8, run the F4 self-check in full and the F9 gate, and record the gate result with the build.

## Elements (summary; the Master's section 3 is the record)

EL1 Value/strategy scope lock (the library): the product/customer boundary, the actual value exchange and the game hypothesis, stated by the library; not an author element. EL2 North Star Metric: a defined critical measure expressing the selected product/value strategy (Q2); teams act on named inputs through daily work and examine the resulting metric rather than treating it as the direct lever. EL3 Input model: a small complementary set of influenceable factors hypothesized to drive the metric (Q3); breadth/depth/frequency/efficiency are adaptable heuristics, not mandatory boxes. EL4 Work-to-input contract (the library): each proposed intervention's mechanism, expected input change and contrary case made explicit. EL5 Leading-role hypothesis: metric changes proposed to precede later customer/business success (Q4); unvalidated, it stays a candidate. EL6 Measurement integrity (the library): event meaning, unit, cohort, window, weighting, coverage and data version preserved. EL7 Evidence/revision gates (the library): definition/calculation, leading-link validity, causal-effect claims and authorization kept separate, each with its own pass/hold state. Worked forms: the source cases and constructed examples of Master Part 5 and Part 2, and the quantitative spine of Master Part 3 (the 540 items/week identity and the weighting counterexample; identities, not causal claims).

## Source facts (Master Part 8 and Part 11 claim record, summary)

FACT-SOURCE: the pinned source is the 2024 revised 63-page Playbook at the URL in Master Part 0; scope Chapters 1-7, printed pp. 6-61 (definition pp. 6-11, checklist pp. 14-19, metric/input definitions pp. 23-33, traps pp. 34-42, revision pp. 43-47, work/bets pp. 48-58); checked 2026-12-15, supplement read 2026-12-16. Allowed finding: scoped publication and specification identity only; not measured effectiveness or current market state. Independent all-quote/locator review (Q-ALL) remains PENDING; the settlement's mechanical verification (Master, settlement record) is structural only. Every mutable applied definition needs owner, version, date and a recheck trigger.

## Annex: base supplement, carried in full (custody; north-star-metric value-received gate for a rising metric, v0.1)

north-star-metric - value-received gate for a rising metric v0.1
OWNER-PRIVATE Working | Rank 29 | case-free source-scoped supplement | 2026-12-16
Lineage and exact scope
[Local] Latest Working found: Measurement – North Star Metric – Working draft v0.2, [internal link] ; tab t.0; revision AIABs5_ns5byZA9CYvWQtEeekvYpmQBC_igEcOXDDe-qICgto8nxT5VU516rJsW_LMME9mzR5gueJWqb6XJm7xz3xQVN7i8rVAenMLweRmA; modified 2026-12-15T06:30:13.777Z. Exact-ID/title discovery found v0.1, v0.2 and the review card; no later north-star-metric artifact modified after 2026-12-16T02:00Z was found. This is bounded discovery, not a global ownership lock.
[Local] v0.2 records authorized narrow repairs M9-F1a/M9-F1b/M9-EX-SM3 from [internal link] and retains source/adjudication/exposure holds. Existing Parts 7–8 already require a value boundary, later-outcome/lag/falsifier and separate evidence states. This supplement adds an explicit decision gate and discrepancy record; it does not claim those principles were absent or create a duplicate Master.
Primary implementation source and bounded notes
[Local] Authorized study lineage identifies Amplitude's North Star Playbook. Freshly opened exact official publisher PDF: https://info.amplitude.com/rs/138-CDN-550/images/Amplitude-The-North-Star-Playbook.pdf . The retrieved file has 63 PDF pages and ©2024 at printed p.63; this copyright year is not a newly authenticated publication date. Relevant main text was read on 2026-12-16.
[Local] This is the revised publisher edition already pinned by v0.2, not a verified equivalence to the older 104-page edition, a 2026 AI edition, or Hacking Growth. The credit page names John Cutler as co-author among the listed experts; no sole inventor or historical origin is inferred. Full original-author history, figures, source-case evidence and unread editions remain held. No source assets or examples are reproduced.
| ID | Source-derived paraphrase | Locator in exact PDF |
| --- | --- | --- |
| N1 | A North Star represents value users obtain; work affects inputs, and the metric is downstream of those inputs. | Printed pp.6, 8–9; PDF pages 6, 8–9 |
| N2 | Customer value, strategy, leading relevance and measurability are distinct checks; easily collected activity is not sufficient. | Printed pp.14–17; PDF pages 14–17, checklist sections |
| N3 | Short-term attractive counts can be vanity measures rather than informative evidence of enduring success. | Printed p.18; PDF page 18, vanity section |
[Local] PDF page numbers here are one-based viewer pages; printed numbers coincide in this 63-page file, while zero-based PDF indexes are one lower. These notes are narrow practitioner prescriptions, not evidence that any actual the library metric predicts value or revenue.
[Local] The specific counter-metric catalogue, discrepancy classifications, evidence maturity states and release/hold choices below are the library design. They are not a claimed Amplitude formula, prescribed observation lag, author-endorsed threshold, or proof that a single metric is a complete health system.
Practical decision gate - the library proposal
[Local] Decision supported: whether an observed rise justifies a claim of improved value and a proposed continuation of the associated optimization. This gate does not select or rename the library's official North Star, choose a real target, implement tracking, or authorize rollout.
| Gate | Required question and evidence record | If absent or contradicted |
| --- | --- | --- |
| 1 Value receipt | Who received what benefit, and what observable event or user evidence distinguishes receiving it from being exposed to an output? Separate delivery/production/attention events from evidence of successful use. | Keep a candidate proxy, input or output label. Do not promote a count to demonstrated user value. |
| 2 Definition integrity | Record metric version, event meaning, numerator/denominator or unit, exclusions, deduplication, eligible cohort and observation window. Preserve evidence quality and missingness. | Resolve definition/instrumentation changes before comparing periods; do not claim an improvement from incompatible counts. |
| 3 Value versus volume | Inspect gross volume separately from the proportion or quality of qualifying value events where relevant. Look for growth in failed, repeated, forced or low-quality events and changes in user mix. | Treat a rise as ambiguous until competing explanations are checked. A count can be valid when what it counts is genuinely value-bearing; a ratio is not automatically superior. |
| 4 Counter-metric | Name the credible way optimizing this candidate could harm the user; choose separately recorded evidence that would reveal that harm. Define cohort, direction of concern, owner and any justified threshold before using it as a decision rule. | No threshold is invented from this document. An important unobserved harm remains unknown rather than silently acceptable. |
| 5 Timing and later link | Separate immediate value evidence, data-arrival delay and the proposed later customer/business outcome. Record the hypothesized lag and why, when the cohort is mature enough to assess, and what would count against the link. | Before evidence matures, report “not yet assessable,” not success or failure. Do not extend the horizon after an adverse observation merely to preserve a preferred story. |
| 6 Decision | Return the evidence state and next specific action below, retaining the original observations. | No automatic resource or official metric change follows from a green headline. |
[Local] Counter-metric candidates are selected for the product's value promise, not imposed universally: unsuccessful completion, rework, user time/effort, unresolved quality defects or user-reported harm may be relevant. These are possible observation categories, not measured conditions or facts about the library. A revenue observation cannot stand in for every user-value or harm check.
When the headline rises but value deteriorates
[Local] Logical risk, not a company case: more events can come from repeat attempts, additional friction or more exposure while fewer users successfully obtain the promised benefit. An aggregate may rise because the population grew even while the experience of comparable users worsens. These alternatives explain why direction alone cannot close the value gate; they are not evidence that such deterioration occurred.
| Evidence state | Permitted interpretation | Proposed next decision |
| --- | --- | --- |
| Definition or quality unresolved | The observed headline change is not yet comparable or verified. | Repair the measurement record; preserve the raw observations and prior definition. |
| Proxy rises; value evidence missing or immature | Value improvement remains an unvalidated hypothesis. | Keep the proxy provisional and obtain the specified evidence at the declared review point. Do not present it as confirmed value or causal growth. |
| Proxy rises; comparable value/quality evidence worsens | The headline and value interpretation conflict. | Withhold the value-improvement claim; reopen proxy qualification and the optimization hypothesis. Present the discrepancy and a bounded investigation to the owner. |
| Value evidence is consistent; later business link unassessed | The value observation and the later-link hypothesis have different status. | Report each separately; do not call the business-leading role validated. |
| Value and harm evidence support continuation within scope | A bounded recommendation may be considered on the available evidence. | State its limits and reversal signal; this does not establish causal effectiveness or permission for deployment. |
[Local] Reopening may retain the metric. Inspect definition, mix, quality and timing before proposing a replacement. If a definition changes, version it prospectively and preserve both interpretations rather than rewriting history. A proxy/value discrepancy is not by itself proof of the causal mechanism that produced it.
Required review-safe handoff
[Local] Candidate metric/source/version; product/user boundary; value promise and qualifying observation; current event/count definition; supporting evidence and missingness; gross and qualifying counts where meaningful; counter-metric and its rationale; cohort/window; data-maturity date; proposed lag and later-outcome hypothesis; observed contradiction versus analyst interpretation; rival explanations; claim withheld or permitted; next evidence request, owner and review/reversal condition.
[Local] No actual the library metric, target, customer behavior or counter-metric value is supplied here. Owner authority and actual business evidence are required before any official selection or implementation.
Next gate and retained holds
[Local] A non-writer reviewer should compare N1–N3 with the exact PDF sections, then assess whether the the library gate preserves the count-versus-value distinction, timing uncertainty, harms and separate leading/causal status. This drafting pass is not that review.
[Local] Earlier unread-edition, source/figure/case-context, independent quote/edge/adjudication, exposure and leading-validity/effectiveness holds remain. Public hosting grants no assumed redistribution/training licence. No full source, chart, worksheet, illustration, case, key, benchmark, installed skill, score or formal result is added. Original Working, canonical Research, Index, source folders, ACLs and official the library North Star remain unchanged; no outside action occurred.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`kpi-and-decision-journal.md`):** Save the locked North Star Metric definition and review cadence to `kpi-and-decision-journal.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `kpi-and-decision-journal.md` when present. When new relevant input arrives, detect the delta against the loaded `kpi-and-decision-journal.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog

- v0.1.9 (2026-12-29): Added Canonical Living-Doc Exit Save (`kpi-and-decision-journal.md`) and Load -> Detect Delta -> Versioned Update contract.
- v0.1 (2026-12-20): first compiled skill for north-star-metric, built from Master v1.0 in the settlement run. The base supplement (value-received gate v0.1) is carried in full in the annex, neither duplicated nor dropped, and its gate is operationalized at Procedure step 6. F3 is the Master's section 2 output specification carried verbatim; F4 is the Master's section 13.1 self-check carried in full. Gate 1 character comparison: run at build (recorded with the build). Fidelity judging: NOT RUN. Reader test: NOT RUN.
- v0.1.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.
- v0.1.2 (2026-12-21): cross-reference note only (self-application fix). A note naming the overlap with north-star-metric and when each skill applies was added after F1. No rule, specification field, self-check item, or exclusion changes; the Master is untouched.
- v0.1.3 (2026-12-21): routing line fix, following Master v1.2. The cross-reference note after F1 is removed, and the routing it carried now lives in F3 as a required element of the output specification: the routing line is written inside the framework output (layer ②), after the evidence/gate record and immediately before the credit line, which remains exact and last. F8 and the Procedure step 7 carry the same placement rule. The plain block's rule against other-framework references is unchanged, and the routing line never appears in the box or the plain block. No self-check item or exclusion is changed or removed. Evidence: the 2026-12-21 the library self-application re-run, whose outputs were substantively identical to the v1 runs because the v0.1.2 note could not appear in any output.
---

## Version note (2026-12-27)
- v0.1.6 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `north-star-metric` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** North Star Metric / ノーススター指標
- **Subject:** Measuring
- **Core question:** If we all watch one number each week, which one?
- **Template slide count:** 3
- **Visual layout and drawing structure:** Three pieces of daily work lead to three small numbers. They run into one circle, the one number, and a broken arrow leads to what should follow months later.

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
