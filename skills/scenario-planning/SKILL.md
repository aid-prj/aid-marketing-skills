---
name: scenario-planning
version: "1.2.3"
description: Scenario Planning (Schwartz, The Art of the Long View). Builds a small set of plausible futures from a focal decision, splits forces into predetermined elements and critical uncertainties, and tests the decision against every scenario. Use when a decision with a long horizon must be made under genuine uncertainty.
---

# Scenario Planning, Skill

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Header: FW ID scenario-planning. Framework name: Scenario Planning. Author credit: Framework: Scenario Planning (Schwartz, The Art of the Long View, 1991; Shell tradition after Wack). Skill version: v1.2. Master: scenario-planning Master v1.0 (local file master.md in this line; Master Doc ID not supplied, local build only).

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Source pin
Primary source: Peter Schwartz, The Art of the Long View, 1st edition, Currency Doubleday, 1991, verified by title page, contents with printed page numbers, and readable text layer. Evidence labels: [A] held primary, [C] authors documented case, [I] interpretation, [P] named practitioner or secondary material, [Local] local design choice. Absent evidence is written not supplied. Wack and Shell provenance is [P] secondary only; no Wack wording is quoted.

## When to use
A named decision with a long horizon faces forces whose direction is genuinely open, and a single forecast would hide that openness. Not for short horizon operational choices, and not where the user asks which future will happen.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Scenario Planning, Skill** (`scenario-planning`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Scenario Planning (Schwartz, The Art of the Long View). Builds a small set of plausible futures from a focal decision, splits forces into predetermined elements and critical...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## MANDATORY OUTPUT RULES
Every Scenario Planning output contains, in this order inside the framework part: 1. Focal decision or issue, decision maker, and horizon. 2. Key factors in the local environment. 3. Driving forces in the wider environment. 4. Predetermined elements, each with the reason it is treated as already in motion. 5. Critical uncertainties, each ranked by importance to the focal decision and by uncertainty. 6. Scenario logics: the axes or combinations chosen from the highest ranked critical uncertainties, and why those axes were chosen. 7. Scenarios: three or four named scenarios, each a plausible and internally consistent story with a plot, covering the predetermined elements in every scenario and differing only in how the critical uncertainties resolve. 8. Implications: what each scenario means for the focal decision. 9. Robust moves, contingent bets, and moves to refuse: moves that hold in all scenarios, moves that pay only in one scenario and are labelled as bets, and moves the scenario set argues against. 10. Leading indicators and signposts: observable signals, each tied to the scenario it points to. 11. Evidence and unknowns: case facts used, fields marked not supplied, and assumptions marked provisional. 12. Credit line, exact: Framework: Scenario Planning (Schwartz, The Art of the Long View, 1991; Shell tradition after Wack).
No probabilities are assigned to scenarios. No scenario is labelled most likely. No fact, number, cause or outcome not present in the case or the source is stated as fact.

## Reader order and plain layer (chartered addition)
Every output is presented in the settled reader order: Output 1, the plain conclusion box first; Output 2, the full framework output (the MANDATORY OUTPUT RULES above) second; Output 3, the plain explanation block last. The plain block sits in a separate bounded container after the full framework output in reading order, is explanatory only, and is not the Masters framework content. Nothing in the plain block is presented as the Masters content. The plain block does not distort, replace or contradict the framework output. Its next steps stay inside the frameworks scope: observations, checks and evidence gathering the framework itself calls for, plus naming a decision that only the owner can make, as the owners, with later steps gated on it. Plain layer limits: at most 2 numbers in Output 1 and at most 3 numbers in Output 3, only numbers the framework output states; at most 3 jargon terms, each explained in plain words at first use; one running example; one analogy at most; no evidence tags, rule numbers or handoff fields in Outputs 1 and 3; Outputs 1 and 3 never claim more certainty than Output 2.

## Procedure
1. Identify the focal issue or decision, its owner and horizon. If the owner is unstated, mark provisional.
2. List key factors in the local environment from case facts only. Missing facts: not supplied.
3. List driving forces in the wider environment behind those factors.
4. Split forces into predetermined elements and critical uncertainties. For each predetermined element, state why its outcome is not in reasonable doubt over the horizon.
5. Rank critical uncertainties by importance and by uncertainty.
6. Select scenario logics from the top ranked uncertainties.
7. Flesh out three or four scenarios, each with a plot, holding predetermined elements constant.
8. Derive implications, then robust moves, contingent bets and refused moves.
9. Select leading indicators and signposts.
10. Run the runtime self-check below and record its result with the build records only. The self-check, its items and its answers never appear in a reader facing output.

## Runtime self-check (run at the end of every output; recorded with build records only, never printed in outputs)
SC1. Focal decision, decision maker and horizon are stated, or marked provisional.
SC2. Predetermined elements are separated from critical uncertainties, with a reason for each predetermined element.
SC3. Critical uncertainties are ranked by importance and by uncertainty.
SC4. Scenario logics come from the highest ranked critical uncertainties.
SC5. Three or four scenarios are present, each plausible, internally consistent, and holding the predetermined elements.
SC6. No scenario carries a probability and none is labelled most likely.
SC7. Implications, robust moves, contingent bets and refused moves are stated for the focal decision.
SC8. Leading indicators and signposts are observable and tied to scenarios.
SC9. No fact, number, cause or outcome beyond the case and the source is stated as fact; unknowns are marked.
SC10. The exact credit line is present and no excluded item (section 13.2) appears.

## Exclusions (named)
Single point forecasting and probability ranking of scenarios; PEST or PESTEL as a substitute checklist; SWOT; trend extrapolation presented as a scenario; the 2 by 2 matrix treated as mandatory; any imported foresight taxonomy not in the source. Output may not import anything on this list.

## No additions rule
The skill produces only the outputs in the MANDATORY OUTPUT RULES, in the reader order above. No extra sections, no strategy selection, no implementation plan, no tactic brief in front of or in place of the frameworks own output. The plain block is the only chartered addition, under the conditions stated in its section.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v1.0.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `scenario-planning` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Scenario planning / シナリオ・プランニング
- **Subject:** Deciding
- **Core question:** What makes our future so hard to read?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a map of how open and how important each outside change is, then one stem that splits into three futures with the first sign on each branch

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

**Self-check gate (terminal PNG verification):**
- Confirm the `PNG` image file exists, matches the filled framework content, has readable text with no clipping or overlap, and uses the visual hierarchy (`#FFFFFF` background, `#111111` text, single `#C62128` accent). If not, stop and report `BLOCKED/INCOMPLETE`.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
