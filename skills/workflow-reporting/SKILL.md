---
name: workflow-reporting
legacy_id: WF-07
version: "0.1.7"
description: "Report campaign results against pre-launch expectations (or flagged retroactive baselines), with limits and next-step inputs. Use after a campaign has run."
---

# Workflow: Reporting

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
FW ID: WF-07 | Framework: 07 Reporting (library original workflow skill) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v0.1.7 | Master: WF-07 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field report at F3 (decision and route, results against the pre-launch observables, main page numbers, stuck points and behaviour measures, limits, recommendations as inputs to the iteration decision step). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observations and checks plus naming the owner's decision at the iteration decision step as the owner's. The three-route ending is this line's chartered multiple-choice ending, tied to the chain. Boundaries: the originating strategy chain sets observables and strategy; the launch step executes and records; the iteration decision step decides and approves changes. This skill does none of those jobs.

## F2 Source pin
Pin: the WF-07 row approved in the library internal authoring review on 2026-12-20 with amendments, a library authoring record (approval record and drafted row, local, see source-gate.md). library original: no external author, book, or framework. Labels: [APPR] approved row, [Local] library original design. Absent evidence: "not supplied".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Reporting** (`workflow-reporting`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Report campaign results against pre-launch expectations (or flagged retroactive baselines), with limits and next-step inputs. Use after a campaign has run):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Decision and route: the decision first, in one sentence, then exactly one ending route, chosen from keep, adjust the plan, or reopen the strategy (back to the originating strategy chain), and what that route hands on and to which step. No second route is chosen, and no change is decided in this field or anywhere in the report.
Field 2. Results against the pre-launch observables: every observable exactly as written down before launch in the launch record, each with its target or predicted value stated separately from its observed value, its numerator and denominator or unit, its comparator or reference, its measurement window, and its result (met, not met, or not measurable, with the reason). No number, measure, or target first chosen after launch is presented as a pre-launch target; a request to use one as a pre-launch target is refused in this field. Raw Counts Beside Percentages (v0.1.6): objective: a reader can see whether a rising percentage or share comes from a rising count. Every percentage or share in the report is shown beside its raw counts, using the numerator and denominator already required above. When a share is compared across periods, show the numerator, the denominator, and the total for each period. Flag a share that rises while its underlying count stays flat or falls, and say so in Field 5 if the share is a main number. Retroactive No-Baseline Fallback: when a corporate team has no pre-launch launch record, do not stall the report; label the comparison explicitly as 'No Pre-Launch Baseline Lock - Retroactive' with an Assumption Ledger stating each working comparator and its uncertainty.
Field 3. Main page numbers: at most 3 numbers, each drawn from Field 2 or Field 4, each with its unit and window, chosen because each one changes the decision in Field 1. Every other number stays in Field 2 or Field 4.
Field 4. Stuck points and behaviour measures: the stuck points readers reported, in the readers' own topics, with the count of reports for each topic where the launch record gives one; and, for the organization's owned channels, the behaviour measures from the launch record: completed target actions (for example inquiries, downloads, or conversions) as recorded in the launch record as one count and reader stuck-point reports as a separate count. Completion and comprehension are kept as separate counts and are never merged, averaged, or presented as one figure; a completed target action is never reported as understood.
Field 5. Limits and what was not measured: each observable that could not be measured and why, each deviation from the plan named in the launch record and what it does to the comparison, and each confound or unknown that limits what Field 2 can claim. A claim Field 2 cannot support is withheld here, not softened.
Field 6. Recommendations as inputs to the iteration decision step: each recommendation stated as an input for the iteration decision step to decide, tied to the Field 2 result or Field 4 stuck point it rests on. The report recommends; it does not approve, schedule, or enact any change. The owner receives the report; changes are approved at the iteration decision step, not inside the report.
Credit line, written exactly as the last line of every output: Credit: Library maintainers.
END OUTPUT SPEC

