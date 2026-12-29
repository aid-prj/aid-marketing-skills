---
name: marketing-leader-advisory-brief
legacy_id: marketing-leader-advisory-brief
version: "1.1.1"
description: "Prepares a structured executive sounding-board and second-opinion brief for newly appointed or stretched marketing leaders, framing tough decisions, options with trade-offs, blind-spot checklists, and confidential dialogue questions in Japanese Markdown. Use when a marketing leader wants a second opinion on a hard decision."
---

# Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)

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
- **Skill**: Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)
- **Canonical slug**: `marketing-leader-advisory-brief`
- **Version**: `1.1.0`
- **Chain home**: C14: Marketing Organization, Brand Management System and Leader Advisory (Stage 4)
- **Target user**: Newly appointed marketing heads, solo senior marketers, brand directors, and executives seeking an independent second opinion on their marketing organization.
- **Core deliverable**: Give marketing heads a sharp, objective thinking partner brief before high-stakes executive meetings, org changes, or external advisor conversations.
- **Runtime posture**: Strictly model-agnostic and tool-agnostic. Copy-pasteable Japanese Markdown is the default output; optional visual/slide rendering is never a blocking gate.

## F2 Source pin and evidence discipline
- Every diagnostic judgment, recommendation, and numeric target must cite either (a) user-supplied internal facts, (b) explicitly labeled provisional assumptions (`【仮値・本人感覚】`), or (c) verifiable organizational artifacts supplied in the session.
- Never fabricate employee survey scores, interview quotes, engagement benchmarks, budget figures, or org headcounts. When a fact is missing, log it in the **仮置き前提台帳 (Assumption Ledger)** with owner, verification method, and decision impact instead of inventing numbers or halting the workflow.
- Human-led boundary: Confidential executive mentoring, political judgment, and trusted peer/advisor dialogue rely on human experience and interpersonal trust; this skill prepares the structured decision memo, option trade-offs, blind-spot checks, and discussion questions.

## Required Evidence Inputs

