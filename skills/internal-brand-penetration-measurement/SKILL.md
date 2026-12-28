---
name: internal-brand-penetration-measurement
legacy_id: internal-brand-penetration-measurement
version: "1.0.1"
description: "Designs an internal brand penetration measurement system built on the Empathy x Action 2x2 State Grid, including a 5-to-10-minute anonymous employee pulse survey, segment readout template, quarterly action rules, and outer-brand alignment handoff."
---

# Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)

## F1 Header block
- **Skill**: Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)
- **Canonical slug**: `internal-brand-penetration-measurement`
- **Version**: `1.0.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 6)
- **Target user**: Japanese in-house corporate marketers, brand managers, corporate planning leads, and HR analytics partners.
- **Core deliverable**: Measure whether internal brand alignment is actually shifting employee empathy and daily behavior, and connect results to quarterly management decisions and external brand consistency.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Survey administration, anonymity governance, sensitive department feedback sessions, and executive follow-up commitments must be managed by people inside the organization; this skill provides the KPI design, questionnaire, and readout/decision templates.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Internal Brand Penetration Measurement (社内ブランド浸透度測定・共感×行動グリッド設計)** (`internal-brand-penetration-measurement`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Designs an internal brand penetration measurement system built on the Empathy x Action 2x2 State Grid, including a 5-to-10-minute anonymous employee pulse survey, segment...):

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
  1. 今回の測定で確認したい最重要テーマ（例：パーパスの理解、共感、業務での実践、部門間ギャップ）は何ですか？
  2. 対象社員数と、実施可能な頻度（例：半期ごとの本調査＋四半期の簡易パルス）を教えてください。（わからない・未調査（仮置きで進む）でも可）
  3. すでに既存の従業員サーベイ（ES調査等）がある場合、そこに3〜5問相乗りする形と単独実施のどちらが現実的ですか？
  4. 測定結果を誰に報告し、アウターブランディング（C2/C5）や施策見直し（C11）とどう連携させたいですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **浸透KPI設計＆「共感×行動」4象限診断グリッド**:
   - 2軸（共感度：高い／低い × 行動実践度：高い／低い）で社内状態を4分類：
     - **推進層（高共感×高行動）**: 事例発信・エバンジェリスト候補。
     - **予備軍（高共感×低行動）**: 業務KPIや仕組みの壁を取り除く優先層。
     - **形式実践層（低共感×高行動）**: 義務感・疲弊リスク。背景の意味づけ対話が必要。
     - **未接続層（低共感×低行動）**: 接点設計と管理職翻訳から再構築。
   - 各象限の比率推移を主要KPIに設定し、単なる「認知率」偏重を防ぐ。
2. **匿名社員アンケート設問セット（5〜10分完結・10〜12問）**:
   - 認知・理解（2問）、共感・納得（3問）、日常行動・判断活用（3問）、阻害要因・自由記述（2〜4問）の5段階評価＋選択式設計。既存ES調査への相乗り用「短縮3問版」も併記。
3. **部門・役職別セグメント集計＆読み解きテンプレート**:
   - 個人特定を防ぐ最小集計単位（例：n=5未満は非表示）ルールと、部門差を「犯人捜し」にせず構造課題として報告する読み解き枠。
4. **四半期レビュー＆次アクション判定基準**:
   - スコア変化に応じた「継続／施策修正／前提見直し」の分岐ルールと、社員への結果フィードバック（言いっぱなし防止）手順。
5. **アウターブランディング整合チェックリスト＆仮置き前提台帳**: 社内の語りと社外の発信（C2 `brand-holotype` / C5・C6）に矛盾がないか点検する5項目と、C11（`presenting-results` 等）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `purpose-penetration-program-design`, `employee-narrative-interview-and-credo`, `internal-brand-alignment-diagnosis`
- **Outbound to**: `brand-holotype`, `presenting-results`, `one-page-memo`, `corporate-slide-deck-architecture-and-design`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: internal-brand-penetration-measurement
- version: 1.0.0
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
- Does not collect or process personally identifiable employee survey responses.
- Does not recommend specific survey SaaS vendors (use generic anonymous form/survey mechanisms).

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
1. Anonymity guard: Must enforce minimum cell size (e.g., n>=5) so small teams cannot be deanonymized.
2. Piggyback option: Must provide a 3-question compact version when standalone surveys face survey fatigue.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/internal-brand-penetration-measurement/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Clarify measurement focus, headcount/cadence, standalone vs. piggyback option, and reporting audience (max 4 questions with skip cue).
2. Define the Empathy x Action 2x2 State Grid KPIs and guardrails against vanity awareness-only metrics.
3. Draft both the full 10-12 question anonymous survey and the 3-question ES-survey piggyback version.
4. Specify anonymity thresholds, segment readout structure, and quarterly decision rules.
5. Include the Inner-Outer Brand Consistency checklist, Assumption Ledger, and handoff to C2/C11.

## Elements
- 浸透KPI設計＆「共感×行動」4象限診断グリッド
- 匿名社員アンケート設問セット（本調査版＋3問相乗り版）
- 部門・役職別セグメント読み解きテンプレート（匿名保護ルール付き）
- 四半期レビュー＆次アクション判定基準
- アウターブランディング整合チェックリスト＆仮置き前提台帳

## Changelog
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
