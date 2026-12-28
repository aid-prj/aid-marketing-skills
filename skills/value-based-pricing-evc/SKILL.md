---
name: value-based-pricing-evc
legacy_id: value-based-pricing-evc
version: "0.1.6"
description: "Work out what an offer is worth to one customer compared with the next best alternative, after Nagle, Müller and Gruyaert. Use for business services and equipment when price is set only from cost."
---

# Value-based pricing / Economic Value to the Customer (EVC)

## F1 Header block

FW ID: value-based-pricing-evc | Framework: Value-based pricing / Economic Value to the Customer (EVC) / Economic Value Estimation (EVE) | Author credit: Thomas T. Nagle, Georg Müller and Evert Gruyaert, The Strategy and Tactics of Pricing (7th edition) | Skill version: v0.1.2 | Master: value-based-pricing-evc Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4 (the Framework Study Master template) | Built.

## F2 Source pin and evidence discipline

Exact source: Thomas T. Nagle, Georg Müller and Evert Gruyaert, The Strategy and Tactics of Pricing, seventh edition, Routledge (publication 31 July 2023 per publisher page; copyright leaf "First published 2024"; ISBN 9781032016818 / 9781032016825 / 9781003179566). Held primary range: the authorized publisher preview only (front matter, contents, Chapter 1 body, ending within Chapter 1). The 6th-edition partial copy held locally is a separate edition, used only for edition comparison of Chapter 1, never as a quote source for the 7th edition. Evidence labels: [A] held primary with book-page locator; [secondary] secondary-validated content, marked wherever used; [AID] AID boundary or safeguard. Quote register (the only verbatim quotes carried): OP-Q1 "effective pricing is the harvest" (Chapter 1, book p. 1); OP-Q2 "demand for most products and services is not given. It is created" (Chapter 1, book p. 10); OP-Q3 "A good pricing strategy involves six distinct but very different choices" (Chapter 1, book p. 11). Absent evidence is written "not supplied", never filled in. Bounds that bind every run: Chapter 2 "Economic Value" body text is HOLD in every edition (its rules, worked numbers and cases, the value-driver algorithms, the Dyna-Test exhibits 2-4 to 2-7, psychological value estimation procedure, segmentation steps in body text); Forbis and Mehta 1981 is a distinct source whose own body text is HOLD beyond the [secondary] McKinsey-chapter reproduction, and its attribution is carried separately, never merged into the book's credit; the five-level Strategic Pricing Pyramid is an earlier-edition device (Hogan and Nagle 2005 / 5th edition) carried [secondary] only, never as 7th-edition content; editions are never blended.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Value-based pricing / Economic Value to the Customer (EVC)** (`value-based-pricing-evc`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Work out what an offer is worth to one customer compared with the next best alternative, after Nagle, Müller and Gruyaert. Use for business services and equipment when price is...):

1. **Verified unit cost and margin floor**: Internal accounting, COGS/delivery-time ledger, or service cost sheet (dated within 90 days).
2. **Willingness-to-pay and buyer budget signals**: Recent customer interviews, win-loss pricing feedback, quote acceptance logs, or structured price-sensitivity survey (dated within 6 months).
3. **Dated competitor price and package benchmarks**: Direct audit of at least 3 named competitive alternatives' public price pages, quotes, or marketplace listings (dated within 60 days).
4. **Current realized price and discount/leakage baseline**: Actual invoiced revenue, net realized price, and discount/rebate history from billing records (last 1 to 4 quarters).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (cost/margin floor audit, dated competitor price benchmark sweep, and buyer willingness-to-pay or win-loss price interviews). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

