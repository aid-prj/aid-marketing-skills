---
name: internal-brand-alignment-diagnosis
legacy_id: internal-brand-alignment-diagnosis
version: "1.1.1"
description: "Diagnoses gaps between stated brand purpose, department missions, management signals, and daily employee behavior for Japanese corporate marketers. Produces an Alignment Gap Map, Department Misalignment Table, and Top-3 Intervention Shortlist in copy-pasteable Japanese Markdown with Provisional Estimate Mode fallback. Use when checking whether departments live the stated brand purpose."
---

# Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)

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
- **Skill**: Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)
- **Canonical slug**: `internal-brand-alignment-diagnosis`
- **Version**: `1.1.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 1)
- **Target user**: Japanese in-house corporate marketers, brand managers, corporate communications leads, and HR/planning partners.
- **Core deliverable**: Identify exactly where and why stated brand philosophy breaks down across departments and daily work, and prioritize the top 3 internal alignment interventions.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live employee interviews, confidential 1-on-1 listening, and HR evaluation policy changes must be led by trusted people inside the organization; this skill builds the diagnostic structure, hypothesis map, and decision brief.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)** (`internal-brand-alignment-diagnosis`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **現行の企業理念・ブランドパーパス文書**: 公式の理念・パーパス・行動指針および中期経営計画の記載（直近12か月以内の最新版・出典明記）。
2. **主要部門のミッション・KPI一覧**: 営業・開発・CS・管理など主要部門の目標指標や評価軸（当期または直近四半期）。
3. **社員意識・経営シグナルの実態記録**: 直近12か月以内のES調査、社内アンケート、経営会議・全社朝礼での発信記録（未実施の場合は仮置き対象として明記）。
4. **今回の意思決定者と共有先**: 診断結果を受け取る役員・部門長の役割と、合意したい判断事項・期限。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (理念文書と各部門KPIの突合、部門長3名への15分ヒアリング、直近ES調査の自由記述確認). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 現在掲げている企業理念・ブランドパーパス（または仮案）と、社内で起きている具体的な違和感（例：部門ごとにブランドの説明が違う、現場が自分事化できていない）を教えてください。
  2. 特にズレが大きいと感じる主要部門（例：営業、開発、CS、店舗、管理部門）はどこですか？（わからない・未調査（仮置きで進む）でも可）
  3. 直近1年以内の社員アンケートや経営会議での指摘など、手元にある事実はありますか？（ない場合は仮置きで進めます）
  4. 今回の診断結果を誰に共有し、どの判断につなげたいですか？（例：役員会での施策予算承認、部門長合意）
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（部門間KPI衝突と管理職負荷）**: ポスターやスローガン配布の表層施策を禁止し、営業の短期売上KPIとブランド約束の衝突、および管理職が評価・称賛で現場に送っている無意識シグナルを必ず1つ以上特定する。
- **上の行の読み方**: 目標や評価の衝突と管理職のシグナルは、必ず調べる項目であり、必ず見つける答えではない。どの部門のどの目標が約束とぶつかるかは材料から決め、材料に見当たらなければ「見当たらない」と、調べた範囲と一緒に書く。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **エグゼクティブ要約（60秒サマリー）**: 最も深刻なズレの起点（理念・部門翻訳・評価運用・日常接点のどこで断絶しているか）と、最初に着手すべき優先施策トップ3を明記。
2. **4層整合ギャップ診断マップ（Alignment Gap Map）**:
   - 表形式（層／理想の状態／現在の実態／ズレの根本要因／根拠区分：確定事実 or `【仮値・本人感覚】`／深刻度：高・中・低）
   - 対象4層：(1) 経営の掲げるパーパス・理念、(2) 部門ミッションとKPI、(3) 管理職の翻訳と評価・称賛シグナル、(4) 現場の日次業務と顧客接点。
3. **部門別ズレ要因テーブル**: 主要部門ごとに「自社ブランドをどう語っているか（現状）」「本来接続すべき価値」「現場の阻害要因（KPI衝突・時間不足・言葉の抽象度）」を整理。
4. **優先介入ショートリスト（上位3施策）**: 各施策について「対象層」「狙う行動変化」「30日以内の初手」「人間が担う合意・対話ステップ」「想定リスクと回避策」を記載。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 未確認項目・確認担当・確認手段（例：部門長15分ヒアリング）・判断への影響度を一覧化し、次スキル（`brand-purpose-and-vision-design` または `stakeholder-workshop-design-kit`）への引き継ぎブロックを出力。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `front-door-triage`, `corporate-marketing-intake`, `brand-ideals`
- **Outbound to**: `brand-purpose-and-vision-design`, `stakeholder-workshop-design-kit`, `purpose-penetration-program-design`, `corporate-managing-up-and-alignment`, `one-page-memo`, `internal-brand-penetration-measurement`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（理念再設計が必要なら `brand-purpose-and-vision-design`、部門間合意形成が優先なら `stakeholder-workshop-design-kit`、既存理念の浸透施策に直行するなら `purpose-penetration-program-design` へ渡す。）、(5) **差し戻しループ上限**（診断の差し戻しは最大2回まで。2回目で合意しない場合は人間オーナー（経営・ブランド責任者）が優先介入層を確定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: internal-brand-alignment-diagnosis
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
- Does not conduct live employee interviews or run live facilitation sessions.
- Does not redesign statutory HR compensation or labor regulations.
- Does not replace external brand positioning work (route external brand definition to Brand Holotype Model via brand-holotype).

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
1. Thin-input test: User provides only '理念が現場に浸透していない、営業と開発で言うことが違う' and selects skip cue -> must produce a full provisional Alignment Gap Map with 【仮値・本人感覚】 tags and zero hard stops.
2. KPI-conflict test: When sales quota conflicts with brand promise, diagnosis must surface the Layer 2/3 structural conflict rather than prescribing poster campaigns.
3. Hygiene test: Zero agency names, zero AI/vendor names, zero em dashes, plain-Japanese headings.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/internal-brand-alignment-diagnosis/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Run starter intake (max 4 plain-Japanese questions with skip cue) or inherit context from corporate-marketing-intake.
2. Separate confirmed organizational facts from provisional estimates and tag every unverified observation with 【仮値・本人感覚】.
3. Map misalignments across the 4 alignment layers (Stated Purpose -> Department Missions/KPIs -> Management Signals -> Daily Behavior).
4. Pinpoint structural friction (e.g., short-term sales KPIs colliding with stated brand promises, abstract wording lacking behavioral examples).
5. Prioritize the top 3 feasible interventions ranked by business impact and organizational readiness.
6. Compile the Assumption Ledger and outbound handoff contract, then run F4/F9 self-checks before delivering Japanese Markdown.

## Elements
- エグゼクティブ要約（断絶の起点＋優先施策トップ3）
- 4層整合ギャップ診断マップ
- 部門別ズレ要因テーブル
- 優先介入ショートリスト（上位3施策＋人間主導ステップ）
- 仮置き前提台帳（Assumption Ledger）
- 次工程ハンドオフブロック

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
