---
name: employer-brand-and-recruiting-story
legacy_id: employer-brand-and-recruiting-story
version: "1.0.2"
description: "Equips corporate marketing and HR teams to build empathy-based recruiting stories by connecting brand purpose, internal resources, and honest candidate value into recruiting message and experience prototypes in Japanese Markdown."
---

# Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)

## F1 Header block
- **Skill**: Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)
- **Canonical slug**: `employer-brand-and-recruiting-story`
- **Version**: `1.0.1`
- **Chain home**: C15: Marketing Capability Building and Training Program Design (Stage 4a) / C13-HR Bridge
- **Target user**: Japanese in-house corporate marketers, recruiting PR leads, HR/employer-branding teams, and internal training participants.
- **Core deliverable**: Help companies attract candidates who genuinely resonate with their purpose and work reality rather than competing purely on generic job-board slogans.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Live candidate interviews, hiring decisions, compensation offers, and authentic employee storytelling sessions are human work; this skill structures the employer brand story, candidate-journey map, and message prototypes.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Employer Brand and Recruiting Story (共感採用ブランディング・採用ストーリー設計モジュール)** (`employer-brand-and-recruiting-story`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Equips corporate marketing and HR teams to build empathy-based recruiting stories by connecting brand purpose, internal resources, and honest candidate value into recruiting...):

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
  1. 今回の採用ターゲット（職種・経験層：新卒／中途／専門職）と、現在の採用課題（例：応募が集まらない、入社後のカルチャーギャップ）を教えてください。
  2. 自社ならではの誇れる強み・仕事の面白さ（および正直に伝えるべき厳しさ・未整備な点）は何ですか？（わからない・未調査（仮置きで進む）でも可）
  3. 自社のパーパス・ビジョンと採用メッセージをどう結びつけたいですか？
  4. 最初に改善・試作したい採用接点（例：採用サイト文面、社員インタビュー記事、会社説明会スライド、スカウト文面）はどこですか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **採用パーパス＆自社資源の再発見シート**:
   - 「自社で働く意味（目的）」「他社にない経験資産」「正直に開示すべきリアルな課題（ミスマッチ防止）」の3軸を整理。
2. **共感採用ターゲット像（価値観ベース）**:
   - スペック一覧ではなく「どんな課題意識・成長志向・働き方の価値観を持つ人が自社で活躍し幸せになれるか（および合わない人の特徴）」を明確化。
3. **採用ストーリー設計＆接点別メッセージプロトタイプ**:
   - 認知 -> 興味 -> 応募検討 -> 面接 -> 内定承諾の5接点ごとに「候補者の不安」「伝えるべき事実とストーリー」「すぐ試せる文面プロトタイプ（採用ページ見出し・スカウト導入・面接官の語り出し）」。
4. **社内チーム実践ワークショップ課題（研修モジュール兼用）**: マーケ・人事・現場社員が合同で90分で自社採用ストーリーを磨き上げるミニ演習手順。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `employee-narrative-interview-and-credo`・`corporate-slide-deck-architecture-and-design`（採用説明資料化）・`sns-pr-program-design` への引き継ぎブロック。会社説明会スライド等の採用スライドを出力する場合は、配布前に必須ゲートとして `slide-quality-review-simulator-ja`（`合格`まで修正）と `readable-slide-design-check` を実行する。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `capability-curriculum-design`, `brand-purpose-and-vision-design`, `employee-narrative-interview-and-credo`
- **Outbound to**: `corporate-slide-deck-architecture-and-design`, `slide-quality-review-simulator-ja` (mandatory pre-delivery gate for recruiting slides), `readable-slide-design-check`, `sns-pr-program-design`, `employee-narrative-interview-and-credo`, `one-page-memo`
- **Revision loop stop rule**: Limit revision loops with `employee-narrative-interview-and-credo` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: employer-brand-and-recruiting-story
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
- Does not draft legally binding job offers, labor terms, or statutory recruiting compliance notices.
- Does not fabricate employee testimonials or exaggerate working conditions.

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
1. Honesty check: Must include realistic workplace challenges alongside strengths to avoid bait-and-switch employer branding.
2. Tool-neutral check: Zero named recruiting platforms or ATS vendors.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/employer-brand-and-recruiting-story/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Collect target candidate segment, recruiting pain points, honest internal strengths/realities, and priority touchpoints (max 4 questions with skip cue).
2. Connect brand purpose to real workplace value, explicitly pairing strengths with honest challenges to prevent post-hire mismatch.
3. Define value-based candidate fit and misfit criteria.
4. Build the 5-stage candidate-journey story and copy-pasteable message prototypes.
5. Attach a 90-minute cross-functional practice mini-module, Assumption Ledger, and outbound handoff.

## Elements
- 採用パーパス＆自社資源の再発見シート（リアルな課題開示含む）
- 価値観ベースの採用ターゲット像（合う人／合わない人）
- 5接点採用ストーリー＆文面プロトタイプ
- 社内合同ミニ演習手順（90分）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.2 (2026-12-28)**: wired `slide-quality-review-simulator-ja` as a mandatory pre-delivery quality gate whenever producing recruiting or company-briefing slides.
- **1.0.1 (2026-12-28)**: added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
