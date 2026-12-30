
> **Run-on rule:** the stops, holds and approval waits in this file do not stop a run. See "Run from whatever you are given" in [SKILL.md](../SKILL.md).

## F1 Header block
Skill slug: note-long-form-article-ja | Skill: note long-form articles, Japanese | Author credit: shared skill library, in the exact credit line at F3 | Skill version: v0.7.7 (2026-12-29; extended G6 so illustrative samples are the finished deliverable and use generic names instead of unsupplied real names; v0.7.6, 2026-12-29; added G6 so starters define sorting, bad examples, concrete checks, distinct samples, final steps, and bounded answers; v0.7.5, 2026-12-29; replaced brand-specific names with generic wording; v0.7.4, 2026-12-29; adds the delete and rebuild rule as a hard rule on QA or feedback failure; v0.7.3, 2026-12-29; requires a PASS from the Layer 0 insight-first content gate, fed by the Layer 0 Friction Seed Stage Zero skill, before outlining; v0.7.2, 2026-12-29; the Objective-Driven Visual Decision Plan records each included visual's asset type and aspect ratio under the Aspect Ratio Follows Objective rule, and the visual architecture gate fails on a mismatch; v0.7.1, 2026-12-29; wired the Layer 0 visual copy conciseness skill (visual-copy-conciseness) v1.0.0 as a mandatory pre-render copy step for included visuals; v0.7.0, 2026-12-29; added the Rich-Media 7-Point Asset Check, Note editor constraints, Editorial Checks EC1 to EC5, the Optional Book Recommendation Card Module, and the explicit agentic checks, with QC items QN14 to QN18; 2026-12-29;2026-12-29; added Strategy- and Framework-Driven Visual Architecture with the mandatory Objective-Driven Visual Decision Plan, Visual Objective, alt text, and Markdown twin per included visual, the generic Brand Palette / Visual Style input, a broadened media menu, the 3-Part Dual-Audience Quality Bar, and QC items QN10 to QN13, with no numeric media quota; 2026-12-29; added mandatory verbatim starter cold-run proof with HOLD: Cold Run Required, starter structural integrity, single 3-line starter preview, and starter-linked closing CTA, with QC items QN7 to QN9; 2026-12-29; wired the generic Brand Voice & House Style input and the universal Note editorial standards, Sections A to J; 2026-12-28; wired mandatory pre-publish reader simulation gate output-quality-reader-simulator-ja v1.0.0 before publishing-qa; wired editorial-narrative-arc-ja v1.0.0 selectable prose story modes Arc A 4-beat Framework and Arc B 5-beat Case Study while preserving Non-narrative governing order, supplied Mode 1 headings, single-case causal ceiling, and prose-first boundary with business-manga-explainer-ja) | Master: note-long-form-article-ja Master v1.0 (2026-12-20) + v0.2.0 voice-contract alignment (2026-12-28).
Scope statement: this skill produces only the seven-field long-form article craft output at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as writing and checking steps. Boundary: `japanese-note-channel` Mode 1 (Pre-Draft Channel Spec) supplies the locked article form, evidence grounding, final title, opening 120-character lock, and headings outline BEFORE this skill drafts the body; this skill takes those Mode 1 inputs unchanged and never silently re-decides them, while verifying the reconciled two-tier Japanese title-length gate (SEO search title primary query front-loaded within 28 to 32 full-width characters; Note display headline <=45 Japanese characters). After drafting, this skill hands the finished body to `japanese-note-channel` Mode 2 (Post-Draft Packaging & Publish Checklist: eyecatch/figures, magazine/hashtag plan, verification record) and into the locked downstream C6 editorial sequence: `geo-writing-for-ai-answers` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `output-quality-reader-simulator-ja` -> `publishing-qa`. Voice and formatting guardrails (register, pronoun, bolding, list limits, punctuation, and CTA permission or ban) defer strictly to the active brand voice contract built with `voice-system-builder`. This skill owns the governing order, section building, phone-width rhythm and re-entry, one running example, evidence lanes inside the body, figure callouts and plain-line tables in the body, the contract-compliant written ending, and the explicit Field 6 value-test gate on every article.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CL1. Does Field 1 lock track-appropriate evidence grounding (completed run + certainty label for framework-backed pieces; verified source facts + claim ceiling for non-framework corporate owned-media pieces), the active brand voice contract (or mark it not supplied), the Mode 1 supplied specification inputs unchanged including the final title with its two-tier check (28 to 32 full-width SEO front-load and <=45 Note display headline), the reader and misconception as supplied, the governing order with its reason, the one running example, and the length target and center of gravity?
- CL2. Is Field 2 the complete article body, opening with the supplied title unchanged, paying the title in the first screen, obeying the brand voice contract on bold/register/CTA, with zero em dashes (U+2014) and zero horizontal bars (U+2015), one running example only, terms explained at first use, numbers with referents in the same line, figure callouts at the paragraph they serve, and tables as plain text lines with no pipe rows anywhere?
- CL3. Does Field 3 record the phone-width check, the split list longest first with reasons, each long section's re-entry point and closing summary or checklist quoted, the brand-voice-contract-compliant bold and list ration counts, and the per-section AI-slop cluster check aligned with stop-ai-slop-jp?
- CL4. Does Field 4 state the lane, the selection path, and, for any pair, the comparison record beside the pair, with body wording cut back to its lane and the counter-scene result recorded where a scene opens the article?
- CL5. Does Field 5 check the ending line by line against the active brand voice contract: answer restated in new words, at most one next step from the body's own method, CTA banned when forbidden by contract (or at most one quiet CTA when permitted), the reader state served, and the portable packet or forwardable object where needed?
- CL6. Does Field 6 carry the explicit value-test gate for this article, naming what the body adds over a plain summary item by item with each item pointed to in Field 2, naming honestly what a plain summary would give as well, and stating a PASS or HOLD verdict with the rebuild point named on a HOLD?
- CL7. Does the body keep every claim at or below the run's certainty, label every lesson-created scene or example as created in the body at the place it appears, and contain no invented fact, number, reader phrase, or result?
- CL8. When Arc A (4-beat Framework) or Arc B (5-beat Case Study) is selected via `editorial-narrative-arc-ja` v1.0.0, does Field 2 follow the locked beat order in prose without mixing arcs, preserve supplied Mode 1 headings, enforce the single-case causal ceiling (`case-study-writing`) on Arc B, label every created scene 架空の例, and keep manga panel/bubble instructions out of the prose?
- CL9. Does Field 7 hand the body to `japanese-note-channel` Mode 2 (Post-Draft Packaging & Publish Checklist), cross-link the locked C6 sequence (`geo-writing-for-ai-answers` -> `stop-ai-slop-jp` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa`) without claiming their verdicts, name every gap with its owner and next check, and place the exact credit line last?
Standing note: run at the end of every output, recorded with the build, NEVER shown in an output.

## F5 Exclusions
Silently rewriting a supplied title or specification field owned by japanese-note-channel; using bold formatting or adding a CTA when the active brand voice contract forbids them; setting hashtags; running any waterfall production gate or claiming verdicts from stop-ai-slop-jp, line-editing-ja, or fact-checking-ja as this skill's own pass; running or revising a framework; producing a figure, an image, an eyecatch, or manga panels/speech-bubble layouts (optional visual companions belong exclusively to `business-manga-explainer-ja`); mixing Arc A and Arc B beats or claiming universal causation from a single case study; the X, Substack, Medium, or Threads form of the same claim; raw pipe-delimited table rows or a Markdown table in a body; em dashes (U+2014) or horizontal bars (U+2015); a second running example as a competing thread; more than one next step or more than one call to action in a body; a lesson-created scene or example presented as a real case; a causal claim from a single uncontrolled case; invented facts, numbers, reader phrases, scenes, or results; any rule resting on unheld texts (note official help and creator guide, 田中泰延『読みたいことを、書けばいい。』); publishing, posting, reserving, or scheduling; any personal name in a credit or byline (use only the generic skill credit line).

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections, no specification fields, no gate verdicts from other skills. A hold in Field 1 is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any claim stated above the run's certainty label, D19 on every fact, number, and reader phrase in the body (must trace to the case sheet or the supplied run).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ② seven fields in order, credit line exact and last in the Field output. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged plus a voice-contract compliance test (confirming bold=0 and CTA=0 when forbidden by contract, and ~45-character title check logged); never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Must-Follow Task-First Structure, Verifiability, Zero-Pipe-Table, and Book Commentary Rules (v0.3.2, 2026-12-28)
1. **Task-First Title and Opening Structure:**
   - **Task-first title pairing:** Verify the Mode 1 title pairs a concrete corporate-marketer task keyword with a tangible deliverable asset (checklist, filled example, decision matrix, or worksheet) for search and reader-fit clarity.
   - **First-3-lines conclusion above TOC:** Place the core takeaway and explicit reader fit in the first 3 lines directly above Note's native Table of Contents anchor so busy corporate marketers immediately confirm why to read on.
2. **Verifiability, Copyable Appendix, and Zero-Pipe-Table Rule:**
   - **Explicit Fact vs. Reconstruction disclosure:** Clearly separate public primary facts from reconstruction based on the brand's framework in every case study or teardown; never blur reconstructed analysis into reported company fact.
   - **Primary-source citation box:** Attach a dated primary-source citation block on every case or research piece; tag any unverified figure `未確認` in the working record and never print unverified durations or percentages as fact.
   - **Plain-text copyable appendix under every visual:** Directly beneath every visual diagram or sheet callout, include a clean plain-text copyable appendix block so readers can paste the structure directly into any AI tool or internal memo (strictly model-agnostic and tool-agnostic).
   - **Zero Markdown pipe tables (Hard Ban):** Render all 3-to-4 option decision matrices and all filled framework reconstructions (including full `Brand Holotype Model` sheets) strictly as code-rendered PNG visual cards (run-specific theme) or structured H3 + bullet-list blocks. NEVER output Markdown pipe tables anywhere in a Note article.
   - **Cross-surface companion worksheet handoff:** When paired with an X 1-screen diagram, Note carries the full copy-paste worksheet and primary bibliography (discovered via bio/hub/searchable title, honoring the 9-13 zero-bare-link rule on X).
3. **Book Commentary Standard (Kind 8):**
   - Plain chapter summaries are strictly banned.
   - Every book commentary article MUST include: (a) full bibliographic citation (author, title, publisher, year), (b) an explicit selector viewpoint stating why this book matters now, and (c) concrete corporate Japanese marketing application with bounded scope.

## Brand Voice & House Style Input (v0.4.0, 2026-12-29)
Brand-agnostic: this skill is reusable by any company or brand. It never hard-codes any brand's pronoun, audience, or closing line.
- **Mandatory upstream inputs:** (1) the completed `japanese-note-channel` Mode 1 specification, and (2) the **Brand Voice & House Style** specification, a generic brand-supplied Tone & Manner input that may state the pronoun and politeness rules, the audience definition, the brand's own closing line if any, banned words, bold and call-to-action permissions, and series-level constraints. Field 1 records both unchanged.
- Where the Brand Voice & House Style specification is stricter than a universal rule below (for example bold banned entirely), the stricter rule wins. Where it is looser, the universal rule wins. Every conflict is recorded in Field 1.
- If the Brand Voice & House Style specification or the Mode 1 specification is missing, undated, or stale, stop and return **`HOLD: Research Required`** naming the missing input before writing Field 2.

## Universal Note Editorial Standards, Sections A to J (v0.4.0, 2026-12-29)
These rules govern the reader-facing Note body in Field 2. They are universal and brand-agnostic. Each rule names its check method: grep, count, source collation, or visual read at phone width. **A single FAIL in Section A, B, F, or G blocks Ship: record `STOP: FAIL` with the rule ID and do not hand the body on as shippable.** Where an older line in this skill puts a caption, alt text, figure callout, created-scene label, example label, disclosure sentence, or verification narration into the body, this section overrides that line: those records stay in the internal working record or in `japanese-note-channel` Mode 2 packaging, outside the publish copy.

### Precedence over older body-label lines
- Field 2 figure callouts that name a caption and alt text as body text: superseded. Captions and alt text go only into Note's own fields (A2).
- Field 2, CL7, and CL8 instructions to label a lesson-created scene or example as created, or with an example label, in the body: superseded. A worked example is presented as a reader exercise with its inputs shown (A5), and its lane is recorded in Field 4 only.
- The Fact versus Reconstruction disclosure and any dated citation block: the separation is kept, but provenance and disclosure sentences are not printed as body disclaimers (A3). Citations that the reader needs are written as plain source names inside the sentence that uses the fact, with no hedge or provenance note.
- A plain-text copyable appendix under a visual must not become a second code block and must not carry caption or alt text; exactly one starter code block is allowed (G1).

### A. No disclaimers, meta-notes, or production talk as content
- A1 Banned strings in the reader-facing body, zero hits by grep: "[DRAFT", "DRAFT ONLY", "下書き", "※", "架空", "検証用", "社内検証", "模擬", "ペルソナ", "シミュレーション", "モック", "サンプルとして", "実際の事例ではありません", "未検証の仮説", "あくまで一例", "本記事は", "この記事では説明しません". PASS: 0 hits. FAIL: 1 or more hits at any position, including footnotes and captions pasted into the body. Draft labels are banned.
- A2 No production artifacts in the body, zero hits by grep: file names (".md", ".png"), "SHA-256", hashes, file paths, figure markers, caption labels, alt-text labels, paired-text labels, skill slugs and IDs, stage labels, version strings, quality-check labels, packet labels, and brief labels. PASS: 0 hits. Captions go in the Note caption field only, alt text goes in the Note alt field only, and figure placement is a layout instruction kept outside the publish copy. FAIL: any of the above appearing as a body line.
- A3 A disclaimer never cures a weak claim. If a claim needs a hedge sentence to be safe, the claim is deleted, not hedged. PASS: every factual claim stands on its own with no apology, hedge, or provenance sentence attached. FAIL: a claim kept together with a sentence explaining that it is fictional, simulated, unverified, or illustrative.
- A4 Evidence is shown, not narrated. The body never says a procedure was verified, passed, or tested as a substitute for showing the output. PASS: each evidence section quotes the actual output text, and the internal quality record outside the article holds the provenance. FAIL: verification narration, score storytelling, or process explanation occupying body paragraphs.
- A5 Worked examples are reader exercises, not fake evidence. A scenario the reader fills in may be a section's worked example with its inputs shown. It may not carry invented results: no made-up counts, currency amounts, percentages, response rates, or interview answers in result form. PASS: example sections show inputs and the output format only. FAIL: invented granular numbers in result form, however labelled.
- A6 The one permitted instruction line: anonymisation guidance lives inside the starter block itself as its first line (for example, replace company names and figures with placeholders before pasting). PASS: at most 1 line, inside the block. FAIL: a standalone caution note, footnote, or parenthesis elsewhere in the body.

- A7 Hedge and knowledge disclaimers (v0.8.2): objective: public Japanese drafts speak directly to the reader without narrating the limits of the article's own knowledge. Before Ship, run `python3 scripts/check_hedge_disclaimers.py <public-draft.md>` from this skill's folder on the public body. The check fails with `HEDGE_DISCLAIMER_FOUND` for 「見つかっていません」, 「現時点では」, 「時点では」, 「分かりません」, 「わかりません」, 「確認できていません」 and 「かどうかは不明」. For 「分かりません」 and 「わかりません」, text inside 「」, 『』, “” or double quotation marks, and Markdown blockquotes, is treated as dialogue or a cited source; every other occurrence counts as the author's own hedge. PASS: exit 0. FAIL: remove or replace the line and record the change (A3, A4). Allowed disclosure lines (v0.8.3) must match the whole line after trimming surrounding whitespace, with no text before or after them: 「広告」, 「【広告】」, 「[広告]」, 「（広告）」, 「(広告)」, 「この記事にはアフィリエイト広告が含まれています。」, 「広告開示：この記事にはアフィリエイト広告が含まれています。」, 「出版社から献本を受けました。」, 「献本開示：出版社から献本を受けました。」, or the full-line template 「<store or program>のアソシエイトとして、<writer>は適格販売により収入を得ています。」 (the final 「。」 is optional). Each of those two name slots holds 1 to 20 letters or digits: Latin letters, digits, katakana, kanji, &, and, after the first character, . or -. Slots contain no spaces, punctuation that separates sentences, or hiragana, and the line is not exempt if it contains a banned hedge phrase.

### B. Line breaks and paragraph rhythm on Note
- B1 One paragraph is one block. A paragraph is a single unbroken block of text; a new block starts only at a paragraph break. FAIL: a paragraph split into one sentence per line outside lists, the starter block, and quoted outputs.
- B2 Paragraph size: 2 to 5 sentences and at most 200 Japanese characters per paragraph. FAIL: any paragraph over 200 characters, or 3 or more consecutive single-sentence paragraphs. Single-sentence paragraphs are at most 20 percent of all paragraphs, reserved for a conclusion line or a turn in the argument.
- B3 Blank lines: exactly one empty line between blocks, everywhere. FAIL: any run of 2 or more empty lines, or a heading, list, or quote pasted directly against body text with no empty line.
- B4 Headings breathe: an H2 appears every 600 to 1,000 characters of body text; H3 only under an H2, at most 3 per H2. FAIL: more than 1,200 characters with no heading, or an H3 before the first H2.
- B5 Lists are short and parallel: at most 5 items per list, each item at most 60 characters, all items in the same grammatical form. FAIL: a list of 6 or more items, an item that is a full paragraph, or mixed forms in one list.
- B6 No pipe tables. Zero hits for the pipe character used as table markup. PASS: comparisons are written as paired lists (Before list, After list) or short paragraphs. FAIL: any Markdown table row.
- B7 Quotes are for quoted outputs only: at most 2 blockquote blocks per article, each at most 300 characters. FAIL: blockquotes used for emphasis, summaries, or the writer's own claims.

### C. Opening
- C1 The first 300 characters contain, in this order: the reader's concrete problem in a work scene, and what the reader will be able to do by the end. Brand self-introduction, definitions, and framework names do not appear in the first 300 characters. FAIL: opening with the product, a definition, a framework name, or a general statement about AI.
- C2 The starter is previewed in the opening section: at most 3 short lines naming what to paste, what comes back first, and what the final output is. The preview matches the starter block in substance (collation check). FAIL: no preview, or a preview promising a return the starter does not produce. Single-preview rule (v0.5.0): the 3-line starter preview (what to paste, what comes back first, final output) appears exactly once per article. If the starter block begins within the first 40 percent of the article, the preview is the 3 lines immediately before the block (G4), and the opening preview (C2) is omitted or replaced by one jump sentence that does not repeat the 3 lines. If the starter block begins after the first 40 percent, the opening preview (C2) is the one preview, and the lines immediately before the block point back to it without repeating the 3 lines. Check: count preview triplets; more than 1 FAILS, and 0 FAILS for an article with a starter block.
- C3 No textbook connectors and no lecture openers, zero hits by grep: "なぜなら", "したがって", "言い換えれば", "いかがでしたでしょうか", "ではないでしょうか" as a paragraph opener more than once, "皆さん", "今回は". PASS: 0 hits for the first five; at most 1 rhetorical question in the opening section.

### D. Headings, bolding, emphasis
- D1 Every H2 states a reader problem, a cause, or a consequence in plain words a first-time reader understands. Internal terms may not headline a heading unless the same heading glosses them in plain Japanese. FAIL: an insider-only heading, or a slogan heading with no information.
- D2 Bolding: at most 5 bold spans per article, each at most 30 characters, never a whole sentence, never inside a heading, never inside the starter block except its field labels. FAIL: bold count over 5, bold as decoration, or bold standing in for a heading. If the Brand Voice & House Style specification bans bold, the count is 0.
- D3 Zero hits in the body for: em dash (U+2014), horizontal bar (U+2015), decorative dashes, exclamation marks, emoji, and hashtags. Quoted material is paraphrased to comply rather than quoted with violations. PASS: all counts 0.
- D4 First-use gloss: the first use of an internal term or framework name carries a plain-Japanese gloss in the same sentence. Framework names are written in full (for example Brand Holotype Model, never shortened) and credited to their author or organisation at first mention. FAIL: an unglossed internal term, a shortened framework name, or a brand presenting another author's framework as its own.

### E. Voice
- E1 The pronoun and sentence endings follow the Brand Voice & House Style specification and stay unified to the last sentence. When the specification is silent, the default is 私たち with です・ます endings. Zero hits for 僕, 当社, 我々 unless the specification explicitly requires one of them, and no mixed plain-form endings in body paragraphs. Check: sample the last 20 body sentences. FAIL: any mix.
- E2 The reader is the audience named in the Brand Voice & House Style specification; when silent, a marketing practitioner at a Japanese operating company. Zero hits for beginner, small-shop, or for-everyone framing: 初心者, 小さな店, 個人商店, みんなのため, 誰でも簡単に, 無料で. PASS: 0 hits.

### F. Evidence and numbers
- F1 Numeral whitelist: every numeral with a unit, score, percentage, or duration in the body appears in the article's internal source index, kept outside the article, one entry per number naming its source record. FAIL: any body numeral not in the index. This is a collation check.
- F2 One record per article: all scores and before/after figures come from a single verification record. Scores from different records, targets, or procedures are not spliced into one progression. FAIL: a progression whose points come from different records, or a pass line that does not match the gate in the cited record.
- F3 Before and After quotes are verbatim from the same case, under the same conditions, collated character by character against the source log before Ship. FAIL: a paraphrased quote presented as output, a Before assembled as a typical example beside a real After, or any wording drift.
- F4 No time or speed claims without a measurement in the source index: zero hits for patterns such as "5分で", "3分で", "30秒で" used as a promise about the reader's work. PASS: durations appear only as measured facts inside quoted outputs. FAIL: a duration used as a selling point.
- F5 Percentages compare like with like: the same item set, the same denominator, before and after. FAIL: a changed denominator, or a shortening percentage presented as a quality result.
- F6 No outcome promises: zero hits for result-guarantee phrasing in the writer's voice (伸びます, 改善します, 取り戻せます as assertions about the reader's business). Hopes are written as the reader's aim. FAIL: 1 or more unqualified outcome assertions.
- F7 Verbatim output proof (v0.5.0): an article that teaches a prompt, starter, or workflow MUST include at least one verbatim excerpt of that starter's own cold-run output, shown as a blockquote and collated under F3. Narrated, hypothetical (もし...場合), or internal QA-record descriptions do not satisfy this rule. The cold run must be real; never fill the gap with invented output (A5). If the cold-run record of this article's own starter is missing, return `HOLD: Cold Run Required` and do not draft. FAIL: a prompt-teaching article with zero verbatim cold-run excerpts, or an excerpt that is narrated, hypothetical, or not collated.

### G. The starter (the copy-paste block)
- G1 Exactly one starter block per article, in a single code block, at most 15 lines, with at most 2 fill-in placeholders.
- G2 The starter appears in full no later than the 40 percent point of the article, or the opening preview (C2) plus a jump line in the opening section points to it. FAIL: the only usable asset sits after the 70 percent point.
- G3 The starter is self-contained: pasted alone into the reader's usual AI tool, it runs without any other part of the article. It contains the input the reader writes (3 to 5 lines, placeholders for confidential values), a stop condition (what must come back first when facts are missing), and the named final output. Starter structural integrity (v0.5.0), each checked inside the block:
  - Count parity: if the block declares a number of outputs or steps (次の3点, 3ステップ), the number of listed items that follow equals that number. FAIL: a declared count that differs from the listed items.
  - Zero undefined references: every named procedure, step list, or framework invoked inside the block is defined inside the block. A reference defined only elsewhere in the article FAILS.
  - Missing-data fallback hint: every reader-filled placeholder carries, inside the block, what to write when the data is not at hand (for example 未確認可, 不明, 不明でよい, 未確認は「未確認」と記入), or the block states one such rule covering all placeholders. FAIL: a placeholder with no fallback hint and no block-level fallback rule.
  - Parity with the tested run: the starter shown to readers is the starter that produced the quoted cold-run output (F7), or differences are listed in the quality record. FAIL: a shown starter that differs from the cold-run starter with no listed differences.
- G4 The 3 lines immediately before the block state what to paste, what comes back first, and what the final output is, matching what the block actually produces (collation against a cold run log kept in the quality record). FAIL: a described return that a cold run does not produce first. Single-preview rule (v0.5.0): these 3 lines are the one preview when the starter block begins within the first 40 percent of the article; otherwise they point back to the opening preview without repeating the 3 lines (C2). The 3-line preview appears exactly once per article.
- G5 A sample return may be shown only as a verbatim cold-run output collated under F3. Invented sample returns FAIL, with or without a label. For an article that teaches a prompt, starter, or workflow, F7 makes at least one such verbatim excerpt mandatory.

- G6 The starter defines the decisions and the shape of the answer so a reader gets usable output from any AI tool (v0.7.6). Objective: a reader can get a concrete, trustworthy result on the first try without rewriting the prompt. The starter writer applies only the points the reader's task needs:
  - Sorting: when the starter asks to sort items into fixed-rule checks and human judgment, it says inside the block that written rules (forbidden words, required fields, missing numbers, sources, duplicates, format) are fixed-rule checks, and that judgment covers matters such as tone and persuasiveness. A correction counts as repeated only when the input says it happened before.
  - Showing a mistake: when the starter asks for a bad example, it asks for a short sample sentence or excerpt that contains the mistake itself, rather than an explanation of why the mistake is harmful.
  - Concrete checks and next steps: when the starter asks how to check work, it asks for what to compare with what and what to do when they differ. When it asks for an order of starting, it asks to continue through the condition for moving to regular or scheduled use and who approves that move.
  - Distinct samples and a final real test: when the starter asks for several sample outputs, it asks each sample to differ in a named way, so the reader can see what to look for. When the final decision should rest on the reader's own work, the starter asks for that final test as a separate numbered step. Each sample is the finished deliverable of the reader's task itself, not a plan or a request to create it.
  - Names in illustrative samples (v0.7.7): when the starter asks for illustrative examples and the reader's input gives no company or person name, the starter tells the AI to use generic labels such as A社 or 担当者A, and not to introduce real companies, people, or brands. The reader can then trust and share the result without appearing to endorse or criticize a real organization. A warning not to paste confidential information does not replace this instruction. FAIL: a cold-run sample introduces a real name that the input did not supply.
  - Bounded answers: the starter states the order and scope of the answer and asks for a short, to-the-point response without repeating the input, so the reader can use it immediately. If one prompt would need several long outputs, keep each output short or limit the request to a first short trial, and say how the reader can run separate trials.
  - FAIL on a cold run whose output shows that one of these needed definitions was missing from the starter: fix the starter guidance or the starter itself, then regenerate and run a new cold test. Record a timed-out run as a timeout, never as a result.

### H. Closing
- H1 The closing section adds no new claim, number, case, or framework. It restates the one action the reader takes first, and why it matters, in at most 5 sentences. Closing returns to the starter (v0.5.0): for any article with a starter block, the closing section's one first action is copying and running that starter block, named by its position (for example 前半の開始ブロック, 上の手順ブロック). A closing whose first action is writing by hand, reflecting, or a general principle, without pointing to the starter, FAILS.
- H2 If the Brand Voice & House Style specification supplies the brand's closing line, that line appears exactly once, character for character, as the final line. If no closing line is supplied, the closing ends on its last restatement sentence and no closing line is invented. Any retired closing line, any variant of a supplied closing line, and any free or for-everyone introduction FAIL on sight.
- H3 No engagement asks in the body or closing: no requests for likes, follows, comments, or clicks. The locked closing line, when supplied, remains the final line of the body; internal cross-links or footers are packaging handled in Mode 2 and never follow it inside the body.

### I. Cross-article rules (checked across a series or week set)
- I1 Verbatim overlap: no sentence of 30 or more characters appears in two articles of the set, except a supplied closing line and shared core lines of a starter that two articles intentionally share by design and name as shared in the quality record. Check: sentence-level diff. FAIL: a reused evidence quote, conclusion paragraph, or case narrative.
- I2 One main case per article, and cases do not repeat across the set. The same verification case is the main case of only one article; others may reference its conclusion in at most 1 sentence.
- I3 A master story article may preview later articles' topics in at most 150 characters each, with no figures, no full procedure, and no evidence sections for those topics. A master story that fully treats a later slot's topic FAILS both articles.
- I4 Series articles that are not about the brand's own procedure must still end with the same starter discipline (Section G) applied to their own topic, and may not rely on a closing line alone as their connection to the set. The H1 closing rule applies here too: the closing first action is copying and running that article's own starter block.

### J. Length and Ship gate
- J1 Body length inside the brief's range; default 3,500 to 5,500 Japanese characters excluding the starter block and headings. An article over the range FAILS regardless of quality scores. A shorter depth floor set elsewhere in this skill applies only when the brief explicitly selects that range.
- J2 Reader-simulation scores and internal review scores are not Ship evidence. Ship requires Sections A to I all PASS, the numeral collation (F1) signed, and the verbatim collation (F3) signed, each naming its method.
- J3 Any FAIL found after a PASS verdict reopens the article and is recorded against the skill rule that should have caught it, so the rule set, not only the article, is fixed.
- J4 Hard rule (v0.7.4): whenever the article or any of its visuals fails a QA gate or receives substantive feedback, apply the Layer 0 delete and rebuild rule (delete-and-rebuild-rule) v1.0.1 instead of editing the failed output in place. This skill is maintained separately from this library's main branch and is named in prose here; its rules are not restated here.
- Ship verdict line recorded in Field 7: `SHIP: PASS` only when J2 is met; otherwise `STOP: FAIL` with every failed rule ID.

### QC Gate additions (recorded with the build, never shown in output)
- QN1. [All pillars (input gate)] Brand Voice & House Style specification and Mode 1 specification supplied, dated, and recorded in Field 1, or `HOLD: Research Required` returned.
- QN2. [Pillar 1 (Section B rhythm and empty blocks), Pillar 4 (Section A disclaimers and production talk)] Sections A and B: grep counts for A1 and A2 are 0, no inline caption or alt text, paragraph, blank-line, heading, list, table, and quote counts within B1 to B7. Run A7 with no `HEDGE_DISCLAIMER_FOUND`.
- QN3. [Pillar 1] Section C: first 300 characters carry problem, payoff, and starter preview in order. When the single-preview rule places the one preview immediately before the starter block (C2, G4), the opening carries problem and payoff, plus at most one jump sentence that does not repeat the 3 lines.
- QN4. [Pillar 1] Section D and E: bold count at most 5, dash, exclamation, emoji, and hashtag counts 0, voice unified.
- QN5. [Pillar 4 (Section F evidence), Pillar 3 (Section G starter)] Sections F and G: numeral index and verbatim collation signed, exactly one starter of at most 15 lines and at most 2 placeholders by the 40 percent mark.
- QN6. [Pillar 1] Sections H, I, and J: closing at most 5 sentences with no new ideas and the supplied closing line only if provided, series checks run when a set exists, length within range, and the Ship verdict line recorded.
- QN7. [Pillar 2 (real output proof), Pillar 3 (executable starter)] Verbatim proof (F7): for an article that teaches a prompt, starter, or workflow, at least one verbatim excerpt of that starter's own cold-run output is present as a blockquote and collated under F3 against the cold-run record; a missing cold-run record returns `HOLD: Cold Run Required`.
- QN8. [Pillar 3] Starter integrity (G3): count parity between any declared number of outputs or steps and the listed items, zero undefined external references inside the starter block, a missing-data fallback hint (未確認可, 不明) on each placeholder or one block-level fallback rule, and parity between the shown starter and the cold-run starter.
- QN9. [Pillar 1] Single preview and starter-linked closing (C2, G4, H1): exactly one 3-line preview triplet per article with a starter block, and the closing first action is copying and running the starter block, named by its position.
- Any FAIL in QN7 to QN9 records `STOP: FAIL` with the rule ID.
- QN10. [Pillar 2] Visual Decision Plan: the Objective-Driven Visual Decision Plan is present, derived top-down from Strategy, Framework, Deliverable Objective, and Target CTA, and records a yes or no decision with its reason for every key framework concept and CTA friction point, including "no visual" decisions. A missing plan records `STOP: FAIL` with QN10.
- QN11. [Pillar 2] Included assets: every planned asset is rendered or embedded (or, at draft handoff, specified with its render or embed state recorded), and carries its Visual Objective, placement anchor, Markdown twin or text summary, and alt text for every visual. A slide output carries a passed slide quality review record; a reference image carries its source URL, rights check, and attribution, and unverified provenance returns `HOLD: Research Required`. A planned asset that is unrendered or not embedded at release, or lacks any of these, records `STOP: FAIL` with QN11.
- QN12. [Pillar 2] No decorative or quota-filling media: every included asset records its media type and why it beats the alternatives, and advances the Deliverable Objective or the Target CTA. QN10 to QN13 never fail on a raw numeric count of media assets; a plan that justifiably decides zero media passes.
- QN13. [Pillar 3] 3-Part Dual-Audience Quality Bar: record PASS, FIX, or the judgment grade for each part. Aesthetically pleasing: rhythm within B2 to B4, placement anchor on every asset, Brand Palette / Visual Style followed (checkable); overall hierarchy (judgment). Intellectually pleasing: every asset traces to a plan candidate and to Strategy, Framework, Deliverable Objective, or Target CTA, numerals indexed (F1), reference image provenance recorded (checkable); argument rigor (judgment). Agentically functional: Markdown twin present per asset and embed, and for a prompt-teaching article the starter states inputs, stop condition, and named final output and is executable as shown (checkable); twin clarity for agents (judgment). A failed checkable item records `STOP: FAIL` with QN13.
- QN14. [Pillar 2] 7-Point Asset Check: every included asset, including the header, records why needed, primary source, video timestamp (or "not video"), rights and attribution, placement checked in the final version, 390px readability, and PC readability. A missing or failed point records `STOP: FAIL` with QN14.
- QN15. [Pillar 6] Note editor constraints: no Markdown table in the editor, a blank line under the cover image, no body text in caption fields, and the phone-width and PC preview read recorded.
- QN16. [Pillar 1 (EC1 to EC3), Pillar 4 (EC4), Pillar 6 (EC5)] Editorial Checks EC1 to EC4: lead with the problem, headings-alone outline test, big-idea 3-sentence gate, and primary live links plus framework author credit, each recorded PASS or FAIL. EC5: the 24h and 72h post-publish check plan is in the Field 7 handoff.
- QN17. [Pillar 3] Agentic checks: PNG plus SHA-256-bound Markdown twin per visual, fresh-AI image-alone readability check per diagram or sheet, and executable starter prompt where the article teaches one.
- QN18. [Pillar 5] Optional Book Recommendation Card Module: if a card is present, it sits after the body, exercises, and sources, follows the module order, uses the full URL format with no short link, breaks none of the hard bans, and passes the post-save href check and the 375px and desktop render checks. If no card is present, record "no card" and pass; never fail because a card is absent.

## Mandatory Content Entry Pair Before Outlining (v0.7.3, 2026-12-29)
Before the headings outline is built or accepted, and before Field 1 is locked, run the two-step Layer 0 content entry pair in order: first the Friction Seed Stage Zero skill (friction-seed-stage-zero) v1.0.0, then the insight-first content gate (insight-first-content-gate) v1.0.0, which consumes its Friction Seed Record. Both are maintained separately from this library's main branch and are named in prose here. Outlining starts only when the insight-first content gate returns PASS. On HOLD, or when the Friction Seed Record is missing, return to that pair and do not outline. The rules of both skills are not restated here.

## Objective-Based Principles: Six Pillars (v0.7.0, restructured 2026-12-29)
The standard for a long-form Note article is organized as Objective-Based Principles that flow top-down from Strategy, to Framework, to Deliverable Objective, to Target CTA. Every principle states three things: (1) **Reader/Agent Objective**, the concrete outcome for the human reader or the AI agent; (2) **Why it exists**, what breaks without it; (3) **Derived Execution**, the mechanics that follow from the objective. The principles are grouped into exactly six pillars. Older sections of this skill (F1 to F12, Sections A to J, and the Must-Follow rules) stay in force; where a pillar cites them, the cited rule is the execution. Each QC item and each release check cites its pillar.

### Pillar 1. Immediate Comprehension and Structural Clarity
- **Reader/Agent Objective:** a busy marketer decides within about 10 seconds whether to read, and can grasp the whole argument from the title, opening, and headings alone; an AI agent can extract the article's structure and claim from its headings.
- **Why it exists:** without it, the reader leaves before the payoff, the headings hide the argument, a big title sits over small-technique substance, and broken paragraph rhythm or empty blocks make the article hard to scan on a phone.
- **Derived Execution:**
  - **EC1. Lead with the problem:** the article opens with the reader's issue, then positions the proposal as the solution. It never opens with the product, the brand, or a definition (C1). The body returns the promise made by the title and opening.
  - **EC2. Outline testable from headings alone:** before the body is judged, submit the headings alone as a numbered outline. The headings by themselves tell the whole story in order, one point per heading, with steps placed under their parent heading. A draft whose headings do not carry the claim is sent back before the body is read. The article also carries a surprising discovery, an interesting concrete detail, and one conclusion that remains at the end.
  - EC2 also covers short sections: a section shorter than two paragraphs is merged into the one before it, unless it is a deliberate closing or asset block.
  - **EC3. Big-idea 3-sentence gate:** before approval, state one sentence each: (1) what premise changes, (2) whose which decision changes, (3) what changes more broadly than that example. The headline, opening, evidence, and conclusion carry that change. A big title over small-technique substance fails. Short procedures, symptoms, and tool checks are entry, practice, or appendix only.
  - **Concept-named title:** the title names the concept term that connects the article's ideas, not only the effect or the shape, and pairs the reader's task with a tangible deliverable (Must-Follow Task-First Title pairing; the Mode 1 title-only test in `japanese-note-channel`).
  - **Phone-width paragraph rhythm:** one paragraph is one block, 2 to 5 sentences and at most 200 Japanese characters, headings that breathe (B1 to B5). A source document's line breaks are storage, not paragraphs: join split lines into paragraphs with the words unchanged, and accept the result by reading the preview at phone width.
  - **Zero empty blocks:** exactly one empty line between blocks, no run of empty paragraph blocks, and no unnecessary manual line breaks (B3).
  - QC: QN2, QN3, QN4, QN6, QN16 (Pillar 1 items).

### Pillar 2. Earned Proof and Visual Understanding
- **Reader/Agent Objective:** the reader sees complex systems, frameworks, and real outputs in a form that prose alone cannot make click, and every asset visibly earns its place by removing a comprehension or action bottleneck.
- **Why it exists:** without it, articles ship with only a header image, or collect decorative, stock, or quota-filling images that add no understanding, and real outputs are described instead of shown.
- **Derived Execution:**
  Long-form Note articles shipped with only a header image and text formatting, and QA checked only the header. This section closes that gap by deciding in-body media from the article's strategy, never from a count. Diagrams and other media are never added to fill a quota. Every asset earns its place from Strategy, then Framework, then Deliverable Objective, then Target CTA. This skill plans and specifies in-body media and records the decisions; it does not render images (F5). Rendering, placement, embeds, and Note image-field entry happen downstream in `japanese-note-channel` Mode 2 packaging.

#### Generic input slot: Brand Palette / Visual Style
- **Brand Palette / Visual Style** is a generic, brand-supplied input: the brand's own colors, type, layout conventions, and illustration or diagram style for in-body media. This skill hard-codes no color, palette, brand, or rendering tool, and stays model-agnostic and tool-agnostic.
- For brand-styled visuals, validate and date the source. Replace missing, undated or stale styling with choices justified by this run’s strategy, objective or user input, using only neutral grayscale where unsupported. Keep the research hold for unverified claims about existing identity. A plan that decides zero media does not need this input.

#### Objective-Driven Visual Decision Plan (mandatory, recorded with the build, never shown in the reader-facing body)
Before drafting Field 2, build an **Objective-Driven Visual Decision Plan** derived top-down:
1. **Strategy:** the strategic goal and positioning the article serves, as supplied in the brief or strategy record.
2. **Framework:** the framework or governing structure the article teaches or applies (for a non-framework piece, its governing order and core argument).
3. **Deliverable Objective:** the locked objective of this article, taken from the upstream deliverable objective and CTA definition step.
4. **Target CTA:** the one action the reader should be able to take, from that same upstream definition, or the contract-compliant closing first action when the Brand Voice & House Style specification bans calls to action.

Then, for **each key framework concept and each CTA friction point** (a point where the reader may not understand, believe, or be able to act), decide whether a media asset removes that comprehension or action bottleneck materially better than prose. Record the yes or no decision and its reason for every candidate, including every "no media" decision. For every yes, choose the media type and record why it beats the alternatives, including prose.

#### Media menu (choose only what the decision justifies)
- **(a) Custom diagrams and charts:** framework structure, causal flow, step-by-step workflow or chain, decision tree, before/after transformation, data or comparison charts, or a visual summary of a decided structure. Data in a chart traces to the frozen facts (Section F).
- **(b) Finished slide outputs from a slide-authoring skill:** allowed only after a slide quality review passes and its passed record is attached to the plan. A slide output without a passed slide quality review record is not planned.
- **(c) Verified, properly attributed reference images from the web:** only when they help readers visualize a real concept or case. Each requires the source URL, a rights, license, or permission check, an attribution line placed in the packaging record or Note's caption field (never as a production label in the body, A2), and no misleading use (no image presented as a different case, time, or result). If provenance or rights are unverified, return **`HOLD: Research Required`** naming the image, and do not plan it.
- **(d) Embedded video:** only through embed types the publishing platform supports, and only when video communicates a mechanism faster than text or stills. Each embed needs a text summary as its Markdown twin and its Visual Objective.

Plan table (working record, outside the publish copy):

| Candidate (framework concept or CTA friction point) | Traced to (Strategy / Framework / Deliverable Objective / Target CTA) | Media better than prose? (yes / no) | Reason | Media type (a / b / c / d) and why it beats alternatives | Asset type and aspect ratio (finished slide: 16:9 landscape; explanatory diagram or comparison chart: 4:5 portrait, 1080x1350; other: native ratio and reason) | Visual Objective (included assets only) | Placement anchor | Alt text (for Note's alt field) | Markdown twin or text summary | Provenance record (c: source URL, rights check, attribution; b: passed slide quality review) | Render or embed state | Why needed | Primary source | Video timestamp (or "not video") | Rights and attribution | Placement checked in final version | 390px readability | PC readability |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

#### Rules for included assets
- Every included asset declares its exact **Visual Objective**: which strategic or framework point it proves, and which CTA bottleneck it removes.
- Every included asset declares its **placement anchor**: the heading or paragraph it sits beside, chosen where the reader meets that bottleneck. Placement is a layout instruction kept outside the publish copy (A2).
- Every included visual has explicit **alt text**, entered only in Note's own alt field, never printed in the body (A2).
- Every included visual and every embed has a clean **Markdown twin**: a text equivalent or text summary (structured headings and bullet lists, never a Markdown pipe table, B6) that carries the same structure and content for accessibility and AI-vision legibility. The twin is kept in the packaging record or the companion worksheet handoff, outside the reader-facing body, and never becomes a caption, an alt-text label, or a second code block (G1).
- Every brand-styled asset follows the supplied Brand Palette / Visual Style input.
- **Real outputs:** real slide outputs and filled framework sheets are shown as produced, never redrawn; procedure figures use the real screen or real output (see 7-Point Asset Check notes). A finished slide that is the article's centerpiece may be shown in its empty, story-filled, and applied states, with a link that opens the filled slide where the platform supports it.
- **Primary-source reference images and videos:** reference images come from primary sources with rights checked; embedded videos state the reason to watch and the relevant timestamp (media menu (c) and (d), 7-Point Asset Check points 2 and 3).

#### Mandatory pre-render copy step (v0.7.1, 2026-12-29)
Before any included custom diagram, chart, slide output, framework sheet, or summary card is rendered, run the Layer 0 visual copy conciseness skill (visual-copy-conciseness) v1.0.2 on the drafted copy of that asset. This step runs only on assets the Objective-Driven Visual Decision Plan already included; it never decides whether an asset is included and never adds or removes assets by count. It applies all principles of that skill: the Load-Bearing Deletion Test, Zero Cross-Zone Repetition, Diagram Grammar Not Document Prose, the Dual-Audience Split (glanceable synthesis on the image, full verbatim grounding in the SHA-256-bound Markdown twin), the 390px Phone Readability Proof, and Aspect Ratio Follows Objective (v0.7.2). Its before/after copy table per zone is attached to the plan as a working record. A planned visual whose copy has not passed this step is not handed off for rendering. The step sets no word or character quota, and legally required text, such as the book card disclosure, stays exact.

#### Aspect Ratio Follows Objective (v0.7.2, 2026-12-29)
Every included visual records its asset type and its aspect ratio in the Objective-Driven Visual Decision Plan, following the Layer 0 visual copy conciseness skill (visual-copy-conciseness) v1.0.2, Principle 6, Aspect Ratio Follows Objective:
- **Real finished presentation slide outputs** (media menu (b)) stay **16:9 landscape**. Objective: authentic proof that the asset is a real executive slide. The conciseness principles are used to maximize type size, and the paired SHA-256-bound Markdown twin covers small-screen and AI agent reading.
- **Explanatory diagrams and comparison charts** (media menu (a), including framework sheets and summary cards) use **4:5 portrait (1080x1350)**. Objective: effortless comprehension on a 390px smartphone without pinch-zooming.
- Other asset types (reference images, video embeds, the header image) record their native ratio and the reason it serves their Visual Objective.
- This rule sets a ratio per asset type. It is not a count quota and never decides whether an asset is included.
- Design taste and slide design are not restated here: explanatory diagrams and comparison charts follow `diagram-clarity-and-taste-gate-ja`, and finished presentation slide outputs follow `corporate-slide-deck-architecture-and-design`.

#### Rich-Media 7-Point Asset Check (v0.7.0, 2026-12-29)
Every included asset in the Objective-Driven Visual Decision Plan, including the article-specific header (eyecatch), records all seven points. An asset with any point missing or failed is not planned, or is returned for a fix.
1. **Why needed:** what the reader would not understand without this asset (the comprehension or action bottleneck it removes). An asset that only turns a paragraph into an image, or is generic stock imagery, fails this point.
2. **Primary source:** the primary source of the asset's content, traced to the completed run, the verified primary sources, or the reference image's source URL.
3. **Video timestamp:** for an embedded video only, the reason to watch and the relevant timestamp. For other media types, record "not video".
4. **Rights and attribution:** the rights, license, or permission check, and the attribution line where one is required.
5. **Placement:** the placement anchor, checked in the final version of the article through its image and video placement.
6. **390px readability:** the real rendered asset is legible at 390px phone width, checked on the image or embed itself, not on a description of it.
7. **PC readability:** the real rendered asset is legible on PC, checked the same way.

Asset production notes (brand-agnostic): explanatory figures show a readable relationship; procedure figures use the real screen or real output, not a redrawn mock; each image comes from one production route, never two routes on the same image; framework sheets follow the supplied Brand Palette / Visual Style input and are compared against the framework's original structure before use.

7-point record columns, added to the plan table: Why needed | Primary source | Video timestamp (or "not video") | Rights and attribution | Placement checked in final version | 390px readability | PC readability.

#### Forbidden
- Decorative media, and media added only to fill a count or to make an article look richer.
- Any asset that does not advance the Deliverable Objective or the Target CTA. Cut it, and record the cut with its reason in the plan.
- **Zero decorative padding or stock:** no asset added to hit a count, no paragraph turned into an image, no generic stock imagery.
- QC: QN10, QN11, QN12, QN14.

### Pillar 3. Dual-Audience Utility (Human and AI Agent)
- **Reader/Agent Objective:** the human reader finds the article pleasant to look at and intellectually rigorous, and an AI agent can read every visual, embed, and prompt from structured text or from the image alone.
- **Why it exists:** without it, visuals are illegible or decorative for people, and agents cannot recover the content locked inside images or run the starter as shown.
- **Derived Execution:**

#### 3-Part Dual-Audience Quality Bar (applied to every deliverable)
Every deliverable this skill produces is checked against three parts, for the human reader and for AI agents that read the article or its records:
1. **Aesthetically pleasing:** clean visual hierarchy, breathing room, and intentional media. Checkable: paragraph, blank-line, and heading rhythm within B2 to B4; every included asset has a placement anchor and follows the Brand Palette / Visual Style input. Judgment-graded: overall hierarchy and whether each asset looks intentional.
2. **Intellectually pleasing:** rigorous framework, strategy, and evidence for the human reader. Checkable: every included asset traces to a candidate in the plan and to Strategy, Framework, Deliverable Objective, or Target CTA; every numeral is in the source index (F1); every reference image has its provenance record. Judgment-graded: rigor of the argument and fit of each asset to its bottleneck.
3. **Agentically functional:** structured machine-readable facts, a clean Markdown twin for every visual and embed, and unambiguous inputs, outputs, and executable prompts for AI agents. Checkable: every visual ships as a pair, the PNG plus a Markdown twin whose wording matches the image exactly, with alt text, and the twin's header carries the PNG's SHA-256, which must match the actual file (verified by a SHA-256 checksum of the file); the twin and the SHA-256 stay in the packaging record, never in the body (A2). Every embed has its text summary twin. Every diagram or framework sheet passes a fresh-AI image-alone readability check: a fresh AI session, given only the image, can read its structure, reading order, and elements. For an article that teaches a prompt, starter, or workflow, the starter block is an executable starter prompt that states its inputs, its stop condition, and its named final output (G3), and is executable as shown (F7). Factual information the reader or an agent needs (target, conditions, exclusions, inputs, outputs) is written in structured, machine-readable form. Judgment-graded: whether the twins and structured facts are unambiguous to an agent.
- QC: QN13, QN17.

### Pillar 4. Trust and Intellectual Honesty
- **Reader/Agent Objective:** the reader can trace every claim to a live primary source and see who authored each framework; an agent can follow the same sources.
- **Why it exists:** without it, citations sit as plain text, frameworks are presented without their authors, AI disclaimer boilerplate clutters the body, and exaggerated claims erode trust.
- **Derived Execution:**
  - **EC4. Primary live links and framework author credit:** source citations are live links to the primary text, not plain text. Quotes and claims rest on the primary text; secondary sources are marked secondary. Every framework is credited to its author or organisation at first mention, and framework names are written in full (D4).
  - **Zero AI disclaimer boilerplate:** no disclaimers, meta-notes, production talk, or verification narration as content (Section A). Limits of sources and necessary disclosures, where unavoidable, go in place, naturally and briefly, never as boilerplate.
  - **Zero exaggerated claims:** no outcome promises, no time or speed claims without measurement, percentages compare like with like, and no claim above the evidence's certainty (F4 to F6, CL7).
  - **Fact versus reconstruction:** public primary facts stay separate from framework reconstruction, and unverified figures are never printed as settled fact.
  - QC: QN2 (A1, A2), QN5, QN7, QN16 (EC4).

### Pillar 5. Deepening the Journey Without Friction (Optional Further Reading)
- **Reader/Agent Objective:** a reader who wants to go deeper finds one relevant book after the article is complete, with a clear reason, without the reading flow being interrupted or the article's own sources being displaced.
- **Why it exists:** without it, further reading is either missing or pushed into the opening or mid-flow, cards carry generic copy, and affiliate links can lose their tag or show banned commercial claims.

#### Optional Book Recommendation Card Module (v0.7.0, 2026-12-29)
Optional, with zero quota: include a book recommendation card only when a relevant book genuinely extends the article. An article without a card is complete. Generic slots: `[AFFILIATE_TAG]` (the brand's own affiliate tracking tag) and `[BRAND_DISPLAY_NAME]` (the brand's display name used in the disclosure). This skill hard-codes no tag, account, or brand.

#### Link format
- Full URL only: `https://www.amazon.co.jp/dp/<ASIN>?tag=[AFFILIATE_TAG]`. No short links.
- If `[AFFILIATE_TAG]` or the ASIN is not supplied, do not invent one: omit the card, or return **`HOLD: Research Required`** naming the missing slot.

#### Placement and order (after the body, exercises, and sources; never in the opening or mid-flow)
1. One H2 for the module.
2. A 2-line plain-text disclosure placed BEFORE the card. The disclosure wording comes from the Brand Voice & House Style specification or the brand overlay. If no disclosure wording is supplied, return **`HOLD: Research Required`** naming it; never reconstruct disclosure wording.
3. Custom copy written for this article, not a generic card line.
4. The book's title and author.
5. The platform's native retailer card: the full URL on a standalone line, then Enter.
6. An explicit text link `Amazonで『書名』を見る` (with the actual book title) carrying the identical full URL.

#### Hard bans
- The book is extra reading only. It never replaces the article's primary sources.
- No prices, star ratings, sales counts, or conversion guarantees.
- No test purchases.

#### Verification
- Post-save reload check: after saving, reload the draft and confirm each card and text-link `href` still contains `<ASIN>` and `tag=[AFFILIATE_TAG]`, and was not overwritten by the platform.
- Render checks at 375px mobile width and on desktop: the card, disclosure, and text link render correctly, and the body text, images, and links are unchanged.

#### Book card record (working record, outside the publish copy)
| Book title and author | Why it extends the article | ASIN | Full URL | Placement (after body, exercises, sources) | Disclosure wording source | Article-specific copy | Native card present | Text link present with identical URL | Post-save href check | 375px check | Desktop check |
|---|---|---|---|---|---|---|---|---|---|---|---|
- **Legal and compliance invariants:** the 2-line disclosure before the card, the full `https://www.amazon.co.jp/dp/<ASIN>?tag=[AFFILIATE_TAG]` URL with no short links, no prices, star ratings, or sales counts, and the post-save href reload check are explicit legal and compliance invariants. A card that breaks any of them is removed or fixed before release.
- QC: QN18.

### Pillar 6. Platform-Fit Delivery and Independent Verification
- **Reader/Agent Objective:** the article reaches the reader exactly as intended on the Note platform, on phone and desktop, checked by someone other than its maker, and results after publication feed the next article.
- **Why it exists:** without it, Note editor quirks break captions and tables, the maker misses its own defects, and post-publish learning is lost or over-claimed.
- **Derived Execution:**

#### Note editor constraints (v0.7.0, 2026-12-29)
- The Note editor has no table block, and pasted Markdown tables do not convert. Tables go in as figures or plain text lines, never raw pipe rows (B6).
- Leave a blank line under the cover image (eyecatch). Without it, Note absorbs the following text into the image caption.
- Never put body text in caption fields. Body text inside a caption field renders centred and underlined. Captions stand as their own caption-field entries, and the check is made on the surface the reader sees.
- After packaging, read the preview at phone width and on PC from top to bottom: no unnecessary manual line breaks, no empty paragraph blocks, no sentence-by-sentence splits, and no bracketed instruction marks left in the article.
- **Phone-width and desktop preview:** read the packaged preview at 375px and 390px phone width and on desktop, top to bottom, on the surface the reader sees.
- **Independent maker/checker QA:** the checker is not the maker. A different checker inspects the same edited version, including the images, and records PASS or FAIL per pillar. The maker never signs off its own work.
  - **EC5. 24h and 72h post-publish checks:** Field 7 hands off a post-publish check plan for 24 hours and 72 hours after publication, with ages aligned. Unreadable numbers are recorded as unconfirmed. Real episodes, objections, action reports, and profile follows are measured separately from raw numbers. No causal claim rests on cross-platform raw views or a single viral post, and a pattern becomes a rule only after reproduction. This skill publishes nothing.
- QC: QN15, QN16 (EC5).

#### Visual architecture gate (QC items QN10 to QN13)
- **FAIL** if the Objective-Driven Visual Decision Plan is missing.
- **FAIL** if a planned (included) asset is unrendered or not embedded, lacks alt text (visuals), lacks a Markdown twin or text summary, or lacks a Visual Objective.
- **FAIL** if a candidate framework concept or CTA friction point has no recorded yes or no decision with its reason, if an included asset has no recorded media type and reason it beats alternatives, or if a decorative or quota-filling asset remains.
- **FAIL** if a planned custom diagram, chart, slide output, framework sheet, or summary card lacks the record of the mandatory pre-render copy step (the Layer 0 visual copy conciseness skill, v0.7.1).
- **FAIL** if a planned visual has no recorded asset type or aspect ratio, or its aspect ratio does not match its asset type under Aspect Ratio Follows Objective (a finished slide output not 16:9 landscape, or an explanatory diagram or comparison chart not 4:5 portrait, 1080x1350); record the mismatch and its reason (v0.7.2).
- **FAIL** if a slide output lacks a passed slide quality review record, or a reference image lacks its source URL, rights check, or attribution. Unverified provenance returns **`HOLD: Research Required`**.
- **NEVER fail on a raw numeric count of media assets.** A plan that justifiably decides zero media, with every candidate decision and reason recorded, passes.
- If Strategy, Deliverable Objective, or Target CTA is not supplied, return **`HOLD: Research Required`** naming the missing upstream input before building the plan.

#### Deliverable and handoff wiring
- The deliverable template carries the plan table above and the 3-Part Dual-Audience Quality Bar record as working records beside the seven fields, never inside the reader-facing body.
- Field 7 handoff adds: (4) to `japanese-note-channel` Mode 2, the Objective-Driven Visual Decision Plan with each included asset's media type, Visual Objective, placement anchor, alt text, Markdown twin or text summary, provenance record, and the Brand Palette / Visual Style input used; (5) to `publishing-qa`, the same plan plus the render or embed state of each included asset and the 3-Part Dual-Audience Quality Bar record, so the release check can confirm every planned asset is rendered or embedded with its alt text and twin.

## Required Evidence Inputs
Before drafting the full Japanese Note article body, verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Completed `japanese-note-channel` Mode 1 specification:** locked article form, discovery surface (`GOOGLE SEARCH` or `NOTE SUGGESTIONS`), two-tier verified final title, counted 120-char opening, and headings outline.
2. **Primary-source evidence dossier:** completed framework run with certainty label OR verified primary-source citations with dates, sample/scope limits, and exact figures (any unverified figure marked `未確認` in the working record and excluded from settled claims).
3. **Brand Voice & House Style specification:** the generic brand-supplied Tone & Manner input (pronoun and politeness rules, audience definition, the brand's own closing line if any, banned words, and series-level constraints), supplied and dated.
4. **Active brand voice contract and editorial arc selection:** locked register, bold/CTA rules, corporate Japanese marketer audience (zero bakery/local-shop/SMB drift), and `editorial-narrative-arc-ja` mode selection.
5. **For an article that teaches a prompt, starter, or workflow: the cold-run record of this article's own starter,** with the exact starter text that was run and its verbatim output. If this record is missing, stop and return **`HOLD: Cold Run Required`** and do not draft. Never fill the gap with invented, narrated, or hypothetical output (A5, F7).

6. **Strategy, Deliverable Objective, and Target CTA for the Objective-Driven Visual Decision Plan:** the supplied strategy record, and the locked deliverable objective and target CTA from the upstream deliverable objective and CTA definition step. Also the **Brand Palette / Visual Style** input when the plan includes any in-body visual. If Strategy, Deliverable Objective, or Target CTA is missing, stop and return **`HOLD: Research Required`** naming it before building the plan.

7. **Content entry pair record (v0.7.3):** the Friction Seed Record from the Layer 0 Friction Seed Stage Zero skill (friction-seed-stage-zero) and a PASS record from the Layer 0 insight-first content gate (insight-first-content-gate), both dated, recorded before the headings outline is built or accepted. If either is missing, or the gate verdict is HOLD, stop and return **`HOLD`** before outlining.

If any required input is missing or stale, stop and return **`HOLD: Research Required`** naming the exact missing source or Mode 1 input before writing Field 2. For input 5, the hold is **`HOLD: Cold Run Required`**.
