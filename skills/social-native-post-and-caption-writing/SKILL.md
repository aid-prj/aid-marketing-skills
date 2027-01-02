---
name: social-native-post-and-caption-writing
version: "1.0.5"
description: " Enforces Facts-First / Zero-Added-Opinions drafting, a structured human voice pass wired to ja-en-anti-slop -> line-editing-ja -> fact-checking-ja -> publishing-qa, and a Full-Week Series Variation Audit that counts repeated openings and closings across a week. Use when writing Japanese social posts or captions."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**No line before the pick.** Before writing a single line of a message, mail or post, show real ones that were answered or worked and wait for the person's pick, also for a test, a sample or an offer trial ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 12).

# Social Native Post and Caption Writing (Multi-Platform Japanese Copy & Series Variation)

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
Skill: Social Native Post and Caption Writing (Multi-Platform Japanese Copy & Series Variation) | Slug: social-native-post-and-caption-writing | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: Track A social copy execution for Chain C6 Stage 9 (Distribution, beside `japanese-x-channel`) and Chain C5 Stage 4/6 (Social creative copy), using `social-execution-packet-spec`.
Scope statement: this skill produces finished, native Japanese social copy for the Threads app, Instagram captions, LinkedIn posts, TikTok and Reels captions, designed multi-post X threads, and cross-platform social promo sets for a finished Note article. It is strictly model-agnostic and tool-agnostic: it enforces process discipline (Facts-First primary fact sheet, Zero-Added-Opinions rule, human voice pass, and Full-Week Series Variation Audit) regardless of what editor or AI chat the marketer uses. It does not replace `japanese-x-channel` (single X cut-downs from a Note article), `ai-output-quality-and-voice-control` (company-wide voice standard), or visual/video packet skills. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Social Execution Output Skills Audit (2026-12-28) and Japanese Practitioner AI Social Output Quality Gaps Research (2026-12-28).
- Practitioner evidence addressed:
  1. Single posts can read smoothly while a full week of posts repeats the same opening pattern (such as consecutive `〜していますか？` hooks), creating unmistakable "AIっぽさ" across the feed.
  2. AI drafts frequently preserve numbers accurately while inventing impressions, feelings, or examples the writer never stated ("数字は全部合っていたのに、言っていない感想が足されていた").
  3. Skipping first-hand facts and a human voice pass produces "誰の投稿でもない文章" that readers scroll past.
- Canonical downstream QA chain (fixed order): `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`. Company-level voice standards come upstream from `ai-output-quality-and-voice-control`. If that upstream skill is not present in the working tree, use the voice reference samples supplied in Field 1 and mark the upstream standard as not supplied; do not invent a substitute. Land the change that adds `ai-output-quality-and-voice-control` before or together with this skill so the slug resolves.
- Evidence labels (working record only): [SUPPLIED] writer's first-hand facts, approved source article, voice reference samples, Brand Holotype Model positioning; [Local] platform constraints, series variation caps, and audit rubric.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. First-Hand Fact Sheet (Facts-First Gate) (`primary_fact_sheet`):
- MUST be completed before drafting a single line of copy. Use the supplied material and research without another intake round. Record missing evidence in plain Japanese and continue with supported facts. Capture:
  1. **What actually happened / was done** (concrete action, date, number, or verified source fact).
  2. **What they hesitated over or failed at** (real friction, trade-off, or surprise).
  3. **What they confirmed and want the reader to take away** (one concrete stance or takeaway).
  4. **Voice reference anchor** (1 to 2 real past posts or company voice lines from `ai-output-quality-and-voice-control`, or marked `材料なし` in the working record).
- **Zero-Added-Opinions Rule (Hard Gate):** Every factual claim, number, feeling, impression, and example in the drafted post MUST trace back to this Fact Sheet or the approved source asset. Never add unstated impressions ("想像以上によかった", "感動した"), invented customer reactions, or generic filler advice.

