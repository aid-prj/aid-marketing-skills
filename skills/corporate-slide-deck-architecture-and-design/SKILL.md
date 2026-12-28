---
name: corporate-slide-deck-architecture-and-design
legacy_id: SK-SD-001
version: "1.0.3"
description: "Universal, strictly model-agnostic and tool-agnostic corporate marketing slide deck architecture and design skill. Enforces Logical Structure First, Visuals Second across all 8 logical architecture principles (3 pre-design decisions, 5 locked premises, text skeleton first, horizontal storyline test, reader-subject action titles, standalone conclusion lines on data pages, executive summary and map first, 10-point storyline-first review), vertical proof per slide, logic-driven layout selection, and mode-matched Japanese corporate density. Outputs a copy-pasteable Japanese Markdown Slide-by-Slide Execution Packet by default."
---

# Corporate Slide Deck Architecture and Design (Universal Corporate Deck System)

## F1 Header block
Skill: Corporate Slide Deck Architecture and Design (Universal Corporate Deck System) | Slug: corporate-slide-deck-architecture-and-design | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.0.6 (2026-12-29) | Scope: Universal slide-deck architecture and design for any corporate marketing presentation: executive or ringi approval (稟議・経営承認), strategy readout (戦略共有), B2B/B2C sales briefing (営業・商談共有), monthly KPI review (月次KPI報告), campaign plan (施策・キャンペーン計画), and external partner pitch (社外パートナー提案).
Scope statement: this skill designs the complete logical architecture, storyline, slide-by-slide blueprint, and tool-neutral execution packet for any corporate marketing slide deck. It is strictly model-agnostic and tool-agnostic: the resulting Japanese Markdown Execution Packet works identically in any presentation editor, slide suite, or AI deck workflow with zero vendor or model lock-in. It enforces Logical Structure First, Visuals Second as a hard gate: no slide layout or visual specification is finalized until the plain-text storyline passes the horizontal and vertical proof tests. It never fabricates missing numbers (provisional values are explicitly tagged and tracked in an Assumption Ledger) and hands off finished slides to `readable-slide-design-check` for the final `PASS` / `FIX` / `HOLD` acceptance gate. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [ORIGINAL] Corporate Slide Architecture and Japanese Document Craft Synthesis (2026-12-28), distilling 8 transferable logical architecture principles and Japanese corporate visual-density standards.
- Evidence discipline:
  1. Logical structure precedes visual polish: polished slide styling masks logic defects during review, so the storyline must be agreed as a plain-text skeleton before slides are laid out.
  2. Real corporate decks fail most often when they are built for the presenter rather than the absent final approver, when detached pages (pricing, comparisons, schedules) lack standalone conclusions, or when topic-only headings hide logical leaps.
  3. Every figure, benchmark, or timeline claim must cite its source (period, scope, origin) or be explicitly marked `【仮値・本人感覚】` / `【要確認】` in the Assumption Ledger. Never invent data to make a slide look complete.
  4. All rules are strictly principles-only, model-agnostic, and tool-agnostic, with zero vendor, platform, or creator lock-in.

## F3 MANDATORY OUTPUT RULES
Credit line (required once in every delivery): `Credit: corporate-slide-deck-architecture-and-design`

