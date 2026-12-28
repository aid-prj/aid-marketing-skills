---
name: workflow-strategy
legacy_id: WF-02
version: "0.4.2"
description: "Step 2 of the campaign workflow: decide the approach from an approved brief and hand it to planning. Use when a brief is approved and creative work has not begun."
---

# Workflow: Strategy

## F1 Header block

FW ID: WF-02 | Framework: 02 Strategy (Agency Workflow, step 2 of 8) | Author credit: workflow-strategy only, in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.4.2 (closed-loop Chain 1 routing, 2026-12-28) | Master: WF-02 Master v1.1 (settled 2026-12-20), basis the approved WF-02 row (recorded approval with amendments, 2026-12-20) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the one strategy hand specified at F3. The Master limits this step to deciding the approach from the approved brief and handing it to the plan step; it defines no new framework and does the plan step's job nowhere. The plain explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside this step's scope. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

Pin: the approved WF-02 row (recorded approval with amendments, 2026-12-20; record wf-approval-claude-2026-12-20.md) and the drafted row it approved (workflow-map-rows-wf02-wf06-wf07-2026-12-20.md, WF-02 section). This step is original to this workflow. No book, no external author, and no published strategy framework is a source, and the content of the strategy skills this step routes into is not restated here; those skills keep their own Masters.
Evidence labels: [A] the approved row's own content, [C] a source case (none supplied), [I] interpretation, [P] named practitioner material (none used), [W] workflow design choice. Every sourced rule carries its locator (the approved row, WF-02 section).
Absent evidence is written "not supplied" (in Japanese reader text: まだ決まっていない, or 材料なし), never filled in, never inferred. A gap in the brief is returned to 01, never filled by guessing.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Workflow: Strategy** (`workflow-strategy`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Step 2 of the campaign workflow: decide the approach from an approved brief and hand it to planning. Use when a brief is approved and creative work has not begun):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

<!-- BEGIN OUTPUT SPEC -->
[W] Table=Output specification | Field=Received brief check | Type=the approved 01 Brief named as received, with each gap in it named, or none | Allowed unknowns=a gap is named and returned to 01, never filled by guessing | Dependencies=the approved brief as handed over | Next decision=a brief with a decisive gap stops this step and goes back to 01
[W] Table=Output specification | Field=Decision | Type=the approach decided, in one line, before any creative exists | Allowed unknowns=none: where no approach can be decided on the brief as received, the decision line reads return to 01, or stop, or refuse, with the reason | Dependencies=received brief check and route taken | Next decision=the plan step works from this decision and from no other
[W] Table=Output specification | Field=Route taken | Type=the FICC quadrant loop first, then targeting, JTBD, and positioning, each marked used or not needed for this case, with the reason in one line | Allowed unknowns=none | Dependencies=the brief's facts | Next decision=shows which existing strategy skills did the work; no new framework is defined here
[W] Table=Output specification | Field=Current perception | Type=how the audience thinks of the business now, from brief facts only | Allowed unknowns=not supplied, or provisional marked provisional, where the brief carries no perception evidence | Dependencies=brief facts | Next decision=the starting point the plan must move from
[W] Table=Output specification | Field=Target perception | Type=how the audience is to think of the business after the work, in one line | Allowed unknowns=none where a decision is made; not applicable where the decision is return, stop, or refuse | Dependencies=decision | Next decision=the aim the plan step builds toward
[W] Table=Output specification | Field=Gap | Type=the distance between current perception and target perception, stated as what has to change in the audience's mind | Allowed unknowns=not applicable where the decision is return, stop, or refuse; there the gap field states the brief gap or the reason instead | Dependencies=current and target perception | Next decision=the plan step sizes its work against this gap
[W] Table=Output specification | Field=What to stop or refuse | Type=every current activity, claim, or direction this strategy stops or refuses, named one by one; where nothing is stopped, the field says so and why | Allowed unknowns=none | Dependencies=decision and route taken | Next decision=nothing stopped or refused is revived by the plan or by creative work
[W] Table=Output specification | Field=Observable measurement will check | Type=the one observable named before any work starts, with its unit, its comparison point, and its measurement window; target kept separate from anything already observed | Allowed unknowns=any of unit, comparison point, or window may read not supplied; no number is invented to complete the field | Dependencies=decision and target perception | Next decision=measurement later reports against this observable and no other
[W] Table=Output specification | Field=Plan-layer reference carried in the hand | Type=the Perception Flow Model named as the plan-layer reference the plan step works from | Allowed unknowns=none | Dependencies=whole hand | Next decision=the plan step, not this step, applies that model; this step only hands it in
[W] Table=Output specification | Field=Human approval point | Type=the owner approves the strategy before creative work starts; no approval means no creative work | Allowed unknowns=none allowed to pass silently: if no approver is named in the brief, the hand is marked HOLD and returned to 01 | Dependencies=whole hand | Next decision=creative work starts only after this approval
[W] Table=Output specification | Field=Time and cost (agency vs own route) | Type=deadline, and the time and money for each route as stated in the brief; temporary input alias for this version only: accept the previous parenthetical label, namely the earlier Time and cost label that compared an agency with the originating organization, and read that field as Time and cost (agency vs own route); always write Time and cost (agency vs own route) in output, matching the strategy, creative, and production steps; this alias will be removed in the next minor version, v0.5.0 | Allowed unknowns=not supplied, route by route | Dependencies=the brief's stated limits | Next decision=a route is chosen on stated facts, never on an invented saving
[W] Item=Decision trail | Value=Every fact in the hand traces to the approved brief or is marked not supplied or provisional. A change to the decision, the target perception, or the observable reopens this step; a change to wording alone does not.
Credit: workflow-strategy.
<!-- END OUTPUT SPEC -->