Field 2. Platform and Angle Allocation (`platform_angle_plan`):
- For each target platform, assign ONE independent angle (never copy-paste the exact same post across platforms):
  - **Threads app:** conversational first-person observation, short paragraphs or a tight thread sized to the idea and verified channel behavior, plain spoken Japanese, no stiff corporate greeting, low-pressure conversation prompt.
  - **Instagram caption:** visual-companion hook in the first 1 to 2 lines (before the fold), structured scannable body aligned to the image/carousel promise, clear save/comment prompt, restrained hashtag block (only useful specific tags supported by channel research).
  - **LinkedIn post:** B2B professional takeaway, concrete business context or lesson in lines 1 to 2 (before "see more"), scannable short paragraphs with real numbers or process evidence, zero hype/clickbait, link handling that respects platform reach (main point readable in-feed).
  - **TikTok / Reels caption:** ultra-short complement to the first-2-second video hook (1 to 2 punchy lines + keywords/hashtags), never repeating the spoken script word for word; clear save/watch-again or profile CTA.
  - **Designed X thread:** Post 1 = standalone hook + promise (readable alone); Posts 2 to N-1 = one concrete fact, step, or contrast per post (uneven rhythm, zero filler transitions); Final post = concise takeaway + verified link or low-friction next action.
  - **Note article promo set:** coordinated multi-platform set promoting one finished Note article where each platform highlights a different verified insight from the article, with exact link placement rules and zero fabricated quotes.

Field 3. Native Drafts with Deliberately Distinct Opening Options (`native_drafts`):
- For each planned post, output:
  - Platform, character/length count, opening pattern tag (from the 6-type taxonomy: `A: 一次事実・数字`, `B: 現場の違和感・失敗`, `C: 逆説・対比`, `D: 問いかけ`, `E: 結論先出し`, `F: 短い情景・引用`), and closing pattern tag.
  - Finished native Japanese copy adhering strictly to the Zero-Added-Opinions Rule.
  - Explicit link, CTA, and hashtag block per platform norms.
- Provide distinct opening options for the lead post when the evidence supports a choice so the marketer chooses by voice fit rather than vague "もっといい感じに" retry loops.

Field 4. Human Voice Pass Checklist (`human_voice_pass`):
- Concrete 3-point human check before release (never "make it sound better"):
  1. **Source of every number and claim:** every figure traces to Field 1 or the approved source; zero invented impressions or examples.
  2. **Zero exaggeration / stock AI cadence:** flag and remove flat symmetry, stock openers ("そこで〜を導入してみた"), and unearned hype.
  3. **Own-words check ("自分の言葉か"):** mark 1 to 2 specific lines where the marketer swaps in their real spoken phrasing or team vocabulary.

Field 5. Full-Week Series Variation Audit (`series_variation_audit`):
- Mandatory whenever 3 or more posts are produced (or when adding a post to an existing weekly queue). Line up the full week of actual posts side by side in a table and count:
  1. **Opening pattern distribution** across types A to F. Hard cap: let N be the number of posts in the audited batch. Question-form openings (`D: 問いかけ`, e.g., `〜していますか？`) MUST NOT exceed `max(1, floor(0.40 * N))`, and that limit is also capped at 2 per week (max 1 for a 3-4 post batch; max 2 for a 5-7 post batch). No single opening type may exceed 40% of the audited posts.
  2. **Closing pattern distribution** (question CTA, save CTA, link CTA, crisp stop). Hard cap: no identical closing formula more than twice in a row.
  3. **Sentence rhythm and length variety:** confirm posts vary in length and cadence rather than repeating identical 3-bullet templates.
  4. **Audit verdict:** `SERIES PASS` or `SERIES REWRITE REQUIRED` (naming exact post numbers to vary).

Field 6. Source-to-Draft Traceability Table (`source_traceability`):
- Compact table mapping each post's core claims and numbers back to Field 1 or the approved source asset, flagging any unverified addition as `REMOVE BEFORE PUBLISH`.

