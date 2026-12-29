---
name: front-door-triage
version: "0.5.13"
description: "Front-door router for marketing problems: screens live crises, classifies the problem type, checks evidence, finds the binding constraint, and routes to one of 21 pre-built chains (C1 to C21) with a complete route record. Use when a marketing problem arrives and the right chain is not yet known."
---

# Front Door (Triage and Problem-Spectrum Chain Router)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** first ask the person one question, "What problem do you want to solve?" (解決したい困りごとは何ですか), even when their first message already hints at it (offer that as the first choice). It is the one stop, and it replaces items 1 and 2 above for this question only. Do not ask it again if the request already arrives with the answer to it from the front-door page. A live crisis is handled at once, without waiting for it. When they answer, route and run the chosen chain through to its exit with no further stops. While the chain runs, fill and show each framework sheet before the next stage, with what was decided, why, and what was not chosen (Router v6 Section 0S). This wins over the lines here and in `references/rules.md` that limit the output to the route record or keep framework work out of sight.

`INTAKE FIRST` does not stop. Fill the intake yourself from what was given and what you find, pick the best-supported chain (Chain 1 when unsure), say which one, and start it in the same reply. The crisis screen and the harm check still apply; a harm finding is an answer to give, not a missing input.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The marketing problem as it arrived, and the evidence available.

**Outputs**
- A route record: crisis screen, problem type, evidence check, binding constraint, and one chain from C1 to C21.

When the routed work will produce a reader-facing piece, name the per-piece brief requirement in Field 8 as part of the next action: `marketing-brief` v1.2.1 writes the brief after the foundation is locked, and `dispatch-quality-gate` v2.5.9 passes it before drafting (Router v6 Section 7.12). Triage itself does not write the brief. Live crisis handling still comes first.

**Failure behaviour**
- A live crisis is screened before routing.
- If evidence is too thin to choose a chain, say what is missing rather than guessing a route.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Front Door (Triage and Problem-Spectrum Chain Router)** (`front-door-triage`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Front-Door Router for marketing problems: screen live crises first, classify Cynefin domain (including Confused), check evidence via corporate-marketing-intake or...):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## Procedure
Execute strictly in v0.2.1 router order (R0 to R8):
Organisation type is not limited to the two named here. Record what the organisation actually is, then choose the intake by how it works: `corporate-marketing-intake` where decisions pass through several people and records exist, `little-data-intake` where one or two people decide and records are few.
1. R0 Record: capture pain, org type (corporate vs. local small business), role, deadline, limits, and supplied/not-supplied facts (Field 1).
2. R1 Crisis screen: if live incident/crisis with days-level deadline, route immediately to C10 (recording `paused_chain` and `paused_stage` if interrupting).
3. R0/R2 Solo / 兼務 Overload Pre-Check and Domain lens: if a solo, 兼務, or 1 to 2 person marketer presents 3+ competing operational tasks under capacity/deadline overload, route directly via Row 2A to C1 Stage 0S (`solo-marketer-capacity-triage`). Otherwise run `cynefin-problem-routing`: Chaotic -> C10; Confused -> issue `DECOMPOSE` into `confused_components` and re-enter R0 per component; Complex -> set `probe_first_mode: true` and proceed through R3 to R6 (carrying `probe_first_mode: true` into R7 Rows 6 to 13 including Row 6A if matched, else Row 14 C1); Clear/Complicated -> set `probe_first_mode: false` and proceed to R3.
4. R3 Thin-facts gate: if facts are too thin, route `INTAKE FIRST` to `corporate-marketing-intake` (corporate) or `little-data-intake` (local small business) with exact `intake_return_facts` and R3 re-entry.
5. R4 Diagnostic lens: run `constraint-closest-to-sales` across all 7 levels in order and lock scope via `problem-framing`.
6. R5 Harm check: if adding demand/spend harms the business, issue `STOP`.
7. R6 Measurement check: if a decided change is already running and only unread, issue `MEASUREMENT ONLY` -> C11.
8. R7 Deterministic chain selection: apply the first-matching-row table to select one pre-built chain (C1 to C21, including Rows 2A, 6A, and 10A to 10I).
9. R8 RouteRecord & close: emit the complete RouteRecord, carried result, exclusions, boss-ready line, and first action; run F4 self-check; deliver dual-mode output (copy-pasteable Markdown default; optional verified PNG when requested) in F8 layers.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at the end of every output, recorded with the build, never shown in the output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override); Canonical Living-Doc Persistence, Delta Protocol, and Dependency Cascade.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note / Changelog; Changelog.
