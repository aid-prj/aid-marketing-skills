---
name: plain-language-translator
legacy_id: FW-DM-025
version: "0.2.1"
description: "Turn one finished framework result into plain words: conclusion, why, what to do next and how to tell staff. Use when an analysis is right but the reader does not know marketing terms. It adds nothing to the result."
---

# Plain-Language Translator Layer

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

## Objective and Test (STAC)

- **Specific:** Translate one finished marketing framework output into plain, everyday language (conclusion, why, what to do next, and how to tell staff) under the five-field F3 contract without adding, distorting, or replacing any part of the underlying framework result.
- **Testable:** Output passes when (1) all five F3 fields appear in plain language free of unexplained marketing or technical jargon, (2) zero new claims, recommendations, or numbers are added beyond the supplied framework output, (3) every absent source fact is labeled `not supplied`, and (4) missing or unfinished source framework output triggers `HOLD` rather than inventing an analysis.
- **Achievable:** Pure translation layer executable directly on any single completed framework output.
- **Consistent:** Preserves every existing F1-F12 rule, Visual Summary Card PNG gate, and Delivered-Sheet Gate verbatim.

## Primary Frameworks

1. **Federal Plain Language Guidelines** - U.S. Plain Language Action and Information Network (PLAIN), *Federal Plain Language Guidelines*, plainlanguage.gov, 2011. *Governs:* active voice, everyday words, short sentences, and stripping unexplained jargon while preserving exact meaning.
2. **Six Rules of Clear Prose** - George Orwell, "Politics and the English Language", *Horizon*, 1946. *Governs:* cutting stale buzzwords and pretentious compounds in favor of concrete, honest phrasing.
3. **Scannable Reader Comprehension** - Jakob Nielsen, "How Users Read on the Web", *Nielsen Norman Group*, 1997. *Governs:* front-loading the conclusion and structuring next steps so non-specialist staff can act immediately.
4. **When Not to Use:** Do not use to perform a new marketing analysis or add recommendations absent from the source framework output (if no finished framework output is supplied, issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **PLAIN Federal Plain Language Gate**: Audit all five F3 fields for active voice, everyday words, and sentence length. PASS: 0 unexplained marketing/technical acronyms (e.g., bare CEP, CAC, RFP, LTV without plain explanation) and average sentence length <= 25 English words (<= 60 Japanese chars); FAIL: >= 1 unexplained acronym or dense multi-clause sentence > 40 words / > 100 Japanese chars. Library operating threshold (not from PLAIN): the <= 60 and > 100 Japanese-character caps and the > 40-word cap are library limits; PLAIN advises short sentences without these caps.
2. **Orwell Six Rules Prose Gate**: Scan the translated output for stale buzzwords, pretentious compounds, and passive evasion. PASS: 0 buzzword fillers ('synergy', 'paradigm', 'leverage', '喫緊の課題', '一助となる') and 0 new claims added beyond the source framework; FAIL: >= 1 buzzword cliché or any added claim not in the source. Library operating threshold (not from Orwell): the >= 1 buzzword trigger is a library rule, not a count stated by Orwell.
3. **Nielsen Scannable Comprehension Gate**: Check whether non-specialist staff can read the conclusion and first action in <= 10 seconds. PASS: Conclusion stated in line 1 (<= 2 sentences) and next actions numbered with who + what; FAIL: conclusion buried below background prose. Library operating threshold (not from Nielsen): the <= 10 seconds and <= 2 sentences limits are library scan limits, not figures stated by Nielsen.

## F1 Header block
FW ID: FW-DM-025 | Framework: Plain-Language Translator Layer (shared output skill) | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.2.1 | Master: FW-DM-025 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the five-field plain result at F3, from one finished framework output. The plain result is this skill's own chartered deliverable: it is not any framework's content, nothing in it is presented as a framework's content, and it never distorts, replaces, or adds to the framework output it translates.

## F2 Source pin
Pin: library original. Basis is the project's own plain-explanation layer standard (template v1.3 layer applied across the catalogue on 2026-12-19; settled rules in template v1.4 sections 15 to 17, prevention pack sections E and F, and the plain blocks of passed skills), plus content plan v9 section 4.3 for the staffer shape. Labels: [Local] local design throughout. Absent evidence: "not supplied". No external author is claimed.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. 結論: the framework output's own conclusion in one sentence, in everyday Japanese, with the same certainty as the framework output. If the framework output marks its conclusion provisional, unconfirmed, or open, Field 1 carries that openness in plain words and never upgrades it to a settled decision.
Field 2. なぜ: two to three sentences giving only the reasons the framework output itself gives, in the framework output's own order of weight. No cause, fact, or number that the framework output does not state may be added. Numbers carried into this field are copied exactly from the framework output, at most three numbers in Fields 1 to 4 combined, and a table in the framework output is rendered as its one or two decision-changing rows in plain sentences, never as a copied table and never with a row the framework output does not contain.
Field 3. 次にやること: up to three actions for this week, each naming who, when, what, and the effort and money where the framework output supplies them. Every action is an observation, a check, or an evidence-gathering step that the framework output itself calls for, or a step the framework output itself names. No strategic selection, investment decision, or implementation plan the framework output does not contain may be introduced. Where the framework output leaves a decision open to the owner or reader, this field names that decision as that person's decision and gates later steps on it, without deciding it or steering it past the framework output's own conclusion. Where who or when is not in the framework output, the item is marked 【要確認】 rather than filled in.
Field 4. スタッフへの伝え方: two to three sentences the reader can say as is. For an owner reader, the wording is for staff and family: what was found, what happens next, and what does not change yet. For a staffer reader, the wording takes the upward and internal-explanation shape: what the framework output says, what it means for the current plan, and the words for gaining the boss's agreement or for pushing back on an outside proposal, using only claims the framework output contains.
Field 5. 足りない点の知らせ: every point the plain reader needs that the framework output leaves ambiguous, missing, or in unexplained jargon with no honest plain replacement, listed plainly as a gap to be settled in the framework output, each with what is missing and who must supply it. A gap is flagged here, never filled in Fields 1 to 4. If there is no such gap, this field states なし.
Jargon rule for Fields 1 to 4: at most three framework terms, each replaced by a plain word or explained in everyday words in the same sentence at first use, and the same plain word used every time after. A term with no honest plain replacement is not used in Fields 1 to 4 and is flagged in Field 5. No evidence tags, rule numbers, framework IDs, version labels, or other frameworks or authors appear in Fields 1 to 4.
Credit line, written exactly as the last line of every output: 出典：ライブラリの平易な説明レイヤー標準、2026年12月19日。ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC
Reader shape for Field 4: owner and staffer are two known shapes, not the only ones. For any other reader, first name who that reader answers to and who has to act on the result, then word Field 4 for those people, under the same limits.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- PT1. Does Field 1 carry the source conclusion in one plain sentence at the source's own certainty, with no upgrade?
- PT2. Does every sentence in Field 2 trace to a reason the framework output itself gives, with no added fact, number, or cause?
- PT3. Are all numbers exact copies from the framework output, at most three in Fields 1 to 4, and is any table reduced to its decision-changing rows only?
- PT4. Are Field 3 steps only steps the framework output itself calls for, up to three, this week, with open decisions named as the owner's and later steps gated on them?
- PT5. Does Field 4 match the reader shape in the case (owner shape, or staffer upward shape for a staffer reader)?
- PT6. Does Field 5 flag every material gap, ambiguity, and untranslatable term, and is no gap filled anywhere in Fields 1 to 4?
- PT7. Are at most three framework terms used in Fields 1 to 4, each replaced or explained at first use, with no tags, IDs, or other frameworks or authors present there?
- PT8. Is the credit line exact and last, and does the output contain no outcome promise beyond the framework output?

## F5 Exclusions
The framework's own analysis; the boss-agreement kit FW-DM-026 and any internal case building (objections, budgets, expected results not in the source); content drafting; any new recommendation, selection, or implementation plan; any term, framework, or author not in the input; a copied table.

## F6 No additions rule
Only the F3 output. No extra sections, no summary of the case, no advice beyond the framework output's own steps. A hold (no finished framework output supplied) is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D6 binds on every unexplained term, D17 and D19 on every carried claim and number, D5 inverted by design here (the plain result is the whole output; there is no technical body in this skill's output).

