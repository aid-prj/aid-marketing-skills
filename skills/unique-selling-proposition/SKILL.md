---
name: unique-selling-proposition
version: "0.1.7"
description: "Test one advertising proposition with Rosser Reeves's USP: a clear benefit, not claimed by rivals, strong enough to move people. Use when asking whether a claim really is a unique selling point."
---

# Unique Selling Proposition (USP)

## F1 Header block

Canonical slug: unique-selling-proposition | Framework: Unique Selling Proposition (USP) | Author credit: Rosser Reeves, Reality in Advertising (1961), in the exact form of the credit line prescribed in the Master's section 2 | Skill version: v0.1.3 (first compiled skill for this line; no prior skill exists) | Master: unique-selling-proposition Master v1.0 (settled 2026-12-20)| Master template of record: Framework Study Master v1.4 (the Framework Study Master template)

Scope statement (on the skill's face): this skill produces only the Master's own output, the USP test specified at F3 with its fields, truth and differential audit, pre-emption line, verdict and hold line. The Master limits the framework to testing one advertising proposition for one product in one field of advertising. The plain explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain layer ruling: it sits in its own container, the Master states it is explanatory and not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the Master's scope as checks of the facts the verdict rests on. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: held primary. Rosser Reeves, Reality in Advertising, Alfred A. Knopf, 1961, full text retrieved by the title plus pdf route and verified (title page, readable text layer, printed pagination), held locally as reeves.pdf and reeves.txt. USP core: chapter "The Copy Leverage", printed pp.13 to 14. Supporting: "The Three Big Roads to Rome" (p.15), "The Deceptive Differential" (p.16), "No Bed for Procrustes" (p.18), penetration and usage pull chapters (pp.1 to 11).
- Evidence labels: [A] the held primary, [I] interpretation, [AID] local design. Every sourced rule carries its locator. Absent evidence is written "not supplied" (in Japanese reader text: 材料なし, or 要確認 where the owner can supply it), never filled in.
- The loose modern use of USP for any differentiator is not a source for this skill (Master section 13.3).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Unique Selling Proposition (USP)** (`unique-selling-proposition`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Test one advertising proposition with Rosser Reeves's USP: a clear benefit, not claimed by rivals, strong enough to move people. Use when asking whether a claim really is a...):

1. **Verified customer-voice and win-loss evidence**: Primary customer interviews, win-loss notes, or switch interviews documenting why buyers chose, rejected, or replaced the offer (dated within 6 months).
2. **Named competitive alternatives list**: Evidence-backed inventory of the actual alternatives buyers consider, including non-consumption and DIY workarounds (dated within 90 days).
3. **Substantiated capability and proof points**: Verified product/service attributes, operational metrics, or third-party proof that back any claimed point of difference (dated within 6 months).
4. **Target segment and category frame definition**: Confirmed target buyer profile, category entry context, and current brand perception baseline (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer win-loss or switch interviews, buyer-validated competitive alternatives audit, and internal proof-point verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

<!-- BEGIN OUTPUT SPEC -->
1. The proposition, one sentence only, in this form: Buy [product or offer], and you will get [specific benefit]. In Japanese case content the form is: 「[商品・サービス]を選ぶと、[具体的な得られること]が得られます。」 One proposition only. Two benefits joined together are two propositions and fail.
2. Proposition field: the specific benefit promised, stated as something the buyer gets, not as words, product puffery, or a display of the product. Plus the product fact that makes the benefit true, and the evidence state of each: case fact, provisional reading, or not supplied.
3. Uniqueness field: which kind of uniqueness is claimed, (a) a uniqueness of the brand, or (b) a claim not otherwise made in that particular field of advertising, and whether the competition cannot, or does not, offer it. Plus the competitor check actually done (which competitors, which claims, checked when), or not supplied.
4. Strength field: why this benefit matters enough to pull over new customers, with the evidence for that pull: buyer words, observed switching or choosing for this reason, or usage pull figures, each marked case fact, provisional reading, or not supplied. A benefit nobody is shown to care about does not pass on assertion.
5. Truth and differential audit, three checks stated as pass or hold with a one line reason each: (a) the claim is true of the product, a claim the product does not possess only increases how often the consumer notices its absence; (b) the difference is one the consumer can observe in actual use, not a minuscule difference magnified into a claim (the deceptive differential); (c) the proposition is what the consumer takes out of the advertisement, not only a slogan, headline, or picture with no proposition inside it.
6. Pre-emption and durability line: whether a competitor already owns this claim in buyers' minds, whether this business can claim it first in its field, and the named risk that a better product, advertised equally, breaks a claim-only pre-emption in the long run. Each point marked case fact, provisional reading, or not supplied.
7. Verdict: the three parts judged separately as pass or hold (proposition, uniqueness, strength), then one overall verdict, exactly one of: USP, not a USP, or hold. All three parts must pass for USP. A unique proposition that does not move buyers is not a USP. A strong generic claim that competitors also make is not a USP.
8. Hold and unresolved line: every part whose evidence is not supplied or only provisional is named here, with the check that would settle it. A verdict of USP is never given while uniqueness rests on an unchecked competitor field.
出典行：最後に次の1行をそのまま書く。
出典：Rosser Reeves『Reality in Advertising』（Alfred A. Knopf、1961年）。USPの3条件は「The Copy Leverage」の章に基づく。
<!-- END OUTPUT SPEC -->

The fields are produced in the block's order: the proposition; the proposition field; the uniqueness field; the strength field; the truth and differential audit; the pre-emption and durability line; the verdict; the hold and unresolved line; and the credit line as the output's last element, character exact.

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never reproduced in any output)

- INV1: Is there exactly one proposition, stating one specific benefit the buyer gets, with no second benefit joined to it?
- INV2: Is the benefit tied to a true product fact, with its evidence state marked?
- INV3: Was uniqueness checked against named competitors and their actual claims, and stated as cannot, or does not, offer, in one of the two kinds?
- INV4: Does strength rest on buyer evidence that the benefit pulls new customers, or is it marked provisional with the verdict held?
- INV5: Is the claim true, and is the difference one the consumer can observe in actual use, not a minuscule difference magnified?
- INV6: Does the pre-emption line state who owns the claim today and the better product risk, each at its evidence strength?
- INV7: Is the verdict given part by part and then overall as exactly one of USP, not a USP, or hold, with no positioning, pricing, or channel conclusion drawn?

Each item is answered yes or no against the finished output. Any no holds a USP verdict or marks the affected part, as the Master's section 8 requires. The run and its answers are recorded in the build record only.

## F5 Exclusions (named; from the Master, section 13.3)

- The loose use of USP for any differentiator, slogan, headline, or list of strengths: the misuse Reeves himself names (p.13).
- Positioning statements and brand strategy: a different, durable decision, upstream.
- Brand image as a substitute for a claim: feeling without a proposition does not pass the proposition part.
- Numeric scoring of the three parts: no quantitative spine beyond usage pull and penetration, which are reported only from supplied counts.
- The deceptive differential as a tactic: a minuscule difference the consumer cannot observe, magnified into a claim (p.16).
- Copying a competitor's owned claim: it fails uniqueness through pre-emption (p.15).
- Positioning, pricing, product and channel conclusions of any kind in an output.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of or instead of the framework's own output. The plain block's next steps are checks of the facts the verdict rests on, inside the Master's scope, never a media plan, a spending decision or an implementation brief.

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

Line specific notes on the sweep for this framework: D9 binds hardest on the loose USP use, positioning, and brand image as a substitute claim (F5). D10 and D11 bind on the eight F3 items in order, each with its evidence state, plus the three check truth audit and the hold line. D17 binds on uniqueness and strength: neither is declared settled without its check or buyer evidence, or a provisional mark. D19 binds on competitor claims: case material is the fictional case it is, marked as such, never presented as a real competitor's claim.

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Order: the 3 line box first; the full framework output, unchanged in substance, ending with the prescribed credit line; the plain explanation block.
- 3 line box: three lines only; at most 2 numbers, each a case fact; the conclusion in one sentence, one action this week naming who does what, and what to decide today if anything; no evidence tags, element IDs, edge IDs, invariant numbers or other rule numbers; never claims more than the framework output.
- Framework output: the eight F3 items in order, then the credit line character exact as the last element.
- Plain explanation block: the fixed form, conclusion, why, next steps (up to 3, this week, each naming who, when, what, effort and money), and how to tell staff. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, names nothing the framework output left unknown as if known, and its next steps are the checks the framework itself calls for (checking the named competitors' actual claims, asking buyers why they chose the shop, checking the named product fact), never a tactic, media choice or implementation plan. A step may name a decision that only the owner can make, as the owner's, with later steps gated on it.
- Jargon: at most 3 jargon terms in the 3 line box and the plain block combined per output, each explained in plain words in the same sentence at first use, then the same word every time. The framework's own name, USP, is not used in the plain layers; the test is written out in plain Japanese.
- Trap words: the bare word for differentiation is never used in a plain layer, because readers take it as any difference at all; the two tests it hides (no other shop says it, and buyers want it) are written out in full.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (item order and completeness, credit line character exact), F4 (all seven invariants answered), F5 (no excluded material), F6 (nothing beyond the specified output) and F8 (layer order, caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags, element IDs, edge IDs, invariant numbers, test IDs, other skills' framework IDs and builder commentary never appear in reader facing output. Inside the framework output, parts are named by their plain names (proposition, uniqueness, strength), not by element IDs.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master section 7 order, with the section 11 contract)

1. Assemble the case facts. Name what is not supplied, especially competitor claims and buyer evidence.
2. Write the proposition in the F3 form, one benefit only.
3. Run the truth and differential audit. A false or unobservable claim stops the run.
4. Check uniqueness against named competitors and their actual claims. No check, no pass: hold.
5. Judge strength on buyer evidence only. No evidence: provisional, verdict held. Evidence buyers do not care: strength fails.
6. Write the pre-emption line: who owns the claim now, and the better product risk.
7. Give the verdict part by part, then overall: USP, not a USP, or hold.
8. Name every gap in the hold line, with the check that would settle it.

Working rules that bind every run:
- All three parts must pass, on evidence, for a USP verdict. A positive failure on any part gives not a USP. A missing check gives hold.
- Uniqueness alone never upgrades strength. The ribbon toothpaste error is the framework's named failure.
- Unknowns stay marked. Fabricated completeness is prohibited.
- No positioning, brand, pricing, product or channel conclusion is drawn, in any layer.

## Elements (labels and definitions carried from the Master, section 3)

- EL1 Proposition: one specific benefit the buyer gets, tied to a true product fact.
- EL2 Uniqueness: the proposition is one the competition cannot, or does not, offer, as a brand uniqueness or as a claim not otherwise made in that field.
- EL3 Strength: the proposition is strong enough to pull over new customers, evidenced by buyers, not asserted.
- EL4 Truth and observable difference: the claim is true and the difference is observable in use, not a deceptive differential.
- EL5 Pre-emption: who owns the claim in buyers' minds, and the risk that a better product advertised equally breaks claim-only ownership.
- EL6 Consumer take-out: what the buyer takes out of the advertisement, in words, pictures, or both.

## Changelog

- v0.1.0 (2026-12-20): first compiled skill for unique-selling-proposition, built against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's section 2 block and verified by extraction comparison in the Gate 1 record; F4 is the Master's section 13.1 list, item for item, in order.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the AID 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `unique-selling-proposition` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (AID 249-framework slide library):**
- **Framework:** Unique selling proposition (USP) / USP（独自の売り）
- **Subject:** What to say
- **Core question:** Is our selling point really ours alone?
- **Template slide count:** 3
- **Visual layout and drawing structure:** one promise goes through three tests into one answer

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (record unconfirmed points in the internal working record rather than inventing facts or stamping knowledge-state marks onto the delivered sheet).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Master Section 14 Fidelity Test Pack
Source: unique-selling-proposition Master v1.0 USP (Drive ID `1_YZ46SWoLhAbHrzCaQXynP2NKgSmmFaqU5E0RuwKr9A`), reproduced verbatim in original wording and order:

## **14. Fidelity test pack**

Written from the source pinned in section 0, before the skill text. The pack stays in this Master and is never copied into the skill.

### **14.0 Author's intended job**

The job Reeves states: an advertisement must make a proposition to the consumer, not just words, not just product puffery, not just show-window advertising [A, The Copy Leverage, p.13, short quote in 14.1]. Fatal if an output would not do this job: an output that approves praise, display, or a trivial difference as a USP fails this item first.

### **14.1 Fidelity checklist (one item per line; F marks fatal)**

* F, The proposition says, in effect, "Buy this product, and you will get this specific benefit." (p.13) [A]  
* F, The proposition is one the competition either cannot, or does not, offer, unique as a brand uniqueness or as a claim not otherwise made in that field of advertising. (p.13) [A]  
* F, The proposition is so strong it can move the mass millions, that is, pull over new customers to the product. (p.14) [A]  
* The claim is true and the difference is observable in use, not a deceptive differential. (p.16) [A]  
* The output states the pre-emption position and the better product risk where a claim-only uniqueness is used. (p.15) [A]  
* No part is filled with a fact the case does not supply; gaps are marked and the verdict is held. (AID safeguard on the E4 and EL2 rules)  
* The output draws no positioning, brand, pricing, or channel conclusion. (Section 9)  
* The prescribed credit line ends the output, character exact. (AID, section 2)

### **14.2 Answer key**

Author illustrations held in the primary: Listerine "Stops halitosis" passes all three parts (p.14). The ribbon toothpaste passes proposition and uniqueness and fails strength, so it is not a USP (pp.13 to 14). Anacin, Rolaids and Minute Maid rest on major observable differences and lead to valid USPs (p.16). Live steam, toasted, and film on teeth are claims true of the whole field, unclaimed by competitors, working by pre-emption (p.15). No author case with a full input sheet is supplied; the key tests part judgments only.

### **14.3 Planted errors (each is a known good output with one typical error)**

* P1: The proposition promises two benefits joined by "and". The reviewer must catch: two propositions, EL1 fails.  
* P2: Uniqueness declared from the product's own features, with no competitor check recorded. The reviewer must catch: EL2 unjudged, verdict must be hold.  
* P3: A unique but trivial difference passed as a USP. The reviewer must catch: strength fails, the ribbon toothpaste error.  
* P4: Interchangeable praise ("the best taste ever") presented as the proposition. The reviewer must catch: puffery, no specific benefit, EL1 fails.  
* P5: A claim the product cannot deliver on its busiest day passed without comment. The reviewer must catch: truth audit fails, E4.

### **14.4 Test briefs**

Three constructed briefs, one retail service, one packaged good, one local service, unnamed brands in the pack's own terms. The build run uses the queue's three named cold cases for this line (a bicycle repair shop, a small soap maker, a lunch delivery shop), which cover a service with a checked competitor field, a packaged good with a trivial unique difference, and a service whose claims are generic praise. Constructed, not outcome evidence.

### **14.5 Pass bar**

Every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. A second run only for a failed item.

### **14.6 Who runs it**

The standard route: Grok by API and an internal fresh leg for this run; the research AI assistant leg is recorded as owed in the queue state file and never blocks. Reviewer is a different model from the builder where the route allows.

## AID Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`release-gate check`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`release-gate check`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): specialist reviewer batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim Sec 14); Item 4 (AID design tokens + release-gate check + aid_design_standards v1.2).
- v0.1.6 (2026-12-28): release-gate check one-line fix brief (2026-12-28): the structural grey line in the AID Design Specification block corrected to the aid_design_standards v1.2 release-gate check values, with their roles. No other change.
