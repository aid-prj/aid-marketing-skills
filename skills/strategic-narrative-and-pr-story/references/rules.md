
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

For visuals, follow the [theme rules](../../../templates/theme.md). Show how colors, type and style fit the brand strategy, identity or user input. Use neutral grayscale only as fallback. Never copy slide colors into logos.

## F1 Header block
Skill: Strategic Narrative and PR Story Architecture | Canonical slug: strategic-narrative-and-pr-story | Author credit: Andy Raskin (2016-2018) and Japanese Corporate Public Relations practice, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28) | Scope: Master narrative and PR story architecture sitting above individual campaigns, decks, press releases, and social posts so a Japanese corporate brand or movement tells one coherent overarching story across PR, executive communications, sales, and content (B2B, B2C, SaaS, and corporate brand organizations).
Scope statement: this skill produces only the ten-field Strategic Narrative and PR Story Record specified at F3 (strategic anchor and narrative mandate, World Shift contrasting Old Game vs. New Game, Structural Enemy naming the broken status quo without attacking people, concrete and verifiable Promised Land, Obstacles and Verifiable Proof Points with anti-hype guardrails, four-part Narrative-to-Channel Translation Matrix covering PR and media angles, executive and internal alignment, customer and brand story handoffs, and a Build-in-Public editorial beat map with a single-page master narrative summary, plus chain wiring and readiness verdict). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or software vendors, and works inside whatever tool or workflow the corporate marketer already uses. It does not replace upstream Chain C1 root-problem diagnosis or the Chain C2 Stage 5 Brand Holotype Model lock, does not draft final press releases, landing pages, or single social posts (it hands those off to C5 and C6 content and PR execution and downstream Japanese writing/QA skills), and never fabricates statistics, case studies, or milestones. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Stop-and-ask and escalation gates
- Missing or unverified Chain C1 strategy lock (no locked positioning or Stage 0 Root-Problem): stop, issue `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY`, and fire **E5** to Chain C1.
- Required Brand Holotype Model not yet locked at Chain C2 Stage 5 (and the request is not an executive or movement narrative entered after Chain C1): stop and issue `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` until Chain C2 Stage 5 locks it.
- Product-first or self-centered opening in Field 2 ("Our company launched X..."): reject and rewrite to open with the undeniable World Shift (Old Game vs. New Game) and Japanese 社会課題・時流接続.
- Personal or competitor attack in Field 3: reject immediately and reframe the enemy as a broken system, outdated incentive, or obsolete assumption.
- Unverified hype claim in Field 4 or Field 5 (unbacked superlatives, invented statistics, or unverified "industry-first" wording): mark `HOLD - UNVERIFIED CLAIM` and exclude from external copy until verified via `fact-checking-ja`.
- Promotional fluff in Field 9 Build-in-Public beats (self-congratulatory posts with no verified milestone or reader takeaway): reject and require a real dated milestone plus concrete practitioner takeaway.
- Live crisis or public incident interrupting narrative or PR work: fire **E2** to Chain C10 immediately, logging `paused_chain` and `paused_stage`.

## F5 Exclusions
- Not a press release generator, ad copywriter, or single-post social writer; sits above individual campaigns as the master narrative spine and hands execution to C5 and C6 content and PR execution and Japanese writing/QA skills.
- Never attacks named competitors, individuals, or customers personally; the enemy is always a broken status quo or structural assumption.
- Never invents market trends, statistics, customer quotes, awards, or milestones; absent proof stays marked "not supplied" (要確認) and held out of external messaging.
- Never bypasses the Chain C1 strategy lock, the Chain C2 Stage 5 Brand Holotype Model where required, or pre-release verification (`stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`).
- Strictly model-agnostic and tool-agnostic: never names, compares, or recommends specific AI models or software vendors.

## F6 Corporate Production Layer additions (v1.0.0)
- Adds the v1.0.0 Corporate Production Layer on top of the Strategic Narrative and Japanese PR primary sources:
  1. Deterministic inbound contract after Chain C2 Stage 5 (Brand Holotype Model via `brand-holotype-model`), with the Chain C1 strategy lock (`ficc-strategy-quadrant`, Stage 0 Root-Problem) and `corporate-marketing-intake`, optional entry after Chain C1 for an executive or movement narrative, and the E5 strategy-verification gate.
  2. Four-part Narrative-to-Channel Translation Matrix (PR & Media 4-lens cards, Executive & Internal Alignment, Customer & Brand Story handoffs, and Build-in-Public Editorial Beat Map).
  3. Explicit Anti-Hype Guardrail Table tying every narrative claim to verified [SUPPLIED] proof points and `fact-checking-ja`.
  4. Outbound wiring into C5 and C6 content and PR execution (Chain C2 Stage 8 where leadership sign-off is pending), `ficc-one-page-memo`, `manager-alignment-and-budget-discussion`, `storybrand-sb7`, `story-spine`, and the Japanese QA route `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`, with `strategy-as-a-story` as an upstream consistency anchor and `ai-writing-brand-voice-check` as the team standard, plus the four-condition Delivered-Sheet Gate at F9.

## F7 Output packaging
Deliver the response in three clean parts:
- ① **Plain executive summary (Japanese)**: 3 to 5 lines stating the World Shift, Structural Enemy, verifiable Promised Land, primary PR/channel focus, and readiness verdict.
- ② **Strategic Narrative and PR Story Record**: all ten fields from F3 in exact order, including the standalone copy-ready One-Page Master Narrative Summary in Field 9 and the exact F3 credit line at the end.
- ③ **Immediate next action**: one concrete step (for example: circulate the Field 9 Master Narrative Summary for executive alignment via `ficc-one-page-memo`, hand PR Angle Cards and Beat Map to C5 and C6 content and PR execution, or verify the listed `HOLD - UNVERIFIED CLAIM` items via `fact-checking-ja`).

