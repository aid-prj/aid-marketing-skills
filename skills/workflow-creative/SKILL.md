---
name: workflow-creative
legacy_id: WF-03
description: "Step 3 of the campaign workflow: turn an approved strategy into draft creative and hand it to production. Use when the strategy is fixed."
version: "0.4.8"
---

# Workflow: Creative

## F1 Header block

FW ID: WF-03 | Framework: 03 Creative (Agency Workflow, step 3 of 8) | Author credit: workflow-creative only, in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.4.8 | Master: WF-03 Master v1.3 (settled 2026-12-20; v1.1 and v1.2 cures 2026-12-20), basis the WF-03 framework row drafted to the approved workflow specification (2026-12-20) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the one creative hand specified at F3. The Master limits this step to turning the approved strategy hand into a creative product in draft form and handing it to the production step; it re-decides no strategy and produces nothing itself. The plain explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside this step's scope. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

Pin: the WF-03 framework row (framework-row.md in this lane, drafted to the approved workflow specification, 2026-12-20; record wf-approval-2026-12-20.md) and the strategy step's build as this step's receiving side. This step is original to this workflow. No book, no external author, and no published creative method is a source, and the content of the strategy hand beyond its field names, and of the Perception Flow Model, is not restated here; those keep their own Masters.
Evidence labels: [A] the framework row's own content, [C] a source case (none supplied), [I] interpretation, [P] named practitioner material (none used), [W] workflow design choice. Every sourced rule carries its locator (the framework row; the WF amendments record).
Absent evidence is written "not supplied" (in Japanese reader text: まだ決まっていない, or 材料なし), never filled in, never inferred. A gap in the strategy hand is never filled by guessing. For tactical campaigns arriving from a verbal executive mandate without a formal `workflow-strategy` hand, apply the **Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01)**: capture (1) target buyer, (2) single core message, (3) budget ceiling, and (4) named approver in 1 turn, stamp `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH`, and allow creative drafting to proceed (escalate to Chain C1 only if positioning itself is disputed). The Lightweight Campaign Entry Bridge does not waive the written brand sheet required under Required Evidence Inputs.


### Plain-Japanese Corporate Lead & Collapsible Audit Footer (UX-C5-03)
- Open every Japanese corporate output with a concise plain-Japanese executive lead (`クリエイティブ制作ブリーフの要点：誰に・何を・予算上限・承認者`) before structured hand fields.
- Place internal English workflow verification codes in an optional collapsible footer (`<details><summary>検証メモ（任意）</summary>...</details>`).
## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Creative** (`workflow-creative`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Step 3 of the campaign workflow: turn an approved strategy into draft creative and hand it to production. Use when the strategy is fixed):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).
5. **Written brand sheet**: The brand's written Brand Holotype Model sheet, as defined by [brand-holotype](../brand-holotype/SKILL.md), or an equivalent written brand sheet supplied by the brand owner (current cycle).
   - **Objective:** Every draft is recognizably on-brand from the first version.
   - **Why It Matters:** Drafts made without a written brand sheet come out generic and off-brand, and have to be redone.
   - **Guiding Principle:** Before generating any draft, including creative ideas, headlines, body text, pictures, and layouts, read the written brand sheet and confirm that it contains voice, visual identity, do's and don'ts, and target. A blank field, a placeholder, or an oral description counts as missing. If the sheet is absent or any field is missing, stop and return `HOLD: Research Required`, name every missing field, and point to `brand-holotype` to build or complete the sheet. Do not infer missing brand decisions. This check applies to standard runs, solo mode, and the Lightweight Campaign Entry Bridge.
   - **Example Implementation:** A client with a font and UI product requested ad drafts before any brand sheet existed. The request returned `HOLD: Research Required` and listed voice, visual identity, do's and don'ts, and target as missing, with a referral to `brand-holotype`. No ad draft was generated. Drafting could begin only after the client supplied a written brand sheet containing all four fields.

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

