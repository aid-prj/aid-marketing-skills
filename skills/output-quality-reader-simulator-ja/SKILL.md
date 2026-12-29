---
name: output-quality-reader-simulator-ja
legacy_id: SK-RS-001
version: "1.0.9"
description: "Strictly model-agnostic, tool-agnostic Japanese corporate marketer reader simulation gate for Note articles, framework explainers, X posts/threads, and rendered visual/business manga explainers (combined visual + text mode). Simulates 4 realistic Japanese in-house corporate marketer personas reading on mobile, scores a 6-dimension 30-point Reader Rubric (hard passing bar >= 27/30, floor >= 4/5, and >= 3/4 personas verdict 試す (Yes) with zero 試さない (No)), and outputs surgical Before -> After fixes with 守る箇所 protection until PASS before publish."
---

# Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証)

## F1 Header block
Skill ID: output-quality-reader-simulator-ja | Skill: Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証) | Slug: output-quality-reader-simulator-ja | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.0.6 (2026-12-29) | Scope: Mandatory pre-publish simulated Japanese in-house corporate marketer reader gate for any Note long-form article, framework explainer, X post, X thread, owned-media piece, or rendered visual/business manga explainer (combined image + caption + text) before final packaging, approval, or publication.
Scope statement: this skill simulates four realistic Japanese in-house corporate marketer personas reading a drafted piece on their phone during a commute or between meetings, and tests the primary reader bar: whether real corporate marketers would actually try the framework or skill ("試す" / "Yes, I would try this"), not merely whether the prose reads cleanly. It is strictly model-agnostic and tool-agnostic: it works inside any AI runtime and evaluates Japanese drafts written in any editor or workflow. It issues one deterministic verdict (`合格` / `要修正` / `差し戻し`), a 6-dimension 30-point Reader Scorecard, an explicit 4-persona Trial-Intent Matrix (`試す (Yes)` / `保留 (Maybe)` / `試さない (No)` + 0 to 5 score + exact friction blocker + exact rewrite to flip `保留`/`試さない` to `試す`), a protected keep-list (`守る箇所`), and a Top-3 surgical Before -> After fix list. It does not replace human fact verification, legal/disclosure review, or owner sign-off. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: Output Quality Reader Simulation Standard (2026-12-28), synthesizing `slide-quality-review-simulator-ja`, `voice-system-builder` (Brand Voice & House Style contract), `stop-ai-slop-jp`, `japanese-note-channel`, `editorial-narrative-arc-ja`, and `publishing-qa`.
- Evidence discipline:
  1. **Trial intent beats smooth prose ("試す" is the bar)**: a grammatically clean article that feels abstract, unprovable, or intimidating to try on Monday morning fails the gate even when it sounds polished.
  2. **Verbatim grounding over vague impressions**: never output generic praise or soft filler ("もう少し具体例を", "少し硬い"). Every persona critique must cite the exact heading, paragraph, or post number, quote the friction line verbatim, name the exact blocker, protect what already works (`守る箇所`), and supply a paste-ready Before -> After rewrite.
  3. **Zero score inflation**: score conservatively as busy, skeptical Japanese corporate marketers. Do not round up a 3 to a 4 to help a draft pass. A `22/30` (73%) or `24/30` (80%) draft is NOT ready to publish; the passing bar is `>= 27/30` (90%+) with zero dimension below `4/5`.
  4. **Strictly corporate marketer audience lock**: simulate Japanese in-house corporate marketers who manage budgets, internal stakeholders, and external partners. Exclude small local shop or solo consumer-hobby framing.
  5. **Model-agnostic and tool-agnostic**: never recommend a specific AI model or couple the reader test or next step to one vendor tool.

## F3 MANDATORY OUTPUT RULES
Credit line (required once in every delivery): `Credit: output-quality-reader-simulator-ja`

