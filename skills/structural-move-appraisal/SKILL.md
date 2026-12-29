---
name: structural-move-appraisal
version: "0.7.2"
description: "Judge whether one planned move would change an industry's five forces in the company's favour, after Michael E. Porter. Use for a specific move such as a merger, a contract or a standard. To diagnose the industry first, use structural-move-appraisal."
---

# Five Forces as Strategy (Porter): Structural move appraisal - skill

## Header block (F1)
- **FW ID**: structural-move-appraisal
- **Framework name**: Five Forces as Strategy (Strategy Core). Runtime name: five-forces-as-strategy (Structural move appraisal).
- **Author credit (exact form prescribed by the Master)**: Michael E. Porter, “The Five Competitive Forces That Shape Strategy,” Harvard Business Review, January 2008, reprint R0801E. This is a library structural-appraisal application, not a new Porter framework.
- **Skill version**: v0.7 (2026-12-20, the library rebuild build under a library decision of 2026-12-20 that the library does all secondary model tasks internally; supersedes v0.4; saved as a new Doc beside the old; never shorter than v0.4 - custody record at the end of this file).
- **Master**: Master v1.3 (2026-12-19).
- **Status**: BUILT, UNTESTED. Fidelity self-check passed by the builder (record in the sweep log below). Quality judging has not run on this version.
- **Job (one line)**: Given a dated industry diagnosis and a specified move, appraise how that move could change structural pressures and the focal firm's retained margin relative to current policy.

## Source pin and evidence labels (F2)
- **Pinned source**: Michael E. Porter, “The Five Competitive Forces That Shape Strategy,” Harvard Business Review, January 2008, reprint R0801E; English; no translation used. The exact 19-page reprint PDF the Master pins (IBM-hosted) is (Porter-2008-The-Five-Competitive-Forces-That-Shape-Strategy-HBR.pdf, 420,255 bytes; verified 2026-12-20 by pdfinfo page count and pdftotext read of the title page, reprint number and closing pages - see source-audit-2026-12-20.md).
- **Locators** use the reprint's printed footer numbers. Printed p.14 is the 15th PDF page; printed pp.11–16 correspond to PDF pages 12–17. Do not confuse these with the magazine edition's page numbers.
- **Evidence labels**: [A] author statement; [C] author-reported case; [I] analyst inference; [P] provisional or pending source pointer; [Local] the library design or policy. Absent evidence is written “author does not say” (about the source) or “not supplied” (about a case), never filled in.
- Every sourced rule carries its locator. Verbatim quotations are at most 15 words and are verified against the held PDF before use (Gate 1 record in the sweep log).

