---
name: article-outline-ja
legacy_id: SK-W11-JA
version: "1.0.3"
description: "Build a native Japanese article outline with Japanese reader claim-order, H2/H3 structure, evidence slots, a locked running example, and a clean title-first handoff into japanese-note-channel before note-long-form-article-ja drafts the body."
---

# Article Structure and Outlining (Native Japanese)

## F1 Header block
Skill ID: SK-W11-JA | Skill: Article Structure and Outlining (Native Japanese) | Author credit: AID, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28, Round 2 UX 90%-bar patch on v1.0.2: 1-Turn Direct Outline Mode, 2-line editorial sign-off boundary, and on-demand working section) | Scope: native Japanese article outlining for Note, corporate blogs, and long-form Japanese owned media in Chain 6 (Owned Content, SEO/GEO and Organic Distribution Engine).
Scope statement: this skill produces only the five-field native Japanese outlining output specified at F3 (Japanese intake lock, claim inventory and evidence slots in Japanese reader order, H2/H3 section outline with running example and plain close slot, title-first handoff contract for `japanese-note-channel`, and outline readiness verdict). It replaces the wrong-language `article-outline-je` (which orders claims for English readers and drafts through `english-from-japanese-thinking`) for native Japanese articles. It does NOT write the full article body (that belongs to `note-long-form-article-ja` AFTER `japanese-note-channel` locks the final title). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [AID] AID native Japanese outlining method designed from the 2026-12-28 Chain 6 V1/V2 meta-audit findings, aligning upstream intake (`seo-writing-ja`, `monthly-marketing-calendar`, completed framework runs) with downstream title lock (`japanese-note-channel`) and body drafting (`note-long-form-article-ja`). No external author doctrine is claimed.
- Evidence labels: [SUPPLIED] verified case facts, framework outputs, primary sources with dates, and search-intent records provided for the run; [AID] native Japanese structural and claim-ordering rules.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never invented. A claim with no verified evidence slot is never kept in the outline.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Japanese Intake Lock (completed before any outlining):
- **Target Japanese reader & situation:** who the reader is and their exact weekday work trouble in the reader's own Japanese words, plus the reader's common misconception if supplied (or "not supplied").
- **One-sentence core takeaway (結論1文):** the single judgment or practical move the reader should remember, stated at the exact certainty level the supplied evidence supports.
- **Upstream locks carried:** article form (`pain-door` or `framework hub` / `explainer`), target Japanese search query and search intent from `seo-writing-ja` (or "not supplied" if non-search piece), voice contract reference from `voice-system-builder`, and completed framework run (framework name, conclusion, certainty label, and open limits) if this is a framework-backed piece.
- **Verified fact ledger:** every fact the core takeaway depends on, listed one per line with its exact source and date.
- **Stated unknowns (未確認・限界):** what the writer does not know or what the evidence does not establish, listed one per line.
If the core takeaway or verified fact ledger is missing, write "not supplied", hold in Field 5, and do not build an outline.

Field 2. Claim Inventory and Evidence Slots (Native Japanese Reader Order):
- **Governing order lock:** choose exactly one governing order with a one-sentence reason tied to the article's job:
  - `結論先行型 (Conclusion-First)`: for decision, diagnosis, misconception-correction, or business-comparison articles where Japanese business readers need the verdict on screen 1 before the proof.
  - `手順・思考順型 (Linear Work-Order)`: for step-by-step guides or walkthroughs where the reader must execute Stage A before Stage B makes sense.
- **Claim table:** list every claim the article wants to make in the exact native Japanese reader order locked above (never English-translated order). Each claim row carries:
  1. Claim ID and plain Japanese statement.
  2. Exact evidence slot (the Field 1 fact line, completed framework field, or checked primary source that supports it).
  3. Status: `keep` (verified evidence slot named), `demote` (no slot yet; rewritten as a stated unknown and moved to the unknowns/limits block), or `cut` (no slot and not statable as an unknown; removed completely).
A claim with no evidence slot is never marked `keep`.

Field 3. Native Japanese H2/H3 Section Outline:
- **Opening hook slot (冒頭120字・ファーストビュー設計):** how the opening pays off the title and reader pain in the first screen without throat-clearing or generic filler.
- **One locked running example (一貫した具体例):** name the single realistic Japanese business scenario or case carried across the body (no second competing example that splits reader focus).
- **Length target & center of gravity (文字数目安・重心セクション):** target Japanese character count (e.g., 2,500 to 4,500字) and which H2 section carries the core proof weight.
- **H2/H3 sequence:** one H2 per kept claim cluster in Field 2 order (with H3 sub-steps where needed for Japanese mobile scannability). Every H2/H3 entry states:
  1. Working Japanese heading (stating one concrete conclusion or named content in plain Japanese - never vague clickbait or abstract noun-only labels).
  2. Kept claim(s) carried by that section.
  3. Exact Field 2 evidence placed directly under the claim it supports (never deferred to a later section).
  4. One-line reader takeaway ("読者がこの節で得る判断・手順").
  5. Specialist terms introduced in this section (each flagged for plain-Japanese explanation at first use).