The eleven fields are produced in the block's order: Received brief check; Decision; Route taken; Current perception; Target perception; Gap; What to stop or refuse; Observable measurement will check; Plan-layer reference carried in the hand; Human approval point; Time and cost (agency vs own route). After the framework output, every output carries the plain explanation block, then the multiple-choice next steps tied to the chain, and the credit line as the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)

[W] ID=ST1 | Yes/no question=Is the brief the approved 01 Brief, and is every gap in it named and returned to 01 rather than filled by guessing? | Failure behavior=name the gap, and where it is decisive make the decision line a return to 01
[W] ID=ST2 | Yes/no question=Did the FICC quadrant loop run first, with targeting, JTBD, and positioning each marked used or not needed with its reason, and no new framework defined? | Failure behavior=restore the route order and remove any new framework material
[W] ID=ST3 | Yes/no question=Is the decision stated in one line, made before any creative exists, with no creative, media detail, or plan sequencing inside the hand? | Failure behavior=remove the next step's work and restate the decision in one line
[W] ID=ST4 | Yes/no question=Are current perception, target perception, and the gap each stated from brief facts, or marked not supplied or provisional where the brief carries nothing? | Failure behavior=mark the unsupported field not supplied or provisional and remove any invented perception fact
[W] ID=ST5 | Yes/no question=Is what to stop or refuse named explicitly, with any refusal carried as a refusal and not softened? | Failure behavior=restore the stop or refusal in its plain form
[W] ID=ST6 | Yes/no question=Is the observable measurement will check named before work starts, with unit, comparison point, and window stated or marked not supplied, and target kept separate from observed? | Failure behavior=write not supplied for the missing part and remove any invented number
[W] ID=ST7 | Yes/no question=Does the hand name the Perception Flow Model as the plan-layer reference for the plan step, without applying it here? | Failure behavior=name the reference and remove any application of it from the hand
[W] ID=ST8 | Yes/no question=Do the plain layers claim no more than the framework output, does the output end with the plain block, then the multiple-choice next steps tied to the chain, then the credit line character exact as the last line? | Failure behavior=rewrite the ending in that order and restore the credit line

