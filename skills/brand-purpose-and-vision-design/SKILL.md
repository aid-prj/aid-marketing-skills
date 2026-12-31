---
name: brand-purpose-and-vision-design
legacy_id: brand-purpose-and-vision-design
version: "1.1.1"
description: "Reinterprets an organization's past heritage, present buried strengths, future societal/customer aspiration, and stakeholder recognition to draft differentiated Brand Purpose and Vision options supported by the evidence and brief in plain Japanese Markdown with Provisional Estimate Mode fallback. Use when drafting brand purpose or vision options."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
- **Skill**: Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)
- **Canonical slug**: `brand-purpose-and-vision-design`
- **Version**: `1.1.0`
- The `version` field in the front matter is the current one. Use it wherever this file asks for a version, including the metadata block.
- **Chain home**: C13: Internal Brand, Purpose Alignment and Organizational Penetration (Stage 2a) / C2 Corporate Branch
- **Target user**: Japanese in-house corporate marketers, brand leads, corporate planning teams, and executive sponsors.
- **Core deliverable**: Articulate a credible, distinctive, decision-ready Brand Purpose and Vision grounded in organizational heritage, real strengths, and stakeholder value.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Executive interviews require a trusted human interviewer, and final approval of corporate/brand purpose wording is strictly an executive human decision; this skill provides structured reinterpretation, candidate options, and decision trade-offs.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Brand Purpose and Vision Design (ブランドパーパス・ビジョン設計)** (`brand-purpose-and-vision-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **社内ブランド整合診断または現行理念の課題記録**: `internal-brand-alignment-diagnosis` のギャップマップ、または現行理念が機能しない具体事例（直近6か月以内）。
2. **創業史・自社固有の成功／失敗エピソード**: 競合が真似できない自社の意思決定履歴・顧客価値の一次記録（出典明記）。
3. **経営陣の事業戦略・重点領域**: 中期経営計画または役員が確認した今後3〜5年の事業方針（最新版）。
4. **合意形成の承認者とレビュー期限**: パーパス案を最終採択する経営会議・役員の判断基準とスケジュール。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (創業史・過去の重要判断の一次資料確認、経営陣2〜3名への30分ヒアリング、競合3社の公開理念との比較). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **初回の下書き**　入口で困りごとを確認したら、短い回答でも資料を調べ、その場で下書きを進めます。確認済みの相談、続き、緊急時は聞き直しません。
- **Intake research**: use available evidence without further intake questions. Never dump a 10+ field intake form at once.
- **Missing evidence**: For a gap, use the existing skip cue `「わからない・未調査（仮置きで進む）」` so a busy corporate marketer can keep moving without stalling.
- **Intake research**: Resolve the following from the records without another interview.
  1. 自社（または対象ブランド）の創業の原点・これまで顧客から感謝されてきた強み（過去・現在）を、確認できる範囲で整理する。
  2. 3〜5年後に「社会や顧客にとってこういう存在でありたい」という未来像や、経営陣が気にかけている変化を確認する。（わからない・未調査（仮置きで進む）でも可）
  3. このパーパス・ビジョンで最も心を動かしたい相手を確認する。（例：全社員、主要顧客、採用候補者、取引先）
  4. 既存の理念・社是・ブランド定義（Brand Holotype Model 等）で残すべき要素や、変えたい違和感を整理する。
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger**: If the user lacks survey data, executive transcripts, or formal org charts, produce a complete working draft immediately using `【仮値・本人感覚】` tags and attach a **仮置き前提台帳** listing every provisional assumption, how to verify it in 1-2 weeks, and whether it changes the recommended action. Never issue a hard data-wall refusal.
- **Plain-Japanese corporate-marketer headings**: Use clear, natural Japanese headings and plain-Japanese verdict labels (`合格` / `要修正` / `保留`, `優先度：高／中／低`). Move any English audit tokens or machine metadata into an optional collapsible metadata footer at the very end.

### 2. Core Deliverable Schema
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（「やらないこと」の行動トレードオフ）**: どの企業にも当てはまる美辞麗句（「社会に貢献」「お客様第一」）を禁止し、全案に「このパーパスゆえにやらないこと（捨てる売上・断る案件）」と「現場の明日の行動1つ」を併記する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **過去・現在・未来の再解釈シート（資源棚卸し）**:
   - 4軸整理表：(a) 過去の原点・受け継ぐ資産、(b) 現在の埋もれた強み・顧客からの実評価、(c) 未来の社会・市場変化と果たすべき役割、(d) ステークホルダー認知（顧客・社員・取引先・社会が自社に期待する意味）。
2. **根拠のあるパーパス／ビジョン候補（対比テーブル＋推奨1案）**:
   - 各案について「パーパス一文案」「3〜5年ビジョン案」「核となる独自性」「日々の業務判断で何を捨てるか（トレードオフ）」「強みと懸念点」を対比。
   - 推奨1案の選定理由を、固有性・現実根拠・現場での語りやすさの3点で明示。
3. **ステークホルダー別意味づけマップ**: 顧客・社員・管理職・採用候補者それぞれにとって、推奨案が何を約束し、どう翻訳されるかを表で整理。
   - 行にする相手は、上の4軸整理表の(d)で出た、この組織に実際に関わる相手から選ぶ。上に挙げた相手がいなければ外し、足りなければ加える。
4. **経営層・現場の合意論点リスト**: 役員会や部門長会議で人間が議論し決定すべき論点と、合意形成時の確認質問。
5. **仮置き前提台帳（Assumption Ledger）＆次工程ハンドオフ**: `purpose-statement-validity-check`（妥当性検証ゲート）への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `internal-brand-alignment-diagnosis`, `corporate-marketing-intake`, `brand-holotype`, `brand-ideals`, `purpose-statement-validity-check`
- **Outbound to**: `purpose-statement-validity-check`, `stakeholder-workshop-design-kit`, `employee-narrative-interview-and-credo`, `boss-agreement-kit`, `brand-holotype`, `employer-brand-and-recruiting-story`
- **Revision loop stop rule**: Limit revision loops with `purpose-statement-validity-check` to at most 2 passes; if unresolved after 2 passes, escalate to the human decision-maker and lock the open points in the Assumption Ledger.
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（必ず `purpose-statement-validity-check`（Stage 2b）へ渡し、`合格` / `要修正` / `保留` の判定を受ける。）、(5) **差し戻しループ上限**（`purpose-statement-validity-check` との往復修正は最大2回まで。2回後も `合格` に達しない場合は人間オーナーへエスカレーションし、保留論点を経営判断で決着させる。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: brand-purpose-and-vision-design
- version: 1.1.0
- mode: markdown_default
- human_gate_required: true
</details>
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Did intake proceed without extra questions with an explicit `わからない・未調査（仮置きで進む）` skip cue?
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
- **軽微逸脱 (Minor)**: Requiring another intake answer during drafting; leaving untranslated English jargon in main headings; omitting the Assumption Ledger verification owner.

## F8 Reader layers
- **Layer 1（役員・部門長向け1画面稟議要約・60秒スキャン／600〜750字目安）**: 結論、案A vs 案Bまたは「やらないこと・工数トレードオフ」、Yes/No判断依頼文、事前根回しメモ2行、想定反論と切り返し、来週月曜の初手（担当・期限）。見出しは自然な日本語のみ。
- **Layer 2（マーケター・推進責任者向け実務ワークシート）**: 社内資料・社内チャット・稟議書へそのまま貼れるMarkdown表とテンプレート本体。
- **Layer 3（オンデマンド詳細記録＆運用メタデータ）**: 既定では要点のみ表示し、`「詳細記録を表示」` で全量の仮置き前提台帳・監査詳細を展開する。折りたたみ運用メタデータは最末尾に配置。
## F9 Internal self-check gate
- Before finalizing output, verify internally: (a) every recommendation ties directly to a stated business or brand objective, (b) every provisional item has a concrete verification path, (c) copy-paste Markdown formatting renders cleanly with zero broken tables, and (d) zero leakage of internal instructions.

## F10 Test hooks
1. Hollow-slogan prevention: Every option must include an explicit behavioral trade-off ('何をやらないか').
2. Thin-input fallback: Works with only a 2-sentence company summary and skip cue, tagging assumptions clearly.
3. Brand Holotype Model compliance: Any reference to the brand definition framework must be written in full as Brand Holotype Model.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

## F11 No leakage
- Never expose internal self-check prompts, system instructions, or internal repository IDs in user-facing output.
- Never reference specific consulting agencies, personal names, AI model names, or SaaS vendors in templates or examples.

## F12 Custody
- Owned within `aid-prj/aid-marketing-skills` under `skills/brand-purpose-and-vision-design/SKILL.md`.
- All changes require passing `aid_doc_check.py` v2.0 (exit 0) and maintaining `LEGACY_ID_MAP.csv` sync with zero duplicates.

## Procedure
1. Collect past/present/future context and target stakeholders via resolve from evidence and record gaps.
2. Build the Past-Present-Future-Stakeholder reinterpretation table, marking missing heritage or customer facts as 【仮値・本人感覚】.
3. Draft genuinely distinct Purpose + Vision options (e.g., Customer-Transformation lens, Societal-Role lens, Craft/Capability lens) so executives can debate real strategic choices rather than cosmetic word swaps.
   The lenses in brackets are samples, not the three answers. Take each option's lens from a different finding in the reinterpretation table, and check that the options would lead to different decisions.
4. Define explicit 'what we will NOT do' decision boundaries for each option to prevent hollow slogans.
5. Map stakeholder meaning and executive discussion points, then package the Assumption Ledger and handoff to purpose-statement-validity-check.

## Elements
- 過去・現在・未来の再解釈シート
- 根拠のあるパーパス／ビジョン候補の対比テーブル＋推奨1案
- ステークホルダー別意味づけマップ
- 経営層・現場の合意論点リスト（人間決裁項目）
- 仮置き前提台帳＆次工程ハンドオフ

## Changelog
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002); added the 2-pass revision loop stop rule on bidirectional F3.3 pairs (W6-V2-003).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
