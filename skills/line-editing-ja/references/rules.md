
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill: Line Editing (Native Japanese Prose Quality Pack) | Canonical slug: line-editing-ja | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v1.3.1 (2026-12-29; added the Japanese punctuation spacing rule to the Note cleanup pass) | Scope: sentence-level and paragraph-level line editing of native Japanese drafts written for Japanese readers across long-form articles, business proposals, executive memos, and social posts.
Scope statement: this skill produces only the seven-field Japanese line-editing output at F3. It edits native Japanese prose for Japanese readers and is explicitly distinct from `line-editing-je` (which edits English drafts written by Japanese writers) and `line-editing-en` (which edits native English drafts). It is strictly model-agnostic and tool-agnostic: it never names, ranks, or recommends specific AI models or vendor tools, and works inside whatever tool or workflow the marketer already uses. This skill never changes factual meaning, never invents evidence or writer stance, never alters certainty calibration, and never replaces fact-checking (use `fact-checking-ja`) or whole-document structural rewriting (use `structural-editing`). It pairs directly with `ja-en-anti-slop` (run `ja-en-anti-slop` first to strip obvious AI writing tells, then run `line-editing-ja` to lock paragraph logic, cognitive rhythm, natural Japanese clarity, register, and brand voice contract compliance).

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- LE1. Does Field 1 lock the surface, use-case mode, brand voice contract (or mark it not supplied), pronoun/register rule, formatting rules, and `ja-en-anti-slop` status?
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
- T2: Verify A/B lift against a plain baseline draft on real the library copy, confirming the edited copy beats baseline on the 30-point rubric without adding unverified claims.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Supersedes v1.0.1 with the modular Japanese Prose Quality Pack (v1.1.0, 2026-12-28).

## References and Adaptation Notes
- `japanese-tech-writing` (k16shikano, Unlicense): adapted paragraph-level argument structure, counterfactual negation rules, concession attribution, and bans on LLM empty phrases and translation-style personification.
- `cognitive-rhythm-writing` (k16shikano, Unlicense): adapted cognitive-mode switching (`観察 -> 逡巡 -> 断定 -> 再観察`), sentence beat variation, and paragraph density wave checks.
- `yomiyasu` (nanaism, MIT): adapted text-level line-editing principles only (strict meaning preservation, subject-object clarity, cutting self-labeling and negative contrasts, concretizing metaphor verbs, use-case modes). Zero bundled Unicode License V3 data files were copied or referenced.
- `natural-japanese` (coji, MIT): adapted certainty-calibration preservation rules and the auxiliary naturalness diagnostic framework, paired with the library's human-style 30-point reader bar.

## Upstream and Downstream Wiring (v1.2.0, 2026-12-29)
Brand-agnostic: this skill is reusable by any company or brand and never hard-codes a brand's pronoun, audience, or closing line.
- **Upstream Tone & Manner input:** the **Brand Voice & House Style** specification. Register, pronoun, and banned-word edits follow it; this skill does not invent a house style.
- **Downstream handoff for Japanese Note articles:** when the draft is a Japanese Note article, the edited text is handed to `note-long-form-article-ja` for its Section A to J QC Gate and Ship verdict, and then to `japanese-note-channel` Mode 2 for packaging. This skill does not claim the Ship verdict of `note-long-form-article-ja`.
- The seven-field output at F3 stays this skill's output. The Note cleanup pass below is recorded as part of Field 2 (diagnosis), Field 3 (edited text), Field 4 (change log), and Field 7 (handoff) when the draft is a Japanese Note article.

## Note Line-Break Rhythm & Zero-Disclaimer/Meta-Artifact Cleanup Pass (v1.2.0, 2026-12-29)
Run this pass on every Japanese Note article draft, after the eight-point diagnosis and before Field 7. Every change is logged in Field 4 and must preserve factual meaning and certainty strength. Universal Note editorial standards, Sections A and B:

### Zero-disclaimer and meta-artifact cleanup (Section A)
- Remove every hit of the banned strings: "[DRAFT", "DRAFT ONLY", "下書き", "※", "架空", "検証用", "社内検証", "模擬", "ペルソナ", "シミュレーション", "モック", "サンプルとして", "実際の事例ではありません", "未検証の仮説", "あくまで一例", "本記事は", "この記事では説明しません", including footnotes and captions pasted into the body. A claim that only survives with such a disclaimer is flagged in Field 4 as deferred to the writer to delete or replace with shown evidence; it is not re-hedged.
- Before removing a listed string, check what it is doing in the sentence. Keep it, and log it, when it is the subject of the article, part of a name or a quotation, or carries a statement that the law or an industry code requires for this offer; count such kept cases separately from the zero target. Look up what must be shown before treating a note as removable.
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
