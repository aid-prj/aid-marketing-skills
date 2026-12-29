---
name: seo-writing-ja
legacy_id: seo-writing-ja
version: "1.0.4"
description: "Plan and shape native Japanese SEO articles around verified Japanese search demand, search intent, SERP structure, primary E-E-A-T evidence, and internal linking, with clean handoffs to geo-writing-for-ai-answers and stop-ai-slop-jp BEFORE line-editing-ja and fact-checking-ja."
---

# SEO Writing, Search Intent and On-Page (Native Japanese)

## F1 Header block
Skill ID: seo-writing-ja | Skill: SEO Writing, Search Intent and On-Page (Native Japanese) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28) | Scope: native Japanese SEO planning, query/SERP architecture, and on-page shaping for Note, corporate blogs, and Japanese owned media in Chain 6 (Owned Content, SEO/GEO and Organic Distribution Engine).
Scope statement: this skill produces only the five-field native Japanese SEO output specified at F3 (search demand and Japanese SERP evidence record, search intent and article promise, door routing and Japanese heading/query architecture, on-page and internal linking plan with GEO compatibility, and native Japanese SEO shaping check with verified editing handoff). It replaces `seo-writing-je` (which shapes English articles by Japanese writers) for native Japanese SEO article bodies. It does not invent search volumes, promise rankings, or perform final line editing or fact-checking. Its downstream handoff locks the verified C6 sequence: `geo-writing-for-ai-answers` -> `stop-ai-slop-jp` BEFORE `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] the library native Japanese SEO writing and search-intent method built to close the Chain 6 missing-skill gap flagged by the 2026-12-28 C2 to C6 meta-audit, grounded in Google Search Central's helpful-content / E-E-A-T principles [A] and the library's held-demand-record discipline [Local].
- Evidence labels: [A] Google Search Central people-first content and E-E-A-T guidance; [SUPPLIED] held Japanese search-demand records (e.g., any held keyword-demand export, search-console export, or corporate keyword pass with exact date), observed Japanese SERP snapshots, and verified article facts; [Local] door-routing and C6 handoff rules.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never invented. No monthly search volume, difficulty score, competition metric, or ranking forecast may ever be estimated from memory or fabricated. A volume of `0` is written only when a held record explicitly measured that exact Japanese query at zero.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Intake Pacing & Provisional Search-Intent Mode (会話ペースと有料ツール不要の暫定モード):
- **Turn-Pacing Cap:** Ask at most 3 to 4 plain-Japanese questions per turn.
- **Provisional Search-Intent Mode (暫定検索意図モード):** When the team holds no paid keyword-volume tool, do NOT stall the run. Accept (a) real customer/sales inquiry logs (営業・CSへの実際の質問文) plus (b) live search-bar autocomplete suggestions (検索窓のサジェスト観察メモ) with observation date. Mark monthly search volume `暫定（有料ツール未計測 / not supplied）` without inventing any number, and default Field 3 door routing safely to `pain door (痛み入口)` so drafting proceeds cleanly.

Field 1. Search Demand and Japanese SERP Evidence Record:
- **Primary Japanese query (狙う検索クエリ):** exact Japanese query string, market (`JP`), and held monthly search volume copied verbatim from a named, dated record (e.g., any held keyword-demand export, search-console export, or corporate keyword pass) - or `not supplied` if unmeasured.
- **Secondary / co-occurring Japanese queries:** exact related Japanese queries from the same held record (or `not supplied`), noting any kanji/hiragana/katakana notation variants that Japanese searchers actually use (e.g., `マーケティング戦略` vs. `マーケ戦略`).
- **Observed Japanese SERP structure (検索結果の現状):** what currently ranks in top organic results (e.g., comparison lists, glossaries, official docs, Note essays, SaaS blogs), what angle is over-supplied (red ocean), and what primary-evidence gap exists - tagged with observation date or marked `not supplied`.
- **Current AI-answer presence (AI回答の現状):** whether Google AI Overviews or major LLM answers currently cite the brand or competitors for this query, tagged with date or marked `not supplied`.

Field 2. Search Intent and Article Promise:
- **Intent classification:** classify the Japanese searcher's primary intent as exactly one of `情報収集 (Informational)`, `手順・解決 (How-To / Troubleshooting)`, `比較検討 (Comparison / Evaluation)`, or `意思決定・導入 (Decision / Transactional)`, tied explicitly to the wording of the Japanese query.
- **Hidden reader friction:** the concrete weekday work situation behind the query (linked to Field 1 CEPs from `content-type-optimizer` if supplied).
- **One-sentence article promise:** the exact answer this piece delivers to satisfy that search intent, bounded strictly by verified facts and never promising outcomes the body cannot prove.

Field 3. Door Routing and Native Japanese Query/Heading Architecture:
- **Door routing decision:** exactly one of:
  - `pain door (痛み入口)`: the query expresses a concrete Japanese work pain with a matching framework/workflow; lead with the pain term, name the framework once in the body, and link to the hub.
  - `framework-name door (フレームワーク名入口)`: allowed ONLY when Field 1 held demand shows real Japanese search volume for the framework name itself (in Provisional Search-Intent Mode with no held volume ledger, default safely to `pain door (痛み入口)`).
  - `framework behind pain door (痛み入口の奥に配置)`: framework name volume is zero/near-zero; assign the verified pain query to the title and H2s, and do not force the framework name as a search device.
  - `GAP`: no verified capability or matching framework supports the query; record the gap and do not shape an article.
- **Japanese Title & First-Screen SEO Spec (handed to `article-outline-ja` and `japanese-note-channel`):**
  - Two-tier Japanese title-length gate (both tiers carried explicitly into `article-outline-ja`, `japanese-note-channel`, and `note-long-form-article-ja`): (a) SEO search title tier: front-load the primary query and reader benefit within the first 28 to 32 full-width characters so mobile SERP truncation preserves both; (b) Note display headline tier: cap total title length at <=45 Japanese characters for Note and desktop cards.
  - First-screen intent payoff rule: the opening 120 characters must answer or directly address the searcher's query without slow narrative warm-up.
- **H2/H3 Search-Intent Coverage & E-E-A-T Primary-Evidence Slots:** map each required searcher sub-question to a concrete Japanese H2/H3 slot and assign the primary E-E-A-T evidence that proves it (first-hand operating data, real workflow output, primary source citation, or named limitation - never generic rewrites of top-10 SERP summaries).

Field 4. On-Page, Internal Linking, and GEO Compatibility Plan:
- **Internal linking architecture:** exact hub-and-spoke links (which hub article this piece links UP to, which companion pain-door or proof articles it links ACROSS to, and descriptive Japanese anchor text - never bare "こちら" links).
- **On-page hygiene (Japanese Note / blog):** clean URL slug (short ASCII or verified convention), meta description / lead snippet (90 to 120 Japanese characters carrying the exact promise and qualifier), scannable short Japanese paragraphs (2 to 4 lines on mobile), structured summary tables or bullet lists where comparison/steps help readers, and zero keyword stuffing.
- **GEO compatibility bridge (`geo-writing-for-ai-answers`):** identify 2 to 3 self-contained, factual Japanese answer blocks (definition, comparison criterion, or step rule with primary source) that `geo-writing-for-ai-answers` will harden for AI-answer citation without conflicting with human readability.

Field 5. Native Japanese SEO Shaping Verdict and Verified Editing Handoff:
- **Mode:** `PRE-OUTLINE SPEC` (feeds `article-outline-ja` -> `japanese-note-channel` -> `note-long-form-article-ja`) or `POST-DRAFT SEO CHECK` (checks a drafted Japanese body against Fields 1 to 4 without adding ungrounded claims or robotic keyword repetition).
- **SEO readiness verdict:** `READY FOR NEXT STAGE` or `REVISION REQUIRED` (naming exact intent mismatch, missing primary evidence, title truncation risk, or keyword stuffing to fix).
- **Mandatory downstream C6 editing order (locked to prevent line-edit undo):**
  1. `geo-writing-for-ai-answers` (AI-answer citation readiness)
  2. **`stop-ai-slop-jp`** (AI-tell and unnatural phrasing removal - MUST run BEFORE line editing because it rewrites sentences)
  3. **`line-editing-ja`** (final Japanese prose polish, outputting `READY FOR FACT-CHECK`)
  4. **`fact-checking-ja`** (claim-by-claim source verification)
  5. **`publishing-qa`** (release decision)

Credit line, written exactly as the last line of the framework output:
出典：seo-writing-ja「日本語SEOライティング・検索意図設計（ネイティブ日本語版）」はライブラリの独自メソッドです。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- SJ1. Is every search volume copied verbatim from a named, dated held record (or written `not supplied`), with zero estimated volumes, difficulty scores, or ranking promises?
- SJ2. Is Field 2 search intent tied directly to the exact Japanese query wording, with a promise bounded strictly by verified facts?
- SJ3. Does Field 3 issue one valid door-routing decision (`pain door`, `framework-name door`, `framework behind pain door`, or `GAP`), respect Japanese mobile title truncation (first 28 to 32 full-width characters), and pair every H2/H3 slot with primary E-E-A-T evidence?
- SJ4. Does Field 4 specify concrete hub/spoke internal links with descriptive Japanese anchor text, mobile scannability, zero keyword stuffing, and quotable answer blocks for `geo-writing-for-ai-answers`?
- SJ5. Does Field 5 enforce the exact downstream C6 editing order (`geo-writing-for-ai-answers` -> `stop-ai-slop-jp` BEFORE `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`)?
- SJ6. Did this skill stay strictly inside native Japanese SEO planning/shaping without routing through English-translation skills (`seo-writing-je`, `english-from-japanese-thinking`) or inventing claims?
- SJ7. Dual-mode output (Markdown default + optional PNG): has the complete, copy-pasteable Japanese Markdown summary card been delivered, and, when an optional PNG is rendered, has it been visually inspected?

## F5 Exclusions
Inventing or estimating search volumes, keyword difficulty, or guaranteed search rankings; stuffing Japanese keywords unnaturally into headings or prose; copying or paraphrasing top-10 SERP articles without primary E-E-A-T evidence; routing native Japanese bodies through `seo-writing-je` or `english-from-japanese-thinking`; placing `stop-ai-slop-jp` AFTER `line-editing-ja`; promising what the verified fact ledger does not support; publishing or scheduling content.

## F6 No additions rule
Deliver only the five F3 fields in the F8 reader layers. Do not perform final line editing (`line-editing-ja`), fact-checking (`fact-checking-ja`), or social distribution (`japanese-x-channel`) inside this skill.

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
- T1 (Pre-outline native Japanese B2B query with held keyword-demand ledger): query supplied with dated held keyword-demand volume and observed SERP showing generic glossaries -> selects `pain door`, designs 28-char Japanese mobile title spec, maps H2s to primary workflow proof, hands to `article-outline-ja` -> `japanese-note-channel` -> `note-long-form-article-ja`.
- T2 (Post-draft SEO check): drafted Japanese Note article checked against intent and internal links -> issues `READY FOR NEXT STAGE` and locks downstream sequence `geo-writing-for-ai-answers` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`.
- T3 (Unmeasured query): writer supplies a Japanese term absent from the held ledger -> Field 1 writes `not supplied`, zero volume guessed.