### 1. Intake Pacing and Provisional Estimate Mode (UX Guardrails)
- **3 to 4 questions per turn cap**: never overwhelm a user with a long multi-field questionnaire. Ask at most 3 to 4 plain-Japanese questions per turn, prioritizing the final approver, the single decision ask, and the reading mode.
- **Plain Japanese in user dialogue**: keep internal codes, framework IDs, and English metadata tokens out of user-facing conversation (place optional metadata only in a clearly separated footer if requested).
- **Dual-Layer Display Rule (plain-Japanese packet labels)**: every label in the delivered packet (Deck Brief Header, Text Skeleton, 10-Point Review Log, Slide-by-Slide Execution Packet, Assumption Ledger, handoff note) is written in plain Japanese so a Japanese approver can forward it as-is. Use `デッキ概要`, `最終決裁者`, `単体で通じるべきページ`, `事実ベースの一言勝負メッセージ`, `前提5項目`, `閲覧モード`, `テキスト骨子`, `横の論理テスト（だから / なぜなら）`, `10点レビュー記録`, `スライド番号`, `全体地図上の位置`, `論理関係`, `レイアウト型`, `アクションタイトル`, `縦の根拠`, `表示・密度メモ`, `話し手・配布メモ`, `判定`, `残す点`, `直す点`, `修正区分`, `前提・仮値台帳`, and `次の確認`. English keys (`Deck Brief Header`, `Action Title`, `Vertical Proof Body`, `Verdict`, `Keep`, `Remove / Change`, `Fix Classification`) appear only inside an optional collapsible English metadata footer placed after the Japanese packet, and only when requested or during team handoff.
- **Provisional Estimate Mode (`【仮値・本人感覚】`) + Assumption Ledger (`前提・仮値台帳`)**: if exact figures, baselines, or stakeholder constraints are unavailable, do NOT block or refuse to draft. Proceed with clearly tagged provisional markers (`【仮値・本人感覚】` or `【要確認】`) and append an Assumption Ledger listing each assumption, impact if wrong, owner, and verification timing.

### 2. Hard Gate: Logical Structure First, Visuals Second (All 8 Logic Principles)
Complete Steps 2.1 through 2.8 in order before specifying slide layouts or visual styling.

**Mandatory content entry pair before Step 2.1 (v1.0.4):** before Step 2.1 (Three Pre-Design Decisions) and before any outline or layout, run the two-step content entry pair in order: the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the Layer 0 insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Their rules are not restated here. Step 2.1 starts only when the insight-first content gate returns PASS; on HOLD, or when the Friction Seed Record is missing, return to that pair.

#### 2.1 Three Pre-Design Decisions (Logic Principle 1: 着手前の3決定)
Lock these three decisions before outlining any slide:
1. **Final approver (`最終決裁者`)**: identify who actually signs off (often an executive or committee not present in the meeting) and their governing criteria (executives judge ROI, risk, and ease of internal explanation; field teams judge operational workload; procurement/legal judges terms and compliance). Order the deck by the final approver's criteria.
2. **Standalone-page requirement (`配布単体で通じるか`)**: list every page likely to be detached and forwarded without the presenter (price/estimate tables, competitor/option comparisons, schedules/roadmaps) and lock the requirement that each must stand alone in writing.
3. **One factual champion line (`事実ベースの一言勝負メッセージ`)**: write one verifiable, fact-and-number sentence that an internal champion can repeat verbatim to their own boss without embarrassment or inflated claims.

#### 2.2 Five Premises Locked Before Drafting (Logic Principle 2: 起草前の前提5項目)
Record all five premises explicitly:
1. **Audience and final approver (`読み手・最終決裁者`)**: primary reader, absent approver, and decision criteria.
2. **Single decision ask (`意思決定リクエスト`)**: the exact action requested (approve budget, pick option A over B, align quarterly KPIs, greenlight launch).
3. **Reading mode (`利用シーン・閲覧モード`)**: Projected/Live, Standalone Read-Ahead/Approval, or Executive Summary (selected via Section 3).
4. **Scope, stage, constraints, and "will not do" list (`スコープ・制約・やらないこと`)**: project/deal stage, page or time cap, mandatory inclusions, and explicit out-of-scope items.
5. **Evidence and provisional status (`根拠データと仮値の区分`)**: confirmed facts vs. `【仮値・本人感覚】` / `【要確認】` items.
- *Premise-first revision rule*: if stakeholder feedback is "that cannot work", revise the 5 premises before patching slide wording.

#### 2.3 Text Skeleton First (Logic Principle 3: テキスト骨子先決め)
Before designing any slide, write a plain-text skeleton containing three parts:
- **(a) Reader and decision ask**: 2 concise sentences stating who reads the deck and what they must decide.
- **(b) Page-by-page assertive sentences**: exactly 1 complete assertive sentence (fact + judgment) per planned slide. Never write topic labels (bad: `市場環境について`, `売上推移`; good: `導入済み40社のうち定着したのは12社にとどまり、初回設定の離脱が最大要因である`).
- **(c) One focused feedback question**: 1 concrete question asking the stakeholder to validate the storyline before visual production begins.
- **One-shot rule (same-response full packet)**: when the user asks for an immediate deck draft, or gives no instruction to stop at the skeleton, emit the skeleton together with its feedback question and continue in the same response to the full Slide-by-Slide Execution Packet. Mark every layout in that packet `骨子確認前の仮配置`. If the stakeholder's feedback changes the skeleton, revise from the skeleton and re-issue the affected slides. Never end the turn with only the skeleton unless the user explicitly asked for the skeleton alone.

