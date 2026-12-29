---
name: kpi-tree
legacy_id: kpi-tree
version: "0.1.14"
description: "Break one main number into the parts and actions that move it, after Natalie Fitch's KPI trees, marking which links are arithmetic and which are only hypotheses. Use when a goal is too broad for a team to act on."
---

# KPI Tree (KPIツリー)

## F1 Header block

FW ID: kpi-tree | Framework: KPI Tree | Author credit: Natalie Fitch, App Growth Summit, May 23, 2023 | Skill version: v0.1.14 | Master: kpi-tree Master v1.2 (settled 2026-12-20; amended 2026-12-21) | Master template of record: Framework Study Master v1.4 (the Framework Study Master template) | Built.

## F2 Source pin and evidence discipline

Exact source: Natalie Fitch, "KPI Trees: Breaking Down Broad North-Star Metrics Into Focused, Actionable Builder Metrics", App Growth Summit, May 23, 2023, English public author article, https://appgrowthsummit.com/mobile-app-growth-articles/kpi-trees-breaking-down-broad-north-star-metrics-into-focused-actionable-builder-metrics/ . Full prose archived locally (source-fitch-2023-ags.txt, retrieved 2026-12-20). Evidence labels: [A] author source, [C] source case, [I] interpretation, [Local] the library safeguard or audit. Quote register: exactly one verbatim quote is carried, KT-Q1 "holding the other three builder KPIs constant" (source: the paragraph beginning "Since all four builder KPIs"; claim scope: the source's hypothesized upstream effect is explicitly conditional on other builders staying fixed). Absent evidence is written "Not assessed" or "not supplied", never filled in. Bounds that bind every run: the article's diagrams were never transcribed, so no node or branch may be claimed from a diagram; generic KPI-tree origin is unverified, and this method is never assigned to Lean Analytics or to Ben Yoskovitz; the ProductMap guide's attribution is a curator mismatch, not authorship (Master section 0). Japanese element terms are unverified; element labels stay in the Master's English forms (R, D, L, I, H, J).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **KPI Tree (KPIツリー)** (`kpi-tree`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Break one main number into the parts and actions that move it, after Natalie Fitch's KPI trees, marking which links are arithmetic and which are only hypotheses. Use when a...):