## F8 Reader layers
This skill's output is itself the plain layer: Fields 1 to 5 in order, then the credit line. There is no separate framework body in this skill's output; the framework output it translates stays in its own skill's output, unchanged. Limits: at most three numbers in Fields 1 to 4, at most three framework terms explained at first use, no tags or rule numbers in Fields 1 to 4, plain fields never claim more than the framework output.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: list the source conclusion, certainty, reasons, numbers, table rows, exclusions, and steps; draft Fields 1 to 4 from that list only, in the reader shape the case supplies; compare every plain sentence back to the list; write Field 5 from what could not be supplied; run F4 and record it with the build.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): added the hard PNG visual-summary image terminal gate (no pre-built slide template in the 249-framework slide index; text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Visual summary card (PNG hard gate) / 最終出力：ビジュアル要約カード（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `FW-DM-025` is **NOT complete** until a clean filled visual-summary card of the framework output has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the text output. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Template status:** No pre-built slide template exists for `FW-DM-025` in the 249-framework slide index (Rewrites one finished result in plain words. It works on the text of another slide). Render a structured 1-page visual-summary card (`PNG`) containing the headline decision/finding, the key framework output elements, and any open hypotheses or next checks.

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

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized PLAIN (0 unexplained acronyms, <= 25w / <= 60 JA chars), Orwell (0 buzzwords, 0 added claims), and Nielsen (Line-1 conclusion <= 2 sentences) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (PLAIN 2011; Orwell 1946; Nielsen 1997), and `evals/plain-language-translator/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules, PNG gate, and Delivered-Sheet Gate verbatim. Retired rules: none.