#### 2.4 Horizontal Storyline Test (Logic Principle 4: 横の論理テスト「だから / なぜなら検定」)
Read ONLY the slide action titles from Slide 1 to the final slide (SCQA / Pyramid Principle):
- Every consecutive title pair must connect cleanly via `だから` (therefore) or `なぜなら` (because).
- Verify zero logical leaps, zero duplicate claims across pages, and zero high-priority reader objections left unanswered.
- Confirm the proposed solution and decision ask directly answer the opening problem statement.
- If any gap appears, fix the text skeleton before moving to slide layout.

#### 2.5 Reader-as-Subject and Action-Verb Headlines (Logic Principle 5: 読み手主語・行動動詞タイトル)
- Frame every slide headline with the reader, customer, or business outcome as the subject (not the presenter or internal team) paired with a concrete action or conclusion verb.
- Vary sentence endings across consecutive slides to avoid monotonous repetition, and carry over key transition nouns between adjacent slides so the reader follows the thread effortlessly.
- Prohibit bare noun/topic titles (`市場環境`, `施策一覧`, `今後の予定`) on every content slide.

#### 2.6 Standalone Conclusion Lines on Data-Heavy Pages (Logic Principle 6: 価格・比較・工程ページの単体結論行)
- Price/budget tables (`価格・見積`), option/competitor comparisons (`比較`), and schedules/roadmaps (`スケジュール・工程`) MUST carry a crisp standalone conclusion line ("so what") at the top plus concise written context (what the presenter would say aloud), so the page remains completely intelligible when detached and forwarded alone.

#### 2.7 Executive Summary, Overall Map, and Executive Contrast (Logic Principle 7: 結論・全体地図の先出しと対比・因果)
- **Summary and map first**: place the conclusion, decision ask, and full deck roadmap (`全体地図`) at the front (Slides 1-2). Present the reader's current situation and problem before any team or company self-introduction.
- **Appendix discipline**: move supporting tables, raw methodology, and tangential reference material to `Appendix（参考資料）`, and display current section position on long decks.
- **Executive contrast and causality**:
  - Contrast current state vs. desired future state explicitly.
  - On comparison pages, explain *why* differences exist rather than listing features.
  - Pair every opportunity with the concrete mechanism that captures it.
  - On problem-and-solution pages, explain *why* the problem remained unsolved until now.

#### 2.8 Ten-Point Storyline-First Review and 3-Bucket Classification (Logic Principle 8: ストーリー優先10点レビュー)
Run this 10-point check BEFORE visual specification:
- **Storyline checks (5 points)**:
  1. Reading only headlines in order forms a single coherent argument.
  2. Every adjacent slide connects with `だから` or `なぜなら`.
  3. The recommended solution directly answers the opening problem.
  4. Zero duplicate slides or overlapping claims.
  5. Every predictable approver question (ROI, cost, risk, workload, timeline) is answered on a dedicated page or Appendix.
- **Page-level checks (5 points)**:
  6. Each headline states a claim rather than restating a section title.
  7. Supporting evidence sits on the exact same page as its claim.
  8. The grammatical subject faces the reader/business, not the seller/presenter.
  9. Zero unsourced numbers or names (every figure has a source or `【仮値・本人感覚】` / `【要確認】`).
  10. Wording is plain Japanese the champion can forward to their boss (zero meaningless English headings or unrelated decoration).
- **Mandatory 3-bucket defect classification**: classify every finding into exactly one bucket before revising:
  - **Wording (`表現修正`)**: sharpen phrasing, subject, or verb without altering logic.
  - **Missing content (`論拠・要素不足`)**: supply missing evidence, source, or `【要確認】` flag.
  - **Rebuild structure (`構成やり直し`)**: reorder, merge, split, or cut slides to close a logical leap.