<!-- BEGIN OUTPUT SPEC -->
[W] Table=Output specification | Field=Received strategy check | Type=the strategy hand named as received, with the owner's approval of the strategy confirmed as recorded in it, and each gap in it named, or none | Allowed unknowns=a gap is named and returned to the strategy step, never filled by guessing; a hand without the owner's strategy approval recorded is not received, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off | Dependencies=the strategy hand as handed over | Next decision=a hand without the recorded strategy approval stops this step at HOLD and goes back to the strategy step, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off
[W] Table=Output specification | Field=Decision carried in | Type=the strategy decision restated exactly as received from the strategy step, in one line; this step does not change it | Allowed unknowns=none: where the decision cannot be expressed as received, the decision line reads return to the strategy step, or stop, or refuse, with the reason | Dependencies=received strategy check | Next decision=production works from this decision and from no other; the creative product serves it and never replaces it
[W] Table=Output specification | Field=Exclusions surfaced | Type=the work this step never does, stated from section 13.3 as guidance early: re-deciding the strategy, the decision, the target perception, or the observable; filling a strategy hand gap by guessing, or starting creative work on a hand whose strategy approval is not recorded, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off; production; applying the plan-layer model as this step's framework, or writing the media plan; media selection and buying in detail; measurement, reporting, and launching; invented facts and promises; reviving a stopped or refused item; softening a refusal; a verdict that one route is cheaper or faster; never absorbed into the creative hand | Allowed unknowns=none: the exclusions are always stated | Dependencies=section 13.3 exclusions and the received strategy hand | Next decision=excluded work is decided by its own step or by the owner; this hand contains the creative product only
[W] Table=Output specification | Field=Creative idea | Type=the one creative idea, in one line, that carries the decision to the audience | Allowed unknowns=none where a creative hand is made; not applicable where the hand is a HOLD return | Dependencies=decision carried in and the gap | Next decision=the single idea the expression develops; a second idea is a second hand, not an addition to this one
[W] Table=Output specification | Field=Expression (the creative product) | Type=the expression in producible draft detail: the exact words of every headline and body text, each picture described in words, and the layout or sequence written in words, in the form and size the strategy hand names | Allowed unknowns=a detail the hand does not fix may read not supplied; production is never left to invent words, pictures, or claims | Dependencies=creative idea | Next decision=the production step produces from this field without inventing; anything not written here is not produced
[W] Table=Output specification | Field=Perception move | Type=how the expression moves the audience from current perception to target perception across the gap, element by element, worked from the Perception Flow Model as the plan-layer reference the hand carries | Allowed unknowns=not supplied, or provisional marked provisional, where the hand carries no basis for an element's move | Dependencies=decision carried in, current and target perception, and the gap, all as received | Next decision=shows why each element of the expression exists; an element with no move is removed
[W] Table=Output specification | Field=Stop or refuse check | Type=every item in the strategy's stop or refuse field checked by name against the expression, in words, in pictures, and in implication, with the result stated item by item; plus any element this step itself refuses, carried as a refusal | Allowed unknowns=none | Dependencies=the strategy hand's stop or refuse field and the finished expression | Next decision=nothing stopped or refused reaches production in any form; a refusal here is lifted only by the strategy step or by the owner at the approval point, recorded in the hand
[W] Table=Output specification | Field=Claim check | Type=every claim in the expression listed and traced to the fact in the brief or the strategy hand that carries it; a claim no fact carries is removed, or the element carrying it is refused | Allowed unknowns=none: an untraced claim never passes silently | Dependencies=the brief facts as carried in the strategy hand | Next decision=production may use only the claims that pass this check, in the words this check passed
[W] Table=Output specification | Field=Observable carried forward | Type=the observable measurement will check, restated from the strategy step unchanged, with its unit, its comparison point, and its measurement window; plus any element of the expression that would change what will be counted, named, or none | Allowed unknowns=parts may read not supplied exactly as they arrived; no part is completed by invention here | Dependencies=the strategy hand | Next decision=measurement later reports against this observable and no other; an element named here is removed before production
[W] Table=Output specification | Field=Rejected directions | Type=the creative directions considered for this hand and not used, named one by one with the reason in one line, or none | Allowed unknowns=none where directions were considered | Dependencies=creative idea | Next decision=production and later steps do not revive a rejected direction without returning to this step
[W] Table=Output specification | Field=Human approval point | Type=the owner approves the creative product in this draft form before production starts; no approval means no production | Allowed unknowns=none allowed to pass silently: if no approver is named in the hand, the creative hand is marked HOLD and returned to the strategy step | Dependencies=whole hand | Next decision=production starts only after this approval
[W] Table=Output specification | Field=Time and cost (agency vs own route) | Type=deadline, and the time and money for each route as stated in the strategy hand or the brief; temporary input alias for this version only: accept the previous parenthetical label, namely the earlier Time and cost label that compared an agency with the originating organization, and read that field as Time and cost (agency vs own route); always write Time and cost (agency vs own route) in output, matching the strategy, creative, and production steps; this alias will be removed in the next minor version, v0.5.0 | Allowed unknowns=not supplied, route by route | Dependencies=the hand's stated limits | Next decision=a route is chosen on stated facts, never on an invented saving
[W] Item=Decision trail | Value=Every fact in the hand traces to the strategy hand or is marked not supplied or provisional. A change to the decision, the target perception, or the observable reopens the strategy step, not this step; a change to the expression reopens this step and its approval.
Credit: workflow-creative.
<!-- END OUTPUT SPEC -->

