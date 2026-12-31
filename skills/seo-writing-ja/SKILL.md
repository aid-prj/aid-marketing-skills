---
name: seo-writing-ja
legacy_id: seo-writing-ja
version: "1.0.5"
description: "Plan and shape native Japanese SEO articles around verified Japanese search demand, search intent, SERP structure, primary E-E-A-T evidence, and internal linking, with clean handoffs to geo-writing-for-ai-answers and ja-en-anti-slop BEFORE line-editing-ja and fact-checking-ja."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# SEO Writing, Search Intent and On-Page (Native Japanese)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Intake Pacing & Provisional Search-Intent Mode (会話ペースと有料ツール不要の暫定モード):
- **Intake research:** use available evidence without further intake questions.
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
  2. **`ja-en-anti-slop`** (AI-tell and unnatural phrasing removal - MUST run BEFORE line editing because it rewrites sentences)
  3. **`line-editing-ja`** (final Japanese prose polish, outputting `READY FOR FACT-CHECK`)
  4. **`fact-checking-ja`** (claim-by-claim source verification)
  5. **`publishing-qa`** (release decision)

Credit line, written exactly as the last line of the framework output:
出典：seo-writing-ja「日本語SEOライティング・検索意図設計（ネイティブ日本語版）」はライブラリの独自メソッドです。
END OUTPUT SPEC
入口の決め方（どの商品・サービスにも使う読み方）：
- 「フレームワーク名」は、この事業が持つ名前（ブランド名、商品名、手法名など）の1つの例として読む。名前の入口は、その名前が実際に検索されている記録がある場合だけ使う。
- 「痛み」は、検索する人がその言葉で得たいこと、避けたいこと、比べたいこと、買いたいこと、使いたいこと、楽しみたいことの1つの例として読む。検索の言葉と今の検索結果から、どれに当たるかを決め、それに正直に答えられる内容へつなぐ。暫定モードでも同じ手順で決める。
- `GAP` は、この事業のどの商品、サービス、情報でも答えられないときだけ使う。
- 検索意図の4分類に入らない検索（すでに知っている名前やページを探すものなど）は、無理に当てはめず、その意図を言葉で書く。
- Field 2 の「仕事の場面」は、検索する人が実際にその言葉を打つ場面として読む。仕事とは限らない。

## Procedure
1. Record the exact Japanese query, held demand record (with date, or `not supplied`), observed SERP pattern, and current AI-answer presence (Field 1).
2. Classify search intent from query wording and lock the fact-bounded one-sentence article promise (Field 2).
3. Decide the door route (`pain door`, `framework-name door`, `framework behind pain door`, or `GAP`), Japanese title/first-screen spec, and H2/H3 E-E-A-T evidence slots (Field 3).
4. Define hub/spoke internal links, Japanese on-page hygiene, and quotable answer blocks for `geo-writing-for-ai-answers` (Field 4).
5. Issue the pre-outline or post-draft verdict and lock the downstream editing handoff (`geo-writing-for-ai-answers` -> `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`) (Field 5), run F4 self-check, verify Markdown summary card (plus optional PNG if available), and deliver in F8 layers.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Visual summary card (Dual-Mode: Markdown Default + Optional PNG) / 最終出力：ビジュアル要約カード（デュアルモード：Markdown標準＋任意PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
