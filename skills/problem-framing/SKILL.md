---
name: problem-framing
version: "0.1.1"
legacy_id: SK-B08
description: "Define what a project's problem is and is not, what would count as solved and what is in scope. Use when a client asks for a solution before the problem is clear."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Problem Framing and Project Definition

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
FW ID: this skill | Framework: Problem framing and project definition | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.1.1 | Master: this skill Master v1.1 (2026-12-20, reader order patch 2026-12-21), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's six-field framing output at F3 (input record, what the problem is and is not, what would count as solved, scope, evidence missing before diagnosis, frame decision and limits). The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation, checking, and evidence-gathering steps. Boundaries: WF-02 Strategy (passed) routes into the strategy skills once a problem is framed; this skill never chooses a strategy. The diagnosis family (FW-DIA lines) diagnoses a framed problem; this skill never states a cause as diagnosed. this skill Discovery interviews (in build) gathers the facts; this skill frames what the facts support and names what they do not. The flagship (P1, built last) will call framing like this; this skill is standalone, not the flagship. This skill never adopts the requester's diagnosis as the frame on its own, never issues a frame the facts do not support, and does not publish anything.
Names in this file: "this skill Discovery interviews" means `discovery-interview`. Codes such as WF-02 and FW-DIA are old names; find the current skill for each in LEGACY_ID_MAP.csv at the top of the repository.