=== OUTPUT SPECIFICATION BEGINS ===
Intake Pacing & Provisional Rebate/EVC Range Mode (会話ペースと暫定EVCレンジモード):
- **Turn-Pacing Cap (質問上限):** Ask at most 3 to 4 plain-Japanese questions per turn. Never dump all 9 English EVC fields at once.
- **Plain-Japanese Executive Card (基準価格・差分価値・目安上限カード):** Present the core finding in plain Japanese first: (1) 比較対象となる基準価格（競合・代替手段の実勢価格）, (2) 自社ならではの差分価値（プラス要素・導入コスト等のマイナス要素）, (3) 経済価値の目安上限レンジ, and (4) 営業本部・管理部門へ確認する未確定項目.
- **Provisional Rebate / EVC Range Mode (暫定レンジ出力):** When off-invoice rebates or one or more differentiation elements lack exact currency figures (e.g., pending sales-admin breakdown), do NOT stall the run on a blank HOLD. Compute a clearly labelled `暫定レンジ (Provisional Banded Estimate)` using supplied bounds, and log every unverified rebate or unmonetized element in Field 8 as a **Bounded Evidence Request (限定確認依頼)** with owner and due date.
Field 1. Scope and pin set: the customer (named segment or account type), the application or use, the offer being valued, the reference alternative (the next-best alternative that customer would actually choose), the currency, the time basis (per purchase, per period, or per unit of use), and the unit of use. Every member is either stated from supplied facts or written "not supplied". No member is inferred.
Field 2. Reference value: the reference alternative's price, pinned to Field 1's currency, time basis and unit of use, with its evidence state (supplied fact, supplied range, or not supplied). The seller's own price is never the reference value. A supplied range stays a range; it is never sharpened into a point.
Field 3. Differentiation value elements: one row per difference between the offer and the reference alternative that matters to this customer in this application. Each row states: the element; its direction (positive or negative for the customer); its kind (monetary or psychological); its money value in Field 1's currency and time basis, or "not supplied"; and its evidence state. Start-up costs and post-purchase costs are considered as elements in every audit, as negative elements where they apply, and are recorded as considered even when not supplied. [secondary: the element discipline in this field follows the EVE/EVC steps validated at secondary level; the Chapter 2 body text that governs it in the book is HOLD.]
Field 4. Economic value (total): stated only when Field 2 is supplied and every material Field 3 element carries a money value. Form: reference value plus the net differentiation value (positive elements minus negative elements). [secondary] When any required member is missing exact currency precision, emit a clearly labelled Provisional Banded Estimate (`暫定レンジ`) if bounded ranges are supplied (or HOLD if zero reference/value bounds exist) and list every missing member in Field 8's Bounded Evidence Request. Constructed or case arithmetic is labelled as arithmetic on supplied figures, never as a published result.
Field 5. Value capture and price implication: economic value is the ceiling context for price, not a price. This field states what share of the additional value, if any, the supplied facts support discussing, and records the price decision itself as a separate decision not made by this output. Inferring a saleable price from economic value alone is a failure of this output, in any wording.
Field 6. Cascade placement: which of the six Value Cascade choices (value creation; value communication; price structure; pricing policy; price competition; price setting) this audit informs, and which it does not touch. The audit's home is value creation; price setting is named as a later, separate choice. [A: Chapter 1, Exhibit 1.2 and book pp. 12-21.]
Field 7. Pyramid note: if the Strategic Pricing Pyramid is mentioned at all, it is stated only as the five-level device of Hogan and Nagle (2005) and the 5th edition (value creation; price structure; price and value communication; pricing policy; price level) [secondary], never as 7th-edition content. The 7th edition's organizing device is the Value Cascade. Omitting this field is preferred to misstating it.
Field 8. HOLD and uncertainty audit: every HOLD this audit touched (named from the Master's HOLD register), every member left not supplied, the uncertainty on each monetized element, and the observation that would settle or reopen the estimate.
Field 9. Decision trail: field, then element, then the source or evidence state it rests on (held primary with locator, [secondary] with its mark, supplied case fact, or not supplied). Reasoning stays traceable from this trail alone.
出典行：最後に次の1行をそのまま書く。
出典：Thomas T. Nagle、Georg Müller、Evert Gruyaert『The Strategy and Tactics of Pricing』（7th edition、Routledge）。経済価値の考え方の起源はForbis and Mehta（1981）として別に記す。
=== OUTPUT SPECIFICATION ENDS ===

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

| Check | Yes earns release when | No / unknown response |
| --- | --- | --- |
| 1 | Is the pin set complete: customer, application, offer, reference alternative, currency, time basis and unit of use each stated from supplied facts or written "not supplied"? | Name the missing members as the first observations to gather; Field 4 HOLDs if a missing member is material. |
| 2 | Is the reference value the next-best alternative's own price (or its supplied range, kept as a range), and never the seller's own price? | Repair: replace with the alternative's price or mark not supplied. |
| 3 | Is every differentiation element signed, kind stated, and are start-up and post-purchase costs considered and recorded where they apply? | Repair: add the missing rows or record them as considered and not supplied. |
| 4 | Is the total computed only where Field 2 is supplied and every material element is monetized; and does the output nowhere infer a saleable price from economic value alone? | HOLD the total with the missing list; withdraw any price inference. |
| 5 | Is provenance clean: held-primary claims carry locators, [secondary] content is marked, the pyramid appears only as an earlier-edition device, and no figure, competitor price or customer fact is invented? | Repair or withdraw the offending content before release. |

The contrastive pair that governs checks 2 and 4 (Master section 13.1): correct application is the Master's section 3 constructed illustration (reference is the alternative's price; both signed elements monetized from stated bases; the total labelled arithmetic; no price concluded). Plausible incorrect application: taking the seller's own current price as the reference, adding only the positive element, and concluding "price may rise by the difference" (breaks checks 2, 3 and 4).

