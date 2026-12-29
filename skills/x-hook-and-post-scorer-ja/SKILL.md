---
name: x-hook-and-post-scorer-ja
version: "1.0.6"
description: "Generate non-clickbait Japanese B2B X hooks and score X posts or threads for Japanese corporate marketers before publishing. Adapts hook-variation and post-scoring discipline into native Japanese B2B craft: zero clickbait, zero bare links in the main post or first self-reply, plain-voice discipline, and a 30-point rubric (>= 27/30 passing bar). Strictly model-agnostic and tool-agnostic."
---

# X Hook Generator and Post Scorer (Japanese B2B)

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

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order. Every hook and rewritten line must honor the active voice contract.

Field 1. Post intake and channel lock:
- Record post type (single post, main + self-reply, or multi-post thread), target reader (Japanese in-house corporate marketer at a mid-to-large company), single takeaway, and evidence mode (`With supplied post history` or `Editorial-only fallback`).
- Confirm every number, case detail, or quoted result in the draft is `[SUPPLIED]` and verified (or explicitly marked as a fictional example `架空の例`). Never invent first-person outcomes or engagement claims.
- Record the publication week, the Series Receipt Ledger check for every proof point, the rendered PNG and text twin for each visual slot (or text-only), and the freshness result for each reused item, per the Cross-Week Proof, Render, Reader Copy, and Reuse Gates. Also record the `self_reference_policy`, the automated verbatim check results, the comparison across all slots in the packet, and the verified long-form source of each cited receipt.

Field 2. Six non-clickbait Japanese B2B hook variations:
Generate exactly 6 opening-line candidates (first 1 to 2 lines, `<= 60` full-width characters total so the core tension lands above the mobile fold), one per angle:
1. **Concrete weekday scene (現場の一場面):** one recognizable desk or meeting moment the reader immediately pictures.
2. **Counter-intuitive mechanism (仕組みの逆転):** states why a common marketing habit stalls, grounded in a real framework or supplied fact.
3. **Before/After contrast (変化の対比):** sharp comparison between ad-hoc work and structured framework execution (no hype, no fake multipliers).
4. **Specific number or constraint (具体的な数字・条件):** opens with one verified supplied number or concrete constraint (time, step count, scope) with its condition intact.
5. **Reader's silent objection (読者の本音):** voices the exact skepticism a corporate marketer feels in a meeting, then pivots to the practical fix.
6. **Direct usable takeaway (そのまま使える実務結論):** states the one rule or checklist item the reader can test on Monday morning.

**Hard hook bans (automatic reject):**
- Zero hooks reused from the past without a passing reuse freshness check (Cross-Week Proof, Render, Reader Copy, and Reuse Gates, gate 4).
- Zero hooks with an unverifiable time claim or a raw skill slug (gate 3).
- Zero clickbait teasers ("知らないと損する", "99%が間違えている", "保存必須", "驚愕の", "神ツール").
- Zero vague curiosity gaps that withhold the point until a reply.
- Zero greeting or self-introduction openers ("おはようございます", "今日は〜について話します").