## F2 Source pin
Pin: Skills Map v0.3, Part B B-08 entry, plus the lane charter for this line (frame rests only on supplied facts; requester's diagnosis recorded as a claim, not adopted; no solution smuggling; two standing frames both stated with separating evidence; solved stated observably in the WF-02 hand-off shape: decision, current state, target, gap, observable). Band B caveat: the Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone. Not held: SCQA; Hypothesis-driven problem solving; Heilmeier Catechism; Objective discovery SMART/SMAC; Working Backwards. No rule rests on any of them. Labels: [Local] library original. Absent evidence: "not supplied", "still unseparated", "too thin to frame".

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Problem Framing and Project Definition** (`problem-framing`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Define what a project's problem is and is not, what would count as solved and what is in scope. Use when a client asks for a solution before the problem is clear):

1. **Verified fact base on the problem or proposal**: Primary financial, operational, or customer data establishing the current baseline and why a decision is needed now (dated within 60 days).
2. **Named decision owners, stakeholders, and veto holders**: Confirmed list of who recommends, agrees, executes, and approves, plus their stated priorities and constraints (current cycle).
3. **Explicit alternatives and downside/risk evidence**: At least two concrete options with dated cost, timeline, and failure-mode evidence rather than a single pre-baked choice (current cycle).
4. **Pre-committed kill criteria and review milestones**: Measurable indicators and review dates that define success, course-correction, or stop conditions (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (primary fact-base verification, stakeholder/decision-rights mapping, and multi-option risk/kill-criteria review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Input record: the requester's problem as first stated, quoted word for word; the requester's own diagnosis or preferred solution, where the request contains one, recorded in its own labelled part as the requester's claim and never adopted as the frame; every supplied fact, listed one by one in the order supplied, each traced to the case sheet or supplied material; and every material point recorded as "not supplied" where the supplied material is silent. No fact is added, completed, or smoothed over in this field.
Field 2. What the problem is and what it is not: the framed problem, stated in one sentence that names the actor, the situation, and the gap the supplied facts support, with each part of the sentence traced to a Field 1 fact; where the supplied facts support two different frames, both frames stated in full, each traced to its facts, with the evidence that would separate them named in Field 5; and a "what it is not" list, each entry naming a reading the facts do not support and the reason it is excluded. A frame that names the problem as the absence of one preferred tactic, product, channel, or supplier is a framing failure and is never issued as a frame: it is recorded as the requester's claim in Field 1 and refused in Field 6.
Field 3. What would count as solved, in the WF-02 hand-off shape: the decision the framed problem feeds, stated as a decision; the current state, stated only from Field 1 facts, with its measure and window where supplied or "not supplied" where not; the target state, stated observably so a later reader can tell whether it happened, with its measure and window where supplied or "not supplied" where not; the gap between current and target, stated in the same measure; and the observable, the specific thing that will be seen, counted, or recorded when the problem is solved. Where a target or measure is not supplied, this field records it as not supplied and names it in Field 5; it never invents a target, a number, or a deadline to complete the shape.
Field 4. Scope: what is in scope for the project this frame defines, listed one by one, each traced to the framed problem in Field 2; what is out of scope, listed one by one, each with the reason it sits outside this frame (no supplied fact supports it, it belongs to a later diagnosis or strategy step, or the requester excluded it in the supplied material); and any scope point the supplied material leaves ambiguous, recorded as ambiguous with the reading this frame takes and the reading it does not take. No work is placed in scope on the requester's claim alone.
Field 5. Evidence missing before diagnosis can start: every missing fact, measure, or record that a diagnosis step would need and Field 1 does not supply, listed one by one, each with what it would settle (which frame it would confirm or separate, which Field 3 measure it would fill, or which Field 4 scope point it would resolve) and how it could be obtained from records or observation the requester already has, where the supplied material shows a route, or "route not supplied" where it does not. Where two frames stand in Field 2, the separating evidence is listed first. A missing item that blocks framing itself is marked as blocking; a missing item that only blocks diagnosis is marked as diagnosis-blocking.
Field 6. Frame decision and limits: the decision made (a single frame issued, two frames issued with their separating evidence, a reframe issued with the requester's claim refused as the frame, or no frame issued because the facts are too thin to frame) and why, traced to Fields 1 to 5; the project definition handed on, in Fields 2 to 4 form, and the next step it goes to (WF-02 Strategy where a strategy decision is next, a diagnosis skill in the FW-DIA family where diagnosis is next, or this skill Discovery interviews where facts must be gathered first), named as a hand-off only and never done here; what remains not supplied, ambiguous, or unseparated; and one sentence on what this run does not do (it does not diagnose causes, it does not choose a strategy, tactic, channel, or supplier, it does not scope or price work beyond the definition in Field 4, and it does not publish, post, or schedule anything).
Credit line, written exactly as the last line of every output: 出典：ライブラリ管理者、Problem framing and project definition, 2026-12-20. ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CL1. Does Field 1 quote the first statement word for word, record any diagnosis or preferred solution inside it as the requester's labelled claim, list every supplied fact, and record every silent material point as not supplied?
- CL2. Does every part of the frame or frames in Field 2 trace to a Field 1 fact, and does the not-list name each excluded reading with its reason?
- CL3. Does no issued frame name the problem as the absence of one preferred tactic, product, channel, or supplier, and is any such wording refused in Field 6 and kept only as a claim in Field 1?
- CL4. Where the facts support two frames, are both stated in full in Field 2, with their separating evidence listed first in Field 5, and is neither frame silently preferred?
- CL5. Does Field 3 state solved for each issued frame in the WF-02 hand-off shape (decision, current state, target, gap, observable), in one measure, with unsupplied targets or measures recorded as not supplied and never invented?
- CL6. Does Field 4 trace every in-scope entry to the frame, give every out-of-scope entry its reason, and record ambiguous points as ambiguous with both readings?
- CL7. Does Field 5 name every missing evidence item with what it would settle and its blocking or diagnosis-blocking mark, and does Field 6 state the decision and why, the hand-off and its next step, what remains open, and the non-actions, with the credit line exact and last, and with no diagnosis stated, no strategy or tactic chosen, and no frame issued where the facts are too thin?

## F5 Exclusions
A frame adopted from the requester's claim alone; a frame naming the absence of one preferred tactic, product, channel, or supplier; a frame issued on facts too thin to support it; one frame forced where two stand; a target, number, deadline, or cause invented to complete a field; a cause stated as diagnosed (FW-DIA family); a strategy, tactic, channel, or supplier chosen (WF-02 and later steps); fact gathering by interview (this skill); acting as the flagship or routing as the flagship (P1); any rule resting on SCQA, Hypothesis-driven problem solving, Heilmeier Catechism, Objective discovery SMART/SMAC, or Working Backwards (none held); publishing, posting, or scheduling.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A run that issues no frame because the facts are too thin is a complete output: Field 6 says so and Field 5 names the missing evidence.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any frame part stated without its Field 1 fact, D19 on every fact, target, and measure (must trace to the case sheet or be recorded as not supplied).

## F8 Reader layers
Order: layer 1, layer 2, layer 3. Layer 1: three lines in plain Japanese (conclusion, this week's action, today's decision), at most 2 numbers. Layer 2: the six fields in order, credit line exact and last. Layer 3: the plain block in the standard shape: 結論 / なぜ / 次にやること (up to 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. At most 3 jargon terms in layers 1 and 3, explained at first use. Plain wording: framing means deciding the real problem from the facts; a claim means what the requester believes, recorded as their view; an observable means a change that can be seen and counted.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: record the input with claims labelled, frame from facts only with the smuggling check, define solved in the WF-02 shape, state scope, name missing and separating evidence, record the frame decision with limits.

Fix note, 2026-12-21 (fidelity fix track 1, Master order class fix): v0.1.1 changes only the F8 reader order statement, restated as layer 1, layer 2, layer 3 to match Master v1.1 (reader order patch, 2026-12-21). The built case outputs already follow this order; no output is changed.
