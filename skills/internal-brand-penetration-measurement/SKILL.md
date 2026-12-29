---
name: internal-brand-penetration-measurement
legacy_id: internal-brand-penetration-measurement
version: "1.1.1"
description: "Designs an internal brand penetration measurement system built on the Empathy x Action 2x2 State Grid, including a 5-to-10-minute anonymous employee pulse survey, segment readout template, quarterly action rules, and outer-brand alignment handoff. Use when measuring how far the brand has spread among employees."
---

# Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
- **Skill**: Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)
- **Canonical slug**: `internal-brand-penetration-measurement`
- **Version**: `1.1.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 6)
- **Target user**: Japanese in-house corporate marketers, brand managers, corporate planning leads, and HR analytics partners.
- **Core deliverable**: Measure whether internal brand alignment is actually shifting employee empathy and daily behavior, and connect results to quarterly management decisions and external brand consistency.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Survey administration, anonymity governance, sensitive department feedback sessions, and executive follow-up commitments must be managed by people inside the organization; this skill provides the KPI design, questionnaire, and readout/decision templates.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)** (`internal-brand-penetration-measurement`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **浸透プログラムの目標行動と施策一覧**: `purpose-penetration-program-design` のフェーズ目標と重点行動（最新版）。
2. **既存の社内調査・ESアンケート運用仕様**: 実施頻度・回答率・既存設問数・相乗り可能枠（直近12か月以内）。
3. **組織規模と部署別人数（匿名性ガード用）**: 回答集計単位ごとの人数一覧（`n>=5` の秘匿基準確認用）。
4. **レビュー会議体と意思決定ルール**: 測定結果を見て施策継続・修正・中止を判断する経営／推進会議の周期。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (人事・総務への既存ES設問3問相乗り可否確認、部署別人数による `n>=5` 集計単位の確定). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 今回の測定で確認したい最重要テーマ（例：パーパスの理解、共感、業務での実践、部門間ギャップ）は何ですか？
  2. 対象社員数と、実施可能な頻度（例：半期ごとの本調査＋四半期の簡易パルス）を教えてください。（わからない・未調査（仮置きで進む）でも可）
  3. すでに既存の従業員サーベイ（ES調査等）がある場合、そこに3〜5問相乗りする形と単独実施のどちらが現実的ですか？
  4. 測定結果を誰に報告し、アウターブランディング（C2/C5）や施策見直し（C11）とどう連携させたいですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（匿名性n>=5ガードと既存ES3問相乗り）**: 新規の大規模アンケートによる回答疲れを避けるため「既存ESへの3問相乗り軽量版」を既定オプションに含め、回答者特定を防ぐ `n>=5` セル秘匿ルールと、結果悪化時の撤退・修正トリガーを必ず明記する。
- **人数や調査の仕組みが合わない組織の場合**: 集計単位が秘匿の基準に届かないときは、単位をまとめて出す。それでも届かないときや既存の社内調査がないときは、共感と行動の2軸はそのままにして、日々の行動の観察記録や、信頼できる人による聞き取りで測る。設問数と頻度は、答える人の負担と判断の時期から決める。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **浸透KPI設計＆「共感×行動」4象限診断グリッド**:
   - 2軸（共感度：高い／低い × 行動実践度：高い／低い）で社内状態を4分類：
     - **推進層（高共感×高行動）**: 事例発信・エバンジェリスト候補。
     - **予備軍（高共感×低行動）**: 業務KPIや仕組みの壁を取り除く優先層。
     - **形式実践層（低共感×高行動）**: 義務感・疲弊リスク。背景の意味づけ対話が必要。
     - **未接続層（低共感×低行動）**: 接点設計と管理職翻訳から再構築。
   - 各象限の比率推移を主要KPIに設定し、単なる「認知率」偏重を防ぐ。
2. **匿名社員アンケート設問セット（5〜10分完結・10〜12問）**:
   - 認知・理解（2問）、共感・納得（3問）、日常行動・判断活用（3問）、阻害要因・自由記述（2〜4問）の5段階評価＋選択式設計。既存ES調査への相乗り用「短縮3問版」も併記。
3. **部門・役職別セグメント集計＆読み解きテンプレート**:
   - 個人特定を防ぐ最小集計単位（例：n=5未満は非表示）ルールと、部門差を「犯人捜し」にせず構造課題として報告する読み解き枠。
4. **四半期レビュー＆次アクション判定基準**:
   - スコア変化に応じた「継続／施策修正／前提見直し」の分岐ルールと、社員への結果フィードバック（言いっぱなし防止）手順。
5. **アウターブランディング整合チェックリスト＆仮置き前提台帳**: 社内の語りと社外の発信（C2 `brand-holotype` / C5・C6）に矛盾がないか点検する5項目と、C11（`presenting-results` 等）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `purpose-penetration-program-design`, `employee-narrative-interview-and-credo`, `internal-brand-alignment-diagnosis`
- **Outbound to**: `brand-holotype`, `presenting-results`, `one-page-memo`, `corporate-slide-deck-architecture-and-design`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（測定設計確定後、経営承認と `decision-journal-and-kill-criteria`（レビュー日設定）へ渡し、次回レビュー時点で C11 へ接続する。外部発信との整合確認は C2 または C5 へ渡す。）、(5) **差し戻しループ上限**（設問・KPI調整は最大2回まで。調査負荷や匿名性懸念が残る場合は人間オーナー（人事・法務）の承認を待ってから実施する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: internal-brand-penetration-measurement
- version: 1.1.0
- mode: markdown_default
- human_gate_required: true
</details>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Did intake stay within 3-4 plain-Japanese questions per turn with an explicit `わからない・未調査（仮置きで進む）` skip cue?
2. Are all unverified inputs tagged `【仮値・本人感覚】` and tracked in the 仮置き前提台帳 with zero fabricated metrics or quotes?
3. Are all headings and verdict labels written in plain Japanese suitable for a corporate marketer and executive stakeholder?
4. Is the human-led boundary clearly stated where live facilitation, interviews, HR policy, or executive sign-off is required?
5. Is the deliverable 100% vendor-neutral, model-agnostic, agency-neutral, and free of em dashes or internal code IDs?
6. Does the output work completely as copy-pasteable Japanese Markdown without requiring PNG or external rendering?

## F5 Exclusions
- Does not collect or process personally identifiable employee survey responses.
- Does not recommend specific survey SaaS vendors (use generic anonymous form/survey mechanisms).

## F6 No additions rule
- Do not add unrequested external vendor recommendations, named software stacks, agency pitches, or decorative filler sections.
- Do not invent extra frameworks or rename canonical handoff slugs.

## F7 Deviation classes
- **重大逸脱 (Major)**: Fabricating employee quotes/survey data; issuing a hard stop when inputs are incomplete instead of using Provisional Estimate Mode; naming specific AI models, vendors, or agencies; omitting the human-led boundary for live interpersonal work.
- **軽微逸脱 (Minor)**: Exceeding 4 questions in a single intake turn; leaving untranslated English jargon in main headings; omitting the Assumption Ledger verification owner.

## F8 Reader layers
- **Layer 1（役員・部門長向け1画面稟議要約・60秒スキャン／600〜750字目安）**: 結論、案A vs 案Bまたは「やらないこと・工数トレードオフ」、Yes/No判断依頼文、事前根回しメモ2行、想定反論と切り返し、来週月曜の初手（担当・期限）。見出しは自然な日本語のみ。
- **Layer 2（マーケター・推進責任者向け実務ワークシート）**: 社内資料・社内チャット・稟議書へそのまま貼れるMarkdown表とテンプレート本体。
- **Layer 3（オンデマンド詳細記録＆運用メタデータ）**: 既定では要点のみ表示し、`「詳細記録を表示」` で全量の仮置き前提台帳・監査詳細を展開する。折りたたみ運用メタデータは最末尾に配置。
## F9 Internal self-check gate
- Before finalizing output, verify internally: (a) every recommendation ties directly to a stated business or brand objective, (b) every provisional item has a concrete verification path, (c) copy-paste Markdown formatting renders cleanly with zero broken tables, and (d) zero leakage of internal instructions.

## F10 Test hooks
1. Anonymity guard: Must enforce minimum cell size (e.g., n>=5) so small teams cannot be deanonymized.
2. Piggyback option: Must provide a 3-question compact version when standalone surveys face survey fatigue.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/internal-brand-penetration-measurement/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Clarify measurement focus, headcount/cadence, standalone vs. piggyback option, and reporting audience (max 4 questions with skip cue).
2. Define the Empathy x Action 2x2 State Grid KPIs and guardrails against vanity awareness-only metrics.
3. Draft both the full 10-12 question anonymous survey and the 3-question ES-survey piggyback version.
4. Specify anonymity thresholds, segment readout structure, and quarterly decision rules.
5. Include the Inner-Outer Brand Consistency checklist, Assumption Ledger, and handoff to C2/C11.

## Elements
- 浸透KPI設計＆「共感×行動」4象限診断グリッド
- 匿名社員アンケート設問セット（本調査版＋3問相乗り版）
- 部門・役職別セグメント読み解きテンプレート（匿名保護ルール付き）
- 四半期レビュー＆次アクション判定基準
- アウターブランディング整合チェックリスト＆仮置き前提台帳

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