## F5 Exclusions (named)

- Chapter 2 "Economic Value" body content in any edition: its rules, worked numbers and cases, the value-driver algorithms, the Dyna-Test monetary value estimation (Exhibits 2-4 to 2-7), the psychological value estimation procedure, and the value-based segmentation steps in body text. Located by contents only; never supplied from memory, secondary summaries or invention (Master HOLD-1).
- Forbis and Mehta 1981's own text, examples, figures and wording beyond the [secondary] McKinsey-chapter reproduction; the paper is never reconstructed from the textbook (Master HOLD-2).
- The Strategic Pricing Pyramid as 7th-edition content: excluded. It belongs to Hogan and Nagle (2005) / the 5th edition; the 7th edition's device is the Value Cascade (Master HOLD-4).
- Earlier editions as the assigned source: the 4th (Nagle and Hogan), 5th (Nagle, Hogan and Zale) and 6th (Nagle and Müller) editions are distinct objects; their text is never presented as the 7th edition's (Master section 0).
- A saleable price, a discount recommendation, a willingness-to-pay figure, a price-sensitivity figure, a demand forecast: excluded outputs. Economic value never converts into a price inside this skill (Master sections 1, 6.4).
- Cost-plus, customer-driven and share-driven pricing as value methods: excluded; Chapter 1 argues against all three (book pp. 4-7) [A].
- Chapters 2-12 body content beyond Chapter 1 (communication strategies, structure tactics, policy, price level setting, financial analysis): located by contents only, never used (Master HOLD-3).
- Any sealed value-based-pricing-evc test-case or answer-key Doc: never opened, attached or used, in any form (brief hard rule).

## F6 No additions rule

The skill produces only the output in F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. A price change, a discount plan or an advertisement is not this skill's output; where a request asks for one, the skill returns the pinned economic-value audit of what is supplied, with the price decision recorded as not made here (F3 Field 5).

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

For this line the live classes are D6, D7, D8, D9, D10, D11, D13, D17, D19, D20, D21; the full list is checked regardless (full sweep rule). Sweep record for v0.1.0: no class was found present in the built skill or its outputs at build; the classes above were the ones actively designed against (edition blending under D9, price inference under D13/D17, invented competitor prices under D19).

## F8 Reader layers (fixed shape; Master template section 16, Master section 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15, plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money. Its next steps stay inside the Master's scope: observations, checks and evidence-gathering only, never a price change or a discount.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (white background #FFFFFF, #111111 text, single #C62128 red accent) and verify legibility against the Markdown.

## F10 Test hooks

The Master's section 12 and section 14 packs run against this skill unchanged. The packs themselves are not copied into this skill. No sealed test material is used in any run.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels and builder commentary never appear in reader-facing output, except the field names and labels the F3 specification itself prescribes inside ②.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. Custody floor for this line: the Source hold's measured export, 13,504 bytes; this is the first skill for the line and exceeds that floor; the settled Master likewise exceeds it.

## Procedure (how the skill runs; Master sections 7 and 13)

