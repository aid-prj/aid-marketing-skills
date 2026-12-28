---
name: line-editing-ja
legacy_id: SK-W13-JA
version: "1.0.1"
description: "Line-edit native Japanese drafts for Japanese readers: rhythm, register consistency, cutting redundant modifiers and textbook filler, removing banned jargon, and checking formatting compliance. Pairs with stop-ai-slop-jp. Distinct from line-editing-je (English by Japanese writers) and line-editing-en (native English)."
---

# Line Editing (Native Japanese)

## F1 Header block
Skill ID: SK-W13-JA | Skill: Line Editing for Native Japanese Drafts | Author credit: AID only, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-28) | Scope: sentence-level line editing of Japanese drafts written for Japanese readers across long-form articles, social posts, and marketing materials.
Scope statement: this skill produces only the six-field Japanese line-editing output at F3. It edits native Japanese prose for Japanese readers and is explicitly distinct from line-editing-je (which edits English drafts written by Japanese writers) and line-editing-en (which edits native English drafts). This skill never changes factual meaning, never invents evidence or writer stance, and never replaces fact-checking (use fact-checking-ja) or structural editing (use structural-editing). It pairs directly with stop-ai-slop-jp (run stop-ai-slop-jp first to score and strip AI writing tells, then run line-editing-ja to lock register, rhythm, jargon removal, and brand voice contract compliance).

## F2 Source pin and evidence discipline
- Basis: [AID] AID Japanese editorial craft standard (2026-12-28), paired with stop-ai-slop-jp (skills/stop-ai-slop-jp/SKILL.md) and voice-system-builder (skills/voice-system-builder/SKILL.md).
- Evidence labels: [AID] editorial craft rules; [CONTRACT] active brand voice contract rules supplied by the user; [DRAFT] verbatim lines from the supplied Japanese draft.
- Absent evidence is written "not supplied" (材料なし). When a brand voice contract is not supplied, this skill edits against general clear Japanese prose standards and explicitly flags "no brand voice contract supplied" in Field 1 rather than guessing surface rules.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Edit Lock and Surface Contract: the surface being edited (for example: long-form note story, framework article, institutional statement, short-form social post); the active brand voice contract carried (or explicitly marked "not supplied"); the locked pronoun and register rule (for example: わたし + だ・である plain spoken, or 私たち + です・ます polite); the banned-word list and formatting rules (bold, lists, hashtags, emoji, punctuation); and confirmation of whether stop-ai-slop-jp was run before this pass (with its 5-axis score if supplied, or marked "pending"). If no draft text is supplied, hold in this field.

Field 2. Six-Point Japanese Line-Edit Diagnosis (citing exact lines from the draft):
1. Sentence Rhythm and Phone-Width Readability: identify overly long sentences (generally over 60 to 80 Japanese characters without a natural breath break), monotonous identical endings repeated three or more times in a row (for example: 〜ます。〜ます。〜ます。 or 〜だ。〜だ。〜だ。), and dense paragraphs exceeding roughly five mobile screen lines.
2. Register Consistency: flag every unintended shift between だ・である and です・ます, every shift between spoken directness and stiff textbook tone, and every pronoun drift (for example: わたし switching to 弊社 or 私たち mid-piece outside the surface contract).
3. Redundant Modifiers, Textbook Filler, and Hedging: flag empty openers and transitions (まず最初に, それでは見ていきましょう, まとめると, いかがでしょうか), weak hedging (〜と言えるでしょう, 〜ではないでしょうか, 〜かもしれません used without genuine uncertainty), and stacked modifiers or nominalizations (〜を行う, 〜することが可能である, 〜という点において).
4. Banned Insider Jargon and Abstract Marketing-Speak: flag every word on the brand contract's banned list plus unexplained insider buzzwords (for example: abstract katakana or agency jargon left unglossed for the target reader), proposing plain concrete Japanese replacements that preserve exact meaning.
5. Punctuation, Symbols, and Formatting Compliance: check for banned em dashes (U+2014) and horizontal bars (U+2015), unauthorized bolding, decorative emoji, stray hashtags, misused 「」 versus 『』 quotation marks, raw Markdown tables on surfaces that forbid them, and dropped legacy closing lines.
6. Pairing Check with stop-ai-slop-jp: list any remaining AI-slop tells (balanced three-part symmetry, generic abstract openings, synthetic emotional sign-offs, unearned certainty) that survived the prior pass or require a stop-ai-slop-jp pass before release.

