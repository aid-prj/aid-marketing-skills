---
name: marketing-leader-advisory-brief
legacy_id: marketing-leader-advisory-brief
version: "1.0.1"
description: "Prepares a structured executive sounding-board and second-opinion brief for newly appointed or stretched marketing leaders, framing tough decisions, options with trade-offs, blind-spot checklists, and confidential dialogue questions in Japanese Markdown."
---

# Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)

## F1 Header block
- **Skill**: Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)
- **Canonical slug**: `marketing-leader-advisory-brief`
- **Version**: `1.0.0`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 4)
- **Target user**: Newly appointed marketing heads, solo senior marketers, brand directors, and executives seeking an independent second opinion on their marketing organization.
- **Core deliverable**: Give marketing heads a sharp, objective thinking partner brief before high-stakes executive meetings, org changes, or external advisor conversations.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Confidential executive mentoring, political judgment, and trusted peer/advisor dialogue rely on human experience and interpersonal trust; this skill prepares the structured decision memo, option trade-offs, blind-spot checks, and discussion questions.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)** (`marketing-leader-advisory-brief`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Prepares a structured executive sounding-board and second-opinion brief for newly appointed or stretched marketing leaders, framing tough decisions, options with trade-offs,...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. いま最も判断に迷っている経営・組織・戦略上の論点（1〜2件）を、率直な言葉で教えてください。
  2. この判断に影響する制約（期限、予算、社内力学、前任者からの引き継ぎ事情など）は何ですか？（わからない・未調査（仮置きで進む）でも可）
  3. 現在ご自身の中で検討している選択肢（A案／B案など）や、逆に「これは避けたい」という懸念はありますか？
  4. このブリーフをどの場で使いますか？（例：自分自身の思考整理、社外メンター／顧問との壁打ち、役員への1on1事前相談）
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **意思決定フレーミング（論点の1枚要約）**:
   - 何をいつまでに決めるか、誰が決裁者か、決めなかった場合のコスト（現状維持リスク）、成功・失敗を分ける最重要変数。
2. **選択肢とトレードオフ比較表（A案／B案／C案）**:
   - 各案について「狙い」「短期成果 vs 中長期資産のバランス」「必要な経営支援」「最大の弱点・失敗シナリオ」「撤退・軌道修正ライン」を感情を排して対比。
3. **責任者の盲点・セカンドオピニオン点検チェックリスト（7問）**:
   - よくある陥穽（例：手段の目的化、現場負荷の見落とし、短期売上圧力への過度な迎合、外部パートナー任せのブラックボックス化、社内合意なき正論突破）を自己点検できる鋭い問い。
4. **壁打ち・役員対話用の質問セット（5〜7問）**:
   - 経営陣・社外メンター・隣接部門長との対話で、本音と前提のズレを引き出す具体的な問いかけスクリプト。
5. **90日初動メモ＆仮置き前提台帳（Assumption Ledger）**: 判断確定後に最初の2週間で打つ3手と、`one-page-memo`・`boss-agreement-kit`・`corporate-managing-up-and-alignment` への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `marketing-capability-maturity-assessment`, `marketing-organization-operating-model-design`, `brand-management-role-and-process-design`, `corporate-marketing-intake`
- **Outbound to**: `one-page-memo`, `boss-agreement-kit`, `corporate-managing-up-and-alignment`, `decision-journal-and-kill-criteria`, `corporate-slide-deck-architecture-and-design`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: marketing-leader-advisory-brief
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
- Does not substitute for confidential human executive coaching, legal counsel, or HR disciplinary advice.
- Does not take sides blindly without surfacing counterarguments and failure modes.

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
1. Non-sycophancy test: Must surface genuine risks and counterarguments even when the user already favors Option A.
2. Human-dialogue boundary: Explicitly positions the output as preparation for human judgment and sounding-board conversations.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/marketing-leader-advisory-brief/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Capture the leader's core dilemma, constraints, candidate options, and intended dialogue forum (max 4 questions with skip cue).
2. Reframe the dilemma into a crisp decision statement separating symptoms from root trade-offs.
3. Build an honest 2-to-3 option comparison table including the cost of inaction and explicit kill/pivot triggers.
4. Run a 7-point second-opinion blind-spot check tailored to Japanese corporate marketing leadership.
5. Draft high-leverage questions for the leader's human sounding-board or executive 1-on-1, then append Assumption Ledger and handoff.

## Elements
- 意思決定フレーミング（1枚要約＋現状維持コスト）
- 選択肢とトレードオフ比較表（撤退ライン付き）
- 責任者の盲点・セカンドオピニオン点検7問
- 壁打ち・役員対話用の質問スクリプト
- 90日初動メモ＆仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