Field 3. Link-placement and X platform-hygiene gate:
Check every item (`PASS` / `BLOCK`):
1. **Zero bare links in main post AND first self-reply:** main post and self-reply #1 must deliver standalone value with zero raw URLs (place any reference URL only in a later reply or bio pointer per channel policy). **Zero-Link does not mean Zero-CTA:** readers who are ready to act need a concrete next step even when no link is allowed. When the main post or first self-reply cannot carry a bare external URL, an action-oriented post still gives one through either (a) a compact, copy-pasteable starter prompt inside the first self-reply, with a safe-data reassurance such as using dummy or placeholder data (例: 「まずはダミーデータで試してください」), or (b) a calm, zero-link pointer to the pinned post or the profile bio (例: 「続きは固定ポストにまとめています」).
2. **Character and scan budget:** main post fits cleanly within 140 full-width Japanese characters (or explicitly justified long-post budget with short 1 to 2 sentence paragraphs and clear line breaks).
3. **Zero formatting clutter:** zero markdown bold (`**`), zero decorative emoji spam, zero hashtag stuffing (0 hashtags by default for natural B2B peer tone).
4. **Voice and tone check:** natural, peer-level Japanese appropriate to the locked brand voice (no condescending lecture tone, no agency-buzzword padding, no robotic polite boilerplate when plain peer tone is locked).
5. **Series receipt ledger:** the required Series Receipt Ledger was checked before using every proof point, and every use complies with gate 1 below.
6. **Visual render gate:** every slot that points to a visual has a rendered PNG and its text twin; otherwise the slot is text-only (gate 2 below).
7. **Reader copy claims and language:** the pre-flight duration scan ran; zero unverifiable time claims, zero raw skill slugs, and zero internal chain or skill codes in cold reader copy (gate 3 below).
8. **Reuse freshness:** every reused hook, receipt, template, or post passed the reuse freshness gate (gate 4 below).
9. **Self-reference policy:** public copy follows the `self_reference_policy` in Brand Voice & House Style (gate 5 below).
10. **Internal QA leakage:** no internal QA scores or audit numbers in public copy (gate 6 below).
11. **Verbatim quote integrity:** every verbatim quote or real-output block passed the automated exact-substring check (gate 7 below).
12. **Distinct slots:** no two slots in the packet duplicate each other in substance or structure (gate 8 below).
13. **Verified long-form sources:** every receipt cited from a long-form piece comes from an existing verified piece; otherwise stop with `HOLD: Research Required` (gate 9 below).
14. **Word and character counts:** every stated word or character count matches the actual count (gate 10 below).

Field 4. Six-dimension 30-point post score:
Score the submitted draft (1 to 5 on each dimension, max 30) with one evidence-backed sentence per score:
1. **Hook Clarity and Scroll-Stop (1-5):** does line 1 earn a second look from a busy corporate marketer without clickbait?
2. **Peer Voice and Natural Japanese (1-5):** does it sound like a sharp Japanese practitioner rather than translated English or AI boilerplate? **Hard fail:** mark this row `BLOCK` and score 1/5 if public copy violates the `self_reference_policy` in Brand Voice & House Style (gate 5).
3. **Value Density and Concreteness (1-5):** does the post give a concrete mechanism, example, or usable move instead of abstract advice? **Worked Output Proof:** readers need to see the actual result before they can judge whether a method works. Every proof or framework post shows at least one concrete verbatim output excerpt: a real before and after line, or actual system output. **Hard fail:** mark this row `BLOCK` and score 1/5 if a proof or framework post has no such excerpt, including when it offers only an abstract "A beats B" claim or a deferred promise such as "we'll share the logs later" (「ログは後日公開します」). **Series Proof:** the same reader never meets the same proof twice in the same form; apply the Series Receipt Ledger rule in gate 1. **Hard fail:** mark this row `BLOCK` and score 1/5 if any proof point fails the Series Receipt Ledger check (gate 1), or if a verbatim quote or real-output block fails the automated exact-substring check (gate 7). If there are not enough fresh, verified receipts, or a cited long-form source is missing or unverified (gate 9), stop and return **`HOLD: Research Required`**.
4. **Structure and Mobile Readability (1-5):** are line breaks, rhythm, and paragraph length effortless on a phone screen? **Anti-Formulaic Structure and Reader Payoff:** readers keep reading when each post adds something new and useful to them. Do not repeat the same mechanical structure across consecutive posts or replies (for example, the same 三つ three-step list each time). Do not frame public posts as inward QA or audit-log reports; public copy delivers a payoff to the reader, not a report on internal process. **Hard fail:** mark this row `BLOCK` and score 1/5 if two consecutive posts or replies use the same mechanical structure, or if any public post reports internal checks, audits, or process instead of giving the reader a payoff. **Packet-wide extension:** apply the same reader-payoff and variety requirements to every slot in the packet. **Hard fail:** mark this row `BLOCK` and score 1/5 if public copy contains internal QA scores or audit numbers (gate 6), or if any two slots in the packet, consecutive or not, duplicate each other in substance or structure (gate 8).
5. **Trust, Honesty, and Zero Hype (1-5):** are all claims bounded, verified, and free of exaggerated promises or banned jargon? **Hard fail:** mark this row `BLOCK` and score 1/5 if reader copy contains an unverifiable time claim (for example 「30秒で」) or a raw skill slug (gate 3), or if a reused hook, receipt, template, or post has not passed the reuse freshness check (gate 4). **Hard fail:** mark this row `BLOCK` and score 1/5 if the pre-flight duration scan did not run, if cold reader copy contains an internal chain or skill code (gate 3), or if a stated word or character count differs from the actual count (gate 10).
6. **Trial Intent ("Would a corporate marketer bookmark or try this?") (1-5):** primary pass/fail bar. Would a skeptical Japanese corporate marketer actually save or apply this at work? For action-oriented posts, also record how many carry an actionable CTA under Field 3 item 1, out of all action-oriented posts in the packet. **Hard fail:** mark this row `BLOCK` and score 1/5 if a packet contains action-oriented posts and 0% of them carry an actionable CTA. **Hard fail:** mark this row `BLOCK` and score 1/5 if any slot points to a visual without both a rendered PNG and its text twin (gate 2).