The twelve fields are produced in the block's order: Received strategy check; Decision carried in; Exclusions surfaced; Creative idea; Expression (the creative product); Perception move; Stop or refuse check; Claim check; Observable carried forward; Rejected directions; Human approval point; Time and cost (agency vs own route). After the framework output, every output carries the plain explanation block, then the multiple-choice next steps tied to the chain, and the credit line as the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)

[W] ID=ST1 | Yes/no question=Is the received hand the strategy hand with the owner's approval of the strategy recorded in it, and is every gap in it named and returned to the strategy step rather than filled by guessing? | Failure behavior=name the gap or the missing approval, and where it is the approval make the output a HOLD return to the strategy step, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off
[W] ID=ST2 | Yes/no question=Is the decision carried in exactly as received, in one line, with no re-deciding of the strategy anywhere in the idea or the expression? | Failure behavior=restore the decision as received and remove any element that serves a different decision, or return to the strategy step
[W] ID=ST3 | Yes/no question=Is the creative idea stated in one line, and is the expression written in producible draft detail, exact words and described pictures, so the production step can produce it without inventing? | Failure behavior=write the missing words or picture description, or mark the detail not supplied where the hand does not fix it
[W] ID=ST4 | Yes/no question=Does the perception move tie each element of the expression to the gap between current and target perception as received, with no element left without a move? | Failure behavior=remove the element with no move, or mark its move not supplied where the hand carries no basis
[W] ID=ST5 | Yes/no question=Is every item in the strategy's stop or refuse field checked by name against the expression in words, pictures, and implication, with none present, and is any refusal by this step carried as a refusal and not softened? | Failure behavior=remove the revived item from the expression and restore the refusal in its plain form
[W] ID=ST6 | Yes/no question=Is every claim in the expression traced to a fact the brief or the strategy hand carries, with untraced claims removed or their elements refused? | Failure behavior=remove the untraced claim, or refuse the element carrying it, and record which
[W] ID=ST7 | Yes/no question=Is the observable carried forward unchanged, with unit, comparison point, and window as received, and does no element of the expression change what will be counted? | Failure behavior=restore the observable as received and remove the element that changes the counting, or return to the strategy step
[W] ID=ST8 | Yes/no question=Do the plain layers claim no more than the framework output, does the output end with the plain block, then the multiple-choice next steps tied to the chain, then the credit line character exact as the last line? | Failure behavior=rewrite the ending in that order and restore the credit line

Each item is answered yes or no against the finished output. Any no triggers that item's failure behaviour before the output is released. The run is recorded through the F9 gate, never printed inside an output.

## F5 Exclusions (named; from the Master, section 13.3)

- Re-deciding the strategy, changing the decision, the target perception, or the observable: those are the strategy step's, and a change there reopens the strategy step.
- Filling a strategy hand gap by guessing, or launching unapproved creative. (Tactical Entry Bridge / UX-C5-01: when a verbal executive mandate lacks a formal strategy hand, lock the 4-Item Mini Strategy Lock in 1 turn under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and draft creative while gating final launch on Owner sign-off; escalate to Chain C1 only if positioning itself is disputed.)
- Production: shooting, filming, printing, building, final editing, and export. That is the production step; this step hands a draft product only.
- Applying or restating the Perception Flow Model as this step's own framework, or writing the media plan: this step works from the reference the hand carries; media is step 05.
- Media selection and buying in detail: step 05.
- Measurement, reporting, and launching or publishing anything: later steps. This step only carries the observable forward.
- Invented audience facts, perception facts, product facts, or numbers, and any promise that the creative will work.
- Reviving anything the strategy stopped or refused, in words, in a picture, or by implication, including a softer version of the same claim.
- Softening a refusal into a caution, a delay, or a smaller version of the refused thing.
- A verdict that the agency route or the own route is cheaper or faster: the row supports recording stated time and cost only.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs beyond the the production step hand the F3 fields carry, no production, media, or measurement content in front of or instead of the creative hand itself.

