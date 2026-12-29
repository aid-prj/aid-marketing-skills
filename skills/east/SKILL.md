---
name: east
version: "0.1.6"
description: "Make one wanted action easy, attractive, social and timely with the Behavioural Insights Team's EAST. Use for bookings, forms, replies, payments and return visits that people put off."
---

# EAST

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
Canonical slug: east | Framework: EAST | Author credit: Behavioural Insights Team, in the exact credit line at F3 | Skill version: v0.1.6 | Master: east Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field EAST plan at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as plan and checking steps.

## F2 Source pin
Pin: Behavioural Insights Team, "EAST: Four simple ways to apply behavioural insights", revised and updated edition (framework first released 2014), publisher-hosted at bi.team, verified first-hand, pages in Master source-gate. Labels: [A] primary, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **EAST** (`east`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Make one wanted action easy, attractive, social and timely with the Behavioural Insights Team's EAST. Use for bookings, forms, replies, payments and return visits that people...):

1. **Verified unmet customer job or friction evidence**: Primary customer interviews, observational notes, support logs, or workarounds proving the problem is real and recurring (dated within 6 months).
2. **Current solution landscape and patent/market white-space scan**: Dated audit of existing market solutions, substitutes, and why current options fall short (dated within 90 days).
3. **Technical, operational, and commercial feasibility boundaries**: Confirmed build/delivery capabilities, regulatory limits, and target unit-economics range (dated within 90 days).
4. **Concept selection and validation criteria**: Pre-agreed evaluation criteria and downstream test method (such as pretotype or concept test) before committing build budget (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer-friction observation/interviews, existing-solution audit, and feasibility/evaluation-criteria confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Target behaviour and person: the one behaviour to encourage, stated as an observable act, the group who is to do it, the situation they are in, how the behaviour will be counted (or "not supplied"), and the time and money limits the plan must fit.
Field 2. Context and current path: what the person does now, step by step as supplied, where the effort, confusion, or missed moment sits on that path, and what is not supplied. No barrier is invented; an unexamined step is marked as a check, not a finding.
Field 3. Make it easy: (a) defaults: the pre-set option the person meets, changed only where a real pre-set choice exists and is named, otherwise "no default in this path"; (b) reduce the effort required: the steps, waits, or forms removed or done for the person, each tied to Field 2; (c) simplify messages: the one message rewritten in plain words, naming the single next action.
Field 4. Make it attractive: (a) attract attention and frame the behaviour: what draws the person's attention at the point of action, and the framing used, tied to what the person already cares about in the case facts; (b) design incentives for maximum effect: the incentive's structure or presentation changed, or "no incentive in this plan", with no incentive amount invented.
Field 5. Make it social: (a) show that most people perform the desired behaviour: a norm statement used only where the case facts make it true and countable, otherwise "no norm claim, not supplied", and the backfire check stated (the people named must be the reader's own group, and the count must not be lower than the reader would expect); (b) social networks: the route by which the behaviour spreads through people the person already knows, or "none in this plan"; (c) reciprocity: the genuine prior help or favour the plan builds on, or "none in this plan". No review, testimonial, count, or majority is invented.
Field 6. Make it timely: (a) choose the right moment: the moment chosen and why it fits the person's routine or a change in it, from the case facts; (b) immediate costs and benefits: what is brought forward or pushed back so the benefit lands sooner or the cost later, or "no change"; (c) help people plan their response to events: the prompt that gets the person to name when, where, and what they will do next, or the reason no prompt fits.
Field 7. Combined plan and decision: the changes from Fields 3 to 6 in run order, each with who does it and when, fitted inside the Field 1 time and money limits; what the plan deliberately does NOT do and why; the one observable count and window that will be checked after the run (or "not supplied"); and one decision, adopt the plan or hold it, with the open decision that belongs to the reader named as the reader's where the plan depends on it.
Credit line, written exactly as the last line of every output: 出典：Behavioural Insights Team, "EAST: Four simple ways to apply behavioural insights", revised and updated edition (Behavioural Insights Team, framework first released 2014).
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- EA1. Is one target behaviour and group named, with count and limits, in Field 1?
- EA2. Is the Field 2 path walked from supplied facts only, with unknowns marked?
- EA3. Is Easy complete, with defaults handled honestly, effort reduced, and the message simplified to one next action?
- EA4. Is Attractive complete, with attention and framing at the point of action and any incentive designed or declared none?
- EA5. Is Social complete with the backfire check, and is every norm claim backed by a true supplied count?
- EA6. Is Timely complete, with the moment from the person's routine, immediate costs and benefits handled, and a plan prompt or a reasoned none?
- EA7. Does the combined plan fit the stated time and money limits, state what it does NOT do, name its check count or not supplied, and end with the exact credit line?

## F5 Exclusions
TESTS; MINDSPACE; COM-B and other behaviour models; report example effect sizes as case forecasts; invented norms, reviews, testimonials, counts, or incentives; volume tactics as principles; strategy choices (which behaviour, which audience) as EAST output.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the seven fields, D17 on any norm claim or adoption decision, D19 on every count (must trace to the case sheet or be marked not supplied).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. ② seven fields in order, credit line exact and last. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 最初から選ばれている方, 周りの多くがやっていること, 特典や割引などの後押し.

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
Master section 7 order: fix the behaviour and limits, walk the path, work Easy, Attractive, Social with its backfire check, Timely, then combine inside the limits and decide.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). No other content is changed.
---

## Version note (2026-12-27)
- v0.1.1 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `east` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** EAST / EAST（イースト）
- **Subject:** How people come to buy
- **Core question:** They keep putting it off. Which part is the pain?
- **Template slide count:** 5
- **Visual layout and drawing structure:** the customer's five steps with a hill of trouble over each; then four columns E, A, S, T, unused ones left empty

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
