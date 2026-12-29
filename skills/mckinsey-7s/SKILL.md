---
name: mckinsey-7s
version: "0.1.7"
description: "Diagnose whether an organisation's strategy, structure, systems, style, staff, skills and shared values fit together, after Waterman, Peters and Phillips. Use when a plan is right on paper but the team cannot carry it out."
---

# McKinsey 7S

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
Canonical slug: mckinsey-7s | Framework: McKinsey 7S | Author credit: Robert H. Waterman Jr., Thomas J. Peters and Julien R. Phillips, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.7 | Master: mckinsey-7s Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Scope statement, on the skill's face: this skill produces only the Master's own output, a 7S fit diagnosis of one bounded organisation or unit, specified at F3. The Master limits the framework to that scope. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as the observations, checks, and evidence gathering the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: Robert H. Waterman Jr., Thomas J. Peters, and Julien R. Phillips, "Structure Is Not Organization", Business Horizons 23(3), June 1980, printed pp.14-26, author hosted PDF at tompeters.com, downloaded and verified on 2026-12-20 (title page, readable text layer, printed pages 14 to 26). The 1980 centre label is Superordinate Goals. The later Shared Values label (McKinsey retrospective, 2008) is marked secondary wherever it is mentioned and is never presented as the 1980 wording.
Evidence labels: [A] author statement in the pinned paper, [C] author's case, [I] interpretation, [P] named secondary material, [Local] local completion. Every sourced rule carries its locator. Absent evidence is written "not supplied", never filled in. Direct quotes need the pinned paper and stay under 15 words.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **McKinsey 7S** (`mckinsey-7s`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose whether an organisation's strategy, structure, systems, style, staff, skills and shared values fit together, after Waterman, Peters and Phillips. Use when a plan is...):

1. **Verified core-business performance and constraint diagnosis**: Current revenue, margin, retention, and operational bottleneck data from internal financial and CRM systems (last 4 quarters).
2. **Evidence-backed market and competitive landscape**: Dated customer demand signals, competitor positioning, and structural industry shifts (dated within 6 months).
3. **Validated internal capabilities and resource inventory**: Honest audit of repeatable organizational strengths, cash/headcount limits, and execution capacity (dated within 90 days).
4. **Explicit strategic objective, horizon, and trade-off constraints**: Confirmed leadership goals, risk tolerance, and non-negotiable boundaries for the planning horizon (current planning cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (core-business financial and bottleneck audit, dated market/competitor evidence sweep, and internal capability/resource review). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
Field 1 Unit and question: the bounded organisation or unit, the stated problem or proposed change, the horizon, and the owner, as given in the brief. Anything not given is written as not supplied.
Field 2 Seven element readings: one reading per element, in this fixed order: Structure, Strategy, Systems, Style, Staff, Skills, Superordinate Goals. Each reading states the current state in the case facts only, then its evidence state: supported, provisional, or not supplied. No reading is invented, and no numeric score is given to any element.
Field 3 Fit map: every consequential misfit named as the elements it joins, what does not match, and for each side what must change, what must be rechecked, and what stays fixed. A run with no misfit found must say so and name the pairs it checked.
Field 4 Driving element: the one element the case facts show is driving the problem or the change now, with the facts that show it, or a plain statement that no driving element can be determined from the facts supplied.
Field 5 What not to do: the moves this diagnosis rules out for this case, named early and plainly, including at minimum any single element fix the fit map shows cannot work alone.
Field 6 Decision for the owner: the diagnosis conclusion stated as what is out of fit and what must be settled together, with any decision that belongs to the owner named as the owner's decision and not made here.
Field 7 Unresolved: elements or pairs whose evidence is not supplied, unknowns that stay unknown, and what this diagnosis does not decide.
Credit line: the last element of every output is the exact credit line below.
出典：Robert H. Waterman Jr., Thomas J. Peters and Julien R. Phillips「Structure Is Not Organization」Business Horizons, June 1980, pp.14-26.
END OUTPUT SPEC
The seven fields are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
INV1 Are all seven elements read, in the Field 2 order, with Superordinate Goals named as the centre element in its 1980 form?
INV2 Is every reading built only on case facts, with its evidence state stated, and nothing invented?
INV3 Does the fit map examine interactions between elements, with a stated result for every pair the facts implicate, rather than listing seven boxes?
INV4 Is no starting point, hierarchy, or priority ranking imposed on the seven elements?
INV5 Is there no numeric score, total, or percentage attached to any element or to the whole?
INV6 Does the output import no excluded framework, no later formulation presented as the 1980 text, and no D'Aveni new 7S element?
INV7 Does the output name what not to do for this case, and leave every owner decision to the owner?
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
D'Aveni's new 7S for hypercompetition; SWOT presented as this framework; numeric 7S scoring or maturity grading presented as this framework; the Shared Values formulation presented as the 1980 paper's own wording; a reorganisation chart presented as a complete 7S diagnosis; any claim that a 7S diagnosis guarantees a change will succeed.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions; D10 and D11 bind on the seven F3 fields in order; D17 binds on any driving element declared without case facts; D19 binds on invented element readings; D5 and D13 bind on layer order and on keeping the output a fit diagnosis, not a reorganisation plan.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: the 3 line box first, then the full framework output, unchanged in substance, ending with the prescribed credit line, then the plain explanation block. Settled reader order: 1 plain conclusion, 2 framework output, 3 plain next steps.
The 3 line box: three lines only, the decision or conclusion first, what not to do stated early, at most 2 numbers.
The framework output: the seven F3 fields in order, then the credit line character exact as the last element.
The plain explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear. A word whose everyday meaning in the reader's trade differs from the intended meaning is written out as the event itself.
Exclusions are surfaced early: what the framework says not to do for this case appears in the reader layers or in the opening of the framework output, as guidance for this case.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, invariant numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7 order, a library procedure; the authors prescribe no order)
Bound the unit and state the problem or change, horizon, and owner. Read the seven elements from case facts only, in the Field 2 order, with evidence states. Check the Master section 6 pairs and any pair the facts implicate, and write the fit map. Name the driving element from the facts or state that none can be determined. Write what not to do. State the decision for the owner, naming owner decisions as the owner's. List the unresolved. An element with no facts is written not supplied and its pairs are marked unchecked.

Fix note, 2026-12-21 (fidelity fix track 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `mckinsey-7s` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** 7S framework / 7S
- **Subject:** Know where you stand
- **Core question:** The plan is right. So why can't we carry it out?
- **Template slide count:** 5
- **Visual layout and drawing structure:** seven boxes, each joined to all the others, one in the middle; pairs that don't fit get a thick red numbered line. Then the clashing pairs side by side, with what changes on both sides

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
