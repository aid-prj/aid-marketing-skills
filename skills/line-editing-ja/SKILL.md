---
name: line-editing-ja
version: "1.3.0"
description: "Line-edit native Japanese drafts for Japanese corporate readers with a modular prose quality pack: paragraph-level argument progression, cognitive rhythm waves, strict meaning-preserving clarity, naturalness scoring, register consistency, banned jargon removal, and anti-slop verification. Pairs with stop-ai-slop-jp. Strictly model-agnostic and tool-agnostic."
---

# Line Editing (Native Japanese Prose Quality Pack)

## F1 Header block
Skill: Line Editing (Native Japanese Prose Quality Pack) | Canonical slug: line-editing-ja | Author credit: AID only, in the exact credit line at F3 | Skill version: v1.3.0 (2026-12-29; added the Japanese punctuation spacing rule to the Note cleanup pass) | Scope: sentence-level and paragraph-level line editing of native Japanese drafts written for Japanese readers across long-form articles, business proposals, executive memos, and social posts.
Scope statement: this skill produces only the seven-field Japanese line-editing output at F3. It edits native Japanese prose for Japanese readers and is explicitly distinct from `line-editing-je` (which edits English drafts written by Japanese writers) and `line-editing-en` (which edits native English drafts). It is strictly model-agnostic and tool-agnostic: it never names, ranks, or recommends specific AI models or vendor tools, and works inside whatever tool or workflow the marketer already uses. This skill never changes factual meaning, never invents evidence or writer stance, never alters certainty calibration, and never replaces fact-checking (use `fact-checking-ja`) or whole-document structural rewriting (use `structural-editing`). It pairs directly with `stop-ai-slop-jp` (run `stop-ai-slop-jp` first to strip obvious AI writing tells, then run `line-editing-ja` to lock paragraph logic, cognitive rhythm, natural Japanese clarity, register, and brand voice contract compliance).

## F2 Source pin and evidence discipline
- Basis: [AID] AID Japanese editorial craft standard (2026-12-28), paired with `stop-ai-slop-jp` (`skills/stop-ai-slop-jp/SKILL.md`) and `voice-system-builder` (`skills/voice-system-builder/SKILL.md`).
- External craft principles adapted (strictly text-level rules; see References and Adaptation Notes below): paragraph-level argument progression and strictness (`japanese-tech-writing`), cognitive-mode rhythm design (`cognitive-rhythm-writing`), meaning-preserving Japanese line editing (`yomiyasu`, text rules only), and business Japanese naturalness diagnostics (`natural-japanese`).
- Evidence labels: [AID] editorial craft rules; [CONTRACT] active brand voice contract rules supplied by the user; [DRAFT] verbatim lines from the supplied Japanese draft.
- Absent evidence is written "not supplied" (材料なし). When a brand voice contract is not supplied, this skill edits against clear Japanese business/editorial prose standards and explicitly flags "no brand voice contract supplied" in Field 1 rather than guessing surface rules.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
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
- AID 30-Point Prose Bar (6 dimensions x 5 points; passing bar >= 27/30, no dimension < 4/5, at least three at 5/5):
  1. Paragraph Logic & Argument Tightness (1-5)
  2. Cognitive Rhythm & Mobile Readability (1-5)
  3. Natural Japanese & Certainty Fidelity (1-5)
  4. Concrete Clarity & Zero Empty Filler (1-5)
  5. Register, Voice & Formatting Compliance (1-5)
  6. Reader Trial-Intent Readiness ("Would a real Japanese corporate marketer keep reading and act on this?") (1-5)

Field 6. Compliance and Pairing Checklist Summary: pass/fail summary for (a) register consistency across the whole text, (b) banned-word count = 0, (c) em dash U+2014 and horizontal bar U+2015 count = 0, (d) surface formatting compliance (bold, lists, hashtags, emoji, tables), (e) zero factual meaning or certainty drift, (f) `stop-ai-slop-jp` pairing status, and (g) 30-point bar result (>= 27/30 PASS or REWORK).

Field 7. Handoff and Release Readiness: one readiness verdict (`READY FOR FACT-CHECK` / `READY FOR RELEASE GATE` / `RETURN TO WRITER`), the exact remaining `【要確認：書き手の判断】` markers if any, and one sentence stating what this pass did not do (it did not verify factual accuracy, did not rewrite the overall document strategy, and did not publish or schedule anything).

Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：AID「line-editing-ja Line Editing (Native Japanese Prose Quality Pack)」v1.3.0、2026-12-29。AID内製であり、外部の著者の理論ではない。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- LE1. Does Field 1 lock the surface, use-case mode, brand voice contract (or mark it not supplied), pronoun/register rule, formatting rules, and `stop-ai-slop-jp` status?
- LE2. Does Field 2 diagnose all eight native-Japanese prose dimensions with exact draft citations?
- LE3. Does Field 3 deliver the complete edited Japanese text with zero invented facts, zero altered certainty labels, and `【要確認：書き手の判断】` used wherever writer judgment is needed?
- LE4. Does Field 4 log every substantive before-and-after change and separate any meaning-changing suggestions instead of silently applying them?
- LE5. Does Field 5 report both the auxiliary naturalness diagnostic (marked non-substitutable) and the 30-point bar (>= 27/30, no dimension < 4/5, at least three at 5/5)?
- LE6. Does Field 6 confirm zero banned words, zero em dashes (U+2014) and zero horizontal bars (U+2015), and surface formatting compliance?
- LE7. Does Field 7 issue a clear handoff verdict without claiming fact-checking or publication, and is the credit line exact and last?

