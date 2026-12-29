---
name: employer-brand-and-recruiting-story
legacy_id: employer-brand-and-recruiting-story
version: "1.1.1"
description: "Equips corporate marketing and HR teams to build empathy-based recruiting stories by connecting brand purpose, internal resources, and honest candidate value into recruiting message and experience prototypes in Japanese Markdown. Use when writing recruiting stories or candidate messages."
---

# Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)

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
- **Skill**: Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)
- **Canonical slug**: `employer-brand-and-recruiting-story`
- **Version**: `1.1.0`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 4a) / C13-HR Bridge
- **Target user**: Japanese in-house corporate marketers, recruiting PR leads, HR/employer-branding teams, and internal training participants.
- **Core deliverable**: Help companies attract candidates who genuinely resonate with their purpose and work reality rather than competing purely on generic job-board slogans.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live candidate interviews, hiring decisions, compensation offers, and authentic employee storytelling sessions are human work; this skill structures the employer brand story, candidate-journey map, and message prototypes.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)** (`employer-brand-and-recruiting-story`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **確定した企業理念・クレドまたは育成方針**: C13 のパーパス／クレド、または C14/C15 のマーケティング組織ビジョン（最新版）。
2. **採用ターゲット像と直近の採用課題**: 募集職種、選考辞退理由、入社後ギャップの実態記録（直近12か月以内、人事確認済み）。
3. **現場社員のリアルなやりがいと課題（一次情報）**: 人間が聴取した現職メンバーの実感・業務環境・制約（捏造厳禁）。
4. **採用チャネルと面接官体制**: 求人票・採用サイト・カジュアル面談・最終面接のどこでストーリーを使うかの合意。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (人事との直近12か月辞退・離職理由の突合、現職マーケター2〜3名への15分リアル課題確認). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.
- **Match the job being hired:** the people to check with are those who do the job being hired, whatever that job is, and how many depends on how many do it. Take the candidate touchpoints from this employer's real hiring steps, and use the five stages at F3 only to check that none was missed.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 今回の採用ターゲット（職種・経験層：新卒／中途／専門職）と、現在の採用課題（例：応募が集まらない、入社後のカルチャーギャップ）を教えてください。
  2. 自社ならではの誇れる強み・仕事の面白さ（および正直に伝えるべき厳しさ・未整備な点）は何ですか？（わからない・未調査（仮置きで進む）でも可）
  3. 自社のパーパス・ビジョンと採用メッセージをどう結びつけたいですか？
  4. 最初に改善・試作したい採用接点（例：採用サイト文面、社員インタビュー記事、会社説明会スライド、スカウト文面）はどこですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（入社後ギャップを防ぐ正直な課題開示3項目と面接官1枚シート）**: 美化した採用コピーによる早期離職を防ぐため、「あえて正直に伝える自社の課題・向かない人（リアル・ジョブ・プレビュー）3項目」と、人事・現場面接官・役員の間で言い分を揃える1枚ブリーフを必須収録する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **採用パーパス＆自社資源の再発見シート**:
   - 「自社で働く意味（目的）」「他社にない経験資産」「正直に開示すべきリアルな課題（ミスマッチ防止）」の3軸を整理。
2. **共感採用ターゲット像（価値観ベース）**:
   - スペック一覧ではなく「どんな課題意識・成長志向・働き方の価値観を持つ人が自社で活躍し幸せになれるか（および合わない人の特徴）」を明確化。
3. **採用ストーリー設計＆接点別メッセージプロトタイプ**:
   - 認知 -> 興味 -> 応募検討 -> 面接 -> 内定承諾の5接点ごとに「候補者の不安」「伝えるべき事実とストーリー」「すぐ試せる文面プロトタイプ（採用ページ見出し・スカウト導入・面接官の語り出し）」。
4. **社内チーム実践ワークショップ課題（研修モジュール兼用）**: マーケ・人事・現場社員が合同で90分で自社採用ストーリーを磨き上げるミニ演習手順。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `employee-narrative-interview-and-credo`・`corporate-slide-deck-architecture-and-design`（採用説明資料化）・`sns-pr-program-design` への引き継ぎブロック。会社説明会スライド等の採用スライドを出力する場合は、配布前に必須ゲートとして `slide-quality-review-simulator-ja`（`合格`まで修正）と `readable-slide-design-check` を実行する。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `capability-curriculum-design`, `brand-purpose-and-vision-design`, `employee-narrative-interview-and-credo`
- **Outbound to**: `corporate-slide-deck-architecture-and-design`, `slide-quality-review-simulator-ja` (mandatory pre-delivery gate for recruiting slides), `readable-slide-design-check`, `sns-pr-program-design`, `employee-narrative-interview-and-credo`, `one-page-memo`
- **Revision loop stop rule**: Limit revision loops with `employee-narrative-interview-and-credo` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（採用広報のSNS展開が必要な場合は `sns-pr-program-design`（Stage 4b）へ渡す。採用ドキュメント最終化は人事・法務レビューを経て完了する。）、(5) **差し戻しループ上限**（表現・事実確認の修正は最大2回まで。事業実態と採用訴求の乖離が埋まらない場合は人間オーナー（人事・部門長）が募集要件自体を見直す。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: employer-brand-and-recruiting-story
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
- Does not draft legally binding job offers, labor terms, or statutory recruiting compliance notices.
- Does not fabricate employee testimonials or exaggerate working conditions.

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
1. Honesty check: Must include realistic workplace challenges alongside strengths to avoid bait-and-switch employer branding.
2. Tool-neutral check: Zero named recruiting platforms or ATS vendors.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/employer-brand-and-recruiting-story/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Collect target candidate segment, recruiting pain points, honest internal strengths/realities, and priority touchpoints (max 4 questions with skip cue).
2. Connect brand purpose to real workplace value, explicitly pairing strengths with honest challenges to prevent post-hire mismatch.
3. Define value-based candidate fit and misfit criteria.
4. Build the 5-stage candidate-journey story and copy-pasteable message prototypes.
5. Attach a 90-minute cross-functional practice mini-module, Assumption Ledger, and outbound handoff.

## Elements
- 採用パーパス＆自社資源の再発見シート（リアルな課題開示含む）
- 価値観ベースの採用ターゲット像（合う人／合わない人）
- 5接点採用ストーリー＆文面プロトタイプ
- 社内合同ミニ演習手順（90分）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.2 (2026-12-28)**: wired `slide-quality-review-simulator-ja` as a mandatory pre-delivery quality gate whenever producing recruiting or company-briefing slides.
- **1.0.1 (2026-12-28)**: added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