- **Plain close slot (まとめ・限界・次の一手):** ends with (a) conclusion restated in plain Japanese, (b) what remains unknown or outside scope, and (c) one concrete next action the reader can take this week.

Field 4. Title-First Handoff Contract for `japanese-note-channel`:
Because `note-long-form-article-ja` Field 1 holds unless a final title and article form are supplied by `japanese-note-channel`, this field explicitly packages the exact handoff to `japanese-note-channel` BEFORE body drafting:
- Article form (`pain-door` or `framework hub`) and target reader situation.
- Connecting Japanese term / search query from `seo-writing-ja` with the two-tier Japanese title-length gate carried explicitly: SEO search title tier (primary query front-loaded inside 28 to 32 full-width characters for mobile SERP) and Note display headline tier (total title <=45 Japanese characters).
- Hard claim ceiling (every qualifier, scope limit, or uncertainty that the title must NOT widen or overstate).
- Explicit sequence lock: `article-outline-ja` -> `japanese-note-channel` Mode 1 (Pre-Draft Channel Spec: locks final title + opening 120 chars) -> `note-long-form-article-ja` (drafts full Japanese body using the locked final title unchanged) -> `japanese-note-channel` Mode 2 (Post-Draft Packaging & Publish Checklist).

Field 5. Outline Readiness Verdict:
- Verdict: `READY FOR TITLE LOCK (japanese-note-channel)` or `HOLD (missing intake or ungrounded claims)`.
- If `HOLD`, list the exact missing Field 1 inputs or unresolved claims blocking handoff.
- Confirm zero body prose was prematurely drafted here and zero ungrounded claims remain in `keep`.

Credit line, written exactly as the last line of the framework output:
出典：article-outline-ja「日本語記事構成・アウトライン設計（ネイティブ日本語版）」はAIDの独自メソッドです。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AO1. Was Field 1 completed in full before outlining, holding cleanly if core takeaway or verified facts were missing?
- AO2. Does Field 2 lock one native Japanese governing order (`結論先行型` or `手順・思考順型`) and ensure zero `keep` claims lack an exact Field 1 evidence slot?
- AO3. Does Field 3 place every piece of evidence in the exact H2/H3 section where its claim is made, lock one running example, set a character-length target and center-of-gravity section, and include the plain close slot?
- AO4. Are all H2/H3 working headings written in natural, concrete Japanese (never translated English essay structure and never routed through `english-from-japanese-thinking`)?
- AO5. Does Field 4 package the exact title-first handoff to `japanese-note-channel` BEFORE `note-long-form-article-ja`, including the claim ceiling and connecting term?
- AO6. Did this skill stop cleanly at the outline without drafting the full article body?
- AO7. Terminal PNG gate: has the 1-page visual summary card been rendered as a PNG, verified to exist, and visually inspected?

## F5 Exclusions
Ordering claims for an English reader or routing through `english-from-japanese-thinking`; keeping any claim without a verified Field 1 evidence slot; writing the full Note/blog article body inside this skill; handing off directly to `note-long-form-article-ja` without locking the final title via `japanese-note-channel` first; introducing two competing running examples; inventing facts, quotes, or numbers; vague abstract H2 headings that hide the section's point.

## F6 No additions rule
Deliver only the five F3 fields in the F8 reader layers. Do not draft the full Japanese article body or X promotion threads here.

## F7 Deviation classes
- D1 (English-order drift): importing English essay order or `article-outline-je` translation steps into a native Japanese outline.
- D2 (Floating claim): marking a claim `keep` with no named Field 1 fact or framework source.
- D3 (Title-order reversal): routing straight to `note-long-form-article-ja` without passing through `japanese-note-channel` for final title lock.
- D4 (Premature drafting): writing full article paragraphs instead of a tight outline.
- D5 (Split example): switching running examples mid-outline.
- D6 (Leakage): leaking internal tags, IDs, or check codes into reader layers ① or ③ or onto the delivered PNG.