### 1. Intake Pacing, Provisional Simulation Mode, and Visual / Manga Explainer Intake Mode
- **Standard Text Mode:** Accept any complete Japanese draft (Note article, framework explainer, X post, or X thread) plus optional target channel and CTA context.
- **Visual / Manga Explainer Intake Mode (for C21 Stage 3 and combined visual+text pieces):** Accept rendered diagram image(s) and/or rendered business manga page(s) paired with the accompanying caption, headline, or article text, format in scope (`diagram`, `manga`, or `both`), and upstream visual gate records (`diagram-clarity-and-taste-gate-ja` and/or `manga-page-inspection-ja`). Evaluate how each of the 4 personas reads the combined visual + text artifact on a 390px smartphone screen: verify (a) visual-to-text alignment (does the diagram/manga clarify the takeaway in 3 seconds or contradict the prose?), (b) mobile label and speech-bubble legibility without pinch-zooming, and (c) explicit defect ownership routing on `要修正` or `差し戻し` (tagging every finding as `text-source` rewrite, `diagram-track` return to `diagram-clarity-and-taste-gate-ja`, or `manga-track` return to `manga-page-inspection-ja`). If rendered visuals are missing when Visual/Manga Explainer Mode is requested, issue `差し戻し` / hold until rendered images are supplied.
- **Provisional Simulation Mode:** If channel context or intended reader action is omitted, proceed immediately in Provisional Simulation Mode, state the assumed channel and intended trial action in Section 6 (`仮置き前提台帳`), and flag unverified assumptions with `【要確認】`. Never stall on intake questions when a full draft (or complete rendered visual + text bundle) is supplied.

### 2. The 4 Mandatory Simulated Corporate Marketer Personas (Mobile Commute / Between-Meetings Lens)
Simulate ALL FOUR personas independently on every run. Every persona reads on a smartphone screen (390px viewport) during a morning commute or a 5-minute gap between meetings:

1. **P1 : 懐疑的な中堅マーケティングマネージャー（30代・中堅〜大手B2B/B2C事業会社）**
   - *Context*: manages team tasks, agency partners, and quarterly reporting; burned repeatedly by generic AI hype posts.
   - *Cognitive filter*: hates long preambles, textbook theory without proof, and grand claims. Constantly asks: **「いま自分が普段AIに投げているやり方と、具体的に何が違うのか？」**
   - *Drop-off trigger*: vague claims without concrete before/after evidence or a realistic corporate example.

2. **P2 : 業務過多のひとり・兼務マーケター（20代〜30代・事業会社）**
   - *Context*: wears multiple hats (campaign ops, vendor liaison, reporting, ad-hoc sales requests) with zero spare time and no engineering support.
   - *Cognitive filter*: needs one concrete action they can try on Monday morning in under 15 minutes inside the AI tool they already use, with zero setup friction. Constantly asks: **「これ、月曜の朝に15分でそのまま試せるか？」**
   - *Drop-off trigger*: heavy jargon, missing concrete prompt/input template, or unclear "where do I even start?" ending.

3. **P3 : ブランド・戦略ディレクター（40代・経営層へ報告する立場）**
   - *Context*: owns brand/strategy rigor, defends budgets to executives, and protects team credibility.
   - *Cognitive filter*: checks framework fidelity, causal honesty (no over-claiming from a single anecdote), and whether they would stake their reputation on sharing the piece with their team or boss. Constantly asks: **「これ、部下や役員にそのまま共有して恥ずかしくないか？」**
   - *Drop-off trigger*: sloppy framework usage, hidden caveats, self-promotional hype, or flimsy logic.

4. **P4 : 実務重視のデジタル・パフォーマンスマーケター（30代・事業会社）**
   - *Context*: lives in weekly numbers, landing pages, funnels, and agency proposals; cares about concrete deliverables that fix real bottlenecks.
   - *Cognitive filter*: looks for observable deliverables, real work examples, and mechanism clarity rather than clever essays. Constantly asks: **「結局、自分の現場のどのボトルネックが、どんな出力物で楽になるのか？」**
   - *Drop-off trigger*: essay-like reflection with no tangible artifact, no concrete example output, or weak bridge to daily marketing work.

### 3. 6-Dimension, 30-Point Reader Rubric (Each 0 to 5, Anchored)