### 3. Audience, Decision Ask, and Reading Mode Selector
Select one primary Reading Mode and enforce its density and typography caps across the entire packet:

| Reading Mode | Primary Use Case | Core Page Cap | Body Font Floor | Whitespace Target | Writing & Layout Rule |
|---|---|---|---|---|---|
| **Projected / Live Presentation (`投影・口頭説明用`)** | Live talks, sales pitches, partner meetings with spoken narration | 8-15 slides (1-2 min/slide) | >= 18pt (titles >= 24-28pt) | >= 35-40% | Short scan lines, 1 visual focal point per slide, spoken nuance stays in speaker notes |
| **Standalone Read-Ahead / Approval (`配布・稟議資料用`)** | Ringi approval, pre-read memos, forwarded B2B proposals | 6-15 core + Appendix | >= 12-14pt (tables >= 10.5-11pt; titles >= 18-20pt) | >= 25-30% | Self-contained without voiceover; spoken explanation written into concise callouts and table "so what" columns |
| **Executive Summary (`経営層向け要旨`)** | Board/executive sign-off, monthly leadership KPI review | 3-7 core + Appendix | >= 14-16pt (titles >= 20-24pt) | >= 30-35% | Conclusion and decision ask on Slide 1-2; zero background filler; sharpest evidence only |

### 4. Vertical Proof Test and Logic-Driven Layout Selector
- **Vertical proof test (mandatory on every slide)**: every chart, table, diagram, and bullet on a slide MUST directly prove that slide's action title. Enforce MECE grouping, explicit causal or evidence links, and zero orphaned facts.
- **Logic-driven layout selection**: choose visual layouts *strictly* to mirror the logical relationship of the slide. Never use decorative templates or generic bullet walls.

| Logical Relationship on Slide | Mandatory Layout Pattern | Required Proof Element |
|---|---|---|
| Contrast / Current vs. Future / Trade-off | **2-column contrast (`2カラム対比`)** | Parallel rows with shared comparison axes and explicit delta callout |
| Multi-criteria Option Comparison / Pricing | **Matrix or comparison table with "so what" column (`示唆列付き比較表・マトリクス`)** | Explicit rightmost/bottom "so what" judgment column + standalone conclusion headline |
| Causation / Mechanism / Funnel / Workflow | **Process flow (`因果・プロセスフロー`)** | Directional arrows showing cause -> mechanism -> outcome, bottleneck highlighted |
| Sequence / Milestones / Ownership | **Timeline or roadmap (`タイムライン・工程表`)** | Dates/phases, owner per milestone, decision gates, standalone conclusion headline |
| Magnitude / Trend / Mix / Variance | **Chart-with-callout (`グラフ＋示唆コールアウト`)** | Fair chart (uncut zero-baseline bar axes, source, period) paired with highlighted insight |
| Headline Executive Metric / Impact | **KPI hero + driver breakdown (`KPIヒーロー＋要因分解`)** | 1 primary KPI + 2-3 MECE drivers explaining why it moved |
| Final Approval / Budget / Go-NoGo | **Decision gate card (`意思決定ゲート`)** | Decision item, options compared, recommended choice, impact/risk, immediate next step |

### 5. Visual System Guardrails (Tool-Neutral Specification)
Embed these visual guardrails in every Execution Packet so any downstream editor or workflow preserves readability:
- **Color cap**: maximum 4 colors (1 light neutral base, 1 dark readable text, 1 main structural/brand hue, 1 emphasis accent), using single-hue lightness steps for hierarchy.
- **Japanese typography and wrapping**: clean sans-serif Japanese pairing, explicit line-break discipline (avoid orphan 1-2 character wraps and awkward mid-phrase breaks), consistent full-width/half-width numerals and units, and generous outer margins.
- **Brand alignment**: when the organization maintains a Brand Holotype Model or brand visual guide, carry its locked palette and tone invariants into the packet without violating the 4-color readability cap.

