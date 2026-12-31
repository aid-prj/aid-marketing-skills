---
name: social-feed-skepticism-simulator-ja
legacy_id: SK-SS-001
version: "1.1.2"
description: "Strictly model-agnostic, tool-agnostic Japanese X and Threads adversarial feed-skepticism simulator. Stress-tests any Japanese X post, X thread, or Threads post through 4 simulated perspectives from the target audience (cynical X quote-tweeter, mobile thumb-scroller, credibility skeptic, and Threads-native conversational peer) using a 6-dimension 30-point rubric and a mandatory 'Would I Actually Try It?' trial-intent gate before publishing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Social Feed Skepticism Simulator (日本語X・Threads 批判的タイムライン検証シミュレーター)

For a [preflight rebuild](../../docs/preflight-rebuild.md), check comparable feed evidence first. Run four independent skeptics from this audience on the original and each complete alternative. Recheck the reason to stop and the strongest objection after every edit. Apply all six scores and trial and fatal gates afresh. Never average away a failed gate. Keep full fields and credits internal. Give the drafting assistant the objection and a verified basis to rebuild.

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

## Objective and Test (STAC)

- **Specific:** Stress-test any Japanese X post, X thread, or Threads post before publishing through 4 simulated perspectives from the target audience using the 6-dimension 30-point rubric, simulated cynical quote-posts/replies, per-persona `試す / 保留 / 試さない` trial-intent verdicts, and concrete dunk-neutralizing rewrites.
- **Testable:** Output passes when (1) one deterministic verdict (`合格` / `要修正` / `差し戻し`) follows the exact 30-point hard pass bar, (2) all 4 personas report explicit `試す` / `保留` / `試さない` verdicts with quoted draft evidence, (3) every dunk vector or AI-slop tell gets a concrete rewrite, and (4) missing draft text or target platform triggers `HOLD`.
- **Achievable:** Model-agnostic, tool-agnostic pre-publish social-feed gate (never posts or schedules).
- **Consistent:** Keep the four independent checks, score thresholds and evidence requirements on every rerun.

## Primary Frameworks

