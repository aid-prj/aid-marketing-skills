---
name: obppc
version: "0.1.6"
description: "Plan a product range by occasion, brand, package, price and channel (OBPPC), after The Coca-Cola Company. Use when the same product sells in different places, sizes and moments."
---

# OBPPC

## F1 Header block
Canonical slug: obppc | Framework: OBPPC (Occasion, Brand, Package, Price, Channel) | Author credit: The Coca-Cola Company origin, Coca-Cola Hellenic (2011), in the exact form of the credit line prescribed in the Master section 2S | Skill version: v0.1.6 | Master: obppc Master v1.1 (v1.0 settled 2026-12-20; presentation amendment 2026-12-21); upload owed) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the architecture decision specified at F3. The Master limits the framework to landing an existing portfolio strategy as a range: for each consumption occasion, the relevant brand in the appropriate package at the right price in the target channel, with every demand space classified. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as checks and evidence gathering. There is no other addition layer in this skill. Basis: MIXED. The defining sentence and the expansion are held primary (Coca-Cola Hellenic, 2011 Annual Report, quoted short with locators); everything else is SECONDARY paraphrase from the cross-checked record in the lane source gate record.

## F2 Source pin and evidence discipline
- Pin: held primary, Coca-Cola Hellenic Bottling Company, 2011 Annual Report, quotes Q1 to Q3 only, locators in the lane source gate record. Secondary record S-A to S-G for the grid method and working rules, paraphrase level, every element marked SECONDARY.
- Evidence labels: [A] verified author statement from the held primary, [C] source case, [P] named secondary material, [I] interpretation, [Local] constructed safeguard. Every sourced rule carries its locator in the Master.
- Absent evidence is written "not supplied", never filled in. Variants V1 (Package and Price order) and V2 (one secondary expansion without Occasion) stay variants. No sales, share, or profit result for a case is ever promised. The RGM Academy simulator figures are never used. No wording from any secondary source is ever presented as a quote.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **OBPPC** (`obppc`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Plan a product range by occasion, brand, package, price and channel (OBPPC), after The Coca-Cola Company. Use when the same product sells in different places, sizes and moments):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)
<!-- BEGIN OUTPUT SPEC -->
[Local] Table=Output specification | Field=Architecture decision | Type=the decision for this portfolio stated first, per demand space: fill, hold, clear overlap, or leave empty, each with its reason, or HOLD for any space whose occasion or channel evidence is not supplied | Allowed unknowns=HOLD is written per space, never filled in with an invented assignment | Dependencies=whole brief | Next decision=fixes every later field
[Local] Table=Output specification | Field=Demand space grid | Type=the full grid of occasions by channels, with the total number of demand spaces stated, and every space classified as filled, white space, overlap, no viable demand, or not supplied | Allowed unknowns=a space whose evidence is not supplied is classified not supplied, never guessed | Dependencies=brief facts | Next decision=states what exists before anything is assigned
[Local] Table=Output specification | Field=Occasion assignment | Type=each occasion stated tightly enough to picture the person, the moment and the pack, with the evidence for that occasion and its state: supplied, provisional, or not supplied | Allowed unknowns=an occasion with no evidence stays provisional or not supplied, never presented as researched | Dependencies=brief | Next decision=stops a category wide label being treated as an occasion
[Local] Table=Output specification | Field=Brand assignment | Type=for each served space, the one brand from the portfolio assigned to it, with the reason from the brief, and any space where two brands are assigned named as an overlap to resolve | Allowed unknowns=not supplied when the portfolio list is not supplied | Dependencies=demand space grid | Next decision=one brand per served space
[Local] Table=Output specification | Field=Pack assignment | Type=for each served space, the pack format and size assigned, whether it is a pack the business already makes or a new pack, and the fit reason tied to the occasion | Allowed unknowns=not supplied when pack data is not supplied | Dependencies=occasion assignment | Next decision=states what physically goes into each space
[Local] Table=Output specification | Field=Price assignment | Type=for each served space, the price point assigned and its price per unit relation to the other packs in the grid, so larger packs read as better value per unit than smaller ones where the brief supports it, with the evidence state per price | Allowed unknowns=a price not supplied stays not supplied, never invented | Dependencies=pack assignment | Next decision=stops the ladder contradicting itself
[Local] Table=Output specification | Field=Channel assignment | Type=for each served space, the channel it is served in and the shopping mission of that channel as supplied, with any space served in a channel whose mission contradicts the occasion named | Allowed unknowns=channel mission not supplied is written, never assumed | Dependencies=demand space grid | Next decision=keeps the same range from being applied everywhere by default
[Local] Table=Output specification | Field=Overlap, white space and cost check | Type=every overlap space named with the packs competing inside it and the resolution decided; every white space named with whether it will be filled, and if filled, whether the fill uses an existing pack or a new pack and what the new pack's cost side is, or not supplied; every space left empty named with its reason | Allowed unknowns=a new pack cost not supplied is written, never assumed to be zero | Dependencies=whole grid | Next decision=stops coverage being bought with hidden cost
[Local] Table=Output specification | Field=Exclusions | Type=what this decision will not do, named from section 9, stated as guidance for this case, including never promising a sales result, never treating a broad category label as an occasion, and never filling a space from evidence that is not supplied | Allowed unknowns=none | Dependencies=architecture decision | Next decision=stops the known failures of this framework
[Local] Table=Output specification | Field=Evidence ledger and review trigger | Type=each input used, its source in the brief, observation separated from inference, every not supplied point listed; and the date or observation that reopens the grid, on a yearly refresh with the money carrying spaces re-read sooner, and the next evidence to gather | Allowed unknowns=not supplied is written, never filled in | Dependencies=whole output | Next decision=makes the decision auditable and sets when it is rechecked
[Local] Example=Blank template | Decision=supply | Grid=supply | Occasion=supply | Brand=supply | Pack=supply | Price=supply | Channel=supply | Check=supply | Exclusions=supply | LedgerAndReview=supply
[Local] Item=Decision trail | Value=Keep the architecture decision first. The occasion is defined tightly or the space is HOLD. A new pack is never costless: its cost side is stated or written not supplied. An overlap is named as a cost, never counted as coverage. Every figure that comes from the secondary record is marked SECONDARY in this framework layer.
出典行：最後に次の1行をそのまま書く。
出典：obppc OBPPC（The Coca-Cola Company 起源、Coca-Cola Hellenic、2011）。定義は保持した一次資料（Coca-Cola Hellenic 年次報告書、2011）により、それ以外の要素は二次資料に基づく（SECONDARY）。
<!-- END OUTPUT SPEC -->
The ten fields are produced in the block's order: Architecture decision; Demand space grid; Occasion assignment; Brand assignment; Pack assignment; Price assignment; Channel assignment; Overlap, white space and cost check; Exclusions; Evidence ledger and review trigger; and the credit line as the output's last element of the framework layer, character exact. Where the F3-A trigger holds (the brief's portfolio is a single brand), the small-portfolio form at F3-A replaces the presentation of the Brand, Pack, Price and Channel assignment fields and compresses the Evidence ledger as it specifies; every classification and check is unchanged, and the credit line stays last and character exact.


## F3-A Small-portfolio form (verbatim from the Master, section 2S-A)
<!-- BEGIN SMALL FORM SPEC -->
[Local] This form is a library presentation form of the section 2S specification. It changes how the record is presented for a small portfolio; it changes no classification, no check, and no claim of the framework, and it drops nothing section 2S requires.
Trigger: the portfolio in the brief is a single brand, one brand across every served space. When the trigger holds, the output uses this form. When it does not hold, the full form of section 2S is mandatory and this section does not apply.
Under this form the output carries, in order:
1. Architecture decision: as section 2S, unchanged.
2. Demand space grid: as section 2S, unchanged, with the total number of demand spaces stated and every space classified as filled, white space, overlap, no viable demand, or not supplied.
3. Occasion assignment: as section 2S, unchanged.
4. Assignment table (replaces the Brand assignment, Pack assignment, Price assignment and Channel assignment fields of section 2S): the single brand is stated once, in a header line above the table, with the portfolio fact from the brief. One row per served space: the space; the pack assigned, whether it is a pack the business already makes or a new pack, and the fit reason tied to the occasion; the price point assigned and its price per unit relation to the other packs in the grid, with the evidence state per price; the channel the space is served in and the shopping mission of that channel as supplied, with any space served in a channel whose mission contradicts the occasion named. Every cell carries the evidence state the replaced fields required (supplied, provisional, or not supplied). A space that would need a second brand is not a served space of this portfolio: it stays classified in the grid, never silently assigned.
5. Overlap, white space and cost check: as section 2S, unchanged.
6. Exclusions: as section 2S, unchanged.
7. Evidence summary and review trigger (compresses the Evidence ledger and review trigger field of section 2S): every not supplied point from every field, listed once and complete; any inference used in the grid or the table, named as inference where it stands; and the review trigger as section 2S states it: the date or observation that reopens the grid, on a yearly refresh with the money carrying spaces re-read sooner, and the next evidence to gather.
8. The credit line of section 2S, character exact, as the last element of the framework layer.
Invariants INV1 to INV6 run unchanged; INV3 is read against the assignment table. INV7 in section 13.1 guards this form and is run whenever this form is used.
<!-- END SMALL FORM SPEC -->

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never printed in an output)
[Local] ID=INV1 | Yes/no question=Is the architecture decision stated first, per demand space, with every space classified and any space whose occasion or channel evidence is missing held as HOLD, never assigned an invented fill? | Failure behavior=hold the space and restate the decision before release
[Local] ID=INV2 | Yes/no question=Is every occasion defined tightly enough to picture the person, the moment and the pack, with no category wide label standing as an occasion? | Failure behavior=redefine the occasion or hold its spaces before release
[Local] ID=INV3 | Yes/no question=Does every served space carry exactly one brand, one pack and one price assignment, with any two brands or two packs in one space named as an overlap and resolved or held? | Failure behavior=name the overlap and resolve or hold it before release
[Local] ID=INV4 | Yes/no question=Is the cost side of every new pack stated, or written not supplied, and is no overlap counted as coverage anywhere in the output? | Failure behavior=state the cost side or the not supplied mark, and reclassify the overlap, before release
[Local] ID=INV5 | Yes/no question=Are the exclusions stated early as guidance for this case, including never promising a sales result, never treating a broad label as an occasion, and never filling a space from evidence that is not supplied? | Failure behavior=add the exclusions from section 9 before release
[Local] ID=INV6 | Yes/no question=Does the output import no brand strategy setting, occasion research project, pricing method, promotion plan, or shelf execution instruction, and are all secondary figures and rules marked SECONDARY in the framework layer? | Failure behavior=remove the unsupported content or add the mark before release
[Local] ID=INV7 | Yes/no question=Where the small-portfolio form of section 2S-A is used, is the portfolio in the brief a single brand, stated once in the assignment table header, with every served space carrying its pack, price and channel assignment and their evidence states in the table, and the not supplied list complete against every field? | Failure behavior=revert to the full form of section 2S before release
Each item is answered yes or no against the finished output. Any no triggers that item's failure behavior before release. The check runs at runtime and its result is recorded in the gate records only; it is never printed in an output.