## F8 Reader layers
**1-Turn Direct Outline Mode (Round 2 UX 90%-bar rule)**: when the initial prompt already supplies the core insight, target reader, and channel (such as Note), deliver the complete writer-facing outline and brief directly on Turn 1 without forcing a blocking intake turn. Mark any missing evidence or brand guardrails cleanly with `[要確認: ...]`, and place at most 2 optional tuning questions at the very bottom only if needed.
**Default writer-facing output (target 500 to 620 non-space Japanese characters)** comes first and delivers only five concise items, in this order:
1. **タイトル案** (respecting the two-tier title gate: SEO <= 32 full-width chars / Note display <= 45 chars).
2. **書き出し案** (within 120 Japanese characters, hook-first).
3. **見出し構成** (paired cleanly with `editorial-narrative-arc-ja` Arc A or Arc B beats when narrative mode applies, zero internal arc labels exposed).
4. **執筆メモ** (voice, target length, single locked running example, usable evidence boundary).
5. **確認ポイント（言わないこと・OK境界）**: a compact 2-line editorial/manager sign-off check listing what the article explicitly will NOT claim and the non-sales boundary so an editor or boss can approve in 10 seconds.
Keep internal outline labels, structural tags (for example the governing-order label and claim status labels), the intake lock, the claim status table, the downstream check order, and other metadata out of this writer-facing view.
**On-Demand Working Section (do NOT auto-dump below the writer-facing view in standard turns; emit only when the user asks 「詳細記録を表示」 or when an automated audit requires full ② custody):**
- Append a single compact 1-line footer: 「※根拠台帳・構成設計ログ（編集・確認用）が必要な場合は『詳細記録を表示』とお伝えください。」
- When expanded on demand (or in audit mode), render under 「作業用の記録（編集・確認用）」:
  1. ① まず3行 (first): plain Japanese summary of the core takeaway, governing order, and total H2 sections ready for title lock (at most 2 numbers; zero internal IDs or tags).
  2. ② Full structured output: Fields 1 to 5 in order, ending with the exact credit line.
  3. ③ やさしいまとめ (final bounded explanatory block): 結論 / なぜこの構成順にしたか / 次にやること（タイトル確定と本文執筆の順） / 執筆者・編集者への共有メモ (at most 3 numbers; zero internal IDs or tags; never claims more than ②).
The writer-facing view is a packaging of the five F3 fields, not an added field.

## F9 Internal self-check gate
Verify F3, F4 (AO1 to AO7), F5, F6, F8, and D1 to D6 before release. Record gate results in the working record; never expose internal gate checks in reader-facing output.
- Terminal PNG image gate: render and visually inspect the 1-page PNG visual summary card before marking the run complete.

## F10 Test hooks
- T1 (Pain-door Japanese Note article): B2B marketer struggling with flat SEO inflow, completed framework run and verified facts supplied -> locks `結論先行型`, 4 concrete Japanese H2 sections with evidence slots, single B2B running example, hands to `japanese-note-channel` for final title lock before `note-long-form-article-ja`.
- T2 (Missing facts): writer provides only a topic idea with zero verified facts -> Field 1 marks fact ledger "not supplied", Field 5 issues `HOLD`, zero outline invented.

## F11 No leakage
Internal tags (`[SUPPLIED]`, `[AID]`), skill IDs (`SK-W11-JA`), and check codes (AO1 to AO7, D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every change is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized.

## Procedure
1. Complete the Field 1 Japanese Intake Lock (reader, takeaway, upstream SEO/framework locks, fact ledger, unknowns). Hold if takeaway or facts are missing.
2. Choose the native Japanese governing order and build the Field 2 Claim Inventory, assigning exact evidence slots and `keep` / `demote` / `cut` statuses.
3. Build the Field 3 H2/H3 section outline with opening hook slot, single locked running example, character target, center-of-gravity section, evidence placed directly under each claim, and plain close slot.
4. Assemble the Field 4 title-first handoff contract for `japanese-note-channel` so the final title is locked before `note-long-form-article-ja` runs.
5. Issue the Field 5 readiness verdict, run F4 self-check, render and visually verify the terminal PNG, and deliver in F8 layers, with the writer-facing title, opening, headings, and brief first and the working section below.

## Elements
- Native Japanese governing order lock (`結論先行型` vs. `手順・思考順型`).
- Evidence-slotted claim inventory (`keep` / `demote` / `cut`).
- H2/H3 mobile-scannable Japanese outline + single running example + title-first handoff to `japanese-note-channel`.

## Changelog
- v1.0.3 (2026-12-28): Round 2 UX 90%-bar patch: added 1-Turn Direct Outline Mode (zero blocking intake turn when insight, reader, and channel are already in the prompt), added compact 2-line editorial/boss sign-off boundary (`確認ポイント`) in the writer-facing view, and moved the full 3-layer working section to on-demand expansion (`詳細記録を表示`) so default delivered output stays within 500 to 620 non-space Japanese characters.
- v1.0.2 (2026-12-28): Output Quality UX conciseness patch (benchmark fix F6): default writer-facing output delivers only the title, opening, headings, and brief; internal outline labels, structural tags, the intake lock, the claim status table, and metadata move to a separate working section below.
- v1.0.1 (2026-12-28): Patched V3 verification findings (`C6-V3-004`, `C6-V3-006`): added explicit two-tier Japanese title-length gate (SEO 28 to 32 full-width chars / Note display <=45 chars) and Mode 1/Mode 2 handoff clarity in Field 4; replaced internal `SK-W11-JA` in F3 credit line with `article-outline-ja`.
- v1.0.0 (2026-12-28): Initial canonical release (`SK-W11-JA`), built to replace wrong-language `article-outline-je` in Chain 6 and enforce the title-first handoff into `japanese-note-channel` before `note-long-form-article-ja`.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `article-outline-ja` is **NOT complete** until a clean filled visual-summary card of the skill output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Template status:** No pre-built slide template exists for `article-outline-ja` (native Japanese article outline and title-first handoff summary card). Render a structured 1-page visual-summary card (`PNG`) containing the headline verdict or decision, the key structured output fields, and any open unknowns or next checks.

**Visual rendering and verification rules:**
1. Follow AID visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[AID]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
