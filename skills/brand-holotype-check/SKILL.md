---
name: brand-holotype-check
legacy_id: MT-012
version: "0.1.8"
description: "Check an existing brand definition on the eight elements of 音部大輔's Brand Holotype Model and list what to mend. Use to review a finished definition. To write one, use brand-holotype."
---

# Brand Holotype Model 8-element check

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

- Framework: MT-012, Brand Holotype Model 8-element check (method). The check companion to brand-holotype-check Brand Holotype Model.
- Author credit: Brand Holotype Model is by 音部大輔 (Daisuke Otobe). The element definitions follow the settled brand-holotype-check Master.
- Skill version: v0.1.8 (2026-12-20).
Master version: v1.0.
- Job: given a drafted set of eight Brand Holotype Model elements for one brand, check each element against its definition, check the causal fit and contradictions between elements, and return a verdict per element plus a fix list. This skill checks a draft. It does not author one.

## F2 Source pin and evidence discipline

- Source pin: 「Brand Holotype & Perception Flow Operating Framework」, native operating framework file, references/originals/native/brand_holotype_perception_flow_framework.md. Operative sections for this skill: section 1 (the eight elements, §1.1 to §1.8), section 2 (coherence and the stable layer), section 9 (terminology), section 10 (output structure), section 11 (quality checks).
- Element ground truth: the settled brand-holotype-check Master and skill v1.8.1 govern what each element must hold. This skill's Master (MT-012 Master v1.0) governs the check.
- The skill that defines the eight elements in this library is `brand-holotype`. Read the element definitions in its current version before checking, and use them where an older version or a file outside the repository is named here.
- Evidence labels: [A] pinned source, [C] author case, [I] interpretation, [P] named practitioner material, [Local] local design choice. Labels live in builder records, never in reader-facing output.
- Absent evidence is written 未確認 or 欠落, never filled in. No numeric score exists in the source; none is produced.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, §2S)

BEGIN OUTPUT SPEC
出力は次の順で出す。① まず3行、③ 平らな説明、② 詳しい点検結果。

① まず3行: 判定を一文で言い、今週直すことを一つ書き、今日決めることがあればそれを書く。

③ 平らな説明: 結論、なぜ、次にやること (3つまで)、スタッフへの伝え方の順で書く。②が言っていないことを言わない。

② 詳しい点検結果は、次の5つの部分をこの順で持つ。

1. 判定のまとめ: 全体の判定を「使える」「直せば使える」「まだ使えない」のどれか一つで書き、要素ごとの判定の数を添える。
2. 要素ごとの点検: 大義、市場・競合、ターゲット消費者、ベネフィット（便益）、機能・性能、エクイティ、パーソナリティ（人格）、アイコンの順で、各要素について (a) 書かれていること、(b) 定義に合っているか、(c) 根拠があるか未確認か、(d) 判定 (よい、直す、未確認のまま残す) を書く。
3. 要素のあいだの点検: 市場・競合とターゲット消費者とベネフィットと機能・性能のつながり、ベネフィットと機能・性能の対 (「I can X because Y enables it.」の形で書けるか)、大義が外向きか、エクイティの現在と目標が分かれているか、パーソナリティがターゲット消費者とベネフィットから導かれているか、アイコンが継続性の資産か、安定層 (大義、エクイティ、パーソナリティ、アイコン) と施策や案の矛盾がないか、を点検し、矛盾があれば要素名を挙げて書く。
4. 直すことの一覧: 影響の大きい順に、各項目で要素名、問題、直すために必要な証拠または書き直しを書く。
5. 決めること: 店や会社の側が決めることと、未確認のまま残すことを分けて書く。

最後に次の出典行をそのまま置く。
出典：Brand Holotype Model（音部大輔）の8要素にもとづく点検。要素の定義は「Brand Holotype & Perception Flow Operating Framework」第1節による。
END OUTPUT SPEC

## F4 Mandatory self-check list (verbatim from the Master, §13.1; run at the end of every output, recorded with the build, never shown in the output)

1. All eight elements were checked in source order, none skipped, none added.
2. Every element's evidence state is recorded; nothing not supplied was written as fact.
3. The Benefit was tested as consumer-side value; any product-action wording was flagged, not passed.
4. The Benefit and Function / Performance pair was tested in the 「I can X because Y enables it.」 form, or recorded as untestable with the reason.
5. Equity's current side and wanted side were kept separate.
6. Personality was tested for derivation from Target Consumer and Benefit, not for attractive wording.
7. Cross-element contradictions were checked, including any campaign or growth idea against the stable layer (Purpose, Equity, Personality, Icons).
8. No excluded material (Perception Flow design, objective setting, channel selection, numeric scoring, design production) appears in the output.
9. The reader layers (① and ③) claim nothing the framework output (②) does not state, and every hard term in them is explained in its sentence.

## F5 Exclusions (named; from the Master, §13.3)

- Perception Flow design and its seven stages: a separate method; never produced here.
- Objective discovery and the 「Increase X by Y within Z months」 form: separate methods; not part of this check.
- Channel selection (Reach × Efficiency × Effectiveness): separate method; not part of this check.
- Authoring or silently repairing the eight elements: the check judges the draft as written; candidate rewrites live only in the fix list, marked as candidates.
- Numeric scoring, ranking or grading of elements: the source supplies no scale.
- Logo, design or copy production: downstream craft work, not a check.
- Any other author's brand model or taxonomy: not imported; the eight elements and their definitions are the whole frame.