## F5 Exclusions (named; from the Master, section 13.3)
- Brand strategy and positioning decisions: which occasions to target as a strategy is set before this skill runs.
- Occasion research as a project: this skill consumes its results and holds spaces where they are missing.
- Pricing method and price setting as a pricing exercise.
- Promotion planning.
- Category management negotiation with retailers.
- Shelf execution and in-store activation design.
- Sales, share, or profit forecasting for the case as a promise.
- PPA as a substitute method, and Active Mix Management as a substitute method: neighbours named in the Master, never imported.
- The RGM Academy simulator figures: single source simulator settings, never framework figures.
- Any wording of a secondary source presented as a quote: only the held primary is quoted.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no strategy brief, no promotion list in front of or instead of the framework's own output.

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
Line notes: D3 binds in its occasion form: an occasion label too broad to picture the person, the moment and the pack is this framework's generic category failure. D8 binds as follows: direct quotes are Q1 to Q3 only, from the held Coca-Cola Hellenic (2011), each with its locator; no other quote and no invented locator appears. D9 binds on PPA, Active Mix Management, strategy, pricing method and promotion imports (F5). D10 and D11 bind on the ten F3 fields, the per dimension evidence states, and the per space HOLD rule. D17 and D19 bind on classifications, which are stated per space with their evidence, and on new pack costs, which are stated or written not supplied.