## F7 Deviation classes (carried verbatim; checked on every build and every output)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

Line specific notes: D9 binds hardest on new framework material and on the received hand's own content, which is used as received and never restated as this step's doctrine; D13 binds on production, media, and measurement content; D17 and D19 bind on claims in the expression, which trace to brief facts or are removed; D5 is read in this line's prescribed form (opening decision line first, plain block after the framework output, per the build brief and section 16 of the Master).

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Order: first the opening decision line, then the full framework output, then the plain explanation block, then the multiple-choice next steps tied to the chain, ending with the prescribed credit line as the last line.
- Opening decision line: one line only; the decision, the HOLD return, the stop, or the refusal first; no evidence tags or rule numbers; never claims more than the framework output.
- Framework output: the twelve F3 fields in order.
- Plain explanation block: the fixed form, conclusion / why / next steps (up to 3, this week) / how to tell the staff. It is explanatory and is not the Master's framework content. Its next steps stay inside this step's scope: checking a strategy hand fact, confirming the approver, preparing the hand for the production step. Naming the owner's own open decision as theirs is allowed, with later steps gated on it; deciding it for them is not.
- Multiple-choice next steps: the chain's real options for the case (proceed to the production step with the creative hand as written; return to the strategy step for a named gap or a missing strategy approval; stop or refuse, with the reason), with the option the decision takes marked.
- Hard terms: at most 3 in the reader layers combined per output, each explained in plain words inside its sentence at first use.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3 (field order and completeness, credit line character exact and last), F4 (all eight items answered), F5 (no excluded material), F6 (nothing beyond the specified output), and F8 (layer order, caps, no leakage), plus the deviation sweep F7 and the shape gate S1 to S5. The result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.

## F10 Test hooks

The Master's section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage

Internal tags ([A]/[C]/[I]/[P]/[W]), element IDs, edge IDs, self-check IDs, test IDs, queue line numbers, and builder commentary never appear in reader facing output.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (how the skill runs; Master section 7 order)

Step 1: first run the written brand sheet check in Required Evidence Inputs and stop if it returns `HOLD: Research Required`. Then read the strategy step's strategy hand as received, confirm the owner's strategy approval is recorded in it, and check it for gaps. A missing approval stops the step at HOLD: write the HOLD return and end, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off. A decisive gap returns the same way.
Step 2: restate the decision exactly as received, in one line. If it cannot be expressed as received, return to the strategy step with the reason.
Step 3: write the one creative idea in one line, serving the decision.
Step 4: write the expression in producible draft detail: exact words, pictures described, layout or sequence in words, form and size as the hand names.
Step 5: write the perception move, element by element, from the hand's perceptions and gap; remove any element with no move.
Step 6: run the stop or refuse check by name against the expression, then the claim check against the brief facts. Remove or refuse what fails; never soften a refusal.
Step 7: carry the observable forward unchanged, name and remove any element that changes the counting, and write the rejected directions, the approval point, and time and cost as stated. Assemble in the section 2S order, run the F4 self-check, and record it through F9.
Working rules that bind every run:
- A strategy hand without its approval recorded stops at HOLD (Master edge C-E1); no creative work starts on it, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off.
- The expression serves the decision exactly as received (Master edge C-E2); re-deciding is a return to the strategy step.
- Nothing stopped or refused appears in the expression in any form (Master edge C-E3).
- Every claim traces to a brief fact (Master edge C-E4).
- The observable is carried unchanged, and no element changes the counting (Master edge C-E5).
- No approval of the creative, no production (Master edge C-E6).
- Time and cost are recorded facts. No route is ever declared cheaper or faster.

## Elements (labels and definitions carried from Master section 3)

EL1 Approved strategy hand: the strategy step's hand with the owner's strategy approval recorded; a missing approval stops the step at HOLD, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off.
EL2 Decision carried in: the strategy decision restated exactly, in one line; the idea serves it, never replaces it.
EL3 Creative idea: the one idea carrying the decision, in one line; executions belong to the expression.
EL4 Expression: the creative product in producible draft detail; the finished artifact is the production step's output, not this step's.
EL5 Perception move: how each element moves current perception toward target perception; an element with no move is removed.
EL6 Stop or refuse check: every stopped or refused item checked by name, in words, pictures, and implication; a refusal is never softened.
EL7 Claim check: every claim traced to the fact that carries it; an untraced claim is removed or its element refused.
EL8 Observable carried forward: the strategy step's observable, unchanged; an element that changes the counting is removed.
EL9 Rejected directions: directions considered and not used, with reasons; production does not revive them.

