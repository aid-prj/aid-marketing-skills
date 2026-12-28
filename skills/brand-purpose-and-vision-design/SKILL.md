---
name: brand-purpose-and-vision-design
legacy_id: brand-purpose-and-vision-design
version: "1.0.2"
description: "Reinterprets an organization's past heritage, present buried strengths, future societal/customer aspiration, and stakeholder recognition to draft 3 differentiated Brand Purpose and Vision options in plain Japanese Markdown with Provisional Estimate Mode fallback."
---

# Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)

## F1 Header block
- **Skill**: Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)
- **Canonical slug**: `brand-purpose-and-vision-design`
- **Version**: `1.0.1`
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 2a) / C2 Corporate Branch
- **Target user**: Japanese in-house corporate marketers, brand leads, corporate planning teams, and executive sponsors.
- **Core deliverable**: Articulate a credible, distinctive, decision-ready Brand Purpose and Vision grounded in organizational heritage, real strengths, and stakeholder value.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Executive interviews require a trusted human interviewer, and final approval of corporate/brand purpose wording is strictly an executive human decision; this skill provides structured reinterpretation, candidate options, and decision trade-offs.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)** (`brand-purpose-and-vision-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Reinterprets an organization's past heritage, present buried strengths, future societal/customer aspiration, and stakeholder recognition to draft 3 differentiated Brand Purpose...):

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
  1. 自社（または対象ブランド）の創業の原点・これまで顧客から感謝されてきた強み（過去・現在）を、思いつく範囲で教えてください。
  2. 3〜5年後に「社会や顧客にとってこういう存在でありたい」という未来像や、経営陣が気にかけている変化はありますか？（わからない・未調査（仮置きで進む）でも可）
  3. このパーパス・ビジョンで最も心を動かしたい相手は誰ですか？（例：全社員、主要顧客、採用候補者、取引先）
  4. 既存の理念・社是・ブランド定義（Brand Holotype Model 等）で残すべき要素や、変えたい違和感はありますか？
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **過去・現在・未来の再解釈シート（資源棚卸し）**:
   - 4軸整理表：(a) 過去の原点・受け継ぐ資産、(b) 現在の埋もれた強み・顧客からの実評価、(c) 未来の社会・市場変化と果たすべき役割、(d) ステークホルダー認知（顧客・社員・取引先・社会が自社に期待する意味）。
2. **パーパス／ビジョン候補3案（対比テーブル＋推奨1案）**:
   - 各案について「パーパス一文案」「3〜5年ビジョン案」「核となる独自性」「日々の業務判断で何を捨てるか（トレードオフ）」「強みと懸念点」を対比。
   - 推奨1案の選定理由を、固有性・現実根拠・現場での語りやすさの3点で明示。
3. **ステークホルダー別意味づけマップ**: 顧客・社員・管理職・採用候補者それぞれにとって、推奨案が何を約束し、どう翻訳されるかを表で整理。
4. **経営層・現場の合意論点リスト**: 役員会や部門長会議で人間が議論し決定すべき論点（3〜5項目）と、合意形成時の確認質問。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `purpose-statement-validity-check`（妥当性検証ゲート）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `internal-brand-alignment-diagnosis`, `corporate-marketing-intake`, `brand-holotype`, `brand-ideals`, `purpose-statement-validity-check`
- **Outbound to**: `purpose-statement-validity-check`, `stakeholder-workshop-design-kit`, `employee-narrative-interview-and-credo`, `boss-agreement-kit`, `brand-holotype`, `employer-brand-and-recruiting-story`
- **Revision loop stop rule**: Limit revision loops with `purpose-statement-validity-check` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brand-purpose-and-vision-design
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
- Does not finalize or legally register corporate philosophy without executive sign-off.
- Does not write external ad taglines or campaign copy (route to tagline or C5 copy skills after purpose validation).
- Does not fabricate company history or founder quotes.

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
1. Hollow-slogan prevention: Every option must include an explicit behavioral trade-off ('何をやらないか').
2. Thin-input fallback: Works with only a 2-sentence company summary and skip cue, tagging assumptions clearly.
3. Brand Holotype Model compliance: Any reference to the brand definition framework must be written in full as Brand Holotype Model.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brand-purpose-and-vision-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Collect past/present/future context and target stakeholders via max 4 plain-Japanese questions with skip cue.
2. Build the Past-Present-Future-Stakeholder reinterpretation table, marking missing heritage or customer facts as 【仮値・本人感覚】.
3. Draft 3 genuinely distinct Purpose + Vision options (e.g., Customer-Transformation lens, Societal-Role lens, Craft/Capability lens) so executives can debate real strategic choices rather than cosmetic word swaps.
4. Define explicit 'what we will NOT do' decision boundaries for each option to prevent hollow slogans.
5. Map stakeholder meaning and executive discussion points, then package the Assumption Ledger and handoff to purpose-statement-validity-check.

## Elements
- 過去・現在・未来の再解釈シート
- パーパス／ビジョン候補3案の対比テーブル＋推奨1案
- ステークホルダー別意味づけマップ
- 経営層・現場の合意論点リスト（人間決裁項目）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
