---
name: x-hook-and-post-scorer-ja
version: "1.0.3"
description: "Generate non-clickbait Japanese B2B X hooks and score X posts or threads for Japanese corporate marketers before publishing. Adapts hook-variation and post-scoring discipline into native Japanese B2B craft: zero clickbait, zero bare links in the main post or first self-reply, plain-voice discipline, and a 30-point rubric (>= 27/30 passing bar). Strictly model-agnostic and tool-agnostic."
---

# X Hook Generator and Post Scorer (Japanese B2B)

## F1 Header block
Skill slug: x-hook-and-post-scorer-ja | Skill: X Hook Generator and Post Scorer (Japanese B2B) | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-29) | Scope: pre-publish hook ideation, structural diagnosis, and 30-point publish-readiness scoring for Japanese corporate B2B X single posts and self-reply threads.
Scope statement: this skill produces only the seven-field Japanese B2B X Hook and Post Scoring sheet at F3 (post intake and voice/channel lock, 6 non-clickbait Japanese hook variations, link-placement and platform-hygiene gate, 6-dimension 30-point score breakdown, anti-slop and jargon audit, concrete rewrite diff for any dimension below 5, and publish disposition). It is strictly model-agnostic and tool-agnostic: it requires no social scraping tool, no analytics API, and no specific AI vendor; optional historical top-post examples supplied by the user are separated clearly from editorial-only scoring. It does not publish posts automatically and does not replace legal or disclosure review. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `charlie947/social-media-skills` (`hook-generator` and `post-scorer`, MIT License): 6 distinct hook variations per topic, structured multi-dimension post scoring, and explicit separation of historical performance data vs. editorial-only fallback.
  2. `japanese-x-channel` (shared skill library): Japanese B2B X format rules, self-reply structure, and no-bare-link placement discipline.
  3. `social-hook-test` and `social-native-post-and-caption-writing` (shared skill library): first-line stop-scroll clarity and native feed rhythm.
  4. `line-editing-ja` and `publishing-qa` (shared skill library): Japanese sentence tightening and pre-publish gate.
- Evidence labels: `[SUPPLIED]` the draft post/thread, topic facts, verified numbers, and any user-provided past top posts; `[ORIGINAL]` Japanese B2B X hook and scoring rules in this skill.
- When no historical post data is supplied, label the evaluation explicitly as `Editorial-only fallback (過去データなし)` and never invent engagement numbers or fake past winners.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Deliver the seven fields in exact order. Every hook and rewritten line must honor the active voice contract.

Field 1. Post intake and channel lock:
- Record post type (single post, main + self-reply, or multi-post thread), target reader (Japanese in-house corporate marketer at a mid-to-large company), single takeaway, and evidence mode (`With supplied post history` or `Editorial-only fallback`).
- Confirm every number, case detail, or quoted result in the draft is `[SUPPLIED]` and verified (or explicitly marked as a fictional example `架空の例`). Never invent first-person outcomes or engagement claims.

Field 2. Six non-clickbait Japanese B2B hook variations:
Generate exactly 6 opening-line candidates (first 1 to 2 lines, `<= 60` full-width characters total so the core tension lands above the mobile fold), one per angle:
1. **Concrete weekday scene (現場の一場面):** one recognizable desk or meeting moment the reader immediately pictures.
2. **Counter-intuitive mechanism (仕組みの逆転):** states why a common marketing habit stalls, grounded in a real framework or supplied fact.
3. **Before/After contrast (変化の対比):** sharp comparison between ad-hoc work and structured framework execution (no hype, no fake multipliers).
4. **Specific number or constraint (具体的な数字・条件):** opens with one verified supplied number or concrete constraint (time, step count, scope) with its condition intact.
5. **Reader's silent objection (読者の本音):** voices the exact skepticism a corporate marketer feels in a meeting, then pivots to the practical fix.
6. **Direct usable takeaway (そのまま使える実務結論):** states the one rule or checklist item the reader can test on Monday morning.

