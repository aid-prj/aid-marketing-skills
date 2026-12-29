---
name: implementation-intentions
version: "0.1.7"
description: "Turn a good intention into an if-then plan, after Gollwitzer and Sheeran: when this situation comes, I will do this. Use to help customers or staff follow through on something they already want to do."
---

# Implementation Intentions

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
Canonical slug: implementation-intentions | Framework: Implementation Intentions | Author credit: Gollwitzer, P. M., and Gollwitzer, P. M., and Sheeran, P., in the exact credit line at F3 | Skill version: v0.1.7 | Master: implementation-intentions Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field Implementation Intentions plan, quality check, and decision at F3. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as plan-writing and checking steps.

## F2 Source pin
Pin: Gollwitzer (1999), American Psychologist 54(7), pp. 493-503, verified first-hand; Gollwitzer and Sheeran (2006), Advances in Experimental Social Psychology 38, pp. 69-119, abstract read and cross-checked, effect size as that paper reports it. Labels: [A] primary, [S] secondary cross-check, [Local] local design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Implementation Intentions** (`implementation-intentions`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Turn a good intention into an if-then plan, after Gollwitzer and Sheeran: when this situation comes, I will do this. Use to help customers or staff follow through on something...):

1. **Verified unmet customer job or friction evidence**: Primary customer interviews, observational notes, support logs, or workarounds proving the problem is real and recurring (dated within 6 months).
2. **Current solution landscape and patent/market white-space scan**: Dated audit of existing market solutions, substitutes, and why current options fall short (dated within 90 days).
3. **Technical, operational, and commercial feasibility boundaries**: Confirmed build/delivery capabilities, regulatory limits, and target unit-economics range (dated within 90 days).
4. **Concept selection and validation criteria**: Pre-agreed evaluation criteria and downstream test method (such as pretotype or concept test) before committing build budget (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (customer-friction observation/interviews, existing-solution audit, and feasibility/evaluation-criteria confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Goal intention served: the goal intention in its own form (the end point the actor intends to reach, a behavior or an outcome), who holds it, and its commitment as supplied. An implementation intention is subordinate to a goal intention; with no goal intention supplied, Field 1 says "not supplied" and the plan is held.
Field 2. Critical situation (the if part): one anticipated critical situation, a good opportunity to act or an anticipated obstacle, specified concretely enough that the actor can detect it when it occurs: when it arises and where, in observable terms. A situation that cannot be noticed when it happens fails this field.
Field 3. Goal-directed response (the then part): one concrete response that serves the goal intention, that the actor can initiate at once when the situation in Field 2 is encountered, stated as what the actor will do first. A response that needs a further decision in the moment, or that does not serve Field 1, fails this field.
Field 4. The if-then plan, stated in full: one sentence linking Field 2 to Field 3 in the form "If (or When) [critical situation], then I will [goal-directed response]", naming when, where, and how the actor will act on the goal intention in Field 1. The plan is formed in advance of the situation, not improvised in it.
Field 5. Plan quality and validity, checked before any adoption: the underlying goal intention is present and the plan is subordinate to it; the situation is specific, anticipated, and detectable; the response is instrumental to the goal, concrete, and immediately initiable; the cue and the response are linked in one plan (one situation, one response); and the actor's commitment to the goal intention is as supplied, never invented. Any failed check is named and the decision in Field 6 is revise or hold.
Field 6. Follow-through, decision, and limits: whether the situation was encountered and the response initiated, if a result is supplied (otherwise "not supplied"); one decision (adopt as written, revise the situation or the response, or hold); and one sentence on what the plan does not show, including that the meta-analytic average effect reported for implementation intentions (d = .65, Gollwitzer and Sheeran, 2006, 94 independent tests) is an average across studies and is not a promise, a percentage, or a success rate for this plan.
Credit line, written exactly as the last line of every output: 出典：Gollwitzer, P. M., "Implementation Intentions: Strong Effects of Simple Plans", American Psychologist, 54(7), 1999, pp. 493-503; and Gollwitzer, P. M., and Sheeran, P., "Implementation Intentions and Goal Achievement: A Meta-Analysis of Effects and Processes", Advances in Experimental Social Psychology, 38, 2006, pp. 69-119.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- II1. Is a goal intention present, and is the plan subordinate to it?
- II2. Is the plan in if-then form, one critical situation linked to one goal-directed response?
- II3. Is the situation specified when and where, in terms the actor can detect?
- II4. Is the response concrete, instrumental to the goal, and initiable at once on the cue?
- II5. Is anything that is only a goal intention, a list, or a reminder kept from being called a plan?
- II6. Is the effect size, if mentioned, d = .65 as an average across studies, never a percentage, rate, or promise for this case?
- II7. Is follow-through recorded only as supplied, with unknowns marked and the decision matching the Field 5 checks?

## F5 Exclusions
Goal intentions presented as plans; to-do lists, schedules, and reminders as substitutes for the if-then link; motivation, willpower, and habit advice as the mechanism; the effect size as a percentage, rate, or case promise; mental contrasting and WOOP and other named planning frameworks not in the pinned sources; clinical or therapeutic prescriptions; invented follow-through results or commitment levels.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A hold is a complete output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10/D11 on the six fields, D17 on any adopt decision, D19 on every fact (must trace to the case sheet or a shown derivation).

## F8 Reader layers
Order ①, ②, ③. ① three lines, at most 2 numbers. ② six fields in order, credit line exact and last. ③ plain block: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in ① and ③, explained at first use. Plain wording: 「もしこうなったら、こうする」と先に決めた約束, やろうと決めた目標そのもの, その場面.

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
Master section 7 order: fix the goal intention, name the critical situation, name the response, state the if-then plan, run the quality checks, record follow-through and decide.

Fix note, 2026-12-21 (fidelity fix track 1, cure cycle 1): v0.1.1 changes only the reader order statement. The order is restated as ① 3-line box, ② full framework output, ③ plain block, matching the Master's reader order patch note of 2026-12-20 and its section 16. No other text is changed.
---

## Version note (2026-12-27)
- v0.1.4 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `implementation-intentions` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** If-then plans (implementation intentions) / 実行意図（イフ・ゼン・プラン）
- **Subject:** How people come to buy
- **Core question:** They mean to do it. When and where will they?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a moment locked to a first move, pointing at the goal; below it the sentence and five checks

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
