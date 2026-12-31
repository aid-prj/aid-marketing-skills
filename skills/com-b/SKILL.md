---
name: com-b
version: "0.1.6"
description: "Diagnose why a behaviour does not happen with COM-B (capability, opportunity, motivation), after Michie, van Stralen and West, and choose fitting types of action. Use when people know about something and still do not do it."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# COM-B

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: com-b | Framework: COM-B (behaviour system at the hub of the Behaviour Change Wheel) | Author credit: Michie, van Stralen and West, in the exact credit line at F3 | Skill version: v0.1.6 | Master: com-b Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field COM-B diagnosis and linked function selection at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as diagnosis and checking steps.

## F2 Source pin
Pin: Michie, van Stralen and West, Implementation Science 6:42 (2011), open access, verified first-hand, pages and tables in Master source-gate. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **COM-B** (`com-b`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose why a behaviour does not happen with COM-B (capability, opportunity, motivation), after Michie, van Stralen and West, and choose fitting types of action. Use when...):

1. **Verified unmet customer job or friction evidence**: Primary customer interviews, observational notes, support logs, or workarounds proving the problem is real and recurring (dated within 6 months).
2. **Current solution landscape and patent/market white-space scan**: Dated audit of existing market solutions, substitutes, and why current options fall short (dated within 90 days).
3. **Technical, operational, and commercial feasibility boundaries**: Confirmed build/delivery capabilities, regulatory limits, and target unit-economics range (dated within 90 days).
4. **Concept selection and validation criteria**: Pre-agreed evaluation criteria and downstream test method (such as pretotype or concept test) before committing build budget (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer-friction observation/interviews, existing-solution audit, and feasibility/evaluation-criteria confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Target behaviour, specified: who does what, where and when, and how often if supplied, plus the competing behaviour if supplied. A behaviour stated only as an outcome (more sales, more members) is restated as the behaviour that produces it or held as not supplied.
Field 2. COM-B diagnosis: all six components in order (physical capability, psychological capability, physical opportunity, social opportunity, reflective motivation, automatic motivation), each with its evidence state (deficit, sufficient, or not supplied) tied to a case fact, and the interaction note that the components influence each other and the behaviour. No component is skipped and none is scored numerically.
Field 3. Intervention functions, selected only from the paper matrix: for each diagnosed deficit, the functions Table 2 of the paper links to that component, named from the nine (education, persuasion, incentivisation, coercion, training, restriction, environmental restructuring, modelling, enablement); each selected function names the deficit it addresses. A function with no link to a diagnosed deficit is not selected.
Field 4. Policy categories: for each selected function, the categories Table 3 of the paper links to it, named from the seven (communication and marketing, guidelines, fiscal measures, regulation, legislation, environmental and social planning, service provision), or "no policy actor in this case" where no responsible authority is involved, in which case delivery rests with the case actor alone.
Field 5. What this diagnosis rules out: the functions and policies not selected and why, any single-cause claim in the brief that the diagnosis does not support, and any deficit resting on not supplied evidence, named as the first thing to check.
Field 6. Decision and limits: one decision (proceed with the selected functions, hold and gather the named evidence, or restate the target behaviour first), the smallest first delivery step inside the selected functions, and one sentence on what the diagnosis does not show, including that a component with no variance in this group can still be a necessary condition.
Credit line, written exactly as the last line of every output: 出典：Michie, van Stralen and West, "The behaviour change wheel: A new method for characterising and designing behaviour change interventions", Implementation Science 6:42 (2011).
END OUTPUT SPEC
Where to read the links: open the paper named in the credit line (open access) and take the component-to-function links from its Table 2 and the function-to-policy links from its Table 3. If the tables cannot be opened in this run, record each link used as still to be checked against the paper.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CB1. Is the target a specified behaviour by a specified actor, not only an outcome?
- CB2. Are all six components present in order, each with an evidence state tied to a case fact?
- CB3. Is the interaction note present and is every component free of numeric scoring?
- CB4. Is every selected function linked in Table 2 to a diagnosed deficit, naming that deficit?
- CB5. Is any function selected without a diagnosed deficit? If yes, remove it.
- CB6. Are policy categories named only through Table 3, or is no policy actor stated?
- CB7. Does Field 5 name the ruled-out functions and the not supplied checks, and does Field 6 hold where evidence fails?

## F5 Exclusions
BCT lists and the BCT taxonomy; the later BCW book's revised matrices; the Theoretical Domains Framework as a substitute diagnosis; MINDSPACE and nudge as substitutes; Theory of Planned Behaviour and Health Belief Model imports; numeric component scoring; any function without a Table 2 link.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any proceed decision, D19 on every evidence state (must trace to a case fact or be marked not supplied).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② six fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: できる力, できる場ときっかけ, 考えて決めるやる気, 習慣や気持ちで動く力.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, clear contrast, brand colours or neutral greys). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: specify the behaviour, diagnose all six components, select functions only through Table 2, name policies only through Table 3 or state no policy actor, record ruled-out items and not supplied checks, decide with limits. Table 2 links of record are in Master section 6.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `com-b` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** Keep drafting. Retry rendering and show the filled picture inline. Text alone leaves image delivery open.

**Designed template specification (249-framework slide library):**
- **Framework:** COM-B / COM-B（コム・ビー）
- **Subject:** How people come to buy
- **Core question:** They know about it. Why don't they do it?
- **Template slide count:** 5
- **Visual layout and drawing structure:** the authors' three conditions, each in two halves, with arrows to motivation and to the behavior; then six gaps on top, nine kinds of help below, and a line drawn from one to the other

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
