---
name: marketing-organization-operating-model-design
legacy_id: marketing-organization-operating-model-design
version: "1.0.2"
description: "Designs an in-house marketing operating model covering structure options, role boundaries, decision rights, cross-functional interfaces (sales, product, research, executives), and investment-based budget governance in copy-pasteable Japanese Markdown."
---

# Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)

## F1 Header block
- **Skill**: Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)
- **Canonical slug**: `marketing-organization-operating-model-design`
- **Version**: `1.0.1`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 2)
- **Target user**: Japanese in-house marketing heads, division directors, corporate planning teams, and executives launching or restructuring a marketing department.
- **Core deliverable**: Turn an ad-hoc or newly formed marketing team into a clear, decision-capable organization with explicit interfaces and investment discipline.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Formal organizational restructuring, reporting-line announcements, hiring approvals, and inter-departmental political agreements are human executive responsibilities; this skill designs the operating model options, role matrix, and governance proposal.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)** (`marketing-organization-operating-model-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Designs an in-house marketing operating model covering structure options, role boundaries, decision rights, cross-functional interfaces (sales, product, research, executives),...):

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
  1. 今回設計したい組織の範囲（全社横串／事業部内／ブランド単位）と、想定人数（現行および1年後の目安）を教えてください。
  2. 組織形態で悩んでいる点（例：機能別かブランド別か、営業部との役割境界、制作受託化からの脱却）は何ですか？（わからない・未調査（仮置きで進む）でも可）
  3. マーケティング予算の位置づけは現在どうなっていますか？（例：販管費のコスト扱い／事業投資としてROI説明が求められる）
  4. 意思決定で最も滞る相手（経営陣／営業／製品開発／外部パートナー）はどこですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 6 copy-pasteable Japanese Markdown sections:
1. **組織設計方針＆構造オプション比較（2〜3案）**:
   - 表形式（案：機能別／ブランド・事業別／ハイブリッド横串型 × 適する条件 × 強み × 詰まりやすい弱み × 推奨度）。
   - 推奨案の選定根拠を現在の人数・成熟度から明示。
2. **中核役割と意思決定権限マトリクス（役割境界表）**:
   - 戦略・顧客調査・ブランド統制・施策企画・営業連携・効果検証の各領域について「主担当」「承認者」「相談先」「やらないこと（他部門へ戻す業務）」を整理。
3. **隣接部門インターフェース設計（営業・製品開発・調査・経営）**:
   - 部門ごとに「マーケが渡す成果物」「相手から受け取る情報」「定例同期のリズム」「揉めやすい境界の裁定ルール」を定義。
4. **「コストから投資へ」予算ガバナンス設計**:
   - 経営層に対してマーケティング費を「維持コスト」ではなく「成長投資」として説明する配分枠（基盤維持／検証投資／拡大投資）と、四半期ごとの見直し基準。
5. **段階的移行プラン（0〜90日／3〜6ヶ月／6〜12ヶ月）**: 既存業務を止めずに新体制へ移るための移行ステップと、経営・他部門への合意形成手順。
6. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `brand-management-role-and-process-design`・`rapid-daci-decision-roles`・`boss-agreement-kit`・`sales-marketing-handoff-alignment` への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `marketing-capability-maturity-assessment`, `corporate-marketing-intake`, `solo-marketer-capacity-triage`, `mckinsey-7s`
- **Outbound to**: `brand-management-role-and-process-design`, `sales-marketing-handoff-alignment`, `rapid-daci-decision-roles`, `boss-agreement-kit`, `corporate-slide-deck-architecture-and-design`, `marketer-development-plan`, `marketing-leader-advisory-brief`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: marketing-organization-operating-model-design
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
- Does not draft employment contracts, labor union filings, or statutory corporate governance bylaws.
- Does not mandate headcount additions when budget is frozen (always provide a current-headcount realistic mode).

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
1. Request-desk escape test: Must explicitly define what ad-hoc requests marketing declines or routes back to sales/business units.
2. Zero-hiring mode: Works even when headcount cannot increase this fiscal year.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/marketing-organization-operating-model-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Gather scope, headcount, structural pain points, budget posture, and key decision bottlenecks (max 4 questions with skip cue).
2. Compare 2-3 realistic structural models tailored to current headcount and maturity level.
3. Define explicit role boundaries including 'what marketing stops doing' to prevent becoming an internal print/request desk.
4. Specify concrete handoff interfaces with Sales, Product/R&D, Research, and Executive Leadership.
5. Frame budget governance around investment tiers (core/test/scale) and build a 12-month phased rollout plan.
6. Output Assumption Ledger and handoff contracts.

## Elements
- 組織構造オプション比較表＋推奨案
- 中核役割・意思決定権限マトリクス（やらないこと明記）
- 隣接部門インターフェース設計（営業・製品・調査・経営）
- 投資型マーケティング予算ガバナンス設計
- 段階的移行プラン（90日／半期／1年）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