## Master settlement (sequenced step 1, recorded before the build)
1. **Master of record**: Master v1.3. A fresh Drive export taken for this build is byte-identical to the working copy used (method: drive files export to text/plain, then cmp).
2. **Boundary rule (E9)**: the Master's later source-backed supplement corrects the inherited v0.2 wording. The governing rule is the supplement's A-S5, anchored to the “Defining the Relevant Industry” sidebar at printed p.14 (verified against the held PDF: the sidebar stands on PDF page 15, and its operative words are that if industry structure “differs markedly” the products “may be best understood as separate industries”): a substantial difference in any one force, together with differences extending beyond that force, raises a tentative boundary question; it does not mandate a split, and no numerical threshold or “more than one or two forces” test applies. The base v0.4 runtime already states the rule in this corrected form (its step 1 and its provenance note on E9), so the runtime is carried unchanged on this point; the superseded wording survives only as history inside the Master.
3. **Output specification**: the Master states one finished-output spec in three places - Part 2 (the finished-output fields), Part 13 (the runtime output rule), and the base runtime's return rule. They are consistent, and all three are carried verbatim in the F3 section and the Runtime section below. An output carries every Part 2 field; a field the evidence cannot support is held as unresolved, never dropped, and never filled by invention.
4. **Self-check list**: the Master's check list is the Part 6.3 invariants V1–V6 together with the Part 13.1 five release checks; the base runtime's closing check is the same list in runtime form. All are carried verbatim in the F4 section and the Runtime section. No item is added and none is dropped.
5. **Case discipline**: the Master's published cases (Paccar, music labels, Sysco, IBM PC) teach the model; they never establish adoption causality and never serve as assessment material. Paccar, Kenworth, Peterbilt and recognizable customized-truck analogues are teaching-only.
6. **Holds inherited from the Master, recorded not resolved**: the Master's own independent quote audit and Model-2 extraction remain pending inside the Master. This skill claims nothing beyond the Master's evidence status; every quote the skill itself relies on was re-verified against the held PDF at this build (Gate 1 record).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Five Forces as Strategy (Porter): Structural move appraisal - skill** (`structural-move-appraisal`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Judge whether one planned move would change an industry's five forces in the company's favour, after Michael E. Porter. Use for a specific move such as a merger, a contract or...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.

## MANDATORY OUTPUT RULES (F3) - the Master's output specification, verbatim
Master Part 2, Finished output (field table and blank template, word for word):

[Local] Field | Type | Allowed unknowns | Dependencies | Next decision supported | Tag
[Local] Boundary | product/service, geography, date, cycle | geography may branch; final scope cannot be silent | all force records | which business is being decided | the library
[Local] Force records N/S/B/T/R | driver, evidence, ordinal exposure, economic route | author does not say permitted with hold | boundary and source ledger | which exposure controls | the library
[Local] Profit bridge P | price/cost/investment hypothesis, no summed force score | ranges and missing quantities explicit | force records and accounts | size relevant stakes | the library
[Local] Action A | defend/avoid/exploit/reshape, owner, reversible first step | capability unknown produces a branch | controlling exposure and capability | resource choice | the library
[Local] Reaction/reopen record | affected edges, trigger, measurement date | no assumed response probability | proposed action and P | commit, pilot or hold | the library
[Local] Blank template: Boundary=author does not say; N=author does not say; S=author does not say; B=author does not say; T=author does not say; R=author does not say; P=author does not say; A=author does not say; reversal observation=author does not say; evidence ledger=author does not say.

Master Part 2, decision trail (word for word):

[Local] Decision trail: every output value carries evidence ID, observation date, boundary, confidence, alternative interpretation and edge ID. Keep interview transcripts and calculations in reasoning notes; deliver the compact chosen option, decisive uncertainty and reopen trigger.

Master Part 2, the minimal valid output and the polished invalid output (word for word; these fix the permitted shape - an output may leave forces honestly unresolved, and may never carry a summed score):

[I] Minimal valid output, constructed: Nerin certified-container inspection, one port, next renewal cycle; scarce accredited inspectors are the decisive supplier exposure; remaining four forces recorded as unresolved with supporting questions; pilot cross-training after qualification review, no expansion commitment; reverse if a documented qualified-labor pool makes inspection capacity readily replaceable.
[I] Polished INVALID output, constructed: “five-force score 4.2, therefore invest 40% more and gain 12% margin.” It has no permitted score scale, no economic bridge, no reaction path, and no evidence for either number; see E1 and E8.

Master Part 13, runtime output rule (word for word):

[Local] Output Boundary; dated evidence-linked N/S/B/T/R with unknowns; P by price/cost/investment route; feasible options and provisional action/hold; response scenarios; decisive uncertainty; next observation and reversal trigger. Preserve source, uncertainty and scope at downstream handoff. Attach fact IDs and locators. Put unsupported ideas under “What would have to be true” with required evidence. No numerical score, ranking contribution or inferred result for unassessed elements.

The base runtime's return rule, which states the same spec in appraisal form, is carried word for word inside the Runtime section below. Per the base Job: use the diagnosis as input; if disputed, branch on the disputed premise and explain its effect. Do not select a strategy, prescribe rollout or calculate ROI. The Action field is the appraisal's provisional response type toward the controlling exposure (defend / avoid / exploit / reshape, or hold), with owner and a reversible first step; it is not a rollout plan.

## Elements and edges (Master Parts 3 and 6, verbatim extracts)
Element rows, Part 3 (word for word):

[I] N | Threat of entry; official published JP term: author does not say; operational JP 新規参入の脅威; false equivalent: number of firms already present | [A] 2008 p.3, “New entrants”; potential competitive arrival | R: present competitors are different actors | [I] Compare actual entrant economics with incumbent economics; record feasible/conditional/unsupported, never a universal entry-barrier score | licensing, scale economics, access terms and plausible entrant resources, dated primary records | [Local] branch on entrant identity; ask which entrant could meet the constraint | [C] specialty coffee, p.3 | constructed N-P: competitor can qualify using leased accredited equipment | constructed N-NM: no entry last year proves entry impossible; history alone omits threat | constructed N-BD: expensive assets with a liquid resale market | [I] infer absent entry from expensive assets alone | mixed tags as shown
[I] S | Supplier power; official JP: author does not say; operational JP 売り手の交渉力; false equivalent: every supplier's size | [A] 2008 p.6, “higher prices”; upstream value capture | B: the focal industry buys from S and sells to B | [I] Audit replacement time, input-specific alternatives, forward integration and reciprocal dependence; adverse/offset/unknown | contracts, qualified-alternative quotes and transition costs; one-sided sales claims insufficient | [Local] ask for viable alternative; use named quote proxy with lower confidence | [C] PC operating systems, p.6 | constructed S-P: unique assay material cannot be qualified elsewhere before renewal | constructed S-NM: supplier is famous, so contract terms must worsen | constructed S-BD: two providers rely heavily on this purchaser | [I] mark power from concentration without substitution evidence | mixed tags as shown
[I] B | Buyer power; official JP: author does not say; operational JP 買い手の交渉力; false equivalent: customer satisfaction | [A] 2008 p.7, “forcing down prices”; downstream bargaining | T: alternative function versus negotiating customer | [I] Separate leverage from desire to bargain; record each group's ability, incentive and observed contractual result | purchase concentration, switching work and end-use economics; actual bids preferable | [Local] ask or branch by buyer group; no aggregate average hiding disagreement | [C] owner-operators, pp.12–13 | constructed B-P: one purchaser can credibly make the service internally | constructed B-NM: a vocal small buyer represents all buyer leverage | constructed B-BD: concentrated buyer values uptime more than discount | [I] equate price complaint with demonstrated bargaining power | mixed tags as shown
[I] T | Threat of substitutes; official JP: author does not say; operational JP 代替品の脅威; false equivalent: another brand of the same offer | [A] 2008 p.8, “similar function”; alternative means | R: same-industry offer versus a different way to accomplish the use | [I] Describe task, alternative, total switching effort and performance; actionable/conditional/unknown | customer task observation and comparable delivered price/performance, including doing without | [Local] branch on use; decline numerical ceiling without comparable evidence | [C] remote conferencing versus travel, p.8 | constructed T-P: sensor monitoring replaces periodic manual inspection | constructed T-NM: a renamed incumbent service is counted as substitution | constructed T-BD: alternative works only for nonregulated jobs | [I] infer usable substitution from technical availability alone | mixed tags as shown
[I] R | Rivalry; official JP: author does not say; operational JP 既存競合間の競争; false equivalent: all competition for value | [A] 2008 p.9, “price discounting”; incumbent competitive conduct | N: potential arrival is separate | [I] Observe actual response basis, capacity constraints and exit options; distinguish price matching from differentiated service; no fixed high threshold | dated bids, capacity/exit records and comparable terms; announcements alone weak | [Local] ask for response records; preserve competing explanations | [C] heavy trucks, p.12 | constructed R-P: spare capacity leads to repeated comparable bid matching | constructed R-NM: many logos prove destructive price rivalry | constructed R-BD: rivals serve distinct needs at different prices | [I] equate all active rivalry with lower profit | mixed tags as shown

Quantitative spine, Part 3 (word for word):

[Local] Quantitative Spine: the framework does not compute a force total. [A] Contextual ratio in canonical 2008 p.5 exhibit: EBIT / (average invested capital less excess cash); quotation “earnings before interest and taxes”. [Local] This historical accounting exhibit is not treated as a predictive equation.

The three v0.2 edges that bind this line, Part 6.1 (word for word). E0 is the non-force mediation lock: industry growth rate, technology, government and complements act on returns only through the five forces, never as sixth forces. E9-v0.2 is read subject to settlement ruling 2 above (its locator is corrected to printed p.14 and its threshold wording is superseded by A-S5):

[I] E0-v0.2 | non-force factors (industry growth rate, technology/innovation, government, complements) -> {N,S,B,T,R} -> P | constrains | one-way mediation lock | Never declare growth rate, technology, government or complements a "sixth force" or direct proof of profitability; trace each factor exclusively through how it shifts N, S, B, T and R (2008 reprint pp.9–11; fast growth with low entry barriers and strong buyers still depresses ROIC) | M1: structure mediates macro/complement shifts | fires whenever non-force factors move; short-run demand spikes without structural force shifts leave medium-run ROIC direction invariant
[I] E6-v0.2 | rivalry intensity x rivalry basis (price vs non-price dimensions) -> P | joint effect | one-way upstream lock | Distinguish destructive price rivalry (transfers industry profit pool directly to buyers, especially with identical products, high fixed/low marginal costs, perishable capacity) from non-price competition on distinct features/services/segments (can expand buyer value, raise switching/entry barriers, and support positive-sum profitability across differentiated rivals, 2008 reprint pp.8–9, 15) | M1: basis determines retained vs transferred surplus
[I] E9-v0.2 | multi-force segment/geographic divergence (>1–2 forces differ materially) -> industry boundary split | defines | one-way upstream scope gate | If two product segments, buyer channels or geographies exhibit material structural differences across more than one or two of the five forces (2008 reprint pp.16–17), split the industry boundary and formulate separate positioning/shaping strategies rather than pooling force ratings

Non-links, Part 6.4 (word for word):

[I] Supplier concentration does not mechanically set buyer concentration. Entry barriers do not directly determine substitute performance. Rival count does not determine company competence. Government and complements are context to trace, not extra canonical forces.

Handoff discipline, Part 10 (word for word):

[Local] Bound-by-Edges: a downstream price or channel change reopens E4/E5/E6; input redesign reopens E3/E7; material strategic expansion reopens E8 and any changed boundary. Preserve source, uncertainty and valid scope with every handed field; no stripped “high attractiveness” label is a valid handoff.

## Mandatory self-check list (F4) - verbatim, complete, in the Master's order
Invariants V1–V6, Master Part 6.3 (word for word):

[Local] V1: Is every force tied to the same explicit industry and period?
[Local] V2: Are potential entrants, current rivals, buyers, suppliers and alternate methods distinguished without double-counting unsupported mechanisms?
[Local] V3: Does the selected action address a controlling exposure and carry a capability check?
[Local] V4: Does P identify price, cost or investment routes without a summed force score?
[Local] V5: Are anticipated reactions, alternative explanations and one reversal observation visible?
[Local] V6: Are conditional judgments and unverified quantities still marked uncertain at handoff?

Release checks, Master Part 13.1 (word for word):

| Yes/no check | Yes requires | If no or unknown |
| [Local] Scope, V1/E9-v0.2 | All force records share explicit boundary/date; material structural divergence reviewed | Split/recheck scope or hold |
| [Local] Classification, V2/E0-v0.2 | Actors differentiated and context factors routed through five forces | Repair classification/path; no sixth force |
| [Local] Economics, V4/E1–E7 | Named price/cost/investment routes and conditions; no summed force score | Remove score/unsupported magnitude and request economics |
| [Local] Action, V3/V5/E8 | Capability, response alternatives and reversal observation stated | Reopen affected paths; branch or withhold commitment |
| [Local] Evidence, V6/claim gate | Every factual claim traceable, unknowns retained, teaching exclusions enforced | Withdraw unsupported fact/score, state required evidence and keep output provisional |

The base runtime's closing check, the same list in runtime form, is carried word for word at the end of the Runtime section. This list is run at the end of every output (F9). Nothing may be added to it and nothing dropped.

## Exclusions (F5) - named
1. **structural-move-appraisal Five Forces diagnosis output (line 11)**: this skill appraises a supplied move against a dated diagnosis; it does not re-issue the diagnosis output, and it does not borrow the diagnosis skill's fields.
2. **Sixth forces**: industry growth rate, technology or innovation, government, and complements are never forces; each is traced only through N, S, B, T and R (E0).
3. **Scores and forecasts**: no summed force score, no force average, no attractiveness total, no margin percentage or ROI derived from a force label, no company-return forecast, no superiority claim.
4. **Strategy selection and execution**: no choosing among alternatives the case did not supply, no rollout or implementation prescription, no campaign or conversion prediction, no tactic or execution brief in place of the appraisal.
5. **Published cases as evidence**: the Master's Part 5 cases and their reported outcomes never establish that using the framework causes results, and never serve as assessment material (settlement ruling 5).
6. **Other Porter texts as quotation sources**: the 1979 article, Competitive Strategy (1980) and Competitive Advantage (1985) are lineage only for this line; this skill's only quotation source is the pinned 2008 article. Generic Strategies is a separate entry and is not imported.
7. **Invented apparatus**: no checklist item beyond the Master's self-check list, no section beyond the F3 spec, no hand-off section inside an output.

## Runtime (carried in full from v0.4, word for word)

Runtime
name: five-forces-as-strategy
description: Appraise a supplied strategic move against current policy using a dated industry diagnosis. Trace changed competitive pressures to conditional retained margin, including counterparty responses and decisive uncertainties. Use for access, channel, standards, coordination or supplier-arrangement changes. Route diagnosis, strategy selection and investment decisions elsewhere.
Job: Given a dated industry diagnosis and a specified move, appraise how that move could change structural pressures and the focal firm’s retained margin relative to current policy. Use the diagnosis as input; if disputed, branch on the disputed premise and explain its effect. Do not select a strategy, prescribe rollout or calculate ROI.
1. Fix the comparison and the accounting boundary. Record the move’s components, current policy, focal product/use/buyer/channel/geography, diagnosis date, effective dates and comparison period. Obtain a margin definition with units and consistent cost scope. If missing, give the supported partial appraisal and one blocking request; never invent it. Check comparability using E9. A substantial difference in any force, together with differences that extend beyond that force, raises a tentative boundary question; it does not mandate a split. Preserve unresolved scope alternatives and withhold a pooled conclusion when they lead to different appraisals.
2. Trace only material changes. For each component use dated evidence → changed driver versus current policy → affected force → price, cost or investment line. Mark links observed, conditional or unsupported; keep unchanged premises explicit. A buyer, supplier, channel or complement can occupy different transaction roles. Identify who pays whom for what before assigning an effect. Consider potentially affected forces without filling five boxes. Trace technology, regulation, growth and complements through competitive effects; do not add forces.
3. Test the other side of each material path. Identify the actor’s relevant outside option, incentive to respond, capability, switching/qualification time and reciprocal dependence. Distinguish bargaining leverage from willingness to use it. A powerful actor can benefit from preserving the other party’s volume or quality; a nominal alternative may be unusable within the period. State an evidenced response, or a conditional response scenario and its adverse alternative. Follow only the affected second link back to price, cost, access or rivalry; do not assume every move triggers every force or assign response probabilities.
4. Reconcile payments and services before netting margin. For each material receipt or cost record payer, recipient, assessment base, timing, rebates/refunds and the service it buys. Distinguish a list price, commission base, collected payment and earned net revenue. Where fees overlap, net the same payment once; do not count a lower fee both as extra net receipts and as a second saving. For a channel change, include evidenced acquisition, payment, fulfilment, service, returns and transition costs that remain or move to the focal firm. Lost services and shifted demand are conditional dependencies, not free savings. A cost not supplied remains unknown, not zero.
5. Preserve E7. Apply E7 when the move affects supplier input terms or customer-price recovery conditions. Compare both against current policy in the same scope and period; keep an unchanged condition explicit. The conditions need not both change. Check whether supplier cost pressure and limited recovery coexist, including contrary evidence. If cost pressure is absent or full recovery is evidenced, do not assert adverse retained margin through this channel; assess separately supported effects on their own paths. If a decisive condition is unknown, leave this channel’s margin implication unresolved. If neither condition changes, retain the baseline channel as unchanged rather than attributing it to the move. Supplier concentration, a new gatekeeper or a price quote alone is insufficient.
6. Separate value created from value captured. Ask whether a path reduces real delivery/waste costs or serves additional demand, or instead transfers a payment between participants. Record who can retain the gain under the supplied terms and response scenarios. A larger pool, higher volume or industry-wide relief does not establish the focal firm’s margin. Separate structural pressure from focal receipts and operating costs, and short-lived effects from durable premises. Keep investment exposure separate unless compatible expense treatment is supplied; never count the same expenditure twice. Quantify only with compatible, traceable inputs. Otherwise give conditional direction or an explicit unresolved net effect.
7. Make the uncertainty useful. Locate the first missing or contested link that could change the appraisal, name the observation and period needed to resolve it, and state how a concrete contrary observation would reverse or narrow the conclusion. Revise only affected paths. Do not turn the evidence request into an implementation recommendation. Stop propagation where support ends.
Return a compact comparison, the material evidence-linked pressure paths, a separate conditional retained-margin statement, and counterparty/reversal evidence. Put unsupported possibilities under “What would have to be true.” Name the decisive unknown even when pressure direction is supportable. No force averaging, automatic boundary split, margin percentage from a force label, company-return forecast or superiority claim.
Before answering, check: same comparator/scope/period; each material path traceable with unchanged facts retained; both E7 conditions assessed when either side changes; payments/services and pool/capture reconciled; a decisive reversal and appraisal-only handoff visible. Repair an unsupported conclusion rather than adding a heading.

## Rule reference and provenance (carried in full from v0.4, word for word)

Rule reference and provenance - not extra cases
Framework credit: Michael E. Porter, “The Five Competitive Forces That Shape Strategy,” HBR January 2008, R0801E. This is a library structural-appraisal application, not a new Porter framework. Primary reprint: printed footer p.6 is PDF page 7; p.14 is PDF page 15. Source-derived support is distinct from a library workflow and from practical efficacy.
Source capsule [A]: input-cost pressure harms margins when recovery is limited (p.6); reciprocal dependence and switching costs moderate supplier leverage, and buyer leverage differs from price sensitivity (pp.6–8). Competitive pressures affect prices, costs and investment; different rivalry bases have different economics (pp.6,8–9). Context factors work through the forces (pp.10–11). Shaping can redistribute value or enlarge the pool, provoke adverse feedback, and leave capture to bargaining (pp.14–16). Large differences in any force together with differences beyond it suggest, rather than require, distinct industries (p.14). These are paraphrases; no source illustration is reproduced.
Rebuild source [I/the library]: Exact v1.2 Master, observed revision AIABs580sXmZAFrZ579riAfG-zxhMNAzpqZjofSCbsZbmWDP5ElUQ0aD4ciLiZ9ob8R4VarD67SYcwx8k1b4MqOXrg6F2Q4v5diG8JS_Cw4. Operative recovery uses source/element/mechanism and non-case operating records in Tab 1, especially M1/M3, E3/E4/E6/E8 and V2/V4–V6; Strategy precision revision v0.2 (t.q4dfec5cpyhg), A-S1/A-S4–6 and H1–3/H5–6; case-free P1/P2 correction for pagination and nonexclusive mechanisms. H4’s strategy-choice obligation is outside this job. Superseded E9 counts/automatic split and any unsupported old E7 association are not operative.
Preserved repair [I/the library]: v0.2.1 active Rule reference and exact independent R1 applied-delta ruling. E7’s either-side activation, combined state, unchanged baseline, non-firing and unknown branches are preserved. E9’s conjunction, tentative status and printed p.14 locator are preserved. The receipt supports that earlier delta, not this rebuild’s performance or a new independent acceptance.
the library design map: step 1 narrows H1/H2 to a fixed supplied move and comparator; steps 2–3 adapt H2/H3, M1/M3 and E8 to changed-driver and reciprocal-response appraisal. Steps 4–6 operationalize the Master’s price/cost/investment bridge, capability/cost dependencies and industry-versus-firm safeguard with a payment/service reconciliation. This reconciliation is a library accounting safeguard, not a Porter equation. Step 7 adapts H6 to a reversal observation without choosing another strategy. Output categories, missing-data requests and checks are the library policy. The primary supports their economic motivation, not a measured universal causal effect.
Owner boundary: Full tie correction, approved 16 December 2026 governs. This is the one core-20 Master rebuild, prepared after reported parity, without using prior case outputs, scores or judge reasoning as design input. The older parity-completes disposition is superseded. A future single retest uses three entirely fresh cases and internal reviewer alone; another parity eliminates, only a substantive win ships, and a loss routes via another reader to internal reviewer before changes. No run or judging is authorized in this preparation.
Packaging: case-free by explicit owner instruction, so no worked pair or prior fixture is embedded. The Master and all earlier artifacts remain intact. This document and a separate fresh public-evidence packet/rubric are private Working preparation only. No model execution, external transfer, internal reviewer, publication, scheduling, ACL change, Index edit or final filing is performed. Static source alignment and readback do not establish lift or completeness.

## Reader layers (F8)
Every delivered output follows the fixed order: ① まず3行 box first (three lines, plain words, no evidence tags and no rule numbers); then ② the full framework output, unchanged in substance, in the F3 fields; then ③ the plain-explanation block in the form the plain-explanation rule at the end of this file prescribes. Limits: at most 3 jargon terms in ① and ③, each explained at first use; one running example; one analogy at most; ① and ③ never claim more than ②.

## Internal self-check gate (F9)
Before any output from this skill goes to judging, it is checked against F3 (every field present, holds explicit), F4 (the full list, run item by item), F5 (nothing excluded appears), F6 (no section beyond the spec) and F8 (layer order and limits). The result is recorded with the build. The gate is internal: its text never appears inside a delivered output. A failed or unrun gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## Test hooks (F10)
The Master's Part 12 test pack (P00–P11, R01–R16) runs against this skill unchanged; the pack itself is never copied into the skill. Scored runs use only the cold cases named in the line's brief.

## Full-sweep log (F7: D1–D21 and Gate 1, recorded with this build)
- D1–D4, D6, D14 (positioning-specific classes): not applicable to this framework's output form; checked - the output carries no positioning sentence, no compact-field expansion, and ①/③ explain every term they use.
- D5: fixed by the F8 order - ① first, framework output second, plain block last.
- D7: the credit line is the F1 form, character-identical to the base runtime's framework credit.
- D8: every quotation in this skill was verified against the held R0801E PDF at this build (method: pdftotext of the archived PDF, whitespace-normalized substring search, printed-page mapping printed = PDF − 1): “New entrants” printed p.3; “higher prices” p.6; “forcing down prices” p.7; “similar function” p.8; “ceiling” p.8; “price discounting” p.9; “earnings before interest and taxes” p.5; “undermine” p.16; the “Defining the Relevant Industry” sidebar at printed p.14. All found at their Master locators.
- D9: exclusions named in F5, including the sixth-force ban (E0) and Generic Strategies.
- D10: the output fields are the Master's Part 2 fields exactly; no custom grid.
- D11: the decision trail and evidence ledger are inside the F3 spec and are produced in every output; unresolved fields are held explicitly, including the horizon (boundary cycle) in every Boundary field.
- D12: no section beyond F3 in any output; no hand-off section.
- D13: outputs stay appraisals; the Action field names a response type and a reversible first step only, never a tactic or execution brief.
- D15/D16: the self-check list is the Master's own (V1–V6 plus the Part 13.1 five), reproduced complete and in order; the superseded E9 threshold wording is not carried as a rule (settlement ruling 2).
- D17: no exposure is declared settled without its evidence state; four of five forces are held unresolved in the C12 output, two in C9 and three in C11, each with its missing-evidence rule named.
- D18: the diagnosis/appraisal boundary is stated in F5 item 1 and held in all three outputs; buyer, user and decider roles are kept separate inside the B records.
- D19: every fact in the outputs is a case fact or is marked as an inference or as not supplied; no number appears that the case did not supply.
- D20: all three outputs use the identical field structure and the same completeness standard.
- D21: no evidence tags, rule numbers or builder labels appear in ① or ③; tags appear only inside ②'s decision trail, where the Master puts them.
- Gate 1 (prevention-pack section C): (1) F3 blocks character-compared against the Master - each block in the F3 and Elements sections is a programmatic extract of the fresh Master export, so the comparison is exact by construction and was re-verified by substring containment after assembly; (2) self-check count: V1–V6 = 6 of 6, Part 13.1 checks = 5 of 5, none added, none dropped; (3) section list compared against the Master's prescribed parts - the skill's sections are the template's F1–F12 parts plus the carried Runtime and Provenance, no others; (4) exclusions scanned against the Master's exclusions by name (Part 1 boundary, Part 6.4 non-links, Part 9 limits, supplement case exclusions). Gate 1 result: PASS by the builder's self-check.

## Custody (F12) and changelog
- v0.5 is a new version saved as a new Doc beside v0.4; v0.4 and the Master are untouched; the Master Index is not edited.
- What changed from v0.4: the Master settlement is recorded (E9 correction made explicit with its corrected locator); the Master's output specification (Part 2 and Part 13) and self-check list (Part 6.3 and Part 13.1) are carried verbatim in dedicated F3/F4 sections; the element rows and the E0/E6/E9 edges are carried verbatim; exclusions are named in F5; the reader-layer order, the internal self-check gate and the test hooks are stated as F8/F9/F10; the sweep log is added. The v0.4 Runtime, its Rule reference and provenance, and its plain-explanation rule and check are carried in full, word for word. Nothing was removed, condensed or rewritten.

Plain-explanation output rule (the library) - added in v0.4, 2026-12-19
Every output of this skill ends with a plain-explanation block (the library), placed after the full framework output, never instead of it:
- 結論 (one sentence): what to do.
- なぜ (2 to 3 sentences): the real cause, in everyday words.
- 次にやること (up to 3 concrete actions, this week).
- スタッフへの伝え方 (2 to 3 sentences the reader can say as is).
No unexplained jargon. If a term is needed, explain it once in plain words. The block must say the same thing as the framework output: no new claims, no softening of the result.


Plain-explanation check (the library) - added in v0.4, 2026-12-19
Plain-explanation check (the library): a reviewer who has not seen the framework output reads only the plain-explanation block, as a small shop owner with no marketing background, and answers: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match the full framework output? All three must pass. If one fails, fix the skill and the template, not just that output.
---

## Version note (2026-12-27)
- v0.7.1 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `structural-move-appraisal` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** Five Forces as Strategy / 戦略としてのファイブフォース
- **Subject:** Strategy
- **Core question:** Would this move leave us with more money?
- **Template slide count:** 3
- **Visual layout and drawing structure:** before and after: a line for each of the five forces from today to after one planned move; the line that falls is red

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
