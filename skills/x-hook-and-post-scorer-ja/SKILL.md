---
name: x-hook-and-post-scorer-ja
version: "1.0.6"
description: "Generate evidence-backed Japanese hooks and score X posts or threads before publishing. Check audience fit, link placement, factual support, voice and mobile readability against a 30-point rubric (>= 27/30 passing bar)."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# X Hook Generator and Post Scorer (Japanese)

For a [preflight rebuild](../../docs/preflight-rebuild.md), inspect comparable successful posts on the actual platform before judging. Isolate one supported discovery worth stopping for. Test whether a reader can identify it in the opening and find its proof in the body. Reject an opening whose promise outstrips that proof.

Keep Field 6 in the working record. Its polished candidate is only one route. On failure, have the drafting assistant build about three complete alternatives with materially different approaches to that discovery. Apply the same six dimensions, Trial Intent and all hard blocks to the original and every complete candidate, including any later edit. A winning opening cannot clear the full piece. Return failed sets to the shared rebuild loop.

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
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order. Every hook and rewritten line must honor the active voice contract.

Field 1. Post intake and channel lock:
- Record post type (single post, main + self-reply, or multi-post thread), target reader, situation, reader language and intended action from the current brief and dated findings, single takeaway, and evidence mode (`With supplied post history` or `Editorial-only fallback`).
- Confirm every number, case detail, or quoted result in the draft is `[SUPPLIED]` and verified (or explicitly marked as a fictional example `架空の例`). Never invent first-person outcomes or engagement claims.
- Record the publication week, the Series Receipt Ledger check for every proof point, the rendered PNG and text twin for each visual slot (or text-only), and the freshness result for each reused item, per the Cross-Week Proof, Render, Reader Copy, and Reuse Gates. Also record the `self_reference_policy`, the automated verbatim check results, the comparison across all slots in the packet, and the verified long-form source of each cited receipt.

Field 2. Non-clickbait Japanese hooks:
Derive distinct openings from the findings and reader language. Test each against the source, the intended reader and the mobile fold (first 1 to 2 lines, `<= 60` full-width characters total). Record the supporting find for each and reject duplicates. Honor an explicit request for variants without fabricating support. Otherwise keep the openings that give a reader a genuinely different reason to continue. In a review, retain a passing opening without forcing alternatives.

Use the following questions to test the evidence, without requiring a hook for every question.
- Which observed situation would the reader recognize?
- What verified mechanism challenges an expectation?
- What changed in a like-for-like comparison?
- Which verified figure or constraint matters with its conditions intact?
- Which documented objection does the piece resolve?
- What useful judgment can the reader take away immediately?

**Hard hook bans (automatic reject):**
- Zero hooks reused from the past without a passing reuse freshness check (Cross-Week Proof, Render, Reader Copy, and Reuse Gates, gate 4).
- Zero hooks with an unverifiable time claim or a raw skill slug (gate 3).
- Zero clickbait teasers ("知らないと損する", "99%が間違えている", "保存必須", "驚愕の", "神ツール").
- Zero vague curiosity gaps that withhold the point until a reply.
- Zero greeting or self-introduction openers ("おはようございます", "今日は〜について話します").