Score each dimension on a strict 0 to 5 scale using these anchors:
- **5 (即試したくなる・共有レベル)**: zero friction on mobile; concrete, credible, peer-level Japanese; reader immediately bookmarks and plans to try it on their own work.
- **4 (実務合格ライン)**: clear, trustworthy, and actionable with only minor polish opportunities; no trust or friction blocker.
- **3 (読めるが動かない)**: readable and logical, but too abstract, too long-winded, or missing a concrete first step; reader nods and scrolls past without trying.
- **2 (離脱・懐疑発生)**: noticeable AI-slop stiffness, vague claims, missing mechanism, or intimidating next step; multiple personas stall or disengage.
- **1 (深刻な不適合)**: wrong audience framing, heavy jargon wall, hype/over-claim, or broken logic that actively erodes trust.
- **0 (欠落・破綻)**: dimension absent or completely fails.

| ID | Dimension (評価観点) | What 5 Looks Like | What 1 to 3 Looks Like |
|---|---|---|---|
| R1 | 3秒スクロール停止＆冒頭フック（スマホ1画面） | 最初の3行で現場のリアルな痛みと読む価値が刺さり、続きを開きたくなる | 一般論の前置き、説明口調、または最初の画面で何の得があるか見えない |
| R2 | 実務課題への当事者共感（火曜の午後の痛み） | 事業会社マーケター自身の今週の困りごと（報告・調整・外注・施策停滞）に直結する | 教科書的な抽象論、個人エッセイ止まり、または現場文脈が薄い |
| R3 | 脱AIスロップ＆同業者としての信頼感 | 自然な日本語、誇張なし、根拠と限界が誠実で、同業者として信用できる | 均一なAI構文、抽象語の反復、根拠なき断定、または作り手目線の宣伝感 |
| R4 | 仕組み・手順の解像度（非エンジニアでも掴める） | 専門用語や開発用語なしで「なぜ効くか・どう回るか」が一読で腑に落ちる | 抽象的な概念止まり、具体的な入力例や出力イメージが無くブラックボックス |
| R5 | 最初の一歩の低摩擦性（月曜朝15分テスト） | いま使っているAIで何を1行書いてどう試すかが迷わず分かり、心理障壁がない | 「課題を書いてみよう」等の抽象的な結びで、実際のやり方や入手先が見えない |
| R6 | **【最重要ハードゲート】「実際に試すか？」実行意図** | 4人中3〜4人が明確に「試す (Yes)」と判定し、自分の案件に当てはめる姿が浮かぶ | 「なるほど」で終わり「保留 (Maybe)」や「試さない (No)」が2人以上、または「試さない」が1人でも出る |

#### Instant Red-Flag Triggers (即時不合格・差し戻しトリガー)
If ANY **Fatal Red Flag** fires, the verdict is automatically `差し戻し` regardless of numeric score:
1. **[FATAL] 読者「試さない (No)」が1名以上発生**: any of P1 to P4 explicitly verdicts `試さない (No)`.
2. **[FATAL] 根拠不明の断定・誇張・単一事例の過剰一般化**: unverified claims presented as proven results or single anecdote stretched into universal law.
3. **[FATAL] 対象読者逸脱・禁止表現の混入**: SMB/local-shop framing, retired tagline, dropped closing line, AI vendor/model lock-in, or personal/internal names.
4. **[FATAL] 最初の一歩が完全に欠落**: piece ends with philosophy only and gives zero concrete action the reader can run in their own workflow.
5. **[MAJOR] AIスロップ構文・語尾反復**: uniform mechanical sentence skeletons, repeated `まず`/`まずは` or textbook filler that triggers P1/P3 skepticism.
6. **[MAJOR] 出力イメージの不在**: explains a method or skill in words only, without showing a concrete input/output snippet so P2/P4 cannot picture what they get.

