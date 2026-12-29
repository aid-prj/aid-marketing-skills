---
name: slippery-slide-and-triggers
legacy_id: FW-CN-027
version: "0.1.5"
description: "Audit sales copy after Joseph Sugarman's Adweek Copywriting Handbook: does each line make the reader read the next, and which of the 31 triggers are used honestly. Use for long sales pages, mail and product stories that people stop reading."
---

# Triggers and the Slippery Slide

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

## F1 Header block

FW ID: FW-CN-027 | Framework: Triggers and the Slippery Slide | Author credit: Joseph Sugarman, The Adweek Copywriting Handbook, in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.1.5 (first compiled skill for this line; no prior skill exists) | Master: FW-CN-027 Master v1.0 (settled 2026-12-20), Doc ID recorded in the lane build record after upload | Master template of record: Framework Study Master v1.4 (the Framework Study Master template)

Scope statement (on the skill's face): this skill produces only the Master's own output, the slide-and-trigger audit of one piece of sales copy specified at F3. The Master limits the framework to the Adweek Handbook pair: Chapter 8's slide and Chapter 19's 31 triggers. The 30-trigger list of the separate book Triggers (1999) is not this framework and is never used. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as checks and preparations the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

- Pin: Joseph Sugarman, The Adweek Copywriting Handbook (Wiley, 2007), archive.org item the-adweek-copywriting-handbook, PDF and DjVu text retrieved 2026-12-20 and verified (title page present, readable text layer, printed page numbers). Coverage: Chapters 4, 5, 6, 7, 8, 10 and 19, plus Appendix C (printed pages 321 to 324). The rest of the book is HOLD and never used.
- Evidence labels: [A] verified author statement, [C] source's case, [P] named later or secondary material, [I] interpretation, [Local] constructed safeguard or contract. Every sourced rule carries its locator (chapter and printed page).
- The Triggers book (1999) was retrieved only to establish that its 30 list differs; it supplies no rule here.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし／不明), never filled in. A repair is built only from facts supplied for this run.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=対象の文章 | Type=監査する文章1点（媒体、読み手、最後に取ってほしい行動）、文章の出所（下書きか、公開済みか） | Allowed unknowns=読み手や行動が材料にない場合はその旨を書く | Dependencies=依頼者の材料 | Next decision=監査の範囲が決まる
[Local] Table=Output specification | Field=入口の確認 | Type=見出し、サブ見出し、写真とその説明文など、本文の前に置かれた要素を順に挙げ、それぞれが「最初の一文を読みたくさせるか」を判定する。要素がない場合は「なし」と書く | Allowed unknowns=レイアウトが材料にない要素は「材料にない」と書く | Dependencies=対象の文章 | Next decision=入口で直す場所が決まる
[Local] Table=Output specification | Field=最初の一文 | Type=実際の一文をそのまま引用し、短さと読みやすさを判定する。直しが必要な場合は、材料の事実だけで作った直し案を書く | Allowed unknowns=なし（本文がある限り必ず書く） | Dependencies=対象の文章 | Next decision=文章の出発点が決まる
[Local] Table=Output specification | Field=滑りの穴 | Type=読者が無理なく止まれる場所を、文章の順にすべて挙げる。各場所について、止まれる理由と、材料の事実だけで作った直しを書く。穴がない場合は「穴なし」と、その根拠を書く | Allowed unknowns=なし（必ず書く） | Dependencies=対象の文章 | Next decision=本文で直す場所と順番が決まる
[Local] Table=Output specification | Field=段落のつなぎ | Type=段落の終わりごとに、次の段落を読みたくさせる短い一文（好奇心の種）があるかを確認する。ない場所には、材料の事実だけで作った種の案を書く | Allowed unknowns=段落が1つしかない場合はその旨を書く | Dependencies=滑りの穴 | Next decision=つなぎの直しが決まる
[Local] Table=Output specification | Field=働いている引き金 | Type=31の引き金のうち、この文章で実際に働いているもの、または材料の事実から働かせられるものを挙げる。各引き金について、根拠になる文章の箇所か材料の事実を書く。3つまでを主として挙げ、それ以外は名前だけの列挙にしない | Allowed unknowns=事実が足りず判定できない引き金は「材料不足」と書く | Dependencies=対象の文章、依頼者の事実 | Next decision=文章の強みと、足す引き金が決まる
[Local] Table=Output specification | Field=使わない引き金 | Type=検討したがこの案件では使わない引き金を、少なくとも近いもの2つ挙げ、使わない理由を書く | Allowed unknowns=なし（必ず書く） | Dependencies=働いている引き金 | Next decision=事実に合わない演出を先に消す
[Local] Table=Output specification | Field=この案件でやらないこと | Type=この枠組みの除外のうち、この案件に触れるものを具体的に書く | Allowed unknowns=なし（必ず書く） | Dependencies=セクション13.3の除外一覧 | Next decision=やってはいけない直しを先に消す
出典行：最後に次の1行をそのまま書く。
出典：Joseph Sugarman『The Adweek Copywriting Handbook』（Wiley、2007年）第8章「The Slippery Slide」と第19章「The Psychological Triggers」。
END OUTPUT SPEC

