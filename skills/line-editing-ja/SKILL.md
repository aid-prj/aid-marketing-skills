---
name: line-editing-ja
version: "1.3.1"
description: "Line-edit native Japanese drafts for Japanese corporate readers with a modular prose quality pack: paragraph-level argument progression, cognitive rhythm waves, strict meaning-preserving clarity, naturalness scoring, register consistency, banned jargon removal, and anti-slop verification. Pairs with stop-ai-slop-jp. Strictly model-agnostic and tool-agnostic. Use when editing a Japanese draft line by line."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Line Editing (Native Japanese Prose Quality Pack)

For a [preflight rebuild](../../docs/preflight-rebuild.md), preserve the exact original. Before judging or editing, open successful work for comparable readers and placements. Record the observed response, basis for comparison and one reason a reader might pause. Treat that reason as a hypothesis. If evidence is unavailable, disclose the gap and keep the review provisional.

For every cut, record what the line was meant to do for the reader. Give the drafting assistant the lost job and a verified detail that can do it, or the precise missing fact. A bare inventory of facts still needs rebuilding. RETURN TO WRITER goes back to that assistant in the same turn. Recheck the complete alternatives against the same prose bar and retain the seven fields internally.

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The Japanese draft, the reader, and the prose quality rules of this skill.

**Outputs**
- An edited draft that keeps the meaning, with what changed.

**Failure behaviour**
- If the draft or reader is missing, stop and say so. Do not change the meaning or add claims.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Edit Lock, Use-Case Mode, and Surface Contract:
- Surface being edited and use-case mode: pick one of (a) `長文解説・記事モード` (long-form Note/blog articles), (b) `ビジネス文書・提案書モード` (proposals, memos, reports), or (c) `短文SNS・投稿モード` (short-form social copy).
- Active brand voice contract carried (or explicitly marked "not supplied").
- Locked pronoun and register rule (for example: `わたし` + `だ・である` plain spoken, or `私たち` + `です・ます` polite).
- Banned-word list and formatting rules (bold limits, lists, hashtags, emoji, punctuation).
- Confirmation of whether `stop-ai-slop-jp` was run before this pass (with its 5-axis score if supplied, or marked "pending").
- If no draft text is supplied, hold in this field.

Field 2. Eight-Point Japanese Prose Quality Diagnosis (citing exact lines from the draft):
1. Paragraph-Level Argument Progression (from `japanese-tech-writing`):
   - One topic per paragraph: split long paragraphs that mix multiple stages (investigation, reporting, verification, evaluation).
   - Topic-first opening sentence: verify that reading the first sentence of each paragraph tells the reader what the paragraph is about.
   - Explicit inter-paragraph connectors: check that paragraph heads signal logical relation to the prior paragraph (`であれば`, `実際`, `しかし`, `この例から`).
   - One-way argument flow: eliminate conclude -> rebut -> re-conclude loops; resolve counterarguments and caveats before placing the conclusion once.
   - Precision in negation and contrast: when writing `AではなくB`, require a one-sentence basis (often a counterfactual `もしAなら〜だっただろう`); quote exact negated propositions in `「」` instead of vague denials (`何もかもが解決するわけではない`); keep parallel predicate structures when contrasting two concepts; attribute surface concessions to common view or reader voice (`〜と要約できてしまうかもしれない`) rather than stating a later-corrected claim as the author's own causal fact; hold climactic numbers/facts until the climax paragraph; place forward references (`後述する`) only at paragraph or section ends.
2. Cognitive Rhythm and Density Waves (from `cognitive-rhythm-writing`):
   - Cognitive-mode transitions: check whether explanatory prose moves intentionally across modes (`観察 -> 逡巡 -> 断定 -> 再観察`) instead of flattening into monotonous textbook assertions.
   - Sentence beat and phone-width readability: flag overly long sentences (over 60 to 80 Japanese characters without a natural breath break), three or more identical endings in a row (`〜ます。〜ます。〜ます。` or `〜だ。〜だ。〜だ。`), and uniform wall-of-text paragraphs exceeding roughly five mobile lines.
   - Paragraph density waves: verify alternation between dense analytical blocks and short breather/pivot lines, keeping unresolved tension cleanly closed by section end.
3. Strict Meaning-Preserving Clarity (from `yomiyasu`, text rules only):
   - Zero added information: verify that no edit introduces facts, examples, or opinions absent from the draft.
   - Subject-object clarity: make `誰が・何を` explicit where passive or omitted subjects create ambiguity.
   - Cut self-labeling and negative-contrast crutches: flag meta-signposts (`ここで重要なのは〜`, `注目すべき点は〜`) and reflexive `単なる〜ではなく〜` constructions that add words without adding meaning.
   - Concretize metaphor verbs and ban translation-style personification: flag abstract translation-style verbs (`課題を運ぶ`, `構造が効く`, `開かれた問い`, `データが語る`) and replace them with concrete human/system actions.
   - Comma and bolding discipline: control excessive commas inside short clauses and restrict bolding to the surface contract's ceiling (zero bold on surfaces that forbid it).
4. Exact Certainty Calibration and Naturalness Check (from `natural-japanese`):
   - Preserve certainty strength verbatim: soften empty hedges without inflating certainty (for example: `作業効率を大幅に向上させることができると言えるでしょう` -> `作業の効率は大きく上がるだろう`, preserving cautious inference rather than upgrading to `はずだ` or flat assertion).
   - Morphological/surface naturalness audit: flag stiff nominalizations (`〜を行う`, `〜することが可能である`, `〜という点において`), stacked modifiers, and unnatural collocations.
5. Register and Pronoun Consistency:
   - Flag every unintended shift between `だ・である` and `です・ます`, every shift between spoken directness and stiff textbook tone, and every pronoun drift (for example: `わたし` switching to `弊社` or `私たち` outside the surface contract).
