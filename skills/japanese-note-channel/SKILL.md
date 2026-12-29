---
name: japanese-note-channel
version: "0.3.2"
description: "Specify and package a Japanese article for note in two non-circular modes: Mode 1 (Pre-Draft Channel Spec: form/reader, two-tier title lock, counted 120-char opening, headings outline before note-long-form-article-ja drafts the body) and Mode 2 (Post-Draft Packaging & Publish Checklist: eyecatch/figures, magazine/hashtag plan, verification record after drafting). For writing the full text, use note-long-form-article-ja."
---

# Japanese Note Channel Skill

## F1 Header block
Skill: japanese-note-channel | Framework: Japanese Note Channel Skill (the library) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v0.3.2 (2026-12-29; added Note editor constraints for cover image spacing and caption fields, Mode 2 packaging checks for the 7-Point Asset Check, and packaging of the Optional Book Recommendation Card Module; 2026-12-29;2026-12-29; replaced the fixed launch set of the eyecatch plus a set number of core figures with the required 1280 by 670 eyecatch plus in-body media decided by the Objective-Driven Visual Decision Plan in `note-long-form-article-ja`, with no fixed in-body figure count) | Master: Japanese Note Channel Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4 | Catalogue entry: 600.
Scope statement: this skill produces only the Master's seven-field note draft specification at F3, for a Japanese note article in Japanese, executed in two explicit non-circular modes: Mode 1 (Pre-Draft Channel Spec: Fields 1 to 4 run after `article-outline-ja` and before `note-long-form-article-ja` to lock article form, evidence grounding, final title, 120-char opening, and headings outline) and Mode 2 (Post-Draft Packaging & Publish Checklist: Fields 5 to 7 run after `note-long-form-article-ja` drafts the body to lock eyecatch/figures, magazine/hashtag plan under publication hold, and the verification record). The plain block at F8 is a chartered explanatory layer: it sits in a separate bounded container after the full Field output, the skill states here that it is explanatory and not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the Field output, and its next steps stay inside the Master's scope as checks on the draft (title, opening, headings, eyecatch, table carrying) and never as publication acts.

