---
name: brief-response-proposal-practice
legacy_id: brief-response-proposal-practice
version: "1.0.2"
description: "Provides a hands-on practice kit for writing crystal-clear 1-page marketing briefs and rigorously evaluating/refining strategic proposal responses using a structured Brief Rubric, Proposal Critique Scorecard, and Red-Team Drills in Japanese Markdown."
---

# Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)

## F1 Header block
- **Skill**: Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)
- **Canonical slug**: `brief-response-proposal-practice`
- **Version**: `1.0.1`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 4d)
- **Target user**: Japanese in-house marketers, brand managers, marketing team leads, and training cohorts practicing briefing and proposal review.
- **Core deliverable**: Build repeatable muscle memory for writing unambiguous marketing briefs and giving sharp, constructive, logic-based feedback on proposals.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live pitch evaluations, vendor selection decisions, and real-time feedback meetings with partners or junior staff stay human-led; this skill provides the rubrics, practice drills, and red-team critique templates.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brief Response and Proposal Practice (マーケティング・ブリーフ作成＆提案評価実践ドリル)** (`brief-response-proposal-practice`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Provides a hands-on practice kit for writing crystal-clear 1-page marketing briefs and rigorously evaluating/refining strategic proposal responses using a structured Brief...):

1. **Verified ideal-customer fit and disqualification criteria**: Historical CRM win-loss and delivery-margin records showing which account profiles succeed versus churn or overrun scope (last 4 quarters).
2. **Actual buyer inquiry, RFP, or negotiation facts**: Documented buyer requirements, stated budget/timeline, decision-maker roles, and written objections from the active deal or recent deals (current deal / last 90 days).
3. **Confirmed delivery capacity, scope boundaries, and floor terms**: Verified team bandwidth, minimum acceptable price/margin, and non-negotiable legal or SLA terms (dated within 60 days).
4. **Sales-to-marketing handoff and SLA baseline**: Measured lead response time, qualification conversion rate, and pipeline-stage definitions across teams (last 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM win-loss fit review, deal/objection fact-base check, and internal capacity/floor-terms confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 今回練習したい（または改善したい）案件テーマ（例：新商品プロモーション、ブランド刷新、SNS施策、調査委託）を教えてください。
  2. 重視したい練習はどちらですか？（(a) 社内から出すブリーフ作成力の強化／(b) 外部・社内から上がってきた提案の評価・赤入れ力強化／(c) 両方）
  3. 手元に実際のブリーフ案や提案メモはありますか？（ない場合は演習用の仮案件でドリルを作成します。わからない・未調査（仮置きで進む）でも可）
  4. 提案評価でよく起きる悩み（例：好き嫌い議論になる、綺麗だが成果根拠が薄い案を通してしまう）はありますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **1枚完結マーケティング・ブリーフ標準テンプレート（必須7項目）**:
   - (1) 解きたい事業課題、(2) 動かしたいターゲットと現状の壁、(3) 狙う知覚・行動変化、(4) 守るべきブランド約束（Brand Holotype Model 要旨）、(5) 成功判定基準と計測方法、(6) 予算・期限・制約条件（NG事項）、(7) 決裁者・承認スケジュール。
2. **ブリーフ品質自己採点ルーブリック（合格／要修正／保留）**:
   - 曖昧ブリーフの典型欠陥（「ターゲットが広すぎる」「手段を先に指定している」「成功基準がない」）を5項目で即検出するチェック表。
3. **提案書クリティーク・スコアカード（好み排除の6軸評価）**:
   - 表形式（評価軸：課題理解の深さ／戦略の一貫性／顧客証拠の妥当性／ブランド整合性／実行現実性／計測・撤退設計 × 判定 × 具体的な差し戻し質問）。
4. **実践レッドチーム演習ドリル（45分ミニ演習）**:
   - よくある「見栄えは良いが中身が薄い提案」に対し、受講者が15分で3つの鋭い質問と改善指示（残す点／削る点／補う根拠）を書く演習キット＋模範講評。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 実務提案を経営合意資料へ仕上げる場合は `one-page-memo`・`corporate-slide-deck-architecture-and-design`・`readable-slide-design-check` へ渡す引き継ぎブロック。 提案スライドを書き出す・提出する場合は、必須ゲートとして `slide-quality-review-simulator-ja`（`合格`になるまで修正ループ）および `readable-slide-design-check` を通過させる。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `agency-upstream-capability-curriculum`, `capability-curriculum-design`, `account-planning`, `brand-management-skill-transfer-plan`
- **Outbound to**: `one-page-memo`, `corporate-slide-deck-architecture-and-design`, `slide-quality-review-simulator-ja` (mandatory pre-delivery gate for proposal decks), `readable-slide-design-check`, `boss-agreement-kit`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brief-response-proposal-practice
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
- Does not make final commercial vendor awards or evaluate pricing bids legally.
- Does not use confidential third-party agency decks without user sanitization.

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
1. No-taste-critique test: Scorecard must evaluate strategy logic and evidence rather than subjective aesthetics.
2. Plain-Japanese verdict check: Uses 合格 / 要修正 / 保留 in main text.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brief-response-proposal-practice/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Capture practice scenario, focus mode (briefing / evaluation / both), existing draft if any, and typical evaluation pitfalls (max 4 questions with skip cue).
2. Provide the 7-field 1-page marketing brief template and run (or supply) the 5-point Brief Quality Rubric.
3. Build the 6-axis Proposal Critique Scorecard replacing subjective taste with logical and evidence-based checks.
4. Construct a 45-minute Red-Team Critique Drill with a clearly labeled sample weak proposal and model constructive feedback.
5. Append Assumption Ledger and outbound handoff contract.

## Elements
- 1枚完結マーケティング・ブリーフ標準テンプレート（7項目）
- ブリーフ品質自己採点ルーブリック（合格／要修正／保留）
- 提案書クリティーク・スコアカード（6軸）
- 45分レッドチーム実践演習ドリル＋模範講評
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.2 (2026-12-28)**: wired `slide-quality-review-simulator-ja` as a mandatory pre-delivery quality gate for all proposal deck deliverables.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
