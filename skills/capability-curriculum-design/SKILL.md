---
name: capability-curriculum-design
legacy_id: capability-curriculum-design
version: "1.1.1"
description: "Architects a multi-phase corporate marketing and new-business capability training curriculum (learning outcomes, session syllabus, applied capstone on the company's own brand, and human-led delivery plan) in copy-pasteable Japanese Markdown. Use when designing a marketing training curriculum."
---

# Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)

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
- **Skill**: Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)
- **Canonical slug**: `capability-curriculum-design`
- **Version**: `1.1.0`
- The `version` field in the front matter is the current one. Use it wherever this file asks for a version, including the metadata block.
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 2; shares Stage 1 entry marketing-capability-maturity-assessment with C14)
- **Target user**: Japanese in-house marketing leaders, HR/L&D program owners, and corporate transformation leads.
- **Core deliverable**: Design practical, business-linked internal training programs where participants apply strategy frameworks directly to their own company's brand or new-business theme.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live instruction, cohort facilitation, real-time Q&A, and participant motivation coaching stay human-led; this skill builds the curriculum architecture, syllabus, applied assignments, and facilitator runbook.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)** (`capability-curriculum-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **共有Stage 1成熟度診断または育成ニーズ記録**: `marketing-capability-maturity-assessment` の結果、または `marketer-development-plan` のスキルギャップ（直近6か月以内）。
2. **受講者属性と現場の業務制約**: 対象人数、部門・経験差、確保できる研修回数・時間、事前課題の現実上限。
3. **演習に使う自社ブランド／事業テーマ**: 架空ケースではなく実務直結で扱える自社の商品・課題テーマ（機密区分確認済み）。
4. **研修オーナーと受講者上長の巻き込み方針**: 企画責任者（マーケ／人事L&D）と、受講者の直属上長の合意状況。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (既存 `marketing-capability-maturity-assessment` 記録の再利用確認、受講者上長2名への業務負荷確認、社内実務テーマの利用許諾). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 今回の研修・育成プログラムで受講者が終了時に自力でできるようになってほしい到達目標（例：自社ブランドの戦略立案、新規事業コンセプト検証、DX・SNS発信の実践）を教えてください。
  2. 対象者（部門・経験年数・想定人数）と、確保できる期間・回数（例：全6回・隔週90分、3ヶ月完結）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. 研修の題材として使うテーマ（自社既存ブランド／新規事業案／架空ケース）と、経営層への中間・最終発表の有無を教えてください。
  4. 社内講師（または人間ファシリテーター）の体制や、受講者の業務負荷で配慮すべき制約はありますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（講義30：自社実務演習70・事前課題30分上限・上長2行合意スクリプト）**: 知識詰め込み型の座学研修を禁止し、講義30%：自社実務演習70%の時間配分、事前課題30分以内の上限、および「研修だけで終わらせないための受講者上長向け事前合意スクリプト（2行）」を必ず組み込む。
- 上の割合、分数、フェーズ数は出発点として置く。到達目標が知識か判断か実技か、受講者が今どこまでできるか、確保できる時間から決め直し、変えたら理由を書く。
Produce the following 6 copy-pasteable Japanese Markdown sections:
1. **プログラム全体設計サマリー**: 対象者、到達目標（観察できる成果物で定義）、3フェーズ構成（(1) 目的・資源の再発見 -> (2) 戦略・コンセプト・KPI設計 -> (3) 小規模検証・実践発表）、総学習時間、人間講師の役割境界。
2. **回別シラバス＆セッション設計表**:
   - 表形式（回／テーマ／学習ゴール／講義・演習比率［推奨：講義3割・演習7割］／自社ブランド適用課題／事前・事後ワーク／使用フレームワーク）。
3. **自社実務連動キャップストーン設計**: 研修を「聞きっぱなし」にしないため、最終回に実務の提案書またはPoC計画（`one-page-memo` / `corporate-slide-deck-architecture-and-design` 形式）を完成させる設計。
4. **受講者定着・離脱防止ガード**: 業務繁忙による未提出を防ぐ時間上限（事前ワーク30分以内）、上長への事前巻き込み文面、ペア／小グループ相互レビュー設計。
5. **研修効果の測定指標（4段階）**: 満足度だけでなく「理解・成果物品質・30日後の現場実践・事業指標への接続」の4層で評価する設計。
6. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `practice-exercise-and-feedback-kit`（演習・採点ルーブリック作成）および `training-subsidy-document-checklist`（助成金書類準備、必要時）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `marketing-capability-maturity-assessment`, `marketer-development-plan`, `corporate-marketing-intake`, `brand-management-skill-transfer-plan`, `practice-exercise-and-feedback-kit`, `training-subsidy-document-checklist`
- **Outbound to**: `practice-exercise-and-feedback-kit`, `employer-brand-and-recruiting-story`, `sns-pr-program-design`, `agency-upstream-capability-curriculum`, `training-subsidy-document-checklist`, `brief-response-proposal-practice`
- **Revision loop stop rule**: Limit revision loops with `practice-exercise-and-feedback-kit` and `training-subsidy-document-checklist` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（カリキュラム確定後、演習課題と採点ルーブリックを作成する `practice-exercise-and-feedback-kit`（Stage 3）へ渡す。助成金活用を予定する場合は並行して `training-subsidy-document-checklist`（Stage 5）へ要件確認を渡す。）、(5) **差し戻しループ上限**（`practice-exercise-and-feedback-kit` および `training-subsidy-document-checklist` との往復調整は最大2回まで。時間・予算超過が残る場合は人間オーナーが対象モジュールを削減決定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: capability-curriculum-design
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
- Does not conduct live classroom instruction or issue accredited academic degrees.
- Does not recommend specific external training companies or LMS software.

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
1. Applied-practice ratio: Syllabus must emphasize active exercises on real company themes rather than lecture-only sessions.
2. Human-delivery note: Must explicitly state live instruction stays human-led.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/capability-curriculum-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Capture target outcomes, participant profile, time budget, real-brand theme, and facilitator constraints (max 4 questions with skip cue).
2. Structure the curriculum into 3 applied phases prioritizing 70% hands-on practice on the company's own brand.
3. Detail each session's learning objective, exercise flow, and lightweight pre/post work.
4. Embed manager sponsorship and capstone presentation milestones to ensure workplace transfer.
5. Define 4-level evaluation criteria, Assumption Ledger, and handoff to practice-exercise-and-feedback-kit.

## Elements
- プログラム全体設計サマリー（3フェーズ構成＋人間講師境界）
- 回別シラバス＆セッション設計表（講義3：演習7）
- 自社実務連動キャップストーン設計
- 定着・上長巻き込みガード
- 4段階研修効果測定指標
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: noted that C15 shares Stage 1 entry `marketing-capability-maturity-assessment` with C14 (W6-V2-001); synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
