---
name: purpose-penetration-program-design
legacy_id: purpose-penetration-program-design
version: "1.0.1"
description: "Designs a staged internal brand adoption program progressing from Recognition to Empathy, Daily Behavior, and Business Results, including internal touchpoint initiatives, manager 1-on-1 dialogue prompts, and an internal champion plan in Japanese Markdown."
---

# Purpose Penetration Program Design (パーパス・理念浸透プログラム設計)

## F1 Header block
- **Skill**: Purpose Penetration Program Design (パーパス・理念浸透プログラム設計)
- **Canonical slug**: `purpose-penetration-program-design`
- **Version**: `1.0.0`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 5)
- **Target user**: Japanese in-house corporate marketers, brand managers, internal communications leads, and HR/org-development partners.
- **Core deliverable**: Move internal branding beyond one-off announcement posters into sustained behavioral adoption across leadership, managers, and frontline teams.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Dialogue workshops, 1-on-1 coaching, champion mentoring, and HR evaluation/recognition system changes are relationship and organizational work executed by people inside the company; this skill builds the roadmap, touchpoint plan, and manager conversation scripts.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Purpose Penetration Program Design (パーパス・理念浸透プログラム設計)** (`purpose-penetration-program-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Designs a staged internal brand adoption program progressing from Recognition to Empathy, Daily Behavior, and Business Results, including internal touchpoint initiatives,...):

1. **Verified organizational history and lived proof points**: Internal leadership/employee interviews, operational records, and customer outcomes showing what the organization demonstrably delivers (dated within 6 months).
2. **Customer and stakeholder perception gap evidence**: External customer feedback, media/review sentiment, or employee survey data showing how the brand is actually perceived versus intended (dated within 12 months).
3. **Category narrative and cultural context audit**: Dated scan of rival brand claims, industry clichés, and relevant market/cultural shifts (dated within 6 months).
4. **Commercial and governance alignment constraints**: Confirmed business objectives, executive sponsors, and non-negotiable brand or regulatory boundaries (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (internal proof-point and employee-narrative interviews, customer perception-gap review, and competitor claim audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 浸透させたいパーパス・クレド（または暫定案）と、現在の浸透段階（未発表／発表直後／発表済みだが形骸化）を教えてください。
  2. 推進に使える期間・体制・現実的な工数（例：マーケ担当1名＋各部門キーマン、半期計画）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. 社内で日常的に動いている既存接点（例：全社朝礼、社内報、定例会議、1on1、オンボーディング）には何がありますか？
  4. 浸透の妨げになりそうな最大の壁（例：管理職の多忙、業績KPIとの分断、過去施策への諦め感）は何ですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 6 copy-pasteable Japanese Markdown sections:
1. **4段階浸透ロードマップ（認知 -> 共感 -> 日常行動 -> 事業成果）**:
   - 表形式（フェーズ／期間目安／到達状態／主要施策／オーナー／撤退・見直し基準）。
   - 「ポスターを貼って終わり」を防ぐため、既存業務リズム（定例・1on1・採用・顧客提案）への埋め込みを原則とする。
2. **社内接点別施策ポートフォリオ**:
   - 全社接点（経営メッセージ・事例共有）／部門接点（業務振り返り・顧客の声共有）／個人接点（オンボーディング・称賛）ごとに「頻度」「所要工数」「やらないこと（過剰イベント回避）」を設計。
3. **管理職向け1on1・チーム対話プロンプト集**:
   - 多忙な管理職が月1回・10分で使える実践的な問いかけ（例：「今月、自社らしい判断ができた案件は？」「理念と現場KPIがぶつかった場面は？」）と、避けるべき押し付け表現。
4. **社内推進リーダー（エバンジェリスト）運用設計**:
   - 選出基準（役職より現場信頼）、期待役割（月2〜4時間の上限設計）、孤立防止の横連絡会、上長からの公式承認の取り方。
5. **人事評価・オンボーディング接続メモ（人事部門連携用）**: 評価制度を即座に変えられない場合でも、称賛・採用・新入社員導入へ接続する段階的提案。
6. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `internal-brand-penetration-measurement`（測定設計）および `boss-agreement-kit`（役員承認）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `employee-narrative-interview-and-credo`, `internal-brand-alignment-diagnosis`, `stakeholder-workshop-design-kit`
- **Outbound to**: `internal-brand-penetration-measurement`, `boss-agreement-kit`, `corporate-managing-up-and-alignment`, `corporate-slide-deck-architecture-and-design`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: purpose-penetration-program-design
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
- Does not run live 1-on-1 conversations or modify HR payroll/evaluation rules directly.
- Does not recommend specific internal social/chat SaaS products (refer to generic internal communication channels).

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
1. Low-bandwidth test: Works for a solo marketer by embedding into existing meetings rather than inventing heavy events.
2. Anti-poster-only test: Must link Recognition to Empathy and observable Daily Behavior.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/purpose-penetration-program-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Assess current penetration stage, available bandwidth, existing internal rituals, and biggest adoption blockers (max 4 questions with skip cue).
2. Map initiatives across the 4 progression stages (Recognition -> Empathy -> Daily Behavior -> Business Results) with realistic 90-day / 6-month / 12-month milestones.
3. Anchor every initiative to existing company rituals to respect low-bandwidth teams and solo marketers.
4. Write ready-to-use manager 1-on-1 dialogue prompts and champion governance rules with explicit time caps.
5. Add HR/onboarding alignment memo, Assumption Ledger, and handoff to internal-brand-penetration-measurement.

## Elements
- 4段階浸透ロードマップ（90日／半期／通期）
- 社内接点別施策ポートフォリオ（既存業務埋め込み型）
- 管理職向け1on1・チーム対話プロンプト集
- 社内推進リーダー（エバンジェリスト）運用設計
- 人事評価・オンボーディング接続メモ
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
