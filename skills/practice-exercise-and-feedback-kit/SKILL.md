---
name: practice-exercise-and-feedback-kit
legacy_id: practice-exercise-and-feedback-kit
version: "1.1.3"
description: "Creates hands-on marketing training exercises, worked model answers, 4-level scoring rubrics, and structured facilitator feedback templates anchored to real corporate brand scenarios in Japanese Markdown. Use when building practice exercises for marketing training."
---

# Practice Exercise and Feedback Kit (実務演習ワーク・模範解答・評価ルーブリック設計キット)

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
- **Skill**: Practice Exercise and Feedback Kit (実務演習ワーク・模範解答・評価ルーブリック設計キット)
- **Canonical slug**: `practice-exercise-and-feedback-kit`
- **Version**: `1.1.2`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 3)
- **Target user**: Japanese in-house marketing managers, internal trainers, and L&D program designers.
- **Core deliverable**: Ensure internal training sessions produce measurable skill gains through realistic exercises, clear grading criteria, and consistent human facilitator feedback.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Delivering live critique with empathy, coaching struggling learners, and adapting pacing in the room stay human facilitator work; this skill builds the worksheets, model answers, rubrics, and feedback templates.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Practice Exercise and Feedback Kit (実務演習ワーク・模範解答・評価ルーブリック設計キット)** (`practice-exercise-and-feedback-kit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **承認済みカリキュラム設計（Stage 2成果物）**: `capability-curriculum-design` の各回到達目標・演習テーマ・持ち時間（最新版）。
2. **受講者の現状レベルとよくあるつまずき事例**: 実務で実際に起きている弱いアウトプットの典型例（匿名化済み）。
3. **自社実務テーマの背景ファクトシート**: 演習で参照する自社商品・顧客・制約条件の一次情報（出典明記；未整備時は演習用仮値タグで明示）。
4. **講評を担う講師・上長（人間）のレビュー時間**: 1人あたりフィードバックに割ける現実時間（例：10〜15分）。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (カリキュラム到達目標との整合確認、自社実務ファクトの機密チェック、人間講師／上長との15分ルーブリック目線合わせ). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 演習を作りたいテーマ（例：顧客インサイト抽出、Brand Holotype Model 記入、KPIツリー設計、施策企画書1枚まとめ）を教えてください。
  2. 受講者のレベル感（マーケ未経験／基礎習得済み／リーダー層）と、演習に使える時間（例：個人15分＋グループ25分＋講評15分）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. 題材は自社実案件・架空ケースのどちらにしますか？また、社内でよくある「典型的なダメ案の癖」はありますか？
  4. 講評・フィードバックを行う人間講師（上長／社内先輩）が採点で迷いやすい点はどこですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（強い例 vs 弱い例の対比ペアと主観語禁止ルーブリック）**: 「センスが良い」「もっと深く」などの主観的講評を禁止し、全演習に「良いアウトプット例 vs 弱いアウトプット例」の対比ペアと、行動観察ベースで採点できる4〜5段階ルーブリック＋15分フィードバック台本を必須収録する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **演習設計シート＆受講者配布ワークシート**:
   - 課題設定（状況・制約・必須アウトプット・制限時間）、思考のヒント3点、そのままコピーして使える記入枠。
2. **模範解答例（良い例）vs よくある不十分例（改善例）**:
   - 同じ題材で「なぜ良い例は意思決定に使えるのか」「なぜ不十分例は現場で機能しないのか」を対比解説。架空データはすべて `【仮値・演習用サンプル】` と明記。
3. **4段階評価ルーブリック（採点基準表）**:
   - 表形式（評価観点4〜5項目 × レベル4：自走合格／レベル3：実務適用可／レベル2：要修正／レベル1：前提不足）。誰が採点しても基準がブレない観察可能な行動基準で記述。
4. **人間講師・上長向けフィードバック台本テンプレート**:
   - 受講者の意欲を折らずに本質を突く「良い点の根拠 -> 最重要の1点改善 -> 次の実務で試す一手」の3段講評フォーマットと、よくある質問への回答例。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 演習結果から見えた弱点を `marketer-development-plan` や次回の `capability-curriculum-design` 改訂へ戻す引き継ぎブロック（任意の Stage 3L `native-language-skill-authoring` への経路は F3.3 に記載）。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `capability-curriculum-design`, `marketer-development-plan`
- **Outbound to**: `marketer-development-plan`, `capability-curriculum-design`, `presenting-results`, `training-subsidy-document-checklist`
- **Optional outbound to**: `native-language-skill-authoring` (Stage 3L), only when the practice kit includes reusable prompt or skill templates for trainees. Skip Stage 3L when the kit has no reusable prompt or skill templates, and continue to Stage 4 topic modules (conditional) or Stage 5.
- **Revision loop stop rule**: Limit revision loops with `capability-curriculum-design` and `marketer-development-plan` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（演習キット完成後、必要に応じて Stage 4 の選択モジュール（`employer-brand-and-recruiting-story`, `sns-pr-program-design`, `agency-upstream-capability-curriculum`, `brief-response-proposal-practice`）または Stage 5 `training-subsidy-document-checklist` へ渡す。任意の Stage 3L `native-language-skill-authoring` への経路は F3.3 の Optional outbound to に記載。）、(5) **差し戻しループ上限**（`capability-curriculum-design` との難易度・時間調整ループは最大2回まで。2回後も収まらない場合は人間オーナーが演習スコープを1テーマに絞る。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: practice-exercise-and-feedback-kit
- version: 1.1.2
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
- Does not grade real named employees or store personal training scores.
- Does not use real confidential customer data unless sanitized by the user.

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
1. Contrast-pair check: Must include both a strong worked example and a realistic weak example with exact diagnosis.
2. Rubric objectivity check: Rubric criteria must refer to observable output properties, not vague traits like '熱意がある'.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/practice-exercise-and-feedback-kit/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Gather target skill topic, learner level, exercise duration, case type, and common weak patterns (max 4 questions with skip cue).
2. Write a crisp, time-boxed learner worksheet with zero ambiguity about the required deliverable.
3. Draft a side-by-side Model Answer vs. Common Pitfall Example clearly tagged as sample data.
4. Build an observable 4-level scoring rubric so multiple internal reviewers grade consistently.
5. Provide a constructive 3-step human facilitator feedback script, Assumption Ledger, and handoff block.

## Elements
- 演習設計シート＆受講者配布ワークシート
- 模範解答例 vs よくある不十分例の対比解説
- 4段階評価ルーブリック（観察可能な採点基準）
- 人間講師向け3段フィードバック台本テンプレート
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.2 (2026-12-29)**: referenced the existing optional Stage 3L route to `native-language-skill-authoring` in the deliverable handoff and the five-field next-stage field; no rules added.
- **1.1.1 (2026-12-29)**: added optional outbound to `native-language-skill-authoring` (Stage 3L) when the practice kit includes reusable prompt or skill templates, matching Router v6 C15-04.
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
