---
name: purpose-statement-validity-check
legacy_id: purpose-statement-validity-check
version: "1.1.1"
description: "6-criteria acceptance gate (合格 / 要修正 / 保留) that stress-tests draft brand purpose and vision statements for distinctiveness, credibility, decision utility, employee translatability, observable stakeholder value, and plain language. Outputs actionable rewrites in Japanese Markdown. Use when checking a draft purpose or vision statement."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Purpose Statement Validity Check (パーパス・理念文の妥当性検証ゲート)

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

## F1 Header block
- **Skill**: Purpose Statement Validity Check (パーパス・理念文の妥当性検証ゲート)
- **Canonical slug**: `purpose-statement-validity-check`
- **Version**: `1.1.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 2b)
- **Target user**: Japanese in-house corporate marketers, brand managers, corporate planning leads, and executives reviewing draft purpose statements.
- **Core deliverable**: Prevent vague, interchangeable corporate slogans from advancing into workshops or company-wide rollouts by applying a rigorous 6-axis validity gate.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: This skill diagnoses statement quality and drafts concrete revisions, but final endorsement of the company's purpose belongs to executive leadership and internal stakeholders.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Purpose Statement Validity Check (パーパス・理念文の妥当性検証ゲート)** (`purpose-statement-validity-check`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **審査対象のパーパス・ビジョン案（複数案または改訂案）**: `brand-purpose-and-vision-design` の出力または社内起案の原文（作成日・起案者明記）。
2. **主要競合3社の公開パーパス・理念**: 競合入替テスト（Competitor Swap Test）に使用する同業他社の一次公開文言（取得日明記）。
3. **自社の現実の制約・KPI構造**: 現場の主要KPIや投資制約など、理念と矛盾しうる実態記録（直近6か月以内）。
4. **承認基準と差し戻し先**: 経営・ブランド責任者が求める合格水準と、修正担当の起案者。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (競合3社の公式サイト理念の一次確認、現場管理職2名による「自分の言葉で説明できるか」3分テスト). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **初回の下書き**　入口で困りごとを確認したら、短い回答でも資料を調べ、その場で下書きを進めます。確認済みの相談、続き、緊急時は聞き直しません。
- **Intake research**: use available evidence without further intake questions. Never dump a 10+ field intake form at once.
- **Missing evidence**: For a gap, use the existing skip cue `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Intake research**: Resolve the following from the records without another interview.
  1. 検証対象のパーパス・ビジョン案を、案数を絞らず原文のまま確認する。
  2. 主な競合企業（業種名のみでも可）と、自社の譲れない強みを確認する。（わからない・未調査（仮置きで進む）でも可）
  3. このパーパスを現場でどんな判断に使うかを確認する。（例：安売りより品質優先、顧客の長期成果優先）
  4. 現在の検討フェーズ（たたき台／役員会前／全社発表直前）を確認する。
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（競合入替テストと稟議耐性）**: 社名を競合名に置き換えても成立する文言は機械的に `要修正` と判定し、判定トークン（`合格` / `要修正` / `保留`）と「書き換え前 vs 書き換え後」の具体修正例を必ず1セット提示する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **総合判定サマリー**:
   - 明確な日本語判定ラベル：**`合格`**（そのまま次工程へ）／**`要修正`**（弱点を直せば通過）／**`保留`**（前提の資源・戦略から再設計が必要）。
   - 判定根拠を3行以内で要約。
2. **6軸妥当性スコアカード**:
   - 表形式（検証軸／判定：合格・要改善・不合格／現状の診断メモ／具体リスク）
   - 6軸：
     1. **固有性（競合入替テスト）**: 主語を競合社名に置き換えても成立しないか。
     2. **現実根拠（実力との整合）**: 現在の事業資産・顧客実績・歴史から嘘なく語れるか。
     3. **意思決定効力（捨てる基準）**: 現場が「何をやり、何をやらないか」を判断できるか。
     4. **現場接続性（自分事化）**: 営業・開発・バックオフィスが自分の日次業務に紐づけて語れるか。
     5. **顧客・社会価値の明示**: 自社都合の美辞麗句ではなく、相手にもたらす変化が見えるか。
     6. **言葉の平易さ（美辞麗句排除）**: 抽象カタカナや空疎なスローガンに逃げていないか。
