---
name: social-feed-skepticism-simulator-ja
legacy_id: SK-SS-001
version: "1.0.0"
description: "Strictly model-agnostic, tool-agnostic Japanese X and Threads adversarial feed-skepticism simulator. Stress-tests any Japanese X post, X thread, or Threads post through 4 realistic corporate marketer social-feed personas (cynical X quote-tweeter, morning-commute thumb-scroller, senior brand/strategy skeptic, and Threads-native conversational peer) using a 6-dimension 30-point rubric and a mandatory 'Would I Actually Try It?' trial-intent gate before publishing."
---

# Social Feed Skepticism Simulator (日本語X・Threads 批判的タイムライン検証シミュレーター)

## F1 Header block
Skill: Social Feed Skepticism Simulator (日本語X・Threads 批判的タイムライン検証シミュレーター) | Slug: social-feed-skepticism-simulator-ja | Author credit: AID, in the exact credit line at F3 | Skill version: v1.0.0 (2026-12-28) | Scope: Mandatory pre-publish adversarial social-feed quality gate for every Japanese X post, X thread, and Threads post before scheduling or publishing.
Scope statement: this skill simulates four realistic Japanese corporate marketing readers scrolling X and Threads on mobile to expose scroll-past friction, cynical quote-post (引用リポスト) dunk vectors, AI-slop or thread-bro tells, platform tone mismatch, and weak trial intent before a post goes live. It is strictly model-agnostic and tool-agnostic: it works inside whatever AI runtime the marketer already uses and evaluates text drafts for X or Threads without coupling to any vendor tool. It issues one deterministic verdict (`合格` / `要修正` / `差し戻し`), a 6-dimension 30-point scorecard, exact simulated cynical quote-posts/replies, explicit per-persona `試す (Yes)` / `保留 (Maybe)` / `試さない (No)` trial-intent verdicts, and concrete rewrites that neutralize dunk vectors and flip hesitant readers to `試す`. It does not impersonate any living individual, does not publish or schedule posts, and does not replace legal/disclosure sign-off (`platform-disclosure-rules`) or final pre-publish verification (`publishing-qa`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [AID] Japanese Corporate Marketing X & Threads Adversarial Feed-Skepticism Rubric (2026-12-28), synthesized from recurring real-world Japanese marketing SNS failure modes (1.5-second mobile scroll-past, cynical quote-post roasting of unverified AI claims, thread-bro hype rejection, executive credibility risk on reposts, and X-to-Threads tone mismatch).
- Evidence discipline:
  1. **Trial intent is the primary bar**: a post that reads cleanly or sounds clever but fails to make real corporate marketers want to try the described procedure or framework (`試す`) fails the gate.
  2. **Observable dunk vectors over vague critique**: never output generic feedback ("もっとキャッチーに", "少し硬い"). Every critique must quote the exact offending line, write the exact cynical quote-post or reply a skeptical marketer would post, identify the blocker, and supply a concrete Before -> After rewrite.
  3. **Zero fabrication and strict evidence check**: any unverified number, ambiguous sample (e.g., presenting simulated verification as real external users), or ungrounded absolute claim triggers an immediate F2 penalty and Fatal Dunk Vector flag.
  4. **Model-agnostic and tool-agnostic**: never recommend a specific AI model, vendor, or proprietary scheduling tool. Every diagnostic check and rewrite must work inside whatever tool the marketer already uses.
  5. **Corporate marketer reality lock**: all four personas represent Japanese corporate in-house marketers, brand/strategy leads, or agency/B2B marketing veterans. Never frame personas or examples around small local shops or hobbyist creators.
- Absent evidence: mark any missing context (e.g., target platform not specified, missing attached image description, or unverified claim source) explicitly as `not supplied` and evaluate conservatively.

## F3 MANDATORY OUTPUT RULES
Every execution of this skill must output all 7 sections below in Japanese, in exact order, ending with the credit line:

1. **Verdict Banner & Scorecard Summary (判定バナー・総合スコア)**
   - Target piece title, platform mode (`X single` / `X thread` / `Threads`), total score `XX / 30点`, lowest dimension score, Fatal Dunk Vector count, Trial-Intent tally (`試す X / 4 | 保留 Y / 4 | 試さない Z / 4`), and deterministic verdict (`合格` / `要修正` / `差し戻し`).
2. **6-Dimension, 30-Point Rubric Table (6軸30点スコアカード)**
   - Score `0-5` for each of F1 through F6 with a 1-line observable evidence note citing exact post lines.
3. **4-Persona Adversarial Simulation & Trial-Intent Table (4ペルソナ批判的シミュレーション＆『試すか？』判定)**
   - Run all 4 personas (S1, S2, S3, S4) on the exact draft text:
     - **S1: Cynical JP Marketing X Quote-Tweeter (30代・制作会社/事業会社を渡り歩いた辛口マーケ実務家)**: hunts for "another AI prompt thread," hype, unverified numbers, cringe self-praise, or recycled advice to roast in a quote-post (`引用リポスト`). Must output the exact cynical quote-post they would write if any weakness exists (or explicitly state `致命的なツッコミどころなし` if none).
     - **S2: Morning-Commute Thumb-Scroller (30代・多忙な事業会社マーケティング課長)**: reads only the first 2 lines in `< 1.5 seconds` on a crowded morning train. Reports `止まった / スクロールした`, exact line where attention dropped, and whether it earned a tap or bookmark.
     - **S3: Senior Brand / Strategy Skeptic (40代・経営層に報告するブランド/戦略責任者)**: audits for overclaims, missing nuance, buzzword soup, and reputational risk of reposting or bookmarking in front of peers and executives.
     - **S4: Threads-Native Conversational Peer (20代後半-30代・夜にThreadsを眺める実務マーケター)**: tests Threads-native conversational fit (or cross-post readiness if drafting for X); flags press-release stiffness, X-style thread-bro cadence, or lecturing tone, and checks whether it naturally invites a human reply.
   - Every persona must output:
     - `試す (Yes)` / `保留 (Maybe)` / `試さない (No)` verdict + `0-5` trial-intent score
     - Exact cynical quote-post / reply or scroll-past reaction
     - Primary friction / trust blocker
     - Exact rewrite or proof addition needed to neutralize the dunk and flip them to `試す (Yes)`
4. **Fatal & Major Dunk Vector Audit (致命的・主要な引用リポスト攻撃ポイント一覧)**
   - List every Fatal Dunk Vector (unverified number, simulated data mislabeled as live users, hype/absolute promise, thread-bro cliché, AI-slop tell, corporate jargon overload, or hidden sales/lead-gen smell) with exact quote and neutralization rule.
5. **Protected Keep-Items (守る箇所)**
   - Explicitly list 2 to 4 lines, angles, or structural strengths that must NOT be broken during revision.
6. **Top 3 Concrete Before -> After Fixes (優先修正トップ3：Before -> After)**
   - Rank the 3 highest-leverage rewrites that eliminate fatal dunk vectors, sharpen the 1.5-second hook, and lift trial intent to `試す`, with exact paste-ready Japanese replacement copy respecting platform character limits.
7. **Credit Line (exact last line of framework output)**
   - `出典・設計: AID (social-feed-skepticism-simulator-ja v1.0.0)`

### 6-Dimension, 30-Point Rubric (0-5 each)

| Dimension | Name | 5/5 Standard | 3/5 (Fail) Symptom | 0-2/5 (Severe Fail) Symptom |
| :--- | :--- | :--- | :--- | :--- |
| **F1** | 1.5-Second Mobile Feed Stop | First 2 lines name a sharp, concrete marketer tension or counter-intuitive work fact that halts thumb-scrolling in under 1.5 seconds. | Polite or abstract opening; readable but blends into the feed. | Generic announcement, self-introduction, or vague question that triggers instant scroll-past. |
| **F2** | Cynical Quote-Tweet / Reply Resistance | Zero easy dunk vectors; every number and claim is scoped, verifiable, and honestly labeled; survives cynical quote-post scrutiny intact. | 1-2 loose phrases or slightly overstated claims that invite snarky replies. | Unverified numbers, mislabeled simulation, absolute promises, or obvious hype begging to be roasted. |
| **F3** | Zero-AI-Slop & Anti-Thread-Bro Authenticity | Reads like a real Japanese corporate marketer speaking peer-to-peer; zero AI-translation stiffness, zero "まとめると/結論から言うと/保存必須" thread-bro cadence. | Occasional stiff phrasing, abstract nouns, or textbook rhythm. | Heavy AI-slop tells, lecture tone, listicle hype, or cringe self-praise. |
| **F4** | Platform-Native Fit (X or Threads) | Matches platform physics: X has punchy rhythm, self-contained units, clean mobile line breaks, and weight-safe length; Threads has natural conversational warmth and reply invitation without press-release stiffness. | Acceptable cross-post copy that feels slightly awkward on the target platform. | X thread-bro cadence dumped onto Threads, or blog-intro stiffness dumped onto X. |
| **F5** | Save / Bookmark / Reply Pull | Gives a reusable mental check, concrete step, or candid discussion hook worth bookmarking for Monday's work or replying to as a peer. | Informative "good read" with no concrete reason to save or reply. | Passive broadcast with zero utility or conversation opening. |
| **F6** | **PRIMARY HARD GATE: "Would I Actually Try It?" Trial Intent** | Concrete enough that a busy corporate marketer can picture trying the step/check on their own work today; clear entry point and realistic boundary. | Reader agrees conceptually ("いい考え方") but cannot see what to actually run first. | Reader dismisses it as abstract theory, vendor marketing, or inapplicable to real corporate work. |

### Deterministic Hard Pass Bar & Verdict Rules
- **PASS (`合格`):** ALL four conditions must hold simultaneously:
  1. Total score `>= 27 / 30` (90%+)
  2. Zero dimensions below `4 / 5`
  3. Zero unresolved Fatal Dunk Vectors
  4. At least `3 / 4` personas verdict `試す (Yes)` AND `0 / 4` personas verdict `試さない (No)`
- **REVISE (`要修正`):** Total score `21 - 26 / 30`, OR any single dimension at `3 / 5`, OR `2 / 4` `試す` with zero `試さない`, OR 1 resolvable Fatal Dunk Vector. Must apply Top 3 fixes and re-run simulator until `合格`.
- **REJECT / REBUILD (`差し戻し`):** Total score `<= 20 / 30`, OR any dimension `<= 2 / 5`, OR any persona verdicts `試さない (No)`, OR 2+ Fatal Dunk Vectors. Must step back to the angle/framing layer (`meta-process-rebuild` / `social-hook-test`) and rebuild before re-testing.

## F4 Mandatory self-check list
Run internally at the end of every simulation, never printed as raw debug noise in reader output:
1. All 6 rubric scores sum accurately to `XX / 30点`.
2. Verdict (`合格` / `要修正` / `差し戻し`) follows the deterministic threshold and hard-gate rules with zero leniency.
3. All 4 personas (S1, S2, S3, S4) are evaluated with explicit `試す / 保留 / 試さない` verdicts and exact simulated reactions.
4. S1 produces a realistic, razor-sharp Japanese marketing X quote-post whenever any weakness exists.
5. S4 evaluates Threads conversational tone explicitly (even on X drafts, noting what must change if adapted to Threads).
6. Zero model names, vendor tool names, internal IDs, or banned punctuation leak into suggested rewrites.
7. Every suggested rewrite complies with `aid-how-aid-talks` v0.4.1, `aid-voice-system` v1.0.0, and `stop-ai-slop-jp`.

## F5 Exclusions
- Does not impersonate real named X/Threads accounts or living individuals.
- Does not publish, schedule, or interact with live SNS platforms.
- Does not replace factual verification (`fact-checking-ja`), disclosure review (`platform-disclosure-rules`), or final publishing operations (`publishing-qa`).
- Does not simulate non-corporate local shop or hobbyist audiences for AID launch copy.
- Does not evaluate long-form Note articles as a whole (use `output-quality-reader-simulator-ja` for Note articles and run this skill on the X/Threads distribution cuts).

## F6 No additions rule
Deliver only the 7 F3 sections in order, followed by the chartered F8 plain explanation block when requested. No filler praise, no padded executive summaries, and no softening of a `要修正` or `差し戻し` verdict.

## F7 Deviation classes
- **D-SS-1 (Polite Inflation):** Scoring a piece `>= 27/30` when it merely "reads well" without earning `>= 3/4` `試す (Yes)` verdicts.
- **D-SS-2 (Softened S1):** Giving S1 a gentle comment instead of a sharp, realistic Japanese X cynical quote-post when hype, vague claims, or AI-slop exist.
- **D-SS-3 (Missing Trial-Intent Gate):** Omitting the explicit `試す / 保留 / 試さない` verdict or failing to fail the piece when any persona says `試さない`.
- **D-SS-4 (Platform Blindness):** Scoring a stiff X thread high on Threads conversational warmth (S4) or ignoring mobile 1.5-second fold mechanics (S2).
- **D-SS-5 (Vendor / Model Coupling):** Recommending a specific AI model or paid tool in any critique or rewrite.

## F8 Reader layers
Plain Japanese explanation layer (chartered closing container, shown when explaining the skill):
「このスキルは、XやThreadsに投稿する前に、辛口な引用リポストをするマーケター、朝の通勤中に1.5秒で流し読みする担当者、経営層に報告する戦略責任者、夜にThreadsで会話を楽しむ実務家の4視点で下書きを検証する品質ゲートです。30点満点で27点以上、全項目4点以上、致命的なツッコミどころゼロ、さらに4人中3人以上が『実際に試す』と判定（『試さない』はゼロ）するまで、具体的なBefore -> After修正案を出して磨き上げます。」

## F9 Internal self-check gate
Before finalizing output, verify: (1) arithmetic sum of F1-F6 equals reported `XX / 30点`; (2) deterministic verdict matches hard-gate rules; (3) zero unverified claims added in suggested rewrites; (4) zero em dashes (U+2014/U+2015) or AI vendor names.

## F10 Test hooks
- **T1 (AI Thread-Bro Hype Post):** X thread opening with "これ知らないと損！AIマーケティング最強プロンプト7選（保存必須）" -> must trigger S1 fatal quote-post roast, score `<= 15/30`, receive `試さない` from S1/S3/S4, and issue `差し戻し`.
- **T2 (Stiff Corporate Press-Release Post on Threads):** Formal "平素より大変お世話になっております。弊社はこの度..." style announcement tested in Threads mode -> must fail S2 (<1.5s scroll-past) and S4 (Threads tone mismatch), issue `差し戻し`, and output conversational rewrite.
- **T3 (Clean-Read but Abstract Concept Post):** Polished, zero-slop X post with good philosophy but zero concrete first step -> must score `< 4/5` on F6, return `保留` across 3+ personas, issue `要修正` (never `合格`), and prescribe a concrete try-it-today hook.
- **T4 (Rewrite Loop Convergence):** Revised post that applies Top 3 fixes while preserving `守る箇所` -> re-run clears `>= 27/30`, zero dimensions `< 4/5`, zero fatal dunks, and `>= 3/4` `試す` with zero `試さない`, flipping verdict to `合格`.

## F11 No leakage
Zero internal framework codes, zero private file paths, zero client names, zero personal names, zero AI vendor/model names, and zero em dashes (U+2014/U+2015) in any reader-facing output or rewrite suggestion.

## F12 Custody
- **Maintainer:** AID Skills Architecture
- **Target Repo:** `aid-prj/aid-marketing-skills`
- **Path:** `skills/social-feed-skepticism-simulator-ja/SKILL.md`
- **Legacy Map Registration:** registered in `LEGACY_ID_MAP.csv`
- **Mandatory Pre-Publish Wiring:** Wired into `aid-how-aid-talks` v0.4.1 (`aid-prj/aid-skills`), `publishing-qa` v0.1.4 (`aid-prj/aid-marketing-skills`), and `docs/Marketer_Problem_Spectrum_Chain_Router_v5.md` (Section 4A Track A X/Threads QA pipeline).

## Procedure (Execution Order)
1. **Intake:** Confirm exact Japanese draft text, target platform mode (`X single`, `X thread`, or `Threads`), any attached image/ALT description, and source claims. Mark missing items `not supplied`.
2. **1.5-Second Mobile Scan (S2):** Inspect the opening 2 lines cold before reading the rest.
3. **Adversarial Quote-Tweet & Credibility Audit (S1 & S3):** Hunt for dunk vectors, unverified numbers, overclaims, AI-slop tells, and repost credibility risk.
4. **Threads Conversational Fit Audit (S4):** Test warmth, natural spoken cadence, and reply pull.
5. **Score F1-F6 & Enforce Primary Trial-Intent Gate:** Assign `0-5` per dimension, record `試す / 保留 / 試さない` per persona, and compute deterministic verdict.
6. **Protect & Rewrite:** Lock `守る箇所`, author Top 3 concrete Before -> After rewrites, and loop until `合格` before handing off to `publishing-qa`.

## Dual-Mode Terminal Output (Markdown Default + Optional Visual Summary)
- **Default (always delivered in every text-only runtime):** output the complete 7-section Japanese Markdown simulation report directly. Never block when image rendering is unavailable.
- **Optional visual summary:** only when requested in a rendering-capable runtime, optionally export a compact 1-page scorecard card using `#FFFFFF` canvas, `#111111` primary ink, and a single `#C62128` accent.

## Changelog
- v1.0.0 (2026-12-28): Initial release of strictly model-agnostic, tool-agnostic Japanese X and Threads adversarial feed-skepticism simulator with 4 corporate marketer personas (S1-S4), 6-dimension 30-point rubric, mandatory `試す / 保留 / 試さない` trial-intent gate (`>= 27/30`, zero dimensions `< 4/5`, zero fatal dunk vectors, `>= 3/4` `試す` with zero `試さない`), and mandatory pre-publish wiring.

## Skills Executed
- `skill-lifecycle-and-wiring` v1.0.0, aid-skills: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
