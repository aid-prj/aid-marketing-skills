---
name: doc-coauthoring
legacy_id: FW-CN-020
version: "0.1.6"
description: "Write a document together with the user in three stages, after Anthropic's doc-coauthoring workflow: gather context, build section by section, test it on a fresh reader. Use for proposals, plans and specifications that others must understand."
---

# Anthropic Doc-Coauthoring Workflow (Anthropic)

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

## F1. Header block

- FW ID: FW-CN-020
- Framework: Anthropic Doc-Coauthoring Workflow. Originator: Anthropic. A three stage guided workflow for co-authoring a document: context gathering; refinement and structure, section by section; reader testing with a fresh-context reader.
- Skill version: v0.1.6 (2026-12-20)
- Master: FW-CN-020 Master v1.0 (settled 2026-12-20). Local only;

## F2. Source pin

- Exact source: Anthropic's doc-coauthoring skill, anthropics/skills repository, skills/doc-coauthoring/SKILL.md, pinned at commit 00756142ab04c82a447693cf373c4e0c554d1005, fetched in full first-hand on 2026-12-20 (SHA-256 2e47d78846faeea4a56e9809c52700087a15a2155a3f293a3efbaded81398ef4; identical at main and at the prior hold's pin, verified by diff). Full record: source-gate.md in this folder. Local copy: source-skill-fetched.md.
- Where a record or local copy named above is not in this folder, open the pinned public source at the commit given and work from that.
- Evidence labels: [A] the pinned supplied document, here the fetched source; [C] an author's documented case; [I] interpretation; [P] named practitioner material; [Local] a local design choice.
- Absent evidence is written "not supplied" in working notes and 「未確認」 or 「未実施」 inside reader outputs, never filled in.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 文書の行：文書の種類、主な読み手、読み手に起こしたい変化、決める人の名前を書く。
2. 集めた材料：最初に聞いた5つのこと（文書の種類、主な読み手、起こしたい変化、型や決まった形、その他の条件）への答えと、利用者が出した材料の要点を書く。まだ分かっていないことを名前で挙げる。
3. 矛盾と未確認：利用者が出した材料の中に食い違いがあれば、両方をそのまま書き、どちらかに決めずに残す。決めるのは利用者であると書く。食い違いがなければ「食い違いなし」と書く。
4. 構成：合意した節を順番にすべて挙げ、最初に手をつける節（分からないことがいちばん多い節）と、その理由を書く。要約の節は最後に置く。
5. 節ごとの作業記録：節ごとに、確認の質問をしたこと、案を出した数、残す・外す・合わせるの利用者の判断、足りないものの確認、草稿の状態、直しの回数を書く。終わっていない節は「未完了」と書く。
6. やらないこと：この進め方でやらないことを名前で挙げる。少なくとも、材料を集める前に書き始めること、食い違いを黙ってどちらかに決めること、文書全体を作り直して見せること（直しは部分ごとにすること）、の3つは毎回挙げる。
7. 読者テスト：新しい読み手（この文書作りの話を知らない読み手）による確認について、予想した読み手の質問、合っていた点と間違っていた点、曖昧な点・前提にしている知識・食い違いの確認結果、直して戻った節を書く。まだ行っていない場合は「読者テストは未実施」と書き、合格したとは書かない。
8. 出典行：最後に次の行をそのまま置く。
Credit: Library maintainers.
END OUTPUT SPEC

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order ① まず3行 box, ② the framework output exactly as specified above, ③ plain-explanation block. The plain layers are a chartered explanatory layer of the slide template, not the Master's framework content, and they claim no more than ②. Limits: at most 2 numbers in ①, at most 3 in ③; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in ① and ③; the plain block's next steps are only observations, checks, and evidence gathering the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 8 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- Freeform drafting presented as this workflow's output. If the user chooses freeform, no workflow output is produced.
- Resolving, averaging, or quietly dropping a contradiction in the user's supplied facts.
- Drafting any section before Stage 1's exit condition is met.
- Reprinting the whole document as a refinement step; refinement is by surgical, per section edits.
- Claiming, implying, or recording a reader test pass when the fresh-context test was not run.
- Presenting the method's reader testing (E8) as this project's simulated reader test, or the reverse.
- Any other framework's method (no brainstorming taxonomy, no copy formula, no scoring rubric) imported into the workflow.
- Deciding the document's own business question in the user's place.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Offer the workflow with its three stages and record the user's choice. If declined, work freeform and produce no workflow output.
2. Ask the five meta-context questions. Invite the info dump. Track what is learned, what is unclear, and every contradiction with both sides.
3. Ask 5 to 10 clarifying questions from the gaps. Check the Stage 1 exit condition; if it is not met, stay in Stage 1.
4. Agree the structure, or suggest 3 to 5 sections and mark them proposed. Create the scaffold with placeholders. Start with the section with the most unknowns; summaries last.
5. Per section, run the full cycle: clarifying questions, brainstorming, curation by the user, gap check, drafting, iterative refinement by surgical edits. Hold any section at the point an open contradiction affects it.
6. At 80 percent or more done, run the whole document review: flow and consistency, redundancy or contradictions, slop, sentence weight.
7. Run the method's reader testing where a fresh-context reader is available; otherwise record it as not run and hand the user the manual fresh conversation route. Loop every finding back to refinement.
8. Assemble the output in the F3 order. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Offer and choice (E1). Meta-context questions, five (E2). Info dumping with contradiction holding (E3). Clarifying questions and the Stage 1 exit condition (E4). Structure and scaffold, most unknowns first, summary last (E5). Per section cycle: questions, brainstorm, curation, gap check, draft, refine (E6). Whole document review at 80 percent (E7). Fresh-context reader testing with a fix loop (E8).

## Conflicts register

- C-1: contradictions in the user's supplied facts are held open by rule. No run resolves one; the user's decision, in the user's own terms, is the only thing that closes one.
- C-2: the method's reader testing (E8) and this project's simulated reader test are different things and are never recorded as each other.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record from the pinned source.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

Fix note, 2026-12-21 (fidelity fix lane 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-CN-020` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-CN-020` in the 249-framework slide index (A way of working on a document. The result is the document). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content.
3. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
