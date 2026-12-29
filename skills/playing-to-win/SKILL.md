---
name: playing-to-win
version: "0.5.3"
description: "Make one strategy choice through five linked questions, after A. G. Lafley and Roger L. Martin: aspiration, where to play, how to win, capabilities, systems. Use when a business must choose a market and a way to win in it."
---

# Playing to Win (戦略の5つの選択)

## F1 Header block

- Canonical slug: playing-to-win
- Framework name: Playing to Win (the Strategy Choice Cascade)
- Author credit: A. G. Lafley and Roger L. Martin, Playing to Win: How Strategy Really Works (Harvard Business Review Press, 2013)
- Skill version: 0.5.3 (2026-12-26, working draft. Built on 0.4.2, the first skill built against a Master of record for this line, 2026-12-20, which replaced the article-based SKILL-v0.3)
- Master: playing-to-win Master v1.1 (settled 2026-12-20)
- Job of this skill: take one scoped competitive decision and produce one strategy choice record: five integrated choices (Winning Aspiration, Where to Play, How to Win, Must-Have Capabilities, Enabling Management Systems) with their evidence trail, fact sheet and decision status, in the output specification of F3, followed by the reader layers of F8.

## F2 Source pin and evidence discipline

- Pinned source: the Master above. Its canonical pin is the 2013 book (ISBN 9781422187395), whose text is NOT HELD: verified canonical [A] quotes are 0, and no book page locator exists in the Master. The Master's framework elements rest on its marked layers: [secondary] cross-checked secondary reporting of the book (four independent sources, 2026-12-20), [P] later-author lineage (Roger Martin's January 5, 2026 article) and named practitioner material (Roberto Ki, Aydoo), and [Local] design (the output contract, edges E1-E8, invariants V1-V5).
- Evidence labels: [A] the pinned primary text; [C] an author's documented case; [I] interpretation; [P] named later-author or practitioner material; [secondary] cross-checked secondary reporting; [Local] a local design choice.
- Every sourced rule carries its locator (Master section). Evidence absent from the Master is written "not supplied", never filled in. No rule, quote, number, threshold or case may be used that is not in the Master.
- Edition discipline: the 2025 expanded edition is excluded from the pin; Martin 2026 material is lineage [P], never backdated to 2013; secondary material is never presented as the authors' verbatim words and never carries a page cite; published Japanese equivalents of the choice names are unverified, so outputs use the English element names and plain-language Japanese explanations. v0.5.0 changes this for the reader-facing record: the five choices are headed by plain Japanese everyday labels, with the English name in brackets, because the English abbreviations were unexplained jargon for a solo owner. These labels are the library's everyday wording, not claimed as published Japanese translations.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Playing to Win (戦略の5つの選択)** (`playing-to-win`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Make one strategy choice through five linked questions, after A. G. Lafley and Roger L. Martin: aspiration, where to play, how to win, capabilities, systems. Use when a...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

=== OUTPUT SPECIFICATION BEGINS ===
## Output specification (playing-to-win Playing to Win)

A finished output is one strategy choice record for one named scope. It contains the fields below, in this order. A provisional record may contain unknowns, visibly marked; a decision-ready record may not hide a decisive unknown. All contract and scoring fields are the library design [Local]; the five choice fields are the framework's own, in the Master's order (EL1 to EL5).

1. Scope/version: business, decider, geography, date, horizon. No unknown decider or unit for release.
2. 勝ちたい姿（Winning Aspiration）: one testable ambition statement plus metric hypothesis. Horizon/metric can be provisional, visibly marked.
3. どこで勝負するか（Where to Play）: included/excluded markets, customers, offering, channels and activity boundary. Unknown dimensions are recorded, never universal by default.
4. どう勝つか（How to Win）: conditional advantage proposition, alternatives and comparative evidence. Provisional until the decisive comparison is checked.
5. 勝つために必要な力（Must-Have Capabilities）: named capabilities, observed current state, gaps, owner and lead time. Gap estimates are allowed with source/confidence.
6. 続けるための仕組み（Enabling Management Systems）: mechanisms, owners, cadence and observations linked to 勝つために必要な力. Proposed systems are allowed with an untested flag.
7. Activity-boundary check (only when a boundary choice is material): activity, outside option, evidence for the three checks (strategic benefit; retained value; competitive exposure), and a status per check: supported, refuted or unknown. An unknown check means unresolved; a failed or unknown condition withholds this draft's approval of that outside option and does not by itself order integration.
8. Evidence trail: field IDs to source IDs, dates, units, assumptions, contradictions. Absence must be explicit.
9. Decision status: one of hold / investigate / reversible trial / commit within authority. No omitted status.
10. Blank template, filled in or carried with unknowns marked: scope=__; decider=__; date=__; horizon=__; 勝ちたい姿=__; どこで勝負するか 入れる=__, 外す=__, 活動の範囲=__; どう勝つか=__, 比べる相手=__; 必要な力 現状/足りないもの/かかる時間=__; 続ける仕組み 担当/頻度/確かめ方=__; boundary-condition record=__; evidence IDs=__; unresolved facts=__; next reversible step=__; reversal observation=__; status=__.
11. Fact sheet (claim gate): a table of Claim ID | Supporting source or case evidence | Locator | Date/scope | Last checked. "Not verified" is used when verification did not occur. Facts and proposed choices remain separate. Unsupported ideas go under "What would have to be true", naming the observable evidence required and the affected decision; this is not a disguised factual assertion. Dependent commitments are withheld when decisive evidence is missing; supported unaffected fields are retained.
12. Decision trail (kept with the record, in separate notes): alternative configurations considered, dated observations, why evidence was accepted, confidence, dissent, edge checks E1-E8, and the reversal observation. A missing source is never replaced by eloquent reasoning.
13. Credit line: the last line of the output is exactly this line:
Framework: Playing to Win, A. G. Lafley and Roger L. Martin (2013). Source status: the 2013 book text is not held; this output rests on playing-to-win Master v1.0 and its marked [secondary] and [P] layers.

Additions of v0.5.0 (the library design, not part of the Master text; they add content inside the fields above and never remove or reorder a field):

P. 取引先・お店のもうけの確認（Partner / Venue Economics Check）：商品を、お店、飲食店、卸、販売の仲介などを通して売るときは、項目4「どう勝つか」の前に必ず確かめる。
   - 取引先は、1テーブル、1棚、1注文、1枠あたり、いくら残るか。今の売り方と、こちらの提案の売り方で、それぞれ書く。
   - 数字がなければ「要確認」と書き、取引先に聞く一言を添える（例：「この商品に替えると、お店にはいくら残りますか」）。
   - 取引先に残るお金が減る提案は、「どう勝つか」の根拠にしない。取引先に残るお金が増える場所を、勝負する場所の候補にする。
   - この確認は、項目8の根拠の記録と、項目11の事実の表にも書く。

S. 看板用の商品と、数を売る商品（Prestige / Showpiece SKU）：信用や評判をつくる高い看板用の商品があるときは、項目3「どこで勝負するか」と項目7「活動の範囲の確認」で、その役目を分けて書く。
   - 看板用の商品：何のために残すか（信用、話題、ブランドの格）。売る本数で勝負しないなら、そう書く。
   - 数を売る商品：どのお客さん、どの場面で本数を稼ぐか。
   - 看板用の商品を、数を売るために値下げしたり、合わない場面に押し込んだりしない。看板用の商品をやめるかどうかは、根拠がそろうまで「要確認」とし、決める人に残す。
=== OUTPUT SPECIFICATION ENDS ===

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

=== SELF-CHECK BEGINS ===
1. V1: Does every field refer to the same explicit unit, date and horizon, with subordinate scopes named?
2. V2: Are all five fields populated or explicitly held, without treating unknown as yes?
3. V3: Is the proposal feasible as a combined configuration within actual authority, resources and lead times?
4. V4: Can each decisive assertion be traced to dated evidence or a visibly provisional assumption, with a reversal observation?
5. V5: Is the output status consistent with evidence strength, with no selected retrospective illustration promoted into causal effectiveness?
6. Do all five choice fields share a named unit, authority, date and horizon? If no or unknown: repair scope or mark affected fields held; never silently choose authority or horizon.
7. Is the proposed scope and winning proposition supported by relevant comparative evidence? If no or unknown: label the proposition provisional and specify what would have to be true.
8. Can capabilities deliver this combined promise with actual resources and lead times? If no or unknown: narrow or hold commitment and preserve capability gaps.
9. Does each proposed management system support a capability with owner, signal and response? If no: repair the operating loop; a purchased tool alone earns no yes.
10. Are facts, lineage/inference, unassessed fields and output status honest, with a reversal observation? If no: withhold unsupported scores, attribution and decision-ready status; surface unresolved source and figure-detail limits.
=== SELF-CHECK ENDS ===

## F5 Exclusions (named)

- The 2013 book's verbatim definitions, wording, thresholds and page locators: not held (Master section 0); never reconstructed, quoted or cited.
- The 2025 expanded edition of Playing to Win: excluded from the pin; its changes are unexamined (Master HOLD H8).
- Martin's later work as 2013 doctrine: the 2026 article and any later-author material enter only as labelled [P] lineage, never as verified 2013 rules.
- Other frameworks and taxonomies: no Five Forces or industry-attractiveness scoring as a substitute for a controlled choice, no diagnosis-first method (Rumelt or other), no JTBD job statements, no positioning statements, no KPI trees. Route those requests per the Master's section 10 instead.
- Non-links NL1-NL5 (Master section 6): no rule that broader or narrower scope is always better; no rule that a strategically important activity must be owned; no formula from ambition to market share, revenue or causal lift; no rule that a chosen vendor or software product proves an ability exists; no fixed time lag, mandatory ROI threshold or unique winning configuration.
- No causal effectiveness claim: the C1-C4 illustrations and any secondary-reported example (including Olay) are never promoted into proof that a configuration works.
- No facts, numbers, cases or quotations beyond the case facts supplied for the run and the Master's own record. Constructed examples in the Master (North Quay) are calibration material, never case evidence.

## F6 No additions rule

The skill produces only the output in F3, wrapped in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework's own output. The decision trail of F3 field 12 is kept with the record as notes, in the form the specification prescribes, and is not a new output type.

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

For this line the live classes are D5, D6, D7, D9, D10, D11, D12, D15, D17, D19, D20, D21; the full list is checked regardless (full sweep rule).

## F8 Reader layers (fixed shape; Master template section 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15 (15a-15g), plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③. Actions follow 16d: who, when, what, effort and money; the first action uses only what the reader already has; what is not in the evidence is marked.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 14 test pack runs against this skill unchanged. The pack itself is not copied into this skill. The pack's planted errors (Master 14.3) are the reviewer's material, never the builder's. The candidate's Part 12 stem file and keys are likewise never copied into this skill.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels (except the provenance wording the F3 specification itself prescribes inside ②, in the credit line and the fact sheet), and builder commentary never appear in reader-facing output. Edge IDs (E1-E8) and invariant IDs (V1-V5) belong to the Master's record and the decision trail notes, not to ① or ③.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Base for custody: SKILL-v0.3, 6,801 bytes; this version must meet or exceed it.

## Procedure (how the skill runs)

1. Confirm authority, unit, date and horizon; record the actual decision and excluded uses. Entry prerequisites: an accountable decider, at least two meaningful options or a reason only one exists, and identifiable evidence. Stop and ask for missing authority; do not invent user intent. Route away per the Master's section 10 when the request is industry attractiveness only, an unknown core obstacle, fixed arithmetic, a causal estimate, or a matter with no strategic control.
2. Record current field values and evidence separately from proposed values.
3. Draft alternative configurations of 勝ちたい姿, どこで勝負するか and どう勝つか. Discovery may begin at the most decisive unknown; the final output still uses EL1-EL5 order. Iteration between configurations is expected [P lineage: Martin 2026, "toggle back and forth"; the 2013 working sequence is unverified].
4. For each configuration, identify the requirements for 勝つために必要な力, current demonstrations, gaps and lead time (edges E3/E4). If no feasible delivery route exists within the horizon, reopen scope/promise before completing systems.
5. Specify the 続けるための仕組み that can sustain and observe the required ability: owner, cadence, operational response, authority (edge E5). Do not add metrics just to fill a box.
5a. When the business sells through shops, venues, wholesalers or other intermediaries, run the Partner / Venue Economics Check (addition P) before writing どう勝つか. When a prestige or showpiece product exists, apply addition S in どこで勝負するか and in the activity-boundary check.
6. When an activity-boundary choice is material, compare alternatives using E6-E8 and record each of the three checks as supported, refuted or unknown.
7. Branch when two materially different fact states remain plausible and lead to different choices; name the decisive observation and a reversible investigation for each branch. Never average incompatible configurations.
8. Predict affected fields and invariants before rewriting; propagate only as far as evidence changes adequacy; preserve unaffected facts.
9. Assemble the output in the F3 order, with the fact sheet and the "What would have to be true" list, then the reader layers of F8. Assign the decision status honestly: V1-V5 must all be yes for decision-ready release; otherwise hold or offer a bounded investigation. Run the F4 self-check in full and the F9 gate. Record the gate result with the build.

## Elements (summary; the Master's section 3 is the record)

EL1 Winning Aspiration: the scoped result that counts as winning, as one testable statement plus a metric hypothesis. EL2 Where to Play: the included and excluded markets, customers, offering, channels and activity boundary. EL3 How to Win: the conditional proposition for why the specified buyers would choose this configuration over the relevant alternatives. EL4 Must-Have Capabilities: what the organization must be able to do repeatedly, with current state, gaps, owner and lead time. EL5 Enabling Management Systems: the mechanisms, owners, cadence and observations that sustain and test the capabilities. The five are one configuration: changing any field reopens the fit of the others (Master section 6, edges E1-E8).

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`strategy-and-target-lock.md`):** Save the locked Playing to Win choice cascade (winning aspiration, where to play, how to win, capabilities, and management systems) to `strategy-and-target-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `strategy-and-target-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `strategy-and-target-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `strategy-and-target-lock.md` changes, show the user the existing dependent canonical outputs (`ficc-strategy-quadrant`, `positioning-statement`, `brand-holotype-lock.md`, `pfm-lock.md`, `cep-map-lock.md`, `brand-voice-lock.md`, `pricing-and-economics-lock.md`, `content-type-optimizer`, and `monthly-marketing-calendar`), ask which ones to cascade-update now, apply dated versioned updates to approved docs, and mark every deferred dependent doc `STALE (upstream strategy-and-target-lock.md changed YYYY-MM-DD)`.

## Changelog

- v0.5.3 (2026-12-29): Added Canonical Living-Doc Exit Save (`strategy-and-target-lock.md`) and Load -> Detect Delta -> Versioned Update contract with upstream-change cascade and STALE marker rule.
- v0.4.0 (2026-12-20): first skill built against a Master of record (playing-to-win Master v1.0, settled 2026-12-20) in the settlement run. Supersedes the article-based SKILL-v0.3, which remains in Drive unchanged. F3 is the Master's section 2 output specification carried verbatim; F4 is the Master's section 13.1 self-check carried in full. Source status travels with the skill: the 2013 book text is not held, [A] count 0, elements rest on the Master's marked [secondary] and [P] layers and [Local] design. Gate 1 character comparison: run at build (recorded with the build). Fidelity run: NOT RUN. Reader test: NOT RUN.
- v0.4.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.

## Amendment 2026-12-26 (v0.5.0 working draft: plain labels, partner economics, showpiece product)

This version (v0.5.0) was written on 2026-12-26 after a test on three article ideas. It starts from v0.4.2 (library file SKILL.md) and changes only these places: the title and version line (the title said v0.4.1 while the header said 0.4.2; both now say v0.5.0), the five choice headings and the blank template in F3, one sentence in F2 on the edition discipline, additions P and S after the credit line of F3, and procedure steps 3, 4, 5 and 5a. Everything else is unchanged and nothing was shortened. v0.4.2 stays untouched.

Gaps fixed:
1. The detailed record used the English abbreviations WA, WTP, HTW, CAP and SYS as field labels. They are now 勝ちたい姿, どこで勝負するか, どう勝つか, 勝つために必要な力 and 続けるための仕組み, with the English name in brackets.
2. The skill never asked what a shop, venue or other partner earns. The deciding fact in the sparkling drink test, the restaurant's profit per table, only appeared because the tester supplied it. Addition P makes that check mandatory when selling through intermediaries.
3. The skill had no way to treat a prestige showpiece product. Addition S separates the showpiece's job (credibility) from the workhorse product that brings volume.

The credit line still names playing-to-win Master v1.0, as the Master prescribes; it was left character exact.

Status: self-run simulated smoke test only. Not judged for fidelity, not run cold by a smaller model, not tried by a real owner.
---

## Version note (2026-12-27)
- v0.5.1 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `playing-to-win` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** Playing to Win / Playing to Win（戦略の5つの選択）
- **Subject:** Strategy
- **Core question:** Where will we compete, and how will we win?
- **Template slide count:** 3
- **Visual layout and drawing structure:** five stairs going down, each hanging from the one above; where to play and how to win are one shape and hold the answer; a broken line leads back up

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