**Hard hook bans (automatic reject):**
- Zero clickbait teasers ("知らないと損する", "99%が間違えている", "保存必須", "驚愕の", "神ツール").
- Zero vague curiosity gaps that withhold the point until a reply.
- Zero greeting or self-introduction openers ("おはようございます", "今日は〜について話します").

Field 3. Link-placement and X platform-hygiene gate:
Check every item (`PASS` / `BLOCK`):
1. **Zero bare links in main post AND first self-reply:** main post and self-reply #1 must deliver standalone value with zero raw URLs (place any reference URL only in a later reply or bio pointer per channel policy). **Zero-Link does not mean Zero-CTA:** readers who are ready to act need a concrete next step even when no link is allowed. When the main post or first self-reply cannot carry a bare external URL, an action-oriented post still gives one through either (a) a compact, copy-pasteable starter prompt inside the first self-reply, with a safe-data reassurance such as using dummy or placeholder data (例: 「まずはダミーデータで試してください」), or (b) a calm, zero-link pointer to the pinned post or the profile bio (例: 「続きは固定ポストにまとめています」).
2. **Character and scan budget:** main post fits cleanly within 140 full-width Japanese characters (or explicitly justified long-post budget with short 1 to 2 sentence paragraphs and clear line breaks).
3. **Zero formatting clutter:** zero markdown bold (`**`), zero decorative emoji spam, zero hashtag stuffing (0 hashtags by default for natural B2B peer tone).
4. **Voice and tone check:** natural, peer-level Japanese appropriate to the locked brand voice (no condescending lecture tone, no agency-buzzword padding, no robotic polite boilerplate when plain peer tone is locked).

Field 4. Six-dimension 30-point post score:
Score the submitted draft (1 to 5 on each dimension, max 30) with one evidence-backed sentence per score:
1. **Hook Clarity and Scroll-Stop (1-5):** does line 1 earn a second look from a busy corporate marketer without clickbait?
2. **Peer Voice and Natural Japanese (1-5):** does it sound like a sharp Japanese practitioner rather than translated English or AI boilerplate?
3. **Value Density and Concreteness (1-5):** does the post give a concrete mechanism, example, or usable move instead of abstract advice? **Worked Output Proof:** readers need to see the actual result before they can judge whether a method works. Every proof or framework post shows at least one concrete verbatim output excerpt: a real before and after line, or actual system output. **Hard fail:** mark this row `BLOCK` and score 1/5 if a proof or framework post has no such excerpt, including when it offers only an abstract "A beats B" claim or a deferred promise such as "we'll share the logs later" (「ログは後日公開します」).
4. **Structure and Mobile Readability (1-5):** are line breaks, rhythm, and paragraph length effortless on a phone screen? **Anti-Formulaic Structure and Reader Payoff:** readers keep reading when each post adds something new and useful to them. Do not repeat the same mechanical structure across consecutive posts or replies (for example, the same 三つ three-step list each time). Do not frame public posts as inward QA or audit-log reports; public copy delivers a payoff to the reader, not a report on internal process. **Hard fail:** mark this row `BLOCK` and score 1/5 if two consecutive posts or replies use the same mechanical structure, or if any public post reports internal checks, audits, or process instead of giving the reader a payoff.
5. **Trust, Honesty, and Zero Hype (1-5):** are all claims bounded, verified, and free of exaggerated promises or banned jargon?
6. **Trial Intent ("Would a corporate marketer bookmark or try this?") (1-5):** primary pass/fail bar. Would a skeptical Japanese corporate marketer actually save or apply this at work? For action-oriented posts, also record how many carry an actionable CTA under Field 3 item 1, out of all action-oriented posts in the packet. **Hard fail:** mark this row `BLOCK` and score 1/5 if a packet contains action-oriented posts and 0% of them carry an actionable CTA.

