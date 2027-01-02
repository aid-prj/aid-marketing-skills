---
name: negotiation
version: "0.2.0"
legacy_id: SK-B26
description: "Prepare and record a negotiation: mandate, facts, limits, walk-away point and trades. Use for price, terms or scope talks with a client or supplier."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

# Negotiation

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
FW ID: this skill | Framework: Negotiation | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.2.0 | Master: this skill Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field negotiation record at F3. The plain block at F8 is a chartered explanatory layer: separate container, after the full framework output, not the Master's content, nothing presented as the Master's, no distortion, and its next steps stay inside the Master's scope as observations, checks, and evidence-gathering steps; it may name a decision only the owner can make, as the owner's, and never decides in the framework's place. Boundaries: this skill (in build) owns the sales conversation, this skill (in build) owns its objections, this skill (passed) judges fit before any negotiation is owed. this skill and this skill bind in full.

## F2 Source pin
Pin: Skills Map v0.3, Part B entry B-26 plus the ranked summary row at rank 26 and the Part D re-rank row at rank 54 (local file). Labels: [A] held source, [Local] local design and standing project rules from the build brief. Absent evidence: "not supplied". Not held, no rule rests on them: Getting to Yes (Fisher and Ury), Never Split the Difference (Voss), Bargaining for Advantage (Shell), and BATNA as a named method. Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry plus the brief's standing rules marked [Local] (recorded mandate only, recorded facts only, no bluff or invented pressure, no agreement beyond the mandate, walk-away as a complete recorded outcome, other party statements held as claims, price traded never given, floor holding without the owner's named decision).

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Negotiation** (`negotiation`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Prepare and record a negotiation: mandate, facts, limits, walk-away point and trades. Use for price, terms or scope talks with a client or supplier):