## F6 No additions rule

The skill produces only the output in F3. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the check output. Candidate rewrites appear only inside the fix list (② part 4), marked as candidates.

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

## F8 Reader layers (fixed shape; Master §15 and §16)

Order in every output: ① まず3行 box first, then ② the full check output, unchanged in substance, then ③ the plain-explanation block. Limits on ① and ③: at most 2 numbers in ①, at most 3 in ③, only numbers the point needs; at most 3 jargon terms, each explained in everyday words at first use, then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks or hand-off fields in ① and ③. ① and ③ never state more certainty than ②. The plain block ends the output's reader-facing explanation with 結論, なぜ, 次にやること (3つまで, each naming who, when, what, effort and money, and staying inside the check's own scope: observations, checks and evidence gathering), スタッフへの伝え方. The first next step uses only what the reader already has.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, and the result is recorded with the build. The F4 self-check runs at the end of every output; its result is recorded with the build records and never appears in the output. A failed or unrun gate never reaches a judge.
- Dual-mode terminal output gate (UX-LIB-01): default output inside multi-stage chains and text-only runtimes is a clean, copy-pasteable Japanese Markdown memo/table ready for corporate ringi or slides; an optional PNG visual summary card is rendered and visually verified (readable text, zero clipping/overlap, white background #FFFFFF, #111111 text, single #C62128 red accent) when explicitly requested by the user or at final chain exit in a rendering-capable runtime. Never abort a text-only run because PNG rendering is unavailable.

## F10 Test hooks

The Master's §14 test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs (beyond the F1 header's naming of brand-holotype-check as this method's companion), and builder commentary never appear in reader-facing output. In outputs, the framework under check is named only inside the prescribed credit line.

## F12 Custody

Every change is a new version saved as a new file and a new Doc beside the old. A new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master §7)

1. Collect the draft eight elements exactly as written, plus the facts supplied with them. Anything not supplied is not supplied.
2. For each element in source order (大義, 市場・競合, ターゲット消費者, ベネフィット, 機能・性能, エクイティ, パーソナリティ, アイコン): record what is written, test it against the definition test below, record the evidence state, and give the verdict (よい, 直す, 未確認のまま残す).
3. Run the cross-element checks of F3 part 3 using the Master's edges. An edge whose one side is 未確認 is recorded as untestable, with the reason, not as failed and not as passed.
4. Write the fix list in impact order. Contradictions and definition failures outrank wording weaknesses.
5. Give the overall verdict by the Master's rule: まだ使えない when any element fails its definition test or a contradiction stands; 直せば使える when the failures are named and fixable without new strategy decisions; 使える when every element passes or is honestly 未確認 with no contradiction. If fewer than eight elements are supplied, record each missing one as 欠落 and cap the verdict at 直せば使える.
6. Close with the decisions left to the business, the items held as 未確認, and the prescribed credit line.

## Definition tests (brief; the Master's §3 is the record)

- 大義: outward role toward society, visible in long-term choices, constraints, sacrifices, investments. A slogan with no choices behind it fails. Values or inner essence in this box is a confusion.
- 市場・競合: named as where incremental sales come from (the Source of Business). Rivals, another category, substitute behaviour, postponement and non-consumption all qualify. A category name alone fails.
- ターゲット消費者: need, social role, identity project, related behaviour and wanted result first; demographics afterwards, for sizing only. Demographics alone do not pass.
- ベネフィット: value arising in the consumer (gets, feels, becomes, achieves, expresses, is enabled to do). If the sentence's subject is the product, it belongs to 機能・性能 and is flagged.
- 機能・性能: the capability that enables the Benefit, with a meaningful difference and a reason to believe against the chosen Source of Business. An unlinked feature list is flagged item by item.
- エクイティ: associations already in consumers' memory, with what they enable. Current and wanted are recorded separately; an unresearched current side stays 未確認.
- パーソナリティ: derived from Target Consumer plus Benefit plus the relationship needed for trust. Free-standing attractive adjectives are flagged.
- アイコン: continuity assets. Test question: if this changed greatly, would customers still experience the same brand. New proposals are candidates (仮), not settled Icons.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`brand-holotype-lock.md`):** Upon a passing check, confirm and save `brand-holotype-lock.md` as the canonical Markdown twin beside the rendered Brand Holotype Model PNG in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `brand-holotype-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `brand-holotype-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `brand-holotype-lock.md` changes, show the user the existing dependent canonical outputs (`pfm-lock.md`, `brand-voice-lock.md`, `content-type-optimizer`, and `social-execution-packet-spec`), ask which ones to cascade-update now, apply dated versioned updates to approved docs, and mark every deferred dependent doc `STALE (upstream brand-holotype-lock.md changed YYYY-MM-DD)`.

## Changelog


- v0.1.7 (2026-12-29): Added Canonical Living-Doc Exit Save (`brand-holotype-lock.md`) and Load -> Detect Delta -> Versioned Update contract with upstream-change cascade and STALE marker rule.
- v0.1.5 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
- v0.1.0, 2026-12-20: first build from MT-012 Master v1.0, under the prevention pack (F rules, section F plain-layer rules, section G shape gate, F4 amendment).

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order. No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and added the PNG image terminal gate (superseded by UX-LIB-01 Dual-Mode Output) (historically enforced PNG terminal gate; superseded by UX-LIB-01 Dual-Mode Output); added terminal PNG gate check to self-check.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `brand-holotype-check` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