## F5 Exclusions
Editing English drafts written by Japanese writers (use `line-editing-je`); editing native English drafts (use `line-editing-en`); fact-checking claims or verifying sources (use `fact-checking-ja`); rewriting the governing argument or section order (use `structural-editing`); approver-perspective logic and premise interrogation on decision memos (use `executive-memo-critical-review-ja`); inventing concrete scenes, statistics, or writer opinions to replace vague lines; silently altering numbers, quotes inside `「」`, or certainty qualifiers; introducing em dashes (U+2014) or horizontal bars (U+2015); adding bolding or CTAs forbidden by the active brand voice contract; copying external Unicode data files; publishing or scheduling anything.

## F6 No additions rule
Only the F3 output in F8 layers. No extra writing advice sections or unsolicited rewrites of unrelated pieces.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D10 and D11 on the seven fields; D17 on any claim strengthened during editing; D19 on every preserved quote, number, and name.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: conclusion, this week's action, today's decision, at most 2 numbers), layer 2 (Fields 1 to 7 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before handoff; record with build; a failed gate never advances to release.

## F10 Test hooks
- T1: Verify against a worked Japanese business draft containing mixed `です・ます` / `だ・である` drift, vague `AではなくB` negations, monotonous `〜ます` endings, redundant textbook filler, certainty inflation risk, and em dashes, confirming zero meaning drift, >= 27/30 score, and 100% guardrail compliance.
- T2: Verify A/B lift against a plain baseline draft on real AID copy, confirming the edited copy beats baseline on the 30-point rubric without adding unverified claims.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Supersedes v1.0.1 with the modular Japanese Prose Quality Pack (v1.1.0, 2026-12-28).

## Procedure
1. Lock the surface, use-case mode, and brand voice contract (Field 1).
2. Run the eight-point Japanese Prose Quality Diagnosis against the draft and `stop-ai-slop-jp` output (Field 2).
3. Produce the clean line-edited Japanese text without changing factual meaning or certainty strength (Field 3).
4. Compile the before-and-after change log and separate meaning-changing suggestions (Field 4).
5. Score the auxiliary naturalness diagnostic and the AID 30-point prose bar (Field 5).
6. Verify all compliance checks including zero banned punctuation and formatting rules (Field 6).
7. Issue the handoff verdict to `fact-checking-ja` or the release gate (Field 7) and run the F4 self-check.

## References and Adaptation Notes
- `japanese-tech-writing` (k16shikano, Unlicense): adapted paragraph-level argument structure, counterfactual negation rules, concession attribution, and bans on LLM empty phrases and translation-style personification.
- `cognitive-rhythm-writing` (k16shikano, Unlicense): adapted cognitive-mode switching (`観察 -> 逡巡 -> 断定 -> 再観察`), sentence beat variation, and paragraph density wave checks.
- `yomiyasu` (nanaism, MIT): adapted text-level line-editing principles only (strict meaning preservation, subject-object clarity, cutting self-labeling and negative contrasts, concretizing metaphor verbs, use-case modes). Zero bundled Unicode License V3 data files were copied or referenced.
- `natural-japanese` (coji, MIT): adapted certainty-calibration preservation rules and the auxiliary naturalness diagnostic framework, paired with AID's human-style 30-point reader bar.

## Skills Executed
- Internal lifecycle and wiring check v1.0.0, skills library: PASS: overnight branch reconciliation, conflict resolution, and wiring check of consuming workflows for this integration pull request.
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required Evidence Inputs
Before running an edit, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **The draft as received**, copied in full, plus the writer's source text where one exists (otherwise recorded as "not supplied").
2. **Brand Voice & House Style specification:** the generic brand-supplied Tone & Manner input (pronoun and politeness rules, audience definition, the brand's own closing line if any, banned words, and series-level constraints). When the draft is a Japanese Note article, this is the same specification handed through from `note-long-form-article-ja`.
3. **For a Japanese Note article:** the drafted body from `note-long-form-article-ja` and its internal source index, so rhythm and numeral checks can be collated.

If any required input is missing or stale, stop and return **`HOLD: Research Required`** naming the exact missing input before editing.

## Upstream and Downstream Wiring (v1.2.0, 2026-12-29)
Brand-agnostic: this skill is reusable by any company or brand and never hard-codes a brand's pronoun, audience, or closing line.
- **Upstream Tone & Manner input:** the **Brand Voice & House Style** specification. Register, pronoun, and banned-word edits follow it; this skill does not invent a house style.
- **Downstream handoff for Japanese Note articles:** when the draft is a Japanese Note article, the edited text is handed to `note-long-form-article-ja` for its Section A to J QC Gate and Ship verdict, and then to `japanese-note-channel` Mode 2 for packaging. This skill does not claim the Ship verdict of `note-long-form-article-ja`.
- The seven-field output at F3 stays this skill's output. The Note cleanup pass below is recorded as part of Field 2 (diagnosis), Field 3 (edited text), Field 4 (change log), and Field 7 (handoff) when the draft is a Japanese Note article.

## Note Line-Break Rhythm & Zero-Disclaimer/Meta-Artifact Cleanup Pass (v1.2.0, 2026-12-29)
Run this pass on every Japanese Note article draft, after the eight-point diagnosis and before Field 7. Every change is logged in Field 4 and must preserve factual meaning and certainty strength. Universal Note editorial standards, Sections A and B:

### Zero-disclaimer and meta-artifact cleanup (Section A)
- Remove every hit of the banned strings: "[DRAFT", "DRAFT ONLY", "下書き", "※", "架空", "検証用", "社内検証", "模擬", "ペルソナ", "シミュレーション", "モック", "サンプルとして", "実際の事例ではありません", "未検証の仮説", "あくまで一例", "本記事は", "この記事では説明しません", including footnotes and captions pasted into the body. A claim that only survives with such a disclaimer is flagged in Field 4 as deferred to the writer to delete or replace with shown evidence; it is not re-hedged.
- Remove production artifacts from the body: file names (".md", ".png"), "SHA-256", hashes, file paths, figure markers, caption labels, alt-text labels, paired-text labels, skill slugs and IDs, stage labels, version strings, quality-check labels, packet labels, and brief labels.
- Move any inline image caption to Note's own caption field and any inline alt text to Note's own alt field, recorded as a packaging note for `japanese-note-channel` Mode 2. Neither stays in the body.
- Remove verification narration, score storytelling, and standalone caution notes. The one permitted instruction line is the anonymisation line inside the starter block.
- Remove invented results from worked examples, or flag them in Field 4 as deferred to the writer when removal would change a claim the writer must decide.

### Line-break rhythm cleanup (Section B)
- Join a paragraph split into one sentence per line into one unbroken block, outside lists, the starter block, and quoted outputs.
- Paragraphs hold 2 to 5 sentences and at most 200 Japanese characters. Split longer paragraphs where the reader's question changes, without splitting a condition from its conclusion.
- Single-sentence paragraphs are at most 20 percent of all paragraphs, and never 3 in a row.
- Exactly one blank line between blocks. Remove runs of 2 or more empty lines, and insert one empty line where a heading, list, or quote touches body text.
- An H2 appears every 600 to 1,000 characters; no stretch over 1,200 characters without a heading; H3 only under an H2, at most 3 per H2. Heading wording changes that alter meaning are flagged, not made silently.
- Lists: at most 5 items, each at most 60 characters, parallel grammatical form. Convert pipe tables into paired lists or short paragraphs; zero Markdown pipe tables.
- Blockquotes only for quoted outputs: at most 2 blocks, each at most 300 characters.

### Japanese punctuation spacing (v1.3.0)
- Japanese punctuation spacing: zero ASCII spaces or full-width spaces directly after 。 、 ！ ？ and closing brackets (」 』 ） 】 and similar) inside body prose, headings, lists, and blockquotes. Remove the space and log it in Field 4.
- Also detect the residue pattern left when a citation token between 。 or 、 and a following space is removed: the token disappears and the space stays behind the punctuation or closing bracket. Remove that leftover space as well.
- Record the grep count of punctuation or closing brackets directly followed by an ASCII space or a full-width space (must be 0).

### Pass result
- Record grep counts for the Section A banned strings and production artifacts (must be 0), the paragraph, single-sentence, blank-line, heading, list, table, and quote counts, the Japanese punctuation spacing count (must be 0), and each removal or move.
- Any remaining Section A or Section B failure is returned to `note-long-form-article-ja` as `STOP: FAIL` with the rule named. A single FAIL in Section A or B blocks Ship.

## Changelog (v1.3.0)
- v1.3.0 (2026-12-29): Added the Japanese punctuation spacing rule to the Note cleanup pass: zero ASCII or full-width spaces directly after 。 、 ！ ？ and closing brackets, including leftover spaces after stripped citation tokens; record the grep count (must be 0).
- v1.2.0 (2026-12-29): Wired the generic Brand Voice & House Style specification as the upstream Tone & Manner input and the downstream handoff of Japanese Note articles to note-long-form-article-ja; added Required Evidence Inputs with HOLD: Research Required; added the Note Line-Break Rhythm & Zero-Disclaimer/Meta-Artifact Cleanup Pass enforcing the universal Note editorial standards, Sections A and B; removed the internal lifecycle slug and internal repository name from the Skills Executed record for the public repository boundary.