## F2 Source pin
Pin: the library basis in Master source-gate.md: the article production waterfall skill, the library learning autoapply intake (note writing learnings carried as reflected into the waterfall; Drive-only sources unconfirmed, no rule rests on them alone), note.com editor behaviour as recorded in the project records (no table block, tables as figures or plain lines), and content plan v9 article forms T-PAIN and T-HUB. Labels: [Local] local design and project record. Absent evidence: "not supplied".

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
<!-- BEGIN OUTPUT SPEC -->
Field 1. Article form, execution mode, and reader [Mode 1: Pre-Draft Channel Spec]: declare execution mode (`Mode 1: Pre-Draft Channel Spec` before `note-long-form-article-ja`, or `Mode 2: Post-Draft Packaging & Publish Checklist` after `note-long-form-article-ja`), the article form (`pain-door`, `framework hub`, or `corporate owned-media` covering thought leadership, case studies, and product/category explainers), the target reader and their situation in the reader's own words, and the one judgment or move the reader gains. Evidence grounding by track: (a) for a framework-backed piece (`pain-door` or `framework hub`), record the completed framework run (framework name, its conclusion, its certainty label, and what it leaves open); a framework run that is not completed or lacks a certainty label is held; (b) for a non-framework Japanese corporate owned-media piece (thought leadership, case study, product/category explainer), NO framework run is required; instead lock the verified source facts, dated numbers, scope limits, and hard claim ceiling supplied from `article-outline-ja` and `seo-writing-ja`, holding ONLY if verified source grounding or the core takeaway is missing. For a pain-door article the framework is named exactly once in the body and the hub is the link target; for a hub article the framework name and the connecting term sit in the title.
Field 2. Title [Mode 1: Pre-Draft Channel Spec]: three candidates are recorded, then one final title is chosen and checked against the reconciled two-tier Japanese title-length gate: (1) SEO search title tier: primary query and core reader benefit front-loaded within 28 to 32 full-width characters (mobile SERP cut-down); (2) Note display headline tier: total title capped at <=45 Japanese characters (Note and desktop card). Record both exact character counts explicitly and hand the locked final title unchanged to `note-long-form-article-ja`. The final title passes the title-only test: a first reader, from the title alone, can say who it is for or what situation it is about, the named topic or trouble using the connecting term for the concept, and what they will get or be able to do. Every qualifier that makes the title claim true (scope, condition, source, uncertainty) sits inside the title itself, and the shortest visible cut-down form still contains the topic with its connecting term and states no stronger claim than the full title. No title promises what the body does not deliver, and no title widens, settles, or strengthens a framework claim.
Field 3. Opening [Mode 1: Pre-Draft Channel Spec]: the first 120 characters are counted and quoted, and the first three lines contain a statement (not a question), one concrete detail the reader can picture or check taken from the frozen facts of the completed run or the verified source facts from `article-outline-ja` / `seo-writing-ja`, and the reader's action inside the first screen. No greeting, no topic announcement, no definition opens the article. If no real concrete detail exists, that is recorded as a gap and the draft is held, not filled with a general claim.
Field 4. Headings and body structure [Mode 1: Pre-Draft Channel Spec, handed to `note-long-form-article-ja`]: a headings-only outline is listed first and the headings alone, read in order, tell the whole story and match the title's promise in order. Each heading states one conclusion or named content in plain words, with no bare label headings. The body pays the title in the first screen, states each finding once, glosses every specialist term in plain words at first use, keeps each number with its referent in the same line, and follows the length budget and the center of gravity named in Field 1. A section that only demonstrates that the framework was applied, without changing a decision or a next action, is cut.
Field 5. Eyecatch and figures [Mode 2: Post-Draft Packaging & Publish Checklist]: the eyecatch slot is specified at 1280 by 670 pixels, with its text, its image subject, and its ALT text. The launch set is the required eyecatch plus the in-body media decided by the Objective-Driven Visual Decision Plan in `note-long-form-article-ja` (derived top-down from Strategy, Framework, Deliverable Objective, and Target CTA). There is no fixed in-body figure count: each planned in-body asset (for example a diagnosis figure for a pain-door article, a structure figure for a hub, or a proof or comparison figure for a non-framework corporate owned-media piece) is included only when the plan decides it earns its place, and a plan that justifiably decides zero in-body media passes. Mode 2 packages exactly the assets the plan includes, each with its Visual Objective, placement anchor, alt text, and Markdown twin, and never adds a figure to fill a count. No number, claim, or relation appears in a figure unless it traces to the completed run or the article's verified primary sources; an invented example number is labelled 架空の例 in the figure, its caption, and its ALT text; claims are carried in body text, never only in an image. There is no table block in the note editor: a table from the run is carried as a figure or as plain text lines, never as raw pipe-delimited rows in the draft.
Field 6. Magazine, hashtag plan, and publication hold [Mode 2: Post-Draft Packaging & Publish Checklist]: the magazine the draft belongs to is named, or recorded as not supplied. Hashtags are listed as a plan only, with the standing note that hashtags are set at publish time only; the output never states or implies that hashtags are set, or that anything is published, posted, reserved, or scheduled. The output is a draft and a draft specification only, under the project's publication hold.
Field 7. Value and verification record [Mode 2: Post-Draft Packaging & Publish Checklist]: why this article is one its target reader is glad to read and wants to read, stated as the concrete situation it resolves for that reader (accurate and clear alone does not pass this field); the waterfall checks run for this draft (point, inference, title-only, first-three-lines, headings-only, plain first-read, claim and evidence, simulated cold reader); every gap, unconfirmed source, and framework point left open, named with its owner and next check. A draft failing any check in this field is returned, not delivered.
Credit line, written exactly as the last line of the Field 1 to Field 7 output: 出典：ライブラリ管理者
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- NT1. Are execution mode (Mode 1 or Mode 2), article form, reader, reader gain, and track-appropriate evidence grounding stated (completed run + certainty label for framework-backed pieces; verified source facts + claim ceiling for non-framework corporate owned-media pieces), holding only incomplete framework runs or ungrounded pieces?
- NT2. Does the final title pass the title-only test and the two-tier Japanese title-length gate (primary query front-loaded within 28 to 32 full-width characters for mobile SERP; total title <=45 characters for Note display), with qualifiers inside the title and a cut-down form no stronger than the full title?
- NT3. Are the first 120 characters counted and quoted, with a statement, a frozen-fact detail, and the reader action in the first screen?
- NT4. Does the headings-only outline tell the story in title order, and does the body pay the title in the first screen within the length budget?
- NT5. Is the eyecatch specified at 1280 by 670 with ALT, are the in-body media assets exactly those included by the Objective-Driven Visual Decision Plan in `note-long-form-article-ja` (no fixed in-body figure count; a justified zero-media plan passes), and is every figure number traced or labelled 架空の例?
- NT6. Is every table carried as a figure or plain text lines, with no raw pipe rows in the draft?
- NT7. Are hashtags planned only, never stated as set, with the publication hold stated and the output a draft only?
- NT8. Is every framework claim carried at its run certainty, with any form conflict resolved by the form giving way and the reason stated?

