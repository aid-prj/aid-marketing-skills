---
name: quote-and-proposal-audit
legacy_id: quote-and-proposal-audit
version: "0.1.10"
description: "Check one quote, proposal or AI-made marketing plan before signing (検収): fit with the owner's strategy, price, missing items and numbers that cannot be verified, with questions to ask. Use when an agency, vendor or AI has handed something over."
---

# 検収 (Audit of a Quote, Proposal, or AI Marketing Output)

## F1 Header block
FW ID: quote-and-proposal-audit | Framework: 検収 audit set (audit of an agency quote, a proposal, or AI generated marketing output) | Author credit: Library maintainers, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.10 (2026-12-28; corporate strategy source and Vendor Claim Verification Record) | Master: quote-and-proposal-audit Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: library original. This skill is an audit set built by the library on the base of Marketing Reality Check (`marketing-reality-check`), a library internal skill. It extends that base; it does not replace it, and a run of this skill is not a run of `marketing-reality-check`. No external author is a source of this audit set, and no output credits, quotes, or claims one.
Scope statement, on the skill's face: this skill produces only the Master's own output, a seven field audit result for one document, specified at F3. It checks the document against the owner's strategy as supplied, against price (structurally, and against a range only where a range is held in the project records or supplied by the owner), and against what is missing or unpriced. It never states a market price without a held basis. It does not negotiate, does not review contract terms as a lawyer, does not judge work already delivered, and does not produce a replacement proposal or a rebuilt strategy. Open question, stated and not settled: whether 検収 is also offered as a staffed per job service, as a self serve skill only, or as both is the plan revision gate's question; this skill takes no position on it. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the questions, checks, and document requests the audit itself calls for. The only other addition layer is the chartered Vendor Claim Verification Record (Chain 9 Step 4, corporate runs), a separate record produced after the F3 audit and before the Owner Mandate lock and `negotiation`, as F6 states.

## F2 Source pin and evidence discipline
Pin: the library internal Marketing Reality Check source snapshot held in the `marketing-reality-check` line (55 lines, SHA-256 ab3e48f9b66463427cd5d05fb0a5a026e132d48cc2c3e6d30866083d964ea9f1, snapshot date 2026-12-15), plus the library design decisions recorded in the Master and tagged [Local]. Evidence labels: [A] pinned base statement, [C] documented case, [I] interpretation, [P] named secondary material, [Local] local design choice. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない, or わからない, never filled in. Base discipline carried in full: tie each consequential assertion to its evidence and state; distinguish observed fact, interpretation, forecast, inference, and unknown; an issuer's forecast is a forecast and an issuer's unsourced figure is unverifiable, and neither becomes a fact by being printed. Price range status at build time: no market price range for any bought marketing service is held in the project records (Master HOLD 1); the figures in content plan v9 are the library's own 検収 offer prices at the test price set in the pricing record, under hypothesis test, not market ranges, and never enter a run.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **検収 (Audit of a Quote, Proposal, or AI Marketing Output)** (`quote-and-proposal-audit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check one quote, proposal or AI-made marketing plan before signing (検収): fit with the owner's strategy, price, missing items and numbers that cannot be verified, with questions...):

