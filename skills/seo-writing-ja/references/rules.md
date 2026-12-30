
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: seo-writing-ja | Skill: SEO Writing, Search Intent and On-Page (Native Japanese) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: native Japanese SEO planning, query/SERP architecture, and on-page shaping for Note, corporate blogs, and Japanese owned media in Chain 6 (Owned Content, SEO/GEO and Organic Distribution Engine).
Scope statement: this skill produces only the five-field native Japanese SEO output specified at F3 (search demand and Japanese SERP evidence record, search intent and article promise, door routing and Japanese heading/query architecture, on-page and internal linking plan with GEO compatibility, and native Japanese SEO shaping check with verified editing handoff). It replaces `note-and-x-seo-writing-ja` (which shapes English articles by Japanese writers) for native Japanese SEO article bodies. It does not invent search volumes, promise rankings, or perform final line editing or fact-checking. Its downstream handoff locks the verified C6 sequence: `writing-for-ai-search-citations` -> `stop-ai-slop-jp` BEFORE `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SJ1. Is every search volume copied verbatim from a named, dated held record (or written `not supplied`), with zero estimated volumes, difficulty scores, or ranking promises?
- SJ2. Is Field 2 search intent tied directly to the exact Japanese query wording, with a promise bounded strictly by verified facts?
- SJ3. Does Field 3 issue one valid door-routing decision (`pain door`, `framework-name door`, `framework behind pain door`, or `GAP`), respect Japanese mobile title truncation (first 28 to 32 full-width characters), and pair every H2/H3 slot with primary E-E-A-T evidence?
- SJ4. Does Field 4 specify concrete hub/spoke internal links with descriptive Japanese anchor text, mobile scannability, zero keyword stuffing, and quotable answer blocks for `writing-for-ai-search-citations`?
- SJ5. Does Field 5 enforce the exact downstream C6 editing order (`writing-for-ai-search-citations` -> `stop-ai-slop-jp` BEFORE `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`)?
- SJ6. Did this skill stay strictly inside native Japanese SEO planning/shaping without routing through English-translation skills (`note-and-x-seo-writing-ja`, `english-drafting-from-japanese-notes`) or inventing claims?
- SJ7. Dual-mode output (Markdown default + optional PNG): has the complete, copy-pasteable Japanese Markdown summary card been delivered, and, when an optional PNG is rendered, has it been visually inspected?

## F5 Exclusions
Inventing or estimating search volumes, keyword difficulty, or guaranteed search rankings; stuffing Japanese keywords unnaturally into headings or prose; copying or paraphrasing top-10 SERP articles without primary E-E-A-T evidence; routing native Japanese bodies through `note-and-x-seo-writing-ja` or `english-drafting-from-japanese-notes`; placing `stop-ai-slop-jp` AFTER `line-editing-ja`; promising what the verified fact ledger does not support; publishing or scheduling content.

## F6 No additions rule
Deliver only the five F3 fields in the F8 reader layers. Do not perform final line editing (`line-editing-ja`), fact-checking (`fact-checking-ja`), or social distribution (`note-article-to-x-posts-ja`) inside this skill.

## F7 Deviation classes
- D1 (Fabricated demand): stating a monthly search volume or ranking forecast without a named held record.
- D2 (SERP echo): building an H2 outline solely by copying competing SERP headings with zero primary E-E-A-T differentiation.
- D3 (Keyword stuffing): forcing exact-match Japanese queries into headings in a way that breaks natural Japanese prose.
- D4 (Reversed edit handoff): handing off to `line-editing-ja` before `stop-ai-slop-jp`, allowing later rewrites to undo the line edit.
- D5 (Over-promised door): using a framework-name door when held Japanese demand is zero or unmeasured.
- D6 (Leakage): leaking internal tags, IDs, or check codes into reader layers ① or ③ or onto the delivered PNG.

## F8 Reader layers
1. ① まず3行 (first): plain Japanese summary of the target query and search intent, the door-routing decision, and the primary-evidence edge (at most 2 numbers, only from held records; zero internal IDs or tags).
2. ② Full structured output: Fields 1 to 5 in order, ending with the exact credit line.
3. ③ やさしいまとめ (final bounded explanatory block): 結論 / なぜこの検索設計にしたか / 次にやること（構成→タイトル確定→執筆→AI表現除去→推敲→事実確認の順） / 編集チームへの共有メモ (at most 3 numbers; zero internal IDs or tags; never claims more than ②).

## F9 Internal self-check gate
Verify F3, F4 (SJ1 to SJ7), F5, F6, F8, and D1 to D6 before release. Record gate results in the working record; never expose internal gate checks in reader-facing output.
- Dual-mode output (Markdown default + optional PNG): deliver the copy-pasteable Japanese Markdown summary card (and optionally render a 1-page PNG when image rendering is available).

## F10 Test hooks
- T1 (Pre-outline native Japanese B2B query with held keyword-demand ledger): query supplied with dated held keyword-demand volume and observed SERP showing generic glossaries -> selects `pain door`, designs 28-char Japanese mobile title spec, maps H2s to primary workflow proof, hands to `article-outline-ja` -> `note-article-planning-and-preflight-ja` -> `note-long-form-article-ja`.
- T2 (Post-draft SEO check): drafted Japanese Note article checked against intent and internal links -> issues `READY FOR NEXT STAGE` and locks downstream sequence `writing-for-ai-search-citations` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`.
- T3 (Unmeasured query): writer supplies a Japanese term absent from the held ledger -> Field 1 writes `not supplied`, zero volume guessed.

## F11 No leakage
Internal tags (`[A]`, `[SUPPLIED]`, `[Local]`), skill IDs (`seo-writing-ja`), and check codes (SJ1 to SJ7, D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every change is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized.

## Elements
- Held Japanese demand & SERP evidence record (zero invented volumes).
- Four-type search intent classification + four-type door routing.
- Native Japanese title truncation (28 to 32 full-width chars), E-E-A-T primary-evidence slots, internal linking, GEO bridge, and locked `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` handoff.

## Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Template status:** No pre-built slide template exists for `seo-writing-ja` (native Japanese SEO search-intent and on-page summary card). Optionally, when image rendering is available, render a structured 1-page visual-summary card (`PNG`) containing the headline verdict or decision, the key structured output fields, and any open unknowns or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
