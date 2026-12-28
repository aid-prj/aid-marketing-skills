---
name: internal-brand-alignment-diagnosis
legacy_id: internal-brand-alignment-diagnosis
version: "1.0.2"
description: "Diagnoses gaps between stated brand purpose, department missions, management signals, and daily employee behavior for Japanese corporate marketers. Produces an Alignment Gap Map, Department Misalignment Table, and Top-3 Intervention Shortlist in copy-pasteable Japanese Markdown with Provisional Estimate Mode fallback."
---

# Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)

## F1 Header block
- **Skill**: Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)
- **Canonical slug**: `internal-brand-alignment-diagnosis`
- **Version**: `1.0.1`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 1)
- **Target user**: Japanese in-house corporate marketers, brand managers, corporate communications leads, and HR/planning partners.
- **Core deliverable**: Identify exactly where and why stated brand philosophy breaks down across departments and daily work, and prioritize the top 3 internal alignment interventions.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live employee interviews, confidential 1-on-1 listening, and HR evaluation policy changes must be led by trusted people inside the organization; this skill builds the diagnostic structure, hypothesis map, and decision brief.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Internal Brand Alignment Diagnosis (社内ブランド整合・理念浸透ギャップ診断)** (`internal-brand-alignment-diagnosis`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnoses gaps between stated brand purpose, department missions, management signals, and daily employee behavior for Japanese corporate marketers. Produces an Alignment Gap...):

1. **Primary brand-perception or tracking metrics**: Dated customer/market survey, brand-lift study, share-of-search series, or qualitative brand audit (dated within 12 months).
2. **Behavioral penetration and repeat-purchase data**: Verified buyer penetration, purchase frequency, retention, or brand-switching records from CRM or panel data (last 4 quarters).
3. **Category entry points and competitive mental-availability benchmarks**: Evidence of the buying situations in which the brand and top rivals are recalled or chosen (dated within 12 months).
4. **Distinctive brand asset inventory and usage record**: Current audit of logos, colors, taglines, sonic/visual cues, and how consistently they appear across live touchpoints (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (brand-tracking or share-of-search pull, CRM/panel penetration analysis, and category entry point / distinctive-asset audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 現在掲げている企業理念・ブランドパーパス（または仮案）と、社内で起きている具体的な違和感（例：部門ごとにブランドの説明が違う、現場が自分事化できていない）を教えてください。
  2. 特にズレが大きいと感じる主要部門（例：営業、開発、CS、店舗、管理部門）はどこですか？（わからない・未調査（仮置きで進む）でも可）
  3. 直近1年以内の社員アンケートや経営会議での指摘など、手元にある事実はありますか？（ない場合は仮置きで進めます）
  4. 今回の診断結果を誰に共有し、どの判断につなげたいですか？（例：役員会での施策予算承認、部門長合意）
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **エグゼクティブ要約（60秒サマリー）**: 最も深刻なズレの起点（理念・部門翻訳・評価運用・日常接点のどこで断絶しているか）と、最初に着手すべき優先施策トップ3を明記。
2. **4層整合ギャップ診断マップ（Alignment Gap Map）**:
   - 表形式（層／理想の状態／現在の実態／ズレの根本要因／根拠区分：確定事実 or `【仮値・本人感覚】`／深刻度：高・中・低）
   - 対象4層：(1) 経営の掲げるパーパス・理念、(2) 部門ミッションとKPI、(3) 管理職の翻訳と評価・称賛シグナル、(4) 現場の日次業務と顧客接点。
3. **部門別ズレ要因テーブル**: 主要部門ごとに「自社ブランドをどう語っているか（現状）」「本来接続すべき価値」「現場の阻害要因（KPI衝突・時間不足・言葉の抽象度）」を整理。
4. **優先介入ショートリスト（上位3施策）**: 各施策について「対象層」「狙う行動変化」「30日以内の初手」「人間が担う合意・対話ステップ」「想定リスクと回避策」を記載。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 未確認項目・確認担当・確認手段（例：部門長15分ヒアリング）・判断への影響度を一覧化し、次スキル（`brand-purpose-and-vision-design` または `stakeholder-workshop-design-kit`）への引き継ぎブロックを出力。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `front-door-triage`, `corporate-marketing-intake`, `brand-ideals`
- **Outbound to**: `brand-purpose-and-vision-design`, `stakeholder-workshop-design-kit`, `purpose-penetration-program-design`, `corporate-managing-up-and-alignment`, `one-page-memo`, `internal-brand-penetration-measurement`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: internal-brand-alignment-diagnosis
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
- Does not conduct live employee interviews or run live facilitation sessions.
- Does not redesign statutory HR compensation or labor regulations.
- Does not replace external brand positioning work (route external brand definition to Brand Holotype Model via brand-holotype).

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
1. Thin-input test: User provides only '理念が現場に浸透していない、営業と開発で言うことが違う' and selects skip cue -> must produce a full provisional Alignment Gap Map with 【仮値・本人感覚】 tags and zero hard stops.
2. KPI-conflict test: When sales quota conflicts with brand promise, diagnosis must surface the Layer 2/3 structural conflict rather than prescribing poster campaigns.
3. Hygiene test: Zero agency names, zero AI/vendor names, zero em dashes, plain-Japanese headings.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/internal-brand-alignment-diagnosis/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Run starter intake (max 4 plain-Japanese questions with skip cue) or inherit context from corporate-marketing-intake.
2. Separate confirmed organizational facts from provisional estimates and tag every unverified observation with 【仮値・本人感覚】.
3. Map misalignments across the 4 alignment layers (Stated Purpose -> Department Missions/KPIs -> Management Signals -> Daily Behavior).
4. Pinpoint structural friction (e.g., short-term sales KPIs colliding with stated brand promises, abstract wording lacking behavioral examples).
5. Prioritize the top 3 feasible interventions ranked by business impact and organizational readiness.
6. Compile the Assumption Ledger and outbound handoff contract, then run F4/F9 self-checks before delivering Japanese Markdown.

## Elements
- エグゼクティブ要約（断絶の起点＋優先施策トップ3）
- 4層整合ギャップ診断マップ
- 部門別ズレ要因テーブル
- 優先介入ショートリスト（上位3施策＋人間主導ステップ）
- 仮置き前提台帳（Assumption Ledger）
- 次工程ハンドオフブロック

## Changelog
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