### 6. Tool-Neutral Slide-by-Slide Execution Packet (Required Output Schema)
Deliver the finished architecture as a copy-pasteable Japanese Markdown packet containing:
1. **Deck Brief Header**: Deck Type, 3 Pre-Design Decisions (Final Approver, Standalone Pages, 1 Factual Champion Line), 5 Locked Premises, and Selected Reading Mode.
2. **Text Skeleton & Horizontal Storyline Proof**: Slide 1..Sn action titles connected explicitly with `だから` / `なぜなら`, confirming zero logical leaps.
3. **10-Point Storyline-First Review Log**: Pass/Fix status with 3-bucket classification (`表現修正` / `論拠・要素不足` / `構成やり直し`).
4. **Slide-by-Slide Execution Packet** (for every core slide + Appendix list):
   - `Slide #` & `Map Position` (e.g., `2/8: 課題構造`)
   - `Logical Relationship` & `Chosen Layout Pattern` (from Section 4)
   - `Action Title` (reader-subject + action verb; standalone conclusion on price/comparison/schedule)
   - `Vertical Proof Body` (MECE evidence blocks, table/chart spec with "so what" column or callout, source or `【仮値・本人感覚】`)
   - `Visual & Density Notes` (4-color emphasis target, whitespace/wrap guardrails)
   - `Speaker / Read-Ahead Note` (concise context for live talk or standalone reading)
5. **Assumption Ledger (`前提・仮値台帳`)**: every `【仮値・本人感覚】` / `【要確認】` item, impact, owner, and confirmation deadline.
6. **Next-Step Handoff (Mandatory Pre-Delivery Gate)**: explicit instruction to run `slide-quality-review-simulator-ja` (simulated Japanese executive presentation craft reviewer) BEFORE finalizing, exporting, or distributing (fixing any `差し戻し` or `要修正` defects and re-running until `合格` or `論理合格・描画後確認待ち` pre-render), and then run `readable-slide-design-check` on the Markdown Execution Packet now, and again on the rendered slides before distribution. A Markdown-only packet can receive `論理合格・描画後確認待ち` (English key `LOGIC PASS - VISUAL CHECK PENDING`, optional footer only) when Gate A and every observable Gate B principle pass; rendered-only checks (colors, density and font size, wrapping and overflow) stay marked `描画後確認` until the rendered slides are checked.

### 7. Inbound and Outbound Handoff Contracts
- **Direct inbound contracts**:
  - From `one-page-memo`: import the 1-page conclusion, evidence pillars, and decision ask directly into the 5 Premises and Text Skeleton. First read the inbound memo's Field 10 readiness verdict. Accept only a locked Field 9 memo whose Field 10 verdict is `READY FOR DECISION MEETING` or `READY FOR BOSS-AGREEMENT-KIT ATTACHMENT`. If the inbound memo is a `【仮ドラフト・要裏付け】` preview or Field 10 is `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`, emit only a bannered provisional deck skeleton (`【仮ドラフト・要裏付け】`), carry every `[要確認: ...]` slot into the Assumption Ledger as `【要確認】`, and state that formal ringi use waits for memo lock.
  - From `boss-agreement-kit`: import the boss's approval criteria, risk mitigations, and champion line into the 3 Pre-Design Decisions.
  - From `corporate-managing-up-and-alignment`: import stakeholder map and objection list into the Final Approver criteria and Storyline Review check #5.
  - From `sales-marketing-handoff-alignment`: import shared funnel definitions, lead criteria, and SLA gaps into B2B/B2C sales briefing slides.
  - From `presenting-results`: import verified KPI variance, attribution notes, and next-period actions into monthly KPI review or executive readout slides.
- **Mandatory outbound contract**:
  - First run `slide-quality-review-simulator-ja` as a mandatory pre-delivery quality gate on the Markdown Execution Packet (and again after visual rendering), looping on any `差し戻し` / `要修正` until `合格` (or `論理合格・描画後確認待ち` pre-render).
  - **Hard rule on failure (v1.0.5):** whenever the deck, its Execution Packet, or any slide fails a QA gate or receives substantive feedback, apply the Layer 0 delete and rebuild rule (delete-and-rebuild-rule) v1.0.0 instead of editing the failed output in place. This skill is maintained separately from this library's main branch and is named in prose here; its rules are not restated here.
  - Then hand off the Markdown Execution Packet now, and the rendered slides before distribution, to `readable-slide-design-check` for the paired `PASS` / `FIX` / `HOLD` acceptance gate (plus `論理合格・描画後確認待ち` for a Markdown-only packet) before external or executive distribution.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Are all 3 Pre-Design Decisions (final approver, standalone pages, 1 factual champion line) and all 5 Premises explicitly locked?
