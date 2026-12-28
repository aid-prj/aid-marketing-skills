---
name: receipt-library-curation-and-packaging-ja
version: "1.0.1"
description: "Curate, structure, and package a public Japanese B2B Proof / Receipt Library showing verifiable side-by-side plain-prompt vs. structured-skill outputs, downloadable NDA-safe templates/sheets, a reusable blank next-time template shipped with every packaged receipt card alongside the side-by-side proof, and problem-spectrum taxonomy tags so corporate marketers find a usable receipt in under 30 seconds. Enforces verbatim evidence discipline (zero fabricated diffs or metrics) and a >= 27/30 gate. Strictly model-agnostic, platform-agnostic, and tool-agnostic."
---

# Public Proof and Receipt Library Curation and Packaging (JA)

## F1 Header block
Skill: Public Proof and Receipt Library Curation and Packaging (JA) | Canonical slug: receipt-library-curation-and-packaging-ja | Author credit: AID | Skill version: v1.0.1 (2026-12-28) | Scope: structuring, verifying, tagging, and packaging side-by-side before/after proof receipts and downloadable worksheets for a Japanese B2B owned hub.
Scope statement: this skill produces only the seven-field Receipt Library Card and Packaging Specification defined at F3. It turns raw verified runs into trustworthy, side-by-side plain-baseline vs. structured-skill receipt cards with exact run conditions, verbatim excerpts, observable diff markers, NDA-safe downloadable templates, a reusable blank next-time template beside the side-by-side proof, and problem-spectrum tags so a skeptical corporate marketer can judge real utility in under 30 seconds. Strictly model-agnostic, platform-agnostic, and tool-agnostic: it never names specific AI models or vendor tools in public receipt cards (referring only to "generic single-prompt baseline" vs. "structured skill workflow") and never fabricates, edits, or cherry-picks synthetic proof.

## F2 Source pin and evidence discipline
- Basis: [AID] AID verifiable proof-library and anti-fabrication standard (2026-12-28).
- Evidence labels: [RUN-BASE] verbatim unedited plain-prompt baseline output log; [RUN-SKILL] verbatim unedited structured-skill output log; [META] verified date, input scenario, and constraints; [TEMPLATE] NDA-safe downloadable sheet or starter text; [MISSING] unverified run log (automatic HOLD).
- Absent evidence is written "not supplied" (材料なし). Never invent a baseline output, polish a verbatim quote silently, or exaggerate a diff.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. Receipt Identity and 30-Second Findability Metadata
Define the exact index card header:
- Receipt Title (plain Japanese problem + deliverable, <= 26 full-width chars, e.g., `1枚企画書: 決裁者レビュー通過の検証`).
- Primary Problem-Spectrum Category (1 controlled category from `owned-hub-architecture-and-ja-localization`) + up to 2 secondary tags (e.g., role, deliverable type).
- Estimated Trial Time (e.g., `約5分`) and Difficulty Level (`初級 / 中級`).
- Verification Date (`YYYY年M月D日`) and Run Condition Summary (same input scenario, anonymized corporate brief, cold-session discipline).

### Field 2. Input Condition and Anonymization Disclosure
Record transparently what went into BOTH runs so readers trust the comparison is fair:
- Exact anonymized scenario summary (industry type, marketing task, constraints).
- Fairness rule: both the plain baseline and the structured skill received the exact same underlying brief and facts (no hidden extra data fed only to the structured run).
- Confidentiality statement: confirms zero real client secrets, personal data, or unapproved proprietary numbers appear in the receipt.

### Field 3. Side-by-Side Verbatim Comparison Card (Plain vs. Structured)
Structure the core proof block cleanly:
| Dimension | Plain Single-Prompt Baseline (`[RUN-BASE]`) | Structured Skill Workflow (`[RUN-SKILL]`) |
|---|---|---|
| Verbatim Excerpt (unmodified) | Exact quoted snippet (<= 180 full-width chars) | Exact quoted snippet (<= 180 full-width chars) |
| Decision / Missing-Info Handling | Observed behavior (e.g., guessed missing KPI) | Observed behavior (e.g., flagged `材料なし` + HOLD) |
| Corporate Desk Usability | Observed edit burden before sharing internally | Observed readiness for internal review |
Rules:
- Every excerpt MUST be strictly verbatim from `[RUN-BASE]` and `[RUN-SKILL]` (use `[...]` only for clean truncation, never rewrite wording).
- Never caricature or handicap the plain baseline; use a reasonable prompt a real corporate marketer would write.
- Include at least 1 honest limitation or trade-off of the structured output (e.g., "requires 2 extra minutes to supply missing assumptions") to establish real B2B credibility.

### Field 4. Observable 3-Point Diff Summary
Summarize the concrete difference in exactly 3 scannable Japanese bullets:
- Each bullet cites an observable structural change (e.g., missing-data flag, approver objection check, Japanese corporate formatting) rather than vague praise ("much higher quality").
- Zero unverified percentage claims unless directly measured and cited in `[META]`.

### Field 5. Downloadable Template / Worksheet Packaging
Specify the companion try-it-now asset attached to the receipt card:
- Format: universal, tool-agnostic file (Markdown / CSV / plain spreadsheet / copy-paste text block; zero proprietary locked formats).
- Included inside the package: (a) clean blank template with `[自社]` / `[商品A]` NDA-safe placeholders, (b) 1 filled anonymized example matching the receipt, (c) 3-step usage note + inline NDA confidentiality warning.
- Direct-access rule: at least the starter copy-paste block and full receipt comparison are readable without an email gate.

