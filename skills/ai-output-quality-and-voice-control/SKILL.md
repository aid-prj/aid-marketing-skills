---
name: ai-output-quality-and-voice-control
legacy_id: SK-AI-003
version: "1.0.5"
description: "Keeps AI-written corporate text in the brand voice and free of AI-sounding prose: a stance and fact brief, real voice samples, a list of things to avoid, and separate review passes for facts, translationese, rhythm and stock phrases. Use when AI-written corporate text must match the brand voice."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# AI Output Quality and Voice Control (Corporate Brand-Voice System)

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

## F3 MANDATORY OUTPUT RULES
The default ban list, the syntax pass and the `-ja` skills named below serve Japanese text. For text in another language, keep the same fields and pass order, build the ban list and the syntax pass from that language's approved samples and logged edits, and use the library's editing skills for that language where they exist.
BEGIN OUTPUT SPEC
Field 1. Voice Reference Pack (`voice_reference`):
- Collect **1 to 3 real company-published approved texts** per active surface (taken from `voice-system-builder` golden corpus where it exists, otherwise supplied directly by the marketing owner).
- Explicitly forbid vague mood-word instructions (such as 「人間らしく」, 「自然な日本語で」, 「親しみやすく」) as standalone style direction; real company prose is the anchor.
- Attach a concise 2-line structural note to each reference sample specifying: (a) sentence endings (常体/敬体 and variation), (b) sentence-length mix, (c) pronoun / narrator distance, and (d) emotional temperature.
- Include an annotated rejected-versus-approved example pair when available. Mark any missing sample slot `[GAP: NEEDS CLEAN GOLDEN EXAMPLE]` rather than inventing a sample.

Field 2. Pre-Draft Brief Template (`pre_draft_brief`):
- Require five concrete upstream inputs before any AI-assisted draft begins:
  1. **Stance / debatable claim**: one clear claim a reasonable peer could disagree with (eliminates fence-sitting mid-range prose).
  2. **Choices and trade-offs**: what was chosen, what was dropped or rejected, and why.
  3. **First-hand primary facts (一次情報)**: 1 to 3 supplied facts (what was measured, observed, tested, or failed) with exact source and date.
  4. **Target reader and reading moment**: exact job role, context, and what decision or action the reader faces.
  5. **Target surface**: exact channel (社内資料, corporate owned media, Note, email, social).
- Mandatory drafting rule embedded in every brief: use ONLY supplied facts; never invent experiences, quotes, customer personas, or statistics; mark every missing fact `【要確認】`.

Field 3. Paste-Ready Drafting Instruction Block (`drafting_instruction`):
- Produce a clean, paste-ready Japanese instruction block that works in any AI chat or editor the marketer already uses (zero model or vendor names).
- Combine five explicit inputs in one structured block: (1) Voice Reference Pack excerpts, (2) filled Pre-Draft Brief, (3) Negative-Constraint List, (4) Structural Skeleton with uneven section weight, and (5) Surface Format Contract.
- Prohibit relying on mood words alone; require section-by-section drafting with human steering between sections on longer pieces so the writer's judgment stays in control.

Field 4. Negative-Constraint List (`banned_patterns`):
- Specify **3 to 8 company-specific bans** (supplied by the brand/team) PLUS the default corporate Japanese negative-constraint list:
  - **Era-background openers**: 「近年」「昨今」「現代社会において」「〜が注目されています」
  - **Summary outros**: 「いかがでしたか」「ぜひ参考にしてください」, and 「まとめると」 paragraphs that merely repeat the body
  - **Ungrounded hedge endings**: 「〜と言えるでしょう」「〜ではないでしょうか」「〜かもしれません」 used without genuine uncertainty
  - **Translationese constructions**: 「〜において」「〜することによって」「〜を通じて」「〜することが求められます」「名詞＋を行う」
  - **Connective chains**: 「また」「さらに」「加えて」「したがって」 starting three or more consecutive sentences
  - **Formatting overuse on prose surfaces**: unrequested headings, symmetric 3-item bullet lists, unsolicited bold emphasis, and divider lines.

Field 5. Structural Skeleton and Surface Format Contract (`skeleton_rule` and surface format rules):
- **Structural skeleton rule**: build and approve the outline BEFORE drafting prose; assign one clear claim per section; name the single **key section** and give it visibly greater weight than supporting sections; vary internal section shapes (avoid repeating the exact same opener-explanation-summary pattern in every section).
- **Surface format contract**: define per active surface (社内資料, owned media, Note, email, social): register (敬体/常体), allowed pronouns, permitted formatting elements (headings, bullets, bold), target length range, and tone boundaries (for example: internal reports retain precise technical terms and cut emotional padding; signed columns permit first-person perspective and spoken cadence).