## F8 Reader layers (fixed shape; Master section 16)
Order: 1 the 3 line box first; 2 the full framework output, unchanged in substance, ending with the prescribed credit line; 3 the plain-explanation block.
- Layer 1: three lines only; at most 2 numbers, each a case fact or a grid count; the decision first; no tags, IDs, or rule numbers; never claims more than layer 2.
- Layer 2: the ten F3 fields in order, then the credit line character exact as the last element of the framework layer; or, where the F3-A trigger holds, the small-portfolio form's eight parts in their order, then the credit line character exact as the last element.
- Layer 3: the fixed form, conclusion, why, next steps (up to 3, this week), how to tell staff. It is explanatory and is not the Master's framework content. Its next steps are only checks this framework calls for: tighten an occasion definition from customer evidence the owner already has, list the current packs and prices per channel, check what a new pack size would cost to make, re-read the spaces that carry the money. Never a strategy change, a pricing method, a promotion, or a negotiation with a retailer. Exclusions are stated early, in layer 1 or in the opening of layer 2.
- Jargon: at most 3 terms across layers 1 and 3, each explained in the same sentence at first use. Trap words are written out as the scene or the thing itself: a scene is written as who is doing what, when, never left as an abstract label where the reader's own trade uses the word differently.

## F9 Internal self-check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, F8 and the deviation sweep F7, plus the shape gate S1 to S5. The result is recorded with the build, never printed inside an output. A failed or unrun gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element IDs, edge IDs, invariant numbers, test IDs, other framework IDs, and builder commentary never appear in reader-facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7)
1. Pin the market, category, period, occasion list with evidence, channel list with missions, current brands and packs with prices, and the portfolio strategy already set. Missing occasion or channel evidence means the affected spaces are HOLD.
2. Define each occasion tightly, picturing the person, the moment and the pack. Replace any category wide label before proceeding.
3. Draw the grid, occasions by channels, count the demand spaces, and drop the existing packs into it, one space at a time.
4. Classify every space: filled, white space, overlap, no viable demand, or not supplied.
5. Decide per space: fill, hold, clear overlap, or leave empty, with the reason. Rank fills and overlap clearances against each other.
6. Assign brand, pack and price inside each served space, check price per unit coherence and channel mission fit, state the cost side of any new pack, write the exclusions, and set the review trigger.

