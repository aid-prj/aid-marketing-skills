---
name: brand-management-skill-transfer-plan
legacy_id: brand-management-skill-transfer-plan
version: "1.0.2"
description: "Structures a phased capability-transfer plan so an in-house corporate team transitions from external-partner dependence to owning and operating brand definition (Brand Holotype Model) and activity blueprints autonomously in Japanese Markdown."
---

# Brand Management Skill Transfer Plan (ブランドマネジメント内製化・スキル移管計画)

## F1 Header block
- **Skill**: Brand Management Skill Transfer Plan (ブランドマネジメント内製化・スキル移管計画)
- **Canonical slug**: `brand-management-skill-transfer-plan`
- **Version**: `1.0.1`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 5b)
- **Target user**: Japanese in-house marketing heads, brand managers, and teams moving from external consulting/agency reliance to self-sufficient brand operation.
- **Core deliverable**: Prevent brand strategy from staying locked inside external partner slide decks by sequencing clear shadowing, co-piloting, and solo-ownership gates.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Coaching a team over months, managing partner contract transitions, and building internal confidence are human leadership work; this skill structures the phased transfer plan, ownership gates, and documentation checklist.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brand Management Skill Transfer Plan (ブランドマネジメント内製化・スキル移管計画)** (`brand-management-skill-transfer-plan`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Structures a phased capability-transfer plan so an in-house corporate team transitions from external-partner dependence to owning and operating brand definition (Brand Holotype...):

1. **Current org structure, roles, and workload baseline**: Verified headcount, role charters, decision-rights map, and time-allocation audit across internal staff and external partners (dated within 90 days).
2. **Skill-maturity and capability-gap diagnosis**: Dated team self-assessments, manager evaluations, or work-sample audits showing concrete skill gaps (dated within 6 months).
3. **Business strategy and marketing-mandate alignment**: Confirmed 12-month commercial priorities, executive expectations, and budget/hiring constraints (current fiscal year).
4. **Existing workflow, tooling, and governance inventory**: Current approval paths, external-partner contracts, and policy or compliance requirements (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (org/workload baseline audit, skill-gap work-sample assessment, and leadership mandate/budget confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 現在、外部パートナー（代理店・コンサル等）に依存している領域と、社内で自走できるようになりたい領域（例：ブランド定義更新、施策設計、効果検証）を教えてください。
  2. 内製化・移管の目標期間（例：6ヶ月／1年）と、受け皿となる社内メンバー（人数・経験値）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. すでに手元にあるブランド資産ドキュメント（Brand Holotype Model、調査資料、ガイドライン等）はありますか？
  4. 移管後に外部パートナーとどんな新しい役割分担（例：戦略は社内、専門制作や調査実査は外部）にしたいですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **内製化スコープ＆「社内保持 vs 外部活用」線引き表**:
   - 業務領域ごとに「社内で必ず内製する中核判断（戦略・顧客理解・ブランド定義・最終承認）」と「外部の専門性を活用し続ける領域（実査・専門制作等）」を明確化。
2. **3段階スキル移管ロードマップ（見本観察 -> 共同運転 -> 社内単独運用）**:
   - 表形式（フェーズ／期間目安／社内担当の役割／外部または先輩の役割／移管対象ドキュメント／次段階へ進む合格ゲート）。
3. **中核モデル運用移管チェックリスト**:
   - Brand Holotype Model の更新、知覚変化フローの設計、ブリーフ作成、四半期レビューの4業務について「社内だけで回せる状態」の具体確認項目を明記。
4. **移管失敗を防ぐリスク対策＆引き継ぎ資産リスト**:
   - よくある挫折パターン（日常業務に押されて逆戻り、ブラックボックス化した資料だけ残る、担当異動で消滅）への予防策と、外部から受け取るべき編集可能ファイル・判断根拠メモ一覧。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `capability-curriculum-design`・`agency-upstream-capability-curriculum`・`boss-agreement-kit` への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `brand-management-role-and-process-design`, `marketer-development-plan`, `brand-holotype`, `agency-upstream-capability-curriculum`
- **Outbound to**: `capability-curriculum-design`, `agency-upstream-capability-curriculum`, `brief-response-proposal-practice`, `boss-agreement-kit`
- **Revision loop stop rule**: Limit revision loops with `agency-upstream-capability-curriculum` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brand-management-skill-transfer-plan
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
- Does not draft legal vendor termination notices or procurement contracts.
- Does not disparage external partners; focuses on healthy division of strategic ownership vs. specialized execution.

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
1. Graduation-gate check: Every transfer stage must have an observable pass criterion before moving to solo ownership.
2. Agency-neutrality check: Zero named agencies or vendors.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brand-management-skill-transfer-plan/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Clarify current external dependencies, target autonomous scope, timeline, internal receivers, and desired future partner split (max 4 questions with skip cue).
2. Separate core strategic ownership (must stay in-house) from specialized execution (can remain external).
3. Sequence the 3-stage handover (Shadow -> Co-Pilot -> Autonomous Owner) with observable graduation gates.
4. Define required editable artifacts and decision rationales that must be transferred into internal custody.
5. Output Assumption Ledger and outbound handoff contract.

## Elements
- 社内保持 vs 外部活用の線引き表
- 3段階スキル移管ロードマップ（合格ゲート付き）
- 中核モデル（Brand Holotype Model 等）運用移管チェックリスト
- 逆戻り防止リスク対策＆引き継ぎ資産リスト
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