## F5 Exclusions
Publishing, posting, reserving or scheduling; setting hashtags; the Japanese X form (japanese-x-channel); English channel forms; raw pipe-delimited table rows; invented numbers, scenes or reader moments presented as real; any personal name in a credit or byline; re-running or revising the framework itself.

## F6 No additions rule
Only the F3 output in the F8 layers. No extra sections, no publication step, no X cut, no tactic brief in front of the Field output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any settled claim the run leaves provisional, D19 on every number and detail (must trace to the case sheet or the run), D7 on the credit line.

## F8 Reader layers
Order: ② Fields 1 to 7 in order, credit line exact and last in the Field output; then ③ plain block as the separate final container: 結論 / なぜ / 次にやること (up to 3, this week, in scope as draft checks) / スタッフへの伝え方. At most 3 numbers in the plain block and at most 3 jargon terms, each explained at first use. Plain wording: アイキャッチは最初に目に入る大きな画像, マガジンは記事をまとめる置き場所.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, self-check items, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Two-mode non-circular execution order: **Mode 1 (Pre-Draft Channel Spec, before `note-long-form-article-ja`)**: confirm track grounding (completed framework run or verified corporate owned-media source facts), name form and budget (Field 1), draft three titles and lock final title passing the two-tier length gate (28 to 32 full-width SERP front-load / <=45 Note display, Field 2), count opening 120 chars (Field 3), lock headings outline (Field 4), and hand off unchanged to `note-long-form-article-ja`. **Mode 2 (Post-Draft Packaging & Publish Checklist, after `note-long-form-article-ja` drafts the body)**: specify 1280x670 eyecatch and figure/table conversion (Field 5), lock magazine and hashtag plan under publication hold (Field 6), and complete the Field 7 value and verification record.
---

