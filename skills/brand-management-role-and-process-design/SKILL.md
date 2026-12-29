---
name: brand-management-role-and-process-design
legacy_id: brand-management-role-and-process-design
version: "1.2.1"
description: "Defines the in-house Brand Manager role charter, annual brand planning and review cycle, ownership of brand definition (Brand Holotype Model) and activity blueprint, and personnel handover continuity rules in copy-pasteable Japanese Markdown. Use when defining the brand manager role or its yearly planning cycle."
---

# Brand Management Role and Process Design (ブランドマネジメント役割・年間運用プロセス設計)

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
- **Skill**: Brand Management Role and Process Design (ブランドマネジメント役割・年間運用プロセス設計)
- **Canonical slug**: `brand-management-role-and-process-design`
- **Version**: `1.1.0`
- The `version` field in the front matter is the current one. Use it wherever this file asks for a version, including the metadata block.
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 3)
- **Target user**: Japanese in-house marketing heads, brand managers, and companies introducing formal brand management for the first time.
- **Core deliverable**: Institutionalize repeatable brand management so brand strategy survives personnel rotations and moves from ad-hoc campaigns to disciplined annual cycles.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Appointing brand managers, resolving cross-brand resource conflicts, and approving annual brand budgets remain human leadership decisions; this skill designs the role charter, calendar, and handover standards.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Brand Management Role and Process Design (ブランドマネジメント役割・年間運用プロセス設計)** (`brand-management-role-and-process-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **合意済み組織運営モデル（Stage 2成果物）**: マーケティング組織の役割・予算区分・他部門接点（最新版）。
2. **現行のブランド関連業務と年次サイクル**: 事業計画・予算策定・新商品承認・広報発表の年間スケジュール（当期）。
3. **過去の異動・引き継ぎによるブランド断絶事例**: 3年ローテーション等で方針がリセットされた具体事象（判明範囲で明記）。
4. **ブランド責任者候補の稼働余力**: 専任か兼務か、月間でブランド管理に割ける現実時間。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (年次事業計画・予算会議カレンダーの確認、過去のブランド方針変更履歴の棚卸し). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 対象となるブランド数（単一ブランド／複数ブランド）と、ブランド責任者（専任または兼任）の現状を教えてください。
  2. 現在、ブランド定義（Brand Holotype Model 等）や年間活動計画は文書化されていますか？（わからない・未調査（仮置きで進む）でも可）
  3. 人事異動や担当者交代で過去に起きた困りごと（例：毎回ブランド方針がリセットされる、判断理由が残っていない）はありますか？
  4. 会計年度・予算策定のタイミング（例：4月期首、10月予算編成開始）を教えてください。
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（3年ジョブローテーション対策「ブランド意思決定履歴ログ」）**: 日本の大企業・中堅企業で3年ごとの異動たびにブランドが白紙に戻る構造問題を防ぐため、「なぜその判断を選び、どの案を捨てたか」を1枚で引き継ぐ『ブランド意思決定履歴ログ』様式と年次レビュー節目を必須出力する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **ブランドマネジャー役割憲章（Role Charter）**:
   - ミッション、最終責任範囲（ブランド資産・顧客認知・中長期利益）、権限範囲（施策承認・表現整合チェック・予算配分提案）、兼任時に必ず守る最低限のコア業務3点。
2. **2大中核ドキュメントの所有・更新ルール**:
   - **ブランド定義書（Brand Holotype Model 準拠）**: 誰が起案・承認し、いつ更新するか（原則年1回見直し、期中ブレ禁止）。
   - **ブランド活動設計図（知覚変化フロー・年間接点計画）**: 定義を四半期施策・クリエイティブ指示へ翻訳する承認フロー。
3. **年間ブランドマネジメント運用サイクル（12ヶ月カレンダー）**:
   - 表形式（時期／フェーズ：市場・顧客振り返り -> ブランド定義点検 -> 年間戦略・予算編成 -> 四半期実行レビュー -> 年度総括／必須アウトプット／決裁者）。
4. **異動・引き継ぎ継続ルール（判断履歴の保全）**:
   - 人事異動でブランドが毎回リセットされる事態を防ぐ「ブランド意思決定履歴ログ（何を・なぜ採択／却下したか）」の記録フォーマットと、着任後30日のオンボーディング手順。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `brand-holotype`・`perception-flow`・`marketer-development-plan`・`decision-journal-and-kill-criteria` への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `marketing-organization-operating-model-design`, `marketing-capability-maturity-assessment`, `brand-holotype`
- **Outbound to**: `brand-holotype`, `perception-flow`, `marketing-leader-advisory-brief`, `marketer-development-plan`, `decision-journal-and-kill-criteria`, `brand-management-skill-transfer-plan`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（ブランド管理プロセス確定後、リーダー意思決定支援の `marketing-leader-advisory-brief`（Stage 4）または育成計画の `marketer-development-plan`（Stage 5）へ渡す。）、(5) **差し戻しループ上限**（年次サイクルと承認権限の調整は最大2回まで。全社規程変更を伴う項目は人間オーナー（経営企画・役員）へエスカレーションする。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brand-management-role-and-process-design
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
- Does not draft external brand positioning itself (route to brand-holotype).
- Does not replace statutory financial budgeting systems.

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
1. Rotation-continuity test: Output must include an explicit handover/decision-history mechanism to prevent brand resets on staff transfer.
2. Brand Holotype Model rule: Always written in full, never abbreviated.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brand-management-role-and-process-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Capture brand portfolio scope, manager capacity, documentation state, rotation pain points, and fiscal calendar (max 4 questions with skip cue).
2. Write a crisp Brand Manager Role Charter calibrated to either dedicated or dual-hatted managers.
3. Establish clear ownership and change-control rules for Brand Holotype Model and annual activity blueprints.
4. Map the 12-month operating calendar aligned to the company's fiscal budget rhythm.
5. Build the rotation handover protocol and decision-history log template so institutional memory persists.
6. Attach Assumption Ledger and outbound handoff contract.

## Elements
- ブランドマネジャー役割憲章（専任／兼任対応）
- ブランド定義書（Brand Holotype Model）＆活動設計図の所有ルール
- 年間ブランドマネジメント運用カレンダー（12ヶ月）
- 異動・引き継ぎ継続ルール（意思決定履歴ログ付き）
- 仮置き前提台帳＆次工程ハンドオフ

## Brand extension and memory compounding (v1.2.0)
Before an extension decision, read [references/extension-memory-compounding.md](references/extension-memory-compounding.md).

## Annual dynamic equilibrium review (v1.2.0)
The annual review checklist is in [references/annual-dynamic-equilibrium-review.md](references/annual-dynamic-equilibrium-review.md). Read it before the annual brand review.

## Changelog
- **1.2.0 (2026-12-29)**: Objective: keep target and benefit stable while 4P is renewed. Added the annual dynamic equilibrium review with the three causes of early decline and the name-only renewal screen. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 118-124, 195, 230-234. Added the profit structure and memory compounding of brand extensions; continuity is checked through brand-holotype T5.4. Source: same book, pp. 80-85.
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