6. Redundant Modifiers, Textbook Filler, and LLM Empty Phrases:
   - Flag empty openers and transitions (`まず最初に`, `それでは見ていきましょう`, `まとめると`, `いかがでしょうか`, `言うまでもなく`, `〜が重要です`) and weak hedging used without genuine uncertainty.
7. Banned Insider Jargon and Abstract Marketing-Speak:
   - Flag every word on the brand contract's banned list plus unexplained insider buzzwords, proposing plain concrete Japanese replacements that preserve exact meaning.
8. Punctuation, Symbols, Formatting Compliance, and Anti-Slop Pairing:
   - Check for banned em dashes (U+2014) and horizontal bars (U+2015), unauthorized bolding, decorative emoji, stray hashtags, misused `「」` versus `『』` quotation marks, raw Markdown tables on surfaces that forbid them, and remaining AI-slop tells (balanced three-part symmetry, generic abstract openings, synthetic emotional sign-offs) from `stop-ai-slop-jp`.

Field 3. Edited Japanese Text (Full Clean Copy): the complete line-edited Japanese text ready for the next gate, preserving every verified fact, number, quotation inside `「」`, and certainty qualifier unchanged. Where a sentence cannot be tightened without knowing the writer's real stance or a missing concrete detail, leave meaning intact and place `【要確認：書き手の判断】` at that spot rather than inventing prose.

Field 4. Before-and-After Change Log: a numbered table of every substantive edit made (location, original Japanese line, edited Japanese line, edit class from the eight diagnosis categories, and confirmation that factual meaning and certainty strength did not change). Any edit that would alter a claim's scope or certainty is NOT applied in Field 3 and is instead listed under "Deferred to Writer/Fact-Check."

Field 5. Diagnostic Naturalness Score and 30-Point Quality Check:
- Auxiliary Naturalness Diagnostic (0 to 100, from `natural-japanese`, before -> after): report sub-scores for (a) sentence naturalness & certainty fidelity, (b) paragraph logic & connector clarity, (c) rhythm & density wave variety, and (d) zero-slop / zero-jargon cleanliness. Explicitly note that this diagnostic score is an auxiliary check only and never substitutes for human reader verification.
- The library 30-Point Prose Bar (6 dimensions x 5 points; passing bar >= 27/30, no dimension < 4/5, at least three at 5/5):
  1. Paragraph Logic & Argument Tightness (1-5)
  2. Cognitive Rhythm & Mobile Readability (1-5)
  3. Natural Japanese & Certainty Fidelity (1-5)
  4. Concrete Clarity & Zero Empty Filler (1-5)
  5. Register, Voice & Formatting Compliance (1-5)
  6. Reader Trial-Intent Readiness ("Would the intended reader keep reading and take the action this draft is meant to support?") (1-5)

Field 6. Compliance and Pairing Checklist Summary: pass/fail summary for (a) register consistency across the whole text, (b) banned-word count = 0, (c) em dash U+2014 and horizontal bar U+2015 count = 0, (d) surface formatting compliance (bold, lists, hashtags, emoji, tables), (e) zero factual meaning or certainty drift, (f) `stop-ai-slop-jp` pairing status, and (g) 30-point bar result (>= 27/30 PASS or REWORK).

Field 7. Handoff and Release Readiness: one readiness verdict (`READY FOR FACT-CHECK` / `READY FOR RELEASE GATE` / `RETURN TO WRITER`), the exact remaining `【要確認：書き手の判断】` markers if any, and one sentence stating what this pass did not do (it did not verify factual accuracy, did not rewrite the overall document strategy, and did not publish or schedule anything).

Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：ライブラリ管理者「line-editing-ja Line Editing (Native Japanese Prose Quality Pack)」v1.3.0、2026-12-29。ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC
Surface and reader for any draft: if none of the three modes in Field 1 fits the surface, name the surface and set its rules from how it is read (where, how long, before which action) and from the limits it imposes, then apply the eight checks at that length. Wherever a line says "Japanese corporate marketer", judge as the reader named for this draft.

## Procedure
1. Lock the surface, use-case mode, and brand voice contract (Field 1).
2. Run the eight-point Japanese Prose Quality Diagnosis against the draft and `stop-ai-slop-jp` output (Field 2).
3. Produce the clean line-edited Japanese text without changing factual meaning or certainty strength (Field 3).
4. Compile the before-and-after change log and separate meaning-changing suggestions (Field 4).
5. Score the auxiliary naturalness diagnostic and the library 30-point prose bar (Field 5).
6. Verify all compliance checks including zero banned punctuation and formatting rules (Field 6).
7. Issue the handoff verdict to `fact-checking-ja` or the release gate (Field 7) and run the F4 self-check.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required Evidence Inputs
Before running an edit, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **The draft as received**, copied in full, plus the writer's source text where one exists (otherwise recorded as "not supplied").
2. **Brand Voice & House Style specification:** the generic brand-supplied Tone & Manner input (pronoun and politeness rules, audience definition, the brand's own closing line if any, banned words, and series-level constraints). When the draft is a Japanese Note article, this is the same specification handed through from `note-long-form-article-ja`.
3. **For a Japanese Note article:** the drafted body from `note-long-form-article-ja` and its internal source index, so rhythm and numeral checks can be collated.

If any required input is missing or stale, stop and return **`HOLD: Research Required`** naming the exact missing input before editing. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; References and Adaptation Notes; Upstream and Downstream Wiring (v1.2.0, 2026-12-29); Note Line-Break Rhythm & Zero-Disclaimer/Meta-Artifact Cleanup Pass (v1.2.0, 2026-12-29).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog (v1.3.0).