Each item is answered yes or no against the finished output. Any no triggers that item's failure behaviour before the output is released. The run is recorded through the F9 gate, never printed inside an output.

## F5 Exclusions (named; from the Master, section 13.3)

- Defining a new framework, model, or taxonomy: this step routes into the existing strategy skills and defines none.
- Filling a brief gap by guessing, or proceeding on a brief whose decisive gap is open: gaps return to 01.
- Creative work, copywriting, design, and production: steps 03 and 04.
- Applying the Perception Flow Model, sequencing the work, or writing the plan: that is the plan step's job; this step only hands the model in as its reference.
- Media selection and buying in detail: step 05.
- Measurement and reporting: later steps. This step only names the observable they will check.
- Invented audience facts, perception facts, market facts, or numbers, and any promise that the strategy will work.
- Softening a stop or a refusal into a caution, a delay, or a smaller version of the refused thing.
- A verdict that the agency route or the own route is cheaper or faster: the row supports recording stated time and cost only.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs beyond the plan step hand the F3 fields carry, no creative, tactic, plan, or execution content in front of or instead of the strategy hand itself.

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

Line specific notes: D9 binds hardest on new framework material and on the routed skills' own content, which is used through those skills and never restated here; D13 binds on plan, creative, and media content; D17 and D19 bind on perception facts, which come from the brief or are marked not supplied or provisional; D5 is read in this line's prescribed form (opening decision line first, plain block after the framework output, per the build brief and section 16 of the Master).

## F8 Reader layers (fixed shape; Master sections 15 and 16)

Order: first the opening decision line, then the full framework output, then the plain explanation block, then the multiple-choice next steps tied to the chain, ending with the prescribed credit line as the last line.
- Opening decision line: one line only; the decision, the return, the stop, or the refusal first; no evidence tags or rule numbers; never claims more than the framework output.
- Framework output: the eleven F3 fields in order.
- Plain explanation block: the fixed form, conclusion / why / next steps (up to 3, this week) / how to tell the staff. It is explanatory and is not the Master's framework content. Its next steps stay inside this step's scope: checking a brief fact, confirming the approver, preparing the hand for the plan step. Naming the owner's own open decision as theirs is allowed, with later steps gated on it; deciding it for them is not.
- Multiple-choice next steps: the chain's real options for the case (proceed to the plan step with the hand as written; return to 01 for a named gap; stop or refuse, with the reason), with the option the decision takes marked.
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

Step 1: read the approved 01 Brief as received and check it for gaps. A decisive gap stops the step: write the return hand and end.
Step 2: run the FICC quadrant loop first, through the existing FICC skill. Record its reading in the route field.
Step 3: run targeting, JTBD, and positioning only as the case needs, through the existing skills; mark each used or not needed, with the reason.
Step 4: write the decision in one line, then current perception, target perception, and the gap, from brief facts only.
Step 5: write what to stop or refuse, named one by one; a refusal is written as a refusal.
Step 6: name the observable, the plan-layer reference, the approval point, and time and cost as stated in the brief. Assemble in the section 2S order, run the F4 self-check, and record it through F9.
Working rules that bind every run:
- A decisive brief gap returns the hand to 01 (Master edge S-E1); nothing is guessed.
- The FICC quadrant loop runs first (Master edge S-E2); later routes follow only as needed.
- Target perception and gap follow from the decision (Master edge S-E3).
- Nothing stopped or refused is revived downstream (Master edge S-E4).
- Measurement reports against the observable named here and no other (Master edge S-E5).
- No approval, no creative work (Master edge S-E6).
- Time and cost are recorded facts. No route is ever declared cheaper or faster.

## Elements (labels and definitions carried from Master section 3)