## Elements (labels and definitions from the Master, section 3)
Occasion: a specific consumption moment, defined tightly (held primary for the defining sentence; working rule SECONDARY). Brand: the one brand in the portfolio that best serves the occasion (SECONDARY). Pack: the format and size that fit the occasion, existing or new (SECONDARY). Price: the price point the occasion tolerates, read coherently per unit across the grid (SECONDARY). Channel: where the consumer buys for this occasion, with its shopping mission (SECONDARY). Demand space: one occasion by channel cell (SECONDARY). White space: demand exists, portfolio absent (SECONDARY). Overlap: two of your own packs doing one job in one space (SECONDARY). No viable demand: no realistic opportunity in that space (SECONDARY).

## Changelog
- v0.1.0 (2026-12-20): first compiled skill for obppc, against Master v1.0 settled 2026-12-20. F3 spliced programmatically from the Master section 2S block and re-verified by extraction comparison at Gate 1.
- v0.1.1 (2026-12-21, value fix track 2): built against Master v1.1. F3-A added, carrying Master section 2S-A verbatim (the small-portfolio form for a single-brand portfolio); F4 gains INV7 verbatim; F3 and F8 note the form. No field, classification, check, exclusion, or credit line is changed. Fidelity verdict: a working file.

Signed: Library maintainers
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `obppc` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** OBPPC (occasion, brand, pack, price, channel) / OBPPC（場面・ブランド・容器・価格・売り場）
- **Subject:** Offer and price
- **Core question:** Who wants our product where we don't sell it yet?
- **Template slide count:** 5
- **Visual layout and drawing structure:** moments down, places across, the empty box chosen; then five choices in a row per place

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