Before locking any final formal recommendation, executive approval, or policy commitment with **Marketing Leader Advisory Brief (マーケティング責任者向け壁打ち・セカンドオピニオン整理ブリーフ)** (`marketing-leader-advisory-brief`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date**:

1. **リーダーが直面している具体的な意思決定テーマ**: 組織・予算・投資配分・他部門折衝の論点と期限（最新）。
2. **自社の事業実績と直近のマーケティング成果**: 売上・パイプライン・施策実績など一次の社内数値（直近2〜4四半期、出典明記）。
3. **主要ステークホルダーの立場と懸念**: 社長・財務・営業部長・開発責任者が何を警戒しているかの観察事実。
4. **すでに検討済みの選択肢と制約条件**: 予算上限、人員制約、変更不可の社内前提。

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any formal commitment to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Two-tier gate (Final Commitment vs. Working Draft):** If any required evidence input above is missing, unverified, or stale beyond its recency window, emit `HOLD: Research Required` as the formal decision disposition and list the exact missing inputs plus concrete 1-2 week verification checks (直近2四半期の事業数値確認、反対が見込まれる役員・部門長1名への事前10分ヒアリング). Never fabricate facts or ship an unverified final approval. At the same time, when the user supplies partial context or chooses `「わからない・未調査（仮置きで進む）」`, immediately deliver a Turn-1 provisional working draft tagged `【仮値・本人感覚】` + `仮置き前提台帳` so the marketer has a usable discussion artifact while keeping formal sign-off explicitly `HOLD: Research Required` until verified.

## F3 MANDATORY OUTPUT RULES

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **1ターン目即時ドラフト（Zero-Wall Intake / Direct-Run Bypass）**: ユーザーが初回入力で主要文脈（課題・対象部門・目的のいずれか2点以上）を提供した場合、またはスキップ合図を選んだ場合は、質問だけで1ターン目を止めず、**初回から実用ドラフトを即座に出力し、末尾に確認質問を最大3問だけ添える**。初回質問のみを返すのは、文脈が極端に乏しい場合（1行の曖昧な相談のみ）に限る。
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
- **二層出力ルール（1画面エグゼクティブ／稟議要約＋実務本体／詳細オンデマンド）**:
  - **① そのまま貼れる1画面エグゼクティブ・稟議要約（既定の先頭表示・600〜750字目安）**: 見出しに英語併記を使わず自然な日本語だけで構成し、(a) 結論と最優先アクション、(b) **案A vs 案B（または「やらないこと・工数トレードオフ」）**、(c) **Yes/No意思決定依頼文**、(d) **関係部門向け事前根回しメモ（2行）**、(e) **想定反論1つと切り返し**、(f) **来週月曜の最初の一手（担当・期限）** を収める。
  - **② 実務ワークシート本体**: 下掲のコア構成を自然な日本語見出し・コピー可能なMarkdown表で簡潔に出力する。
  - **③ 詳細記録のオンデマンド分離**: 仮置き前提台帳と次工程ハンドオフは既定では要点テーブル（3〜5行）に圧縮し、監査用の全量記録はユーザーが `「詳細記録を表示」` と指示したときのみ展開する。
- **日本企業実務アンカー（迎合禁止の7問ブラインドスポット監査）**: 依頼者に迎合した賛成メモを禁止し、『社内合意なき正論突破』『財務言語への翻訳不足』『現場の稼働限界見落とし』を含む7問ブラインドスポット監査と、案A vs 案Bの撤退基準付きトレードオフ比較を必須出力する。
Produce the following 5 copy-pasteable Japanese Markdown sections:
1. **意思決定フレーミング（論点の1枚要約）**:
   - 何をいつまでに決めるか、誰が決裁者か、決めなかった場合のコスト（現状維持リスク）、成功・失敗を分ける最重要変数。
2. **選択肢とトレードオフ比較表（A案／B案／C案）**:
   - 各案について「狙い」「短期成果 vs 中長期資産のバランス」「必要な経営支援」「最大の弱点・失敗シナリオ」「撤退・軌道修正ライン」を感情を排して対比。
3. **責任者の盲点・セカンドオピニオン点検チェックリスト（7問）**:
   - よくある陥穽（例：手段の目的化、現場負荷の見落とし、短期売上圧力への過度な迎合、外部パートナー任せのブラックボックス化、社内合意なき正論突破）を自己点検できる鋭い問い。
   - 7問は、上の例からではなくこの判断から作る。判断が成り立つために正しくなければならない前提を、顧客、競合、お金、人と時間、社内外の関係者、法令・契約の順に書き出し、証拠が弱く、外れたときの損失が大きいものから問いにする。例にある陥穽は、最後に抜けの確認として使う。
4. **壁打ち・役員対話用の質問セット（5〜7問）**:
   - 経営陣・社外メンター・隣接部門長との対話で、本音と前提のズレを引き出す具体的な問いかけスクリプト。
5. **90日初動メモ＆仮置き前提台帳（Assumption Ledger）**: 判断確定後に最初の2週間で打つ3手と、`one-page-memo`・`boss-agreement-kit`・`corporate-managing-up-and-alignment` への引き継ぎブロック。

### 3. Inbound and Outbound Handoff Contracts
- **Inbound from**: `marketing-capability-maturity-assessment`, `marketing-organization-operating-model-design`, `brand-management-role-and-process-design`, `corporate-marketing-intake`
- **Outbound to**: `one-page-memo`, `boss-agreement-kit`, `corporate-managing-up-and-alignment`, `decision-journal-and-kill-criteria`, `corporate-slide-deck-architecture-and-design`
- Every outbound handoff block must specify: (1) carried-forward confirmed facts, (2) open provisional assumptions from the Assumption Ledger, and (3) the exact next decision or artifact requested from the downstream skill.

- **標準ハンドオフ契約ブロック（必須5項目）**: 出力末尾の次工程ハンドオフには必ず (1) **判定トークン**（`合格` / `要修正` / `保留` / `HOLD: Research Required`）、(2) **確認済み事実（出典・時点付き）**、(3) **未確認の仮置き項目（確認担当・期限）**、(4) **次工程ルートと条件付きスキップ条件**（方針が固まったらチーム育成の `marketer-development-plan`（Stage 5）、役員合意形成の `boss-agreement-kit` / `one-page-memo`、または `decision-journal-and-kill-criteria`（Stage 6）へ渡す。）、(5) **差し戻しループ上限**（論点壁打ち・オプション再設計は最大2回まで。未確認の経営前提が意思決定を左右する場合は人間オーナーが役員へ直接確認してから確定する。）を明記する。

### 4. Optional Collapsible Metadata Footer
Place internal status tags only inside an optional collapsed block at the end of the deliverable:
```markdown
<details>
<summary>運用メタデータ（任意・社内管理用）</summary>
- skill: marketing-leader-advisory-brief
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
- Does not substitute for confidential human executive coaching, legal counsel, or HR disciplinary advice.
- Does not take sides blindly without surfacing counterarguments and failure modes.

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
1. Non-sycophancy test: Must surface genuine risks and counterarguments even when the user already favors Option A.
2. Human-dialogue boundary: Explicitly positions the output as preparation for human judgment and sounding-board conversations.

4. Two-tier gate & 1-screen ringi test: When user provides partial real context in Turn 1 without formal survey/evidence records, output must deliver the 600-750 char plain-Japanese 1-screen executive/ringi summary (with Yes/No ask, 2-line pre-alignment memo, trade-off, and next-Monday owner) plus provisional working draft in Turn 1 while explicitly marking formal approval disposition as `HOLD: Research Required` with concrete verification checks.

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
- **1.1.0 (2026-12-29)**: v4 quality-bar upgrade (targeting >= 27/30, floor >= 4/5, primary `試す`): added Turn-1 Direct-Run / Provisional Draft intake bypass, 2-layer 1-screen plain-Japanese executive/ringi top view (600-750 chars with Yes/No ask, 2-line pre-alignment memo, anticipated objection + counter, and stop-doing trade-off) + on-demand working record (`詳細記録を表示`), domain-tailored two-tier `## Required Evidence Inputs` + `HOLD: Research Required` gate reconciled with Provisional Estimate Mode, deterministic 5-field handoff contract with max-2-pass loop cap, Japanese enterprise friction anchor, and full version header sync.
- **1.0.0 (2026-12-28)**: Initial v1.0.0 release with full F1-F12 structure, Day-1 V4 UX guardrails (3-4 question pacing, Provisional Estimate Mode + Assumption Ledger, plain-Japanese corporate headings, Dual-Mode Markdown default + optional PNG), and strict model/tool/agency neutrality.

## Terminal output: Dual-Mode Output (Copy-Pasteable Japanese Markdown Default + Optional PNG) / 最終出力：デュアルモード出力（そのまま貼れる日本語Markdown既定＋任意PNG）
- **Default mode (Always complete)**: Deliver the full artifact as clean, copy-pasteable Japanese Markdown directly in chat so the user can immediately paste it into internal memos, approval docs, or presentation slides. Never mark an output `BLOCKED` or `INCOMPLETE` in a text-only runtime.
- **Optional visual mode (When rendering is available)**: If the user explicitly requests a summary card or visual slide image and an image renderer is available, optionally generate a clean summary visual alongside the Markdown deliverable. The Markdown artifact always remains the authoritative source of truth.