Field 5. Anti-slop and B2B jargon audit:
- List every detected AI-slop pattern ("〜ではなく〜だ" overuse, triple parallel slogans, empty intensifiers like "圧倒的に" or "劇的に", self-labeling like "結論から言うと") and every corporate buzzword that clouds plain meaning.
- Provide an exact plain-Japanese replacement for each flagged phrase.

Field 6. Targeted rewrite diff (mandatory if total score `< 30` or any dimension `< 5`):
- Show `Before` -> `After` for the weakest lines and provide one fully polished revision ready for final human review, preserving every verified fact and keeping main post + first self-reply 100% bare-link-free.

Field 7. Publish disposition:
- **Passing bar:** `>= 27/30` (90%+), zero dimension below `4/5`, at least three dimensions at `5/5`, Trial Intent `>= 4/5`, and zero `BLOCK` items in Field 3 or Field 4. A Field 4 hard fail overrides the total score.
- Output exact disposition: `PASS (ready for human approval)` or `REVISE BEFORE PUBLISH` with the top 1 to 3 fixes required.

Credit: x-hook-and-post-scorer-ja
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Exactly 6 distinct non-clickbait hooks generated in Field 2, each `<= 60` full-width characters.
- Bare-link ban verified on BOTH main post and first self-reply in Field 3.
- All 6 dimensions scored on 1 to 5 scale; passing bar `>= 27/30` with zero `< 4/5` and at least three `5/5` enforced strictly.
- Editorial-only fallback explicitly labeled when no past post data is supplied.
- Zero AI model/vendor/tool names, zero personal names, zero em dashes (U+2014) or horizontal bars (U+2015), and zero internal IDs in output.
- Credit line `Credit: x-hook-and-post-scorer-ja` appears once at the end of Field 7.

## F5 Exclusions
- Does not auto-post, schedule, or scrape external accounts.
- Does not fabricate engagement metrics, follower stats, or first-person anecdotes.
- Does not write long-form Note essays (handled by `note-long-form-article-ja`).

## F6 No additions rule
No clickbait hooks, no bare URLs in main post or first self-reply, no hashtag blocks, no emoji clutter, and no vendor tool instructions.