Field 6. Downstream Review Points and Pass Order (`review_points`):
- Enforce **separated downstream passes in exact order**, run separately from the drafting pass. Every review pass outputs **flagged issues and suggested fixes for human decision** (findings-only review; blind full-text rewrites are strictly forbidden so untouched sentences keep the writer's voice):
  1. **Pass D1 - Structure and facts**: inspect headings and section lengths first; verify the key section carries more weight; cut or merge filler sections; delete era-background openers and body-repeating summary outros; insert supplied primary facts where prose is abstract or mark `【要確認】`; hand factual and numeric claims to `fact-checking-ja`.
  2. **Pass D2 - Invented-experience, fabricated quote, and invented number check**: inventory every episode, quote, number, and example person in the draft; every item must trace to the Pre-Draft Brief or a supplied source; delete or mark `【要確認】` anything ungrounded; verify all numbers and citations through `fact-checking-ja`.
  3. **Pass D3 - Japanese syntax and translationese pass**: replace 「〜において」 with 「〜で」, 「〜することによって」 with 「〜すると」, 「〜を通じて」 with 「〜で」 or a concrete verb; open stiff 「名詞＋を行う」 phrases into direct verbs; check excessive kanji density and break 3+ connective chains (「また」「さらに」「加えて」).
  4. **Pass D4 - Read-aloud rhythm check and breaking symmetric bullet blocks**: measure and report sentence-length variation (shortest and longest sentence per paragraph group) to eliminate uniform monotonous cadence; flag 3+ identical sentence endings in a row; break symmetric 3-item bullet blocks and strip unrequested headings, bold, or divider lines on prose surfaces.
  5. **Pass D5 - Stock-phrase cleanup last and final release checks**: run `stop-ai-slop-jp` (fixed contract untouched) FIRST to catch remaining AI-slop tells, followed by `line-editing-ja` for native Japanese sentence rhythm and register polish, then `publishing-qa` for the final pre-release gate, closing with human read-aloud sign-off.

Field 7. Acceptance Thresholds by Content Type (`thresholds_by_content_type`):
- Define explicit pass/fail acceptance checks per active surface:
  - At least 1 verified primary fact per major section (or an explicit `【要確認】` resolved by the human writer before release).
  - Zero invented episodes, fabricated quotes, or unverified numbers (`fact-checking-ja` pass).
  - Zero sentence-ending runs of 3 or more identical endings.
  - Visible sentence-length variation reported per paragraph group (shortest vs. longest sentence).
  - Zero hits from the Negative-Constraint List (`banned_patterns`).
  - `stop-ai-slop-jp` five-axis total at or above **35 / 50**.
  - `voice-system-builder` rubric score at or above **85 / 100** where a brand voice system is active.
  - `publishing-qa` pre-release check passed.
  - **Detector exclusion rule**: automated AI-text detector scores are NEVER used as an acceptance gate.

Field 8. Sample Set, Drift Logging, and Continuous Refresh Loop (`sample_set`, Drift Log, Boss-Ready Line):
- **Single-Pass Combined Sample QA Checklist Option (UX-C12-04)**: for Stage 5 pilot samples under time constraints, allow running a single combined QA pass covering `stop-ai-slop-jp`, `line-editing-ja`, `fact-checking-ja`, and `publishing-qa` on the sample set instead of four separate sequential stops, while preserving each pass's pass/fail criteria.
- **Sample Set (Stage 5 handoff)**: name the concrete sample pieces tested through Stage 5 (`stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`). Any sample failing Field 7 thresholds returns to Stage 4 to tighten Fields 1, 4, or 5 before team rollout.
- **Drift Logging protocol**: log recurring editorial fixes, newly emerging Japanese AI-phrasing patterns, translationese drift, and surface-specific quality failures (strictly tool-agnostic; no vendor/model scoring). Any editorial fix recurring **2 or more times** is promoted permanently into Field 1 (rejected/approved pair), Field 4 (`banned_patterns`), or Field 7 thresholds, and fed back into Chain C12's weekly Monday 9:00 AM JST **Living-Chain Refresh Protocol** (and the 2 to 4 week `voice-system-builder` review cycle where active).
- **Exit handoff**: feeds the checked standard and passed sample set into C12 Stage 6 `AIAdoptionGovernancePack` (handing off to C11 at the review date and to C6 for governed owned-media production).
- **Boss-ready line and next action**: one concise sentence for leadership stating how AI-assisted drafts are anchored to real company prose and verified before publication, plus one concrete action for this week naming who runs the first sample-set check.

Credit line, written exactly as the last line of the framework output:
出典：ai-output-quality-and-voice-control「AI出力品質・ブランドボイス統制システム（社内テキスト品質基準と推敲プロトコル）」はライブラリの独自メソッドです。
END OUTPUT SPEC

## Procedure
1. Verify Stage 3 Locked AI Governance Mandate and collect 1 to 3 real company-published reference texts per active surface (Field 1, using `voice-system-builder` golden corpus where available).
2. Build the Pre-Draft Brief Template (stance, trade-offs, primary facts, reader/moment, surface) (Field 2) and assemble the paste-ready, model-agnostic Japanese Drafting Instruction Block (Field 3).
3. Lock company-specific bans plus the corporate default Negative-Constraint List (Field 4), Structural Skeleton Rule (uneven section weight), and Surface Format Contract (Field 5).
4. Configure the separated findings-only Downstream Review Passes in exact order: D1 structure/facts (`fact-checking-ja`) -> D2 fabricated-experience check -> D3 translationese -> D4 read-aloud rhythm and symmetric-block break -> D5 `stop-ai-slop-jp` BEFORE `line-editing-ja`, then `publishing-qa` (Field 6).
5. Set per-surface Acceptance Thresholds (Field 7), name the Stage 5 Sample Set, and initialize the Drift Log connected to C12's weekly Living-Chain Refresh Protocol (Field 8).
6. Run F4 self-check (AQ1 to AQ7), verify zero model/vendor names and canonical `-ja` slugs, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