3. **優先して直す弱点と具体リライト案**: 不合格・要改善となった軸ごとに「残すべき核」「削るべき表現」「改善リライト案（根拠のある別案も必要に応じて併記）」を提示。
4. **経営合意・現場検証の次ステップ**: 役員レビューで確認すべき3問、または現場テストの方法。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 合格時は `stakeholder-workshop-design-kit` または `employee-narrative-interview-and-credo` へ、要修正／保留時は `brand-purpose-and-vision-design` へ差し戻す契約を出力。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `brand-purpose-and-vision-design`, `brand-ideals`, `corporate-marketing-intake`
- **Outbound to**: `stakeholder-workshop-design-kit`, `employee-narrative-interview-and-credo`, `brand-purpose-and-vision-design`, `boss-agreement-kit`, `corporate-slide-deck-architecture-and-design`
- **Revision loop stop rule**: Limit revision loops with `brand-purpose-and-vision-design` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（`合格` の場合は `stakeholder-workshop-design-kit`（Stage 3）または `employee-narrative-interview-and-credo`（Stage 4）へ渡す。`要修正` の場合は `brand-purpose-and-vision-design` へ差し戻す。）、(5) **差し戻しループ上限**（`brand-purpose-and-vision-design` との差し戻しは最大2回まで。2回後も未達なら人間オーナーが採否または前提見直しを決定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: purpose-statement-validity-check
- version: 1.1.0
- mode: markdown_default
- human_gate_required: true
</details>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Did intake proceed without extra questions with an explicit `わからない・未調査（仮置きで進む）` skip cue?
2. Are all unverified inputs tagged `【仮値・本人感覚】` and tracked in the 仮置き前提台帳 with zero fabricated metrics or quotes?
3. Are all headings and verdict labels written in plain Japanese suitable for a corporate marketer and executive stakeholder?
4. Is the human-led boundary clearly stated where live facilitation, interviews, HR policy, or executive sign-off is required?
5. Is the deliverable 100% vendor-neutral, model-agnostic, agency-neutral, and free of em dashes or internal code IDs?
6. Does the output work completely as copy-pasteable Japanese Markdown without requiring PNG or external rendering?

## F5 Exclusions
- Does not perform trademark or legal clearance searches.
- Does not approve final corporate philosophy on behalf of leadership.
- Does not evaluate external advertising creative (route visual/social QA to generated-asset-acceptance-check).

## F6 No additions rule
- Do not add unrequested external vendor recommendations, named software stacks, agency pitches, or decorative filler sections.
- Do not invent extra frameworks or rename canonical handoff slugs.

## F7 Deviation classes
- **重大逸脱 (Major)**: Fabricating employee quotes/survey data; issuing a hard stop when inputs are incomplete instead of using Provisional Estimate Mode; naming specific AI models, vendors, or agencies; omitting the human-led boundary for live interpersonal work.
- **軽微逸脱 (Minor)**: Requiring another intake answer during drafting; leaving untranslated English jargon in main headings; omitting the Assumption Ledger verification owner.

## F8 Reader layers
- **Layer 1（役員・部門長向け1画面稟議要約・60秒スキャン／600〜750字目安）**: 結論、案A vs 案Bまたは「やらないこと・工数トレードオフ」、Yes/No判断依頼文、事前根回しメモ2行、想定反論と切り返し、来週月曜の初手（担当・期限）。見出しは自然な日本語のみ。
- **Layer 2（マーケター・推進責任者向け実務ワークシート）**: 社内資料・社内チャット・稟議書へそのまま貼れるMarkdown表とテンプレート本体。
- **Layer 3（オンデマンド詳細記録＆運用メタデータ）**: 既定では要点のみ表示し、`「詳細記録を表示」` で全量の仮置き前提台帳・監査詳細を展開する。折りたたみ運用メタデータは最末尾に配置。
## F9 Internal self-check gate
- Before finalizing output, verify internally: (a) every recommendation ties directly to a stated business or brand objective, (b) every provisional item has a concrete verification path, (c) copy-paste Markdown formatting renders cleanly with zero broken tables, and (d) zero leakage of internal instructions.

## F10 Test hooks
1. Swap-test catch: A generic draft like '革新的な価値で社会を豊かにする' must receive 要修正 or 保留 with explicit Competitor Swap Test failure.
2. Plain-Japanese verdict check: Main body uses 合格 / 要修正 / 保留; English PASS/FIX/HOLD appears only in the optional metadata footer.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/purpose-statement-validity-check/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Receive the draft purpose/vision statements in scope and minimal competitive/decision context from the records (retain the skip cue for gaps, without extra questions).
2. Run the Competitor Swap Test and the other 5 validity axes systematically.
   If the organisation has no direct rivals, or fewer than three, swap in the names its people and the public would turn to or compare it with instead, and say which were used. Read the job functions in axis 4 as the ones this organisation really has.
3. Assign plain-Japanese verdict (合格 / 要修正 / 保留) using explicit thresholds: any '不合格' on Distinctiveness or Credibility blocks 合格.
4. Draft concrete keep/remove rewrite options tied directly to the weakest criteria.
5. Output Assumption Ledger and routing handoff (proceed vs. revise), keeping English tokens (PASS/FIX/HOLD) strictly in the optional metadata footer.

## Elements
- 総合判定サマリー（合格／要修正／保留）
- 6軸妥当性スコアカード（競合入替テスト含む）
- 優先して直す弱点と具体リライト案
- 経営合意・現場検証チェック項目
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
