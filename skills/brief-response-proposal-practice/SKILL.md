---
name: brief-response-proposal-practice
legacy_id: brief-response-proposal-practice
version: "1.1.1"
description: "Provides a hands-on practice kit for writing crystal-clear 1-page marketing briefs and rigorously evaluating/refining strategic proposal responses using a structured Brief Rubric, Proposal Critique Scorecard, and Red-Team Drills in Japanese Markdown."
---

# Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)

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
- **Skill**: Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)
- **Canonical slug**: `brief-response-proposal-practice`
- **Version**: `1.1.0`
- The `version` field in the front matter is the current one. Use it wherever this file asks for a version, including the metadata block.
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 4d)
- **Target user**: Japanese in-house marketers, brand managers, marketing team leads, and training cohorts practicing briefing and proposal review.
- **Core deliverable**: Build repeatable muscle memory for writing unambiguous marketing briefs and giving sharp, constructive, logic-based feedback on proposals.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live pitch evaluations, vendor selection decisions, and real-time feedback meetings with partners or junior staff stay human-led; this skill provides the rubrics, practice drills, and red-team critique templates.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)** (`brief-response-proposal-practice`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **演習対象の自社オリエン書（ブリーフ）**: `agency-upstream-capability-curriculum` または実務で作成した依頼書の原文（最新版）。
2. **評価対象の提案書ドラフトまたは想定提案構成**: 代理店提案書（匿名化済み）または演習用の提案骨子（出典明記）。
3. **社内の意思決定制約（予算・納期・決裁者懸念）**: 提案を実際に通すための現実条件と不可侵のブランドルール。
4. **レビュー実施者（人間）のフィードバック持ち時間**: 提案レビュー会議の時間枠（例：15〜30分）と差し戻しルール。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (対象オリエン書の目的・制約・予算の明記確認、決裁者（役員／部長）が重視する評価軸の事前確認). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 今回練習したい（または改善したい）案件テーマ（例：新商品プロモーション、ブランド刷新、SNS施策、調査委託）を教えてください。
  2. 重視したい練習はどちらですか？（(a) 社内から出すブリーフ作成力の強化／(b) 外部・社内から上がってきた提案の評価・赤入れ力強化／(c) 両方）
  3. 手元に実際のブリーフ案や提案メモはありますか？（ない場合は演習用の仮案件でドリルを作成します。わからない・未調査（仮置きで進む）でも可）
  4. 提案評価でよく起きる悩み（例：好き嫌い議論になる、綺麗だが成果根拠が薄い案を通してしまう）はありますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（「なんか違う」禁止・6軸ロジック採点カード＋15分講評台本）**: 「なんか違う」「もう少しインパクトを」といった主観的ダメ出しを禁止し、課題整合・ターゲット根拠・差別化・実行現実性・KPI接続・リスク管理の6軸採点カード（配点・合格基準）と、そのまま会議で読める15分建設的フィードバック台本を必須出力する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **1枚完結マーケティング・ブリーフ標準テンプレート（必須7項目）**:
   - (1) 解きたい事業課題、(2) 動かしたいターゲットと現状の壁、(3) 狙う知覚・行動変化、(4) 守るべきブランド約束（Brand Holotype Model 要旨）、(5) 成功判定基準と計測方法、(6) 予算・期限・制約条件（NG事項）、(7) 決裁者・承認スケジュール。
2. **ブリーフ品質自己採点ルーブリック（合格／要修正／保留）**:
   - 曖昧ブリーフの典型欠陥（「ターゲットが広すぎる」「手段を先に指定している」「成功基準がない」）を5項目で即検出するチェック表。
3. **提案書クリティーク・スコアカード（好み排除の6軸評価）**:
   - 表形式（評価軸：課題理解の深さ／戦略の一貫性／顧客証拠の妥当性／ブランド整合性／実行現実性／計測・撤退設計 × 判定 × 具体的な差し戻し質問）。
   - この6軸と、上の「日本企業実務アンカー」の6軸は中身が一部違う。同じことを見る軸はまとめ、片方にしかない軸も落とさず表に入れる。配点と合格基準は、この案件の目的と決裁者が重く見る点から決める。
4. **実践レッドチーム演習ドリル（45分ミニ演習）**:
   - よくある「見栄えは良いが中身が薄い提案」に対し、受講者が15分で3つの鋭い質問と改善指示（残す点／削る点／補う根拠）を書く演習キット＋模範講評。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 実務提案を経営合意資料へ仕上げる場合は `one-page-memo`・`corporate-slide-deck-architecture-and-design`・`readable-slide-design-check` へ渡す引き継ぎブロック。 提案スライドを書き出す・提出する場合は、必須ゲートとして `slide-quality-review-simulator-ja`（`合格`になるまで修正ループ）および `readable-slide-design-check` を通過させる。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `agency-upstream-capability-curriculum`, `capability-curriculum-design`, `account-planning`, `brand-management-skill-transfer-plan`
- **Outbound to**: `one-page-memo`, `corporate-slide-deck-architecture-and-design`, `slide-quality-review-simulator-ja` (mandatory pre-delivery gate for proposal decks), `readable-slide-design-check`, `boss-agreement-kit`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（演習完了後、実案件の最終稟議化は `one-page-memo`、社内展開や研修記録の整理は `training-subsidy-document-checklist`（Stage 5）へ渡す。）、(5) **差し戻しループ上限**（提案書レビューと修正往復は最大2回まで。2回後も6軸合格基準に届かない場合は人間オーナーが要件定義（オリエン）のやり直しを判断する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brief-response-proposal-practice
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
- Does not make final commercial vendor awards or evaluate pricing bids legally.
- Does not use confidential third-party agency decks without user sanitization.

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
1. No-taste-critique test: Scorecard must evaluate strategy logic and evidence rather than subjective aesthetics.
2. Plain-Japanese verdict check: Uses 合格 / 要修正 / 保留 in main text.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brief-response-proposal-practice/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Capture practice scenario, focus mode (briefing / evaluation / both), existing draft if any, and typical evaluation pitfalls (max 4 questions with skip cue).
2. Provide the 7-field 1-page marketing brief template and run (or supply) the 5-point Brief Quality Rubric.
3. Build the 6-axis Proposal Critique Scorecard replacing subjective taste with logical and evidence-based checks.
4. Construct a 45-minute Red-Team Critique Drill with a clearly labeled sample weak proposal and model constructive feedback.
5. Append Assumption Ledger and outbound handoff contract.

## Elements
- 1枚完結マーケティング・ブリーフ標準テンプレート（7項目）
- ブリーフ品質自己採点ルーブリック（合格／要修正／保留）
- 提案書クリティーク・スコアカード（6軸）
- 45分レッドチーム実践演習ドリル＋模範講評
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.2 (2026-12-28)**: wired `slide-quality-review-simulator-ja` as a mandatory pre-delivery quality gate for all proposal deck deliverables.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