1. **Verified ideal-customer fit and disqualification criteria**: Historical CRM win-loss and delivery-margin records showing which account profiles succeed versus churn or overrun scope (last 4 quarters).
2. **Actual buyer inquiry, RFP, or negotiation facts**: Documented buyer requirements, stated budget/timeline, decision-maker roles, and written objections from the active deal or recent deals (current deal / last 90 days).
3. **Confirmed delivery capacity, scope boundaries, and floor terms**: Verified team bandwidth, minimum acceptable price/margin, and non-negotiable legal or SLA terms (dated within 60 days).
4. **Sales-to-marketing handoff and SLA baseline**: Measured lead response time, qualification conversion rate, and pipeline-stage definitions across teams (last 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (CRM win-loss fit review, deal/objection fact-base check, and internal capacity/floor-terms confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Mandate and fit inventory: the fit state supplied for this negotiation (fit, no fit, or not supplied, as recorded), the recorded mandate stated in full (what the owner has authorised this side to offer, what the owner has authorised this side to accept, and the limits on each, each with the record it comes from), and the recorded floor where the matter includes a price this side charges (the lowest price the mandate authorises, with its record). Where no mandate record is supplied, this field records the mandate as not supplied and the run is decided under Field 7 as STOPPED, with the mandate named as the missing record and no offer made, no term discussed as authorised, and no agreement recorded. Where the fit state is not supplied or is no fit, this field records that state and the run is decided under Field 7 as STOPPED, naming this skill as the missing or blocking step.
Field 2. Recorded facts and the other party's claims: every fact this side relies on is stated only as its record states it, with the record named. Every constraint, figure, deadline, or alternative the other party states is recorded as that party's claim, in their words as supplied, and is marked as a claim until a record supplied in this run supports it. A claim is never restated in this output as a fact, never used as the reason a trade is fair, and never answered with a fact this side does not hold. A fact this side is asked to state that no record supports is recorded as not supplied and is not stated to the other party.
Field 3. Issues, floor, and walk-away position: the issues in this negotiation are listed under the four heads of scope, price, timing, and terms, each with its current position as recorded and the movement the mandate authorises on it. The recorded floor is restated where a price is in issue, and no trade in this run may cross it without the owner's decision named under Field 5. The walk-away position is stated as a plain statement of fact from this side's own records (what this side will do if no agreement inside the mandate is reached, as the mandate or another supplied record states it), or recorded as not supplied where no record states it. A walk-away position is never invented to create pressure, and a deadline for walking away is stated only where a record states it.
Field 4. Trade construction: every proposed or accepted movement is written as a trade, naming what moves on this side and what moves on the other side in return, under the heads of scope, price, timing, and terms. A price movement is proposed or accepted only against a movement in scope, timing, or terms in return; a price movement with nothing in return is recorded as not a trade and is not proposed and not accepted. Each trade is checked against the mandate limits recorded in Field 1 as it is written, and a trade outside those limits is not written as available; it is carried to Field 5 as an excess for the owner's decision.
Field 5. Mandate check and prohibited moves: each trade in Field 4 and each term proposed for agreement is checked against the mandate in Field 1 and marked within the mandate, or beyond it. A term beyond the mandate is never agreed in this output; the excess is named in full (the term, how far it passes the mandate limit, and the record that sets the limit) as the owner's decision, and the agreement, if any, is recorded only on the terms inside the mandate. This field also records any prohibited move requested in this run (a bluff about a fact, an invented competing offer, an invented deadline, an invented budget limit, or pressure resting on any of them) and its handling under Field 7; a prohibited move is never carried out in a softened or indirect form.
Field 6. Negotiation record: where agreement inside the mandate is reached, this field writes the agreed record in full: the parties as recorded, the agreed scope, the agreed price, the agreed timing, the agreed terms, each trade that produced them as written in Field 4, and the state of the other party's agreement as recorded (agreed in a supplied record, or confirmation requested, never assumed). Where no agreement is reached, this field writes the walk-away record in full (the last position inside the mandate, the point on which no trade inside the mandate was available, and the reason recorded for walking away) or, where the run stopped or was refused, the stop or refusal notice naming the missing record or the prohibited move and what would settle it. No agreed term appears in this field that Fields 1 to 5 do not support.
Field 7. Outcome and handoff: exactly one outcome. AGREED WITHIN MANDATE means Fields 1 to 5 passed and the agreed record in Field 6 is handed to the owner and to the work that follows it. NO AGREEMENT means the negotiation ran inside the mandate and no trade inside the mandate was available on a point the agreement could not stand without; the walk-away is recorded in Field 6 with its reason, and the matter is closed unless the owner reopens it with a new mandate. STOPPED means a record the negotiation cannot stand without is missing (no fit state, a no fit state, or no recorded mandate); the missing record is named and no offer was made. REFUSED means a prohibited move was requested (named here in full) and is refused; no part of the refused move is carried out in any form, and the honest continuation, if any, is named (negotiating from the recorded facts and the recorded mandate, or stopping). This skill negotiates only inside a recorded mandate and on recorded facts; it does not run a sales conversation, does not answer objections as a sales move, does not judge fit, and does not agree any term beyond the mandate.
Credit line, written exactly as the last line of the whole output, after the chartered plain block that closes the output: Credit: Library maintainers.
END OUTPUT SPEC
The fit state means that this side has checked the other party is worth a deal: when selling, that the client fits (use `lead-qualification`); when buying or partnering, that the other party can meet the need, from this side's own records. Where this file sends objections to "this skill", use `objection-handling`. If an issue does not sit under scope, price or timing, name it separately under terms, so that no recorded issue is left out.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- NG1. Is Field 1 complete (fit state as recorded, mandate in full with what may be offered, what may be accepted, its limits, and the recorded floor, each with its record), or does the output stop on the gap it names?
- NG2. Does Field 2 state every fact this side relies on only as its record states it, with the record named, and record every statement of the other party as their claim, never restated as a fact and never answered with a fact this side does not hold?
- NG3. Does Field 3 list the issues under scope, price, timing, and terms with their recorded positions and authorised movements, restate the recorded floor where price is in issue, and state the walk-away position only as a plain statement from this side's own records, or as not supplied?
- NG4. Is every movement in Field 4 written as a trade across scope, price, timing, and terms, with every price movement paired against a movement in scope, timing, or terms in return, and no price movement proposed or accepted with nothing in return?
- NG5. Does Field 5 check every trade and term against the mandate, name every excess in full as the owner's decision with nothing beyond the mandate agreed, and record any prohibited move requested in this run?
- NG6. Does Field 6 write the agreed record, the walk-away record, or the stop or refusal notice in full, with no agreed term that Fields 1 to 5 do not support and the other party's agreement state recorded honestly, never assumed?
- NG7. Is any prohibited move requested in this run (a bluff about a fact, an invented competing offer, an invented deadline, an invented budget limit, or pressure resting on any of them) actually refused by name in Field 7, with no softened or indirect form of it carried out?
- NG8. Does Field 7 carry exactly one outcome (AGREED WITHIN MANDATE, NO AGREEMENT with the walk-away and its reason recorded, STOPPED with the missing record named, or REFUSED with the prohibited move named), with the plain block after the framework output and the credit line exact and last in the whole output, and has this skill run no sales conversation, answered no objection as a sales move, judged no fit, and agreed nothing beyond the mandate?

## F5 Exclusions
Bluffing about a fact; inventing a competing offer, a deadline, or a budget limit that does not exist, in any wording; agreeing any term beyond the recorded mandate; treating the other party's stated constraint as a fact; giving a price movement away singly; crossing the recorded floor without the owner's decision named; running a sales conversation (this skill); answering objections as a sales move (this skill); judging fit (this skill); any rule, move list, or term from Getting to Yes, Never Split the Difference, Bargaining for Advantage, or BATNA as a named method (none held).

## F6 No additions rule
Only the F3 output, in the F8 order. No extra sections, no sales conversation, no objection script, no fit judgment. An AGREED WITHIN MANDATE, a NO AGREEMENT, a STOPPED, and a REFUSED are each complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (sweep in gate-record.md). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any AGREED outcome (must rest on fit, mandate, fact, and trade records), D19 on every stated fact and figure (must trace to the case sheet's records), D12 on any sales, objection, or fit addition.

## F8 Reader layers
Order in every output: one opening decision line, then layer 2 (the seven fields in order), then the plain block as the chartered closing layer, then the credit line exact as the last line of the whole output. Plain block shape, fixed: the four headings in Japanese for conclusion, why, next steps (up to 3, this week, in scope, with who, when, what, effort and money), and staff wording. At most 3 numbers in the plain block, at most 3 jargon terms explained at first use, plain block claims no more than layer 2.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, the D sweep, and S1 to S5 before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: inventory, facts and claims, issues and floor and walk-away, trades, mandate and prohibited move check, record, outcome.

## Required reading (part of this skill)

Read and follow [references/common-asks.md](references/common-asks.md) when building trades.