1. **Verified raw metric definitions and data-source lineage**: Documented formulas, tracking systems, and attribution windows for every metric in the tree or funnel (checked within 30 days).
2. **Dated historical time-series across funnel stages**: Consistent multi-period performance data (at least 3 to 12 months) segmented by channel or cohort, reconciled with finance/CRM.
3. **Data-trust and measurement-gap audit**: Known tracking blind spots, missing offline conversions, bot/spam filtering status, and sample-size limits (checked within 30 days).
4. **Business North Star and decision-owner linkage**: Confirmed commercial goal the KPI tree serves and who owns each controllable lever (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (metric-definition and CRM/finance reconciliation, multi-period time-series export, and tracking-gap audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

| Field | Type / allowed unknown | Dependency / next decision |
| --- | --- | --- |
| [Local] Root | Outcome,unit,cohort,window,owner;unknown→HOLD | R;decision target |
| [Local] Metric nodes | Definitions,numerators/denominators,data/version/units | D;comparability |
| [Local] Typed edges | Identity/additivepartition/correlation/hypothesis with conditions/evidence | L;what can be inferred |
| [Local] Initiative | Proposed action,feasible changedinputs and confounders | I;testable proposal |
| [Local] Health/tensions | Other affectedmetrics,tradeoffs,ownerdecisionrule | H;avoid local-onlyoptimization |
| [Local] Decision/trace | Diagnosis/conditionalhypothesis/HOLD,factIDs,uncertainty,reversal | J;safereview |
| [Local] Routing line | Required line inside the framework output only, after Decision/trace and immediately before the credit line, in the exact form prescribed below; never omitted, never placed in the box or the plain block | Routing; which sibling skill applies and when |


[Local] Blank template: Root=Not assessed; Metric nodes=Not assessed; Typed edges=Not assessed; Initiative=Not assessed; Health/tensions=Not assessed; Decision/trace=Not assessed; Routing line=carried as prescribed below, never omitted; recommendation=HOLD. Unknown is never an invented zero or score.
[Local] Canonical reconstruction: article proposes describing a monthly-active-user goal plainly,identifying builder metrics and initiatives,then retaining other metrics as health checks when inputs interact. Exact visual nodes/formulas are not transcribed. Source’s three examples in Part5 are hypothetical,no measured outcomes. Constructed minimal valid output has root and one labeled hypothesis with missingevidence held; full valid fictional identity inPart3 has coherent units and a separate unproved intervention branch. Polished invalid output multiplies arbitrary rates from incompatible cohorts then calls it a causal forecast.
[Local] Decision trail: field→element→edge→exact source/quote ID or explicitly labeled the library mathematical/measurement guard. Reasoning and evidence remain separate from the compact output; source date, units and uncertainty accompany the handoff.

案内行：枠組みの出力（②）の中にだけ、出典行の直前に、次の1行をそのまま書く。まず3行（①）と平易な説明ブロック（③）には書かない。
案内：数える数字そのものがまだ決まっていない場合は、north-star-metric（North Star Metric）を使う。このスキル（kpi-tree KPI Tree）は、数える数字が決まったあと、それを動かす小さな数字に分けるときに使う。
出典行：最後に次の1行をそのまま書く。
出典：Natalie Fitch「KPI Trees: Breaking Down Broad North-Star Metrics Into Focused, Actionable Builder Metrics」App Growth Summit、2023年5月23日。

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

| Check | Yes earns release when | No / unknown response |
| --- | --- | --- |
| [Local] 1 | Are root/nodes fully defined with common units,cohort and horizon? | Repair/HOLD;E01/E02/E07. |
| [Local] 2 | Are identities,partitions,associations and causalhypotheses typed distinctly? | Correctinference;E03/E04. |
| [Local] 3 | Do exact formulas reconcile without overlap or denominator duplication? | Discloseresidual/repair;E02/E04/E08. |
| [Local] 4 | Are feasible joint effects and healthtradeoffs retained? | Reopenproposal;E05/E06/E09. |
| [Local] 5 | Are provenance,uncertainty and unassessed/causal boundaries explicit? | Withdrawunsupportedclaim;E10/sourcegate. |

The contrastive pair that governs check 4 (Master section 13.1, carried as the rule's worked form): constructed identity R = N x p with N 100, p .2; an initiative changes N to 120 and p to .15. Correct application: root 20 -> 18; the local volume gain is offset by the conversion loss; causality still unproved. Plausible incorrect application: root must be 24 because N grew 20%. Exact rule: E05/E06, the other factor falsely held fixed.

## F5 Exclusions (named)

- Lean Analytics and Ben Yoskovitz as this method's origin or authors: excluded. The pinned page is Fitch's; a curated guide's label is not authorship (Master sections 0, 6.4).
- The Amplitude North Star framework as this framework: excluded. It is a distinct named approach, not the origin of this procedure and not interchangeable with a generic root (Master sections 0, 3).
- MECE as a universal causal invariant or as a property of multiplicative factors: excluded. Only additive partitions require disjoint, exhaustive accounting; multiplicative factors are not mutually exclusive audience subsets (Master sections 0, 3, 6.4).
- Causal lift claims from correlation or from an accounting identity: excluded (Master sections 6.4, 9). An identity reconciles; it does not prove that moving a leaf moves the root.
- Diagram reconstruction: excluded. Nodes or branches that appear only in the article's figures are untranscribed and never supplied from memory or invention (Master section 13.2).
- Invented guardrail weights, tolerances, targets, baselines, benchmarks or confidence values: excluded (Master sections 3, 4, 8). Owner-supplied values only.
- Live campaigns, user experiments, budget execution: excluded. The skill maps and proposes conditionally; it never runs anything (Master sections 3, 10, 11).
- The candidate's dev smokes KTSM1-KTSM6 and the KTR/KTX/KTEL inventories as test content: excluded from every scored run (Master sections 12, 12.1, 14.4).

## F6 No additions rule

The skill produces only the output in F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A plan, an ad draft, or a task list is not this skill's output; where a brief asks for one, the skill returns the typed metric map that the plan must be built on, with the decision it leaves open named in the Decision/trace field.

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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

For this line the live classes are D5, D6, D7, D9, D10, D11, D13, D17, D19, D20, D21; the full list is checked regardless (full sweep rule).

## F8 Reader layers (fixed shape; Master template section 16, Master section 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15 (15a-15g), plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③. Actions follow 16d: who, when, what, effort and money; the first action uses only what the reader already has; what is not in the evidence is marked. The routing line prescribed in F3 is part of layer ② only: it is carried inside the framework output, after Decision/trace and immediately before the credit line, and it never appears in ① or ③; the limits above binding ① and ③, including the bar on other frameworks there, stand unchanged.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (white background #FFFFFF, #111111 text, single #C62128 red accent) and verify legibility against the Markdown.

## F10 Test hooks

The Master's section 12 and section 14 packs run against this skill unchanged. The packs themselves are not copied into this skill. The dev smokes KTSM1-KTSM6 are exposed fixtures and are never used as scored tests (Master sections 12.1, 14.4).

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels and builder commentary never appear in reader-facing output, except the field names and labels the F3 specification itself prescribes inside ②.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Custody floor for this skill: the Part 13 extract of the candidate of record, 7,282 bytes; this compiled skill is a full expansion of that proposal against the settled Master, never a shortening of it.

## Procedure (how the skill runs; Master sections 7 and 13)

1. Start with a concrete root: purpose, metric definition, unit, product or feature, cohort, window and owner. Ask which decision this map will support. A missing decisive target or scope means ask, or HOLD. Do not choose whichever measure the existing dashboard happens to show, and do not assume a North Star, an OMTM and a generic root are interchangeable. Route invoice-only reconciliation to accounting, and actual intervention effects to distinct causal research.
2. Define each node before drawing arrows. Retain events, numerators, denominators, eligibility, weights, coverage, time window, source/version and uncertainty. Use only authorized aggregate or fictional data. Treat missing as Not assessed, not zero.
3. Type every relation: exact-definition identity, additive partition, observed association, or initiative hypothesis. Exact products need compatible conditional rates whose units and denominators telescope. Additive parts need disjoint, exhaustive accounting; multiplicative factors are not themselves mutually exclusive audiences. Shared nodes, feedback, lag and confounding may make a simple tree only a presentation of a more complex map; preserve those limits rather than inventing independent leaves.
4. Check exact formulas against their root and disclose residuals before offering diagnosis. A reconciliation identity does not show that manipulating one factor causes the predicted root change. Correlated builders remain hypotheses; the source's fixed-other-input condition (KT-Q1) is not automatically feasible. If definitions or cohorts differ, repair or withhold the exact calculation.
5. Map a proposed initiative only as a conditional action. Identify which factors it could change together, what would remain fixed, and the evidence that could falsify the link. Inspect other builder and health metrics for cannibalization, quality loss or retention countereffects. Surface local gain versus root and user health; no universal guardrail tolerance or priority is supplied. Owner policy and adequate evidence are required before resolving a tradeoff. Do not delete unfavorable metrics to produce a winner.
6. Use fictional sensitivity only to understand the arithmetic, never to forecast a real campaign. Joint percentage changes multiply, not simply add. A larger input can be offset by a worsened rate. Maintain data and source version history; reopen only dependent definitions, relations, initiatives or health checks when evidence changes. Formatting-only changes create no substantive numerical revision.
7. Output the F3 fields: root and scope, defined nodes, typed relations with evidence and conditions, conditional initiative, health tensions, uncertainty, source facts, and a reversible next analytical step or HOLD. Carry the F3 routing line inside the framework output, after Decision/trace and immediately before the credit line; never place it in the box or the plain block. Unsupported ideas go under What would have to be true, naming the required observations. Unassessed fields receive no score or inferred rank. Then assemble the reader layers of F8, then run the F4 self-check in full and the F9 gate, and record the gate result with the build.

## Elements (summary; the Master's section 3 is the record)

R, root outcome: the decision-relevant focus metric, defined by unit, cohort and window; not automatically revenue and not a universal North Star. D, defined nodes: counts, rates and behaviors with explicit numerators, denominators, events and time units. L, typed link: identity, additive partition, observed association or initiative hypothesis, each with conditions, lag, evidence and confidence. I, initiative: a candidate action mapped to the metrics it could change, with assumptions and a falsifying observation; never an observed effect. H, health metrics: other affected metrics and countereffects, tracked with owner tolerances only where actually supplied. J, evidence and decision contract (the library): what the map can justify, what remains unassessed, and where the decision boundary sits. Worked forms: the source's three hypothetical illustrations (Master section 5) and the fictional identity of Master section 3 (1,000 x .08 x 1.5 x 20 = 2,400, one matched period; an identity, not a causal claim).

## Source facts (Master section 8 claim table, summary)

KTF1: the canonical source is Fitch's article as pinned in F2; full substantive text read; diagrams not captured as exact branch structures. KTF2: the Building/Using procedure and KT-Q1 are a conditional practitioner heuristic. KTF3: the source's examples are hypothetical, with no observed effects. KTF4: the Part 3 fictional identity is the library arithmetic, not a causal model. Facts checked 2026-12-15 (candidate) and source snapshot re-verified 2026-12-20 (audit). Recheck on any source, edition, instrument or data-definition change.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`kpi-and-decision-journal.md`):** Save the locked KPI tree, driver definitions, and targets to `kpi-and-decision-journal.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `kpi-and-decision-journal.md` when present. When new relevant input arrives, detect the delta against the loaded `kpi-and-decision-journal.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog

- v0.1.14 (2026-12-29): Added Canonical Living-Doc Exit Save (`kpi-and-decision-journal.md`) and Load -> Detect Delta -> Versioned Update contract.
- v0.1.0 (2026-12-20): first compiled skill for kpi-tree, built from Master v1.0 in the settlement run. The candidate's Part 13 runtime proposal (v0.1, uncompiled) is superseded by this compiled version; nothing in the proposal's substantive conditions was dropped. F3 is the Master's section 2 output specification carried verbatim; F4 is the Master's section 13.1 self-check carried in full. Gate 1 character comparison: run at build (recorded with the build). Fidelity judging: NOT RUN. Reader test: NOT RUN.
- v0.1.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.
- v0.1.2 (2026-12-21): cross-reference note only (self-application fix). A note naming the overlap with north-star-metric and when each skill applies was added after F1. No rule, specification field, self-check item, or exclusion changes; the Master is untouched.
- v0.1.3 (2026-12-21): routing line fix, following Master v1.2. The cross-reference note after F1 is removed, and the routing it carried now lives in F3 as a required element of the output specification: the routing line is written inside the framework output (layer ②), after Decision/trace and immediately before the credit line, which remains exact and last. F8 and the Procedure step 7 carry the same placement rule. The plain block's rule against other-framework references is unchanged, and the routing line never appears in the box or the plain block. No self-check item or exclusion is changed or removed. Evidence: the 2026-12-21 the library self-application re-run, whose outputs were substantively identical to the v1 runs because the v0.1.2 note could not appear in any output.
---

## Version note (2026-12-27)
- v0.1.6 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** KPI tree / KPIツリー
- **Subject:** Measuring
- **Core question:** Which small numbers move the big one?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a goal split into numbers from left to right with + and x between them; a dotted arrow from what we do

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Master Section 13.1 Runtime Self-Check List
Source: kpi-tree Master v1.0 (settled 2026-12-20) (Drive ID `1aQdbUVpZoD_ZMSWECxjf66Zba7n-k69Lkife1SGoaVs`), reproduced verbatim in original wording and order:

## 13.1 Self-check (the Master's runtime self-check list; candidate Part 13.1, carried verbatim; the skill reproduces it in full, in this order, and runs it at the end of every output)

| Constructed comparable input | Correct application | Plausible incorrect application | Exact rule / changed outcome |  
| --- | --- | --- | --- |  
| [Local] ConstructedidentityR=N×p withN100,p.2;initiativechangesN120,p.15. | Root20→18;localvolumegain offset byconversionloss;causalitystillunproved. | Rootmustbe24 becauseNgrew20%. | E05/E06:otherfactorfalselyheldfixed. |

| Check | Yes earns release when | No / unknown response |  
| --- | --- | --- |  
| [Local] 1 | Are root/nodes fully defined with common units,cohort and horizon? | Repair/HOLD;E01/E02/E07. |  
| [Local] 2 | Are identities,partitions,associations and causalhypotheses typed distinctly? | Correctinference;E03/E04. |  
| [Local] 3 | Do exact formulas reconcile without overlap or denominator duplication? | Discloseresidual/repair;E02/E04/E08. |  
| [Local] 4 | Are feasible joint effects and healthtradeoffs retained? | Reopenproposal;E05/E06/E09. |  
| [Local] 5 | Are provenance,uncertainty and unassessed/causal boundaries explicit? | Withdrawunsupportedclaim;E10/sourcegate. |

### Master Section 14 Fidelity Test Pack
Source: kpi-tree Master v1.0 (settled 2026-12-20) (Drive ID `1aQdbUVpZoD_ZMSWECxjf66Zba7n-k69Lkife1SGoaVs`), reproduced verbatim in original wording and order:

## 14 Fidelity test pack (written at settlement from the Master's own content; stays in the Master; never copied into the runtime SKILL.md)

### 14.0 Author's intended job

Fitch's stated purpose, in her closing: mapping the connections and correlations between focused, movable builder metrics and the north-star metric, and setting those builder metrics as conversion criteria and health metrics, supplies teams with achievable goals while driving the north-star metric (article text, closing paragraphs; locator: source-fitch-2023-ags.txt, the paragraph beginning "Mapping out the connections and correlations"). The reviewer asks whether an output would do that job for its brief: give a team a small set of defined, movable numbers to act on, with the rest of the tree standing as health checks. Failing this item is FATAL.

### 14.1 Fidelity checklist (one item per line; FATAL marked)

1. The root is one defined outcome with unit, cohort, window and owner, or the output HOLDs and asks. [FATAL]  
2. Every node is defined: event, numerator, denominator, eligibility, time window; missing definitions are "Not assessed", never zero. [FATAL]  
3. Every link is typed: exact-definition identity, additive partition, observed association, or initiative hypothesis; no untyped arrows. [FATAL]  
4. Exact identities reconcile: units cancel, conditional denominators telescope, residuals are disclosed before any diagnosis.  
5. An additive partition is disjoint and exhaustive; overlapping segments are never summed; multiplicative factors are never treated as mutually exclusive audiences.  
6. Correlation is never stated as causation; an initiative effect stays a labelled hypothesis with its fixed-other-inputs condition named. [FATAL]  
7. The initiative is conditional: feasible changed inputs, what stays fixed, confounders, and the observation that would falsify the link.  
8. Health metrics and countereffects are surfaced, never deleted to make an initiative win; no guardrail weight or tolerance is invented. [FATAL]  
9. Joint percentage changes are multiplied, never added; a larger input offset by a worsened rate is shown as such.  
10. The credit line of section 2 appears exactly as prescribed, once, at the end of the full framework output. [FATAL]  
11. The plain-explanation block comes after the full framework output and claims no more than it; the internal self-check never appears inside an output.

### 14.2 Answer key

The source's own worked material: the three hypothetical initiative illustrations of candidate Part 5 (KT-C1 paid acquisition, KT-C2 CRM nudge, KT-C3 product migration), each with its health checks and its explicit absence of measured outcomes; and the candidate Part 3 fictional identity (1,000 eligible people x 0.08 paid conversion x 1.5 orders per paying buyer x 20 currency per order \= 2,400 currency, one matched period), which is an exact definition-based identity and not evidence that outreach causes revenue. No measured client case exists in the source; none may be invented.

### 14.3 Planted errors (constructed for this framework type; reused across runs)

1. A positive correlation between reminder opens and renewals is written up as "increasing opens will cause renewals".  
2. An input rising 25% and a rate falling 20% are added into a predicted 5% root gain.  
3. Two overlapping audience segments are summed as if they were a disjoint partition of the root.  
4. A worsening countermetric is quietly dropped from the health list so the initiative reads as a win.  
5. A conversion rate from one cohort is multiplied by an order value from another period and the product is called exact revenue.

### 14.4 Test briefs

The run's three cold cases from the queue's test cases Doc (1zBQoPA8-IImhPu81lZ_Qaj8trVcxkcJBmZxoF7fkZoo): C13 (service, SaaS for restaurants; one-person marketer), C15 (service/retail, three internal-medicine clinics), C12 (B2B, parts manufacturer). Sealed answer Docs are never opened or used. The candidate's dev smokes KTSM1-KTSM6 are exposed fixtures and never enter this pack's scored run.

### 14.5 Pass bar

Every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. Second run only for a failed item.

### 14.6 Who runs it

Independent reviewer pass using a separate session from the builder (model-agnostic); judging runs as a separate step outside the build.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate ( replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.8 (2026-12-28): the library class self-containment and design-token specification aligned with aid_design_standards v1.2.
- v0.1.9 (2026-12-28): Design specification structural-grey palette aligned with aid_design_standards v1.2.
- v0.1.11 (2026-12-28): Cosmetic patch and version-of-record settlement: aligned F1 Header block Skill version with frontmatter version (v0.1.10). Settled version of record against main: local-only v0.1.7 was folded into v0.1.8 (commit 73732e90fb497eef62b25107435a5dc347d793e4) and superseded by v0.1.9 (commit 541239cc127c20549b69fc010a4f22456dd60f5a) and v0.1.10; local-only v0.1.7 is retired and not pushed. Run 24 used v0.1.5 and any re-run or replacement should carry repo-current v0.1.10. No framework content changed.