EL1 Approved brief: the 01 Brief as handed over; a gap is named and returned, never filled.
EL2 Decision: the approach in one line, before any creative exists; a plan is not a decision.
EL3 Route: FICC first, then targeting, JTBD, positioning as needed; no new framework.
EL4 Current perception: the audience's view now, from brief facts or marked not supplied or provisional.
EL5 Target perception: the audience's view the work aims at, in one line.
EL6 Gap: what has to change in the audience's mind; on a return, stop, or refuse hand it carries the brief gap or the reason.
EL7 Stop or refuse: named one by one; a refusal is never softened.
EL8 Observable: the one measure named before work starts, target separate from observed.
EL9 Plan-layer reference: the Perception Flow Model, handed in, never applied here.

## Conflicts register

- C-1: the basis is an approved authoring record for this workflow, not an external text. This skill's filling rules are workflow design, labelled as such in the Master, and are never presented as an external author's doctrine.
- C-2: no documented source case exists. Constructed teaching material in the Master is labelled constructed and is never presented as a real client's strategy.

## Solo mode (workflow extension, chartered by Master v1.1 amendment 2026-12-21)

This section is the runtime form of the Master amendment named in its heading. It is this workflow's extension, not an external author's doctrine, and it does not add to, remove from, or reorder F3, F4, or F5, which stand exactly as issued in this version.

Run solo mode when the reader is the owner and the worker in one person: a small shop owner, a person about to open a business, or a staffer running marketing alone. In solo mode:
1. Start from the reader's one-page written brief, never from a conversation summary or from memory. If no written brief exists, hold and name that as the gap.
2. Check the dated approval line on the brief page. Without it, the brief is not received and the step holds.
3. Name each gap in the brief and send it back to the brief page to be filled or marked not supplied there. Never fill a gap inside the strategy output.
4. Run the routes named at F3 in their settled order, and state the approach in one line before any creative exists, or give the decision as return, stop, or refuse with the one reason.

The output in this mode keeps the fixed reader order: the 3-line box first, then the full framework output at F3, then the plain block (conclusion, why, next steps up to 3 this week, how to tell the staff), with the credit line exact and last.

## Root-Problem & Strategic Decision Skill Group (workflow routing layer, v0.4.0, 2026-12-28)

This section is a workflow routing layer upgraded in v0.4.0 to wire the complete closed-loop Chain 1. It organizes and sequences existing skills that this step routes into and receives returns from. It defines no new framework, restates none of the routed skills' content, and does not add to, remove from, or reorder the F3 output fields, F4 self-check, or F5 exclusions, which stand as issued. The routed skills keep their own sources and rules.

Chain 1 runs in this fixed closed-loop sequence:

### Pre-Stage 0: Problem-Type & Evidence Gate

Runs before any causal root-problem diagnosis so the team neither forces linear causal trees onto Complex/Chaotic problems nor builds analysis on thin or invented facts.
1. cynefin-problem-routing: classify the incoming problem as Clear, Complicated, Complex, Chaotic, or Confused BEFORE entering Stage 0.
   - Clear or Complicated: proceed through Pre-Stage 0 intake into Stage 0.
   - Complex: hold linear root-cause diagnosis and run parallel safe-to-fail probes (pdca-pdsa-cycle, pretotyping) to surface repeatable patterns before entering Stage 0.
   - Chaotic: stabilize immediately first to stop active damage, then re-triage with cynefin-problem-routing once stability is restored.
   - Confused: decompose into sub-problems and classify each before routing.
2. front-door-triage: enforce the thin-facts gate (route INTAKE FIRST if primary facts are missing).
3. problem-framing + evidence intake: frame the problem cleanly and ground it in primary evidence using research-protocol, recency-rules, switch-interview-four-forces, the-mom-test, and evidence-inference-hypothesis-rules.

### Stage 0: Pre-Quadrant Root-Problem Diagnosis (Fix One Layer Up)