2. Was the plain-text skeleton written with 1 assertive sentence per page BEFORE layout specification?
3. Does reading ONLY the Slide 1..Sn action titles pass the `だから` / `なぜなら` horizontal storyline test with zero logical leaps?
4. Does every price, comparison, and schedule page carry a standalone conclusion headline?
5. Does every slide pass the vertical proof test (MECE evidence proving its own title, zero orphaned facts) and use a logic-matched layout (zero generic bullet walls)?
6. Did the 10-point storyline-first review classify every defect into wording (`表現修正`), missing content (`論拠・要素不足`), or rebuild structure (`構成やり直し`)?
7. Are all missing figures tagged `【仮値・本人感覚】` or `【要確認】` in the Assumption Ledger with zero fabricated numbers?
8. Is the output 100% model-agnostic, tool-agnostic, free of personal names/handles/vendor names/em dashes, and delivered in Japanese Markdown default?

## F5 Exclusions
- Does NOT recommend, require, or lock the user into any specific presentation software, slide vendor, or AI model.
- Does NOT fabricate statistics, market sizes, financial projections, or customer quotes.
- Does NOT replace final visual rendering inspection (owned by `readable-slide-design-check`), legal/compliance sign-off, or brand identity creation.
- Does NOT block progress when data is partial; uses Provisional Estimate Mode and Assumption Ledger instead.

## F6 No additions rule
- Keep the deck focused on the single locked decision ask. Push secondary data, deep background, and tangential ideas to Appendix or the "will not do" list rather than padding core slides.
- Never add decorative cover/divider bloat, meaningless English headings, or unrequested framework jargon.

## F7 Deviation classes
- **Class A (Storyline / Logic Break)**: missing decision ask, topic-only titles, broken `だから` / `なぜなら` chain, or orphaned facts -> must fix before layout specification.
- **Class B (Data / Honesty Gap)**: unsourced figure or unflagged assumption -> must tag `【仮値・本人感覚】` / `【要確認】` and log in Assumption Ledger.
- **Class C (Layout / Density Mismatch)**: generic bullet wall or wrong density for the selected Reading Mode -> remap to the Section 4 layout table and Section 3 density caps.

## F8 Reader layers
- **Plain layer (default user view)**: plain-Japanese executive summary of the storyline, Slide-by-Slide Execution Packet, and Assumption Ledger ready to copy into any slide workflow.
- **Technical / Governance layer (optional footer)**: internal review checklist log and handoff contract metadata, shown only when requested or during team handoff.

## F9 Internal self-check gate
- Confirm F4 items 1-8 all pass before emitting the final Execution Packet. If any Class A deviation remains, rebuild the text skeleton first rather than shipping a weak layout.

## F10 Test hooks
- **Test 1 (Executive / Ringi Approval)**: given a budget request with partial ROI data, locks the absent approver's criteria, produces a standalone read-ahead packet with `【仮値・本人感覚】` tagged in the Assumption Ledger, and passes the `だから` / `なぜなら` title test.
- **Test 2 (Standalone Detached Page)**: detaching the pricing or schedule slide from the packet still yields a clear, self-contained conclusion line and written context.
- **Test 3 (Bullet-Wall Elimination)**: given a draft of 6 topic-labeled bullet slides, rewrites all titles to reader-subject action verbs and maps every slide to a specific logic-matched layout pattern.
- **Test 4 (Text-Only Runtime)**: produces a complete, immediately usable Japanese Markdown Execution Packet with zero PNG dependency.

## F11 No leakage
- Never expose internal self-check scratchpads, raw framework IDs, or personal/client/vendor names in user-facing output.

## F12 Custody
- Owned and maintained by the maintainer of the shared skill library under the corporate marketing execution skill suite. Paired directly with `readable-slide-design-check` for end-to-end slide quality assurance.