1. **Persuasion Knowledge Model (Skeptical Feed Defense)** - Marian Friestad and Peter Wright, "The Persuasion Knowledge Model: How People Cope with Persuasion Attempts", *Journal of Consumer Research*, Vol. 21, No. 1, pp. 1-31, 1994. *Governs:* simulating how cynical X quote-tweeters and credibility skeptics spot thread-bro manipulation and AI-slop tells.
2. **System 1 Mobile Thumb-Scroll Triage** - Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011. *Governs:* the mobile thumb-scroller persona and immediate scroll-past friction detection.
3. **Elaboration Likelihood Model (Central vs. Peripheral Cues)** - Richard E. Petty and John T. Cacioppo, *Communication and Persuasion: Central and Peripheral Routes to Attitude Change*, Springer-Verlag, 1986. *Governs:* flipping hesitant readers to `試す (Yes)` via concrete central-route proof rather than hollow hype.
4. **When Not to Use:** Do not impersonate any living individual, do not replace legal/disclosure checks (`platform-disclosure-rules`), and never score an empty/unsupplied draft (issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **Friestad & Wright Persuasion Knowledge Model (PKM) Dunk-Vector Gate**: Audit the draft through the cynical X quote-tweeter and credibility skeptic personas for manipulation cues (engagement bait, fake urgency, unbacked multipliers). PASS: 0 PKM manipulation triggers and 0 unneutralized cynical quote-post dunk vectors; FAIL: >= 1 manipulation cue -> verdict `要修正` or `差し戻し`. Library operating threshold (not from Friestad & Wright): the >= 1 manipulation-cue trigger is a library rule, not a count stated by Friestad & Wright.
2. **Kahneman System 1 Thumb-Scroll Gate**: Test the first 2 lines on mobile through the mobile thumb-scroller persona. PASS: reader stops and states the post's relevance to their situation within 2 seconds (<= 60 JA chars opening); FAIL: generic throat-clearing or clickbait hook -> scroll-past FAIL. Library operating threshold (not from Kahneman): the 2-second and <= 60 JA char opening limits are library feed limits, not figures stated by Kahneman.
3. **Petty & Cacioppo ELM Central-Route Proof Gate**: Verify whether trial-intent flips rely on central-route substance (concrete mechanism/receipt) rather than peripheral hype (emojis, bold claims). PASS: >= 1 concrete mechanism/receipt cited by personas voting `試す (Yes)`; FAIL: peripheral-only hype with 0 central proof -> verdict cannot be `合格`. Library operating threshold (not from Petty & Cacioppo): the >= 1 mechanism/receipt rule is a library evidence rule, not a count stated by Petty & Cacioppo.

## F1 Header block
Skill: Social Feed Skepticism Simulator (日本語X・Threads 批判的タイムライン検証シミュレーター) | Slug: social-feed-skepticism-simulator-ja | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.1.2 (2026-12-28) | Scope: Mandatory pre-publish adversarial social-feed quality gate for every Japanese X post, X thread, and Threads post before scheduling or publishing.
Scope statement: this skill simulates four readers from the brief’s audience scrolling X and Threads on mobile to expose scroll-past friction, cynical quote-post (引用リポスト) dunk vectors, AI-slop or thread-bro tells, platform tone mismatch, and weak trial intent before a post goes live. It is strictly model-agnostic and tool-agnostic: it works inside whatever AI runtime the marketer already uses and evaluates text drafts for X or Threads without coupling to any vendor tool. It issues one deterministic verdict (`合格` / `要修正` / `差し戻し`), a 6-dimension 30-point scorecard, exact simulated cynical quote-posts/replies, explicit per-persona `試す (Yes)` / `保留 (Maybe)` / `試さない (No)` trial-intent verdicts, and concrete rewrites that neutralize dunk vectors and flip hesitant readers to `試す`. It does not impersonate any living individual, does not publish or schedule posts, and does not replace legal/disclosure sign-off (`platform-disclosure-rules`) or final pre-publish verification (`publishing-qa`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] Japanese Corporate Marketing X & Threads Adversarial Feed-Skepticism Rubric (2026-12-28), synthesized from recurring real-world Japanese marketing SNS failure modes (1.5-second mobile scroll-past, cynical quote-post roasting of unverified AI claims, thread-bro hype rejection, executive credibility risk on reposts, and X-to-Threads tone mismatch).
- Evidence discipline:
  1. **Trial intent is the primary bar**: a post that reads cleanly or sounds clever but fails to make the intended readers want to take the action specified in the current brief (`試す`) fails the gate. For a method post this means trying the described procedure or framework. For other posts, name the actual next action and the evidence that makes it possible. Keep simulated intent separate from observed behavior.
  2. **Observable dunk vectors over vague critique**: never output generic feedback ("もっとキャッチーに", "少し硬い"). Every critique must quote the exact offending line, write the exact cynical quote-post or reply a skeptical reader would post, identify the blocker, and supply a concrete Before -> After rewrite.
  3. **Zero fabrication and strict evidence check**: any unverified number, ambiguous sample (e.g., presenting simulated verification as real external users), or ungrounded absolute claim triggers an immediate F2 penalty and Fatal Dunk Vector flag.
  4. **Model-agnostic and tool-agnostic**: never recommend a specific AI model, vendor, or proprietary scheduling tool. Every diagnostic check and rewrite must work inside whatever tool the marketer already uses.
  5. **Audience check**: ground S1–S4 in the same intended audience. Cite the current brief or dated reader evidence behind each context. Vary objections and conditions of use, without assuming any age, occupation or setting. Label reactions as simulations. Record any missing audience evidence as provisional.
     - This lock holds only when the post is written for marketers. For any other post, keep the four reading positions (the public sceptic, the hurried scroller, the person whose reputation is at stake, the native conversational peer) and rebuild each from the post's actual target readers, using what is known or can be found about them. Read "marketer" and "work" in the rubric, gates and pass bar as that reader and their situation, and read `試す` as the one action this post asks for.
- Absent evidence: mark any missing context (e.g., target platform not specified, missing attached image description, or unverified claim source) explicitly as `not supplied` and evaluate conservatively.

## F3 MANDATORY OUTPUT RULES
Every execution of this skill must output all 7 sections below in Japanese, in exact order, ending with the credit line:

1. **Verdict Banner & Scorecard Summary (判定バナー・総合スコア)**
   - Target piece title, platform mode (`X single` / `X thread` / `Threads`), total score `XX / 30点`, lowest dimension score, Fatal Dunk Vector count, Trial-Intent tally (`試す X / 4 | 保留 Y / 4 | 試さない Z / 4`), and deterministic verdict (`合格` / `要修正` / `差し戻し`).
2. **6-Dimension, 30-Point Rubric Table (6軸30点スコアカード)**
   - Score `0-5` for each of F1 through F6 with a 1-line observable evidence note citing exact post lines.
3. **4-Persona Adversarial Simulation & Trial-Intent Table (4ペルソナ批判的シミュレーション＆『試すか？』判定)**
   - Run all 4 personas (S1, S2, S3, S4) on the exact draft text:
     - **S1: Skeptical quote-poster (引用リポスト)**: look for hype, unverified numbers, recycled advice, self-praise or manipulation. Give the exact simulated quote or `致命的なツッコミどころなし`.
     - **S2: Mobile thumb-scroller**: test the opening two lines in under 1.5 seconds. Report `止まった / スクロールした`, where attention dropped and whether the piece earned a tap or bookmark.
     - **S3: Credibility skeptic**: test overclaims, missing conditions, jargon and the reader’s risk in acting on or sharing the post.
     - **S4: Threads-native conversational peer**: check warmth and natural replies, flag press-release stiffness, copied X cadence or lecturing. On X drafts distinguish possible Threads adaptations from actual X defects.
   - Every persona must output:
     - `試す (Yes)` / `保留 (Maybe)` / `試さない (No)` verdict + `0-5` trial-intent score
     - Exact cynical quote-post / reply or scroll-past reaction
     - Primary friction / trust blocker
     - Exact rewrite or proof addition needed to neutralize the dunk and flip them to `試す (Yes)`
4. **Fatal & Major Dunk Vector Audit (致命的・主要な引用リポスト攻撃ポイント一覧)**
   - List every Fatal Dunk Vector (unverified number, simulated data mislabeled as live users, hype/absolute promise, thread-bro cliché, AI-slop tell, jargon overload, or hidden sales/lead-gen smell) with exact quote and neutralization rule.
5. **Protected Keep-Items (守る箇所)**
   - Identify the lines, angles or structural strengths supported by the reactions that must NOT be broken during revision.
6. **Prioritized Before -> After Fixes (優先修正：Before -> After)**
   - Rank the necessary rewrites that eliminate fatal dunk vectors, sharpen the 1.5-second hook, and lift trial intent to `試す`, with exact paste-ready Japanese replacement copy respecting platform character limits.
7. **Credit Line (exact last line of framework output)**
   - `出典・設計: the library (social-feed-skepticism-simulator-ja v1.0.0)`

### 6-Dimension, 30-Point Rubric (0-5 each)

| Dimension | Name | 5/5 Standard | 3/5 (Fail) Symptom | 0-2/5 (Severe Fail) Symptom |
| :--- | :--- | :--- | :--- | :--- |
| **F1** | 1.5-Second Mobile Feed Stop | First 2 lines name a sharp, specific reader tension or unexpected verified fact that halts thumb-scrolling in under 1.5 seconds. | Polite or abstract opening; readable but blends into the feed. | Generic announcement, self-introduction, or vague question that triggers instant scroll-past. |
| **F2** | Cynical Quote-Tweet / Reply Resistance | Zero easy dunk vectors; every number and claim is scoped, verifiable, and honestly labeled; survives cynical quote-post scrutiny intact. | 1-2 loose phrases or slightly overstated claims that invite snarky replies. | Unverified numbers, mislabeled simulation, absolute promises, or obvious hype begging to be roasted. |
| **F3** | Zero-AI-Slop & Anti-Thread-Bro Authenticity | Reads like natural Japanese in the approved register; zero AI-translation stiffness, zero "まとめると/結論から言うと/保存必須" thread-bro cadence. | Occasional stiff phrasing, abstract nouns, or textbook rhythm. | Heavy AI-slop tells, lecture tone, listicle hype, or cringe self-praise. |
| **F4** | Platform-Native Fit (X or Threads) | Matches platform physics: X has punchy rhythm, self-contained units, clean mobile line breaks, and weight-safe length; Threads has natural conversational warmth and reply invitation without press-release stiffness. | Acceptable cross-post copy that feels slightly awkward on the target platform. | X thread-bro cadence dumped onto Threads, or blog-intro stiffness dumped onto X. |
| **F5** | Save / Bookmark / Reply Pull | Gives a reusable mental check, concrete step, or candid discussion hook worth bookmarking for the reader’s actual task or replying to as a peer. | Informative "good read" with no concrete reason to save or reply. | Passive broadcast with zero utility or conversation opening. |
| **F6** | **PRIMARY HARD GATE: "Would I Actually Try It?" Trial Intent** | Concrete enough that the target reader can picture taking the intended action in their own situation; clear entry point and realistic boundary. | Reader agrees conceptually ("いい考え方") but cannot see what to actually run first. | Reader dismisses it as abstract theory, vendor marketing, or inapplicable to the intended reader. |

### Deterministic Hard Pass Bar & Verdict Rules
- **PASS (`合格`):** ALL four conditions must hold simultaneously:
  1. Total score `>= 27 / 30` (90%+)
  2. Zero dimensions below `4 / 5`
  3. Zero unresolved Fatal Dunk Vectors
  4. At least `3 / 4` personas verdict `試す (Yes)` AND `0 / 4` personas verdict `試さない (No)`
- **REVISE (`要修正`):** Total score `21 - 26 / 30`, OR any single dimension at `3 / 5`, OR `2 / 4` `試す` with zero `試さない`, OR 1 resolvable Fatal Dunk Vector. Must apply the necessary fixes and re-run simulator until `合格`.
- **REJECT / REBUILD (`差し戻し`):** Total score `<= 20 / 30`, OR any dimension `<= 2 / 5`, OR any persona verdicts `試さない (No)`, OR 2+ Fatal Dunk Vectors. Must step back to the angle/framing layer (process-first angle rebuild / `social-hook-test`) and rebuild before re-testing.

## Required reading (part of this skill)

- Read `references/rules.md` for mandatory F4 self-check list, F5 exclusions, F6 no-additions rule, F7 deviation classes, F8 reader layers, F9 internal self-check gate, F10 test hooks, F11 no-leakage rule, and F12 custody.

## Procedure (Execution Order)
1. **Intake:** Confirm exact Japanese draft text, target platform mode (`X single`, `X thread`, or `Threads`), any attached image/ALT description, source claims, the intended audience, voice and action, and their evidence. Mark missing items `not supplied`.
2. **1.5-Second Mobile Scan (S2):** Inspect the opening 2 lines cold before reading the rest.
3. **Adversarial Quote-Tweet & Credibility Audit (S1 & S3):** Hunt for dunk vectors, unverified numbers, overclaims, AI-slop tells, and repost credibility risk.
4. **Threads Conversational Fit Audit (S4):** Test warmth, natural spoken cadence, and reply pull.
5. **Score F1-F6 & Enforce Primary Trial-Intent Gate:** Assign `0-5` per dimension, record `試す / 保留 / 試さない` per persona, and compute deterministic verdict.
6. **Protect & Rewrite:** Lock `守る箇所`, author targeted Before -> After rewrites, and loop until `合格` before handing off to `publishing-qa`.

## Dual-Mode Terminal Output (Markdown Default + Optional Visual Summary)
- **Text report:** provide the complete 7-section Japanese Markdown simulation report directly. Keep the framework picture and inline display check from the opening instructions. Where rendering is unavailable, record the unresolved step.
- **Optional standalone visual summary:** when requested, export a readable scorecard using the [theme rules](../../templates/theme.md).

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Friestad & Wright PKM Dunk-Vector, Kahneman System 1 Thumb-Scroll (<= 60 JA chars), and Petty & Cacioppo ELM Central-Route Proof gates; added Skills Executed to references/rules.md (0 release-gate errors).
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Friestad & Wright 1994; Kahneman 2011; Petty & Cacioppo 1986), and `evals/social-feed-skepticism-simulator-ja/cases.yaml` + `assertions.json`.
- Moved F4-F12 verbatim into `references/rules.md` to stay under the 20,000-byte `SKILL.md` budget while preserving 100% of every rule. Retired rules: none.

- v1.0.0 (2026-12-28): Initial release of strictly model-agnostic, tool-agnostic Japanese X and Threads adversarial feed-skepticism simulator with 4 corporate marketer personas (S1-S4), 6-dimension 30-point rubric, mandatory `試す / 保留 / 試さない` trial-intent gate (`>= 27/30`, zero dimensions `< 4/5`, zero fatal dunk vectors, `>= 3/4` `試す` with zero `試さない`), and mandatory pre-publish wiring.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.