## F11 No leakage
Internal tags (`[A]`, `[SUPPLIED]`, `[Local]`), skill IDs (`seo-writing-ja`), and check codes (SJ1 to SJ7, D1 to D6) never appear in ①, ③, or on any delivered PNG sheet.

## F12 Custody
Every change is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized.

## Procedure
1. Record the exact Japanese query, held demand record (with date, or `not supplied`), observed SERP pattern, and current AI-answer presence (Field 1).
2. Classify search intent from query wording and lock the fact-bounded one-sentence article promise (Field 2).
3. Decide the door route (`pain door`, `framework-name door`, `framework behind pain door`, or `GAP`), Japanese title/first-screen spec, and H2/H3 E-E-A-T evidence slots (Field 3).
4. Define hub/spoke internal links, Japanese on-page hygiene, and quotable answer blocks for `geo-writing-for-ai-answers` (Field 4).
5. Issue the pre-outline or post-draft verdict and lock the downstream editing handoff (`geo-writing-for-ai-answers` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`) (Field 5), run F4 self-check, verify Markdown summary card (plus optional PNG if available), and deliver in F8 layers.

## Elements
- Held Japanese demand & SERP evidence record (zero invented volumes).
- Four-type search intent classification + four-type door routing.
- Native Japanese title truncation (28 to 32 full-width chars), E-E-A-T primary-evidence slots, internal linking, GEO bridge, and locked `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` handoff.

## Changelog
- v1.0.2 (2026-12-28): Patched V3 verification findings (`C6-V3-004`, `C6-V3-006`): harmonized the two-tier Japanese title-length gate (SEO 28 to 32 full-width chars front-load + Note display headline <=45 chars); replaced internal `seo-writing-ja` in F3 credit line with `seo-writing-ja`.
- v1.0.0 (2026-12-28): Initial canonical release (`seo-writing-ja`), built to provide native Japanese SEO body planning and shaping in Chain 6 and lock the verified `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` editing order.

## Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）

**DUAL-MODE OUTPUT (Markdown default; PNG optional / デュアルモード出力：Markdown標準・PNG任意):**
**Dual-mode delivery rule (デュアルモード出力ルール):** Deliver the complete, copy-pasteable structured Japanese Markdown summary table/card as the primary deliverable (always complete and valid in text-only runtimes; never mark a run `BLOCKED` or `INCOMPLETE` solely because image rendering is unavailable). When image rendering is available and requested, optionally also render a clean 1-page visual-summary `PNG` matching the Markdown output.

**Template status:** No pre-built slide template exists for `seo-writing-ja` (native Japanese SEO search-intent and on-page summary card). Optionally, when image rendering is available, render a structured 1-page visual-summary card (`PNG`) containing the headline verdict or decision, the key structured output fields, and any open unknowns or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional PNG is rendered, visually inspect it before finalizing.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