Mandatory for Clear and Complicated unverified problems (probes first for Complex), running strictly before ficc-strategy-quadrant so no Strategy Quadrant is built on a surface symptom or an unverified governing assumption. Skip Stage 0 only when a completed, evidence-audited Stage 0 record for the current problem is already attached to the brief.

Order inside Stage 0:
1. current-reality-tree: list 5 to 10 concrete Undesirable Effects, connect them with explicit If-Then sufficiency logic, find the converging branches, and isolate the 1 or 2 root causes that drive most symptoms.
2. double-loop-learning: take the root cause, surface the governing variables (policies, metrics, assumptions, incentives), test each assumption with primary evidence through evidence-verified Five Whys, and rewrite the rule or process one layer up instead of patching the symptom.
3. meadows-leverage-points: place the planned fix on the leverage scale, from weakest (parameters, numbers, buffers) through mid-level (feedback loops, information flows) to strongest (rules, goals, paradigms), and confirm the fix is not a weak parameter tweak where a rule, goal, or paradigm shift is needed.

Used alongside, as the case needs: toyota-a3 (one problem worked on one page), kepner-tregoe-rational-processes (is / is-not problem analysis), theory-of-constraints (the one bottleneck, and the handoff when a root cause is a capacity or flow constraint), poka-yoke (a device that stops the rewritten error recurring), problem-framing (stating the problem before solving it), and issue-tree-hypotheses (breaking a problem into testable branches).

Stage 0 exit: the underlying root problem and its governing assumption are verified, and the intervention level is checked.

### Stage 0-to-1: Market Reality Bridge

Translates the verified root problem and chosen intervention level from Stage 0 into a source-of-business and competitive market diagnosis before entering ficc-strategy-quadrant Step 0:
- jobs-based-competition and substitution-in-use (what customers actually hire and fire)
- constraint-closest-to-sales (where revenue conversion is actually blocked)
- strategy-canvas and porters-five-forces (competitive curve and industry structure)
- marketing-reality-check (commercial and execution reality check)

### Stage 1: Strategy & Decision Construction

ficc-strategy-quadrant is mandatory first and is never bypassed. The F3 route order stands: run the FICC quadrant loop first, then targeting, JTBD, and positioning as the case needs.
1. ficc-strategy-quadrant (mandatory first): build the coherent four-box loop around purpose using the verified Stage 0 root problem and Stage 0-to-1 Market Reality Bridge diagnosis.
2. kernel-of-strategy and/or playing-to-win: sharpen the diagnosis, guiding policy, coherent actions, where-to-play, and how-to-win choices on top of the quadrant.
3. proact-decision-making: structure the decision (problem, objectives, alternatives, consequences, trade-offs).
4. rapid-daci-decision-roles: lock who recommends, agrees, performs, inputs, and decides.

### Stage 1-to-2: Risk & Economics Gate

Runs between the Stage 1 choice and Stage 2 so strategic-decision-check receives verified failure modes, load-bearing assumptions, and unit economics (feeding its Information and Reasoning elements):
- pre-mortem (ranked failure reasons, plan changes, early warning signs)
- playing-to-win ("What would have to be true" load-bearing assumptions)
- scenario-planning (leading indicators and signposts)
- unit-economics-and-ltv and/or unit-economics-cac-roas-backwards (commercial economics gate)
- rollback, probability-thinking, and kepner-tregoe-rational-processes (Potential Problem Analysis)

### Stage 2: Pre-Commitment Quality Gate & Journal

1. strategic-decision-check: test the six elements of Decision Quality (frame, alternatives, information, values and trade-offs, reasoning, commitment to action). The overall verdict is set by the single weakest element, never by averaging.
2. Owner approval: the human approval point in F3 still applies; no approval, no creative work.
3. decision-journal-and-kill-criteria: immediately upon commitment, record the pre-commitment prediction, load-bearing governing assumptions, calibrated confidence, leading indicators, scheduled review date, and pre-agreed state-plus-date kill/rollback criteria.

### Post-Decision Feedback Loop