Field 7. Canonical QA Handoff and Disclosure Wiring (`qa_handoff`):
- Fixed per-draft QA sequence:
  1. `ja-en-anti-slop` (remove AI-writing tells without altering facts)
  2. `line-editing-ja` (natural Japanese rhythm and concision)
  3. `fact-checking-ja` (verify every number, date, quote, and source)
  4. `publishing-qa` (final release, rights, and `platform-disclosure-rules` / `honesty-and-ai-disclosure` check)
- Note: `ai-output-quality-and-voice-control` supplies upstream team voice standards; it is not re-run as a per-draft pass.
- Visual/video companion pointers: hand caption and hook promise to `social-image-and-carousel-packet` or `short-form-vertical-video-packet` when paired with media.
- Chain C6 Stage 9 queue handoff: take the weekly slot plan from `weekly-social-content-loop`, and after Owner approval route the cleared copy to `scheduled-queue-qa` (post-owner-approval scheduling gate).

Credit line (verbatim at bottom of working record):
`Source: Library maintainers Social Native Post and Caption Writing (v1.0.2) | Track A Execution Output`
END OUTPUT SPEC
Field 1 does not need a writer with a personal story. Where there is none, or the brand itself speaks, collect the facts from whichever sources exist: the offer, its customers, third parties, or events in the world, each with its source, and write not supplied for a question that does not apply. In Field 3, letters A to F are labels for counting repetition, not the full range of openings: name any other type by what it makes the reader notice first, and count it the same way. In Field 2, plan only the platforms this audience uses, and for one not listed, look up its current format and norms before drafting.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. First-Hand Fact Sheet completed before drafting, with zero invented facts, impressions, or examples?
2. Every target platform given a native format and an independent angle (no copy-paste cloning)?
3. Opening and closing pattern tags assigned to every post?
4. Full-Week Series Variation Audit table run with question-form openings capped at `max(1, floor(0.40 * N))` and at most 2 per week (max 1 for 3-4 posts; max 2 for 5-7 posts), and no opening type over 40%?
5. Human Voice Pass includes the 3-point check (number sources, zero exaggeration, own words)?
6. Downstream QA sequence written in exact canonical order (`ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`)?
7. Strictly model-agnostic and tool-agnostic (zero AI model, vendor, or seat names)?
8. Zero em dashes (U+2014) or horizontal bars (U+2015), and Brand Holotype Model written in full?

## F5 Exclusions
- Does not generate images, carousels, or video packets (handled by `social-image-and-carousel-packet` and `short-form-vertical-video-packet`).
- Does not write long-form Note articles (handled by `note-long-form-article-ja` and `japanese-note-channel`).
- Does not replace `japanese-x-channel` for single-post X cut-downs from a Note article.
- Does not post or schedule directly to social networks.

## F6 No additions rule
- Never add opinions, feelings, customer quotes, or numbers not present in Field 1 or the approved source document.
- If the marketer lacks primary facts, collect relevant concrete facts from available sources and mark unsupported parts as pending in the provisional working record. Continue the supported draft without inventing filler.

## F7 Deviation classes
- D1 (Added opinion / hallucinated impression): inserting any feeling, impression, or example not in the Fact Sheet. Hard fail; delete immediately.
- D2 (Series sameness): shipping a week of posts where question-form openings exceed `max(1, floor(0.40 * N))` (also capped at 2 per week) or one opening pattern dominates (>40%). Hard fail; rewrite flagged openings.
- D3 (Platform cloning): copying identical text across X, Threads, Instagram, and LinkedIn without native adaptation.
- D4 (QA sequence drift): skipping or reordering `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`.
- D5 (Engine coupling): naming any AI model, vendor, or seat.

## F8 Reader layers
- Full Copy & Audit Packet (Fields 1 to 7): ready for marketing execution and QA handoff.
- Plain-Japanese Summary Block (separate container, no distortion): brief points summarizing the week's angles, opening variety count, and the 1 to 2 lines the marketer should personalize in their own voice before QA.

## F9 Internal self-check gate
- Pass only when all 8 checks in F4 pass, Source-to-Draft Traceability shows zero ungrounded additions, and Series Variation Audit reads `SERIES PASS` (or clearly flags exact posts to vary).