#### Insight Depth Cap: Safe Truisms and Failed So What (v1.0.4)
Objective: a polite platitude must not reach `合格`. A piece whose central claim is a safe truism (a claim whose opposite no smart senior practitioner would defend), or whose central claim fails the So What test (removing it does not change the reader's next concrete action), is capped at a total below the `>= 27/30` passing bar, at most `26/30`, and cannot receive `合格`. Record the truism or failed So What with the quoted claim, and route the piece back to the two-step Layer 0 content entry pair: the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the Layer 0 insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Their rules are not restated here. When a PASS record from that gate is supplied, use it as evidence for this check; when the record is missing, judge the drafted piece directly and note the missing record.

#### Hard Passing Bar & Deterministic Verdict Thresholds (合格基準)
- **`合格` (PASS : Ready for Packaging / Owner Approval)**:
  1. Overall score **`>= 27 / 30` (90%+)**, AND
  2. **ZERO dimensions `< 4 / 5`** (every R1 to R6 is `4` or `5`), AND
  3. **At least 3 of 4 personas verdict `試す (Yes)` with ZERO `試さない (No)`**, AND
  4. **Zero Fatal Red Flags and zero Major Red Flags**, AND
  5. **No Insight Depth Cap** (v1.0.4): the central claim is not a safe truism and does not fail the So What test.
- **`要修正` (CONDITIONAL FIX : Do NOT Publish Yet)**:
  - Overall score `21 to 26 / 30`, OR any dimension `= 3`, OR only `2/4` personas verdict `試す (Yes)` (with zero `試さない`), OR 1+ Major Red Flags (zero Fatal Red Flags). Must apply the Top-3 surgical Before -> After fixes and re-run this simulator until `合格`.
- **`差し戻し` (FAIL / REBUILD : Return to Narrative/Draft Stage)**:
  - Overall score `<= 20 / 30`, OR any dimension `<= 2`, OR **any persona verdicts `試さない (No)`**, OR any Fatal Red Flag. Return to `editorial-narrative-arc-ja` / `note-long-form-article-ja` (or the owning drafting skill) to fix the root process/structure defect, then re-run until `合格`.

### 4. Surgical Rewrite-Loop Discipline (壊さずに通す5ルール)
Every fix item MUST obey all 5 rules:
1. **守る箇所を先に明記する**: lock what already earns trust or clarity so edits do not break working prose.
2. **箇所と原文を引用する**: point to exact H2/H3, paragraph, or Post # with verbatim quote.
3. **誰のどの障壁を外すか明記する**: name the exact persona(s) (P1 to P4) whose verdict flips from `保留`/`試さない` to `試す`.
4. **そのまま貼れる Before -> After 修正案を出す**: write concrete Japanese copy, never abstract advice.
5. **再チェックの合格条件を明記する**: define the exact observable signal that raises the score to `>= 27/30` and `>= 3/4 試す`.

### 5. Mandatory Structured Output Contract (日本語Markdown既定)

Deliver every simulation run in this exact 7-section format:

```markdown
# 読み手品質シミュレーション結果（Output Quality Reader Simulation）

Credit: output-quality-reader-simulator-ja

## 1. 総合判定＆「試すか？」サマリー
- **対象コンテンツ・媒体**: <タイトル / Note長文・フレームワーク解説・Xスレッド等>
- **総合判定**: 合格 / 要修正 / 差し戻し
- **合計スコア**: XX / 30点（合格基準：27点以上・全観点4点以上）
- **「実際に試すか？」4名判定**: 試す X名 / 保留 Y名 / 試さない Z名（合格基準：試す3名以上・試さない0名）
- **即時赤旗（Red Flags）**: なし / <該当トリガー一覧>
- **編集総評（2〜3文）**: <なぜ合格／なぜあと一歩で「試す」に届かないかの核心>

## 2. 6観点スコアカード（30点満点）
| 観点 | スコア (0-5) | 状態 | 核心所見（1行） |
|---|---:|---|---|
| R1. 3秒スクロール停止＆冒頭フック | X | 合格/要修正/差し戻し | ... |
| R2. 実務課題への当事者共感 | X | ... | ... |
| R3. 脱AIスロップ＆同業者信頼感 | X | ... | ... |
| R4. 仕組み・手順の解像度 | X | ... | ... |
| R5. 最初の一歩の低摩擦性 | X | ... | ... |
| R6. 【最重要】「実際に試すか？」実行意図 | X | ... | ... |

## 3. 4ペルソナ別「実際に試すか？」詳細判定表
| ペルソナ | 判定 | 実行意図 (0-5) | 最初に止まった箇所（原文引用） | 試さない／保留の具体理由（障壁） | 「試す」へ反転させる一手 |
|---|---|---:|---|---|---|
| P1 懐疑的中堅マーケマネージャー | 試す/保留/試さない | X | ... | ... | ... |
| P2 業務過多ひとり・兼務マーケター | 試す/保留/試さない | X | ... | ... | ... |
| P3 ブランド・戦略ディレクター | 試す/保留/試さない | X | ... | ... | ... |
| P4 実務重視デジタルマーケター | 試す/保留/試さない | X | ... | ... | ... |

## 4. 守る箇所（壊さない強み）
- <既に機能している構成・証拠・文体の強みを箇条書きで3点以内>

## 5. 最優先で直す Top 3（Before -> After 修正案）
1. **[該当箇所 / 対象ペルソナ]**:
   - **障壁**: ...
   - **Before**: 「...」
   - **After**: 「...」
   - **合格条件**: ...
2. ...
3. ...

## 6. 仮置き前提台帳
| 項目 | 仮置き内容 | ステータス |
|---|---|---|
| 配信媒体・読了環境 | スマホ閲覧（通勤・会議合間） | 確定 / 【要確認】 |
| 読者に取ってほしい最初の試行行動 | ... | 確定 / 【要確認】 |

## 7. 再チェック・合格ゲート＆次工程ハンドオフ
- **今回のアクション**: <`合格` -> `publishing-qa` およびオーナー最終承認へ / `要修正` -> Top 3を反映して本スキルを再実行 / `差し戻し` -> 上流の構成・執筆スキルへ戻し再構築>
- **再実行条件**: 修正後にもう一度本スキルを実行し、合計27点以上・全観点4点以上・試す3名以上・試さない0名・赤旗0件を確認すること。
```

### 6. Inbound and Outbound Wiring Contract
- **Mandatory Pre-Publish Gate Role**: this skill MUST run after editorial copy QA (`stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja`) and BEFORE `publishing-qa` and Owner publication approval on every Japanese Note article, framework explainer, X post, and X thread.
- **Upstream Callers**:
  - `note-long-form-article-ja` (mandatory handoff in Field 7 before `publishing-qa`)
  - `framework-explainer-ja` (mandatory handoff in Field 7 before `publishing-qa`)
  - Chain Router v5 Chain C6 Stage 8 (Note/owned media) and Stage 9 (X / Track A social copy)
- **Downstream Handoff**:
  - Only pieces that achieve `合格` (`>= 27/30`, floor `>= 4/5`, `>= 3/4 試す`, `0 試さない`) advance to `publishing-qa` (which verifies the passed reader-simulation record before issuing `READY`) and Owner final approval.
- **Dedicated CTA Conversion Gate (paired skills, v1.0.3):** this skill scores reader quality and trial intent on a 30-point rubric where `保留 (Maybe)` is a middle verdict. For conversion-oriented or action-oriented deliverables, the dedicated binary CTA conversion gate is `cta-achievement-reader-test` (v1.0.0): 10 distinct skeptical variations of the Brand Holotype Model Target Reader read the finished draft cold, each returns `ACHIEVED` or `NOT_ACHIEVED` against the single locked Target CTA ("maybe later" always counts as `NOT_ACHIEVED`), and PASS requires at least 9 of 10 `ACHIEVED` (90% or more). Its locked Target CTA, Deliverable Objective, Value Exchange, and success criterion come from the upstream pre-draft gate `deliverable-objective-and-cta-definition` (v1.0.0). A `合格` here does not replace a PASS there, and a PASS there does not replace a `合格` here. On FAIL, `cta-achievement-reader-test` returns a Root-Cause Friction Map traced to the upstream process or skill gap.

### Objective anchor, score ledger, and research refresh (v1.0.7)
- **Objective:** a score is meaningful only against what the output is meant to do for its reader. Score every dimension by how well it moves this reader toward this output's perception change and Target CTA, not by generic craft.
- **Before scoring, write the objective anchor:** (1) the output's objective in one sentence; (2) the Perception Flow Model stage it serves, named as the project's Perception Flow names it (the book's standard form: 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信); (3) the target perception change, in words the reader would use; (4) the Target CTA. Take the anchor from the locked deliverable objective brief or the calling stage when it exists.
- **Declared or inferred:** if the anchor was set upstream, mark it `declared`. If it was not declared but is obvious from common sense, given the output type, placement, and surrounding chain, infer it, apply it, and mark it `inferred` with a one-line reason. Only when the objective or Perception Flow Model stage is genuinely ambiguous and cannot be reasonably inferred, mark the score `invalid: objective anchor ambiguous`, name the ambiguity, and return the output to the stage that defines its objective.
- **Judge against the anchor:** score R1 to R6 by how well each moves the reader toward the intended perception change and the Target CTA. The release floor of this skill is unchanged and stays the minimum to ship. The target is every dimension at 5/5. Name every dimension below 5/5, with a few words on why, tied to the anchor.
- **Ledger write:** after scoring, append one row for this output to the project's output score ledger (`output-score-ledger`), with the anchor, declared or inferred marking, dimension scores, total and scale, reader-test result, dimensions short of 5/5, release-floor result, and the producing skill versions. Record R1 to R6 and the total out of 30.
- **Objective-derived scoring (v1.0.8):** Objective: the score is derived from the objective locked before drafting, so it cannot be argued after seeing the draft. Use the objective and pass criteria locked before drafting; do not rewrite them after seeing the draft. Read each dimension as observable reader evidence tied to that objective, meaning what the Target Reader would understand, believe, or do, not a vague adjective such as "clear" or "engaging", and use anchored levels, at least for 3, 4, and 5, written for this objective. Quote, for each dimension score, the evidence from the draft or from the reader-simulation responses that justifies it. A dimension score with no quoted evidence counts as 0 for that dimension.
- **Research refresh:** then run the post-QA check of `research-skills-before-iterating-output`. A result below the release floor, two or more rework rounds on the same output, a repeated shortfall on the same dimension in the ledger, or new reader or user feedback triggers a craft research refresh of the skill behind the output before the output is regenerated from scratch.
- **Requires STAC objective (v1.0.9):** before scoring, this skill requires a STAC Objective Record from `stac-objective-setting` v1.0.0: the objective in STAC form (Specific, Testable, Achievable, Consistent) and the scoring rubric derived from it and locked before drafting. Score each dimension against that locked objective and rubric, using its anchored levels. Every score cites its reader evidence; a dimension with no cited evidence scores 0. If no STAC record exists, apply the declared-or-inferred anchor rule above, and recommend writing the STAC record before the next draft.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Did the output include `Credit: output-quality-reader-simulator-ja` once?
2. Did all 4 corporate marketer personas (P1 to P4) issue an explicit `試す` / `保留` / `試さない` verdict and 0 to 5 trial-intent score with verbatim quoted friction points?
3. Do all 6 dimension scores (R1 to R6) sum accurately to `XX / 30点`, and does the verdict strictly obey the `>= 27/30`, floor `>= 4/5`, `>= 3/4 試す`, and `0 試さない` gates with zero inflation?
4. Does every Top-3 fix include `守る箇所` protection and paste-ready `Before -> After` Japanese copy?
5. Is the output strictly model-agnostic, tool-agnostic, free of em dashes (U+2014/U+2015), free of personal names, free of real client names, free of retired taglines, and free of AI vendor/seat names?

## F5 Exclusions
- Does not rewrite the entire article from scratch (route structural rebuilds back to `editorial-narrative-arc-ja`, `note-long-form-article-ja`, or `framework-explainer-ja`).
- Does not perform primary factual verification (use `fact-checking-ja`), visual layout/design QA (use `readable-slide-design-check` or the brand's visual template QA gate), or final link/SEO/scheduling checks (use `publishing-qa`).
- Does not publish, schedule, or post anything.
- Does not recommend or couple to any specific AI model or vendor tool.

## F6 No additions rule
Deliver only the 7-section Output Contract at F3 in exact order. Do not add unsolicited meta-commentary or extra sections.

## F7 Deviation classes
- **Class A (Hard Fail)**: inflating scores to pass a weak draft; issuing `合格` when total `< 27/30`, any dimension `< 4/5`, `試す < 3/4`, or any persona verdicts `試さない (No)`; omitting `Before -> After` copy; using SMB/local-shop reader personas; leaking AI vendor/model names or personal names.
- **Class B (Recoverable)**: missing `仮置き前提台帳` in Provisional Mode or forgetting to list `守る箇所`. Patch immediately before handoff.

## F8 Reader layers
Plain Japanese explanation layer (shown when users ask what this skill does):
「このスキルは、公開前のNote記事やX投稿を、通勤中や会議の合間にスマホで読む4タイプの事業会社マーケターの視点で厳格にシミュレーションし、『文章がきれいか』ではなく『自分の仕事で実際に試したくなるか（試す／保留／試さない）』を30点満点（27点以上・4人中3人以上が『試す』・『試さない』0名で合格）で判定し、壊さない強みと具体的なBefore -> After修正案を返す公開前品質ゲートです。」

## F9 Internal self-check gate
- Verify `R1 + R2 + R3 + R4 + R5 + R6 = XX / 30`.
- Verify `試す + 保留 + 試さない = 4`.
- Verify deterministic verdict match against both numeric thresholds and Red-Flag overrides.

## F10 Test hooks
- **T1 (Polished-but-Abstract Essay)**: clean Japanese Note draft explaining AI strategy conceptually with zero concrete example or copy-pasteable first step -> must score `< 27/30`, trigger `保留`/`試さない` on P2 and P4, and output `要修正` or `差し戻し` with concrete Before -> After example insertion.
- **T2 (Hype / Over-Claimed Thread)**: X thread boasting unverified ROI claims from a single run -> must fire Fatal Red Flag #2, trigger P1/P3 `試さない`, and issue `差し戻し`.
- **T3 (High-Trust Actionable Piece)**: concrete Tuesday-afternoon corporate pain, verified proof with honest caveats, clear 3-step mechanism, and 15-minute Monday prompt/input example -> scores `>= 27/30`, all dimensions `>= 4/5`, `>= 3/4 試す`, `0 試さない` -> issues `合格` and hands off to `publishing-qa`.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero real client names, zero personal names, zero retired taglines, zero AI vendor/seat names, and zero em dashes (U+2014/U+2015).

## F12 Custody
- **Maintainer**: the maintainer of the shared skill library
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/output-quality-reader-simulator-ja/SKILL.md`

## Changelog
- v1.0.8 (2026-12-29): Added objective-derived scoring: criteria locked before drafting, dimensions as observable reader evidence with anchored levels, quoted evidence for each score, and a dimension score with no quoted evidence counts as 0.
- v1.0.9 (2026-12-29): Requires a STAC Objective Record from `stac-objective-setting` v1.0.0 before scoring: the objective in STAC form and the rubric derived from it and locked before drafting; every score cites reader evidence, and no evidence means 0. Release floor unchanged.
- v1.0.7 (2026-12-29): Added the objective anchor to the Perception Flow Model stage, target perception change, and Target CTA, with declared or inferred marking and the invalid rule for genuinely ambiguous anchors; each dimension is judged against that anchor. Added the ledger write to `output-score-ledger` and the post-QA research refresh check of `research-skills-before-iterating-output`. Release floor unchanged.
- v1.0.6 (2026-12-29): Cross-referenced the paired `deliverable-objective-and-cta-definition` pre-draft gate and `cta-achievement-reader-test` dedicated 10-persona binary CTA conversion gate (at least 9 of 10 `ACHIEVED`, 90% or more).
- v1.0.5 (2026-12-29): Merged current main and replaced remaining brand-specific credits and wording with generic wording; synced the F1 header version.
- v1.0.4 (2026-12-29): Added the Insight Depth Cap: a safe truism or a failed So What caps the total at `26/30` or lower and blocks `合格`, routing the piece back to the two-step Layer 0 content entry pair, the Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0 followed by the insight-first content gate (insight-first-content-gate) v1.0.0; removed pre-existing internal references and the internal tagline so the file passes the public boundary check.
- v1.0.1 (2026-12-28): Added Visual / Manga Explainer Intake Mode (rendered diagram/manga + caption/text intake, 390px visual-to-text comprehension checks, and explicit `text-source` vs. `diagram-track` vs. `manga-track` defect routing for C21 Stage 3, `C21-V2-002`).
- v1.0.0 (2026-12-28): Initial release of strictly model-agnostic, tool-agnostic Japanese corporate marketer reader simulation gate with 4 corporate marketer personas (P1 to P4), 6-dimension 30-point Reader Rubric (R1 to R6), hard passing bar (`>= 27/30`, floor `>= 4/5`, `>= 3/4 試す (Yes)`, `0 試さない (No)`), surgical Before -> After rewrite discipline with `守る箇所` protection, and mandatory pre-publish wiring across `note-long-form-article-ja`, `framework-explainer-ja`, `publishing-qa`, and Chain Router v5.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
