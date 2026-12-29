---
name: employee-narrative-interview-and-credo
legacy_id: employee-narrative-interview-and-credo
version: "1.1.1"
description: "Provides a structured employee narrative interview guide, synthesis framework, department-mission linkage table, and actionable credo draft (with concrete Do/Don't behaviors) so employees can express the brand in their own words. Use when gathering employee stories to express the brand in their own words."
---

# Employee Narrative Interview and Credo (社員ナラティブ抽出・行動指針（クレド）設計)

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
- **Skill**: Employee Narrative Interview and Credo (社員ナラティブ抽出・行動指針（クレド）設計)
- **Canonical slug**: `employee-narrative-interview-and-credo`
- **Version**: `1.1.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 4)
- **Target user**: Japanese in-house corporate marketers, internal branding leads, and HR/communications partners.
- **Core deliverable**: Translate abstract brand purpose into authentic employee narratives, department-level missions, and observable daily behaviors (credo).
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live employee interviews require a trusted human interviewer who can ensure psychological safety and confidentiality; this skill designs the interview guide, synthesizes anonymized notes, and drafts the department linkage and credo.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Employee Narrative Interview and Credo (社員ナラティブ抽出・行動指針（クレド）設計)** (`employee-narrative-interview-and-credo`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **合意済みパーパス・ワークショップ成果物**: Stage 2b/3 で確定したパーパス文言と現場の主要論点（最新版）。
2. **インタビュー対象者の属性設計**: 部門・勤続年数・職種のバランスと、守秘・匿名化ルール（人事／法務確認済み）。
3. **実際の社員インタビュー記録（クレド統合フェーズ時）**: 人間が実施した一次インタビューのメモ・発言録（日付・属性付き、捏造厳禁）。
4. **クレドの用途と配布先**: 日常業務・1on1・採用のどこで使うかの合意事項。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (部門横断6〜10名への人間主導30分インタビュー実施、発言引用の匿名化・本人許諾確認). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. ベースとなるパーパス・ビジョン案（または現行理念）と、現場社員に「自分の言葉で語ってほしい」核となる価値は何ですか？
  2. インタビュー対象にしたい層（例：営業・開発・CS・管理部門、入社年次や役職の幅）を教えてください。（わからない・未調査（仮置きで進む）でも可）
  3. すでに集まっている社員の声・ワークショップ発話メモはありますか？（ある場合は貼付、ない場合は仮置きで質問ガイドと仮クレド案を作成します）
  4. クレドの活用シーン（例：朝礼・1on1・新入社員研修・評価面談の参照軸）はどこを想定していますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（守秘境界と行動クレドの具体性）**: インタビュー実施自体は必ず社内の信頼できる人間が担う境界を明記し、クレド各条には「良い行動例」と「一見正しそうだが避ける行動例」を対で記載して抽象スローガン化を防ぐ。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **社員インタビュー設計＆質問ガイド（30〜45分構成）**:
   - 対象者選定バランス（推進派だけでなく懐疑派・中堅現場を含める設計）。
   - 導入（守秘説明）-> 原体験（仕事で誇りを感じた瞬間）-> 顧客への価値実感 -> 理念とのズレ・モヤモヤ -> 未来の期待、の5段構成質問と深掘りプローブ。
2. **社員ナラティブ統合マップ**:
   - 収集した声（または仮置き仮説）を「現場が誇る強み」「顧客から感謝される瞬間」「理念を阻む日常の壁」「自然に使われている生きた言葉」の4象限で整理。
   - 先に、集まった声をそのまま意味の近いもの同士でまとめ、上の4つはもれの確認に使う。どれにも入らない声は無理に当てはめず、声から名前を付けた区分として残す。部門がない組織では、次の表の「部門」を実際の役割や持ち場に置き換える。
3. **部門ミッション接続テーブル**:
   - 全社パーパスを各部門（営業・企画／開発・運用／CS・管理等）の日次業務に翻訳した「部門の一言ミッション」「具体的な実践場面」「起こりがちなジレンマと優先基準」。
4. **行動指針（クレド）ドラフト（3〜5項目）**:
   - 各項目につき「短い見出し（現場の言葉）」「意図（なぜ大切か）」「具体的な推奨行動（Do）」「避けるべきNG行動（Don't）」「迷ったときの判断基準」を明記。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 実インタビュー前の仮説項目を明示し、`purpose-penetration-program-design` および `brand-holotype`（アウター整合確認）への引き継ぎブロックを出力。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `stakeholder-workshop-design-kit`, `brand-purpose-and-vision-design`, `purpose-statement-validity-check`, `employer-brand-and-recruiting-story`
- **Outbound to**: `purpose-penetration-program-design`, `internal-brand-penetration-measurement`, `brand-holotype`, `corporate-managing-up-and-alignment`, `employer-brand-and-recruiting-story`
- **Revision loop stop rule**: Limit revision loops with `employer-brand-and-recruiting-story` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（確定したクレド案と現場エピソードを `purpose-penetration-program-design`（Stage 5）へ渡す。採用広報にも展開する場合は C15 `employer-brand-and-recruiting-story` へ共有する。）、(5) **差し戻しループ上限**（クレド案の表現調整は最大2回まで。現場実感との乖離が残る場合は人間オーナーが追加ヒアリング対象を選定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: employee-narrative-interview-and-credo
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
- Does not conduct live interviews or record personally identifiable employee complaints.
- Does not fabricate real employee quotes (any illustrative placeholder must be explicitly tagged 【仮値・本人感覚】).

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
1. No-fabrication check: When no interview transcripts exist, output must label all sample narratives as 【仮値・本人感覚】 and provide the human interview guide to collect real data.
2. Behavioral specificity check: Every credo item must include both a concrete Do and a concrete Don't behavior.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/employee-narrative-interview-and-credo/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Gather base purpose, target employee segments, any existing interview/workshop notes, and credo use cases (max 4 questions with skip cue).
2. If raw notes are provided, synthesize real themes without distorting employee wording; if not yet interviewed, produce the complete interview guide plus a clearly labeled provisional credo skeleton.
3. Translate company-wide purpose into department-specific mission statements and dilemma tie-breakers.
4. Draft 3 to 5 behavioral credo items paired with concrete Do and Don't examples so they are observable in daily work.
5. Compile Assumption Ledger and outbound handoff contract.

## Elements
- 社員インタビュー設計＆質問ガイド（30〜45分）
- 社員ナラティブ統合マップ
- 部門ミッション接続テーブル
- 行動指針（クレド）ドラフト（Do/Don't＋判断基準）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