The eight fields are produced in the block's order: 対象の文章; 入口の確認; 最初の一文; 滑りの穴; 段落のつなぎ; 働いている引き金; 使わない引き金; この案件でやらないこと; and the credit line (出典行) as the output's last element, character-exact.

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

- SC1 入口の要素はすべて、順番に判定したか。ない要素は「なし」や「材料にない」と書いたか。
- SC2 最初の一文をそのまま引用し、短さと読みやすさで判定したか。直し案は材料の事実だけで作ったか。
- SC3 読者が止まれる場所を、文章の順にすべて挙げたか。飛ばした場所はないか。
- SC4 段落のつなぎをすべて確認し、種の案には、その答えが同じ文章の中にあるか。
- SC5 挙げた引き金はすべて、材料の事実か文章の箇所に根拠があるか。事実のない引き金を挙げていないか。
- SC6 使わない引き金を少なくとも2つ、理由とともに書いたか。『Triggers』の30のリストからの引き金を混ぜていないか。
- SC7 この案件でやらないことを、具体的に書いたか。
- SC8 出典行を、最後にそのまま書いたか。
- SC9 平らな説明が、枠組みの出力以上のことを言っていないか。

Each item is answered yes or no against the finished output. Any "no" means the output is repaired before it goes anywhere. The run and its result are recorded with the build, never printed inside an output.

## F5 Exclusions (named; from the Master, section 13.3)

- The 30-trigger list of the book Triggers (1999), and any trigger name or meaning that appears only there: not imported. Where a name appears in both books, only the Handbook's Chapter 19 meaning is used.
- Other persuasion taxonomies of any author, including Cialdini's principles: none is imported, merged, or compared.
- Sales, response, or revenue guarantees for a passed audit: the source claims none and the skill promises none.
- Invented facts in a repair: deadlines, scarcity, testimonials, stories, or numbers the case does not supply are prohibited; this is the framework's most consequential error.
- Fear, guilt, or urgency used to state something untrue.
- Headline or layout redesign as the deliverable: this skill audits and repairs copy flow; it does not design the page.
- Writing new copy from nothing: with no draft there is nothing to audit; the run routes back to drafting and says so.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no full rewrite of the copy, no posting or printing schedule, no tactic or execution brief in front of or instead of the framework's own output. Repairs are given field by field for the holes and the first sentence; assembling the repaired full copy is the owner's step, not an added deliverable.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Order: ① まず3行 first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行: three lines only; at most 2 numbers, each a case fact carried by ②; no evidence tags, trigger IDs, edge IDs, self-check items, or other rule numbers; never claims more than ②.
- ② Framework output: the eight F3 fields in order, then the credit line character-exact as the last element.
- ③ Plain-explanation block: the template's fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim ② does not make, and its next steps are the checks and preparations the framework itself calls for (rereading the copy in reader order, confirming a fact before a repair uses it, checking that a seed's answer exists in the copy), never a tactic, media choice, or implementation plan.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words in its sentence at first use. Trigger names keep the book's English names in ②, with a plain Japanese explanation at first use in ③; no Japanese rendering is presented as an official translation.
- Placeholders: no 〇〇, ××, or unfilled blank survives into any reader layer.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character-exact), F4 (all nine self-check items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7 and the shape gate (prevention pack section G, S1 to S5). The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill. Its answer key is NONE SUPPLIED on the Master's record, because the book contains no author audit of a third party's copy.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[Local]), trigger IDs, edge IDs, self-check item numbers, test IDs, other skills' framework IDs, and builder commentary never appear in reader-facing output (①, ②, ③). Inside ②, triggers are named by their book names, not their IDs.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master section 7 order)