## F7 Deviation classes
- D1: Generating clickbait or curiosity-gap hooks ("知らないと損", "保存必須").
- D2: Allowing a bare URL in the main post or first self-reply.
- D3: Passing a post scoring `< 27/30`, or with any dimension `< 4/5`, or with fewer than three `5/5` scores.
- D4: Inventing historical performance data when none was supplied.
- D5: Leaking AI model/vendor names, em dashes, or internal IDs into output.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: x-hook-and-post-scorer-ja`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 edits before posting) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a draft with a bare URL in self-reply #1 is flagged `BLOCK` in Field 3, (b) a clickbait hook is rejected and replaced with 6 grounded Japanese B2B hooks, (c) a 24/30 draft returns `REVISE BEFORE PUBLISH` with concrete Before/After rewrites, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Lock Field 1 from the submitted draft, target reader, voice contract, and evidence mode.
2. Write 6 non-clickbait Japanese B2B hook variations in Field 2 (one per angle, `<= 60` full-width chars each).
3. Run the Field 3 link-placement and platform-hygiene gate (blocking any bare URL in main post or first self-reply).
4. Score all 6 dimensions in Field 4 against the `>= 27/30` bar.
5. Audit and replace AI-slop phrasing and corporate jargon in Field 5.
6. Produce targeted Before/After rewrites and a polished candidate in Field 6.
7. Issue the Field 7 publish disposition and complete the F4 self-check.

## Skills Executed
- `japanese-x-channel` v1.0.0: PASS
- `social-hook-test` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS

## Required Evidence Inputs
Before scoring a Japanese B2B X draft or generating hook variations, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Submitted draft post or thread with source claim sheet:** exact Japanese draft text plus the verified source facts behind every number, duration, or comparison.
2. **Active voice and channel contract:** locked Japanese corporate marketer audience (zero SMB/bakery/local-shop examples), plain peer register, and 9-13 link-placement rule.
3. **Optional dated past-post history:** if historical comparison is requested, supplied metrics must be dated within 90 days; otherwise explicitly lock `Editorial-only fallback (過去データなし)`.

If the draft text or source grounding for factual/numeric claims is missing or stale, stop and return **`HOLD: Research Required`** listing the missing evidence checks before issuing a publish disposition.

## Mandatory Content Entry Pair Before Hook Generation (v1.0.2, 2026-12-29)
Before Field 2 hook variations are generated, and before a post or thread is outlined or drafted from a claim, run the two-step content entry pair in order: the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the Layer 0 insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Their rules are not restated here. Hook generation starts only when the insight-first content gate returns PASS; on HOLD, or when the Friction Seed Record is missing, return to that pair.

## Deterministic Red-Flag Auto-Fails and Must-Follow Rubric Anchors (v1.0.1, 2026-12-28)
1. **Field 3 and Field 7 Deterministic Red-Flag Auto-Fails (Automatic `BLOCK` / `REVISE BEFORE PUBLISH`):**
   - **(a) 9-13 Bare Note Link Violation:** Any bare Note URL in the main X post OR in the first self-reply triggers an immediate `BLOCK`.
   - **(b) Engagement Bait or Rage Bait:** Any giveaway/reply-gate prompt (`いいねで配布`, `リプで特典`, `RTで送付`) or manufactured outrage bait triggers an immediate `BLOCK`.
   - **(c) Throat-Clearing Preamble on Line 1:** Any greeting, self-intro, or empty throat-clearing opener on line 1 triggers an automatic rewrite requirement.
   - **(d) Unverified Duration or Metric Claims:** Any unverified time-saving or lift claim lacking a dated primary source or verified measurement record triggers an immediate `BLOCK`.
2. **Field 4 Bonus Rubric Anchors (5/5 Distinction Signals):**
   - **CEP Workplace Specificity:** Hook and body anchor in a real corporate Japanese marketer moment (budget review, LP conversion drop, positioning debate, Brand Holotype Model alignment).
   - **Trade-Off Framing Over Binary Dogma:** States explicit operating conditions and trade-offs rather than absolute slogans.
   - **Model-Agnostic AI Mistake-to-Fix Clarity:** Demonstrates a concrete naive AI failure mode and its structural fix without naming any AI model or vendor tool.
   - **Loss-Framed Diagnostic Precision and 140-Char Tightness:** Names a real conversion or decision leak calmly while keeping core single posts mobile-scannable near 140 full-width characters.
3. **Directional-Only Ranking Guardrail:**
   - Author-engaged replies, profile conversion, native dwell, and avoiding negative feedback are directional editorial principles only. Never cite 2023 X Heavy Ranker numeric weights as guaranteed live multipliers.

## Changelog
- v1.0.3 (2026-12-29): Extended Field 3 and the Field 4 scoring rubric with objective-first hard fails for actionable CTAs without links, worked output proof, and formulaic structure or inward process framing; replaced brand-specific names with generic wording.
- v1.0.2 (2026-12-29): Wired the two-step Layer 0 content entry pair, the Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0 followed by the insight-first content gate (insight-first-content-gate) v1.0.0, as a mandatory step before hook generation. Cross-reference only, no duplicated rules.
- v1.0.1 (2026-12-28): Added Required Evidence Inputs + HOLD: Research Required gate; encoded deterministic red-flag auto-fails (9-13 bare Note link ban, engagement/rage bait, line-1 throat-clearing, unverified duration/metric claims), CEP/trade-off/model-agnostic AI mistake-to-fix rubric anchors, and directional-only X ranking guardrail.
