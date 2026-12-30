
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: SK-W11-JA | Skill: Article Structure and Outlining (Native Japanese) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28, Round 2 UX 90%-bar patch on v1.0.2: 1-Turn Direct Outline Mode, 2-line editorial sign-off boundary, and on-demand working section) | Scope: native Japanese article outlining for Note, corporate blogs, and long-form Japanese owned media in Chain 6 (Owned Content, SEO/GEO and Organic Distribution Engine).
Scope statement: this skill produces only the five-field native Japanese outlining output specified at F3 (Japanese intake lock, claim inventory and evidence slots in Japanese reader order, H2/H3 section outline with running example and plain close slot, title-first handoff contract for `note-article-planning-and-preflight-ja`, and outline readiness verdict). It replaces the wrong-language `article-outline-ja-to-en` (which orders claims for English readers and drafts through `english-drafting-from-japanese-notes`) for native Japanese articles. It does NOT write the full article body (that belongs to `note-long-form-article-ja` AFTER `note-article-planning-and-preflight-ja` locks the final title). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AO1. Was Field 1 completed in full before outlining, holding cleanly if core takeaway or verified facts were missing?
- AO2. Does Field 2 lock one native Japanese governing order (`結論先行型` or `手順・思考順型`) and ensure zero `keep` claims lack an exact Field 1 evidence slot?
- AO3. Does Field 3 place every piece of evidence in the exact H2/H3 section where its claim is made, lock one running example, set a character-length target and center-of-gravity section, and include the plain close slot?
- AO4. Are all H2/H3 working headings written in natural, concrete Japanese (never translated English essay structure and never routed through `english-drafting-from-japanese-notes`)?
- AO5. Does Field 4 package the exact title-first handoff to `note-article-planning-and-preflight-ja` BEFORE `note-long-form-article-ja`, including the claim ceiling and connecting term?
- AO6. Did this skill stop cleanly at the outline without drafting the full article body?
- AO7. Terminal PNG gate: has the 1-page visual summary card been rendered as a PNG, verified to exist, and visually inspected?

## F5 Exclusions
Ordering claims for an English reader or routing through `english-drafting-from-japanese-notes`; keeping any claim without a verified Field 1 evidence slot; writing the full Note/blog article body inside this skill; handing off directly to `note-long-form-article-ja` without locking the final title via `note-article-planning-and-preflight-ja` first; introducing two competing running examples; inventing facts, quotes, or numbers; vague abstract H2 headings that hide the section's point.

## F6 No additions rule
Deliver only the five F3 fields in the F8 reader layers. Do not draft the full Japanese article body or X promotion threads here.

## F7 Deviation classes
- D1 (English-order drift): importing English essay order or `article-outline-ja-to-en` translation steps into a native Japanese outline.
- D2 (Floating claim): marking a claim `keep` with no named Field 1 fact or framework source.
- D3 (Title-order reversal): routing straight to `note-long-form-article-ja` without passing through `note-article-planning-and-preflight-ja` for final title lock.
- D4 (Premature drafting): writing full article paragraphs instead of a tight outline.
- D5 (Split example): switching running examples mid-outline.
- D6 (Leakage): leaking internal tags, IDs, or check codes into reader layers ① or ③ or onto the delivered PNG.

## F8 Reader layers
**1-Turn Direct Outline Mode (Round 2 UX 90%-bar rule)**: when the initial prompt already supplies the core insight, target reader, and channel (such as Note), deliver the complete writer-facing outline and brief directly on Turn 1 without forcing a blocking intake turn. Mark any missing evidence or brand guardrails cleanly with `[要確認: ...]`, and place at most 2 optional tuning questions at the very bottom only if needed.
**Default writer-facing output (target 500 to 620 non-space Japanese characters)** comes first and delivers only five concise items, in this order:
1. **タイトル案** (respecting the two-tier title gate: SEO <= 32 full-width chars / Note display <= 45 chars).
2. **書き出し案** (within 120 Japanese characters, hook-first).
3. **見出し構成** (paired cleanly with `editorial-story-structure-ja` Arc A or Arc B beats when narrative mode applies, zero internal arc labels exposed).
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
- T1 (Pain-door Japanese Note article): B2B marketer struggling with flat SEO inflow, completed framework run and verified facts supplied -> locks `結論先行型`, 4 concrete Japanese H2 sections with evidence slots, single B2B running example, hands to `note-article-planning-and-preflight-ja` for final title lock before `note-long-form-article-ja`.
- T2 (Missing facts): writer provides only a topic idea with zero verified facts -> Field 1 marks fact ledger "not supplied", Field 5 issues `HOLD`, zero outline invented.

## F11 No leakage
Internal tags (`[SUPPLIED]`, `[Local]`), skill IDs (`SK-W11-JA`), and check codes (AO1 to AO7, D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every change is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized.

## Elements
- Native Japanese governing order lock (`結論先行型` vs. `手順・思考順型`).
- Evidence-slotted claim inventory (`keep` / `demote` / `cut`).
- H2/H3 mobile-scannable Japanese outline + single running example + title-first handoff to `note-article-planning-and-preflight-ja`.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `article-outline-ja` is **NOT complete** until a clean filled visual-summary card of the skill output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Template status:** No pre-built slide template exists for `article-outline-ja` (native Japanese article outline and title-first handoff summary card). Render a structured 1-page visual-summary card (`PNG`) containing the headline verdict or decision, the key structured output fields, and any open unknowns or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