## F10 Test hooks
- T1 (Zero-Added-Opinions test): supply 3 dry numeric facts with no emotional commentary; confirm drafts contain zero invented feelings ("嬉しかった", "想像以上").
- T2 (Full-Week Series Variation Audit test): supply 5 posts where 4 open with `〜していますか？`; confirm Field 5 counts 4/5 (80%), triggers `SERIES REWRITE REQUIRED`, and rewrites 3 posts into distinct opening types.
- T3 (Note promo set test): supply one approved Japanese Note article; confirm distinct native outputs for Threads, Instagram, LinkedIn, and a 4-post X thread.

## F11 No leakage
- Strip all internal working tags (`[SUPPLIED]`, `[Local]`, `材料なし`, `【要確認】`, pattern codes) from delivered client copy sheets unless the client explicitly asks for an editorial audit view.

## F12 Custody
- Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills`.

## Procedure
1. **Collect Primary Facts (research without another intake turn):** Build Field 1 Fact Sheet from the marketer's lived experience or approved source asset; lock the Zero-Added-Opinions boundary.
2. **Plan Platform Angles:** Assign one distinct angle and native structure per platform (Threads, Instagram, LinkedIn, TikTok/Reels, X thread, Note promo set).
3. **Draft with Varied Openings:** Write native Japanese drafts using varied opening types (A to F) and exact character/fold discipline; supply distinct opening options when useful for lead posts.
4. **Run Source Traceability & Human Voice Pass:** Verify every fact/number traces to Field 1, delete any added impression, and mark 1 to 2 spots for the marketer's own spoken phrasing.
5. **Run Full-Week Series Variation Audit:** Lay out the week side by side, count opening/closing patterns, enforce caps, and rewrite any cluster of repeated patterns.
6. **Hand Off to Canonical QA:** Route approved drafts through `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`.

## Elements
- First-Hand Fact Sheet (`primary_fact_sheet`)
- Platform and Angle Allocation (`platform_angle_plan`)
- Native Drafts with Distinct Opening Options (`native_drafts`)
- Human Voice Pass Checklist (`human_voice_pass`)
- Full-Week Series Variation Audit (`series_variation_audit`)
- Source-to-Draft Traceability Table (`source_traceability`)
- Canonical QA Handoff and Disclosure Wiring (`qa_handoff`)

## Changelog
- v1.0.2 (2026-12-28): Canonical QA slugs restored to `line-editing-ja` and `fact-checking-ja` for native Japanese Track A copy QA. `line-editing-je` and `fact-checking-je` stay reserved for English written by Japanese writers. `line-editing-ja` and `fact-checking-ja` must land before or together with this skill so both slugs resolve.
- v1.0.1 (2026-12-28): Canonical QA slugs corrected to `line-editing-je` and `fact-checking-je`. Question-form opening cap made deterministic: `max(1, floor(0.40 * N))`, capped at 2 per week. Added Chain C6 Stage 9 handoffs to `weekly-social-content-loop` and `scheduled-queue-qa`. Added fallback when upstream `ai-output-quality-and-voice-control` is absent.
- v1.0.0 (2026-12-28): Initial release of multi-platform Japanese social copy and full-week series variation skill.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）
When presenting a weekly social copy plan or audit to leadership, accompany the Markdown copy sheet with a 1-page visual summary card (PNG) in this run’s theme (`ink`, `accent` strictly for the audit verdict/key angle, `bg`) displaying platform angle map, opening-pattern distribution bar, and QA gate status.

## Delivered-Sheet Gate (2026-12-27 Standing Override)
1. **Condition 1 (No Internal Jargon / F11 No-Leakage):** Never leak internal project terms, skill IDs, or working tags onto a delivered copy sheet.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks):** Never place `（案）`, `（仮説）`, `未確認`, `材料なし`, or `【要確認】` on a delivered sheet.
3. **Condition 5 (No Clutter):** Keep delivered copy sheets cleanly formatted for direct review and QA handoff.
4. **Design:** Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides.