After launch, close the loop through workflow-reporting, after-action-review, pdca-pdsa-cycle, and workflow-iteration:
- Compare observed outcomes against the locked pre-commitment prediction and leading indicators in decision-journal-and-kill-criteria.
- Whenever an outcome review invalidates a load-bearing governing assumption or triggers a pre-agreed kill/rollback criterion, route straight back to Stage 0 double-loop-learning to rewrite the governing rule one layer up rather than patching symptoms.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`strategy-and-target-lock.md`):** Save the locked target audience, positioning, offer, and constraints to `strategy-and-target-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `strategy-and-target-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `strategy-and-target-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `strategy-and-target-lock.md` changes, show the user the existing dependent canonical outputs (`ficc-strategy-quadrant`, `positioning-statement`, `brand-holotype-lock.md`, `pfm-lock.md`, `cep-map-lock.md`, `brand-voice-lock.md`, `pricing-and-economics-lock.md`, `content-type-optimizer`, and `monthly-marketing-calendar`), ask which ones to cascade-update now, apply dated versioned updates to approved docs, and mark every deferred dependent doc `STALE (upstream strategy-and-target-lock.md changed YYYY-MM-DD)`.

## Changelog

- v0.4.2 (2026-12-29): Added Canonical Living-Doc Exit Save (`strategy-and-target-lock.md`) and Load -> Detect Delta -> Versioned Update contract with upstream-change cascade and STALE marker rule.
v0.1.0 (2026-12-20): first compiled skill for WF-02, built against Master v1.0 (settled 2026-12-20). F3 spliced programmatically from the Master's section 2S block and re verified by extraction comparison; F4 is the Master's section 13.1 list in full, in order.

v0.2.0 (2026-12-21): reissued against Master v1.1 under the value fix (governed partly read: the settled step reached the solo reader mainly as pipeline paperwork). One addition: the solo mode section, the runtime form of the Master v1.1 amendment of 2026-12-21, marked as this workflow's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

v0.3.0 (2026-12-28): added the Root-Problem & Strategic Decision Skill Group routing layer, with Stage 0 (Pre-Quadrant Root-Problem Diagnosis: current-reality-tree, then double-loop-learning, then meadows-leverage-points, alongside toyota-a3, kepner-tregoe-rational-processes, theory-of-constraints, poka-yoke, problem-framing, and issue-tree-hypotheses) running strictly before ficc-strategy-quadrant; Stage 1 (Strategy and Decision Construction); and Stage 2 (Pre-Commitment Quality Gate: strategic-decision-check, weakest-element rule, no averaging). Added the frontmatter version field in parity with the F1 Skill version. Replaced the reviewer seat name in the F1 and F2 source pins with "recorded" so the file passes the document check. F3, F4, and F5 unchanged; no earlier content removed.

v0.4.0 (2026-12-28): upgraded the Root-Problem & Strategic Decision Skill Group routing layer to the complete closed-loop Chain 1: added Pre-Stage 0 (cynefin-problem-routing, front-door-triage, problem-framing, and evidence intake with Clear/Complicated vs. Complex probes vs. Chaotic stabilization branching), made Stage 0 mandatory for Clear/Complicated unverified problems, added the Stage 0-to-1 Market Reality Bridge, locked ficc-strategy-quadrant as mandatory first in Stage 1 (never bypassed), added the Stage 1-to-2 Risk & Economics Gate, wired decision-journal-and-kill-criteria right after strategic-decision-check and Owner approval in Stage 2, and added the Post-Decision Feedback Loop (workflow-reporting, after-action-review, pdca-pdsa-cycle, workflow-iteration) returning broken assumptions straight to Stage 0 double-loop-learning. F3, F4, and F5 unchanged; no earlier content removed.
v0.4.2 (2026-12-29): Aligned the Time and cost field label across strategy, creative, and production, added a temporary input alias, and replaced any remaining organization-specific wording with generic wording.