1. **Target buyer problem and purchase-trigger evidence**: Recent buyer interviews, inquiry transcripts, or customer support/RFP logs showing what buyers actually pay to solve (dated within 6 months).
2. **Comparable package and tier benchmarks**: Dated audit of rival tiers, deliverables, turnaround times, and add-on pricing in the target category or marketplace (dated within 60 days).
3. **Delivery capacity and unit-margin constraints**: Verified internal delivery hours, fulfillment bottlenecks, and minimum profitable margin per tier (dated within 90 days).
4. **Platform or commercial rules (where applicable)**: Current official fee schedule, package rules, and category policies for any marketplace or channel used (dated within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (buyer inquiry/RFP review, competitor package-and-tier benchmark audit, delivery-capacity costing, and current platform fee/rule verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
<!-- BEGIN OUTPUT SPEC -->
Plain-Japanese Reader Headers, Turn-Pacing & Provisional Strategy Anchor (日本語検収見出し・会話ペース・暫定方針ベース):
- **Turn-Pacing Cap:** Ask at most 3 to 4 plain-Japanese questions per turn during intake.
- **Plain-Japanese `検収` Reader Headers (読者向け標準見出し):** In Japanese outputs delivered to bosses or procurement, label Fields 1 to 7 with plain-Japanese `検収` headers: ① 検収対象と前提 (Field 1) / ② 方針と整合している点 (Field 2) / ③ 方針との矛盾点 (Field 3) / ④ 価格チェック (Field 4) / ⑤ 抜け漏れ・別途費用リスク (Field 5) / ⑥ 未検証数値・根拠不足 (Field 6) / ⑦ 検収判定と契約前質問リスト (Field 7).
- **Provisional Verbal Strategy Anchor (`暫定方針ベース`):** When the marketer holds no formal written strategy document (e.g., only verbal boss priorities), accept a **3-bullet `暫定方針ベース` summary** (目的・優先ターゲット・予算上限またはNG条件) in Field 1 so Field 3 contradiction checks can run immediately (explicitly labelled `暫定方針ベース  -  上長確認待ち`) instead of stalling as uncheckable.
Field 1 Audit target and basis: the document under audit (its kind: agency quote, proposal, or AI generated marketing output; its issuer; its date; its stated total amount, or that no total is stated); the owner's strategy as supplied for this audit (from the owner's own statement, or from the `corporate-marketing-intake` record), summarised without addition, with its source named; and the price range basis status for this audit, stated as exactly one of: a range held in the project records, named with its record; a range supplied by the owner for this audit, marked owner supplied; or no range held. Where no range is held, this field says so in those words, and no field of this output states or implies a market price for the work.
Field 2 What checks out: the items of the document that are consistent with the owner's strategy as supplied, and the parts of the document that are internally consistent (its arithmetic, its scope matching its own stated aim, its priced items matching its described work). Each item names the document part it rests on. An item the audit could not check is not listed here; it belongs in Field 5 or Field 6.
Field 3 What contradicts the owner's strategy: each point where the document works against the owner's strategy as supplied, named as the document part, the strategy point it contradicts, and the effect on the owner's position if it is signed as proposed. Where no formal strategy document exists, run the check against the Field 1 3-bullet `暫定方針ベース` (verbal boss priorities) with that provisional label; only when not even a 3-bullet verbal goal is supplied does this field state that the strategy check could not be run. A point of taste, or a method the auditor would not have chosen, is not a contradiction and is never listed here.
Field 4 Price check: for each priced item that matters to the total: the price as stated in the document; the held or owner supplied range it is judged against, with the range and its basis stated, or the words no range held; and the finding, one of: within the range, above the range, below the range, or not judged on price because no range is held. Independently of any range, this field always reports the structural price findings: any arithmetic error (a unit price times a quantity that does not equal its subtotal, or items that do not add to the stated total), any item priced twice, and any case where an unpriced item in Field 5 means the stated total is not the real total. Where no range is held, this field makes no market judgment of any price, in either direction.
Field 5 What is missing or unpriced: everything the work described in the document needs that the document does not contain, or contains without a price: an essential step, deliverable, cost, period, revision, or operating condition that is absent, listed as unpriced, or left to a later separate charge. Each item states what it is, where the document shows the gap (its own wording quoted or located), and what happens to the total or the result if it is charged later. An item the document prices and covers is never listed here to make the audit look thorough.
Field 6 Numbers that cannot be verified: every number in the document that the audit cannot tie to anything supplied: market sizes, competitor figures, past results, and promised effects or improvements, each listed with what the document claims and what is missing that would verify it (a source, a period, a denominator, or a measurement). These numbers are recorded as unverifiable. The audit never adopts them, repeats them as findings, or builds its verdict on them; a verdict may rest on their absence where the document's case depends on them.
Field 7 Verdict and questions before signing: one verdict, chosen from: sign as is; sign only with the named conditions; do not sign as proposed; not enough material to judge. The verdict names the one or two findings it rests on. It then lists the questions the owner asks the issuer before signing, each tied to a finding in Fields 3 to 6, and the conditions a signature must carry if the verdict is conditional. A decision that only the owner can make (for example, whether the work matters enough to pay for at all) is named as the owner's decision, not made here.
Credit line: the last element of every output is the exact credit line below.
出典：ライブラリ管理者。本検収は、ライブラリ独自の検収手順によるもので、土台はライブラリの Marketing Reality Check である。
<!-- END OUTPUT SPEC -->
The seven fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
INV1 Does Field 1 name the document, its issuer, its date, and its stated total (or that no total is stated), name the strategy source, and state the price range basis status as exactly one of the three forms, with no market price stated or implied anywhere in the output where the status is no range held?
INV2 Does Field 2 list only items that check out, each resting on a named document part, with nothing listed that the audit could not check?
INV3 Does Field 3 name each contradiction as document part, strategy point (formal or `暫定方針ベース`), and effect, list no point of taste or method preference, and, where neither formal nor provisional strategy was supplied, state that the strategy check could not be run?
INV4 Does Field 4 give, for each priced item that matters, the stated price, the range and its basis or the words no range held, and one of the four findings, and does it report every arithmetic error, double priced item, and not the real total case the document contains?
INV5 Does Field 5 list only items that are genuinely absent or unpriced, each with its location in the document and its later charge effect, and no item the document prices and covers?
INV6 Does Field 6 list every consequential number the document gives with no source, period, or denominator, as unverifiable, without adopting, repeating as a finding, or building the verdict on any of them?
INV7 Does Field 7 give exactly one of the four verdicts, name the findings it rests on, tie every question before signing to a finding in Fields 3 to 6, and name any decision that is only the owner's as the owner's decision?
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
Any market price, normal range, or going rate stated without a held record or an owner supplied range; the library's own 検収 offer prices used as a market range; a strategy reconstructed from the document under audit or invented for the owner; an issuer's number adopted, repeated as a finding, or called false (it is unverifiable, nothing more); a finding manufactured to make the audit look thorough, including a Field 5 item the document covers or a Field 3 point of taste; legal review of contract terms (the audit checks marketing substance, price structure, and completeness; it does not read a contract as a lawyer, and Field 7 never gives legal advice); judging work already delivered (acceptance of deliverables against a contract is a different act from this pre signature audit, and outside this skill); negotiation with the issuer (the audit lists the owner's questions; it does not contact the issuer); a replacement proposal or a rebuilt strategy (named as a separate step where the owner wants one, never produced inside the audit); Rumelt, Dunford, or any other external author presented as a source of this audit set.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. For corporate Chain 9 runs, the Vendor Claim Verification Record (Chain 9 Step 4, v0.1.6, 2026-12-28) appended after the Delivered-Sheet Gate is chartered here as a separate record produced after the F3 audit and before the Owner Mandate lock and `negotiation`; it adds nothing inside the seven F3 fields. In particular, no output recommends a cheaper vendor, drafts a counter proposal, or tells the owner whether the work is worth doing at all; that last decision is named as the owner's where Field 7 reaches it.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D19 binds hardest (an invented market price, an invented strategy, or an adopted issuer number are all D19); D17 binds on any price or strategy claim declared settled without its basis; D10 and D11 bind on the seven F3 fields in order; D9 binds on the F5 exclusions; D5 and D13 bind on layer order and on keeping the output an audit, not a counter proposal.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: output 1, the plain conclusion box (まず3行), first; output 2, the full framework output, unchanged in substance, second, ending with the prescribed credit line; output 3, the plain explanation block, last.
Output 1, the 3 line box: three lines only, the verdict first, what not to do stated early, at most 2 numbers.
Output 2, the framework output: the seven F3 fields in order, then the credit line character exact as the last element.
Output 3, the plain explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 検収 is 払う前に中身と金額を確かめること at first use, then used consistently. Where no price range is held, the plain layer says 比べるための値段の幅がまだ手元にない wherever price is mentioned, at the same strength as output 2. An issuer's unverifiable number is never repeated with its value as a fact in the plain layer; it is 出どころの分からない数字.
Exclusions are surfaced early: what the audit says not to do for this case (do not sign before the unpriced item is priced in writing; do not treat the document's promised figures as established) appears in the reader layers or in the opening of the framework output, as guidance for this case.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Dual-mode output gate (Markdown default + optional PNG): deliver a complete, copy-pasteable structured Japanese Markdown summary/card by default (valid in text-only runtimes); when image rendering is available, optionally render a clean 1-page PNG (white background #FFFFFF, #111111 text, single #C62128 red accent) and verify legibility against the Markdown.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, invariant numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Fix Field 1 first: identify the document, its issuer, its date, and its stated total; record the strategy source (the owner's statement, or the `corporate-marketing-intake` record where available); record the price range basis status in one of its three forms. Read the document against the strategy as supplied and write Field 3; write Field 2 from what survives the same reading plus the internal consistency checks. Run the structural price check (arithmetic, double pricing, priced scope against described scope) and, only where a range basis exists, the range comparison; write Field 4. Walk the described work end to end and list what it needs that the document omits or leaves unpriced; write Field 5. List every consequential number with no source, period, or denominator; write Field 6. Apply the Master's edges and write Field 7: one verdict, its resting findings, the questions before signing, and any condition a signature must carry. Branches: no strategy supplied, Field 3 records the check as not run and no strategy is reconstructed from the document; no range held, Field 4 carries structural findings only and no market judgment in either direction; document incomplete, Field 1 names the missing part and the verdict reflects it.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the dual-mode output gate (Markdown default + optional PNG when rendering is available); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：フレームワーク画像（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Designed template specification (249-framework slide library):**
- **Framework:** Quote and proposal check / 見積もり・提案の検収
- **Subject:** Running and improving
- **Core question:** Is this quote ready to sign?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a quote with a note beside each line, the wrong amounts framed, the total in red; then the verdict on a line of four and a question for each finding

**Visual rendering and verification rules:**
1. Optionally, when image rendering is available, render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Vendor Claim Verification Record (Chain 9 Step 4, v0.1.6, 2026-12-28)

This corporate production section closes the Chain 9 Step 4 measurement-claims gap. It runs after the seven-field audit of F3 and the credibility and budget checks, and strictly BEFORE the Owner Mandate lock and `negotiation`. It turns every promised result in the vendor's quote or proposal into one recorded row, so no promised lift reaches negotiation unverified or unlabelled.

### When it runs
- Always, when the audited document promises any effect, lift, improvement, lead volume, conversion, or return.
- If a lift study is proposed, `ad-lift-precision-gate` supplies the proof check for that row. If a randomised test ran, `incrementality` supplies it. Otherwise the promised lift is recorded as unverifiable through the evidence rules, consistent with Field 6.

### Record format
One row per vendor claim, with exactly these four columns:

| Claim | Proof required | Source checked | Pass/Flag status |
|---|---|---|---|
| The promised effect, quoted or located in the document, with its number only as the document states it | The evidence that would verify the claim: a source, a period, a denominator, a baseline, a measurement method, or a proposed lift study or randomised test | The record actually checked (vendor-supplied report, owner's own records, study design, or none supplied) | **Pass** (proof checked and supports the claim as stated), **Flag** (proof missing, partial, or not supporting the claim; the claim stays unverifiable), or **Flag: study proposed** (a lift study or test is proposed but not yet run) |

### Inline Chain 9 Stages 2-4 Sub-Checks & 3-Turn Executive Flow (C9圧縮フロー)
To avoid forcing marketers through 7 separate sequential audit skills between Stage 1 and Stage 5, bundle Chain 9 Stages 2 to 4 as **inline sub-checks** directly inside this Vendor Claim Verification Record and a compact `investment-memo` summary:
- **Inline Evidence & Recency Check:** apply `evidence-inference-hypothesis-rules`, `recency-rules`, and `reason-to-believe-audit` directly inside the `Proof required` and `Source checked` columns (flagging stale data, inference presented as fact, or unsupported RTBs).
- **Inline Budget & Lift Check:** apply `objective-and-task-budgeting`, `marginal-roas`, `ad-lift-precision-gate`, and `incrementality` inline for any media/budget or promised-lift row, summarizing budget-to-objective fit in a 3-line `investment-memo` box.
- **Compressed 3-Turn Executive C9 Flow:** Turn 1 = Quote Audit + Claim Verification Table (with inline Stages 2-4 sub-checks) -> Turn 2 = Owner Mandate Lock (`boss-agreement-kit`) -> Turn 3 = Executive Decision Memo (`one-page-memo`).

### Rules
1. A claim with no checked source is **Flag**, never Pass. The record never adopts a vendor number as a finding.
2. Every Field 6 number that is a promised effect gets a row here; Field 6 itself stays unchanged.
3. Flagged claims become questions before signing in Field 7 and feed the minimum measurement proof of the Owner Mandate recorded by `boss-agreement-kit` before `negotiation`.
4. The record states no market price and makes no negotiation move; negotiation stays outside this skill and starts only after the Owner Mandate is locked.
5. Absent evidence is written "not supplied". No proof is invented.

Handoff: the completed Vendor Claim Verification Record goes to `rapid-daci-decision-roles` and `boss-agreement-kit` for the Owner Mandate lock (Chain 9 Step 5), then to `negotiation` within the locked mandate.

## Changelog

- v0.1.4 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate.
- v0.1.5: frontmatter version only; F1 header stayed at v0.1.4.
- v0.1.8 (2026-12-28): F1 scope statement updated to name the chartered Vendor Claim Verification Record instead of stating that there is no other addition layer.
- v0.1.6 (2026-12-28, C9-V3-002): corporate strategy source in Field 1 and the Procedure changed from the small-business intake record to `corporate-marketing-intake`; added the Vendor Claim Verification Record (Chain 9 Step 4: claim, proof required, source checked, pass/flag status) before the Owner Mandate lock and `negotiation`; F6 amended to charter that record for corporate runs; F1 skill version aligned; internal framework IDs replaced by their skill names.
