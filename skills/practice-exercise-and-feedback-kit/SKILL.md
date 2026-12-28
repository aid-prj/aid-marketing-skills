---
name: practice-exercise-and-feedback-kit
legacy_id: practice-exercise-and-feedback-kit
version: "1.0.1"
description: "Creates hands-on marketing training exercises, worked model answers, 4-level scoring rubrics, and structured facilitator feedback templates anchored to real corporate brand scenarios in Japanese Markdown."
---

# Practice Exercise and Feedback Kit (実務演習ワーク・模範解答・評価ルーブリック設計キット)

## F1 Header block
- **Skill**: Practice Exercise and Feedback Kit (実務演習ワーク・模範解答・評価ルーブリック設計キット)
- **Canonical slug**: `practice-exercise-and-feedback-kit`
- **Version**: `1.0.1`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 3)
- **Target user**: Japanese in-house marketing managers, internal trainers, and L&D program designers.
- **Core deliverable**: Ensure internal training sessions produce measurable skill gains through realistic exercises, clear grading criteria, and consistent human facilitator feedback.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Delivering live critique with empathy, coaching struggling learners, and adapting pacing in the room stay human facilitator work; this skill builds the worksheets, model answers, rubrics, and feedback templates.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3-4 questions per turn cap**: Ask at most 3 to 4 plain-Japanese questions per turn. Never dump a 10+ field intake form at once.
- **Skip cue on every turn**: Always offer `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Starter intake questions (first turn, max 4)**:
  1. 演習を作りたいテーマ（例：顧客インサイト抽出、Brand Holotype Model 記入、KPIツリー設計、施策企画書1枚まとめ）を教えてください。
  2. 受講者のレベル感（マーケ未経験／基礎習得済み／リーダー層）と、演習に使える時間（例：個人15分＋グループ25分＋講評15分）はどのくらいですか？（わからない・未調査（仮置きで進む）でも可）
  3. 題材は自社実案件・架空ケースのどちらにしますか？また、社内でよくある「典型的なダメ案の癖」はありますか？
  4. 講評・フィードバックを行う人間講師（上長／社内先輩）が採点で迷いやすい点はどこですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **演習設計シート＆受講者配布ワークシート**:
   - 課題設定（状況・制約・必須アウトプット・制限時間）、思考のヒント3点、そのままコピーして使える記入枠。
2. **模範解答例（良い例）vs よくある不十分例（改善例）**:
   - 同じ題材で「なぜ良い例は意思決定に使えるのか」「なぜ不十分例は現場で機能しないのか」を対比解説。架空データはすべて `【仮値・演習用サンプル】` と明記。
3. **4段階評価ルーブリック（採点基準表）**:
   - 表形式（評価観点4〜5項目 × レベル4：自走合格／レベル3：実務適用可／レベル2：要修正／レベル1：前提不足）。誰が採点しても基準がブレない観察可能な行動基準で記述。
4. **人間講師・上長向けフィードバック台本テンプレート**:
   - 受講者の意欲を折らずに本質を突く「良い点の根拠 -> 最重要の1点改善 -> 次の実務で試す一手」の3段講評フォーマットと、よくある質問への回答例。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: 演習結果から見えた弱点を `marketer-development-plan` や次回の `capability-curriculum-design` 改訂へ戻す引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `capability-curriculum-design`, `marketer-development-plan`
- **Outbound to**: `marketer-development-plan`, `capability-curriculum-design`, `presenting-results`, `training-subsidy-document-checklist`
- **Revision loop stop rule**: Limit revision loops with `capability-curriculum-design` and `marketer-development-plan` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: practice-exercise-and-feedback-kit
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
- Does not grade real named employees or store personal training scores.
- Does not use real confidential customer data unless sanitized by the user.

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
1. Contrast-pair check: Must include both a strong worked example and a realistic weak example with exact diagnosis.
2. Rubric objectivity check: Rubric criteria must refer to observable output properties, not vague traits like '熱意がある'.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/practice-exercise-and-feedback-kit/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Gather target skill topic, learner level, exercise duration, case type, and common weak patterns (max 4 questions with skip cue).
2. Write a crisp, time-boxed learner worksheet with zero ambiguity about the required deliverable.
3. Draft a side-by-side Model Answer vs. Common Pitfall Example clearly tagged as sample data.
4. Build an observable 4-level scoring rubric so multiple internal reviewers grade consistently.
5. Provide a constructive 3-step human facilitator feedback script, Assumption Ledger, and handoff block.

## Elements
- 演習設計シート＆受講者配布ワークシート
- 模範解答例 vs よくある不十分例の対比解説
- 4段階評価ルーブリック（観察可能な採点基準）
- 人間講師向け3段フィードバック台本テンプレート
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