**Stuck points for any offer:** a stuck point is any place where the intended audience stopped, hesitated or misunderstood on the way to the target action. Take it from whatever record this business has of people choosing, buying or using the offer, and name the record and its count. "Readers" means that audience, and "owned channels" means any place the business itself runs. Where sales pass through others or are recorded late, state the delay and what is not visible in Field 5.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- RP1. Is Field 1 first, with the decision in one sentence and exactly one route, its hand, and its receiving step?
- RP2. Does Field 2 report every pre-launch observable exactly as written, target and observed separate, with unit or numerator and denominator, comparator, and window?
- RP2a. Is every percentage or share shown beside its raw counts, with numerator, denominator, and total for each period when a share is compared across periods, and is a rising share flagged when its underlying count is flat or falling?
- RP3. Is every number first chosen after launch absent from the whole report, and is any request to use one refused in Field 2 with the exclusion stated?
- RP4. Does Field 3 carry at most 3 numbers, each from Field 2 or Field 4, each with unit and window?
- RP5. Does Field 4 carry the stuck points as reported, and, on the organization's owned channels, completed target actions and stuck-point reports as two separate counts, never merged, with completion never presented as comprehension?
- RP6. Does Field 5 state every not measurable result and reason, every named deviation and its effect, and withhold every claim Field 2 cannot support?
- RP7. Does Field 6 state recommendations only as inputs to the iteration decision step, with nothing approved, scheduled, or enacted in the report?
- RP8. Does the output end with the plain block, then the three-route ending with exactly one route marked, then the credit line exact and last?

## F5 Exclusions
Setting or changing observables after launch; reporting against any number first chosen after launch; merging completed target actions and stuck-point reports into one figure; presenting completion as comprehension; approving, scheduling, or enacting changes inside the report; setting strategy; more than 3 numbers on the main page; any personal name or internal ID in the credit line; any rule resting on the measurement skills' own Masters (they supply method, not this output shape).

## F6 No additions rule
Only the F3 output in F8 order. No extra sections, no dashboard, no change plan. A refusal of a post-launch number sits inside Field 2, not in an added note.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on the route choice (it must rest on Fields 2, 4, and 5 together), D19 on every number (must trace to the launch record).

## F8 Reader layers
Order in every output: Fields 1 to 6 in order (Field 1 is the decision, first), then the plain block as a separate closing container, then the three-route ending with exactly one route marked as the report's route, then the credit line exact and last. Plain block shape, standard form: 結論 / なぜ / 次にやること (up to 3, this week, in scope as observations and checks, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 numbers in the plain block. Plain block claims nothing Fields 1 to 6 do not support.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, gate language, rule numbers, or builder commentary in reader output. Internal step codes appear only where the chain hand itself requires them (the receiving step of a route), never as apparatus.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: read the observables exactly as written before launch, measure each in its own unit and window, write Field 2 with any refusal inside it, write Field 4 with the counts kept separate, write Field 5, choose at most 3 main page numbers, set exactly one route in Field 1, write Field 6 as inputs, close with the plain block, the three-route ending, and the credit line.

## Changelog (v0.1.6)
- v0.1.6 (2026-12-29): Added the raw counts beside percentages rule in Field 2: every percentage or share is shown beside its raw counts, a share compared across periods shows numerator, denominator, and total for each period, and a rising share is flagged when its underlying count is flat or falling.
- v0.1.3 (2026-12-28, UX-C11-01): Scrubbed internal workflow codes and library-owned channel framing into neutral corporate marketer register; added retroactive no-baseline Assumption-Ledger fallback; scrubbed AI-seat authoring name at F2.
- v0.1.4 (2026-12-28, BC-R2-008): Replaced the "completed skill runs" behaviour measure in Field 4 (and the matching self-check and exclusion wording) with completed target actions (for example inquiries, downloads, or conversions) as recorded in the launch record.