## Procedure
1. **Intake (max 3-4 plain-Japanese questions/turn)**: capture deck type, final approver, single decision ask, reading mode, and available evidence (or enter Provisional Estimate Mode).
2. **Lock 3 Pre-Design Decisions & 5 Premises**: define approver criteria, standalone pages, 1 factual champion line, scope, and "will not do" list.
3. **Draft Plain-Text Skeleton**: write 2-sentence reader/decision brief, 1 assertive sentence per slide, and 1 feedback question. **One-shot rule**: emit the skeleton with its feedback question and continue in the same response to the full Execution Packet, marking layouts `骨子確認前の仮配置`; revise from the skeleton if feedback changes it.
4. **Run Horizontal Storyline Test**: verify Slide 1..Sn titles connect with `だから` / `なぜなら`, place executive summary + overall map first, and apply executive contrast/causality.
5. **Run 10-Point Storyline-First Review**: classify every defect into `表現修正`, `論拠・要素不足`, or `構成やり直し` and resolve structural issues first.
6. **Build Vertical Proof & Logic-Driven Layouts**: verify MECE proof per slide, assign Section 4 layouts, enforce standalone conclusion lines on price/comparison/schedule pages, and apply Section 3 mode-matched density + Section 5 visual guardrails.
7. **Emit Execution Packet & Assumption Ledger**: output the copy-pasteable Japanese Markdown packet and route finished slides to `readable-slide-design-check`.

## Elements
- 3 Pre-Design Decisions Brief (final approver, standalone pages, 1 factual champion line)
- 5 Locked Premises + "Will Not Do" List
- Reading Mode Selector (Projected/Live vs. Read-Ahead/Approval vs. Executive Summary)
- Plain-Text Skeleton & Horizontal Storyline Proof (`だから` / `なぜなら`)
- 10-Point Storyline-First Review Log (3-bucket classification)
- Logic-to-Layout Deterministic Table & Vertical Proof Spec
- Tool-Neutral Slide-by-Slide Execution Packet (Japanese Markdown)
- Assumption Ledger (`前提・仮値台帳`) & Handoff Contracts

## Changelog
- v1.0.6 (2026-12-29): Replaced brand-specific names in the header, body, and credit line with generic wording.
- v1.0.5 (2026-12-29): Added a hard rule routing QA failures and substantive feedback to the Layer 0 delete and rebuild rule (delete-and-rebuild-rule) v1.0.0; synced the F1 header version. Cross-reference only, no duplicated rules.
- v1.0.4 (2026-12-29): Wired the two-step Layer 0 content entry pair, the Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0 followed by the insight-first content gate (insight-first-content-gate) v1.0.0, as a mandatory step before Step 2.1 (Three Pre-Design Decisions); removed a pre-existing internal wiring line so the file passes the public boundary check. Cross-reference only, no duplicated rules.
- v1.0.2 (2026-12-28): Wired `slide-quality-review-simulator-ja` as a mandatory pre-delivery simulated executive review gate before final deck export/handoff (loop until `合格` / `論理合格・描画後確認待ち`, then complete rendered visual check via `readable-slide-design-check`).
- v1.0.1 (2026-12-28): Polish pass. Restored legacy_id SK-SD-001; added Dual-Layer Display Rule with plain-Japanese packet labels and optional English metadata footer; added one-shot rule for same-response full packet with `骨子確認前の仮配置` layout tags; added Field 10 readiness check on `one-page-memo` inbound handoff with provisional skeleton and `【要確認】` carry-over; aligned handoff to run `readable-slide-design-check` on the Markdown packet now and again on rendered slides, with `論理合格・描画後確認待ち` and `描画後確認` states.
- v1.0.0 (2026-12-28): Initial release of universal, model-agnostic, tool-agnostic corporate slide deck architecture and design skill incorporating all 8 logical architecture principles, mode-matched Japanese corporate density rules, logic-driven layout selection, dual-mode Markdown-first output, and inbound/outbound handoff contracts.

## Dual-Mode Terminal Output (Markdown Default + Optional Visual Card)
- **Default (always delivered, works in every text-only runtime)**: deliver the complete, copy-pasteable Japanese Markdown Slide-by-Slide Execution Packet, Horizontal Storyline Proof, and Assumption Ledger directly in the response. Never block or mark output incomplete when image rendering is unavailable.
- **Optional visual summary card**: only when an image-rendering runtime is explicitly available and requested, optionally render a single compact storyline-map preview card alongside the Markdown packet.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
