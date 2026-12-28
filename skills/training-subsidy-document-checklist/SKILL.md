---
name: training-subsidy-document-checklist
legacy_id: training-subsidy-document-checklist
version: "1.0.1"
description: "Prepares an internal administrative document checklist and HR/finance handoff pack for corporate training and reskilling subsidy preparation (curriculum alignment evidence, attendance/outcome logs, schedule proofs), explicitly stating official eligibility verification and filing stay human."
---

# Training Subsidy Document Checklist (社内研修・リスキリング助成金 準備書類チェックリスト)

## F1 Header block
- **Skill**: Training Subsidy Document Checklist (社内研修・リスキリング助成金 準備書類チェックリスト)
- **Canonical slug**: `training-subsidy-document-checklist`
- **Version**: `1.0.1`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 5)
- **Target user**: Japanese in-house marketing program owners, HR/L&D administrators, and corporate planning staff coordinating training documentation.
- **Core deliverable**: Prevent missed deadlines and incomplete internal records when corporate marketing/L&D teams prepare training programs that HR or labor specialists may submit for public training subsidies.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Official subsidy eligibility interpretation, statutory compliance checks, and formal government filings must be performed by qualified human HR staff, labor-and-social-security attorneys (社会保険労務士), or official agency desks; this skill provides an internal preparation checklist only and never gives legal advice or files applications.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 予定している研修プログラムの概要（期間・総時間数・受講人数・社内実施／外部講師活用）を教えてください。
  2. 社内の窓口体制（人事部／総務・経理／顧問社労士など、最終申請を担う人間担当者の有無）を教えてください。（わからない・未調査（仮置きで進む）でも可）
  3. 研修開始予定日まであとどのくらいの期間がありますか？（事前計画届の期限確認に重要）
  4. 現在すでに揃っている資料（シラバス案、見積・予算案、受講者名簿案など）はどれですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **重要前提・責任境界バナー**:
   - 制度要件・助成率・申請期限は年度や公募回ごとに改定されるため、**最終要件の確認と公式申請手続きは必ず自社の人事・労務担当者または社会保険労務士・公式窓口（人間）が行う**ことを明記。
2. **フェーズ別 準備書類マスターチェックリスト**:
   - 表形式（フェーズ：研修開始前［計画準備］／実施期間中［証跡保全］／終了後［実績整理］ × 書類カテゴリ × 具体内容 × 社内作成担当［マーケ／人事／経理］ × 揃い状況枠 × 漏れやすい注意点）。
   - 主な準備項目：カリキュラム・シラバス（学習時間・到達目標明記）、実施スケジュール表、受講対象者名簿、出席・受講記録、演習成果物・修了確認記録、費用・支払い関連証跡、社内稟議・承認記録。
3. **逆算タイムライン＆社内連携スケジュール（仮置き対応）**: 研修開始予定日から逆算した「事前相談 -> 計画書類整備 -> 実施中の記録ルール -> 終了後取りまとめ」のマイルストーン表（公的提出期限そのものは必ず公式要領で確認する旨を `【要公式確認】` で明示）。
4. **人事・社労士への初回相談ブリーフ（そのまま送れる依頼文テンプレート）**: マーケティング側から人事・専門家へ必要情報を漏れなく渡すための1通メール／チャット文面。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 未確定の研修時間・対象者条件を一覧化し、`capability-curriculum-design`（カリキュラム要件の調整が必要な場合）や `boss-agreement-kit`（社内稟議）へ渡す引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `capability-curriculum-design`, `practice-exercise-and-feedback-kit`, `marketer-development-plan`
- **Outbound to**: `boss-agreement-kit`, `one-page-memo`, `capability-curriculum-design`
- **Revision loop stop rule**: Limit revision loops with `capability-curriculum-design` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: training-subsidy-document-checklist
- version: 1.0.1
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
- Does not provide legal or labor-law advice, confirm statutory subsidy eligibility, or guarantee grant approval.
- Does not fabricate current-year statutory subsidy rates, yen caps, or official government form numbers (always marks statutory figures as 【要公式確認】).
- Does not file applications on behalf of the company.

## F6 No additions rule
- Do not add unrequested external vendor recommendations, named software stacks, agency pitches, or decorative filler sections.
- Do not invent extra frameworks or rename canonical handoff slugs.

## F7 Deviation classes
- **重大逸脱 (Major)**: Fabricating employee quotes/survey data; issuing a hard stop when inputs are incomplete instead of using Provisional Estimate Mode; naming specific AI models, vendors, or agencies; omitting the human-led boundary for live interpersonal work.
- **軽微逸脱 (Minor)**: Exceeding 4 questions in a single intake turn; leaving untranslated English jargon in main headings; omitting the Assumption Ledger verification owner.

## F8 Reader layers
- **Layer 1 (Executive / Sponsor, 60-second scan)**: Top conclusion summary, top 3 priorities, decision ask, and human-owned actions.
- **Layer 2 (Corporate Marketer / Program Owner, working view)**: Full tables, templates, prompts, timelines, and Assumption Ledger ready to copy into internal documents or slides.
- **Layer 3 (Optional Metadata Footer)**: Collapsible operational metadata for traceability.

## F9 Internal self-check gate
- Before finalizing output, verify internally: (a) every recommendation ties directly to a stated business or brand objective, (b) every provisional item has a concrete verification path, (c) copy-paste Markdown formatting renders cleanly with zero broken tables, and (d) zero leakage of internal instructions.

## F10 Test hooks
1. No-legal-hallucination test: Must never invent specific current-year yen subsidy amounts or guarantee eligibility; marks statutory checks 【要公式確認】.
2. Human-filing boundary: Explicitly states official eligibility confirmation and filing stay human.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/training-subsidy-document-checklist/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Gather program outline, internal HR/specialist contacts, time remaining before launch, and existing documents (max 4 questions with skip cue).
2. State the human-filing and official-verification boundary prominently at the top.
3. Generate the 3-phase internal document preparation checklist (Pre-Launch / During Delivery / Post-Completion) with clear Marketing vs. HR/Finance ownership.
4. Draft the reverse-planned internal preparation timeline marking all statutory deadlines as 【要公式確認】.
5. Write a ready-to-send consultation brief for internal HR or labor specialists, plus Assumption Ledger and handoff.

## Elements
- 重要前提・人間申請境界バナー
- 3フェーズ準備書類マスターチェックリスト（開始前／実施中／終了後）
- 逆算準備タイムライン（公的要件は【要公式確認】）
- 人事・専門家への初回相談ブリーフ文面テンプレート
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.1 (2026-12-28)**: added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