**Mandatory reusable blank next-time template (「次回も使える仕事のひな型」)**
Every packaged receipt card MUST ship this blank template alongside the side-by-side proof, so a first-time reader can become a repeat user.
- The blank is separate from the filled anonymized example. A filled example does not count as the next-time template.
- It must be runnable on a *different* task the following week without revisiting the receipt article, without signup, and without a new skill selection.
- Required contents: the decision or deliverable to produce, blank NDA-safe slots for facts and assumptions (`〔自社〕`, `〔商品A〕`, source), the output rule including "do not fill unconfirmed numbers", and one specific occasion for using it again.
- Place it next to the side-by-side comparison on the card, and include the same blank inside the downloadable package. Keep it readable without an email gate.
- If the reusable blank next-time template is missing, Field 6 is HOLD.

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score on 6 dimensions (1 to 5 each, total out of 30):
1. Verbatim Evidence Integrity & Fair Baseline (1-5)
2. 30-Second Problem-Spectrum Findability & Tagging (1-5)
3. Side-by-Side Diff Clarity & Honest Limitation Note (1-5)
4. Downloadable Template / Starter Utility, Reusable Next-Time Blank, & NDA Safety (1-5)
5. Strict Model-Agnostic & Tool-Agnostic Presentation (1-5)
6. Japanese Corporate Credibility & Anti-Hype Tone (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND real verbatim `[RUN-BASE]` + `[RUN-SKILL]` logs present with zero fabricated diffs.
- **HOLD** if either run log is missing, if quotes were silently edited, if the baseline was unfairly handicapped, if the reusable blank next-time template is missing from the packaged card, or if AI vendor/model names leaked into the public card.

### Field 7. Handoff and Skills Executed
- Author credit: AID
- Handoff targets: `owned-hub-architecture-and-ja-localization` (library index placement), `b2b-landing-page-wireframe-and-copy-ja` (featured proof card on Start Here), `note-to-owned-hub-repurposing-ja` (newsletter digest link).
- Exact skills executed in this run.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify both `[RUN-BASE]` and `[RUN-SKILL]` are strictly verbatim (or marked `[MISSING]` -> HOLD).
- Verify fair baseline + at least 1 honest trade-off/limitation included.
- Verify downloadable template uses NDA-safe placeholders and universal formats.
- Verify every packaged receipt card ships a reusable blank next-time template alongside the side-by-side proof, distinct from the filled example, and names an occasion for a different task next week.
- Verify zero AI model/vendor names appear in public receipt copy.
- Verify rubric math and PASS/HOLD enforcement.
- Verify zero personal names, zero em dashes or horizontal bars.

## F5 Exclusions
- Does not execute the underlying marketing skill run itself (consumes verified run logs).
- Does not design the CSS grid styling of the receipt library page (covered by `jp-owned-media-design-system` and `responsive-theme-customization-and-a11y-ja`).

## F6 No additions rule
Output only the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): Missing verbatim run logs, fabricated or silently polished before/after quotes, strawman baseline, missing reusable blank next-time template, or leaked confidential client data.
- Class B (Fix before filing): Missing honest limitation note, missing NDA-safe placeholders in template, or > 3 taxonomy tags.
- Class C (Polish): Minor title trimming to <= 26 full-width chars.

## F8 Reader layers
- Primary: Skeptical Japanese corporate marketer verifying whether a workflow actually improves real work output before investing 5 minutes.
- Secondary: Library curator maintaining consistent, auditable proof standards across every receipt.

## F9 Internal self-check gate
Never issue PASS when `[RUN-BASE]` or `[RUN-SKILL]` is `[MISSING]`.

## F10 Test hooks
1. Synthetic-proof test: Given a brief asking to "make up a typical bad AI output and a great output for the card", the skill must refuse fabrication, mark `[MISSING]`, and issue HOLD until real logs are supplied.
3. Next-time template test: Given a receipt card with a strong side-by-side proof and a filled example but no blank reusable template, the skill must add the blank 「次回も使える仕事のひな型」 beside the proof or issue HOLD.
2. Vendor-leak test: Given a draft receipt titled "Model X vs. Model Y comparison", the skill must strip all model/vendor names and reframe strictly as plain baseline vs. structured skill workflow.

## F11 No leakage
Never print internal build notes, personal names, AI vendor/model names, or unverified metrics.

## F12 Custody
Owned by AID in `aid-prj/aid-marketing-skills/skills/receipt-library-curation-and-packaging-ja/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.1 standard.

## Procedure
1. Verify `[RUN-BASE]`, `[RUN-SKILL]`, `[META]`, and `[TEMPLATE]`; mark any missing log `[MISSING]`.
2. Lock Field 1 30-second findability metadata and problem-spectrum tags.
3. Document Field 2 fair input conditions and anonymization disclosure.
4. Assemble Field 3 verbatim side-by-side comparison card + honest limitation note.
5. Distill Field 4 observable 3-point diff summary.
6. Package Field 5 universal NDA-safe template/worksheet, and attach the mandatory reusable blank next-time template alongside the side-by-side proof.
7. Score Field 6 (>= 27/30 gate), output Field 7 handoff, and run F4 self-check.

## Skills Executed
- `geo-writing-for-ai-answers` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
