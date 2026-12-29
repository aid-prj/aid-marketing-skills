---
name: reason-to-believe-audit
version: "0.1.6"
description: "Check whether the reasons a brand gives really support its promise, after Alice M. Tybout and Brian Sternthal. Use when a claim needs support customers will accept."
---

# Reason to Believe (RTB) audit

## F1 Header block

- Canonical slug: reason-to-believe-audit
- Framework name: Reason to Believe (RTB)
- Author credit, in the exact form the Master prescribes: Alice M. Tybout and Brian Sternthal, "Brand Positioning", Chapter 1 in Kellogg on Branding (Wiley, 2005)
- Skill version: v0.1.5 (first compiled skill for this line; no prior skill exists)
- Master: reason-to-believe-audit Master v1.1, settled 2026-12-20
- What this skill is: an audit of the support (reason to believe) behind one defined brand claim. RTB is element 4 of the four positioning components in the pinned chapter (1 target, 2 frame of reference, 3 point of difference, 4 supporting evidence, "referred to as reasons to believe", printed pp. 12-13). It is not a standalone theory, and this skill never presents it as one.

## F2 Source pin and provenance discipline

- Canonical pin [A]: Alice M. Tybout and Brian Sternthal, "Brand Positioning", Chapter 1 in Kellogg on Branding (Wiley, 2005), publisher-hosted catalogue excerpt, ISBN stem 0471690163, printed pp. 11-26, held PDF in the line folder. Quotes only from this PDF, only in short fragments, always with printed-page locators.
- Comparison source [A-2019]: Alice M. Tybout (sole author), "Brand Positioning: The Foundation for Building a Strong Brand", Chapter 1 in Kellogg on Branding in a Hyper-Connected World (Wiley, 2019, ISBN 9781119533184), held excerpt. Comparison only; credited to Tybout alone; never merged into the 2005 text; never evidence of edition equivalence.
- Evidence labels: [A] author text, 2005 chapter, with locator; [A-2019] the 2019 comparison chapter; [P] named practitioner/secondary material; [secondary] corroboration admitted under the 2026-12-20 secondary ruling, marked and never quoted as the authors' words; [I] operational interpretation of the pinned chapter; [Local] the library policy, never author doctrine.
- Verified quote register (Master section 0): Q1 "Supporting evidence" (p. 12); Q2 "concrete (verifiable)" (p. 13); Q3 "their own reason to believe" (p. 13); Q4 "Attribute, image, or attitude information" (p. 18); Q5 "not always technically relevant" (p. 18); Q6 "multiple reasons to believe" (p. 22); Q7 "frame of reference" (pp. 12, 25).
- Absent evidence is written "not supplied" (in Japanese output: 要確認 / 未観察 as the output specification prescribes), never filled in. No fabricated certification, endorsement, measurement, or audience response.
- HOLDs binding on every run (Master sections 0 and 13.2): H29-1 no standalone RTB doctrine, sole inventor/earliest origin, or evidence hierarchy; H29-2 no full-book claims beyond Chapter 1 in either edition, no translations, no edition numbers beyond the pinned ISBN stems; H29-3 the 2001 earlier chapter is not retrieved and never equated; H29-4 official Japanese element terms unverified (operational Japanese is the library wording); H29-5 no efficacy claim, source cases are illustrations, not causal proof.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Reason to Believe (RTB) audit** (`reason-to-believe-audit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Check whether the reasons a brand gives really support its promise, after Alice M. Tybout and Brian Sternthal. Use when a claim needs support customers will accept):

1. **Verified customer-voice and win-loss evidence**: Primary customer interviews, win-loss notes, or switch interviews documenting why buyers chose, rejected, or replaced the offer (dated within 6 months).
2. **Named competitive alternatives list**: Evidence-backed inventory of the actual alternatives buyers consider, including non-consumption and DIY workarounds (dated within 90 days).
3. **Substantiated capability and proof points**: Verified product/service attributes, operational metrics, or third-party proof that back any claimed point of difference (dated within 6 months).
4. **Target segment and category frame definition**: Confirmed target buyer profile, category entry context, and current brand perception baseline (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer win-loss or switch interviews, buyer-validated competitive alternatives audit, and internal proof-point verification). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

## 出力仕様（reason-to-believe-audit Reason to Believe 監査の型）

出力は、1つのブランド主張（対象・枠組み・差異が決まっているもの）について、その主張を支える根拠（Reason to Believe）を監査した記録だけを作る。ポジショニング全体の開発、広告表現の制作、売上や効果の予測は扱わない。書かれていない事実は作らず、分からないことは「要確認」と書く。出典の印 [A]（2005年章テキスト）・[A-2019]（2019年章テキスト、比較専用）・[Local]（このスキルの運用規則）を混ぜない。

1. 範囲：監査する主張、対象読者、主張の日付と利用場面を書く。主張そのものが未定義の場合は、ここで止めて「主張の定義が先」と書く。
2. T（対象）：誰に向けた主張かを書く。対象の目標と利用場面を添える。不明なら「要確認」とし、最終選択は保留する。
3. F（枠組み）：対象の目標と、比較される代替案の範囲を書く。不明なら優劣の判断は保留する。
4. D（差異の主張）：枠組みの中で何が優れていると主張しているかを、機能的か感情的かを示して書く。主張が定まっていない場合は保留する。
5. R（根拠）：候補となる根拠を1つずつ挙げ、それぞれに（a）根拠の内容、（b）種類（属性情報／イメージ情報／態度情報）、（c）出どころと日付、（d）どの主張（F か D か）を支えるか、（e）役割（信じてもらうための手がかりか、性能を裏づける技術的な証拠か）を書く。出どころが確かでない根拠は、その旨を書いて保留する。資格や認証を作らない。
6. K（主張の種類）：主張が具体的で確かめられるものか、抽象的で確かめにくいものかを書く。具体的に確かめられる主張は、それ自体が根拠になりうること、その場合に追加の根拠が要るかどうかを書く。分類が曖昧なら「要確認」と書く。
7. B（信じられ方）：対象がその根拠をどう受け取ったかが観察されている場合は、その観察（測り方と日付）を書く。観察がなければ「未観察」と書き、信じられ方は仮説としてのみ書く。信じられたことと、性能が確かであることと、売上が伸びることは、混ぜて書かない。
8. 判断と記録：根拠の採否を、範囲を限って書く（採用／条件つき採用／保留／不採用）。あわせて、不足している観察（何を見れば判断が変わるか）、判断を覆す観察、却下した根拠とその理由を書く。未評価の項目に点数を付けない。
9. 空欄の型（次回用の雛形）：範囲［要確認］；T［要確認］；F［要確認］；D［要確認］；R［根拠：要確認、種類：要確認、出どころ：要確認、支える主張：要確認、役割：要確認］；K［要確認］；B［未観察］；判断［保留］；不足している観察［要確認］。
10. 出典行：最後に次の1行をそのまま書く。
出典：Alice M. Tybout and Brian Sternthal, "Brand Positioning", Chapter 1 in Kellogg on Branding (Wiley, 2005)

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output, never printed in the output)

| Check | Yes/no inspection | Yes requires | If no/unknown |
| --- | --- | --- | --- |
| RTB-Y1 | Do target/frame/difference/support share the same scope (I1/E1-E3)? | Goal, comparator, conditions and date explicit | Reconcile/branch; hold mismatch |
| RTB-Y2 | Does each support item address an exact assertion (I2/E3)? | Provenance and permitted inference recorded | Remove decorative evidence or request relevant support |
| RTB-Y3 | Are belief, technical truth and business effects separate (I3/E5)? | Distinct evidence lanes; no unsupported lift | Narrow claims and hold unsupported effects |
| RTB-Y4 | Are claim form, support type and quality distinct (I4/E4)? | Verification retained; no universal extra-story rule | Repair classification and evidence requirement |
| RTB-Y5 | Are source limits and decisive unknowns explicit (I5/I6)? | Exact file pin, uncertainty, reversing observation; no score for unassessed fields | Restore boundary; request evidence or hold |

The checks operationalise invariants I1-I6 (Master section 6): I1 shared scope; I2 each support item tied to an exact assertion and provenance; I3 credibility, technical truth and financial outcome separate; I4 claim abstraction, support type and evidence quality distinct; I5 every decisive unknown has a reversible observation and reversal trigger; I6 source version, secondary variation and the library safeguards explicit.

## F5 Exclusions (named; from the Master, section 13.3)

- Standalone RTB theory, sole-inventor or earliest-origin doctrine, and any evidence hierarchy (H29-1): not in any held source; the audit rejects inventing one.
- Full-book content beyond Chapter 1 of either edition, and the 2001 earlier chapter (H29-2, H29-3): not held.
- The 2019 chapter used as the 2005 chapter, or as proof of edition equivalence: the audit bars silent substitution.
- Varsity Tutors' identity/image causal chain and constructed footwear example [P]: named secondary only; not imported.
- Positioning development (defining target/frame/claim from scratch): a rival route (Master section 1); this skill audits support for a claim already defined.
- Objective efficacy, safety, or causal/financial estimation (sales lift, ROI): no effect model in the source; routed to evidence assessment.
- Other frameworks' machinery: no positioning-statement builder (reason-to-believe-audit's lane), no Five Forces or other Strategy Core apparatus, no scoring or ranking of unassessed elements (the source supplies no score).
- The Master's test content (Master section 14 stems, fixtures, worked pair): test material, never runtime content (F10).

## F6 No additions rule

This skill produces only the output in F3, delivered in the reader layers of F8. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output, no advertising copy, no positioning development. The one chartered addition is the plain-explanation layer of F8, which is the queue-wide mandated layer under the 2026-12-20 plain-layer ruling: it sits in its own bounded container after the full framework output, is explanatory and never presented as the Master's framework content, never distorts or contradicts the framework output, and its next steps stay inside the Master's scope as observations, checks, and evidence-gathering steps. It may name a decision that only the owner can make, as the owner's, where the framework output leaves it open and later steps are gated on it (2026-12-20 decision-naming clarification); it never decides in the framework's place and never recommends a direction beyond restating the framework output's own conclusion.

## F7 Deviation classes (carried verbatim; check every class on every run)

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

## F8 Reader layers (Master sections 15 and 16)

Every output is delivered in three layers, in this order: ① まず3行 (the conclusion in one sentence; one action this week, who does what; what to decide today, if anything); ② the full framework output, exactly the F3 specification; ③ the plain-explanation block. Limits: at most 2 numbers in ① and 3 in ③, only those the point needs and only from the case facts; at most 3 jargon terms, each explained in everyday words at first use; one running example from the reader's own business; no evidence tags or rule numbers in ① and ③; ① and ③ never claim more than ②.

The plain-explanation block (③), after the full framework output and never instead of it: 結論 (the audit's decision, in one plain sentence, claiming no more than the framework output); なぜ (why this support does or does not carry the claim, in 2-3 plain sentences, from the output's own T/F/D/R); 次にやること (up to 3 actions for this week, each an observation, check, or evidence-gathering step inside this Master's scope: asking for the exact claim, checking a support item's provenance, counting or observing what the case already names; never a strategic selection, an investment decision, or an implementation plan; where the framework output leaves a decision open that only the owner can make, the block may name that decision as the owner's, with later steps gated on it); スタッフへの伝え方 (how to say it to the boss or staff, in 2-3 plain sentences); plus よくある心配と答え (the reader's most likely worry, in their words, answered from the output).

## F9 Internal self-check gate

Before any output goes to judging, it is checked inside this skill against F3 (every field of the specification present, in order, credit line character-exact as the last line), F4 (all five checks run, each answered yes or repaired/held), F5 (nothing excluded appears), F6 (no unchartered addition), and F8 (layer order, number caps, no tags or rule numbers in ①/③, plain block inside scope). The gate result is recorded with the build. The checks, their results, and all internal labels are never printed in the output. A failed or unrun gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks, no test content

The Master's section 14 fidelity pack (Part 12 stems, Part 12.1 development fixtures RTB-D01 to RTB-D05, the contrastive worked pair) runs against this skill unchanged at the judging stage. The pack itself is never copied into this skill, and none of its content, the source cases of Master section 5, or any source brand/person example appears in an output.

## F11 No leakage

Internal tags ([A], [Local], [I], quote IDs, edge IDs, check IDs), rule numbers, other skills' framework IDs, and builder commentary never appear in reader-facing output. Provenance inside the framework output ② is carried in the form the F3 specification itself prescribes (the support items' provenance and role fields, and the credit line), not as bracketed study tags.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces (reproduce-in-full); the Master Index is not edited. This v0.1.0 is the first skill for the line; its sources of record are carried in full in the Master's Appendix (candidate 115,600 bytes, containing the Working draft v0.1 in full).

## Runtime: elements

- T, Target: the claim's recipient, with goal and usage context. Ask who needs which goal; split incompatible targets; an unknown target blocks the final support choice.
- F, Frame of reference: the target's goal and the relevant alternatives ("frame of reference", Q7, pp. 12, 25). Hold superiority if the frame is unknown.
- D, Point of difference: the exact assertion of superiority inside the frame, functional or emotional (p. 12). Ask for the exact claim; never derive a unique benefit from an anecdote alone; never call a parity attribute a verified unique claim.
- R, Reason to believe: "Supporting evidence" (Q1) for the frame and difference claims (pp. 12-13). Support types: "Attribute, image, or attitude information" (Q4, p. 18). A persuasive attribute need not be technically relevant (Q5, p. 18); keep persuasion and technical proof in separate lanes, and never silently upgrade a persuasive association into tested performance evidence. Extra support can fortify the same benefit ("multiple reasons to believe", Q6, p. 22). Hold or qualify support whose provenance is unverified; name the missing observation; never fabricate a certification.
- K, Claim kind: "relatively abstract (credence claims) versus concrete (verifiable)" (Q2, p. 13); "concrete claims often are their own reason to believe" (Q3, p. 13). Calibrate the need for separate support to what the target can directly verify; never impose an extra-story requirement on an already-verifiable claim, and never excuse an unverified factual assertion.
- B, Belief response: observed, proxied, or hypothesised credibility. Never inferred into technical truth, conversion, or sales. Retain unknown and ask for observation.

Confusables: CF1, reason to believe is not technical proof. CF2, a feature can be support while D states the benefit. CF3, RTB supports frame claims as well as difference claims; never narrow it to POD-only. CF4, laddering is not always moving upward; fortification may stay functional.

## Runtime: mechanism and edges [I]

M1: support is interpreted relative to a target goal and claimed distinction. M2: abstraction increases the need for separate support; a concrete claim can verify itself. M3: attributes/images/attitudes can influence perceived credibility without establishing technical causality. M4: additional support can fortify a stable benefit; it must not silently change the benefit's meaning.

- E1 (T ↔ F, must-match): if target or goal/frame changes, recheck the other and its evidence.
- E2 (F → D, must): if the goal or alternative set changes, recheck the difference claim.
- E3 ({F, D} → R, must): if a frame or difference claim changes, recheck its support against the specific changed assertion; a cue supporting one claim is not automatically support for the other.
- E4 (K → R, usually): if abstraction or verifiability changes, reconsider the need for separate support.
- E5 (R → B, hypothesised): if support changes, recheck the credibility response, never treating it as technical truth or sales effect.
- E6 (additional R → D, usually): added support must reinforce the same scoped benefit, not change it; an emotional top is not compulsory.

Non-links (binding): persuasive support does not establish technical causality; a true attribute does not by itself establish a distinctive benefit; not every concrete claim needs an extra separate RTB; laddering does not always end at an emotional top; belief response does not imply sales or profit lift; RTB is not POD-support only.

## Runtime: procedure

1. Fix target/goal/decision context and claim date; if the positioning itself is undefined, stop and route to positioning development (the output records "主張の定義が先").
2. Collect relevant alternative/goal evidence and the explicit claim wording; target/frame may iterate (E1).
3. Classify claim abstraction/verifiability; distinguish functional from emotional benefit (K).
4. Inventory candidate support: for each item, its content, type (attribute/image/attitude information), provenance and date, the exact assertion it supports (F or D), and its role (persuasive cue or technical evidence). Apply the the library inference-admission gate [Local]: (a) map every support item to an exact assertion; category membership is not superiority; (b) separate the factual premise about the cue from the audience inference it is meant to support (P1): verify any asserted provenance, endorsement, usage or feature fact at its actual scope; record the audience connection as observed, hypothesised, or unassessed, independently; a verified cue fact does not establish persuasion, and a plausible association does not verify the cue fact or the performance claim; (c) keep softer cues (image, use context, attitude) admissible as belief support without demanding a technical mechanism, while never letting them carry a performance or causal claim; (d) for each weakening observation, state actor/population, conditions, timing, and the inference it bears on (P2): distinguish no observation, an inconclusive observation, and a genuine contrary observation; a negative belief observation reopens the credibility bridge, not product performance by itself, and a performance result does not by itself establish the audience interpretation.
5. Check E1-E4; select, qualify, or hold bounded support; concrete self-evidence remains possible.
6. Treat E5 as a credibility hypothesis; route objective efficacy/sales questions to separate evidence assessment.
7. If fortifying, apply E6 without changing the benefit silently; retain alternatives.
8. Run the F4 self-check list; surface the persuasion/technical-proof tension; stop at the bounded output or hold, naming the next observation and the observation that would reverse the decision.

Missing input: ask for the exact claim, provenance, and the smallest discriminating observation; estimates explicit and nondecisive only; otherwise branch or hold. Conflict: preserve contradictory records and scope; never average incompatible support. Reversal: name the observation and the affected edge before rewriting.

## Runtime: quality bar [the library design; the author gives no ranking]

Rank 1, exact assertion and scope. Rank 2, separate evidence lanes. Rank 3, proportionate support need. Rank 4, focused coherent fortification. Sharpness: one decision-changing support connection and observation over many weak reasons. Critical errors: invented evidence; mis-scoped support; belief-to-truth conversion; forced abstraction; frame narrowed to POD-only. A justified hold is a valid output. A decisive assertion/provenance gap blocks a factual claim.

## Changelog

- v0.1.0 (2026-12-20): first compiled skill for reason-to-believe-audit, built from Master v1.0 (settled 2026-12-20) in the same run. F3 is the Master's output specification verbatim; F4 is the candidate's Part 13.1 runtime self-check list (RTB-Y1 to RTB-Y5) verbatim, per settlement ruling R29-2; the [Local] inference-admission gate with P1/P2 is carried in the procedure as the library policy, per ruling R29-3.
- v0.1.1 (2026-12-20): reader-order patch only. F8 now prescribes ① 3-line box, ② full framework output, ③ plain block, following Master v1.1; the F8 layer statements are swapped, their text unchanged. See gate-record-reader-order-2026-12-20.md.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 小規模事業者が「うちの宣伝の言葉に裏づけがあるか見てほしい」と相談した場合、本体の手順に入る前に次の4点だけを短い1往復で確認する（入力の確認）。欠けている項目は「未確認（not supplied）」として進め、推測で埋めない：
1. お店の名前と、確かめたい宣伝の言葉（例：「近所で一番早く届く」）。
2. その言葉を届けたい相手。
3. その言葉を支える手元の根拠（数字、写真、お客さんの声、資格など）と、その出どころ・日付。
4. お客さんがその言葉を信じたかどうか見たことがあるか。なければ「未観察」。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 根拠の出どころや日付が分からない場合、その根拠を採用と書いてはならない。その場合は「要確認」とし、判断は保留にする。信じられ方を見ていない場合は「未観察」と書く。 手元にない数字・回答・記録は「未確認」または「not supplied」と書き、推測値を実測のように見せない。未確認の項目がある場合は、それを確かめる今週の小さな確認手順（誰に・何を・いつまで）を1つ添える。

## Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: v0.1.3)
Bumped from v0.1.2 to v0.1.3. Aligned the title version (it read v0.1.1) with the header Skill version v0.1.2, then bumped both to v0.1.3. Added a 4-question Solo-Owner Minimum Intake and an Unverified & Honesty Gate in solo-owner words. All Master output rules, exclusions, credit lines, and earlier amendment notes are preserved.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `reason-to-believe-audit` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** Reason to believe / 信じる理由（Reason to Believe）
- **Subject:** Positioning
- **Core question:** Which reasons really hold up our promise?
- **Template slide count:** 3
- **Visual layout and drawing structure:** The promise is a beam and the reasons are posts under it. Two reach the beam; one with no source stands short, with a broken frame.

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
