---
name: marketing-organization-operating-model-design
legacy_id: marketing-organization-operating-model-design
version: "1.1.1"
description: "Designs an in-house marketing operating model covering structure options, role boundaries, decision rights, cross-functional interfaces (sales, product, research, executives), and investment-based budget governance in copy-pasteable Japanese Markdown. Use when designing how a marketing organization is structured and decides."
---

# Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
- **Skill**: Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)
- **Canonical slug**: `marketing-organization-operating-model-design`
- **Version**: `1.1.0`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 2)
- **Target user**: Japanese in-house marketing heads, division directors, corporate planning teams, and executives launching or restructuring a marketing department.
- **Core deliverable**: Turn an ad-hoc or newly formed marketing team into a clear, decision-capable organization with explicit interfaces and investment discipline.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Formal organizational restructuring, reporting-line announcements, hiring approvals, and inter-departmental political agreements are human executive responsibilities; this skill designs the operating model options, role matrix, and governance proposal.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Marketing Organization Operating Model Design (マーケティング組織・オペレーティングモデル設計)** (`marketing-organization-operating-model-design`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **成熟度診断結果（Stage 1成果物）**: `marketing-capability-maturity-assessment` の現状レベルと90日優先領域（直近3か月以内）。
2. **現行の決裁権限・予算区分・人員枠**: 稟議基準、マーケティング予算の費目構造、採用・外注の制約（当期）。
3. **営業・開発・経営企画との接点と重複業務**: 役割が曖昧な業務や対立が起きている意思決定ポイント（直近6か月以内）。
4. **役員会での承認論点とスケジュール**: 組織モデル案を承認する会議体・決裁者・適用開始時期。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (現行稟議規程の確認、営業部長・開発責任者との責任境界15分事前確認、前期予算の費目別実績棚卸し). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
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
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（コスト部門脱却の3バケット投資配分と営業・開発調停ルール）**: 役員会がマーケティングを「販促コスト部門」と見なす壁を破るため、予算を「基盤・検証・拡大」の3投資バケットで整理し、営業・開発と衝突した際のエスカレーション調停ルール（1週間以内決着）を明記する。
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

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（組織モデルの承認見通しが立ったら `brand-management-role-and-process-design`（Stage 3）へ渡す。決裁権の詳細化は `rapid-daci-decision-roles`、役員稟議化は `one-page-memo` へ接続する。）、(5) **差し戻しループ上限**（役割・権限境界の調整は最大2回まで。部門長間で未決着の権限は人間オーナー（役員）の裁定へエスカレーションする。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: marketing-organization-operating-model-design
- version: 1.1.0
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
- **Layer 1（役員・部門長向け1画面稟議要約・60秒スキャン／600〜750字目安）**: 結論、案A vs 案Bまたは「やらないこと・工数トレードオフ」、Yes/No判断依頼文、事前根回しメモ2行、想定反論と切り返し、来週月曜の初手（担当・期限）。見出しは自然な日本語のみ。
- **Layer 2（マーケター・推進責任者向け実務ワークシート）**: 社内資料・社内チャット・稟議書へそのまま貼れるMarkdown表とテンプレート本体。
- **Layer 3（オンデマンド詳細記録＆運用メタデータ）**: 既定では要点のみ表示し、`「詳細記録を表示」` で全量の仮置き前提台帳・監査詳細を展開する。折りたたみ運用メタデータは最末尾に配置。
## F9 Internal self-check gate
- Before finalizing output, verify internally: (a) every recommendation ties directly to a stated business or brand objective, (b) every provisional item has a concrete verification path, (c) copy-paste Markdown formatting renders cleanly with zero broken tables, and (d) zero leakage of internal instructions.

## F10 Test hooks
1. Request-desk escape test: Must explicitly define what ad-hoc requests marketing declines or routes back to sales/business units.
2. Zero-hiring mode: Works even when headcount cannot increase this fiscal year.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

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
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.1 (2026-12-28)**: synced intra-Wave-6 F3.3 Inbound/Outbound handoffs so each pair is recorded on both sides (W6-V2-002).
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
