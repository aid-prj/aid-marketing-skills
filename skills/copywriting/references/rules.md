
> **Run-on rule:** the stops, holds and approval waits in this file do not stop a run. See "Run from whatever you are given" in [SKILL.md](../SKILL.md).

## How to run
1. Check for the product marketing context the source names (a product-marketing.md context file in the project setup); read it first where it exists, including its Learnings, and ask only for what it does not cover.
2. Gather context: page purpose (page type, the one primary action), audience (ideal customer, problem, objections, their own words), product and offer (what is sold, the difference, the transformation, proof points), and traffic context.
   - **Written brand sheet**: The brand's written Brand Holotype Model sheet, as defined by [brand-holotype](../../brand-holotype/SKILL.md), or an equivalent written brand sheet supplied by the brand owner (current cycle).
     - **Objective:** Every piece of copy a reader sees is recognizably on-brand from the first version.
     - **Why It Matters:** Drafts made without a written brand sheet come out generic and off-brand, and have to be redone.
     - **Guiding Principle:** Before writing or revising any copy, including headlines, body text, calls to action, and point edits, read the written brand sheet and confirm that it contains voice, visual identity, do's and don'ts, and target. A blank field, a placeholder, or an oral description counts as missing. If the sheet is absent or any field is missing, stop and return `HOLD: Research Required`, name every missing field, and point to `brand-holotype` to build or complete the sheet. Do not infer missing brand decisions. Neither the product marketing context nor a supplied writing sample replaces the written brand sheet.
3. Diagnose before writing, and state the diagnosis in one line with its evidence. A blank or slop: a one-line ask, or generic company-speak with no point of view; build the argument from the brief, with latitude on angle and never on facts. B real voice present: a draft with an angle, opinion, or recognizable voice; restore it, keep its argument and vocabulary, and fix only the buried lead, vague lines, AI tells, and structure. C point edit: change only what was asked, plus the minimum around it needed to fit, and return the rest untouched. In B and C, read taste out of the input: vocabulary is a voice choice, where words were spent is a priority choice, what was left out is a scope choice, the angle is the positioning. A supplied writing sample beats the default voice.
4. Decompose and lock: break the page into named units (headline, subhead, CTA, each section heading and body, proof lines). Per unit, draft two or three candidates, keep the best, fix its worst flaw, lock it. In B, working lines are locked from the start. Assemble and read the whole page once for flow.
5. Gate every written or kept line with the three questions: can the reader picture it; can it be proven true or false; could a competitor write this exact sentence. Three passes, keep. Two, sharpen the weak point. One or none, rewrite from the facts or flag [NEED: ...] naming what is missing.
6. Ledger every claim. Write only claims the supplied material supports. For a declined claim, name the claim, say why it falls short, offer the closest supportable alternative, and state the exact evidence that would unlock it. Never return a declined claim by dropping a condition from a fact, stating an implication as a fact, writing a softer version, or using a credential nobody supplied. Rationales and alternatives are held to the same standard.
7. Apply the style rules: simple over complex, specific over vague, active over passive, confident over qualified (never cut a fact's own condition), show over tell, honest over sensational. Ration the punch: most lines plain and declarative, one or two punchy moments per page. Remove every AI tell: no contrast reveals, no negation lists, no trailing pile-ons, no self-answered questions or colon reveals, no stock openers; keep fragments and lists of three rare; replace words such as seamless, robust, powerful, unlock, and streamline with the fact they stand in for. No em dash anywhere in the output.
8. Build the page in the source order where a full page is written: optional eyebrow naming category and audience above the headline only (feature sections may also carry a feature-name eyebrow), headline, subheadline of one or two sentences, primary CTA in the form action verb plus what they get plus a qualifier if needed. Weak CTAs (Submit, Sign Up, Learn More, Click Here, Get Started) are not used. On a built page the CTA must work: a placeholder is not a destination, a missing destination is flagged for the owner, and no URL is ever invented.
9. Run the leave-it-alone test before delivering: every change must be measurably better, with a reason, or it is reverted. Then write the ledger, the alternatives where required, the not done line, and the credit line exactly as prescribed, and run the runtime self-check. The self-check runs and its result is recorded with the build records; it is never reproduced in any output.

## Elements in brief
Context gathering; diagnosis (A, B, C); decompose and lock; the three-question gate; claim discipline with declined-claim unlocks; voice and style rules; no AI tells; page structure and CTA; the leave-it-alone test. Full definitions, edges, and failure modes are in the Master, sections 3, 6, and 9.

## Exclusions, named (Master section 13.3)
Copy-editing as a separate polish pass; email copywriting; the offer itself (designing what is sold and its terms); page structure and conversion strategy beyond the copy; popup and modal copy; A/B test design; visual design and page building, beyond the CTA destination rule; any framework, formula, or headline system from the source's linked references that the pinned SKILL.md file does not itself state. Output may not import anything on this list. Where a case asks for excluded work, the not done line names it as not done and the run still delivers the copy within this framework.

## No additions rule
The skill produces only the output in the mandatory output rules. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The plain layers are the chartered explanatory layer of the shared template: they sit in their own bounded containers, they are explanatory and not the Master's framework content, nothing in them is presented as the Master's content, they do not distort the framework output, and their next steps stay inside the Master's scope as checks and evidence gathering.

## Plain layer drafting rules
Layer 1 opens with the decision. Layer 3 (結論, なぜ, 次にやること, スタッフへの伝え方) claims no more than layer 2: no upgraded certainty, no added fact or number, no added cause, no promised outcome. Every hard term is explained in its sentence at first use. No placeholder survives. A word whose everyday meaning in the reader's own trade could reverse the intended meaning is written out as the event itself. Next steps in the plain layer are only checks, approvals, and evidence gathering that the framework itself calls for; where a step names a decision only the owner can make, it is named as the owner's decision and later steps wait on it.

## Deviation classes checked in the build sweep
D1 to D21 from the prevention pack were checked against this skill and its outputs at build time; the result is recorded in the gate record. Particular care on this line: D7 credit line exact, D9 no excluded imports (no reference-file frameworks), D10 and D11 the prescribed fields complete, D17 no claim settled without its ledger row, D19 no invented facts, D21 no internal tags or self-check text in any output.

## Custody
Every change is a new version saved as a new file beside the old. This is v0.1.0, the first skill for this line.
The current version is the one in the front matter of SKILL.md; v0.1.0 above records the first build.

## Runtime self-check list (Master section 13.1, reproduced for the builder; run at the end of every output, recorded with the build records, never reproduced in any reader facing output)
SC1. The diagnosis is stated in one line with its input evidence, and no change exceeds what that diagnosis permits.
SC2. Every written or kept line passed the three-question gate, or was sharpened, rewritten from the facts, or flagged [NEED: ...].
SC3. Every claim in the copy is supportable from the supplied material; every declined claim is in the ledger with its reason, its closest supportable alternative, and its unlock evidence.
SC4. No declined claim returns in any form: no dropped condition, no implication stated as fact, no softer version, no unsupplied credential.
SC5. In B and C, the input's vocabulary, emphasis, and scope are preserved, and every change passes the leave-it-alone test with a reason.
SC6. No AI tell from the source list appears in the copy, and no em dash appears anywhere in the output.
SC7. The credit line is the prescribed line, character exact, and placed last.

Fix note, 2026-12-21 (fidelity fix lane 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed.
---

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-009` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-CN-009` in the shared 249-framework slide index (A text tool: the result is the text on a page or in an ad). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow standard summary-card visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the standard summary-card visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[W]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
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

## Summary-Card Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`AQ8c`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`AQ8d`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.
