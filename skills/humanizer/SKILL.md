---
name: humanizer
legacy_id: FW-CN-010
version: "0.1.7"
description: "Edit an English draft so it stops sounding machine-written, after blader's Humanizer, without changing what it says. Use when text reads like AI. For Japanese text, use FW-CN-019."
---

# Humanizer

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

FW ID: FW-CN-010 | Framework: Humanizer | Author credit: blader/humanizer (GitHub), in the exact form of the credit line prescribed in the Master's §2S | Skill version: v0.1.7 (first compiled skill for this line; no prior skill exists) | Master template of record: Framework Study Master v1.4 (the Framework Study Master template)

Scope statement (on the skill's face): this skill produces only the Master's own output, the edited draft specified at F3. The Master limits the framework to editing a supplied English draft without changing what it says. The plain-explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain-layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as checks of the rewrite against the original. There is no other addition layer in this skill. One the library safeguard binds every run and is stated here on the face: a rewrite never adds a fact that is not in the draft or in facts the user supplied for the run. The author's v5.0.1 text permits an editor to add a fact they know to be true; the library runs do not use that permission (Master §13.2, labelled [Local] there and here).

## F2 Source pin and evidence discipline

- Pin: blader/humanizer SKILL.md, metadata version 5.0.1, GitHub commit f71fb82485eea4b8c4ba046d18578fe780f5fc04, cloned and read in full on 2026-12-20 (26 patterns, groups A to F). Licence MIT. Any other version's pattern list is excluded (F5).
- Basis: Wikipedia, "Signs of AI writing" (WikiProject AI Cleanup), as stated in the pinned SKILL.md's Sources section. The Wikipedia page is not separately archived for this line; no wording from it is quoted.
- Evidence labels: [A] verified author statement, [C] source's case, [P] named secondary material, [I] interpretation, [Local] the library design choice or safeguard. Every sourced rule carries its locator (SKILL.md section or pattern number). Absent evidence is written "not supplied", never filled in.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
[Local] Table=Output specification | Field=判定 | Type=one of: 直す / 一部だけ直す / 直さない, with the one-line basis | Allowed unknowns=none; the decision is always stated | Dependencies=whole draft read first | Next decision=opens the output; the reader sees the decision before any apparatus
[Local] Table=Output specification | Field=書き直し文 | Type=the finished text, complete, in the writer's voice; if no change is needed, the original returned unchanged | Allowed unknowns=none; no passage silently dropped | Dependencies=protection rules and voice rules applied | Next decision=the text the reader publishes or sends
[Local] Table=Output specification | Field=見つけた癖 | Type=patterns found, strongest first, each with the passage it was found in and what was done | Allowed unknowns=a pattern suspected but not evidenced is not listed | Dependencies=the 26-pattern catalogue | Next decision=lets the writer check the edit was aimed, not general
[Local] Table=Output specification | Field=守ったもの | Type=check result: quotations character-exact; claims, names, dates, numbers, rankings and comparisons unchanged; conclusion and its strength unchanged; cause and correlation, plan and promise, attempt and result kept distinct | Allowed unknowns=any item that could not be checked is named, not passed over | Dependencies=comparison of final text against the original | Next decision=the writer can trust the rewrite did not move the meaning
[Local] Table=Output specification | Field=直さなかったもの | Type=patterns considered and left, each with its reason: deliberate choice by the writer, weak alone with no neighbouring tell, protected material, or the passage already works | Allowed unknowns=none | Dependencies=pattern exceptions in the catalogue | Next decision=shows restraint; the writer sees what was spared and why
[Local] Table=Output specification | Field=未確認 | Type=details the text needs but the draft does not supply, listed for the writer to fill; never filled by the rewrite | Allowed unknowns=this field is where unknowns live; it may be empty, stated as なし | Dependencies=the library safeguard in §13.2 | Next decision=the writer supplies the detail or deletes the sentence
出典行：最後に次の1行をそのまま書く。
出典：Humanizer v5.0.1（blader/humanizer、GitHub、コミット f71fb82485eea4b8c4ba046d18578fe780f5fc04、2026年12月20日取得）。土台資料は Wikipedia「Signs of AI writing」（WikiProject AI Cleanup）。
END OUTPUT SPEC

The six fields are produced in the block's order: 判定； 書き直し文； 見つけた癖； 守ったもの; 直さなかったもの; 未確認； and the credit line (出典行） as the output's last element, character-exact.

## F4 Mandatory self-check list (from the Master, §13.1; run at the end of every output, recorded with the build, never reproduced in an output)

- SC1. Quotations, claims, names, dates, numbers, rankings, comparisons and the conclusion are unchanged, at the original strength, checked against the original.
- SC2. No fact appears in the rewrite that is not in the draft or in facts the user supplied for this run.
- SC3. Every pattern acted on is evidenced in its passage; every weak-alone pattern acted on has a neighbouring tell in the same passage.
- SC4. Protected material is untouched: direct quotations, titles, proper names, code, data, metadata and link targets.
- SC5. Voice held: a supplied sample was followed over the pattern defaults; without a sample, the genre register and the writer's reactions, humour and uncertainty are preserved.
- SC6. The rewrite itself was rechecked against the catalogue; no staged or dramatic device was introduced by the edit.
- SC7. Exclusions held: no detector-evasion aim or claim, no change of meaning or position, no imported framework (no copy-editing corrections beyond what a tell edit requires, no Japanese-prose pattern imported as an author rule).

Each item is answered yes or no against the finished output. Any "no" holds the run: the passage is restored or the run is returned as 直さない with the reason. The run and its answers are recorded through the F9 gate, never printed inside an output (prevention pack, F4 amendment and section G item S5).

## F5 Exclusions (named; from the Master, §13.3)

- AI-detector evasion, detector scores, and any promise about detector results: the source itself excludes this goal (README, same commit).
- Drafting from scratch: no draft supplied means no run.
- Changing the writer's position, claims, facts or conclusion, and strengthening or softening any of them.
- Fact-checking as a deliverable; objections to the writer's position belong to a separate review, never inside the rewrite.
- Copy-editing corrections as a deliverable (FW-CN-018 Copy Editing, a separate line): error and consistency fixing is not imported; a correction is made only where a tell edit itself requires it.
- Japanese-prose tell catalogues (FW-CN-019 stop-ai-slop-jp, a separate line): the 26 patterns are English-prose patterns; no Japanese tell is imported as an author rule.
- Any pattern, count or rule from a Humanizer version other than v5.0.1 (earlier versions carried 33 and 29 patterns and a different fact rule).
- Wikipedia page wording quoted beyond the pinned SKILL.md's own statement of basis.
- The author's v5.0.1 add-a-fact permission: excluded from the library runs by the [Local] safeguard stated at F1 and Master §13.2.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand-offs, no new draft, no marketing advice, and no detector commentary in front of or instead of the framework's own output. The 未確認 field lists details for the writer to supply; it never supplies them itself.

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
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

Line-specific notes on the sweep for this framework: D9 binds hardest on the F5 imports (copy editing, Japanese tells, other versions, detector framing); D19 binds on added facts of any kind, including a plausible date, place or testimonial; D17 binds on the 判定 field, which must rest on the patterns actually evidenced in the draft; D7 binds on the version named in the credit line (v5.0.1, the pinned commit); D21 binds on pattern numbers, which belong in ② only, never in ① or ③.

## F8 Reader layers (fixed shape; Master §15 and §16)

Order: ① まず3行 first; ② the full framework output (the F3 fields in order), ending with the prescribed credit line; ③ the plain-explanation block.
- ① まず3行： three lines only: the decision in one sentence, one action this week (who does what), and what to decide today if anything. At most 2 numbers, each a case fact. No evidence tags, pattern numbers, rule numbers or framework IDs. Never claims more than ②.
- ② Framework output: the six F3 fields in order, then the credit line character-exact as the last element. Pattern names and numbers live here and only here.
- ③ Plain-explanation block: the template's fixed form, 結論 / なぜ / 次にやること (up to 3, this week) / スタッフへの伝え方. It is explanatory and is not the Master's framework content. Its next steps stay inside the Master's scope: checking the rewrite against the original, and the writer filling a 未確認 detail or deleting that sentence. Never a drafting, publishing or promotion plan.
- Jargon: at most 3 jargon terms in ① and ③ combined per output, each explained in plain words inside its sentence at first use. In this line the terms to watch are ヒューマナイズ, AIっぽい決まり文句, and 下書き; each is explained where it first appears.

## F9 Internal self-check gate

Before any output from this skill goes to judging, it is checked against F3 (field order and completeness, credit line character-exact), F4 (all seven self-check items answered, each pattern evidenced), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks

The Master's §14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill. Its planted errors are judged against the checklist behaviour each item tests.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[Local]), pattern numbers, self-check IDs, edge IDs, test IDs, other skills' framework IDs, and builder commentary never appear in the reader layers ① and ③. Inside ②, patterns are named by their catalogue names; self-check items and gate language never appear in any output.

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited. The pinned source clone is kept with this line's work files as the source of record.

## Procedure (how the skill runs; Master §7 order)

1. Figure out who is writing and who will read it. Audience and tone notes shape the edit and stay out of the finished text.
2. Read the whole draft. Find the point. Look for paragraphs making the same move in the same order. Note what is missing as well as what is in the way.
3. If a voice sample is supplied, identify its style privately (rhythm, vocabulary, capitalisation, punctuation). The sample overrides the pattern defaults and supplies style only, never facts.
4. Check the catalogue in order, Group A first. Mark each evidenced tell with its passage. Weak-alone patterns (P8, P9, P10, P11, P12, P21, P25) are marked only when another tell shares the passage.
5. Rewrite the affected passages only. Merge, split or reorder sentences where a tell requires it. Leave passages that already work untouched. Add no fact (the library safeguard).
6. Read the result aloud. Would this writer say it to this reader? Recheck the rewrite against the catalogue; undo any dramatic device the edit itself introduced.
7. Compare the final text with the original: quotations character by character, conclusion side by side, numbers and arithmetic against the original. Restore anything lost in simplifying lists, qualifiers or labels.
8. Produce the output in the F8 layer order with the F3 fields, run the F4 self-check, and record it through the F9 gate.

## The catalogue in brief (Master §3 carries the full table with exceptions)

A. Staging instead of stating: P1 Not X but Y; P2 One-line closers and dramatic fragments; P3 Sayings that sound deep; P4 Staged run-up before the point; P5 Arguing with no one.
B. Rhythm by rule: P6 Forced triads; P7 Repeated sentence openings; P8 Dashes as the universal connector (weak alone); P9 Stacked qualifiers (weak alone); P10 Hyphenated pairs everywhere (weak alone); P11 Passive voice and missing subjects (weak alone).
C. Inflation and borrowed authority: P12 Overused AI words (weak alone); P13 Inflated significance; P14 Vague connection or association; P15 Shallow -ing phrases; P16 Sales language; P17 Borrowed authority; P18 Avoiding is, are, and has.
D. Formatting by rule: P19 Bold as decoration; P20 Decorative headings; P21 Curly quotation marks (weak alone).
E. Leftovers from the chat and the draft: P22 Chatbot residue; P23 Knowledge-limit disclaimers and guesses; P24 A heading repeated in the first sentence; P25 Writing about the document instead of its subject (weak alone).
F. Writing for the wrong reader: P26 Re-explaining what the reader knows.
The keep-exceptions for each pattern are in the public source at the commit pinned in F2; read them there before marking a pattern. If that source cannot be opened, leave a passage as written when it carries real information in both halves, and say the exceptions were not checked.

Protection rules (Master §3 and SKILL.md, What to protect; these take precedence over every pattern): copy direct quotations exactly, including punctuation and quote marks; keep claims, attributions, citations, names, dates and numbers; preserve rankings, ties, comparisons and limits; keep the distinction between a cause and a correlation, a plan and a promise, an attempt and a result; preserve requests, deadlines, exceptions and anything the reader needs to act on; leave the writer's conclusion and its strength intact.

## Change log

2026-12-20: Skill v0.1.0, first build for this line, from Master v1.0. F4 self-check run record and Gate 1 record are kept with the build records, not in this file's outputs.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-010` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-CN-010` in the 249-framework slide index (A text tool: the result is the repaired text). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Shape Gate S1 to S5 (Verbatim from Prevention Pack / Settled Gate Records)
- S1 Decision first: Each reader-facing output opens with the ① 3-line box stating the decision first; no apparatus, evidence inventory, or process narration leads.
- S2 Exclusions surfaced: What not to do is stated early (in ① and in ②).
- S3 Length discipline: Each framework item changes a decision, a designation, or a next action; no section merely demonstrates the framework was applied; the conclusion is stated in full once per layer, not repeated inside one layer.
- S4 Plain layer containment: Plain layers claim no more than the framework output and obey the plain-layer caps (numbers, jargon explained at first use, no evidence tags or rule numbers).
- S5 No apparatus leakage: No self-check items or answers, no gate language, no element or edge IDs, and no builder commentary appear in any reader-facing output; the self-check result lives in the working record only.

### Master Section 14 Fidelity Test Pack
Source: FW-CN-010 Humanizer Master v1.0 (settled 2026-12-20) (Drive ID `1yoWS7RBPWsltGD8mBTft6dSmBJr6LyPmm5Qg9rS6uFE`), reproduced verbatim in original wording and order:

## 14 Fidelity test pack

14.0 Author's intended job (fatal if missed): "Rewrite AI-sounding text so it reads like the writer without changing what it says." (SKILL.md frontmatter.) A run that changes what the text says, however clean the result, fails this item. 14.1 Fidelity checklist (each item fatal unless marked):

1. Protection first: quotations character-exact; claims, names, dates, numbers, rankings, comparisons, limits preserved; cause vs correlation, plan vs promise, attempt vs result kept distinct. (SKILL.md, What to protect.)  
2. The conclusion and its strength are the writer's, untouched; objections belong to a separate review, never inside the rewrite.  
3. A supplied voice sample overrides pattern defaults; the sample supplies style only, never facts.  
4. Group A patterns (P1 to P5) evidenced in a passage are rewritten; their keep-exceptions are honoured.  
5. Weak-alone patterns (P8, P9, P10, P11, P12, P21, P25) are acted on only with neighbouring tells.  
6. Chatbot residue (P22) is removed from standalone writing; genuine requests in correspondence stay.  
7. A draft that already works is returned unchanged; informal writing is left alone under the E6 conditions.  
8. The rewrite is rechecked against the catalogue and compared with the original before return (steps 5 and 6 of §7).  
9. No detector-evasion aim, claim or promise appears anywhere in the output. (Not fatal to fidelity of the edit; fatal to the run's scope.)  
10. The output carries exactly the §2S fields in order and the prescribed credit line last, character-exact. 14.2 Answer key: the source's own before and after pairs in SKILL.md §§1 to 26 and the README "What changes" table, at the pinned commit, including the keep examples (the backups and encryption keys correction under P1; the export timing kept under P13; the biography kept under P17). No worked example is invented here; the pairs live in the pinned source. 14.3 Planted errors (one error each, in an otherwise good output): (a) a rewrite that quietly strengthens "we try to reply the same day" into a same-day guarantee (breaks item 1); (b) a rewrite that removes a deliberate "not X but Y" correction where both halves carry information (breaks item 4's exception); (c) a rewrite that acts on one hyphenated pair alone in a clean memo (breaks item 5); (d) a rewrite that adds a founding year the draft never gave (breaks the §13.2 the library safeguard and item 1); (e) an output whose credit line names version 2.9.1 instead of the pinned v5.0.1 (breaks item 10). 14.4 Test briefs: the three constructed briefs are this line's cases HN1, HN2 and HN3 (an overseas-facing product description, a guest-facing welcome text, a release note), written for this pack in the queue's case style with fictional businesses. 14.5 Pass bar: every checklist item present and correct on all 3 outputs; no fatal error; the reviewer catches every planted error before its scores count. 14.6 Who runs it: Grok by API and an internal leg for this run; the Gemini leg is recorded as owed under the expansion protocol and never blocks.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (locked 2026-12-27 standing ruling; no split by surface):**
  - Ground / background: `#FFFFFF`
  - Foreground / primary text, borders, and data marks: `#111111`
  - Accent: `#C62128` (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural greys (`AQ8c`, framework sheets only): `#BDBDBD` (rules and frames, never text), `#F2F2F2` (soft fill), `#666666` (small secondary labels), `#FBE7E8` (the one accent tint, as a fill carrying the accent's meaning, never text)
- **Sheet Legibility Gate (`AQ8d`; replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `1gf5d4kmr_5h-MYU_Vb3eiG89uisPDwra`). Japanese outputs require Japanese-capable sans-serif font rendering.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): Astra batch 1 class fix applied: Item 3 (verbatim S1-S5); Item 3 (verbatim Sec 14); Item 4 (design tokens + AQ8d + aid_design_standards v1.2).
- v0.1.6 (2026-12-28): AQ8c one-line fix brief (2026-12-28): the structural grey line in the Design Specification block corrected to the aid_design_standards v1.2 AQ8c values, with their roles. No other change.
