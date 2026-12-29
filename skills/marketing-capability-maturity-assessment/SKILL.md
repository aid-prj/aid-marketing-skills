---
name: marketing-capability-maturity-assessment
legacy_id: marketing-capability-maturity-assessment
version: "1.1.1"
description: "Assesses an in-house corporate marketing organization across 6 capability pillars on a 5-level maturity scale, surfacing the top 3 structural bottlenecks and a 90-day capability roadmap in copy-pasteable Japanese Markdown with Provisional Estimate Mode fallback. Use when assessing how capable a marketing organization is."
---

# Marketing Capability Maturity Assessment (マーケティング組織・ケイパビリティ成熟度診断)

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
- **Skill**: Marketing Capability Maturity Assessment (マーケティング組織・ケイパビリティ成熟度診断)
- **Canonical slug**: `marketing-capability-maturity-assessment`
- **Version**: `1.1.0`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 1) / C15 Entry
- **Target user**: Japanese in-house marketing heads, newly appointed brand/marketing directors, corporate planning leads, and solo marketers scaling a team.
- **Core deliverable**: Establish an objective baseline of organizational marketing maturity so leaders know what to fix first before hiring, reorganizing, or buying training.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Confidential personnel evaluations, headcount/budget approvals, and cross-departmental political negotiation remain human leadership work; this skill structures the diagnostic baseline, bottleneck analysis, and roadmap.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Marketing Capability Maturity Assessment (マーケティング組織・ケイパビリティ成熟度診断)** (`marketing-capability-maturity-assessment`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **現行のマーケティング組織・人数・兼務状況**: 専任／兼務の人数、直近の異動履歴（営業・事業部からの異動等）、外注範囲（直近3か月以内）。
2. **現在のマーケティング業務・予算・KPI実態**: 実施中の施策一覧、年間予算の区分、経営から問われている成果指標（当期）。
3. **他部門（営業・開発・経営）との主な摩擦事実**: リード引き継ぎ・予算承認・役割分担で起きている具体的事象（直近6か月以内）。
4. **今回の主目的（組織設計 vs 育成・研修）**: 経営または部門長が90日以内に解決したい最優先課題。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (現メンバーの業務棚卸し（30分）、直近2四半期の予算・施策一覧の収集、営業／事業部責任者との15分認識合わせ). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 現在のマーケティング体制（人数・専任／兼任・所管部門）と、いま一番困っている組織課題を教えてください。
  2. 施策の進め方に近い状態はどれですか？（例：営業依頼の制作対応が中心／属人的な担当制／年間計画とKPIで運用中／わからない・未調査（仮置きで進む））
  3. 経営層・営業・開発との連携で特に詰まりやすいポイント（例：予算がコスト扱いされる、リード品質で揉める）はありますか？
  4. この診断結果をどの判断に使いますか？（例：来期体制の役員提案、育成・研修計画の優先順位づけ）
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（小規模チームへの大企業型組織図禁止と90日Level 2計画）**: 1〜5名の立ち上げ期チームに対して機能別大企業組織図を押し付けることを禁止し、現状レベル（Level 1〜5）から1段階上だけを狙う現実的な「90日Level 2到達計画」と「今期やらないこと3つ」を必ず提示する。
- **到達レベルの決め方**: 90日の到達目標は、診断で出た現在レベルの1段階上とする（上の「Level 2」は現在がLevel 1の場合）。人数が6名以上、または立ち上げ期を過ぎた組織でも、「やらないこと」は必ず出す。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **エグゼクティブ診断サマリー（60秒サマリー）**: 総合成熟度レベル（レベル1：属人・受託型 〜 レベル5：投資・再現性運用型）、現在地の一言評価、最優先で手当てすべきボトルネック上位3件。
2. **6領域・5段階成熟度スコアカード**:
   - 表形式（領域／現在レベル1〜5／根拠区分：確定事実 or `【仮値・本人感覚】`／現状の典型症状／1段階上げるための最短手）
   - 6領域：
     1. **戦略・目的定義**: 事業KGIと顧客課題から逆算できているか。
     2. **顧客理解・リサーチ**: 思い込みではなく定性・定量で顧客を把握しているか。
     3. **ブランド定義・一貫性**: Brand Holotype Model 等で軸を言語化し引き継げるか。
     4. **施策実行・部門連携**: 営業・製品・CSと接続して実行できるか。
     5. **データ計測・PDCA**: マーケティング費を「コスト」ではなく「投資」として検証できるか。
     6. **人材・仕組みの再現性**: 担当者異動で知識が消えない体制があるか。
     - **領域とレベルの点検**: 採点の前に、この組織のマーケティングが担う仕事（市場を知る、選ぶ、つくる、届ける、確かめる）を書き出し、6領域に入らない仕事があれば領域を足す。各領域のレベル1〜5は、観察できる状態を1行ずつ先に定義し、上のレベルが下のレベルを含むようにしてから判定する。
3. **ボトルネック上位3件の根本原因分析**: 各課題について「症状」「放置した場合の事業リスク」「90日以内の現実的改善アクション」「やらないこと（背伸び禁止）」を明記。
4. **次ルート分岐ガイド**: 組織設計が必要なら `marketing-organization-operating-model-design`、ブランド管理体制なら `brand-management-role-and-process-design`、育成・研修なら `capability-curriculum-design`（C15）へ案内。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 未確認項目・確認方法・次スキルへの引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `front-door-triage`, `corporate-marketing-intake`, `solo-marketer-capacity-triage`
- **Outbound to**: `marketing-organization-operating-model-design`, `brand-management-role-and-process-design`, `marketer-development-plan`, `capability-curriculum-design`, `one-page-memo`, `agency-upstream-capability-curriculum`, `marketing-leader-advisory-brief`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（主課題が組織・権限・予算設計なら C14 Stage 2 `marketing-organization-operating-model-design` へ、主課題が人材育成・研修カリキュラムなら成熟度記録をそのまま再利用して C15 Stage 2 `capability-curriculum-design`（E13）へ渡す。）、(5) **差し戻しループ上限**（成熟度判定の認識合わせは最大2回まで。経営と現場の評価差が大きい場合は人間オーナーが現状レベルと90日優先領域を確定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: marketing-capability-maturity-assessment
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
- Does not evaluate individual employee HR ratings or determine compensation.
- Does not prescribe specific martech or analytics SaaS stacks.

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
1. No-overengineering test: A 2-person Level 1 team must receive practical Level 2 foundation steps, not enterprise org-chart bloat.
2. Shared C14/C15 handoff check: Outbound contract cleanly connects to both C14 operating model and C15 curriculum design.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/marketing-capability-maturity-assessment/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Collect current team size, operating reality, cross-functional friction, and decision purpose (max 4 questions with skip cue).
2. Score the 6 capability pillars from Level 1 to Level 5 using confirmed facts or clearly tagged 【仮値・本人感覚】 estimates.
3. Identify the top 3 structural bottlenecks where a 1-level upgrade unlocks the highest business leverage.
4. Recommend realistic 90-day next steps avoiding premature over-engineering (e.g., do not prescribe Level 5 attribution to a Level 1 team).
5. Output Assumption Ledger and explicit routing handoff to C14 or C15 downstream skills.

## Elements
- エグゼクティブ診断サマリー（総合レベル＋優先課題トップ3）
- 6領域・5段階成熟度スコアカード
- ボトルネック上位3件の根本原因＆90日アクション
- 次ルート分岐ガイド（C14／C15接続）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