Field 3. Edited Japanese Text (Full Clean Copy): the complete line-edited Japanese text ready for the next gate, preserving every verified fact, number, quotation inside 「」, and certainty qualifier unchanged. Where a sentence cannot be tightened without knowing the writer's real stance or a missing concrete detail, leave meaning intact and place 【要確認：書き手の判断】 at that spot rather than inventing prose.

Field 4. Before-and-After Change Log: a numbered table of every substantive edit made (location, original Japanese line, edited Japanese line, edit class from the six diagnosis categories, and confirmation that factual meaning did not change). Any edit that would alter a claim's scope or certainty is NOT applied in Field 3 and is instead listed under "Deferred to Writer/Fact-Check."

Field 5. Compliance and Pairing Checklist Summary: pass/fail summary for (a) register consistency across the whole text, (b) banned-word count = 0, (c) em dash U+2014 and horizontal bar U+2015 count = 0, (d) surface formatting compliance (bold, lists, hashtags, emoji, tables), (e) zero factual meaning drift, and (f) stop-ai-slop-jp pairing status.

Field 6. Handoff and Release Readiness: one readiness verdict (READY FOR FACT-CHECK / READY FOR RELEASE GATE / RETURN TO WRITER), the exact remaining 【要確認：書き手の判断】 markers if any, and one sentence stating what this pass did not do (it did not verify factual accuracy, did not rewrite the article structure, and did not publish or schedule anything).

Credit line, written exactly as the last line of the Field 1 to Field 6 output: 出典：AID「line-editing-ja Line Editing (Native Japanese)」v1.0.1、2026-12-28。AID内製であり、外部の著者の理論ではない。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- LE1. Does Field 1 lock the surface, brand voice contract (or mark it not supplied), pronoun/register rule, formatting rules, and stop-ai-slop-jp status?
- LE2. Does Field 2 diagnose all six native-Japanese dimensions with exact draft citations?
- LE3. Does Field 3 deliver the complete edited Japanese text with zero invented facts, zero altered certainty labels, and 【要確認：書き手の判断】 used wherever writer judgment is needed?
- LE4. Does Field 4 log every substantive before-and-after change and separate any meaning-changing suggestions instead of silently applying them?
- LE5. Does Field 5 confirm zero banned words, zero em dashes (U+2014) and zero horizontal bars (U+2015), and surface formatting compliance?
- LE6. Does Field 6 issue a clear handoff verdict without claiming fact-checking or publication, and is the credit line exact and last?

## F5 Exclusions
Editing English drafts written by Japanese writers (use line-editing-je); editing native English drafts (use line-editing-en); fact-checking claims or verifying sources (use fact-checking-ja); rewriting the governing argument or section order (use structural-editing); inventing concrete scenes, statistics, or writer opinions to replace vague lines; silently altering numbers, quotes inside 「」, or certainty qualifiers; introducing em dashes (U+2014) or horizontal bars (U+2015); adding bolding or CTAs forbidden by the active brand voice contract; publishing or scheduling anything.

## F6 No additions rule
Only the F3 output in F8 layers. No extra writing advice sections or unsolicited rewrites of unrelated pieces.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D10 and D11 on the six fields; D17 on any claim strengthened during editing; D19 on every preserved quote, number, and name.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: conclusion, this week's action, today's decision, at most 2 numbers), layer 2 (Fields 1 to 6 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before handoff; record with build; a failed gate never advances to release.

## F10 Test hooks
Verify against a worked Japanese draft containing mixed です・ます / だ・である drift, banned insider jargon, redundant textbook filler, and em dashes, confirming zero meaning drift and 100% guardrail compliance.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter.

## Procedure
Lock the surface and brand voice contract (Field 1); run the six-point native Japanese diagnosis against the draft and stop-ai-slop-jp output (Field 2); produce the clean line-edited Japanese text without changing factual meaning (Field 3); compile the before-and-after change log (Field 4); verify all compliance checks including zero banned punctuation and formatting rules (Field 5); issue the handoff verdict to fact-checking-ja or the release gate (Field 6); run the F4 self-check.