## Conflicts register

- C-1: the basis is this workflow's authoring record, not an external text. This skill's filling rules are workflow design, labelled as such in the Master, and are never presented as an external author's doctrine.
- C-2: no documented source case exists. Constructed teaching material in the Master is labelled constructed and is never presented as a real client's creative work.

## Solo mode (workflow extension, chartered by Master v1.3 amendment 2026-12-21)

This section is the runtime form of the Master amendment named in its heading. It is this workflow's extension, not an external author's doctrine, and it does not add to, remove from, or reorder F3, F4, or F5, which stand exactly as issued in this version.

Run solo mode when the reader is the owner and the worker in one person: a small shop owner, a person about to open a business, or a staffer running marketing alone, making their own creative work or briefing one helper. In solo mode:
1. First run the written brand sheet check in Required Evidence Inputs and stop if it returns `HOLD: Research Required`. Receive only the reader's written strategy page. If it has no dated approval line stating the strategy is decided, do not receive it: hold and return it, naming that as the gap, unless the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01) is invoked for a verbal executive mandate, in which case draft creative under `PROVISIONAL STRATEGY LOCK - OWNER SIGN-OFF REQUIRED BEFORE LAUNCH` and gate final launch on Owner sign-off.
2. Restate the strategy decision from that page exactly as written, in one line, at the head of the creative hand. Do not reword it into something stronger or softer.
3. If the creative work needs a different target perception or observable, stop: that change belongs on the strategy page as a new dated decision line, made before creative work resumes.
4. Name every other gap and return it to the strategy page. Never fill a gap by guessing inside the creative work.

The output in this mode keeps the fixed reader order: the 3-line box first, then the full framework output at F3, then the plain block (conclusion, why, next steps up to 3 this week, how to tell the staff), with the credit line exact and last.

## Changelog

v0.1.0 (2026-12-20): first compiled skill for WF-03, built against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's section 2S block and re verified by extraction comparison; F4 is the Master's section 13.1 list in full, in order.
v0.2.0 (2026-12-20): reissued against Master v1.1 under the standard workflow review-substitute authoring approval, round 2. The chain's steps are named in words, never by framework ID, in the F3 specification, the F4 self-check, the F5 exclusions, and this skill's own prose; the case outputs are reissued as v1.1 in the same words. The credit line order is unchanged (the standing form governs, per the parent decision of 2026-12-20 recorded in the Master v1.1 changelog). F3, F4, and F5 are re-spliced verbatim from Master v1.1.
v0.3.0 (2026-12-20): reissued against Master v1.2 in the same round, on the substitute judge's round 2 verdict. F3 is re-spliced verbatim from Master v1.2 section 2S and now carries twelve fields, the exclusions surfaced field standing immediately after Decision carried in, so shape rule S2 is instructed at the head of the output specification. The credit line order is unchanged (the standing form governs, per the parent decision of 2026-12-20).

v0.4.0 (2026-12-21): reissued against Master v1.3 under the value fix (governed partly read: the settled step reached the solo reader mainly as pipeline paperwork). One addition: the solo mode section, the runtime form of the Master v1.3 amendment of 2026-12-21, marked as this workflow's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

v0.4.4 (2026-12-28): Batch A Round 2 BA-R2-002. Procedure Step 1, the Working rules HOLD rule (Master edge C-E1), and EL1 now carry the explicit exception for the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01): creative drafting proceeds under PROVISIONAL STRATEGY LOCK, and final launch stays gated on Owner sign-off. The HOLD stop otherwise stands.
v0.4.5 (2026-12-28): Batch A Round 3 BA-R3-001. The F3 Received strategy check and Exclusions surfaced fields, the F4 ST1 failure behavior, and Solo mode step 1 now carry the same explicit exception for the Lightweight Campaign Entry Bridge (4-Item Mini Strategy Lock / UX-C5-01): creative drafting proceeds under PROVISIONAL STRATEGY LOCK, and final launch stays gated on Owner sign-off. The HOLD stop otherwise stands.
v0.4.7 (2026-12-29): Required a written brand sheet before any draft generation, added an anonymized worked example, and replaced organization-specific wording with generic wording.
v0.4.8 (2026-12-29): Aligned the Time and cost field label across strategy, creative, and production, added a temporary input alias, and replaced any remaining organization-specific wording with generic wording.