Field 3. Link-placement and X platform-hygiene gate:
Check every item (`PASS` / `BLOCK`):
1. **Link placement and reader action:** use the actual destination’s rules, including Threads-specific restrictions if called for Threads. Check the main post and first self-reply separately against the dated account policy and platform rules. Under a no-link policy block bare URLs in both. Otherwise block any link without verified permission for its placement, a checked destination and a clear reader benefit. Omit links when unsure. Require standalone value even when linking is allowed. An action-oriented post still needs an actionable next step. Prefer a directly usable move or a permitted pointer to verified material. For prompts, advise using dummy or placeholder data.
2. **Character and scan budget:** apply the verified limit for this placement, including weighted counting on X. Check the opening and paragraph breaks on a mobile preview.
3. **Zero formatting clutter:** zero markdown bold (`**`), zero decorative emoji spam, zero hashtag stuffing (use tags only where relevant to the audience and channel).
4. **Voice and tone check:** natural Japanese appropriate to the locked brand voice (no condescending lecture tone, no agency-buzzword padding, no robotic polite boilerplate when plain peer tone is locked).
5. **Series receipt ledger:** the required Series Receipt Ledger was checked before using every proof point, and every use complies with gate 1 below.
6. **Visual render gate:** every slot that points to a visual has a rendered PNG and its text twin; otherwise the slot is text-only (gate 2 below).
7. **Reader copy claims and language:** the pre-flight duration scan ran; zero unverifiable time claims, zero raw skill slugs, and zero internal chain or skill codes in cold reader copy (gate 3 below).
8. **Reuse freshness:** every reused hook, receipt, template, or post passed the reuse freshness gate (gate 4 below).
9. **Self-reference policy:** public copy follows the `self_reference_policy` in Brand Voice & House Style (gate 5 below).
10. **Internal QA leakage:** no internal QA scores or audit numbers in public copy (gate 6 below).
11. **Verbatim quote integrity:** every verbatim quote or real-output block passed the automated exact-substring check (gate 7 below).
12. **Distinct slots:** no two slots in the packet duplicate each other in substance or structure (gate 8 below).
13. **Verified long-form sources:** every receipt cited from a long-form piece comes from an existing verified piece; otherwise stop with `HOLD: Research Required` (gate 9 below). (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
14. **Word and character counts:** every stated word or character count matches the actual count (gate 10 below).

Field 4. Six-dimension 30-point post score:
Score the submitted draft (1 to 5 on each dimension, max 30) with one evidence-backed sentence per score:
1. **Hook Clarity and Scroll-Stop (1-5):** does line 1 earn a second look from the intended reader without clickbait?
2. **Peer Voice and Natural Japanese (1-5):** does it fit the speaker, audience and approved register without translation artifacts or AI boilerplate? **Hard fail:** mark this row `BLOCK` and score 1/5 if public copy violates the `self_reference_policy` in Brand Voice & House Style (gate 5).
3. **Value Density and Concreteness (1-5):** does the post give a concrete mechanism, example, or usable move instead of abstract advice? **Worked Output Proof:** readers need to see the actual result before they can judge whether a method works. Every proof or framework post shows at least one concrete verbatim output excerpt: a real before and after line, or actual system output. **Hard fail:** mark this row `BLOCK` and score 1/5 if a proof or framework post has no such excerpt, including when it offers only an abstract "A beats B" claim or a deferred promise such as "we'll share the logs later" (「ログは後日公開します」). **Series Proof:** the same reader never meets the same proof twice in the same form; apply the Series Receipt Ledger rule in gate 1. **Hard fail:** mark this row `BLOCK` and score 1/5 if any proof point fails the Series Receipt Ledger check (gate 1), or if a verbatim quote or real-output block fails the automated exact-substring check (gate 7). If there are not enough fresh, verified receipts, or a cited long-form source is missing or unverified (gate 9), stop and return **`HOLD: Research Required`**. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
4. **Structure and Mobile Readability (1-5):** are line breaks, rhythm, and paragraph length effortless on a phone screen? **Anti-Formulaic Structure and Reader Payoff:** readers keep reading when each post adds something new and useful to them. Do not repeat the same mechanical structure across consecutive posts or replies (for example, the same 三つ three-step list each time). Do not frame public posts as inward QA or audit-log reports; public copy delivers a payoff to the reader, not a report on internal process. **Hard fail:** mark this row `BLOCK` and score 1/5 if two consecutive posts or replies use the same mechanical structure, or if any public post reports internal checks, audits, or process instead of giving the reader a payoff. **Packet-wide extension:** apply the same reader-payoff and variety requirements to every slot in the packet. **Hard fail:** mark this row `BLOCK` and score 1/5 if public copy contains internal QA scores or audit numbers (gate 6), or if any two slots in the packet, consecutive or not, duplicate each other in substance or structure (gate 8).
5. **Trust, Honesty, and Zero Hype (1-5):** are all claims bounded, verified, and free of exaggerated promises or banned jargon? **Hard fail:** mark this row `BLOCK` and score 1/5 if reader copy contains an unverifiable time claim (for example 「30秒で」) or a raw skill slug (gate 3), or if a reused hook, receipt, template, or post has not passed the reuse freshness check (gate 4). **Hard fail:** mark this row `BLOCK` and score 1/5 if the pre-flight duration scan did not run, if cold reader copy contains an internal chain or skill code (gate 3), or if a stated word or character count differs from the actual count (gate 10).
6. **Trial Intent ("Would this reader bookmark or try this?") (1-5):** primary pass/fail bar. Identify the intended action from the current brief. Would the intended reader take it in the situation the brief describes? For a reusable tip this may mean saving or applying it. Do not score a bookmark as completion of a different action. Record simulated intent separately from observed behavior. For action-oriented posts, also record how many carry an actionable CTA under Field 3 item 1, out of all action-oriented posts in the packet. **Hard fail:** mark this row `BLOCK` and score 1/5 if a packet contains action-oriented posts and 0% of them carry an actionable CTA. **Hard fail:** mark this row `BLOCK` and score 1/5 if any slot points to a visual without both a rendered PNG and its text twin (gate 2).

Field 5. Anti-slop and jargon audit:
- List every detected AI-slop pattern ("〜ではなく〜だ" overuse, triple parallel slogans, empty intensifiers like "圧倒的に" or "劇的に", self-labeling like "結論から言うと") and every buzzword that clouds plain meaning.
- Provide an exact plain-Japanese replacement for each flagged phrase.
- Include every raw skill slug and internal chain or skill code found in reader copy and replace it with a plain Japanese description. Include any internal QA score or audit number and any self-reference that violates the `self_reference_policy`.

Field 6. Targeted rewrite diff (mandatory if total score `< 30` or any dimension `< 5`):
- Show `Before` -> `After` for the weakest lines and provide one fully polished revision ready for final human review, preserving every verified fact and rechecking both placements under Field 3.
- Recheck the revised candidate against all ten Cross-Week Proof, Render, Reader Copy, and Reuse Gates before issuing Field 7.

Field 7. Publish disposition:
- **Passing bar:** `>= 27/30` (90%+), zero dimension below `4/5`, at least three dimensions at `5/5`, Trial Intent `>= 4/5`, and zero `BLOCK` items in Field 3 or Field 4. A Field 4 hard fail overrides the total score.
- Output exact disposition: `PASS (ready for human approval)` or `REVISE BEFORE PUBLISH` with the required fixes in priority order. If gate 1 or gate 9 requires it, return **`HOLD: Research Required`** instead.

Credit: x-hook-and-post-scorer-ja
END OUTPUT SPEC

**Using the six angles for any B2B account:** the angles differ in where the opening starts: the reader's situation, a cause, a change, a fact, a doubt or an action. They are not a complete list. Keep an angle only when the supplied material truly supports it. Replace an unsupported one with another starting point found in this account's own readers and evidence, and record the replacement. Read "framework", "system output" and "method" as whatever this account offers and can show working, and choose proof its readers accept for that kind of offer.

## Procedure
1. Lock Field 1 from the submitted draft, target reader, voice contract, and evidence mode.
2. Compare distinct grounded hooks in Field 2 and verify the mobile opening limit.
3. Run the Field 3 link-placement and platform-hygiene gate (block any unapproved URL in either placement).
4. Score all 6 dimensions in Field 4 against the `>= 27/30` bar.
5. Audit and replace AI-slop phrasing and jargon in Field 5.
6. Produce targeted Before/After rewrites and a polished candidate in Field 6.
7. Issue the Field 7 publish disposition and complete the F4 self-check.

## Skills Executed
- `japanese-x-channel` v1.0.0: PASS
- `social-hook-test` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS

## Required Evidence Inputs
Before scoring a Japanese social draft or generating hook variations, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Submitted draft post or thread with source claim sheet:** exact Japanese draft text plus the verified source facts behind every number, duration, or comparison.
2. **Active voice and channel contract:** audience, register, allowed link placements and verified channel limits, each with its current source. This contract is supplied through Brand Voice & House Style and includes its required `self_reference_policy` (gate 5).
3. **Conditional proof and reuse records:** When a slot points to a visual, supply the rendered PNG and its text twin. When any past hook, receipt, template, or post is reused, supply its origin and the current upstream strategy.
4. **Series Receipt Ledger (required):** the ledger for the whole series, covering every week and every proof point, with the fields in gate 1. If missing, return **`HOLD: Research Required`**.
5. **Quote and long-form sources (required when cited):** the source files for every verbatim quote, the other slots in the same packet when the draft belongs to one, and the verified long-form piece for every receipt cited from one.
6. **Optional dated past-post history:** if historical comparison is requested, supplied metrics must be dated within 90 days; otherwise explicitly lock `Editorial-only fallback (過去データなし)`.

If the draft text or source grounding for factual/numeric claims is missing or stale, stop and return **`HOLD: Research Required`** listing the missing evidence checks before issuing a publish disposition. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Mandatory Content Entry Pair Before Hook Generation (v1.0.2, 2026-12-29); Deterministic Red-Flag Auto-Fails and Must-Follow Rubric Anchors (v1.0.1, 2026-12-28); Cross-Week Proof, Render, Reader Copy, and Reuse Gates.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