1. Fix the pin set first: customer, application or use, offer, reference alternative, currency, time basis, unit of use. Each member comes from supplied facts or is written "not supplied". Never assume a customer, an alternative or a price. A request that names no alternative is still run: the audit's first finding is the missing pin members and the observations that would supply them.
2. State the reference value from the alternative's own supplied or observed price only. The seller's own price is recorded as the seller's own price, in Field 1's context, never in Field 2. A supplied range stays a range.
3. List differentiation elements: one row per difference that matters to this customer in this application, signed, kind stated (monetary or psychological). Consider start-up costs and post-purchase costs in every run and record them, as negative elements where they apply. A difference with no evidence keeps its row with money value "not supplied"; it is never monetized from enthusiasm.
4. Monetize only what a stated basis supports (observed cost, observed revenue effect, supplied figure, labelled arithmetic). Psychological value without a money basis is described in its row, not summed.
5. Compute the total only on completeness: reference supplied and every material element monetized. Otherwise Field 4 is HOLD and lists exactly what is missing. Any arithmetic shown is labelled as arithmetic on supplied figures.
6. Record capture as a separate decision not made here, naming the inputs it would need (competition, policy, sensitivity), none of which this audit supplies. Never convert a total into a price, a discount or a rise, in any wording.
7. Place the audit on the Value Cascade: its home is value creation; name the choices it does not touch, with price setting a later separate choice. Mention the Strategic Pricing Pyramid only under its edition bound (Hogan and Nagle 2005 / 5th edition) [secondary], or omit Field 7.
8. Close with the HOLD and uncertainty audit (every HOLD touched, every not-supplied member, the settling or reopening observation) and the decision trail. Then assemble the reader layers of F8, run the F4 self-check in full and the F9 gate, and record the gate result with the build. Stop rule: any step that would need a Chapter 2 body rule, worked number or case stops at the hold and flags it; the audit continues only on what the held and [secondary] material supports.

## Elements (summary; the Master's section 3 is the record)

E1 Pin set: customer, application, offer, reference alternative, currency, time basis, unit of use, fixed before any value is stated. E2 Reference value [secondary]: the next-best alternative's price, pinned; never the seller's own price. E3 Differentiation element [secondary]: one signed difference that matters to this customer, kind monetary or psychological. E4 Monetary value of an element [secondary]: its money amount on a stated basis, or not supplied. E5 Psychological value [secondary]: perceived value that is not a money flow; described, not summed, without evidence. E6 Total economic value [secondary]: reference value plus net differentiation value, for the pin set only, computed only on completeness. E7 Capture share: a separate later decision, never derived from E6 here. E8 Value Cascade [A]: the 7th edition's six choices (value creation; value communication; price structure; pricing policy; price competition; price setting), Exhibit 1.2, book p. 12. E9 Strategic Pricing Pyramid [secondary]: the five-level earlier-edition device (Hogan and Nagle 2005 / 5th edition), never 7th-edition content. Worked form: the Master's section 3 constructed illustration (10,000 + 1,500 - 500 = 11,000 units per machine-year, fictional arithmetic; capture not decided).

## Source facts (Master sections 0, 8 and 13.2, summary)

OPF1: the assigned source is the 7th edition as pinned in F2; the held primary range is the authorized preview (front matter, contents, Chapter 1) only. OPF2: Chapter 1 establishes strategic pricing as coordination toward sustainable profitability, the three principles (value based, proactive, profit-driven), the three flawed paradigms, and the six-choice Value Cascade [A]. OPF3: the EVE/EVC identity and steps, and the Forbis and Mehta origin, are [secondary]-validated (five independent sources on the identity; the McKinsey chapter reproducing the 1979 staff paper is the closest-to-primary secondary held). OPF4: Chapter 2's body, the 1981 paper's own text, and everything past Chapter 1 are HOLD, as registered in Master section 13.2. Facts checked 2026-12-20 (source pack and preview read). Recheck on any source recovery (a lawful Chapter 2 read reopens HOLD-1 and requires a Master revision before any skill change).

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`pricing-and-economics-lock.md`):** Save the locked Economic Value to Customer (EVC) pricing guardrails to `pricing-and-economics-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `pricing-and-economics-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `pricing-and-economics-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

## Changelog

- v0.1.6 (2026-12-29): Added Canonical Living-Doc Exit Save (`pricing-and-economics-lock.md`) and Load -> Detect Delta -> Versioned Update contract.
- v0.1.0 (2026-12-20): first compiled skill for value-based-pricing-evc, built from Master v1.0 (settled 2026-12-20) in the settlement run. Bounded scope: the EVC/EVE method is carried at the [secondary]-validated identity-and-steps level, with HOLD-1 to HOLD-5 named in F2 and F5. F3 is the Master's section 2 output specification carried verbatim; F4 is the Master's section 13.1 self-check carried in full. Gate 1 character comparison: run at build (recorded with the build). Fidelity judging: NOT RUN. Reader test: NOT RUN.
- v0.1.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.
---

## Version note (2026-12-27)
- v0.1.2 (2026-12-27): wired to the AID 249-framework slide template (3 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Value-based pricing (EVC) / 価値に基づく価格設定（EVC）
- **Subject:** Offer and price
- **Core question:** What is our product worth to this customer?
- **Template slide count:** 3
- **Visual layout and drawing structure:** bars that add and subtract: price of the other choice, plus what is better, minus what costs extra, up to the worth

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