Field 5. Anti-slop and B2B jargon audit:
- List every detected AI-slop pattern ("〜ではなく〜だ" overuse, triple parallel slogans, empty intensifiers like "圧倒的に" or "劇的に", self-labeling like "結論から言うと") and every corporate buzzword that clouds plain meaning.
- Provide an exact plain-Japanese replacement for each flagged phrase.
- Include every raw skill slug and internal chain or skill code found in reader copy and replace it with a plain Japanese description. Include any internal QA score or audit number and any self-reference that violates the `self_reference_policy`.

Field 6. Targeted rewrite diff (mandatory if total score `< 30` or any dimension `< 5`):
- Show `Before` -> `After` for the weakest lines and provide one fully polished revision ready for final human review, preserving every verified fact and keeping main post + first self-reply 100% bare-link-free.
- Recheck the revised candidate against all ten Cross-Week Proof, Render, Reader Copy, and Reuse Gates before issuing Field 7.

Field 7. Publish disposition:
- **Passing bar:** `>= 27/30` (90%+), zero dimension below `4/5`, at least three dimensions at `5/5`, Trial Intent `>= 4/5`, and zero `BLOCK` items in Field 3 or Field 4. A Field 4 hard fail overrides the total score.
- Output exact disposition: `PASS (ready for human approval)` or `REVISE BEFORE PUBLISH` with the top 1 to 3 fixes required. If gate 1 or gate 9 requires it, return **`HOLD: Research Required`** instead.

Credit: x-hook-and-post-scorer-ja
END OUTPUT SPEC

**Using the six angles for any B2B account:** the angles differ in where the opening starts: the reader's situation, a cause, a change, a fact, a doubt or an action. They are not a complete list. Keep an angle only when the supplied material truly supports it. Replace an unsupported one with another starting point found in this account's own readers and evidence, and record the replacement. Read "framework", "system output" and "method" as whatever this account offers and can show working, and choose proof its readers accept for that kind of offer.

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
2. **Active voice and channel contract:** locked Japanese corporate marketer audience (zero SMB/bakery/local-shop examples), plain peer register, and 9-13 link-placement rule. This contract is supplied through Brand Voice & House Style and includes its required `self_reference_policy` (gate 5).
3. **Conditional proof and reuse records:** When a slot points to a visual, supply the rendered PNG and its text twin. When any past hook, receipt, template, or post is reused, supply its origin and the current upstream strategy.
4. **Series Receipt Ledger (required):** the ledger for the whole series, covering every week and every proof point, with the fields in gate 1. If missing, return **`HOLD: Research Required`**.
5. **Quote and long-form sources (required when cited):** the source files for every verbatim quote, the other slots in the same packet when the draft belongs to one, and the verified long-form piece for every receipt cited from one.
6. **Optional dated past-post history:** if historical comparison is requested, supplied metrics must be dated within 90 days; otherwise explicitly lock `Editorial-only fallback (過去データなし)`.

If the draft text or source grounding for factual/numeric claims is missing or stale, stop and return **`HOLD: Research Required`** listing the missing evidence checks before issuing a publish disposition.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Mandatory Content Entry Pair Before Hook Generation (v1.0.2, 2026-12-29); Deterministic Red-Flag Auto-Fails and Must-Follow Rubric Anchors (v1.0.1, 2026-12-28); Cross-Week Proof, Render, Reader Copy, and Reuse Gates.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