## F8 Plain explanation layer (chartered)
Why one master narrative sits above individual campaigns:
- **自社紹介ではなく「世界の変化」から始める**: 記者も経営層も顧客も、最初に知りたいのは「いま何がどう変わっていて、放置すると何が困るのか」です。旧ゲームと新ゲームの対比で時流に接続します。
- **敵は「人」ではなく「壊れた構造」**: 特定の他社や個人を攻撃すると反発と炎上リスクを招きます。古い前提や構造的なボトルネックを共通の敵にすることで、メディアも社内も顧客も味方にできます。
- **根拠のない誇大表現はすべて保留する**: 約束の地と主張は、必ず検証済みの事実・仕組み・実績と1対1で結びつけます。裏付けのない言葉は外部発信から外すことで、企業の信頼を守ります。
- **1本の背骨から広報・経営・営業・発信へ展開する**: 広報の切り口、社内稟議、顧客ストーリー、日々の発信ビートを同じ背骨から翻訳するため、施策が増えてもメッセージがぶれません。

## F9 Quality gates and Delivered-Sheet Gate
Before releasing any output, verify every gate:
- All ten F3 fields are present in exact order, with zero fabricated statistics, trends, quotes, or milestones.
- Field 1 verifies the Chain C1 strategy lock (`ficc-strategy-quadrant`, Stage 0 Root-Problem) and the Chain C2 Stage 5 Brand Holotype Model (`brand-holotype-model`) where required; if the strategy lock is unverified, E5 hold is triggered.
- Field 2 opens with the undeniable World Shift (Old Game vs. New Game and 社会課題・時流接続), never with a product-first pitch.
- Field 3 names a structural enemy or broken assumption with zero personal or competitor attacks.
- Field 4 separates the verifiable Promised Land from excluded hype.
- Field 5 maps every claim to a `VERIFIED [SUPPLIED]` proof point or flags it `HOLD - UNVERIFIED CLAIM`.
- Fields 6 to 9 cover all four translation channels (PR 4-lens angle cards, Executive alignment handoffs, Customer story handoffs, and non-promotional Build-in-Public Editorial Beat Map plus standalone Master Narrative Summary).
- Field 10 states exact inbound (Chain C1 strategy lock plus Chain C2 Stage 5 Brand Holotype Model), outbound (C5 and C6 content and PR execution, and downstream skills) handoffs, E2 crisis guard, one readiness verdict, the precedence rule, and the HOLD return and resume rule.
- **Delivered-Sheet Gate** (whenever a visual summary card or delivered sheet is produced alongside the record):
  1. Visual hierarchy fits one clean sheet with readable Japanese text and zero clipping or overlap.
  2. Exact match to this run’s ground, text and accent.
  3. Zero internal skill IDs, evidence labels, or builder commentary on the delivered sheet.
  4. **Resolved facts only / zero open unknowns on delivered sheet**: every figure, milestone, and claim shown on a delivered sheet is resolved and verified; unresolved items stay in the working `HOLD` list until verified.
- Terminal PNG image gate (when a visual summary card is requested): the PNG exists on disk and passes visual inspection; if rendering fails, stop and report `BLOCKED/INCOMPLETE`.

## F10 Test hooks
- T1 (Chain C2 Stage 5 to C5 and C6 full narrative build): Chain C1 strategy lock (`ficc-strategy-quadrant`, Stage 0 Root-Problem) and Chain C2 Stage 5 Brand Holotype Model (`brand-holotype-model`) arrive, and leadership sign-off for external PR rollout is recorded -> Fields 1 to 9 construct the narrative spine and four-channel translation matrix; Field 10 issues `READY FOR C5 AND C6 CHANNEL EXECUTION` and routes external drafts through `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `pre-publication-check`.
- T2 (Competitor-attack guardrail): Requester submits draft framing "Legacy Competitor X is incompetent and overcharges clients" -> F4 and Field 3 reject the personal/competitor attack and reframe the enemy as the structural legacy incentive model that rewards hours billed over measurable customer outcomes.
- T3 (Anti-hype and missing proof hold): Requester claims "Industry's first solution that guarantees 3x ROI" with zero verified data -> Field 4 places the superlative in the Hype Separation Box, Field 5 marks the claim `HOLD - UNVERIFIED CLAIM`, and Field 10 issues `HOLD - MISSING EVIDENCE OR UNVERIFIED STRATEGY` until verified via `fact-checking-ja`.
- T4 (PR media angle 4-lens check): Corporate launch has only a product feature list -> Field 6 connects the launch to Japanese 社会課題・時流接続 across 社会性, 新規性, 当事者性, and ニュースフック, producing trade and business press angle cards backed by verified field evidence.
- T5 (Executive alignment and budget defense handoff): Marketing team needs leadership buy-in for a 6-month narrative and PR program, and all pillars are verified but leadership sign-off is not recorded -> the Field 10 precedence rule selects `READY FOR EXECUTIVE ALIGNMENT` over `READY FOR C5 AND C6 CHANNEL EXECUTION`, handing the specific approval ask to `ficc-one-page-memo` and ongoing executive cadence to `manager-alignment-and-budget-discussion`.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, the Field 9 Standalone One-Page Master Narrative Summary, or any delivered PNG sheet. Canonical skill slugs appear in ② only where Field 1, Fields 5 to 10, or F4/F6 handoff contracts require them.

## F12 Custody
Every change is saved as a new version beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs are added or changed, with zero duplicate IDs or slugs.