## Version note (2026-12-28)
- v0.2.0 (2026-12-28): Patched V3 verification findings (`C6-V3-001`, `C6-V3-002`, `C6-V3-004`, `C6-V3-007`): enabled non-framework Japanese corporate owned-media articles to pass Field 1 with explicit verified source grounding instead of hard-HOLDing for a framework run; split execution into non-circular Mode 1 (Pre-Draft Channel Spec, Fields 1 to 4 before `note-long-form-article-ja`) and Mode 2 (Post-Draft Packaging & Publish Checklist, Fields 5 to 7 after drafting); replaced legacy skill-ID frontmatter reference with `note-long-form-article-ja`; added the reconciled two-tier Japanese title-length gate (SEO 28 to 32 full-width chars front-load / Note display <=45 chars); synced F1 version string.
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `japanese-note-channel` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** Article plan for note / noteの記事の設計
- **Subject:** Media and budget
- **Core question:** What headline should our article have?
- **Template slide count:** 5
- **Visual layout and drawing structure:** three titles with the end that a list cuts off printed light, each held against three questions; then the article as a page, first screen and the rest

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Required Evidence Inputs
Before running Mode 1 (Pre-Draft Channel Spec) or Mode 2 (Post-Draft Packaging and Publish Checklist), verify the following inputs are supplied and dated (gated by `decision-research-readiness-gate`):
1. **Track-appropriate source grounding:** completed framework run with certainty label (for `pain-door` / `framework hub`) OR verified corporate owned-media primary source facts and claim ceiling (for non-framework pieces).
2. **Primary discovery-surface declaration:** explicit selection of `GOOGLE SEARCH` or `NOTE SUGGESTIONS` plus current week's published/staged Note tag and definition-explainer (`とは`) count.
3. **Brand Voice & House Style specification:** the generic brand-supplied Tone & Manner input (pronoun and politeness rules, audience definition, the brand's own closing line if any, banned words, and series-level constraints), supplied and dated.
4. **Current Note creator-page and Magazine inventory:** active Note Magazines, internal cross-link candidate articles, and locked `1280 x 670` branded header assets (verified within 90 days against Note Help Center rules).

If any required input is missing or stale, stop and return **`HOLD: Research Required`** naming the exact missing record before finalizing the Mode 1 or Mode 2 specification.

## Must-Follow Discovery-Surface, Depth, and In-App Completion Rules (v0.2.1, 2026-12-28)
1. **Discovery-Surface and Depth Rules (Mode 1 Lock):**
   - **Explicit discovery-surface declaration:** Declare `GOOGLE SEARCH` or `NOTE SUGGESTIONS` in Field 1 before drafting begins.
   - **Self-contained depth floor:** For `NOTE SUGGESTIONS` case studies, teardowns, and experiment logs, enforce a **1,800 to 3,200 full-width Japanese character** self-contained depth floor so articles deliver complete in-app value rather than thin teasers.
   - **Keyword Page 1-per-creator tag spread:** Respect Note's Keyword Page 1-per-creator cap by spreading practical corporate-marketing tags across articles in Field 6 rather than piling identical tags onto every piece.
   - **Definition-explainer weekly cap:** Enforce a hard cap of **at most 2 `とは` definition explainers per week** so the feed stays balanced with teardowns, audits, and experiment logs.
   - **Reader-utility creator bio alignment:** Keep creator-page bio framing centered on corporate Japanese marketers' Monday problems and top Magazine entry points, never company-history self-promotion.
2. **In-App Completion, Branded Header, and Cross-Link Discipline (Mode 2 Lock):**
   - **Zero off-platform funnel gates (Hard Ban):** Hard-ban off-platform gating lines (`続きはLINEで`, external registration gates, or forced off-Note paywall jumps that withhold the article's core promise). Every Note article must finish with complete standalone value inside Note.
   - **Internal Note cross-links:** Place **1 to 2 internal Note cross-links** at the end of every article, each with a 1-line explicit next-read rationale extending in-app Note session depth.
   - **Branded header consistency:** Require a consistent `1280 x 670` branded header image in the locked `#FFFFFF` / `#111111` / `#C62128` palette on every article for immediate recognition in Note recommendation cards.
   - **Calm X follow invitation footer:** Include a calm 2-line footer inviting readers to follow the brand's X account for daily visual reference cards (distinct utility, zero funnel gating, obeying the active brand voice contract).
3. **Days 31 to 90 Deferred Format Hooks (Gated on Month 1 Cadence Stability):**
   - **Structured Workplace Question Note Companion (Kind 12):** Secondary Note format for focused corporate-marketer workplace questions; activate only after the core 4-flagship/week cadence stabilizes.
   - **Opportunistic Official Note Themes (`公式お題`):** Participate only when an official Note theme genuinely fits corporate marketing craft; never force off-topic participation or disrupt launch slates.

## Changelog (v0.3.2)
- v0.3.2 (2026-12-29): Added Note editor constraints (blank line under the cover image, no body text in caption fields, no Markdown tables in the editor), Mode 2 packaging of the Rich-Media 7-Point Asset Check record and the phone-width and PC preview read, and Mode 2 packaging and post-save verification of the Optional Book Recommendation Card Module. The 1280 by 670 header requirement is unchanged.
- v0.3.1 (2026-12-29): Replaced the fixed launch set (the eyecatch plus a set number of core figures) in Field 5 and NT5 with the required 1280 by 670 eyecatch plus in-body media decided by the Objective-Driven Visual Decision Plan in `note-long-form-article-ja`; zero fixed in-body figure count, and a justified zero-media plan passes. The 1280 by 670 header requirement is unchanged.
- v0.2.1 (2026-12-28): Added Required Evidence Inputs + HOLD: Research Required gate; encoded GOOGLE SEARCH vs NOTE SUGGESTIONS declaration, 1,800 to 3,200 char depth floor for NOTE SUGGESTIONS cases/experiments, Keyword Page 1-per-creator tag spread, max 2 definition-explainers/week cap, zero off-platform funnel gates, 1 to 2 internal Note cross-links, branded 1280x670 header lock, calm 2-line X footer, and Days 31 to 90 deferred hooks (Kind 12 and 公式お題).
- v0.3.0 (2026-12-29): Wired the generic Brand Voice & House Style specification as a mandatory upstream Tone & Manner input in Required Evidence Inputs and in the Mode 1 and Mode 2 checks; aligned eyecatch, caption, and alt-text placement with the universal Note editorial standards (captions and alt text only in Note's own fields, never in the body); removed the example-label allowance for untraced figure numbers.


## Brand Voice & House Style Input and Note Image-Field Placement (v0.3.0, 2026-12-29)
Brand-agnostic: this skill is reusable by any company or brand. Brand-specific voice lives only in the generic input slot below, never in this skill.

### Brand Voice & House Style input slot (mandatory upstream Tone & Manner input)
The **Brand Voice & House Style** specification is a generic, brand-supplied input: an optional-format but mandatory-check document that any brand provides. It may supply the pronoun and politeness rules (for example です・ます versus plain form), the audience definition, the brand's own closing line if the brand has one, banned words, bold and call-to-action permissions, and series-level constraints (for example cross-article repetition limits). This skill never hard-codes any brand's closing line, pronoun, or audience.
- **Mode 1 (Pre-Draft Channel Spec) check:** confirm the Brand Voice & House Style specification is supplied and dated before locking Field 1 to Field 4. Record in Field 1 the pronoun and politeness rule, the audience definition, and the closing line (or "no closing line supplied") exactly as the specification states them, and hand them unchanged to `note-long-form-article-ja`. If the specification conflicts with a universal Note editorial standard in `note-long-form-article-ja` (Sections A to J), the stricter rule wins and the conflict is recorded.
- **Mode 2 (Post-Draft Packaging & Publish Checklist) check:** confirm the drafted body, the eyecatch text, and any footer or cross-link text obey the same Brand Voice & House Style specification (pronoun, politeness, audience, banned words, closing line) and that the closing line, if the brand supplied one, appears exactly as supplied and only where the specification places it.
- If the Brand Voice & House Style specification is missing, undated, or stale, stop and return **`HOLD: Research Required`** naming it, in both Mode 1 and Mode 2.

### Eyecatch, caption, and alt-text placement (the library editorial standards, Section A alignment)
- The eyecatch and every figure are specified in Field 5 as packaging data: image subject, on-image text, caption text, and alt text.
- Caption text goes ONLY into Note's own dedicated caption field. Alt text goes ONLY into Note's own dedicated alt field. Neither is ever printed inside the article body, and neither is pasted as a body line, footnote, or bracketed label.
- Figure placement is a layout instruction kept outside the publish copy. The body never carries lines such as a figure marker, a caption label, an alt-text label, a file name, or an image path.
- Mode 2 checks the drafted body for any inline caption, alt text, or figure-placement marker; any hit is removed from the body and moved to the matching Note field or the layout record before the packaging checklist passes.
- An invented example number is not rescued by a label: if a figure number does not trace to the completed run or the verified primary sources, it is removed from the figure, its caption, and its alt text rather than marked as an example. This overrides the earlier Field 5 and NT5 wording that allowed an example label on a figure.

### Note editor constraints and media packaging (v0.3.2, 2026-12-29)
- The Note editor has no table block, and pasted Markdown tables do not convert. Tables go in as figures or plain text lines, never raw pipe rows.
- Leave a blank line under the cover image (eyecatch). Without it, Note absorbs the following text into the image caption.
- Never put body text in caption fields. Body text inside a caption field renders centred and underlined. The caption field holds only the caption or attribution line.
- Mode 2 packages each in-body asset with its Rich-Media 7-Point Asset Check record from {B}note-long-form-article-ja{B}: why needed, primary source, video timestamp (or "not video"), rights and attribution, placement, 390px readability, and PC readability. The final draft is checked through its image and video placement, on the real image, at phone width and on PC.
- Mode 2 reads the preview at phone width and on PC from top to bottom: no unnecessary manual line breaks, no empty paragraph blocks, no sentence-by-sentence splits, and no instruction marks in 【 】 left in the article.

### Optional Book Recommendation Card packaging (v0.3.2, 2026-12-29)
- Zero quota: package a card only when {B}note-long-form-article-ja{B} included one because a relevant book genuinely extends the article.
- Mode 2 places the module after the body, exercises, and sources, never in the opening or mid-flow, in this order: one H2, the 2-line plain-text disclosure before the card (wording from the Brand Voice & House Style specification or the brand overlay), custom article-specific copy, title and author, the native retailer card (full URL on a standalone line, then Enter), and the explicit {B}Amazonで『書名』を見る{B} text link with the identical URL.
- Full URL only: {B}https://www.amazon.co.jp/dp/<ASIN>?tag=[AFFILIATE_TAG]{B}. No short links. {B}[AFFILIATE_TAG]{B} and {B}[BRAND_DISPLAY_NAME]{B} are generic brand-supplied slots; never invent a tag.
- After saving, reload the draft and confirm each card and text-link {B}href{B} still contains {B}<ASIN>{B} and {B}tag=[AFFILIATE_TAG]{B}, then check the render at 375px mobile width and on desktop, confirming the body text, images, and links are unchanged.