1. Identify the copy: medium, reader, the action it asks for, draft or already public.
2. Judge the entry chain in reader order: each entry element present gets one verdict, does it pull the reader to the first sentence. Absent elements are written as absent.
3. Quote the first sentence exactly. Judge it against the first-sentence rule (short, easy, almost incomplete). If it fails, write the repair from the case facts only.
4. Walk the whole copy in order and list every stopping point, each with its reason and its fact-only repair.
5. Check every paragraph join for a seed of curiosity; where a slow join has none, propose a seed whose answer exists later in the same copy.
6. Select the triggers: from the 31, name those genuinely at work, each with its carrier fact or scene, at most 3 as the main ones; then name at least 2 near triggers rejected, with reasons.
7. Write the case exclusions and close ② with the credit line, character-exact.
Working rules that bind every run:
- Facts govern over claims in the copy. A claim that conflicts with the supplied facts is named as a hole and an honesty failure.
- A repair that needs a missing fact is written as needing that fact, never invented.
- No outcome claim anywhere: nothing in any layer says an audited copy will sell or be read to the end.
- One copy per run. Two copies in one output is a critical error.

## Elements (the Master's section 3 is the record; names carried from the source)

The slide chain: entry elements in reader order (headline, subheadline, photo or drawing, caption, paragraph headings, logo, price, response device, overall layout, the copy itself), then the first sentence, then each sentence and paragraph join, where a seed of curiosity may sit.
The 31 triggers, in the book's order: Feeling of Involvement or Ownership; Honesty; Integrity; Credibility; Value and Proof of Value; Justify the Purchase; Greed; Establish Authority; Satisfaction Conviction; Nature of Product; Nature of Prospect; Current Fads; Timing; Linking; Consistency; Harmonize; Desire to Belong; Desire to Collect; Curiosity; Sense of Urgency; Fear; Instant Gratification; Exclusivity, Rarity or Uniqueness; Simplicity; Human Relationships; Storytelling; Mental Engagement; Guilt; Specificity; Familiarity; Hope.

## Conflicts register (carried from the settled Master; none silently resolved)

- C-1: two Sugarman trigger lists exist (the Handbook's 31 and the Triggers book's 30). This skill is pinned to the Handbook's 31 only; the identification evidence is in the Master's settlement record.
- C-2: the book contains no author audit of a third party's copy and no effectiveness evidence for a passed audit; the Master's answer key is NONE SUPPLIED and every effectiveness claim is HOLD.
- C-3: the credit line and the section 13.1 self-check list are settlement acts (prescribed and derived at settlement), recorded in the Master's settlement record; neither is presented as the author's wording.

## Changelog

- v0.1.0 (2026-12-20): first compiled skill for FW-CN-027, built against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's section 2S block and re-verified by extraction comparison; F4 is the Master's section 13.1 list in full.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-027` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** The slippery slide / すべり台と引き金
- **Subject:** What to say
- **Core question:** Where do people stop reading?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a slide from the headline down to the order with holes where a reader gets off (a red ball falls through the worst one) and an arrow to each repair; then the repaired text on an unbroken slide with short lines that pull the reader on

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
