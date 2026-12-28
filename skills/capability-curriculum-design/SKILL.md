---
name: capability-curriculum-design
legacy_id: capability-curriculum-design
version: "1.0.2"
description: "Architects a multi-phase corporate marketing and new-business capability training curriculum (learning outcomes, session syllabus, applied capstone on the company's own brand, and human-led delivery plan) in copy-pasteable Japanese Markdown."
---

# Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)

## F1 Header block
- **Skill**: Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)
- **Canonical slug**: `capability-curriculum-design`
- **Version**: `1.0.1`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 2; shares Stage 1 entry marketing-capability-maturity-assessment with C14)
- **Target user**: Japanese in-house marketing leaders, HR/L&D program owners, and corporate transformation leads.
- **Core deliverable**: Design practical, business-linked internal training programs where participants apply strategy frameworks directly to their own company's brand or new-business theme.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live instruction, cohort facilitation, real-time Q&A, and participant motivation coaching stay human-led; this skill builds the curriculum architecture, syllabus, applied assignments, and facilitator runbook.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Capability Curriculum Design (社内マーケティング・新規事業育成カリキュラム設計)** (`capability-curriculum-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Architects a multi-phase corporate marketing and new-business capability training curriculum (learning outcomes, session syllabus, applied capstone on the company's own brand,...):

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
  1. 今回の研修・育成プログラムで受講者が終了時に自力でできるようになってほしい到達目標（例：自社ブランドの戦略立案、新規事業コンセプト検証、DX・SNS発信の実践）を教えてください。
  2. 対象者（部門・経験年数・想定人数）と、確保できる期間・回数（例：全6回・隔週90分、3ヶ月完結）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. 研修の題材として使うテーマ（自社既存ブランド／新規事業案／架空ケース）と、経営層への中間・最終発表の有無を教えてください。
  4. 社内講師（または人間ファシリテーター）の体制や、受講者の業務負荷で配慮すべき制約はありますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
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

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: capability-curriculum-design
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
- Does not conduct live classroom instruction or issue accredited academic degrees.
- Does not recommend specific external training companies or LMS software.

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
1. Applied-practice ratio: Syllabus must emphasize active exercises on real company themes rather than lecture-only sessions.
2. Human-delivery note: Must explicitly state live instruction stays human-led.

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
- **1.0.1 (2026-12-28)**: noted that C15 shares Stage 1 entry `marketing-capability-maturity-assessment` with C14 (W6-V2-001); synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
