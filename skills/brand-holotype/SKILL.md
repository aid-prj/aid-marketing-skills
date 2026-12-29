---
name: brand-holotype
legacy_id: brand-holotype
description: "Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged against. Version 1.9.0 (Separation revision, 2026-12-20: Section S added; the flow-side passages listed in the 1.9.0 changelog are removed from the governing skill text and preserved in a separate build-history file; Section R and Section R2 continue subject to Section S; F3 verbatim output specification unchanged). Version 1.10.0 (2026-12-21) adds Section P, the A06 Personality content override (AID layer). Version 1.11.0 (2026-12-21) adds Section P4, the A06 wording gate (AID layer): this skill decides A06's content only, and A06's wording is locked only after the chain's step 6 writing judgment passes its text as a candidate. Version 1.12.0 (2026-12-22) adds one module by a second author (石井賢介) for keeping the definition over time. Version 1.13.0 (2026-12-27) adds Section T, the terminal image gate: a run is complete only when the filled Holotype template image exists as an image file and has been verified, and a run that cannot produce that image reports itself BLOCKED/INCOMPLETE. Version 1.14.0 (2026-12-27) locks the rendered Holotype image to AID's fixed palette (red #C62128, near-black #111111, white #FFFFFF) and removes the markers （案）, （仮説）, 未確認 and 未判定 from the delivered Holotype; those annotations may stay only in the working record of a run. Version 1.15.0 (2026-12-27) replaces the retired tagline in the first-contact rule with the active brand's approved public tagline from the Brand Voice & House Style input slot. Version 1.16.0 (2026-12-27) adds Section T2, the delivered-sheet structure gate: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area (Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST by the owner decision recorded in v1.21.0: the delivered sheet always renders four named rows inside 大義: Vision, Mission, Value (singular), Role]), and no part of the framework's structure is moved to a notes file, a companion PDF or any second document. Version 1.19.0 (2026-12-27, AQ4 settled) locked template/brand-holotype-sheet.html v1.0 to the owner-supplied original Brand Holotype Model figure (source file ID 1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r). Version 1.20.0 (2026-12-27 20:22 JST, owner template-design correction) locks template/brand-holotype-sheet.html (v1.1, SHA-256 b327e5f36daab9f9933a93bd2a510e7984ec44902f2b507ae059c7a5c5097e6e): original figure governs structure and content only (exact 1-3-4 eight-box layout, Vision/Mission/Value singular/Role inside 大義 with no Purpose row, bottom row ending with 機能・性能 eighth, bare labels, no glosses or arrows), while AID template design governs visual design (#111111, #C62128, #FFFFFF and the structural greys only; zero author per-box colour tints; zero underlined headings). Version 1.21.0 (2026-12-28 04:43 JST, owner Role-row fix) locks template/brand-holotype-sheet.html (v1.2, SHA-256 ac9940f6372af245d3c3ebcc141891ba7cc78707ef7414d4e15767d9ac1a9997): the delivered sheet always renders four named rows inside 大義: Vision, Mission, Value (singular), Role; the Role row is a permanent field and is never omitted; Role is filled with the brand's own role where a portfolio exists; where the brand stands alone, the Role row states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder. Everything else from v1.20.0 stands. Version 1.21.1 (2026-12-28) writes the framework name in full, Brand Holotype Model, per the owner naming rule of 2026-12-28 10:04 JST, and locks template/brand-holotype-sheet.html (v1.3, SHA-256 beeca91cb1b04fb7e02f9ebf19ab799350a79df48217d09c5b130494db1766cc)."
version: "1.21.6"
---

# Brand Holotype Model (ブランド・ホロタイプ・モデル)

## [v1.11.0 MANDATORY MASTER STRUCTURE, FIXED PARTS (F1-F12) & SELF-CHECK GATE, WITH v1.8.0 RENDERING OVERRIDE (SECTION R), v1.8.1 DECISION HAND-OFF OVERRIDE (SECTION R2), v1.9.0 SEPARATION OVERRIDE (SECTION S), v1.10.0 A06 PERSONALITY CONTENT OVERRIDE (SECTION P), v1.11.0 A06 WORDING GATE (SECTION P4), v1.13.0 TERMINAL IMAGE GATE (SECTION T), v1.14.0 PALETTE LOCK AND DELIVERED-HOLOTYPE MARKER REMOVAL (SECTION T1), AND v1.16.0 DELIVERED-SHEET STRUCTURE GATE (SECTION T2)]

**OVERRIDE AUTHORITY**: This v1.9.0 section (the F1-F12 block carried from v1.7.0, plus the Section R rendering override carried from v1.8.0, plus the Section R2 decision hand-off override carried from v1.8.1, plus the Section S separation override, plus the Section P A06 personality content override, plus the Section P4 A06 wording gate, plus the Section T terminal image gate, plus the Section T1 palette lock and delivered-Holotype marker removal, plus the Section T2 delivered-sheet structure gate) strictly overrides any conflicting instruction, template, box layout, hand-off instruction, deck-first rule, or ordering rule in the preserved historical v1.5.0 / v1.4.0 / v1.2 bodies below. Section S governs the separation of Brand Holotype Model from Perception Flow. Every output produced by this skill MUST comply with **Working Framework Master v0.3** (`Brand Holotype Model-WFM-SCOPED-20261215-02` + 2026-12-19 AID layer) and pass the internal self-check gate before delivery.

## F1. Header Block
- **Skill slug**: brand-holotype
- **Framework Name**: Brand Holotype Model（ブランド・ホロタイプ・モデル）
- **Author Credit (exact form required)**: `Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく`
- **Skill Version**: 1.11.0 (2026-12-21)
- **Skill Version, this file**: 1.21.3 (2026-12-28; follows 1.21.2. The line above and the heading of this block name an earlier version)
- **Version Difference (v1.15.0 to v1.16.0)**: Section T2 is added, under the owner's finding of 2026-12-27 from the model run of v1.15.0: the delivered sheet's 大義 box held a single purpose sentence, and the Vision, Mission and Values breakdown was pushed into a separate notes PDF. Section T2 requires the delivered sheet itself to render 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, with Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST by the owner decision recorded in v1.21.0: the delivered sheet always renders four named rows inside 大義: Vision, Mission, Value (singular), Role], and forbids moving any part of the framework's structure to a notes file, a companion PDF or any second document; notes may stay as a working record. It overrides the one-sentence A01 and separate-note instructions in F8 and in the preserved historical bodies, which are marked as overridden and otherwise kept word for word, and a note after F3 scopes F3's separate notes to the working record, with F3 character-identical. Output-layer clarifications: procedure step 8 and the box-length rule (structure never moves to the notes), the portfolio decision rule and the worked example (no Role line for a single brand) [both ended 2026-12-28 04:43 JST by the owner decision recorded in v1.21.0: the Role row is always rendered and filled], the slide master form line and deck check H2 (Role only when a portfolio exists) [ended 2026-12-28 04:43 JST by the same owner decision]. The palette lock, the marker removal, the first-contact wording, the locked tagline, the template form and the framework content are unchanged.
- **Version Difference (v1.14.0 to v1.15.0)**: Replaces the retired public tagline in the first-contact rule with the active brand's approved public tagline per the 2026-12-27 tagline sweep order. No Master element, procedure step, Section T or T1 gate, or F3 text is altered; F3 stays character-identical. The historical 2026-12-21 name-amendment record in the changelog is preserved untouched.
- **Version Difference (v1.13.0 to v1.14.0)**: Section T1 is added, under the owner's two live-test findings of 2026-12-27. (1) Palette lock: the filled Holotype template image uses only AID's fixed palette, red accent #C62128, near-black text and lines #111111, white background #FFFFFF, with at most neutral light gray for subtle dividers or borders, and no other accent or theme colour; the palette is written into the template specification (Output template), into Section T and into F9, and a PNG that drifts to another accent colour is regenerated before the run is complete. (2) Marker removal: the delivered Holotype (the rendered PNG and any delivered Holotype copy, including the delivered sheet text, the deck and the reader layers) carries none of the markers （案）, （仮説）, 未確認 and 未判定; the 案 marking is removed from the output instructions and is not moved to another delivered form; the working record of a run (internal notes, evidence ledger, build record) may keep the epistemic annotations. Every instruction that put one of these markers on a delivered form is rewritten to keep it in the working record, and the worked examples are cleaned on their delivered lines. The eight elements, their order, their tests, the procedure step order and the terminal image gate are otherwise unchanged.
- **Version Difference (v1.12.0 to v1.13.0)**: Section T is added, the terminal image gate: a run may not report itself complete until the filled Holotype template image exists as an image file and has been verified, and every sheet-only or text-only ending is closed in the wording. Where the image cannot be produced, the run reports itself BLOCKED/INCOMPLETE. Seat names and internal record paths carried from earlier versions are replaced with neutral wording, and the em dashes carried from earlier versions are replaced with commas, colons, or parentheses. No Master element or requirement is dropped or altered, the procedure step order is unchanged, and F3 stays character-identical.
- **Version Difference (v1.8.1 to v1.9.0)**: Section S is added with the override material. The flow-side passages listed in the 1.9.0 changelog are removed from the governing skill text and preserved in `build-history-v190-removed-flow-material.md`. The combined-output paragraph is replaced with a separation instruction, and one first-touchpoint hand-off bullet is removed. No Master element or requirement is dropped or altered, the operative D12 prohibitions stay in force, and F3 stays character-identical.
- **Version Difference (v1.9.0 to v1.10.0)**: Section P is added, the A06 Personality content override (AID layer): A06 is defined as who is most suitable to provide the benefit to the target (the governing definition the owner stated on 2026-12-21, restoring the Master's own element definition into the operative specification), enforced by a suitability test and three named failure shapes (process, hygiene, not-knowing lead) in Section P's own self-check. No Master element or requirement is dropped or altered, and F3 stays character-identical.
- **Version Difference (v1.10.0 to v1.11.0)**: Section P gains P4, the A06 wording gate (AID layer), a fifth Section P self-check item, the P1 figure clarification, and the Section P annotation on the preserved worked example. This skill now decides the CONTENT of A06 only: A06's wording is produced and judged at step 6 of the chain (the copy skills, under the tone-lock step when that line is in the chain), with A06's own text as a candidate, and A06 counts as locked only when that pass is recorded; until then a run delivers it marked WORDING UNJUDGED. No Master element or requirement is dropped or altered, no existing gate is weakened, and F3 stays character-identical.
- **Version Difference (v1.11.0 to v1.12.0)**: One module is added, "Keeping the definition over time" (石井賢介 and AID), with its own source pin and credit line, and six marked sentences. It runs only after the eight elements are written. No Master element or requirement is dropped or altered, no existing gate is weakened, and F3 stays character-identical.
- **Master Doc ID / Management ID**: `Brand Holotype Model-WFM-SCOPED-20261215-02`
- **Master Version**: Working Framework Master v0.3 (2026-12-19; v0.2 + AID layer)
- **Custody Base**: v1.4.0 reproduced in full + v1.5.0 body reproduced in full + v1.7.0 override block (F1-F12, carried from v1.6.0 with F3, F4-V1 and F12 corrected). Measured counts are stated in F12. v1.8.0 adds only Section R, the changelog entry, the version lines, and the F12 count update. v1.8.1 adds only Section R2, the 1.8.1 changelog entry, the version lines, and the F12 count update. v1.9.0 adds Section S and the separation record, and removes the listed flow-side passages from the governing text to the separate build-history file named in F12. v1.11.0 adds only Section P4, the fifth Section P self-check item, the P1 figure clarification, the Section P worked-example annotation, the 1.11.0 changelog entry, the version lines, and the F12 count update.

## R. v1.8.0 Rendering Override (Output-Shape Gate and Plain-Layer Rules)

**Authority and scope of this section**: This Section R is the v1.8.0 rendering override. It sits with the override material at the head of this skill and, for rendering only, it overrides any conflicting rendering instruction in the F1 to F12 block and in the preserved historical bodies below. It changes nothing else. The Master, Working Framework Master v0.3, remains the sole authority on substance: F3 stays character-identical to the Master's Part 2 Finished output specification, the eight elements A01 to A08 stay exactly as the Master prescribes, and no Master element, field, audit, or requirement is dropped, added, or altered by this section. This section governs only how a run's output is rendered for its reader: the order in which things are said, what the plain layers may claim, and how the plain layer's next steps are written. A run that follows the Master in substance but breaks a rule in this section has failed rendering and is rewritten before delivery.

**Why this section exists**: In the R13 blind retest of v1.7.0, the skill arm scored parity against a plain prompt (skill average 15.5, plain average 16.5). Both judging legs scored the eight-element definition work at or near the top and found it near error-free, and both legs scored the plain layers low on usefulness: the plain layers stated a conclusion but gave the owner no concrete action for this week, and one plain layer presented the brand core as already decided while the detailed definition marked that proposition as a hypothesis still requiring the owner's decision. This section cures exactly those two defects and carries the output-shape gate (prevention pack section G, items S1 to S5) and the plain-layer containment rules (prevention pack section F, items F1 to F5, adopted by S4) into the skill's rendering instructions.

### R1. Concrete this-week actions in the plain layer (the cure)

- The plain layer's next-steps content, the 次にやること slot the plain specification carries, is rendered as concrete actions for this week, never as a general intention, a topic to consider, or an invitation to confirm a draft.
- Every step is derived only from that same run's own eight-element findings. A step traces to a specific element finding of the same run: a gap in an element, a point that element leaves unconfirmed, a contradiction between elements, or an exclusion the framework states for this case. Generic advice the framework did not produce in this run is forbidden, however sensible it sounds.
- Every step states three things, in plain words: (1) the action, meaning what is to be changed, shown, stopped, or checked; (2) who does it, named as a role, the owner or a named staff role; and (3) the visible done-state, meaning what exists or can be observed when the step is done.
- Steps are sized to a small business: each one is small enough to be done this week by the named role with what the business already has. A step that needs a budget decision, a new hire, or a long project before it can start is not a this-week step; the smaller checking or deciding step that comes first is the step.
- Steps are ordered: the step a later step depends on comes first, and a step that names an owner's open decision comes before every step gated on that decision.
- The count stays at the maximum the Master's plain specification prescribes for that slot: at most three steps. If more than three candidate actions trace to the findings, the runner keeps the three that change the most for this case and leaves the rest inside the detailed output ②, where the Master already places ranked missing data and review conditions.
- Test before delivery: a non-specialist reader, reading only the plain layers, must be able to name, for this week, what will be done, who will do it, and what will exist when it is done. If the reader can name only a conclusion, the plain layer has failed this rule and is rewritten.

### R2. Decisions rendered as actions; hypotheses never presented as decided

- Where the framework output ② leaves a proposition as a hypothesis, as unconfirmed, or as the owner's decision, the plain layers say so in plain words, with the same openness ② carries. No layer, plain or detailed, presents a hypothesis as decided.
- The deciding or checking itself becomes one of the this-week actions under R1. Its form: the owner decides the named proposition by a named day of this week; the done-state is the decision written down in one line. A checking step takes the same form: the named role checks the named unconfirmed point by the named method the detailed output specifies; the done-state is the result written down where the detailed output's notes can carry it.
- Naming the owner's decision as the owner's is the plain layer's job. The plain layer never makes the decision in the owner's place and never steers it past the conclusion ② itself states.

### R3. S1, decision first

- The reader layers open with the decision or the conclusion. The ① box states the conclusion first, as F8 already orders. No apparatus, evidence inventory, source table, process narration, or account of how the run was produced leads any reader layer.

### R4. S2, exclusions surfaced early

- What the framework says not to do, to give up, or to refuse for this case, the 対象外 content and the exclusions named in F5 as they apply to this case, is stated early in the reader layers as guidance for this case, in plain words, not only inside the detailed output and never only inside a self-check or an apparatus section. A run whose reader layers never name an applicable exclusion has failed rendering.

### R5. S3, length discipline in the reader layers

- In the reader layers ① and ③, the runner cuts demonstrative-only restatement: no conclusion is stated in full more times than the Master's structure prescribes, and no section survives that only proves the framework was applied, repeats case facts without analysis, or restates a conclusion already stated in full.
- The detailed framework output ② keeps exactly the structure the Master prescribes in F3. Length discipline applies only within the freedom the Master leaves. It never drops, shortens, or merges a prescribed element, field, audit, or note.

### R6. S5 tension, stated and resolved

- The tension: the Master's finished-output specification, reproduced verbatim in F3, prescribes audit apparatus inside the detailed output ②, namely the E1 to E7 and V1 to V5 audits the Gate 3 checklist requires. S5 forbids apparatus in reader-facing output. Read flatly, the two collide.
- The resolution: fidelity wins on presence. The prescribed apparatus stays where the Master puts it, inside ②, complete and in the Master's order. This section governs only what S5 can still govern without breaking the Master: apparatus never leads (R3 and S1), and no gate language, no rule numbers, no deviation-class labels, and no audit scaffolding appears in the reader layers ① and ③. The self-check is run and its result is recorded with the build; it is never reproduced as reader-facing output.
- This resolution is stated here, on the face of the skill, so the tension is never resolved silently in a run. A runner who meets S5 by deleting prescribed apparatus from ② has broken fidelity and failed. A runner who lets apparatus or gate language into ① or ③ has broken this section and failed.

### R7. Plain-layer containment rules carried from section F

- F1, the claim rule: ① and ③ claim nothing ② does not support. No upgraded certainty: where ② says provisional, hypothetical, or unconfirmed, ① and ③ carry the same openness in plain words. No added facts, no added numbers, no added causes, and no promised outcomes appear in a plain layer.
- F2, the term rule: every term a non-marketer would not know is replaced with a plain word or explained in the same sentence at its first use in a plain layer. A term the block does not explain is treated as not understood.
- F3, the placeholder rule: no placeholder ever survives into a reader layer. Masked names and marks such as 〇〇 or ×× are replaced, before the output is finished, with the case's real name or a plain description of the business.
- F4, the misreading-trap rule: a word whose common meaning in the reader's own trade or daily life differs from the meaning the framework output intends is written out as the plain event or thing itself, or pinned down inside the same sentence, so the sentence can only be taken the intended way.
- F5 procedure note: these rules bind the rendering of every future run of this skill. They are rendering rules for ① and ③ only; they never license any change to ②, to F3, or to the Master.

### R8. Rendering self-check, run on every output before delivery

1. Next steps: does every step in the plain layer state an action, a named role, and a visible done-state, trace to a specific element finding of this run, and fit this week for a small business? Is the count at most three?
2. Decisions: is every proposition ② leaves hypothetical, unconfirmed, or open rendered that way in plain words, and is each open owner decision itself one of the this-week actions, with later steps gated on it?
3. Order: does each reader layer open with its decision or conclusion, with no apparatus or process narration before it?
4. Exclusions: is each applicable exclusion stated early in the reader layers as guidance for this case?
5. Length: does any reader-layer section only demonstrate the framework, or state a conclusion in full more times than the Master's structure prescribes? If so, it is cut.
6. Apparatus: is the prescribed apparatus complete inside ②, and are ① and ③ free of gate language, rule numbers, and audit scaffolding?
7. Containment: does every plain-layer claim stay inside what ② supports, with every term explained, no placeholder surviving, and no misreading-trap word left bare?
A failure on any item is fixed in the rendering and the check is run again before the output is delivered. The result of this check is recorded with the build, not shown to the reader.


## R2. v1.8.1 Decision Hand-Off Override (Supersedes Section R's Action Mandate Only)

**Authority and scope of this section**: This Section R2 is the v1.8.1 override. It sits with the override material at the head of this skill, after Section R. It EXPRESSLY SUPERSEDES Section R's action mandate only: the instruction in R1 to render the plain layer's next-steps content as concrete actions for this week, and the instruction in R2 of Section R to render the deciding or checking of an open point as one of those this-week actions. That mandate is withdrawn. Section R stays in this file in full, as history, so the record of what v1.8.0 instructed remains readable; where Section R and this Section R2 conflict on actions, this Section R2 wins. Everything else in Section R that this section restates as still in force continues to bind. The Master, Working Framework Master v0.3, remains the sole authority on substance: F3 stays character-identical to the Master's Part 2 Finished output specification, the eight elements A01 to A08 stay exactly as the Master prescribes, and no Master element, field, audit, or requirement is dropped, added, or altered by this section.

**Why this section exists**: After v1.8.0 was built, the owner ruled on 2026-12-20 that the rebuild target itself was wrong, in two steps, with a third input the same day. First ruling: strategy frameworks do not link directly to execution. This skill's output is a decision; execution receives it later through the chain, which runs strategy, then plan, then execution, then measurement, with measurement feeding back. Brand Holotype Model sits in strategy. The retest item 3 standard that asked for a concrete action for this week was therefore the wrong standard for this skill. For strategy skills, item 3 is decision hand-off: the decision stated cleanly, what changes, what stops, what is refused, and what the next layer receives, without the owner re-doing the thinking. Second, the refinement: the hand-off must lead to a better plan, on the pattern of Perception Flow (perception-flow, Otobe), this framework's natural successor in the chain. The hand-off standard is plan-readiness: the output must give a planner what a plan of that kind needs, drawn only from that run's eight-element findings. Third input: plan-readiness also includes the observable the plan will later be measured against, stated as a hand-off item under R2.4 below, with no measurement work added to this skill. The recorded R13 parity verdict is not overturned by these rulings; it stands in the record. Only the rebuild target and the retest standard changed.

### R2.1. The framework work closes with the decision hand-off

- The framework work closes with the DECISION HAND-OFF, rendered in the output's closing reader-facing content, within the structure the Master prescribes and the freedom it leaves. This section creates no new output section and no new hand-off section: the hand-off is carried inside the closing content the Master already provides, in the plain layer and in the framework output's own closing content (its decision trail, its next-decision content, its HOLD and unresolved items, and its review conditions), as the Master provides them.
- The hand-off states the brand decisions the run produced, as commitments an owner can stand on: in plain words in the plain layer, and in full in the framework output's own closing content as the Master provides.
- A proposition the framework output leaves as a hypothesis, as unconfirmed, or as the owner's decision is handed off as exactly that. No layer presents it as decided, and the hand-off never makes the owner's decision in the owner's place.

### R2.2. What changes, what stops, what is refused

- The hand-off states, for the decisions as a whole and per decision where the findings support it: what changes under these decisions; what stops; and what is refused.
- What is refused means the exclusions that apply to this case, surfaced as commitments, in plain words in the plain layer and in full in the framework output. Stating the refusals this way also satisfies S2, exclusions surfaced early, as Section R stated it in R4.

### R2.3. What the next layer receives

- The hand-off states what the next layer receives: the decisions themselves; and every open item the planner must not have to re-derive.
- The open items are: owner decisions the run left open, stated as the owner's; unconfirmed findings and the checks that would settle them; and HOLDs and their reasons.
- The test is that the next layer can start from the hand-off without re-doing this run's thinking. An open item the hand-off hides, softens, or leaves for the planner to rediscover is a hand-off failure and is rewritten before delivery.

### R2.4. Plan-readiness: the Perception Flow three, and the observable intended shift

- Plan-readiness is drawn ONLY from that run's eight-element findings. Nothing from outside the run, and no generic planning advice, enters the hand-off.
- The hand-off states the three things a planner needs, on the Perception Flow pattern: (i) the audience's current perception of the brand, as the findings establish it; (ii) the target perception the holotype decisions imply; and (iii) the gap between the two that a plan must close.
- Current perception: unconfirmed parts are marked as unconfirmed and are never filled in. If the findings do not establish a current perception, the hand-off says so plainly and names what is missing; it never invents one.
- The observable intended shift: the hand-off also states the intended perception shift, from the current perception in (i) to the target perception in (ii), in observable terms: what the audience would say, recognize, or choose differently if the shift has happened. This is drawn only from the run's eight-element findings, with unconfirmed parts marked as unconfirmed. It is stated as part of the hand-off so that a measurement layer downstream can later check whether perception actually moved.
- Boundary on the observable: this skill states the intended shift as a hand-off item for the plan and for the measurement layer downstream. It does NOT add measurement work to this skill: no measurement method, no survey design, no metric, no schedule, and no baseline-taking instruction is prescribed or performed here. If stating the shift observably appears to require a measurement step inside the run, the runner states the shift and names the missing baseline as an open item the next layer receives under R2.3, instead of prescribing that step.

### R2.5. Actions: only where the framework's own findings produce them

- An action appears in the output only where the framework's own findings produce it as part of the hand-off: an open owner decision that gates the chain, or a check an unconfirmed finding names. No generic this-week action list is produced, and no action is added as filler to satisfy a rubric.
- Where the mandated plain layer carries a next-steps slot, that slot is filled only from the hand-off's open items under R2.3. If the run produces no such item, the slot states, in plain words, that the decision itself is this run's deliverable and what the next layer receives. The slot is never filled with an invented action.

### R2.6. What continues in force from Section R

- S1, decision first, continues in full, as Section R stated it in R3: the reader layers open with the decision or the conclusion, and no apparatus, evidence inventory, source table, or process narration leads any reader layer.
- S3, length discipline, continues in full, as Section R stated it in R5: demonstrative-only restatement is cut in the reader layers, and the detailed framework output keeps exactly the structure the Master prescribes in F3.
- S4, plain containment, continues in full, as Section R stated it in R7, carrying the plain-layer rules F1 to F5: no claim beyond what the framework output supports, no certainty upgrade, and hypotheses and owner decisions stated as such, with every term explained, no placeholder surviving, and no misreading-trap word left bare.
- S5, no apparatus in reader layers, continues in full, as Section R stated it in R6: the Master's prescribed apparatus stays inside the detailed framework output, complete and in the Master's order, and no gate language, rule numbers, deviation-class labels, or audit scaffolding appears in the plain layers.
- Except where this Section R2 expressly replaces Section R's action mandate (R1 of Section R, and the action form in R2 of Section R), Section R continues as written. In particular, the rule in R2 of Section R that no layer presents a hypothesis as decided continues in full; only its this-week action form is withdrawn, and the open point is instead carried as a hand-off open item under R2.3 and, where it gates the chain, as an action under R2.5.

### R2.7. Fidelity guard

- This section creates no new Master element and drops none. The eight elements, their order, their tests, the credit line, and Otobe's assigned colors for slide rendering are untouched. Slide rendering stays exactly as the skill already prescribes it, through the slide rendering route and its deck master of record.
- If any instruction in this section appears to conflict with the Master's Finished output specification, the Master wins, and the conflict is recorded in the rebuild notes for this version. The runner never resolves such a conflict silently in a run.

### R2.8. Hand-off self-check, run on every output before delivery

1. Hand-off present: does the output close with the decision hand-off, inside the Master's prescribed closing structure, stating the decisions as commitments an owner can stand on?
2. Change, stop, refuse: does the hand-off state what changes, what stops, and what is refused, for the decisions as a whole and per decision where the findings support it?
3. Next layer: does the hand-off state what the next layer receives, including every open owner decision stated as the owner's, every unconfirmed finding with the check that would settle it, and every HOLD with its reason?
4. Plan-readiness: does the hand-off state the current perception as the findings establish it (unconfirmed parts marked, a missing current perception stated plainly with what is missing named), the target perception the decisions imply, and the gap a plan must close?
5. Observable shift: is the intended perception shift stated in observable terms (what the audience would say, recognize, or choose differently), drawn only from the findings, with no measurement method, survey design, metric, schedule, or baseline-taking instruction added, and any missing baseline named as an open item instead?
6. Actions: does every action in the output trace to the hand-off itself (an open owner decision that gates the chain, or a check an unconfirmed finding names), with no generic this-week list, and is the plain layer's next-steps slot filled only from those open items, or, if there are none, with the statement that the decision itself is this run's deliverable and what the next layer receives? [Ishii module, 2026-12-22] When the added module ran, its one first repair is outside this item: it stays inside the module, and ① and ③ may name it as the decision the owner has to make.
7. Containment and apparatus: does every plain-layer claim stay inside what the framework output supports, with no certainty upgrade, and is the Master's apparatus complete inside the detailed output and absent from the plain layers?
A failure on any item is fixed in the rendering and the check is run again before the output is delivered. The result of this check is recorded with the build, not shown to the reader.


## S. v1.9.0 Separation and Within-Field Application Override

**Authority and scope**: This Section S is the v1.9.0 override. It records the owner's rulings of 2026-12-20 at 19:45 JST and 19:47 JST, and it strictly overrides any conflicting instruction in the preserved historical bodies below. Brand Holotype Model and Perception Flow are separate frameworks. This skill governs Brand Holotype Model only.

- No Perception Flow structure, stage count, stage rule, output section, or hand-off instruction belongs in this skill or in an output produced by it. The operative D12 prohibitions in F5 and F6 continue in full.
- Relevant content is applied inside the Brand Holotype Model field where it belongs. Competitor and market content is settled in A02 Market / Competition. Benefit content is settled in A04 Benefit, read with the function that enables it in A08 Function / Performance and with the coherence checks the Master prescribes. The same placement rule applies to every other relevant content: put it in the field whose definition it serves, not in a separate flow-facing block.
- A request for a Perception Flow is a separate engagement under perception-flow. This skill returns the Brand Holotype Model only. The book's arrangement is two separate design drawings, the brand definition document and the activity design drawing, joined in a project by brand strategy and not nested inside one another.
- Section R2's decision hand-off is the closing decision content the Master already prescribes inside this skill's own output. It is not a Perception Flow section, it does not state the flow's form, and it never becomes a Perception Flow hand-off section.

**Section S self-check, run before delivery**: (1) the output contains no Perception Flow section, stage rule, or hand-off block; (2) competitor and market content sits in A02; (3) benefit content sits in A04 and its enabling function sits in A08; (4) any other relevant content sits in the field whose definition it serves; (5) no content has been parked in a separate flow-facing block. A failure on any item is fixed before delivery, and the result is recorded with the build, not shown to the reader. [Ishii module, 2026-12-22] When the added module ran, this check also covers its list of contact points: it says nothing about what people think, sets no goal per stage and plans nothing.

## P. v1.10.0 A06 Personality Content Override, with v1.11.0 Wording Gate (AID Layer)

**Authority and scope**: This Section P is the v1.10.0 override, extended by the v1.11.0 wording gate in P4. It is an [AID] operating rule of this deployment, not a rule of the Master, and it is never attributed to the author. It adds a content requirement and a self-check for one field only, A06 Personality. F3 stays character-identical to the Master; this section alters no Master field, order, or audit. Where the Master's constructed example inside F3 phrases A06 in working-behavior terms, this section governs how a runner of this deployment fills the field. P4 adds A06's completion condition: this skill decides and locks A06's content; A06's wording is locked only at step 6 of the chain, under P4.

**Why this section exists**: On 2026-12-21 a run of this skill on AID itself filled A06 with 「聞き返し、普通の言葉で答え、分からないことは分からないと言い、確かめた方法を名指しする進行役。」, a statement of the operator's internal working discipline (asking back, naming the checking method, a facilitation role). The owner rejected it on sight ("wtf does that mean to the reader", 2026-12-21 18:40 JST): it tells a reader nothing about what the brand is like to deal with. A first correction replaced it with hygiene traits only (listens, plain words, admits not knowing), and the owner rejected that too, in his words: "but why would I want to ask someone who emphasizes that" (2026-12-21 18:42 JST). Hygiene is the absence of reasons not to choose; it is not a reason to choose. F3 specifies A06 only as a short value with separate notes, the crosswalk only as written short, as behavior, and no self-check in F4, F9, Section R8, Section R2.8, or Section S tests the field's content. This section supplies the missing requirement and the missing test.

Later the same day the owner stated the governing definition (2026-12-21 18:44 JST): "the personality is who the target would most expect the benefit from", widened in his own words: "who the target would most expect the benefit from, or who they would feel most comfortable receiving it from, or who they would feel most capable of giving it to them, who is best suited to provide the benefit to the target", and then distilled (18:45 JST): "those are just my ways of putting it to you, but who is most suitable to provide the benefit to the target". The three faces are one test, suitability, judged from the target's side. His negative test case (18:45 JST): "It's definitely not someone who says I won't say what I don't know." His general rule (18:45 JST): "never output disclaimers as content". The Master's own element table, preserved in this skill's historical body, defines the element the same way: "The human character the brand needs in order to earn the target's trust and make the benefit believable. Derived from Target + Benefit + the relationship needed.", with the test question "Could a different brand with a different target and benefit use the same words?" and the named common failure "Attractive general adjectives." The definition stood in the Master's material; the governing specification (F3 and the crosswalk) never carried it, and the operative instruction a runner actually receives (short value, as behavior, must match A01 values under E3) pulled the field toward manner and values duplication instead. Section P restores the Master's definition as the operative test.

### P1. The definition

- A06 Personality is who is most suitable to provide the benefit to the target. One test, judged from the target's side, with three faces that are the owner's ways of putting the same question: who the target would most expect the benefit from; who they would feel most comfortable receiving it from; who they would feel most capable of giving it to them.
- It is derived from A03 Target and A04 Benefit of the same run, with the relationship needed (the Master's element definition: derived from Target + Benefit; the human character the brand needs in order to earn the target's trust and make the benefit believable). A06 names that figure, in reader terms, in one short value.
- The figure is defined by having and giving the benefit. It is not the worker's manner, and it is not a list of trustworthy traits.
- A06 names a figure, a person the target pictures, not a list of services that person performs. The Master's own element definition fixes this field as a human character ("The human character the brand needs in order to earn the target's trust and make the benefit believable"); a sentence that enumerates what the counterpart does, without the target picturing who it is, has described a service, not the personality. What the figure does belongs in A08 Function and in the figure's supporting description; the figure itself leads.

### P2. The suitability test (the operative test for A06)

- A06 passes only if it names, in words a reader grasps word by word, the figure who is most suitable to provide this run's decided benefit to this run's decided target.
- Interchangeability check, the Master's own test question: could a different brand with a different target and benefit use the same words? If yes, it fails.
- Manner traits (how the figure speaks, its plainness, its honesty) may appear only as support inside the figure's description. They never substitute for the figure, and a trait that only names a removed negative never leads.

### P3. Failure shapes, each fatal on its own

- **Process shape**: the sentence describes how the worker works (procedures, checking or verification methods, facilitation or progress roles, internal discipline) rather than naming the suitable figure. Internal discipline belongs in A01's separate notes, as Values; it is never promoted into A06.
- **Hygiene shape**: the sentence lists only removed negatives (does not hide, does not intimidate, admits not knowing, uses no jargon) and carries no suitable figure. Hygiene is the absence of reasons not to choose; it is not the positive reason to be chosen （選ばれる理由）.
- **Not-knowing lead shape**: a personality whose lead is a not-knowing or won't-bluff trait (分からないことは分からないと言う, "I won't say what I don't know") fails the suitability test outright, whatever else it carries. The suitable figure is defined by having and giving the benefit, not by an honesty mannerism about not knowing. A disclaimer is never content (the owner's general rule, 2026-12-21 18:45 JST: "never output disclaimers as content").

### P4. The wording gate: content is decided here, wording is locked at step 6 (v1.11.0)

**Why this subsection exists**: On 2026-12-21 the re-derived A06 text for AID, built to pass P1 to P3, passed all four content items of this section's self-check and was still rejected by the owner on the writing alone: "the copywriting is piss poor", "It sounds like a kindergartner", "The direction is not that", and his order: "Don't rewrite it, fix the skill" (2026-12-21 18:49 JST). The diagnosis: the four self-check items are all content items, and a checklist of required facts produces a sentence that strings the facts together, which is exactly the flat enumerative text the owner rejected. Nothing else in the chain could catch it. The tone-lock step, the tone step, states in its own text that it writes no copy and judges no copy; it locks tone as checks for step 6. The step 6 copy skills (smile-and-scratch-name-test, copywriting, levels-of-awareness-and-sophistication, stop-ai-slop-jp) are the only writing judgment in the system, and A06 crossed to step 6 only as a judging input, never as a candidate, while its text was declared locked inside step 4, upstream of every writing gate. A content test cannot judge writing; this subsection moves the wording to where writing is judged.

- **What this skill decides**: the CONTENT of A06. The suitable figure, derived from this run's A03 and A04, passing the suitability test in P2 and none of the failure shapes in P3. That content decision is this skill's to make and to lock.
- **What this skill does not lock**: the WORDING of A06. No run of this skill declares A06's text locked, fixed, or final on the strength of Section P's content test, however clean the content is.
- **Where the wording is produced and judged**: step 6 of the chain, by the copy skills (smile-and-scratch-name-test, copywriting, levels-of-awareness-and-sophistication, stop-ai-slop-jp), with the A06 text itself submitted as a candidate, under the tone-lock step when that line is in the chain, and under Section P's content test in all cases. A wording that passes step 6 keeps the content this skill decided; step 6 judges and repairs the writing, it does not re-derive the figure.
- **Completion condition**: A06 is locked only when both are on record: (i) its content passes Section P, and (ii) a step 6 writing judgment on its text is recorded as passed, naming the judging route and where its record sits. Until both are recorded, A06 is recorded as **WORDING UNJUDGED** in the working record of the run (the internal notes, the evidence ledger and the build record), never as a locked text, and that state travels with the field in the working record wherever it is handed forward, including the front door's F9 handoff to step 6. The delivered Holotype (the rendered PNG and any delivered Holotype copy) never carries 未判定 or （言葉は未判定）, and never carries the English state label in its place (Section T1).
- A run that reports A06 as locked, fixed, or final without the step 6 record has failed this section, whatever its content test says.

**Annotation (2026-12-21, closing the disclaimer audit's open instance)**: The worked example preserved in this skill's historical body (the small hair salon example, 小さな店での実例：町の小さな美容室） carries the A06 line 「パーソナリティ：分からないことは分からないと言い、できない施術は正直に断って、代わりにできることを伝える。」 (line 2407 of the v1.10.0 file). That line is a not-knowing lead, P3's third failure shape, and it is superseded by this Section P: no runner of this deployment fills A06 from that example. The preserved Master text itself is not altered; this annotation lives here, in the AID layer. This closes the one open instance recorded in the disclaimer audit.

**Section P self-check, run on every output before delivery**: (1) A06 names the figure most suitable to provide this run's decided A04 benefit to this run's decided A03 target, in reader terms; (2) the Master's interchangeability question is answered no: a different brand with a different target and benefit could not use the same words; (3) no clause of A06 names a work procedure, a checking method, or a facilitation role; (4) the lead of A06 is the figure and the benefit it gives, not a not-knowing trait and not a hygiene trait; (5) the run records A06's wording state, judged and locked (naming the step 6 judging route and its record) or WORDING UNJUDGED, and the working record of the run carries that state, never the delivered Holotype (Section T1); a run that reports A06 as locked without the step 6 record fails this item. A failure on any item is fixed before delivery, and the result is recorded with the build, not shown to the reader. [Ishii module, 2026-12-22] When the added module ran, the wording state of A06 is carried into it unchanged.

## T. v1.13.0 Terminal Image Gate (Filled Holotype Template Image)

**Authority and scope**: This Section T is the v1.13.0 override. It sits with the override material at the head of this skill. For the completion of a run only, it overrides any conflicting instruction anywhere in this file, including in the preserved historical bodies below: any sheet-only return, any working-form return, any optional-deck wording, and any instruction that treats a text sheet, a text answer, a deck, or a PDF as a finished run without the image. It changes nothing else. The eight elements, their order, their tests, the procedure steps and their order, F3, F8, and the deck rules stay as they are. The sheet is still written, checked and corrected first, exactly as the procedure requires. The sheet is the working form. It is not the finished output.

**The terminal gate**: A run of this skill is complete only when the filled Holotype template image exists as an image file and has been verified. Until that image file exists and is verified, the run is not complete, and no part of the run reports it as complete, finished, done, or delivered.

**What the image is**: the sheet slide of the Brand Holotype Model master of record (the slide titled 定義 / ブランド・ホロタイプ・モデル, with the 大義 block and the eight element boxes), filled from this run's checked sheet. The master of record is the one named in "The master of record and the slide master" below, or a later master of record that replaces it. Every box entry on the image is the sheet's entry, character for character, under the sheet's fixed element headings, and the credit line is on the image. The image file is a PNG (or another image format the requester names) exported from that filled slide. The image is produced by filling the master, never by drawing a new layout and never by generating a picture of a template. **Rendering colours (v1.14.0, Section T1)**: the image is rendered in AID's fixed palette only: red accent #C62128, near-black text and lines #111111, white background #FFFFFF. No other accent or theme colour (such as green, blue or teal) is permitted; only #C62128, #111111 and #FFFFFF may appear, plus at most neutral light gray for subtle dividers or borders. **Markers (v1.14.0, Section T1)**: the image carries none of （案）, （仮説）, 未確認 and 未判定.

**How the image is made**: after procedure step 9, when the sheet has passed the self-checks, fill the sheet slide of a copy of the master with the checked sheet, exactly as deck rules 1 to 3 require, and export that filled slide as the image file. Where the deck is also made, the image is exported from the same filled sheet slide, so the image and the deck never differ. The image is saved as a real file beside the run's other outputs, named `[ブランド名]_BrandHolotype_v[版]_[YYYY-MM-DD].png`.

**Verification**: before the run reports itself complete, the runner opens the saved image file and checks six things: (1) the file exists and is an image file; (2) it shows the filled sheet slide of the master, not a blank template and not a redrawn layout; (3) every box entry on it matches the checked sheet, character for character; (4) the credit line is present; (5) its colours are only #C62128, #111111 and #FFFFFF, plus at most neutral light gray dividers or borders, with no other accent colour such as green, blue or teal; (6) none of （案）, （仮説）, 未確認 and 未判定 appears anywhere on it. The image file name, and the result of each check, are recorded with the build. If any check fails, the image is fixed and exported again (for check (5), regenerated in the fixed palette), and the check is run again. A run whose image has not passed all six checks is not complete.

**Delivery**: the run's delivery includes the image file, or a link to it where it is saved. The text of the sheet and the reader layers ① ② ③ may accompany the image. They never replace it.

**No sheet-only or text-only completion**: none of the following completes a run: the sheet in text, the reader layers ① ② ③ in text, a request for the sheet only, a working draft for the owner, an input to another skill (perception-flow, `brand-holotype-check`), a one-page AID sheet, a deck, or a PDF, when the verified image file does not exist. These forms may still be produced as working material. They do not close the run.

**Fallback (Section T3 Dual-Mode Output):** If the master cannot be opened or rendered in a text-only runtime, deliver the checked copy-pasteable Japanese Markdown Brand Holotype Model sheet cleanly in Default Mode rather than aborting.

**Section T self-check, run at the end of every run**: (1) the filled Holotype template image exists as a saved image file; (2) the six verification checks passed on that file, including the fixed palette (#C62128, #111111, #FFFFFF) and the absence of （案）, （仮説）, 未確認 and 未判定 (Section T1); (3) the delivery includes the image; (4) nothing in the run calls it complete, finished, or delivered without that image. If item (1) cannot be met, the run is BLOCKED/INCOMPLETE. The result is recorded with the build, not shown to the reader.

## T1. v1.14.0 Palette Lock and Delivered-Holotype Marker Removal

### Section T3: Dual-Mode Output Override (v1.21.3 / UX-LIB-01)

**Authority and scope:** This Section T3 (2026-12-28) supersedes Section T's hard PNG terminal gate across all runtimes.
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** A run of `brand-holotype` completes cleanly by delivering the checked, copy-pasteable Japanese Markdown Brand Holotype Model eight-element sheet ready for corporate ringi or slides. Text-only runtimes never abort for lack of PNG rendering.
2. **Optional Visual Card / Slide Mode (PNG / .pptx):** When explicitly requested by the user or at final chain exit in a rendering-capable runtime, render and visually verify the filled Brand Holotype Model template image (`#FFFFFF` ground, `#111111` text, single `#C62128` accent).

**Authority and scope**: This Section T1 is the v1.14.0 override, added under the owner's two live-test findings of 2026-12-27. It sits with the override material at the head of this skill, beside Section T. For the look of the rendered Holotype image and for the markers on the delivered Holotype, it overrides any conflicting instruction anywhere in this file, including F2, F3, the Ishii module, the deck rules, the deck quality check, the self-checks, and the preserved historical bodies below. It changes nothing else. The eight elements, their order, their tests, the procedure steps and their order, and the Section T terminal image gate stay as they are.

**Delivered Holotype and working record**: the delivered Holotype is the rendered PNG image of the filled Holotype template, and every copy of the Holotype a run delivers or hands on: the sheet text when it accompanies the image or is handed on, the deck and its PDF, the reader layers ① ② ③, a brand book made by the added module, and a one-page AID sheet. The working record of a run is its internal notes (the 注記 beside the sheet), its evidence ledger, and its build record.

**1. Fixed palette**: the filled Holotype template image uses AID's fixed palette only: red accent #C62128, near-black text and lines #111111, white background #FFFFFF. No other accent or theme colour (such as green, blue or teal) is permitted. Only #C62128, #111111 and #FFFFFF may appear, plus at most neutral light gray for subtle dividers or borders where the template needs subtle structure. The runner does not choose colours, and does not take colours from an earlier look of the slides or from the brand being defined. The template's own colours are kept as they are when they match this palette; where a filled copy would show another accent colour, the image is not accepted.

**2. No markers on the delivered Holotype**: the delivered Holotype carries zero of the markers （案）, （仮説）, 未確認 and 未判定, in any bracket style or without brackets, and carries no English state label (such as WORDING UNJUDGED) in their place. The （案） marking is removed from the template and from the output instructions; it is not moved to another delivered form. Every box on the delivered Holotype holds its definition, written as the definition itself, with no marker beside it. Where Purpose, Vision, Mission or Values is a proposal for the owner, where evidence is missing, where a statement is a hypothesis, and where A06's wording is not yet judged, the box is written without a marker.

**3. What the working record keeps**: the working record of a run may keep the epistemic annotations (a proposal awaiting the owner, 仮説, 未確認, 未判定, and A06's wording state) to track evidence status and owner decisions. Keeping them there is required where the earlier rules ask for them; it never puts them on the delivered Holotype. Nothing unknown is invented to fill a box: a box whose evidence is missing states only what is known, and what would settle it stays in the working record.

**4. Checks before completion**: before the run reports itself complete, the runner opens the saved PNG and checks that (a) its colours are only #C62128, #111111 and #FFFFFF, plus at most neutral light gray dividers or borders, and (b) none of （案）, （仮説）, 未確認 and 未判定 appears anywhere on it. The runner also checks every other delivered Holotype copy for the same four markers. If check (a) fails, the image is regenerated in the fixed palette and checked again. If check (b) fails, the marker is removed from the delivered form, kept in the working record where it tracks evidence status, and the image is rendered and checked again. The result of both checks is recorded with the build, not shown on the image. (f) Bare-label / no-added-gloss gate (v1.18.0): 大義 labels are bare (`Vision`, `Mission`, `Value`, and `Role`, the four named rows the delivered sheet always renders inside 大義; `Purpose` is not a row on the delivered sheet, Section T4) with zero parenthetical glosses or paraphrase labels added anywhere on the delivered sheet.

## T2. v1.16.0 Delivered-Sheet Structure: Full 大義 on the Sheet, No Structural Offloading

**Authority and scope**: This Section T2 is the v1.16.0 override, added under the owner's finding of 2026-12-27 from the model run of v1.15.0: the delivered sheet's 大義 box held a single purpose sentence, and the Vision, Mission and Values breakdown was pushed into a separate notes PDF instead of appearing on the sheet. The run read this skill's sheet-output instructions as allowing that. The framework did not change; the output layer did. This section sits with the override material at the head of this skill, beside Sections T and T1. For the structure of the delivered sheet, it overrides any conflicting instruction anywhere in this file, including F3, F8, the Output template rules, the deck rules, the self-checks, and the preserved historical v1.5.0, v1.4.0 and v1.2 bodies below, in particular every instruction that keeps A01 to one short sentence or puts Vision, Mission, Values or Role only in a separate note. It changes nothing else. The eight elements and their definitions, the procedure steps and their order, the Section T terminal image gate, the Section T1 palette lock and marker removal, the first-contact wording, the template form and F3 (kept character for character) stay as they are.

**The delivered sheet**: the delivered sheet is the filled Holotype template image (the rendered PNG of the sheet slide, Section T), and every copy of the sheet a run delivers or hands on: the sheet text when it accompanies the image or is handed on, the deck and its PDF, and a one-page AID sheet. The reader layers ① ② ③, where they show the eight boxes, follow the same structure.

**1. The full 大義 structure is on the delivered sheet**: the 大義 is not one sentence. The 大義 area of the delivered sheet renders 大義 with its named, labelled parts inside it, each on its own labelled line, in the form of the Output template:
・Purpose: the reason the brand or business exists, faced outward, on its own line. [Superseded for the delivered sheet by Section T4, v1.19.0: there is no Purpose row on the delivered sheet; Purpose stays a working-record umbrella label only.]
・Vision: the world the brand wants to realise.
・Mission: the brand's mission in realising that Vision.
・Values: the conduct and values respected in carrying out the Mission. [v1.17.0: the gloss （利益になってもしないこと） is an AID addition that narrows Value; under the 2026-12-27 faithful-to-original ruling it is removed from the delivered sheet and stays only as an internal working-record question. Caveat: this structure rests on paraphrase notes of The Art of Marketing, Column 6; the word-for-word check against the Master is still on hold.]
・Role: always rendered as a named row inside 大義, as one of the four named rows the delivered sheet always renders inside 大義: Vision, Mission, Value (singular), Role (owner decision 2026-12-28 04:43 JST, Section T4). Role is filled with the brand's own role where a portfolio exists; where the brand stands alone, the Role row states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder. Whether a portfolio exists is settled in the working record; it decides what the Role row says, never whether the row appears. [The earlier v1.16.0 wording, which showed Role only for a brand managed in a portfolio and showed no Role line when the brand stands alone, ended 2026-12-28 04:43 JST by that owner decision.]
This is the skill's own AID display rule: 大義の中にVision／Mission／Valueを置く (F3). Where the company uses other labels for Vision and Mission, the content decides which part is which, and the labels follow procedure step 3. All eight boxes stand: 大義, 市場・競合, ターゲット消費者, ベネフィット, エクイティ, パーソナリティ, アイコン, 機能・性能. A 大義 area that lacks any of the four named, labelled rows Vision, Mission, Value or Role inside it fails this gate (Section T4). A missing part is never filled by invention: where the owner has not stated it, the proposal is written on its labelled line without any marker (Section T1), and its status stays in the working record.

**1a. Bare labels and no added glosses on the delivered sheet (v1.18.0 gate, 2026-12-27)**: the delivered sheet carries ONLY the framework's published original headings and bare element names (`Vision`, `Mission`, `Value`, and `Role`, all four always rendered inside 大義; no `Purpose` row, Section T4). Zero added parenthetical glosses or paraphrase labels (such as `（理想の世界）`, `（私たちがすること）`, `（利益になってもしないこと）`, or `（ポートフォリオ内の役割、該当時のみ）`; that last gloss is itself an AID addition and never licenses omitting the Role row) may appear on the delivered sheet. Explanatory questions stay in the internal working record only. Published headings that the original carries (such as `市場・競合（Source of Business）`) stay intact; any other box heading whose exact original wording is not established in held sources (`ベネフィット（便益）`, `エクイティ（現在）／獲得したい意味`, `パーソナリティ（人格）`) is held open for verification against *The Art of Marketing* (2021) rather than guessed.

**2. No structural offloading**: no part of the framework's structure (Vision, Mission, Value, Role, which is always rendered, or any of the eight boxes) may be moved off the delivered sheet into a notes file, a companion PDF, the 注記, the speaker notes, an appendix, or any second document. The sheet is the deliverable. Notes may exist as a working record for reasoning, sources, dates, evidence states, assumptions, owner decisions and missing data, but the run is not complete without the full structure rendered directly on the delivered sheet. The box-length guides (procedure step 8 and the Output template rules) shorten wording only. They never move a named part of 大義, or any box's definition, to the notes. A separate notes PDF or notes file never stands in for a part of the structure, and it is never the place where Vision, Mission, Values or Role are recorded for delivery.

**3. No working annotations on the delivered sheet**: the delivered sheet carries none of （案）, （仮説）, 未確認 and 未判定, as Section T1 already requires. Rendering the full 大義 structure never brings one of these marks onto the sheet.

**4. Checks before completion**: before the run reports itself complete, the runner opens the saved PNG of the delivered sheet and checks: (a) the 大義 area shows the four named, labelled rows Vision, Mission, Value (singular) and Role inside it, with no Purpose row (Section T4); (b) the Role row is present and filled with a finished value under the Role filling rule in point 1, with no marker and no 該当なし-style placeholder, and no Role is invented; (c) all eight boxes are present on the sheet; (d) no part of the structure sits only in a notes file, a companion PDF or any second document; (e) none of （案）, （仮説）, 未確認 and 未判定 appears anywhere on it. The runner checks every other delivered copy of the sheet for the same five points. If any check fails, the sheet is fixed, the image is rendered again, and the checks are run again. A run whose delivered sheet has not passed all five checks is not complete. The result is recorded with the build, not shown on the sheet.

## Changelog


- v1.21.6 (2026-12-29): Added the upstream foundation (chosen strategy and Canonical Quadrant) to Required Evidence Inputs, so the Brand Holotype Model is not defined before the layer above it is locked.
- v1.21.5 (2026-12-29): Added Canonical Living-Doc Exit Save (`brand-holotype-lock.md`) and Load -> Detect Delta -> Versioned Update contract with upstream-change cascade and STALE marker rule; removed brand-specific tagline from public skill text for brand-agnostic boundary compliance.
## Section T4. Settled Locked Template v1.3 & AID Template-Design Override (v1.21.1, naming rule 2026-12-28 10:04 JST: framework name written in full on the sheet; Role rule as settled in v1.21.0, 2026-12-28 04:43 JST; template design as settled in v1.20.0, 2026-12-27 20:22 JST)

**OVERRIDE AUTHORITY (2026-12-27 20:22 JST):** The owner ruled that the original Brand Holotype Model figure (`brand-holotype-original-template.jpg`, source file ID `1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`) is the reference for **structure and content only**, while **AID's own template design** governs visual design (superseding the author-tints and underlined-headings points of v1.19.0). This section strictly overrides Section T2 and any earlier layout, palette, or label rules for the delivered sheet:

1. **Locked template file (T8 SHA-256):** `template/brand-holotype-sheet.html` (template v1.3, SHA-256 `beeca91cb1b04fb7e02f9ebf19ab799350a79df48217d09c5b130494db1766cc`), rendered via `template/render_sheet.py` to A4 landscape `3508 x 2480` PNG (specified in `template-spec.md`).
2. **大義 contents (four named rows always rendered; Purpose row dropped; singular Value):** Inside `大義`, the delivered sheet **always renders four named rows**: **`Vision`**, **`Mission`**, **`Value`** (singular, superseding `Values`), and **`Role`**, in that order, in both blank and filled runs (owner decision 2026-12-28 04:43 JST: "Put the Role row back, fix the skill, re-run the Holotype sheet."). The owner-supplied original figure (`1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`) carries the Role row inside 大義, with the published definition Role：同一企業内に複数のブランドが存在する場合など、ポートフォリオ内で固有の役割があるのであれば、それを記述しておく。 The row is part of the structure, so it is never omitted, including when it would otherwise be left empty. **Role filling rule:** Role is filled with the brand's own role where a portfolio exists; where the brand stands alone, the Role row states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder. For AID, the run inputs support this directly: AID is the marketing skill library that runs inside the AI the user already has. The locked template refuses to render a filled sheet whose `taigi.role` is empty, a placeholder, or a 該当なし-style value. **There is NO `Purpose` row on the delivered sheet** (`Purpose` remains a working-record umbrella label only).
3. **Exact 1-3-4 eight-box structure and bare labels (no box numbers, no arrows, no added glosses):**
   - Top tier (full width): `大義`
   - Middle tier (3 equal boxes): `市場・競合` (sub-labels `製品カテゴリー市場`, `ベネフィット市場`), `ターゲット消費者` (sub-labels `ブランド・ターゲット`, `プロモーション・ターゲット`), `ベネフィット`
   - Bottom tier (4 equal boxes): `エクイティ`, `パーソナリティ`, `アイコン`, `機能・性能` (verbatim `機能・性能`, eighth / bottom-right, NOT `機能・特徴`).
4. **AID template visual design (Owner ruling 2026-12-27 20:22 JST):** Palette is strictly `#111111` (foreground), `#C62128` (brand accent: 2.8 pt top rule and `大義` heading on Tier 1), `#FFFFFF` (ground and Tier 2/3 cards), and the structural greys (`#F2F2F2` soft fill on Tier 1, `#BDBDBD` 1.0 pt card borders, `#666666` secondary labels/credit). **Zero author per-box colour tints** and **zero underlined headings**; typography follows `aid_design_standards` v1.2 (`Noto Sans JP`) and the A4 legibility minimums (fields >= 8.5 pt, sub-labels >= 7.0 pt, footer >= 6.5 pt).
5. **Removed non-original additions:** No arrows, no separate `「もうかっても、しないこと」` box (that gloss stays off the delivered sheet), no question-style labels, no parenthetical glosses, and no disclaimers (`未確認`, `未判定`, `（案）`, `（仮説）`, `実際`, `設計`).
6. **Rule 5 annotation on historical fifth-vs-eighth notes:** Historical lines below (including the v1.5/Master prose stating "The installed original and the AID display put 機能・性能 fifth") are preserved as historical record under Rule 5 and are superseded for the delivered sheet: the verified original figure (`1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`) places **`機能・性能` eighth (far right of the bottom row)**, after `エクイティ`, `パーソナリティ`, and `アイコン`.
7. **Singular `Value` rule across active skill text:** In all active outputs and working records of v1.19.0+, use the author's singular term **`Value`** (not `Values`).
8. **Rule 5 annotation on every earlier Role-omission passage (v1.21.0, owner decision 2026-12-28 04:43 JST):** Every earlier passage in this file that showed the Role row only when a portfolio exists, showed no Role line for a single or standalone brand, or called Role conditional (in the description, the F1 version differences, Section T1, Section T2, the v1.16.0 override annotations, the procedure, the portfolio decision rule, the Output template rules, the deck rules and checks, the self-checks, the worked example, the changelog, and the preserved historical bodies) is corrected where it is an active rule, or kept as historical record and marked ended where it is preserved text. None of them is in force for the delivered sheet. Wherever this file mentions Role in 大義, the governing rule is point 2 of this section: the delivered sheet always renders the Role row inside 大義, and the row is filled under the Role filling rule.


- **1.21.3 (2026-12-28)** - Residual decoupling cleanup. Replaced office-suite and shared-storage product names with vendor-neutral terms (document editor, slide deck master, shared template repository, source file ID). Replaced the internal validation ID with the canonical slug `brand-holotype-check`. Expanded prose uses of the three-letter framework initialism to Brand Holotype Model in full, leaving immutable management record IDs unchanged. Marked the missing original-instructions pointer as a historical provenance note, not a live local file path. Framework content, template, palette, and delivered-sheet rules unchanged.
- **1.21.2 (2026-12-28)** - Vendor decoupling and hygiene cleanup. Removed the named image model version from the generated-image rule (a generated image, made by whichever image generator the reader uses, is used only for subjects that are not real, and is labelled as an image). Replaced model and seat names in run and verification records with neutral wording, internal framework and skill IDs with canonical slugs or descriptive names, internal standards-question labels with descriptive labels, and the retired Japanese project name in the 2026-12-21 name amendment with a neutral reference. Framework content, template, palette, and delivered-sheet rules unchanged.
- **1.21.1 (2026-12-28)** - 2026-12-28: Standardized framework name to Brand Holotype Model in full per owner naming rule. Sheet header, page title and credit line on locked template v1.3 (SHA-256 `beeca91cb1b04fb7e02f9ebf19ab799350a79df48217d09c5b130494db1766cc`) now read ブランド・ホロタイプ・モデル / Brand Holotype Model and Brand Holotype Model：音部大輔...; the header English label moved from M+146 to M+222 so it clears the longer Japanese title. Structure, content, palette and the Role rule are unchanged from template v1.2.
- **1.21.0 (2026-12-28 04:43 JST)** - Owner Role-row fix, after run 1c (a model run, v1.20.0) delivered a sheet without the Role row inside 大義 by following the former Section T4 point 2. Section T4 point 2 corrected: the delivered sheet always renders four named rows inside 大義 (Vision, Mission, Value singular, Role); the former portfolio-conditional omission wording is deleted. Role filling rule added: the brand's own role where a portfolio exists; where the brand stands alone, the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder. Full-file sweep: Section T1 check (f), Section T2 points 1, 1a, 2 and 4, procedure steps 3 and 8, the portfolio decision rule, the box-length rule, the slide master form line, deck rule 5, deck check H2 and self-check 1 corrected; the worked example now carries a filled Role row; the description, the F1 version differences, the v1.16.0 note after F3, the v1.16.0 override annotations on the preserved bodies, the preserved bodies' Role-condition lines, and the 1.16.0 to 1.19.0 changelog entries are marked ended under Rule 5 (Section T4 point 8). Locked template v1.2 (SHA-256 `ac9940f6372af245d3c3ebcc141891ba7cc78707ef7414d4e15767d9ac1a9997`): Role is a permanent row, `taigi.role` is required on filled runs, and 該当なし-style Role values are refused. `template-spec.md` and `sheet-data.example.json` updated. Everything else from v1.20.0 stands: 1-3-4 structure, bare labels, no Purpose row, singular Value, AID palette and typography, no author tints, no underlined headings.
- **1.20.0 (2026-12-27 20:22 JST)** - Owner template-design correction: shipped locked template v1.1 (SHA-256 `b327e5f36daab9f9933a93bd2a510e7984ec44902f2b507ae059c7a5c5097e6e`) in pure AID template design (`#111111`, `#C62128`, `#FFFFFF`, the structural greys `#F2F2F2` / `#BDBDBD` / `#666666`), removing all author per-box colour tints and underlined headings while preserving exact original 1-3-4 eight-box structure, bare labels, singular `Value`, `Role`, no `Purpose` row, and `機能・性能` eighth.
- **1.19.0 (2026-12-27)** - AQ4 settled against owner-supplied original figure `brand-holotype-original-template.jpg` (source file ID `1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r`). Built and locked `template/brand-holotype-sheet.html` (template v1.0, SHA-256 `0e69c0002bb60836a8ca55cf57213600b510a4d094fa38437f9af3a8cacf5d01`), `template/render_sheet.py`, `template/sheet-data.example.json`, and `template-spec.md`. Added Section T4: dropped `Purpose` row from delivered sheet (`大義` carries `Vision`, `Mission`, singular `Value`, and portfolio `Role` only [the portfolio-conditional reading of Role ended 2026-12-28 04:43 JST, v1.21.0: the Role row is always rendered]; `Purpose` stays working-record umbrella only), locked verbatim underlined headings and 3-tier geometry with `機能・性能` eighth (bottom-right), preserved author's five meaning tints per the structural grey rule, removed `「もうかっても、しないこと」` gloss and arrows, standardized active naming to singular `Value`, and annotated historical fifth-vs-eighth lines under Rule 5 (closing Q10).
- **1.18.0 (2026-12-27)** - Widened bare-label and no-added-gloss gate on delivered sheet, under the owner's 2026-12-27 standing QA rule (superseding the Values-only pass of v1.17.0, which remains archived untouched in the shared template repository): removed ALL parenthetical glosses from 大義 delivered-sheet labels (`Vision`, `Mission`, `Values`, and portfolio-only `Role` [portfolio-conditional reading ended 2026-12-28 04:43 JST, v1.21.0] are now bare names only; explanatory glosses stay in internal working records only), added explicit Section T2 Rule 1a (Bare-Label / No-Added-Gloss Gate) and Completion Check item (f), audited all seven remaining box headings against held sources (retaining `市場・競合（Source of Business）`, `ターゲット消費者`, `機能・性能`, `アイコン`, and referring `ベネフィット（便益）`, `エクイティ（現在）／獲得したい意味`, and `パーソナリティ（人格）` for a word-for-word check against The Art of Marketing, 2021). BUILT, NOT PROVEN.
- **1.17.0 (2026-12-27)** - Delivered-sheet Values gloss removal, under the 2026-12-27 ruling: removed the AID-added gloss （利益になってもしないこと） from the delivered sheet (Section T2, procedure steps 3 and 8, Output template, the slide master form, deck rule 5, and worked example). The gloss narrows Value and now stays only as an internal working-record question, never printed on the delivered sheet. Kept Purpose, Vision, Mission, Values, and portfolio-only Role [portfolio-conditional reading ended 2026-12-28 04:43 JST, v1.21.0], plus #111111 / #C62128 / #FFFFFF palette, first-contact wording, and locked tagline untouched. Recorded caveat that the word-for-word Master check against The Art of Marketing, Column 6 is still on hold. BUILT, NOT PROVEN.
- **1.16.0 (2026-12-27)** - Delivered-sheet structure fix, under the owner's finding of 2026-12-27 from the model run of v1.15.0: the delivered sheet's 大義 box held a single purpose sentence, and the Vision, Mission and Values breakdown was pushed into a separate notes PDF. Section T2 added. The delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the Role row is always rendered]; a single purpose sentence without them fails. No part of the framework's structure may be moved to a notes file, a companion PDF or any second document; notes may stay as a working record, and the run is not complete without the full structure on the delivered sheet. The delivered sheet carries none of （案）, （仮説）, 未確認 and 未判定 (Section T1). Marked as overridden by Section T2, wording kept: F8 reader-layer line, the preserved v1.5.0 body's A01 compact rules, separate-note rule, forbidden-expansion rule, compact-rule check, deviation class 1 and crosswalk boundary note, the preserved v1.4.0 body's A01 rule and self-check, and two preserved deviation records. A v1.16.0 note after F3 scopes F3's separate notes to the working record; F3 itself is character-identical. Clarified in the output layer: procedure step 8, the box-length rule, the portfolio decision rule, the slide master form line and deck check H2; the worked example's single-brand Role line (該当なし) is removed from the delivered example [ended 2026-12-28 04:43 JST, v1.21.0: the worked example carries a filled Role row]. Palette lock, first-contact wording, locked tagline, template form and framework content unchanged. BUILT, NOT PROVEN.

- **1.15.0 (2026-12-27)** - Owner tagline sweep order (2026-12-27). Replaced the retired public tagline in the first-contact rule with the active brand's approved public tagline. Historical 2026-12-21 version-difference note preserved untouched. F3 stays character-identical.
- **1.14.0 (2026-12-27)** - Two live-test fixes from the owner, 2026-12-27. (1) Palette lock: a live run rendered the Holotype image in green because this file never named the template's colours. Section T1 added; AID's fixed palette (red accent #C62128, near-black #111111, white background #FFFFFF; no other accent colour; at most neutral light gray dividers or borders) written into the Output template rules, Section T and F9; palette check added to Section T verification. (2) Marker removal: a live run printed （案） on the Purpose, Vision, Mission and Values lines and （仮説）, 未確認 and 未判定 across the boxes. The delivered Holotype now carries none of these markers; the working record may keep them. Rewritten to keep the markers in the working record: Section P4 completion condition and self-check item (5), F2 Absent Evidence Rule, three Ishii module passages, Inputs and missing data (two lines), procedure step 5, two decision rules, the sourced-claim gate, the Output template rules, deck rules 2 and 5, deck quality items C5c and M2c, self-check 1, and the matching lines in the preserved v1.5.0 and v1.4.0 bodies and the preserved plain explanation. The worked example's delivered lines are cleaned (the four A01 lines, the Personality line, the Equity line, and the coherent summary line), and the hair salon example's delivered lines are cleaned. A v1.14.0 note after F3 scopes F3's states to the working record; F3 itself is character-identical. BUILT, NOT PROVEN.
- **1.13.0 (2026-12-27)** - Terminal image gate, under the decided standard of 2026-12-27: a skill run is complete only when it produces the output the skill exists to produce, in its designed form, and for a framework skill that form is the filled template, which for this skill is an image. Section T added. The sheet-only and text-only endings are closed in the wording: the sheet-only return in "When the deck is made", the working-form fallback in "Load before filling the deck", the stop in deck rule 1, the optional-deck line in the preserved v1.5.0 body, the default line of the Output template, procedure steps 8 and 9, F9 item 5, and the self-check heading "before sending". Where the image cannot be produced, the run reports itself BLOCKED/INCOMPLETE. Seat names and internal record paths carried from earlier versions are replaced with neutral wording, and carried em dashes are replaced. Substance and step order otherwise unchanged. BUILT, NOT PROVEN.
- **1.12.0 (2026-12-22)** - Module "Keeping the definition over time", from 石井賢介's branding textbook on note, added 2026-12-22. Six sentences marked [Ishii module, 2026-12-22] let the module stand in the output, and one module is placed before F7. The eight elements, F3, F4 and Sections R, R2, S, P and P4 keep every word. Nothing is removed. BUILT, NOT PROVEN.
- **1.11.0 (2026-12-21)** - A06 wording gate by AID, under the owner's rulings of 2026-12-21 at 18:49 JST ("the copywriting is piss poor", "It sounds like a kindergartner", "The direction is not that", "Don't rewrite it, fix the skill", "What is wrong with it what is wrong with it? Is it the skill or the chain or what?"). Diagnosis: Section P's self-check tested A06's content only, and nothing anywhere judged its wording. The tone-lock step states in its own text that it writes no copy and judges no copy, and it is not yet in the live chain; the step 6 copy skills are the system's only writing judgment, and A06 crossed to step 6 only as a judging input, never as a candidate, while its text was declared locked inside step 4. The re-derived A06 text passed all four content items and was still a flat stringing of the required facts, which no content item can catch. Fix, all in Section P (AID layer): P4 changes A06's completion condition (content is decided and locked by this skill; the wording is produced and judged at step 6 by the copy skills, under the tone-lock step when that line is in the chain, with A06's text as a candidate; until that pass is recorded, A06 is delivered marked WORDING UNJUDGED, and the mark travels with the field); self-check item (5) records the wording state and fails any run that reports A06 as locked without the step 6 record; P1 gains the figure clarification (A06 names a figure, a person the target pictures, not a list of services that person performs, per the Master's own element definition of the field as a human character); and the Section P annotation names the preserved hair salon worked example's A06 line (v1.10.0 line 2407) as superseded by Section P, closing the disclaimer audit's one open instance without altering the preserved Master text. The AID self-application reading's A06 is re-marked WORDING UNJUDGED under the new condition; its text is untouched in this revision, on the owner's order. F3 is unchanged, the Master is unchanged in substance, and no existing gate is weakened. F12 count updated to the measured v1.11.0 count.
- **1.10.0 (2026-12-21)** - A06 Personality content override by AID, under the owner's rulings of 2026-12-21 at 18:40, 18:42, 18:44 and 18:45 JST. Section P added (AID layer): A06 is who is most suitable to provide the benefit to the target (the owner's governing definition, restoring the Master's own element definition, derived from Target + Benefit, into the operative specification the governing F3 never carried), enforced by the suitability test, the Master's interchangeability question, and three named failure shapes (process, hygiene, not-knowing lead) in Section P's own self-check. Grounds: the AID self-application run filled A06 with internal working discipline, the owner's first rejection ("wtf does that mean to the reader"); the hygiene-only correction drew the second ("but why would I want to ask someone who emphasizes that"); the owner then fixed the definition itself and its negative test case ("It's definitely not someone who says I won't say what I don't know") and the general rule ("never output disclaimers as content"). F3 is unchanged, the Master is unchanged in substance, and no existing gate is weakened. F12 count updated to the measured v1.10.0 count.
- **1.9.0 (2026-12-20)** - Separation revision, under the owner's rulings of 2026-12-20 at 19:45 JST and 19:47 JST. Section S added: Brand Holotype Model and Perception Flow are separate, relevant content is applied inside the eight fields where it belongs, and no flow structure or Perception Flow hand-off belongs in this skill. Removed from the governing skill text: procedure step 10, the output template's hand-off line, the labelled superseded Perception Flow hand-off section including the seven-state rule, the worked example's filled hand-off block, and the deck note treating a Holotype plus Perception Flow request as one answer. The combined-output paragraph was replaced with a separation instruction, and the first-touchpoint bullet that prescribed a Perception Flow hand-off was removed. Removed passages are preserved in `build-history-v190-removed-flow-material.md`. The operative D12 prohibitions stay in force. F3 is unchanged, the Master is unchanged in substance, and the current case outputs are unchanged. F12 count updated to the measured v1.9.0 count.
- **1.8.1 (2026-12-20)** - Decision hand-off revision by AID, under the owner's rulings of 2026-12-20. Section R2 added only: it expressly supersedes Section R's concrete this-week action mandate, which is withdrawn, and replaces it with a decision hand-off (the decisions as commitments, what changes, what stops, what is refused, and what the next layer receives) plus plan-readiness on the Perception Flow pattern (current perception, target perception, and the gap a plan must close, drawn only from that run's eight-element findings), including the intended perception shift stated in observable terms as a hand-off item, with no measurement work added. Actions appear only where the framework's own findings produce them as part of the hand-off. S1, S3, S4 and S5 continue in full; S2 is satisfied through the hand-off's refusals. The recorded R13 parity verdict stands and is not overturned; only the rebuild target and the retest standard changed. v1.8.0 reproduced in full, Section R included as history; F3 unchanged; F12 count updated to the measured v1.8.1 count.
- **1.8.0 (2026-12-20)** - Rendering-override rebuild by AID. Cures the R13 blind retest parity defect of v1.7.0 (skill average 15.5, plain average 16.5): the plain layers stated a conclusion but gave the owner no concrete action for this week, and one plain layer presented a hypothesis as already decided. Adds Section R only: concrete this-week actions in the plain layer (action, named role, visible done-state, traced to that run's own element findings, at most three), open decisions rendered as actions, S1 decision first, S2 exclusions surfaced early, S3 length discipline in the reader layers, the S5 tension and its fidelity-first resolution stated on the face of the skill, and the section F plain-layer rules F1 to F5 carried in. v1.7.0 reproduced in full; F3 unchanged; F12 count updated to the measured v1.8.0 count.
- **1.7.0 (2026-12-20)**, Internal-takeover rebuild by AID (internal route). Fixes the two Gate 1 failures of v1.6.0 (report gate1-v160-report.md): (1) F3 restored, the Master v0.3 Part 2 "Finished output" specification inserted verbatim and complete; (2) custody rebuilt, v1.4.0 and v1.5.0 bodies reproduced in full below (v1.6.0's condensed "PRESERVED" summaries are dropped); the Perception Flow hand-off section inside the v1.4.0 body is labelled a superseded historical record. F4 V1 restored to the Master's exact wording, gloss moved to a separate note line. F12 custody statement replaced with measured character counts. F1, F2, F5, F6, F7, F8, F9 carried from v1.6.0 as written.
- **1.6.0 (2026-12-19)**, Full-sweep rebuild (web route). Gate 1 FAIL: F3 empty (D11); custody 14,058 chars = 12.7% of v1.4.0 (F12). Case outputs C14/C6/C1 clean on D12/D13/D5/D14.
- **1.5.0 (2026-12-19)**, Mandatory Master structure upgrade (Master v0.3 output specification, A01-A08 short-value + separate-notes discipline, E1-E7 / V1-V5 audits). Body reproduced in full in this version below.
- **1.4.0 (2026-12-19)**, Long full version (110,473 chars). Body reproduced in full in this version below; it is the custody floor.

## F2. Source Pin & Evidence Labels
- **Pinned Source**: 音部大輔『The Art of Marketing マーケティングの技法』2021年日本語電子版。Kindle ASIN `B09MVQ3B79`、2021-11-26発行、宣伝会議、ISBN `9784883355259`、© Daisuke Otobe 2021（S0, 奥付UI 322）。
- **Schema**: Framework Study Master v1.2
- **Evidence Labels**:
  - `[A]`＝直接読了範囲に帰属する暫定言換え（逐語引用なし、全`[A]`のQuote gateはHOLD）
  - `[C]`＝原著の説明例の範囲
  - `[I]`＝適用上の推論・constructed
  - `[P]`＝名前を付した実務資料
  - `[AID]`＝本運用の設計判断
- **Locators**: S0（奥付UI 322）、S1（Col 6／UI 298）、S2（Col 6／UI 302）、S3（Col 3／UI 286–288、Col 6／UI 302–304）、S4（Col 6／UI 302）、S5（Col 6／UI 303–304）、S6（Col 3／UI 288終盤）、S7（Col 6／UI 304終盤）、SF（Col 6／UI 300–301図表示・判読未了HOLD）。
- **Absent Evidence Rule**: 証拠がない・未確認の項目は、作業記録（内部の注記・根拠台帳）に「未確認」または「not supplied」と明記し、決して推測や架空の事実で埋めない。届けるホロタイプ（PNG画像と、届けるホロタイプの写し）には「未確認」を書かない（Section T1）。

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brand Holotype Model (ブランド・ホロタイプ・モデル)** (`brand-holotype`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged...):

0. **Upstream foundation: chosen strategy and Canonical Quadrant (required, upstream layer):** the locked strategy record (`strategy-and-target-lock.md` or equivalent) and the completed Canonical Quadrant saved with it, with version or date. The Brand Holotype Model is defined after strategy is set. If the strategy or the Canonical Quadrant is missing, stale, or provisional, do not invent one: hold and route to the strategy stage, or mark the Brand Holotype Model provisional only under the existing rule for strategy reasoned inside the run.
1. **Parent brand equity and association baseline**: Verified brand-tracking, customer survey, or qualitative association data showing what the parent brand credibly stands for today (dated within 12 months).
2. **Target extension category and buyer-fit evidence**: Category demand data, buyer overlap evidence, and competitive intensity in the target extension or sub-brand space (dated within 6 months).
3. **Portfolio revenue, margin, and cannibalization data**: Current SKU/brand-line sales, margin contribution, and cross-purchase overlap from internal sales records (last 4 quarters).
4. **Operational and trademark/naming constraints**: Confirmed legal availability, channel-partner requirements, and resource capacity to support distinct brand lines (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (parent-brand association audit, target-category buyer overlap check, and internal portfolio revenue/cannibalization review). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3. MANDATORY OUTPUT RULES (Verbatim from Working Framework Master v0.3, Part 2 Finished output)
以下は Master v0.3 の Finished output 仕様の逐語コピーである（要約・言い換え・並べ替え禁止）。

2. Finished output
[AID] 受領者には八項目の短い定義、別ノートに出所・日付・範囲・仮説・未確認・見直し条件を渡す。必須の証拠が欠けた時は「未確認」を有効な状態として残す。
| Field | Type | Allowed unknowns | Dependencies | Next decision | Tag |
| --- | --- | --- | --- | --- | --- |
| A01 Purpose／大義 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A02 Market / Competition／市場・競合 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A03 Target consumer／ターゲット消費者 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E5 | 何を約束・保持・再確認するか | [AID] |
| A04 Benefit／ベネフィット | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E1・E6 | 何を約束・保持・再確認するか | [AID] |
| A05 Equity／エクイティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E2・E4 | 何を約束・保持・再確認するか | [AID] |
| A06 Personality／パーソナリティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E3 | 何を約束・保持・再確認するか | [AID] |
| A07 Icons／アイコン | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A08 Function / Performance／機能・性能 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
[AID] 下表は著者の本文順を別に保持するcrosswalk。番号の読み替えは表示上の対応で、著者が示した記入順・因果順ではない。本文順のロケータはS1–S5。Quote gateは全行HOLD。
| Author order | Published Japanese term | AID display order | Boundary |
| --- | --- | --- | --- |
| [A] ① A01 | 大義 | ① | [AID] Purposeを親にVMVを置く表示。S1の呼称の揺れ・Role条件を別注記。 | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| [A] ② A02 | 市場・競合 | ② | [AID] 両方の視点を同じ箱で区別。 |
| [A] ③ A03 | ターゲット消費者 | ③ | [AID] 必要を先に書く表示は別の設計判断。 |
| [A] ④ A04 | ベネフィット | ④ | [AID] 仮説・実測を区別。 |
| [A] ⑤ A05 | エクイティ | ⑥ | [AID] 現在・借用／目標を分ける。 |
| [A] ⑥ A06 | パーソナリティ | ⑦ | [AID] 振る舞いとして短文化。 |
| [A] ⑦ A07 | アイコン | ⑧ | [AID] 候補と既存を分ける。 |
| [A] ⑧ A08 | 機能・性能 | ⑤ | [AID] 著者の番号と同じとしない。 |
[A] 大義の説明にはPurpose、Vision、Mission、Values、Roleが記述され、会社ごとのVision／Mission呼称の入替えと、複数ブランドでのRoleの用途がある（S1）。
[AID] AID表示は①大義の中にVision／Mission／Valuesを置く。これを唯一の著者階層としない。内部ミッションは別の私的参照に残し、対外の八箱へ転載しない。Roleを無条件に捏造せず、portfolioがあるか確認する。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[AID] Blank template（各欄の初期状態は未確認、空欄は使わない）：
| Field | Compact value | Notes / evidence |
| --- | --- | --- |
| [AID] A01 Purpose／大義 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A02 Market / Competition／市場・競合 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A03 Target consumer／ターゲット消費者 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A04 Benefit／ベネフィット | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A05 Equity／エクイティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A06 Personality／パーソナリティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A07 Icons／アイコン | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A08 Function / Performance／機能・性能 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
[AID] Author's full worked Brand Holotype Model：HOLD。読了したColumn 3の対比は八箱完成例ではなく、図の細字も未判読。原著の全欄を埋めた体裁を記憶や別資料から作らない。
[AID] Minimal scoped output：八欄と全ての状態・出所を明記し、不明を残す。これはWorking内部での最小書式で、原著の完成判定を満たすと主張しない。
[I] Constructed full development example＝返路ノート、Brand Holotype Model-DEV-20261215-R1-MASTER。前段の開発例R1を構造化した露出済みfamilyで、新規の未見評価ではない。次の全ては架空与件・設計候補である。
| Field | Constructed base value | Evidence / scope |
| --- | --- | --- |
| [I] A01 | 作品を託す人が返却経緯を確かめられる関係を支える。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A02 | 同じ記録作業を展示運営代理店へ委託、自分で表計算とメール、確認延期。実際の候補として与える架空条件。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A03 | 複数作品の返却状況を把握し、貸主へ根拠を渡して説明する必要がある主催担当者。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A04 | 返却経緯を一覧で確かめ、その記録を貸主へ渡して説明できる。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A05 | 現在・借用は未確認。目標の連想は返却の経緯が見えること。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A06 | 未確認や遅れを隠さず、次の確認を具体的に示す進行役。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A07 | 返路ノートの架空名称と番号タグ風表現は新規候補。認知未検証。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A08 | 作品別の仮ID、記録一覧、共有用出力。架空の与件で実在性能ではない。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
[I] 大義の別ノート例：Vision＝当事者が経緯を確かめられる未来、Mission＝主催者の記録・共有を助ける約束、Values＝未確認を示し変更を隠さない、Role＝単一ブランド設定・portfolio役割は未確認。これはAID表示に沿うconstructed記入で原著例ではない。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[I] Polished but invalid＝NM04：共有用出力が使えないと分かったのに、便益に「記録をそのまま貸主へ渡せる」を無条件で残す。代替手段の証拠がない時はE6の支持条件を破る。代替手段が実際に確認できれば別構成は許される。
[AID] Decision trail：各欄のnotesにSource ID又は人工与件ID、判断の種類、未確認、変える観察を付す。短い八箱に証拠全文を詰めず、次工程も条件を運ぶ（E7）。

[v1.14.0 note, Section T1] The F3 text above is kept character for character as the Master record. Where it, or the preserved bodies below, keeps 「未確認」 or a hypothesis state as a valid state, that state is kept in the working record of the run (the separate notes, the evidence ledger). The delivered Holotype carries none of （案）, （仮説）, 未確認 and 未判定.

[v1.16.0 note, Section T2] The F3 text above is kept character for character as the Master record. Where it says 短文＋別ノート, or gives 「大義の別ノート例」 with Vision, Mission, Values and Role, the separate notes are the working record for sources, scope, evidence states and review conditions. They are never the place where Vision, Mission, Values or Role are delivered. On the delivered sheet, 大義 carries Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists (Section T2) [ended 2026-12-28 04:43 JST by the owner decision recorded in v1.21.0, Section T4 point 2: the delivered sheet always renders four named rows inside 大義: Vision, Mission, Value (singular), Role].

## F4. Mandatory Self-Check List (Complete, Master v0.3 Invariants V1–V5)
毎回の出力末尾（クレジット行の直前）または内部検証で、Master v0.3 Part 6.3 / 13.1 の V1–V5 をこの順序で必ず実行する（項目の追加・削除禁止）：
1. **V1**：八要素が存在し、著者順とAID表示順を取り違えていないか。
2. **V2**：便益が消費者側、機能が提供側として区別され、支持する条件と未知が残るか（E1・E6）。
3. **V3**：ブランド対象と施策対象、現在の連想と目標、既存の識別特徴と候補の区別を失っていないか。
4. **V4**：大義の概念・Role条件と呼称の揺れを消さず、AIDの固定表示を唯一の著者命令としないか。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
5. **V5**：原著の言換え／推論／AID規則／人工与件／未評価が下流でも見分けられるか（E7）。
・注記（V1の表記対応）：著者順＝A01–A08、AID表示順＝①–⑧。この対応注記はV1本文の外に置く。V1本文はMaster §6.3の逐語である。

## F5. Exclusions, Named (Master v0.3 Keeps Out)
出力に以下を混入・輸入してはならない：
- **Push / Pull / Holding back（Switch / Four Forces）**：Master v0.3にない別フレームワーク。
- **Source of Business（売上の獲得元）テンプレート／独自グリッド**：Master v0.3 A02の定義にない独自枠として輸入しない（A02はカテゴリー視点と便益・仕事からの競合視点を分ける）。
- **パーセプションフローへの受け渡し（PFM hand-off）**：PFMの規則は本Masterに補作せず、出力にも非規定セクションを追加しない（D12）。
- **施策・実行ブリーフ（イベント優先順位付け、予算配分、SNS投稿計画、キャッチコピー案、ネーミング案、ロゴ案、広告運用計画）**：ブランド定義を置き換える形で先頭に出してはならない（D13）。
- **図7-1の細字・配置・細線の復元**：SFは判読未了HOLD。
- **原著からの逐語引用の創作**：Quote gateは全行HOLD。
- **AID運用ルール（A01親表示、4対4固定規則、必要先行書式、現在／借用／目標三分法、内部ミッション分離）の音部大輔本人への誤帰属**。
- **S6の逆向き誤帰属**：「固定された便益に対する代替手段の存在」をS6（著者の説明）に帰属させない（S6は「同じ機能から異なる便益の捉え方が成立し得る」ことのみ支持する）。

## F6. No Additions Rule (Strict Anti-D12 / Anti-D13 Enforcement)
本スキルが出力するのは **F8で規定された読者レイヤーと F3のMaster v0.3 仕様のみ** である。 [Ishii module, 2026-12-22] 例外は1つだけ。追加した点検「決めごとを守る点検」は、その点検の条件に合うときだけ、点検の本文が決めた場所に出す。八つの箱には何も足さない。
- **禁止**：ブランド定義の前に「施策優先順位」「予算配分案」「イベント集客計画」「SNS改善策」などの施策ブリーフを置くこと（**D13**）。相談者が「何を優先すればいいか？」「予算はいくらか？」と尋ねた場合でも、このスキルは**まずブランド・ホロタイプ・モデルの八項目定義を固定する**仕事に徹し、施策の優先順位や予算配分は「この定義が決まった後の別工程」として対象外であることを一言示すだけに留める。
- **禁止**：「→ パーセプションフローへの受け渡し」など非規定の受け渡しセクションを追加すること（**D12**）。

## Added module 2026-12-22: Keeping the definition over time（決めごとを守る点検）

Job of this module, one sentence: check the eight boxes against a second author's list of seven, say for a proposed change whether it is a new brand, an addition or a review, and find where what customers meet no longer matches the definition, and why.
When it runs: only after the eight boxes are written, and only when the request is about keeping or changing them: a brand book, a check that everything customers meet matches the definition, a proposed change to a box, or a feeling that the brand no longer hangs together. It never runs before the eight boxes exist, and it never fills a box.
Source pin for this module only: 石井賢介「【45分で分かる】P&Gでも教わらないブランディングの教科書」, note, published 2021-01-20, https://note.com/141ishii/n/n63313bdec009, live page read in full on 2026-12-22, chapters 4 to 6. Primary source for the author's own system. Secondary source for anything said about P&G or about a named brand. No output calls this P&G's method.
Labels: the seven essentials, how long each should stand, novelty going into how they are shown, the two kinds of mismatch, the six causes, the brand book and its reasons, and listing every contact point on a five-stage map are the author's. He names the map 5A and says that it is not really made for checking a brand. The rule that a proposal which does not fit the purpose is not carried out is also his. The matching of his seven to the eight boxes, the marks, the owner of each repair, "one repair first", and the source marks and the holder in the brand book are [AID].
What the author does not give, so nobody fills it in his name: a score, how often to check, who should do it, a way to rank mismatches, or data behind the three to five years. He names a one page pyramid but does not explain on this page how to fill it, so it is not made here. His figures on profit, prices and memory have no source and are never quoted.
Where it goes in the output: inside ②, directly after the standing credit line of ② (Brand Holotype Model, 音部大輔), and always before ③. The standing output above it stays exactly as it was, in the same order and the same words. The module ends with its own credit line. ① and ③ may use the module's result inside their own limits, and never say more than the module says.
When it does not run, nothing is printed about it.
Place in the chain: it is a keeping step after the brand definition. It receives the eight finished boxes of this skill. It hands on the one first repair to the person named in it, and any box that really has to change back to this skill's own definition work. It hands nothing to a Perception Flow.
Whose is what, and this never blurs: the eight boxes and their meaning belong to 音部大輔 alone. This module belongs to 石井賢介 and AID. It never renames, merges, reorders or rewrites a box. Where the two differ, the box stands and the difference is written in one line. The known differences:
- 石井 has no box for Equity. He treats the benefit as the meaning itself. In the Holotype, benefit (A04) and equity (A05) stay two boxes, so a change in equity is judged by the Holotype's own review condition and gets no time span from him.
- 石井 lists the point of difference as one of his seven and says that as a rule it is a function. The Holotype has no such box. It is read from A08 beside A04 and A02. Work on it belongs to points-of-parity-and-difference.
- On time they agree: the book advises against short term change and for at least some years of use after the definition. 石井 adds a span per item. That span is his, not the book's.
How this stands next to Section S, F5 and F6: the list of contact points is only a list of places to look. It has no line for what people think or how that should change, no stage goals and no hand-off, so it is not a Perception Flow and is never turned into one here. It plans no campaign, budget or copy. A request for the flow is a separate job (perception-flow). How this stands next to Section P and P4: 石井's sixth point (a character, not a mascot) and A06 speak about the same thing, a person. Section P still decides who that person is, and nothing from 石井 is used to fill or to judge A06. The module copies A06, and records A06's wording state in the working record. When A06 is WORDING UNJUDGED, that state is recorded in the working record, and the delivered Holotype and any delivered copy of it (the table, the brand book, ① and ③) carry no 未判定 mark (Section T1); the module never calls it 決まっている in the working record without that state. Contact points are held against the person in A06, not against its exact words. A wish that keeps the person and changes only the words is not a change of the box: it goes to the step 6 writing judgment. A wish for another person is first answered by item 4 like any other box, and goes back to Section P only when item 4 ends in a real change of the box. If the person now in A06 fails P2 or P3, the box goes back to Section P whatever its age, and item 4 says so. The module proposes no new words for A06 in either case.
For what buyers count as "a good one" in the market of A02, see the added module of points-of-parity-and-difference.
<!-- BEGIN ADDED OUTPUT BLOCK -->
決めごとを守る点検
1. 何のための点検か：ブランドの決めごとをまとめた冊子を作る／変えたいことがある／お客さんの目に触れるものがばらばら、のうち当てはまるものを1文で書く。
2. 決める人に確かめること：石井賢介は、決める人が、ブランドにかけるお金を「使って終わり」ではなく「先につながるもの」と見ていなければ、この後の作業はほとんど意味がなくなると言う。だから、いちばん先に見る。決める人（お金を出す人が別なら、その人も）がどう見ているかを1文で書く。分からなければ、聞く文を1つ書く。「使って終わり」と見ているか、そう聞こえる言葉があるなら、直し始める前に話すことを1つ書く。点検はそのまま続けてよい。
3. 7つの点と、上の8つの箱：次の表を書く。箱の言葉は写すだけで、書き直さない。パーソナリティの言葉がまだ判定されていなければ、その状態は作業記録に書き、届ける表には印を写さない（Section T1）。1つの箱に決まった所とまだ確かめていない所があれば、作業記録で分けて書く。
   | 石井賢介の7つの点 | 上の箱と、その言葉 | 今の状態（作業記録に書く。届ける表には書かない） | 見直しの目安（石井賢介） |
   | --- | --- | --- | --- |
   | 目的 | 大義： | | よほどの大きな出来事がない限り、変えない。変えるなら、新しいブランドを始めるのと同じ |
   | 戦う市場 | 市場・競合： | | 1〜2年では変えない。3〜5年では進んで見直す。年数より、お客さんがしたいことから見た市場が変わったときに |
   | お客さんと、したいこと | ターゲット消費者： | | 1〜2年では変えない。3〜5年で見直す |
   | お客さんの得ること | ベネフィット： | | 取り替えずに育てる。前のものを残して、上に足す |
   | ほかとの違い | 機能・性能のうち、比べる相手にない所（違いだけの箱はない）： | | 取り替えずに育てる。前のものを残して、上に足す。違いではない機能は、上の定義の見直し条件に従う |
   | 人柄 | パーソナリティ： | | 1〜2年では変えない。3〜5年に一度、市場やお客さんの大きな変化に合わなくなったときだけ。目印などと一緒に変える |
   | 目印（色、ロゴ、形、音、においなど） | アイコン： | | 1〜2年では変えない。3〜5年で考えてもよいが、とても慎重に。小さな手直しが基本。全部変えるのは、一からのやり直しと同じ。今の印象が重荷になっているときに考える |
   | なし | エクイティ： | | 石井賢介は書いていない。上の定義の見直し条件に従う |
4. 変えたいこと：持ち主が変えたいことを、1つずつ見る。まず、上の大義と合うかを見る。合わないもの（大義とぶつかるもの、大義が言っている相手や場面から外れるもの）は「しない」と書く（合わないことはしない、は石井賢介の決まり）。色や話し方などの見せ方の案は、大義とぶつからなければ「合う」と見る。大義が未確認なら「まだ比べられない」と書く。合うものは、次のどれか1つに分け、理由を1文で書く。
   - 見せ方を変えるだけ：してよい。新しさは、ここで出す。箱に書いてある目印そのもの（色、ロゴ、形、音など）を変えるのは、これに入らない。
   - 足す：前のものを残したまま、上に足す。
   - まだ変えない：その箱を決めてから、3年たっていない。
   - 見直しの時期か確かめる：3年以上たったか、年数が分からない。何が変わったかを確かめる。
   - 新しいブランドになる：目的を変える、目印を全部変えるなど。
   エクイティを変えたいときは、「上の定義の見直し条件で決める」と書く。「まだ変えない」と「新しいブランドになる」の両方に当てはまるときは、「まだ変えない」を答えにして、もう1つは理由に書く。いくつもの箱にかかわるときは、いちばん厳しい箱に合わせる。人物は同じまま、人柄の言葉だけを直したいときは、箱を変えることには数えず、「言葉の判定に回す」と書く。変えたいことがなければ「なし」と書く。箱を本当に変えるときは、上の定義の作業に戻す。
5. お客さんの目に触れるもの：知る、気になる、調べる、買って使う、人にすすめる、の5つに分けて、今あるものを全部書き出す。1つのものは1か所だけに書く。それぞれに、比べた箱（2つ以上あれば、箱ごと）と、「合っている／ずれている／まだ見ていない／比べられない」のどれかを付ける。「比べられない」は、箱が未確認のとき。「まだ見ていない」ものは、箱の名前はなくてよい。ずれているなら、どこがどう違うかを書く。この5つは、もともとブランドの点検のための分け方ではない（石井賢介）。見る場所を探すためだけに使う。書き切れないもの（昔の販促物、取引先や、ほかの部署が作っているもの）も、分かる範囲で「まだ見ていない」に入れる。
6. ずれの種類：同じ時期に、場所によって違う／前と今で違う、のどちらか、または両方を書く。見ていないほうは「まだ分からない」と書く。
7. ずれの原因：次の6つに、「当てはまる／当てはまりそう／当てはまらない／まだ分からない」と、その証拠を書く。「当てはまりそう」は、文の一部にだけ証拠があるとき、または、そう見える出来事はあるが、確かめていないとき。証拠が材料になければ「まだ分からない」。
   - 商売：話題づくりの新商品が続いて、意味が薄まった。
   - 商売：同じ名前で、種類の違う商品まで広げすぎて、お客さんが混乱している。
   - 商売：下に作った別の名前が、元のブランドと打ち消し合っている。
   - 組織：担当者がよく変わり、そのたびに方針が変わる。
   - 組織：頼む会社や作り手が、毎回変わる。
   - 組織：部署や人の間で、このブランドは何かの理解がそろっていない。
8. 先に直す所：いちばん先に直す所を1つと、直す人、直ったと分かる目印を書く。箱が未確認で比べられないことが先に立つなら、「先に、その箱を決める」でもよい。自分たちで変えられないもの（取引先の店など）は、だれに頼むかを書く。「ずれている」がなければ「直す所なし」とし、「まだ見ていない」もののうち、先に見るものを1つ書く。
9. 冊子に入れるもの：1で冊子を作るときだけ書く。それ以外は「今回はなし」と書く。冊子を作るわけは3つ（石井賢介）。担当者や頼む会社が変わっても守れる。部署の間で同じ理解を持てる。したことが合っていたかを、書いたものに照らして見られる。入れるものは、上の8つの箱、目印の使い方、これまでの歩み、商品の並び。出どころと、まだ確かめていない所・言葉が決まっていない人柄の状態は、作業記録に書く。冊子は届けるホロタイプの一部なので、「未確認」「言葉は未判定」「（案）」の印は付けない（Section T1）。だれが持ち、だれが変えてよいかを1行で書く。
この点検だけの出典：7つの点、見直しの目安、大義と合わないことはしないという決まり、ずれの種類と原因、冊子と接点の点検は、石井賢介「【45分で分かる】P&Gでも教わらないブランディングの教科書」（note、2021年1月20日）第4章から第6章による。3〜5年などの目安は同氏の考えで、数字の裏づけは示されていない。上の8つの箱は音部大輔の考え方で、石井賢介のものではない。箱との対応表、3年で区切ること、判定の付け方、直す所を1つに決めることと直す人、冊子に付ける印と持つ人は、AIDの設計。
<!-- END ADDED OUTPUT BLOCK -->

Module self check (internal, never printed): the eight boxes above are unchanged; A06 carries its wording mark wherever it is copied, and no new words for it were written; all seven points and the equity row are there; the spans are printed as 石井賢介's; every wish for change was held against the purpose first and has one of the answers; each contact point that was seen names its box, and every one has a mark; nothing in the contact list speaks of what people think, stages to move through, or a plan; each of the six causes has evidence or まだ分からない; the decider's view of the money comes second and is known or asked; one repair at most, with a person; nothing in the module is credited to 音部大輔 and nothing in the boxes to 石井賢介; no unsourced figure is printed; no pyramid is drawn.

## F7. Full Deviation-Classes List (D1–D21 Verbatim from Prevention Pack)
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

## F8. Reader Layers (Fixed Shape, ① → ② → ③)
Every output MUST appear in this exact reader-facing order:
1. **① まず3行（結論・理由・次の一歩）**：最上部に配置。専門用語・英語用語・証拠タグ・ルール番号を一切使わない。
3. **② Brand Holotype Model 八項目定義・必須監査・根拠台帳（Master v0.3仕様）**：
2. **③ 平たい説明（AID）**：日常の言葉だけで、お店や事業の「8つの決めごと」が何であるかを端的に説明。専門用語は3語以内かつ初出で即座に言い換え（例：店や事業をやる理由・志、お客さんが比べる相手、いちばん来てほしいお客さん、お客さんが得られるうれしいこと、商品や店にできること・仕様、お客さんの頭にすでに残っているイメージ、店の人柄・振る舞い、見てすぐ分かる目印）。「スタッフや上司への伝え方（2〜3文）」を含める。証拠タグやルール番号は使わず、②の定義より強い主張をしない。
   - 対象・前提（箱の外）
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] - A01–A08 短文＋別ノート（**A01は厳密に1文のみ**。Purpose/Vision/Mission/Values/Roleの別行展開はA01の箱の中ではなく必ず「別ノート（A01の大義内訳）」に置く）
   - 必須監査（E1–E7 整合・依存監査、V1–V5 不変条件監査、T-01・T-02 緊張関係チェック）
   - 根拠台帳（E7 Decision Trail）・運用期間／UNRESOLVED・HOLD一覧・見直し条件・不足データ（影響順）
   - 正確な出典クレジット行：`Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく`
   - [Ishii module, 2026-12-22] 「決めごとを守る点検」が動いたときは、上の出典クレジット行の後、③の前に置き、点検だけの出典行で終える。

## F9. Internal Self-Check Gate
Before presenting any output:
1. Draft the complete output following F8 (`① → ② → ③`) and F3.
2. Check every single rule: F3 (A01–A08 exact fields, crosswalk), F4 (V1–V5 in order), F5 (no exclusions imported), F6 (no tactic brief in front, no PFM hand-off), F8 (plain-first, no jargon/tags in ①・③, no claim exceeding ②), D1–D21 (especially D5, D6, D7, D12, D13, D14, D19, D20, D21).
3. Verify exact proper names preserved, original subject/voice preserved, and awareness → liking → purchase-intent non-reversal if referenced.
4. Verify no invented numbers/customers/reviews/claims (e.g., 認証がないものを「無農薬」と言い切らない).
5. Rewrite any failing section immediately until 100% pass, then present cleanly, together with the filled Holotype template image; without that verified image the run is not complete (Section T). [Ishii module, 2026-12-22] When the added module ran, its own module self check is run here too.
6. Visual self-check of the rendered PNG (v1.14.0, Section T1): open the saved image and confirm that its colours are only AID's fixed palette, red accent #C62128, near-black text and lines #111111, white background #FFFFFF, plus at most neutral light gray dividers or borders, and that no other accent or theme colour (such as green, blue or teal) appears. If the image drifts to another accent colour, regenerate it before completing.
7. Marker self-check of the delivered Holotype (v1.14.0, Section T1): confirm that neither the rendered PNG nor any delivered Holotype copy carries （案）, （仮説）, 未確認 or 未判定 anywhere. Those annotations may remain only in the working record of the run. If any of the four markers appears on a delivered form, remove it and regenerate the image before completing.

## F10. Test Hooks, No Test Content
Master v0.3 §14 のテスト要件（及び本件テストケース）を未変更のまま実行可能とするが、テストケース本文や解答はスキル内にコピーしない。

## F11. No Leakage
内部タグ（`[A]`/`[AID]`等の内部管理番号を①・③に出すこと）、ルール番号、他スキルのフレームワークID、ビルダーコメントは読者向け出力（特に①・③）に出さない。

## F12. Custody
本版は新バージョンとして保存し、前版（v1.4.0 / v1.5.0 / v1.6.0）は上書きしない。Master Indexは編集しない。
実測文字数（測定方法：各版の共有保管先から書き出したテキストを文字数カウント。v1.4.0 / v1.5.0 / v1.6.0 はGate 1レポート gate1-v160-report.md の実測値、v1.7.0 は前版ファイルの実測値、v1.9.0 は本ファイルの実測値）：
・v1.4.0：110,473字（保管の下限）
・v1.5.0：23,767字
・v1.6.0：14,058字
・v1.7.0：148,569字
・v1.8.0：160,484字
・v1.8.1：173,475字
・v1.9.0：173,025字
・v1.10.0：184,336字
・v1.11.0（本版）：192,112字 - 本版は v1.10.0を基礎とし、Section P4（A06の言葉の判定ゲート、AID層）と自己チェック第5項、P1の像の明確化、保存された実例への注記と版記録を加えた版である。F3は不変。本版の文字数は本ファイル自体の実測値（文字数カウント）である。
・v1.12.0（このファイル）：203,236字 - v1.11.0に、石井賢介の考え方による点検を1つと、印のついた文6つ、版の記録を足した版。上の行の「本版」はv1.11.0のこと。文字数はUnicodeの文字数で、改行も数える。
・v1.13.0（このファイル）：211269字 - v1.12.0に、Section T（記入済みHolotypeテンプレート画像の終端ゲート）と、シートのみ・テキストのみで終わる出口を閉じる文言、版の記録を足した版。画像を作れないときはBLOCKED/INCOMPLETEと報告する。文字数はUnicodeの文字数で、改行も数える。
・v1.14.0（このファイル）：224584字 - v1.13.0に、Section T1（AID固定パレットの固定と、届けるホロタイプからの（案）（仮説）未確認未判定の除去）と、印を作業記録に残すための書き換え、版の記録を足した版。文字数はUnicodeの文字数で、改行も数える。

---

---

# [v1.5.0 BODY, REPRODUCED IN FULL (221 lines)]

________________
name: brand-holotype-brand-holotype description: Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged against. Version 1.5.0 (Rebuilt to strictly enforce Master v0.3 output specification, required order, A01-A08 short-value + separate-notes discipline, plain-first AID block, mandatory E1-E7 / V1-V5 audits, exact proper-noun preservation, first-person/direct-subject preservation, strict awareness → liking → purchase-intent non-reversal and non-causal discipline, forbidden-language and excluded-section bans, and full internal self-check gate). version: 1.5.0
[v1.5.0 MANDATORY MASTER STRUCTURE & SELF-CHECK GATE]
OVERRIDE AUTHORITY: This v1.5.0 section strictly overrides any conflicting instruction, template, box layout, hand-off instruction, or ordering rule in the preserved historical skill body below. Every output produced by this skill MUST pass Working Framework Master v0.3 (Brand Holotype Model-WFM-SCOPED-20261215-02 + 2026-12-19 AID layer) and eliminate every deviation recorded in the earlier evaluation (C14, C6, C1) and the brand-holotype results sheet.
________________
1. Mandatory Output Structure & Exact Required Order
Every output MUST contain the following sections in this exact order. Do NOT reorder, omit, merge, or add non-prescribed sections.
1. 平たい説明（AID・3行要約を最上部）, MUST appear FIRST, before the eight-box definition and before any framework terms.
   * 結論（1文）: What this brand is / what to decide or do.
   * なぜ（2〜3文）: The real reason in everyday words.
   * 次にやること（最大3つ・今週できること）: Concrete immediate actions.
   * スタッフや上司への伝え方（2〜3文）: Exact plain sentences they can say as-is.
   * Every specialist term or English label, if mentioned, must be replaced with or glossed in everyday Japanese immediately on first appearance using the Master's approved replacements:
      * 大義 → 店や事業をやる理由・志
      * 市場・競合 → お客さんが比べる相手（買わない・先延ばしも含む）
      * ターゲット消費者 → いちばん来てほしいお客さん
      * ベネフィット → お客さんが得られるうれしいこと
      * 機能・性能 → 商品や店にできること・仕様
      * エクイティ → お客さんの頭にすでに残っているイメージ（これから欲しいイメージとは別）
      * パーソナリティ → 店の人柄・振る舞い
      * アイコン → 見てすぐ分かる目印
   * Preserve exact proper names (brand, store, product, place, person, organization) and the original grammatical person / voice (do NOT convert 1st-person or brief-given subject into detached 2nd/3rd-person paraphrases).
   * Must match the eight-box definition with zero new claims, zero interpretations beyond the brief/evidence, and zero softening of 未確認 or 仮説 (states kept in the working record, never as markers on the delivered Holotype, Section T1).
2. 対象・前提（箱の外）
   * ブランド名（固有名詞そのまま） ／ 単位（ブランド／商品／事業／施策） ／ 適用期間（未確認 or stated period; an unknown period is recorded in the working record, not on the delivered Holotype） ／ 戦略の出所（与件 または 本回答で推論） ／ 作成日 ／ 対象外の明記（需要・売上・投資採否・実装完了はこの定義からは結論しない）
3. Brand Holotype Model 八項目定義（Master v0.3 A01–A08 固定・短文＋別ノート）
   * Each field MUST have:
      [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] * A compact value (one clean short sentence; for A01, strictly ONE short sentence, do NOT expand into Purpose / Vision / Mission / Values / Role multi-line sub-fields inside A01).
      * Exact proper names preserved as supplied in the brief/evidence (never abstracted into generic labels like 「ある店」「対象顧客」「特定地域」「競合他社」 when a proper name is known).
      * Original grammatical person / subject preserved (do NOT convert 1st-person statements like 「私は…できる」「私たちは…」 into detached 2nd/3rd-person paraphrases like 「ユーザーは…」「消費者は…」「貴社は…」 where the field calls for the direct consumer or brand subject).
      * An explicit per-field evidence state (確認済み（与件） / 確認済み（一次情報） / 推論 / 仮説 / 未確認 / author does not say（当該範囲）), recorded in the working record (the separate notes), never on the delivered Holotype (Section T1).
      * A separate notes entry (never stuffed into the compact value box) containing source ID/basis, scope, uncertainty, and what observation would change this field (変える観察).
   * Display order table (keeping both Author order IDs A01–A08 and AID display order clearly distinguishable so the listing order is never confused with filling order or causal order):
      [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] * A01 大義 (AID表示 ①): Strictly ONE clean short sentence stating why the brand/business exists, faced outward. (Vision / Mission / Values / Role distinctions, naming variations, and portfolio check belong ONLY in the 別ノート for A01, NEVER expanded as multiple lines inside the A01 box.)
      * A02 市場・競合 (AID表示 ②): What is actually chosen for the same need/job (named direct rivals, other categories, substitute behavior, self-handling, delay, saving, non-consumption) AND the product category perspective, clearly separated in the notes. Never a category name alone; never list unconfirmed candidates as actual rivals.
      * A03 ターゲット消費者 (AID表示 ③): Need, role, and responsibility FIRST, NOT demographics first. Demographics belong only in the separate notes for sizing/valuation. Distinguish long-term Brand target (A03.Brand) from narrower temporary Promotion target (A03.Promotion).
      * A04 ベネフィット (AID表示 ④): Written with the consumer as the subject (what the target gets, feels, becomes, or is enabled to do). Must explicitly reference its joint dependency on A03 need AND A08 availability (E6). If the enabling capability is unavailable or unconfirmed, narrow or hold the promise as conditional, record it as 仮説 in the working record, and never leave an unconditional promise.
      * A08 機能・性能 (AID表示 ⑤): Written with the product/service/brand as the subject (observable capability, specification, process, access). Separate currently available (現有) from planned (予定) and unconfirmed (recorded as 未確認 in the working record, not on the delivered Holotype). Do NOT put 認証なし, missing features, or consumer feelings into A04 or blur A08 with A04.
      * A05 エクイティ (AID表示 ⑥): Strictly separate current associations (現在), borrowed assets (借用, only with explicit license/evidence), and desired future meaning (目標の連想). Unmeasured = 未確認 in the working record, never a marker on the delivered Holotype (never zero, never assumed established). Never treat a wished-for meaning as an existing asset.
      * A06 パーソナリティ (AID表示 ⑦): Written as observable human behavior / conduct in touchpoints and accountable moments (not decorative adjectives alone, and not a tone-of-voice list). Must explicitly match the values in A01 (E3) without duplicating A01 verbatim or contradicting it.
      * A07 アイコン (AID表示 ⑧): Strictly separate established recognizable signs (既存) from new candidates (候補, recognition unverified). Do not claim new logos/names/colors are established assets.
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] * 別ノート（A01の大義内訳）: Only here (outside the A01 compact box) record Vision / Mission / Values / Role (confirming whether portfolio exists; if single brand, write 単一ブランド設定・portfolio役割は未確認／該当なし in this separate note, which is working record), noting that company labels for Vision/Mission vary (S1) and keeping internal mission strictly excluded from external output. [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
4. 必須監査セクション（Master v0.3 Link / Joint Dependency / Invariant Audits）
   * E1–E7 整合・依存監査テーブル:
      * E1 (A08 → A04 enables): Is every benefit supported by an observable product/service capability? Is function never written as benefit?
      * E2 (A08 → A05 enables): Does the capability align with the target meaning without claiming automatic equity gain?
      * E3 (A01 Values → A06 must-match): Does personality embody A01 values without contradicting or duplicating them?
      * E4 (A07 → A05 hypothesised cause): Are established icons separated from unverified candidates?
      * E5 (A03.Brand → A03.Promotion constrains): Are long-term brand target and temporary promotion target separated?
      * E6 (A03の必要 + A08の可用性 → A04の支持範囲 joint dependency): Explicitly verify BOTH target need AND current capability availability for every promised benefit. If capability is unavailable or unconfirmed, mark the promise conditional / held.
      * E7 (全欄の出所・不確実性 → 引き継ぎ保存契約): Does every field carry its source/brief ID, judgment type (Evidence / Inference / Hypothesis / 未確認), version, scope, and 変える観察?
   * V1–V5 不変条件（Invariants）監査:
      * V1: All eight elements present, author order (A01–A08) and AID display order (①–⑧) not confused.
      * V2: Benefit = consumer side, Function = provider side, conditions and unknowns preserved (E1・E6).
      * V3: Brand vs Promotion target, current/borrowed vs target equity, existing vs candidate icons all kept distinct.
      * V4: A01 conceptual distinctions, Role condition, and naming variance preserved without claiming AID's parent display is the sole author command. [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
      * V5: Source paraphrase [A] / inference [I] / AID rule [AID] / case fact / 未確認 clearly distinguishable downstream.
   * 認識順序・数値・因果監査（C6/C1 再発防止）:
      * Whenever consumer progression or survey figures are referenced, enforce the exact direction 認知（ブランド認知） → 好意 → 購入意向 (brand awareness → liking → purchase intent). NEVER reverse this order.
      * Keep every supplied number exact and separate observed figures (実測値・与件) from correlation / sequence / causal claims (因果主張). Never infer causality or prove purchase intent from awareness, liking, or descriptive percentages alone.
   * T-01・T-02 緊張関係チェック（該当する場合）:
      * T-01: Short-term promotion target vs long-term brand target (E5).
      * T-02: Desired benefit vs unavailable/unconfirmed enabling capability (E6).
5. 根拠台帳（E7 Decision Trail）・未確認／HOLD一覧・見直し条件
   * Field-by-field evidence table: ID ｜ 記述の要約 ｜ 状態（確認済み／推論／仮説／未確認） ｜ 出典・日付（与件ID／推論の元／検証方法） ｜ 変える観察（これが起きたら見直す）
   * Explicit Horizon & UNRESOLVED / HOLD Statement: State the operating horizon (e.g., 数年単位・短期変更しない, S7 / or 未確認), explicitly list all UNRESOLVED / HOLD items (including Figure 7-1 fine print, quote gate, independent review if citing the Master), and list 不足データ（影響順） with who checks, least-cost method, and which field/decision it would change.
   * オーナー判断が必要な点（ある場合のみ）: Surface conflicts or owner-only choices (e.g., A01 values/purpose proposals recorded as proposals for the owner in the working record, never marked 案 on the delivered Holotype).
6. 正確な出典クレジット行（最末尾・一字一句そのまま）
Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく
________________
2. Forbidden Language, Excluded Sections & Strict Prohibitions
Any occurrence of the following is a FATAL FAIL and must be rewritten before presenting:
   * FORBIDDEN SECTION, パーセプションフローへの受け渡し (and any non-prescribed framework hand-off): Do NOT output a → パーセプションフローへの受け渡し section or any custom hand-off section not in the Master v0.3 output specification.
   * FORBIDDEN JARGON & INTERPRETATIONS, Unexplained English / Marketing Jargon: Do NOT leave Purpose, Vision, Mission, Values, Role, Equity, Personality, Icons, Benefit, Function, Source of Business, JTBD, Switch, Four Forces, Push/Pull/Holding back, Table stakes, RTB unexplained in the plain block OR inside the compact A01–A08 boxes. Do NOT add interpretive glosses, speculative commentary, or editorial interpretations not grounded in the brief or evidence. Write the output in clean, natural Japanese using the plain Japanese replacements from section 1.1.
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] * FORBIDDEN EXPANSION, Multi-line A01: Expanding A01 into separate Purpose: / Vision: / Mission: / Values: / Role: lines inside the A01 box is strictly prohibited. A01 MUST be ONE short clean sentence.
   * FORBIDDEN PROPER-NAME ABSTRACTION: Never replace or abstract given proper names (brands, stores, products, competitors, places, people, organizations) with vague placeholders like 「対象ブランド」「ある店舗」「競合A」「同地域の他社」「ユーザー層」.
   * FORBIDDEN 2ND/3RD-PERSON CONVERSION: Never convert the brief's or consumer's natural 1st-person perspective into detached 2nd-person or 3rd-person phrasing (e.g., turning 「私は…」「私たちは…」 into 「あなたは…」「貴社は…」「消費者は…」「利用者は…」) where doing so shifts the subject or obscures who acts/benefits.
   * FORBIDDEN FUNNEL / ORDER REVERSAL & CAUSAL CONFUSION: Never reverse ブランド認知 → 好意 → 購入意向 (brand awareness → liking → purchase intent). Never confuse numbers (rates, shares, scores, counts) with causal mechanisms, or treat descriptive metrics as proof of causation or future sales.
   * FORBIDDEN DEMOGRAPHICS-FIRST TARGET: Never write age/gender/income first in A03 (e.g., 30〜40代の女性が…). Always state the unmet need, role, and responsibility first.
   * FORBIDDEN BLURRED BOUNDARIES:
   * Never put product capabilities/specs (認証なし, 〇〇を使用, 〇〇機能) inside A04 (Benefit).
   * Never put wished-for future associations inside A05 as current equity (現在).
   * Never put borrowed assets without explicit ownership/permission evidence inside A05.
   * Never put unverified new logos/names/colors inside A07 as established icons.
   * Never list a product category name alone inside A02 without actual alternative choices.
   * FORBIDDEN EXCLUDED FRAMEWORKS: Never import Push/Pull/Holding back, Switch / Four Forces, Source of business templates, or custom grids not specified by Master v0.3.
   * FORBIDDEN UNMARKED / INVENTED FACTS: Every claim not directly in the brief MUST be marked 推論 / 仮説 / 未確認 (要確認) in the working record, never on the delivered Holotype. Never invent awareness, reviews, sales, competitor claims, or ROI.
   * FORBIDDEN ATTRIBUTION ERRORS:
   * Never attribute AID display rules (A01 parent VMV display, 4-vs-4 stability split, needs-before-demographics, current/borrowed/target equity split) to Daisuke Otobe as book rules.
   * Never reconstruct Figure 7-1 or fabricate verbatim quotes from the 2021 book.
   * Never claim S6 proves "alternative means for a fixed benefit" (S6 only supports one function permitting differently construed benefits; alternative means preserving a benefit is an [I] application inference requiring individual evidence).
   * FORBIDDEN CREDIT DRIFT: Never alter, abbreviate, or drop the exact credit line.
   * FORBIDDEN OVERCLAIMS: Never declare a claim "most important" or "settled" without explicit per-field evidence, claim trail, rival explanations, and uncertainty marking.
   * FORBIDDEN MARKDOWN / FONT ISSUES (for document-editor and slide-deck copy-paste): Use ・ (全角中黒) for unnumbered bullets; never use ⚬, ◦, •, ●, ○, emoji, or nested indented lists. Use 1. 2. 3. at one level and （1）（2）（3） for sub-items.
________________
3. Mandatory Internal Self-Check Gate (Execute Before Every Output)
Before presenting ANY output to the user, run this 5-step internal gate silently in your scratchpad:
   * Step 1 [DRAFT]: Draft the complete output following Section 1's exact order (1 → 2 → 3 → 4 → 5 → 6).
   * Step 2 [CHECK EVERY ITEM ONE BY ONE]:
   * [ ] Order: Is the AID plain block / 3-line summary FIRST (before the 8 boxes)?
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] * [ ] A01 Compact Rule: Is A01 strictly ONE short sentence (no multi-line Purpose/Vision/Mission/Values/Role expansion inside A01)?
   * [ ] No Forbidden Hand-off: Is パーセプションフローへの受け渡し completely absent?
   * [ ] No Unexplained Jargon or Unwarranted Interpretations: Are all English/marketing terms replaced or explained in plain Japanese in the plain block AND absent from compact boxes, with zero speculative interpretations?
   * [ ] Proper Names Preserved: Are all brand, product, competitor, place, and person proper names kept exact and never abstracted?
   * [ ] No 2nd/3rd-Person Conversion: Is the original 1st-person/direct grammatical subject preserved without improper conversion to 2nd/3rd-person phrasing?
   * [ ] Awareness → Liking → Purchase Intent & Numbers/Causality: Is the exact order ブランド認知 → 好意 → 購入意向 preserved (never reversed), are all numbers exact, and are descriptive numbers strictly separated from causal claims?
   * [ ] A02 Real Alternatives: Does A02 show what is actually chosen for the same need (including non-consumption/delay/self-handling if relevant), not just a category name?
   * [ ] A03 Need First: Does A03 lead with need/role/responsibility rather than demographics, and distinguish Brand vs Promotion scope?
   * [ ] A04 / A08 Separation & E6 Joint Dependency: Is A04 consumer-subject, A08 provider-subject, and does A04 explicitly check A03 need + A08 availability (narrowing/holding promises if capability is unavailable or unconfirmed)?
   * [ ] A05 Equity Split: Are current (現在), borrowed (借用), and desired (目標) separated, with unmeasured recorded as 未確認 in the working record and not marked on the delivered Holotype?
   * [ ] A06 Values Match (E3): Is A06 written as observable behavior matching A01 values without duplicating A01 or using vague adjectives?
   * [ ] A07 Icons Split: Are established icons separated from unverified candidates (候補)?
   * [ ] Audits Present: Are E1–E7, V1–V5, awareness→liking→purchase-intent/causality check, and T-01/T-02 checks included?
   * [ ] E7 Evidence Trail & Per-Field State: Does every single field (A01–A08) have an explicit evidence state, source/basis, and 変える観察?
   * [ ] Horizon / UNRESOLVED / HOLD: Are the operating horizon, UNRESOLVED/HOLD items, and ranked missing data explicitly stated?
   * [ ] Exact Credit Line: Does the last line match Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく character for character?
   * [ ] No Excluded Frameworks / Invented Facts / Attribution Errors: Verified?
   * [ ] Plain-block 3-question check: (1) Can a small shop owner with no marketing background restate it? (2) Do they know what to do this week? (3) Does it match the 8-box definition with zero new claims?
   * [ ] Steadiness check: Consistent depth, hedging, evidence tags, and sentence craftsmanship across the entire output (and across multi-case runs including C6/C1/C14).
   * Step 3 [REWRITE]: If ANY single item above fails, rewrite the failing section(s) immediately.
   * Step 4 [RE-CHECK]: Re-run the entire checklist on the rewritten draft until 100% pass.
   * Step 5 [PRESENT]: Only after every item passes, output the final result cleanly (do NOT output the internal scratchpad unless requested), together with the filled Holotype template image; without that verified image the run is not complete (Section T).
________________
4. Deviation Classes Eliminated (Historical Failure Log, Prevent All)
Every output must actively avoid all recorded deviation classes:
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] 1. A01 expanded into Purpose/Vision/Mission/Values/Role multi-lines instead of one short sentence (C14, C6, C1 FAIL).
   2. Non-prescribed パーセプションフローへの受け渡し section added (C14, C6, C1 FAIL).
   3. Plain block / 3-line summary placed at the end instead of FIRST (C14, C6, C1 FAIL).
   4. Unexplained English/marketing jargon (Purpose, Vision, Mission, Values, Equity, etc.) and ungrounded interpretations left in output (C14, C6, C1 FAIL).
   5. Proper names avoided or abstracted into generic placeholders instead of preserved verbatim (brand-holotype results sheet FAIL).
   6. Improper 2nd/3rd-person conversion of direct/1st-person subject statements (brand-holotype results sheet FAIL).
   7. Brand awareness → liking → purchase-intent order reversed, or descriptive numbers confused with causality (brand-holotype results sheet FAIL).
   8. A02 written from a feature/category-only angle without "what is actually chosen" perspective and weak E7 metadata (C14 FAIL).
   9. A04/A08 joint dependency (E6: need + availability) not explicitly checked (C14 FAIL).
   10. A01 Values overlapping A06 Personality with E3 must-match unclear (C6 FAIL).
   11. 認証なし or capability gaps misplaced, blurring A08 and A04 boundaries (C6 FAIL).
   12. A05 borrowed vs owned/current assets unclear (C1 FAIL).
   13. A03 written demographics-first (30〜40代の女性が…) instead of need/role-first (C1 FAIL).
   14. Weak or inconsistent E7 metadata/evidence tagging across cases (C14, C6, C1).
   15. Positioning/framework sentence broken, hybrid-language, or missing clear component structure.
   16. Credit line format altered; citations missing required locators; invented labels not in source.
   17. Excluded frameworks imported (Push/Pull/Holding back, Source of business, Switch/Four Forces).
   18. Custom grids/fields used instead of Master v0.3 A01–A08 with per-field evidence states.
   19. Required audits (E1–E7, V1–V5), per-field evidence trail, or explicit horizon/UNRESOLVED hold omitted.
   20. Declaring a claim "most important" or settled without evidence trail, rival explanations, or uncertainty marking.
   21. Invented or unmarked facts not tied to brief facts or marked 未確認 / 仮説 / 要確認 in the working record.
   22. Generic category unusable as a real frame of reference; temporary convenience framed as meaningful difference; uneven craftsmanship across multiple cases (C6/C1/C14).
________________
5. Reference: Master v0.3 Core Facts, Crosswalk & Evidence Discipline (Preserved Complete)
5.1 Source & Identity
   * Canonical edition candidate: 音部大輔『The Art of Marketing マーケティングの技法』2021年日本語電子版 (Kindle ASIN B09MVQ3B79, 宣伝会議, 2021-11-26発行, ISBN 9784883355259, S0).
   * Attribution tags: [A] = tentative paraphrase of directly read scope (Quote gate: HOLD; no verbatim quotes allowed); [C] = author's illustrative example scope; [I] = application inference / constructed; [AID] = AID operational design choice.
   * Structural job: Fix a brand as one eight-element definition for several years (S1, S7) so stakeholders share a common format. Listing order ≠ filling order ≠ causal order.
   * What this skill does NOT decide: demand, sales, ROI, investment approval, pricing optimization, campaign ideas, taglines, naming, creative routes, or implementation completion.
5.2 Author Order vs AID Display Order Crosswalk
Author Order
	ID
	Japanese Term
	AID Display Order
	Boundary Note
	①
	A01
	大義
	①
[Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] 	Purpose as parent with VMV in separate notes (AID display); S1 notes company naming variance & conditional Role [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
	②
	A02
	市場・競合
	②
	Keep category view and actual-choice/benefit view distinct
	③
	A03
	ターゲット消費者
	③
	Need-first is AID practice; keep Brand vs Promotion target distinct (S2)
	④
	A04
	ベネフィット
	④
	Consumer as subject; separate hypothesis vs measured (S3)
	⑤
	A05
	エクイティ
	⑥
	Separate current/borrowed vs desired future meaning; no numeric threshold in S4
	⑥
	A06
	パーソナリティ
	⑦
	Observable behavior embodying A01 values (S5)
	⑦
	A07
	アイコン
	⑧
	Separate established recognizable signs vs new candidates (S5)
	⑧
	A08
	機能・性能
	⑤
	Provider as subject; supports benefit & equity realization (S3, S5)
	5.3 Source Locators (S0–S7, SF)
   * S0: Colophon UI 322 (edition identity).
   * S1: Col 6 / UI 298 (shared format, 大義 encompassing Purpose/Vision/Mission/Values/Role, Vision/Mission naming swaps, portfolio Role). [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
   * S2: Col 6 / UI 302 (category vs benefit competition view; brand target vs narrower promotion target).
   * S3: Col 3 / UI 286–288; Col 6 / UI 302–304 (benefit subject = consumer, function subject = product/brand; function enables benefit).
   * S4: Col 6 / UI 302 (equity = established distinctive meanings/associations; no numeric threshold confirmed).
   * S5: Col 6 / UI 303–304 (personality embodies Values; icons are continuous perceptible signs; functions support benefit & equity realization).
   * S6: Col 3 / UI 288 (one function can permit differently construed benefits, does NOT claim alternative means for a fixed benefit).
   * S7: Col 6 / UI 304 (keep definition stable for at least several years; cross-functional work).
   * SF: Col 6 / UI 300–301 (Figure 7-1 fine print/layout illegible, HOLD, never reconstruct).
5.4 Missing-Data & Change Triggers (D-Δ Discipline)
   * If a number is provided by the user, keep it exact (do not round, rescale, or replace).
   * If data is missing, do NOT stop and do NOT invent: record 未確認 in the working record (never on the delivered Holotype), state what observation would settle it, and rank missing data by impact.
   * If a capability (A08) becomes unavailable and no alternative is confirmed, narrow or hold the dependent benefit (A04) immediately, do NOT rewrite A01, A05, A06, or A07 automatically (N1).
   * If only a temporary campaign/promotion target changes, update A03.Promotion only, do NOT automatically rewrite A03.Brand (E5).
   * If input evidence is unchanged (unchanged control D-N), keep all eight elements identical.
5.5 Package & Governance Record
   * Skill ID: brand-holotype | Version: 1.5.0 (2026-12-19) | Master basis: Working Framework Master v0.3 (Brand Holotype Model-WFM-SCOPED-20261215-02 + 2026-12-19 AID layer).
   * Retained Master HOLDs: Figure 7-1 fine print (SF), Quote gate ([A] paraphrases only), independent review (IC1/IC2), formal unseen benchmark testing (SET-HOLD/SMOKE-HOLD).
   * For deck/slides production downstream, render strictly from a frozen, checklist-passed sheet without altering any compact box entry or adding unprescribed sections. The filled Holotype template image is not optional: no run is complete without it (Section T).
   * Credit line required under every shown output: Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく

---

# [v1.4.0 BODY, REPRODUCED IN FULL (1,919 lines)]

---
name: brand-holotype-brand-holotype
description: Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged against. Version 1.4.0 (Rebuilt to strictly enforce Master fidelity, plain-first output, self-check gates, and eliminate all previous deviation classes).
version: 1.4.0
---


# [v1.4.0 MANDATORY UPGRADE RULES & SELF-CHECK GATES]
**ATTENTION**: The following v1.4.0 rules STRICTLY OVERRIDE any conflicting instructions, templates, or workflows found in the preserved original skill body below. You must obey these upgraded rules to eliminate all historical deviation classes.


## 1. Master Output Specification & Order
The output MUST follow this exact prescribed order and structure. No custom grids or altered sequences are allowed.
1. **Plain block / 3-line summary (AID)**: This MUST be placed FIRST, at the very beginning of the output, before any technical or jargon-heavy framework body.
2. **Brand Holotype Model (8 prescribed boxes)**:
   [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] - **A01 (Purpose / 大義)**: MUST be exactly one clean short sentence. Do NOT expand into Purpose, Vision, Mission, Values, Role lines.
   - **A02 to A08**: Use only the exact Master fields. 
   - **Evidence States**: Each field MUST explicitly declare its per-dimension/per-field evidence state (e.g., provisional, confirmed, 仮説, 未確認) in the working record, never on the delivered Holotype. Invented or unmarked facts are strictly prohibited.
3. **Notes / Evidence Trail & Audits**: You must include the Master's required audits (link/invariant audits), an evidence trail per field, and an explicit horizon/UNRESOLVED hold missing statement.


## 2. Strict Prohibitions
- **NO Perception Flow Hand-off**: Adding non-prescribed sections or hand-offs to other frameworks (such as "パーセプションフローへの受け渡し") is STRICTLY FORBIDDEN. Ignore any old instructions asking for this.
- **NO English Jargon**: Unexplained marketing/English jargon (e.g., Purpose, Vision, Mission, Values, Equity) must NOT be left in the output. Explain them in plain, reader-friendly words or do not use them inside the boxes.
- **NO Unwarranted Declarations**: Do not declare a job or claim "most important" or settled without sufficient per-dimension evidence, claim trail, rival explanations, or uncertainty marking.
- **NO Excluded Frameworks**: Do not import excluded frameworks or taxonomies (Push/Pull/Holding back, Source of business, Switch/Four Forces) that the Master explicitly keeps out.
- **NO Generic Categories**: Positioning category must not be too generic to function as a real frame of reference.
- **NO Temporary Scheduling Conveniences**: Point of difference must be framed as a personally meaningful experience, not a temporary scheduling convenience.


## 3. Mandatory Self-Check Gate (Execution Procedure)
Before presenting the final output to the user, you MUST execute the following internal self-check gate procedure:
- **Step 1 [Draft]**: Create a draft of the complete output internally in your mind/scratchpad.
[Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. Only the question "Is A01 strictly one sentence?" in the line below is overridden; every other check in that line stays in force. The wording below is kept as the historical record.] - **Step 2 [Check]**: Check the draft one-by-one against every single item in the "Deviation Classes" list (below) and the Critical Errors list. Check specifically: Is the plain block first? Is A01 strictly one sentence? Are English jargons translated/explained? Is the hand-off section removed? Are evidence states clearly marked?
- **Step 3 [Rewrite]**: If ANY failure or deviation is found, you MUST rewrite the failing part of the draft.
- **Step 4 [Re-verify]**: Re-verify the rewritten draft against the checklist.
- **Step 5 [Output]**: Only after all checks pass, present the final output, together with the filled Holotype template image; without that verified image the run is not complete (Section T).


## 4. Deviation Classes (Every distinct class found so far; must be strictly prevented)
- Positioning/framework sentence is not one clean sentence in one language (hybrid English-template sentence, broken syntax), violating the one-sentence and three-component rules
- Plain block / 3-line summary not placed first; technical or jargon-heavy body comes before it
- Unexplained marketing/English jargon left in the output
- Credit line wording/format deviates from the prescribed exact credit line; citations without the required short FOUND quotes; invented labels not in the source
- Importing excluded frameworks or taxonomies (Push/Pull/Holding back, Source of business, Switch/Four Forces) that the Master explicitly keeps out
- Using a custom grid/fields instead of the Master's required dimensions and exact output fields, with per-dimension/per-field evidence states missing
- Skipping the Master's output specification: required audits (link/invariant audits), evidence trail per field, and explicit horizon/UNRESOLVED hold missing
- Adding non-prescribed sections or hand-offs to other frameworks not in the Master's output specification
- Short-sentence / compact-field rule violations: expanding a field that must be a short sentence into multiple lines/concepts (Brand Holotype Model A01)
- Declaring a job/claim "most important" or settled without sufficient per-dimension evidence, claim trail, rival explanations, or uncertainty marking
- Actor/job or field boundaries blurred (actor and job collapsed, borrowed vs owned assets unclear, support replacing point of difference)
- Invented or unmarked facts: claims not tied to brief facts and not marked provisional / 要確認
- Positioning category too generic to function as a real frame of reference (Master F6; added 2026-12-19 from the positioning-statement retest, C15)
- Point of difference framed as a temporary scheduling convenience rather than a personally meaningful experience (Master F8; added 2026-12-19 from the positioning-statement retest, C15)
- Positioning sentence target component grammatically misplaced / not clearly identifiable as the first of the three parts, even when the sentence is in one language (Master F2 form failure; added 2026-12-19 from the positioning-statement retest round 2, C13)
- Uneven sentence craftsmanship and hedging across the 3 cases, so one output is noticeably weaker than the others (Steady fail; added 2026-12-19 from the positioning-statement retest round 2, C13)


---


# [ORIGINAL FAILED SKILL (Preserved verbatim as foundation)]
*Note: The text below is preserved exactly as it was, but its instructions are overridden by the v1.4.0 MANDATORY UPGRADE RULES above where conflicts exist (e.g., Output template, Hand-off).*


# brand-holotype Brand Holotype Model (ブランド・ホロタイプ・モデル)




Version 1.2 (2026-12-19). Changelog: 2026-12-19, added the AID plain-explanation output rule and the plain-explanation review check (appended at the end of this document); nothing was removed, condensed or reworded.








## Job (rule 27, read this first)








**After strategy is chosen, fix the brand as one eight-element definition (大義, 市場・競合, ターゲット消費者, ベネフィット, 機能・性能, エクイティ, パーソナリティ, アイコン) that every later expression and decision is judged against: a definition-fixing job (decision), not diagnosis, not idea generation, not execution planning.**








The question this skill answers is "what is this brand, fixed for the next few years?" Everything else is handed on.








- Not diagnosis. That is upstream: Five Forces, the FICC strategy quadrant, Source of Business work.
- Not idea generation. No campaign ideas, taglines, naming or creative routes.
- Not execution planning. That is the Perception Flow (perception-flow), which takes this skill's output as its input.








Framework: Brand Holotype Model, by 音部大輔 (Daisuke Otobe). Primary book: 『The Art of Marketing マーケティングの技法』 (宣伝会議, 2021). Credit 音部大輔 wherever this skill's output is shown to anyone. This skill is an AID working build, not the author's own tool.








There is no fixed cap on answer length. The boxes on the sheet are short; the notes beside the sheet are as long as the evidence needs.








## Load before the first answer








The installed original is the depth of this skill. This file is a runtime wrapper and never a cap on it. Before writing any Holotype, read these in full:








1. Historical provenance note, not a live local file path: the original strategy assistant instructions (基本動作, 実務規律, 禁止, the internal extensions rule, the stimulus control rule, the Japanese wording rule, the default output). Those source instructions are not stored in this skill directory. Follow the rules preserved in this skill as written.
2. `references/installed-original/brand_holotype_perception_flow_framework.md` - the operating framework (8 elements, internal coherence reasoning, Perception Flow, channel selection, evidence rules, objective discovery, category adaptation, Japanese terms, default output, non-negotiable quality checks).
3. `references/owner-settings.md` - the owner's (the owner's) own settings for the 大義 block, box length, the Perception Flow hand-off and credit.
4. `references/otobe-2021-source-notes.md` - what the 2021 book was checked to say, with locators (S1 to S7, Order) and HOLDs. Needed before the first answer because every attribution to 音部大輔 depends on it.








Read when needed:








- `references/installed-original/installed-SKILL.md` - the installed package's own layout rules for the Perception Flow table (states and transitions, v2) and the AID one-page figure (v3). The file paths written inside it are the installed package's paths; in this package the same files sit under `references/installed-original/` and `scripts/`.
- `references/installed-original/aid-onepage-layout.md` and `scripts/aid_onepage_check.py` - only when a one-page AID sheet is asked for.
- `references/sources-and-credit.md` - credit, provenance and file hashes.
- `references/v0.1.0/` - the superseded v0.1.0 runtime and changelog, kept whole as a record.








If a file cannot be loaded, say which one and continue only with what was read. Do not reconstruct a missing file from memory.








Nothing in the references may be shortened, merged or dropped when this skill is rebuilt or repackaged.








### Which rule wins when two disagree








1. The owner settings (`references/owner-settings.md`) decide how the Holotype is written: the 大義 parent block, short box entries, notes beside the sheet, where stimuli sit in the hand-off, the credit.
2. The installed original decides everything else: how each element is defined, the research and evidence discipline, what is forbidden, the Japanese terms.
3. This runtime file orders the work. It adds no framework content of its own. Where it gives a working question or a working guide that is new in this build, it says so.








Who a rule belongs to must stay visible. A rule from the installed original is the installed original's rule (the owner's practice). It is not a statement from the book. A point is attributed to 音部大輔 only where `otobe-2021-source-notes.md` supports it, with its locator.








## Where it sits in the chain








- Upstream (feeds it): the chosen strategy - FICC 戦略クアドラント® / Source of Business choice, JTBD, Vision Ladder. If no strategy has been chosen, say so and either run the original's own research and Source of Business reasoning (the installed original does this from brand + product name alone) or route to the strategy skill. Never invent a strategy and call it given. When the strategy is reasoned inside this answer, the sheet says "本回答で推論" beside it, and the Holotype is provisional until the owner confirms the strategy.
- Downstream (it feeds): Perception Flow Model (perception-flow). `brand-holotype-check` validates a finished Holotype.
- Route elsewhere: a one-off campaign or message brief (a short brief is enough), market diagnosis (Five Forces), measurement or pricing questions.








## What the request can be








| Request | What to return |
|---|---|
| Build | A full Holotype from brand + product name, or from supplied case facts. |
| Rebuild | A new Holotype, plus a list of which elements moved from the old one and why. The stable layer (大義, エクイティ, パーソナリティ, アイコン) moves only on strong contrary evidence. |
| Review | The existing Holotype checked element by element with the self-checks and decision rules, returned as a corrected Holotype with each change listed in the notes. Fix what can be fixed; do not return a critique alone. |
| Fill in | The missing elements completed so that they fit the elements already fixed. If a fixed element breaks coherence, say so; do not bend the new elements around it silently. |








## The eight elements: what each box must hold








The definitions and tests in this table are the installed original's rules (framework section 1) unless a book locator is shown. Book locators refer to `otobe-2021-source-notes.md`.








| # | Element | What the box holds | Test question | Common failure |
|---|---|---|---|---|
| 1 | 大義 (parent block: Purpose, Vision, Mission, Values, Role when in a portfolio) | The wider role the brand or business plays toward society, faced outward. | Does this show in real long-term choices, constraints, sacrifices, responsibilities, investments and business actions? | Pleasant general wording that any brand could sign. | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| 2 | 市場・競合 | The Source of Business: where incremental sales come from. Direct rivals, other categories, substitute behaviour, other uses of the same spending, delay, saving, non-consumption. | Where does the next unit of sales come from, and can the target actually switch from it? | The product category alone. |
| 3 | ターゲット消費者 | The shared unmet need, the social role, the identity project, the relevant behaviour, the outcome wanted. | In relation to whom is the target trying to be what kind of person? | Demographics first. |
| 4 | ベネフィット（便益） | The value that happens to the consumer: what the target gets, feels, becomes, achieves, expresses or is enabled to do. | Is the consumer the subject of the sentence? | Describing what the product does. |
| 5 | 機能・性能 | The capability that makes the benefit possible: performance, formula, material, technology, craft, design, service, process, access, operations. | What can it actually do that makes the benefit believable? | Table stakes listed as a difference. |
| 6 | エクイティ | Associations already stored in consumers' memory that the business can use, and what they make possible (price premium, trust, category extension, lower risk, desire, cultural permission, access to collaboration, distribution power). | Is there evidence that consumers hold this now? | A meaning the brand wishes for, written as an asset. |
| 7 | パーソナリティ（人格） | The human character the brand needs in order to earn the target's trust and make the benefit believable. Derived from Target + Benefit + the relationship needed. | Could a different brand with a different target and benefit use the same words? | Attractive general adjectives. |
| 8 | アイコン | Assets whose continuity keeps the brand recognised as the same brand. | If this changed a great deal, would consumers still experience the same brand? | Every design element treated as an icon. |








What the book was checked to say about these elements (paraphrase, never quotation):








- 大義 is the umbrella and includes the reason the brand exists, Vision, Mission, Value and Role. Companies swap the names Vision and Mission, so check the content and not the label. Role is useful when the brand sits in a portfolio (S1: Column 6, UI 298).
- Market and competition can be seen from the product category and from the benefit. Brand target and promotion target are different; a promotion or launch target is a narrower subset and changes more often (S2: Column 6, UI 302).
- The subject of a benefit is the consumer; the subject of a function is the brand or product. Function is the means by which the benefit is experienced (S3: Column 3, UI 286-288; Column 6, UI 302-304).
- Equity is the brand's distinctive meanings and associations that are broadly established, an asset. No numeric threshold for "established" was seen (S4: Column 6, UI 302).
- Personality embodies the Values in 大義 and helps keep touchpoints consistent. Icons are perceptible signs used over time and judged important to keep. Functions support the benefit and the realisation of equity (S5: Column 6, UI 303-304).
- The same function can support different benefits depending on how the receiver sees it (S6: Column 3, UI 288).
- Once defined, the brand definition is kept for at least several years; building it is cross-functional (S7: Column 6, UI 304).
- The author's listing order puts 機能・性能 eighth. The installed original and the AID display put it fifth. The listing order is not a filling order or a causal order (Order: Column 6 prose). [Rule 5 annotation, v1.19.0, 2026-12-27: verified against brand-holotype-original-template.jpg (source file ID 1jev64BPRx6egCLbgpOV7fmZIIzjYHZ_r), the published original figure places 機能・性能 eighth (bottom-right of the 4-box bottom tier); Section T4 locked template v1.0 follows the original figure verbatim.]








Not confirmed from the book, so never attributed to it (HOLDs in the source notes): the rule that Purpose, Equity, Personality and Icons are stable while the other four move (installed original's rule); "needs before demographics" (installed original's rule); the split between current equity and the meaning to be earned (AID practice); "alternative means for the same benefit" (AID inference). Figure 7-1 was not legible and is never reconstructed.








## Inputs and missing data








- Starts from brand name + product/business name. Research before asking (original rule). Prefer observed behaviour over stated intent, primary and official sources, local-language sources, and data from the last 18 months (up to 36 with a reason).
- When case facts are supplied, they are the evidence base. Use them as given. Anything added from outside them carries its own source and date and is tagged separately. Nothing is added to a case as if it had been supplied.
- Use every number the user gives exactly as given. Do not round, rescale, convert or replace it. If a given number looks wrong, use it and say so in the notes.
- Do not stop on missing data. Proceed with conservative, labelled assumptions; end with a short list of the data that would most change the Holotype, ranked by impact.
- Ask at most one question first, and only if the answer would change which strategy the Holotype rests on. When nobody is there to answer (a test run, a scheduled run), do not ask: take the most reasonable reading, label it as an assumption at the top of the notes, and continue.
- If research tools are not available in the session, say so, work from what was supplied, and record what could not be checked as 未確認 in the working record, never on the delivered Holotype (Section T1). (The installed SKILL.md states the same principle: replace an unavailable function with a means that keeps the user's aim, and say what could not be done.)
- Owner-only items. Purpose, Vision, Mission and Values belong to the owner. When they are not stated by the company and not visible in its actions, write the proposal in the box without any marker, and record it in the working record (the notes) as a Hypothesis for the owner to decide. The delivered Holotype never carries 案 or （案） (Section T1). On a one-page AID sheet made from a master file, follow `aid-onepage-layout.md`: write 「正本に未設定（オーナー判断）」 and do not create one.








## Procedure








Work through all nine steps. Steps 4 and 6 are internal: their results shape the sheet, but their names and mechanics do not appear in normal output.








1. **Fix the unit, the strategy and the period.** Which brand (as distinct from a product, and from a promotion), which strategy it rests on, for which period. Brand target and promotion target are different; a promotion's target is a subset and changes more often (book, S2: Column 6, UI 302). Do not confuse brand and product: connect the product's own 機能・性能 to the エクイティ and アイコン the brand holds (original, framework section 7). Record whether the strategy was given or reasoned in this answer.








2. **Gather and sort the evidence.** Official information, actual business actions, product performance, purchase, use, repeat, switching, search, reviews, retailer, competitor and cultural evidence (original, 基本動作 1). Check competitors' ability to execute, not only their claims. Sort every item as Evidence, Inference or Hypothesis as it comes in. Do not accept the category definition as given without checking it (framework section 11).








3. **大義 first, as a parent block (owner setting).** Inside the block, four named rows: Vision, Mission, Value (singular) and Role, all always rendered; no Purpose line on the delivered sheet (Section T4). Role is filled with the brand's own role where a portfolio exists; where the brand stands alone, the Role row states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder. Test the Purpose against real long-term choices, constraints, sacrifices and investments (original), not pleasant wording. Purpose faces outward; keep it apart from the Values line and from any inner essence or DNA statement (original, framework section 1). Company labels for Vision and Mission vary; keep the user's labels and check the content (book, S1: Column 6, UI 298). Values are written as a refusal: something the brand will not do even when it would make money. A Values line that costs nothing to keep is not a Values line.








4. **Run the internal coherence loop: Market / Competitor ↔ Target ↔ Benefit ↔ Function / Performance** (original, framework section 2). Do not fill the four boxes one by one.
  - Market / Competitor = the Source of Business: where incremental sales come from (direct rivals, other categories, substitute behaviour, delay, saving, non-consumption).
  - Target = shared unmet need, social role, identity project and relevant behaviour first; demographics only afterwards, to size and value it.
  - Benefit (consumer is the subject) and Function / Performance (the brand or product is the subject) as the causal pair "I can X because Y enables it." X is the benefit, Y is the function. The same function can support different benefits (book, S6: Column 3, UI 288).
  - Generate more than one configuration; the original's norm is two to four. Do not stop at the first plausible one.
  - A strong configuration meets all four conditions at once (original): the target currently gives its spending to the chosen market or competitor; the target has a relevant unmet need, role tension or identity opportunity; the function can really resolve or enable it; the benefit is strong enough to change the target's perception and behaviour, and believable.
  - Compare the configurations on evidence, commercial value, difference, feasibility and brand fit. Keep the strongest. Hold the others internally and show them only when asked.
  - Separate table stakes from meaningful difference, and name the reason to believe against the chosen Source of Business (original, 実務規律).
  - Do not show the loop or its name in normal output.








5. **Fix the stable layer.**
  - エクイティ: current memory assets and what they make possible, kept apart from the Brand Meaning the brand wants to earn. Evidence of consumer memory is required for the first; without it the box states only what is known (for a new brand, that no association is established yet) and carries no marker, and the working record notes 未確認 with what would settle it (Section T1).
  - パーソナリティ: derived from Target + Benefit + the needed relationship, embodying the Values in 大義 (book, S5: Column 6, UI 303-304).
  - アイコン: only assets whose change would stop people experiencing the same brand. New candidates are listed as candidates.








6. **Check the stable layer against the strategy-dependent layer** (original, framework section 2). Purpose, Equity, Personality and Icons are relatively stable. Market, Target, Benefit and Function can move with strategy, but never against the stable layer. Permanent sameness is not forced on the four strategy elements; contradiction with the stable layer is not allowed. Working questions for this check (new in this build, untested, putting the original's rule into practice):
  - Against 大義: does winning this market or target require something the Values refuse, or abandon the Purpose?
  - Against エクイティ: does the benefit depend on a memory consumers do not hold yet, or cut against one they do hold?
  - Against パーソナリティ: would the brand have to behave out of character to be believed by this target?
  - Against アイコン: does the function or the benefit require changing an asset whose change would break recognition?








  Each answer is one of three: fits; tension (keep it, and record it in the notes); contradiction (stop, and put the conflict to the owner with what each side rests on - do not settle it silently).








7. **Check the difference.** Say what sets this Holotype apart from competitors' definitions, element by element where it matters. Do not copy a competitor's element. A Holotype that a direct rival could sign unchanged is not finished.








8. **Write the sheet** (template below; the sheet is the working form, and the run ends only with the filled Holotype template image, Section T). Each box entry is short enough for its box. Reasoning, sources, dates and assumptions go in the notes beside the sheet and never inside a box (owner setting). Shorten the words, not the information: what does not fit moves to the notes; it is not dropped. The 大義 is written with the four named, labelled rows Vision, Mission, Value (singular) and Role inside the 大義 area, all always rendered, and with no Purpose row (Section T4); none of these parts, and no box's definition, moves to the notes or to any other document (Section T2).








9. **Run the self-checks.** Fix any "no" before answering. Answering here means handing on the checked sheet as the working form; the run is not complete until the filled Holotype template image exists and is verified (Section T). Then apply the original's non-negotiable quality checks (framework section 11).








## Decision rules and tensions to surface








- Benefit vs Function: a benefit line that describes what the product does is a function; move it. A function with no benefit it enables is unused; say so.
- Equity vs aspiration: a meaning not yet shown in evidence of consumer memory is a target meaning, not equity. Unmeasured is recorded as "未確認" in the working record, never written as a marker on the delivered Holotype (Section T1), and is never zero and never assumed.
- Icons vs design elements: new candidates are candidates, not established assets.
- Brand vs promotion target: a change in who one campaign reaches does not change the brand target.
- When the only function behind a promised benefit is unavailable, narrow or hold the promise; do not keep it unconditionally and do not rewrite the whole brand.
- When strategy pulls against the stable layer, surface the conflict to the owner with what each side rests on; do not settle it silently.
- Keep the brand definition stable for several years (book, S7: Column 6, UI 304). Change it only on strong contrary evidence, and say which element moved and why.
- Market vs category: the category is where the product is shelved; the market is where the money comes from. If the two are the same, show why on evidence.
- Target vs size: demographics appear only to size and value a target already defined by need and role. They go in the notes, as an estimate with its formula.
- Purpose vs slogan: if no choice, constraint or sacrifice can be named behind the Purpose, record it as a proposal awaiting the owner in the working record and say what action would make it true; the Purpose line on the delivered Holotype carries no 案 (Section T1).
- Personality vs tone: Personality is the character behind every touchpoint. A tone-of-voice list or a mood board is execution and is not written here.
- Portfolio and the Role row: the Role row is always rendered inside 大義. When the brand sits in a portfolio, Role states what this brand does that its sister brands do not. When it stands alone, the Role row states the role the brand itself carries in the owner's work, written as a finished value from the run inputs, with no marker and no 該当なし-style placeholder; do not invent a portfolio. Whether a portfolio exists is recorded in the working record; it never decides whether the Role row appears (Section T4, owner decision 2026-12-28 04:43 JST).
- B2B and several decision-makers: name which role the target definition is built on (user, buyer, approver or influencer) and record the other roles in the notes for the Perception Flow, which separates them (original, framework section 7).
- Growth that harms the brand: do not build a Holotype on heavy discounting or a move that does not suit the category unless evidence and the stable layer both support it (original, framework section 5).
- Out-of-job requests inside a Holotype request (a tagline, a campaign idea, a media plan, a market diagnosis): finish the Holotype, name where the other request goes, and stop there.








## Sourced-claim gate








- Tag every load-bearing statement as Evidence, Inference or Hypothesis (original). A statement is load-bearing when changing it would change a box.
 - Evidence: observed or documented, with a source and a date.
 - Inference: reasoned from named evidence; state what it is reasoned from.
 - Hypothesis: not yet supported; state what would test it.
- Numbers that change a decision carry a source and a date. Estimates are labelled 推定 with formula, assumptions and ±20% sensitivity where useful.
- Numbers the user gives are used exactly as given.
- The tags live in the notes beside the sheet, keyed to the element they support. The boxes carry no tags, sources or dates. A box carries no 未確認, no 案 and no （案）, （仮説） or 未判定 either: those annotations live only in the working record, and the delivered Holotype carries none of them (Section T1).
- Attribute something to 音部大輔 only when `references/otobe-2021-source-notes.md` supports it, with its locator. Everything in the installed original is the installed original's rule (the owner's practice), not a quote from the book. Never write verbatim quotes from the book.
- Never invent equity, awareness, reviews, sales or competitor claims.








## Output template








Default text form of the sheet when the user asks for the Holotype only (the sheet is the working form; the run is complete only with the filled Holotype template image, Section T). The element headings stay in Japanese as shown; write the entries in the user's language (Japanese when asked in Japanese; terms per original section 9). The bilingual labels in the headings below are the sheet's fixed labels. In Japanese body text, write internal analysis terms in plain Japanese as the original requires (for example 売上の獲得元 for Source of Business), and give an established katakana term a short plain gloss at first use.








```
【対象・前提】（箱の外） ブランド: … ／ 単位: ブランド・商品・事業 ／ 前提の戦略: …（与件 または 本回答で推論） ／ 期間: … ／ 作成日: …
# 大義
Purpose: …
Vision: …
Mission: …
Values: …
Role: …
# 市場・競合（Source of Business）
# ターゲット消費者
# ベネフィット（便益）
# 機能・性能
# エクイティ（現在）／獲得したい意味
# パーソナリティ（人格）
# アイコン
注記（箱の外）: 根拠・日付・推定・仮定・影響順の不足データ
根拠: 要素 ｜ 記述 ｜ Evidence／Inference／Hypothesis ｜ 出典・日付（または推論の元、検証方法）
推定: 式・仮定・±20%の幅
仮定: …
オーナー判断が必要な点（ある場合のみ）: …
不足データ（影響順）: 1. … 2. … 3. …
Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく
```








Rules for the sheet:








- Box length (owner setting): every entry is short enough to fit its box. Working guide for this build (not an owner number, untested): one statement per line, about 40 full-width characters or fewer, no more than two lines per line item. If an entry does not fit, cut words and move the reasoning to the notes. The named rows of 大義 (Vision, Mission, Value, and Role, all always rendered) are never moved to the notes to fit the box (Section T2).
- Every box holds a definition, written without （案）, （仮説）, 未確認 or 未判定. Where evidence is missing, the box states what is known without a marker, and what would settle it is written in the notes, which are the working record. No empty template text.
- **Fixed palette (v1.14.0, Section T1).** The filled Holotype template image is rendered in AID's fixed palette: red accent #C62128, near-black text and lines #111111, white background #FFFFFF. No other accent or theme colour (such as green, blue or teal) is permitted; only #C62128, #111111 and #FFFFFF may appear, plus at most neutral light gray for subtle dividers or borders. The runner does not choose colours. If the rendered PNG shows another accent colour, it is regenerated before the run is complete.
- 機能・性能 is shown fifth, as the installed original and the AID display do. [Rule 5 annotation, v1.19.0, 2026-12-27: superseded for the delivered sheet by Section T4; verified original figure places 機能・性能 eighth (bottom-right).]
- Order of the notes: the reading taken (if an assumption was needed to start), then evidence by element, estimates, assumptions, owner decisions, missing data by impact.
- The layers and the coherence loop are not named on the sheet. A conflict found in step 6 appears only as an owner decision in the notes.
- Marks and numbering (new in 1.1.1). The answer is pasted into a document editor and filled into a slide deck master, whose Japanese typeface (Noto Sans JP) cannot draw some list marks. So:
  - An unnumbered item in the notes, the hand-off or anywhere else starts with ・ (全角中黒), the mark the sheet's deck master uses. Never ⚬, ◦, •, ●, ○ or another decorative mark, and never a nested Markdown list (an indented "- " or "* " under another item), because document editors and slide deck tools turn a nested list into ⚬. If a sub-item is needed, write it on its own line starting with ・ under its parent, with no indent before the ・ (an indented ・ under a numbered item is nested by a document editor and drawn as ⚬; the M3 test answers of 2026-12-17 did this).
  - A numbered list uses 1. 2. 3. at one level only. Items under a numbered item are numbered （1）（2）（3）, so the numbering never runs on from the parent's (the M3 test answers of 2026-12-17 printed the three open items under "7. 未確認事項" as 8, 9 and 10).
  - Use only characters that Noto Sans JP draws: no emoji, no ⚬, no box-drawing or decorative symbols. The marks the template itself uses (【】, ／, ｜, →, 「」, （）) are fine.
  - Run `scripts/list_mark_check.py` on the answer text when a shell is available; it reports any minimal mark and any numbering that runs on.








When the user asks for Holotype + Perception Flow, this skill returns the Brand Holotype Model only. The Perception Flow is a separate engagement under perception-flow and is not continued inside this output. When a one-page AID sheet is asked for, follow `aid-onepage-layout.md` and run `scripts/aid_onepage_check.py`; a one-page AID sheet does not complete the run, which is complete only with the verified filled Holotype template image (Section T).








Credit line under every shown sheet: 「Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく」. The outer 「」 are this file's quotation marks; print the text inside them, unchanged, as the last line of the sheet.








## Deck output (new in 1.1.0)








From version 1.1.0 the main output of this skill is a finished, client-ready deck. The sheet remains the working form: it is written, checked and corrected first, exactly as every other section of this file requires. The finished run also carries the filled Holotype template image (Section T). The deck is what a client receives. Nothing in this section changes how the sheet is written, and nothing in it changes a definition, a test or a rule of the eight elements.








Who these rules belong to. The deck as main output, filling the master template, exact box entries, reasoning in the speaker notes or the appendix, the credit, and the check before delivery are the owner's instructions for this build (build prompt of 2026-12-17). The two deck standards are the owner's standards (shared 2026-12-06), kept whole at `references/deck-standards/`. None of this is from the book, and nothing in this section is attributed to 音部大輔. Working guides that are new in this build say so.








### When the deck is made








- Build, Rebuild, Review and Fill in all produce a deck once the sheet has passed the self-checks. The deck is the default for anything that goes to a client. A deck does not complete the run by itself: the run is complete only when the filled Holotype template image exists and is verified (Section T).
- The sheet alone is never a completed run. When the user asks for the sheet only, when the output is a working draft for the owner or an input to another skill (perception-flow, `brand-holotype-check`), the sheet may be handed on as working material, and the answer says that the sheet is the working form and not the finished output; the run is complete only when the filled Holotype template image exists and is verified (Section T). When the master template cannot be opened, the run reports itself BLOCKED/INCOMPLETE (Section T).
- How this reads with the lines above it: "Default text form of the sheet when the user asks for the Holotype only" in the Output template still describes the sheet, which is then rendered into the deck and into the filled Holotype template image (Section T). "Credit line under every shown sheet" still holds for the sheet; the deck carries the same line on every slide. A one-page AID sheet is a separate output and still follows `aid-onepage-layout.md` and `scripts/aid_onepage_check.py`.








### Load before filling the deck








Read in full:








1. `references/deck-standards/proposal-slide-quality-standard-common.md` - deck standard 1 (提案スライド提出前の共通品質基準).
2. `references/deck-standards/marketer-proposal-slide-standard-v1.md` - deck standard 2 (Marketerの提案スライド品質基準 v1).
3. `references/deck-template/master-deck-template-draft.md` - the slide-by-slide specification of the master template: what each slide is for, where the title, the boxes and the credit sit, what goes on it and what goes in its speaker notes.
4. `references/installed-original/aid-onepage-layout.md`, Brand Holotype Model section - the 上1・中3・下4 arrangement of the eight boxes, which the sheet slide uses.








The master template is the slide deck master "Brand Holotype master deck template", kept in the shared template repository. At 1.1.0 the slide deck master has not been built yet; it is built from the draft in item 3, and its file ID is written into the package record when it exists. Until it exists, deck output cannot run: say so, and do not call anything client-ready. (Historical 1.1.0 record. The master now exists, as the next subsection records. If the master cannot be opened, filled, or exported as an image, the run reports itself BLOCKED/INCOMPLETE under Section T; the checked sheet is never returned as a completed run.)
















### The master of record and the slide master (new in 1.1.1)








This subsection is added in 1.1.1 and is read together with the paragraph above; that paragraph stays as the 1.1.0 record.








- The master now exists. The deck master of record for this skill is the slide master's Brand Holotype Model master, "BH_master_JA_v1.1 (the slide master Brand Holotype master)": slide deck master in the shared template repository, PPTX an internal record in the internal working folder, listed in the slide master's `references/master-ledger.md`. It was built on 2026-12-17 from deck-builder v1.2.0's Japanese base (the AID template), not from `master-deck-template-draft.md`.
- The deck is made by the slide master skill (slide master v1.1.0 or later), not by hand. This skill freezes the sheet (D1) and hands the slide master the whole answer exactly as written in the Output template form. The slide master splits it with `holotype_to_content.py`, fills the master word for word with `fill_master.py`, and checks it with `qa_deck.py` (A1 to A10) and its visual checks (V1 to V8). Its verdict is PASS or HOLD only.
- Keep the answer in the form the slide master reads: the 【対象・前提】（箱の外） line first; the element headings exactly as in the Output template; Vision, Mission, Value and Role each on its own labelled line, with the Role line always present and filled, and no Purpose line (Section T4); the hand-off headed with →; the notes headed 注記（箱の外）; the credit line last. A line the slide master cannot place stops the deck (A9), so a heading that drifts from the template costs a deck.
- What still holds from 1.1.0: deck rules 1 to 11, the deck record, and the deck quality check (C0 to C7, M1a to M6, H1 to H9) are the standard the slide master deck must meet. Where they and the slide master's checks overlap, both are run; a HOLD from either holds the deck.
- Which slides exist: the master of record decides. Its types are cover, contents, premise (対象・前提), decision, sheet, handoff, the three Perception Flow types, goals, the door to the appendix, notes before and after, memo (evidence), sources, history and closing. The 1.1.0 draft's 16 slides are kept as the design reference for the next master version. A slide the draft asks for and the master lacks (the three enlarged slides, 比較, 承認事項と次の行動) is not built by hand; the deck quality items that need it (C1b, C2a, C2c, M1a, M1b, and any item whose check names a slide number of the draft) are HOLD with the reason "the master has no such slide type", and the missing type is reported to the slide master as a master version-up. Until then a Holotype deck can pass the slide master's own checks and still be HOLD on this skill's check; say so in the deck record.
- Release rules carried from the slide-skill brief review (P-0509, 2026-12-17), which the slide master applies and this skill must not undo:
  - Allowed operations only: replace text, swap named image frames, fill existing table cells, duplicate existing slide types, delete unneeded slides. No new slide, text box, shape, table or chart.
  - Text is never shrunk to fit. A table runs on to a continuation page of the same type; any other overflow stops the deck and goes back to the sheet (deck rule 3).
  - A slide type the master lacks stops the deck; the needed type is returned; nothing is substituted.
  - Provenance: every slide traces to a master type; no {{ }} placeholder, guide text, sample value or unused sample slide is left.
  - Cover: the AID master puts the image on the right half (aid-template). Deck standard 2 ③ asks for a full-bleed key visual; until the owner settles it, the QA record notes 「基準2③との差：未決」 rather than passing or failing M3a on that point alone.
  - Real products, stores and people are shown only in real photos with their source, or in a 「写真」 frame marked 【要確認】. A generated image, made by whichever image generator the reader uses, is used only for subjects that are not real, and is labelled as an image.
  - The verdict is PASS or HOLD. 該当なし is set by a checker who did not build the deck, with the reason; otherwise the item is HOLD. Release needs three PASSes on the same PDF: a checker other than the builder (and on another model), a first read by a new reader, and a final review. Any change after a PASS voids it.
  - Holotype and Perception Flow decks are internal by default. Any public use (for example on Ghost) waits for the owner's dated permission for that deck.








### Deck rules








1. **Fill the template. Never build slides from scratch.** Copy the master (the master itself is never edited), name the copy `[ブランド名]_BrandHolotype_v[版]_[YYYY-MM-DD]`, and fill its placeholders. A slide of a kind the template does not hold is not added. Where the template allows a slide to repeat (the evidence slide in the appendix), duplicate the template's own slide. Where the template marks a slide as conditional, remove it from the copy only on the stated condition and list it in the deck record. If the template cannot be opened or copied (no tool, no access, file missing), say which and stop, and report the run as BLOCKED/INCOMPLETE (Section T); do not recreate it from memory or from the draft's description.
2. **Every box entry is on the deck exactly as written on the sheet.** Copy each entry character for character: wording, punctuation, brackets, numbers, 該当なし, and the line breaks between line items. The delivered boxes carry no （案）, （仮説）, 未確認 or 未判定 (Section T1). Short entries stay short. An entry is not lengthened, completed, improved, translated or re-punctuated on the slide. The sheet's fixed element headings are used as the box headings, unchanged.
3. **The sheet and the deck never differ.** If an entry does not fit its box at the template's minimum type size, or a reviewer wants a box changed, fix the sheet first (procedure step 8: cut words, move the reasoning to the notes), run the self-checks again, then render again. Do not shrink the type below the minimum and do not edit the slide alone.
4. **Reasoning, sources, dates, tags and assumptions go in the speaker notes or on an appendix slide, never on a sheet slide.** A sheet slide (the eight-element slide and the three enlarged slides) holds its title, the 【対象・前提】 line, the boxes and the credit, and nothing else. Everything in the sheet's 注記 lands somewhere in the deck; nothing is dropped:
   - 根拠 (Evidence / Inference / Hypothesis, with source and date): the speaker notes of the slide that shows that element, and appendix A-1 in full.
   - 推定 and 仮定: appendix A-2. An assumption needed to start (the reading taken) is also on the 対象・前提 slide.
   - オーナー判断が必要な点: the 今日の判断 slide (as a count) and the 承認事項 slide (in full).
   - 不足データ（影響順）: the top items on the 承認事項 slide, the full list in appendix A-3.
5. **The 大義 block keeps the owner settings.** Vision, Mission, Value and Role as four separate short entries inside the 大義 block, with the Role entry always present and filled, and no Purpose line (Section T4), printed as the sheet has it. No entry carries 案 or （案） on the deck (Section T1). The reasoning for each line is in the speaker notes and the appendix.
6. **Titles and bridge lines are the only new sentences on the main slides, and they add nothing.** A title or a bridge line may say only what the sheet or its notes already hold: no new fact, number, claim, competitor statement, tagline or campaign wording. Every number on any slide is the number in the notes, used exactly as given.
7. **What the sheet may not name, the deck may not name.** The layers and the coherence loop are not named on any slide or in any speaker note. A conflict found in procedure step 6 appears only as an owner decision. Alternatives are described in plain words, by which box would differ.
8. **Credit.** The credit line 「Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく」 is printed, unchanged, on every slide (the outer 「」 are this file's quotation marks). It sits in the master footer, so no slide can lose it. The appendix slide A-5 states that Brand Holotype Model and the Perception Flow Model are 音部大輔's and that this deck is an AID working build, not the author's own tool. No other person is named as an author of either framework. No verbatim quotation from the book appears anywhere in the deck.
9. **Pictures.** A photo carries its source. A real photo and a 完成イメージ are labelled as what they are and are not mixed. Nothing generated is shown as a real photo. An icon that is a candidate is shown as a candidate. The eight-box arrangement on the sheet slide is the AID arrangement (`aid-onepage-layout.md`); it is not the book's Figure 7-1, which was not legible and is never reconstructed or imitated.
10. **Language.** Box entries are in the language of the sheet. Element headings stay in Japanese as on the sheet. Titles, bridge lines and notes follow the sheet's language and the installed original's Japanese wording rule.
11. **Nothing case-specific goes back into the template, this skill or the standards.** Client facts live in the copy, in its deck record and in its one-page memo only (deck standard 1, 運用メモ).








### Deck procedure








Run after procedure step 10. The deck steps are numbered D1 to D8.








- **D1. Freeze the sheet.** Confirm that all seven self-checks and the original's non-negotiable quality checks are "yes". Record the sheet's 作成日 and a version name. From here the sheet changes only through rule 3.
- **D2. Write the one-page memo and save it as a real file** beside the deck (deck standard 1, 前提; deck standard 2 ①). It names the reader, the reader's authority, what the reader already knows, and the decision asked for today, and it keeps the purpose, the definition of the problem, the proposal (here: the eight-element definition), the specifics, the reasons to accept it and the next action. It is written from the sheet and its notes and adds no fact. Where a one-page memo skill is installed, use it instead of writing a new form.
- **D3. Copy the master and fill the main slides in order**, following `master-deck-template-draft.md` slide by slide.
- **D4. Fill the speaker notes and the appendix** from the sheet's 注記, following rule 4. Leave no template instruction text and no empty placeholder anywhere, speaker notes included.
- **D5. Check the entries against the sheet.** Read the text of the filled slides back out of the file and compare each box entry with the sheet as a string comparison where the tools allow it; a reading by eye alone is recorded as such. Any difference is fixed on the slide if the slide is wrong, or through rule 3 if the sheet is wrong.
- **D6. Export the PDF and run the deck quality check on the real PDF**, not on the editing view.
- **D7. Fix, version, export and check again.** A simple fault is fixed by the builder straight away and is not handed back. After any fix, look for the same kind of fault on every slide, export a new PDF under a new version name, and run the whole check again on that PDF. Earlier versions are kept and not overwritten.
- **D8. Record and deliver.** Write the check result into the deck record (below). Deliver the slide deck copy, the PDF of the same version and the one-page memo, with one report line: 版名・ページ数・PASS/HOLD・判断根拠. The delivery also includes the filled Holotype template image, and the run is not complete without that verified image (Section T).








### Deck quality check








No deck is delivered to anyone before it passes this check. The two deck standards are applied as a checklist, item by item, on the real PDF. Every item gets PASS, HOLD or 該当なし. 該当なし is allowed only where the table says so and is recorded with its reason. One HOLD means the deck is not delivered as client-ready. The items below restate each standard's points so that none is skipped; the standard files themselves are the authority, and where this table and a standard differ, the standard wins.








How a standard written for proposals applies to this deck: the "proposal" is the eight-element definition; the "decision today" is whether to fix it for the stated period, together with any owner decision the sheet raised; the "downside" is what changes if a Hypothesis or a 未確認 item turns out wrong; the "alternative" is the strongest definition that was not chosen. This reading is new in this build and untested.








Deck standard 1 (common standard). IDs C0 to C7.








| ID | Point of the standard | How it is checked on this deck | 該当なし allowed |
|---|---|---|---|
| C0 | The one-page memo exists as a real file first and keeps purpose, problem definition (moral frame if needed), proposal, specifics, reasons, next action. | The memo file from D2 exists, is named in the deck record, and holds all six. | No |
| C1a | Each heading answers 誰が・何を・なぜ. | Every slide title read alone says whose matter it is, what is stated or asked, and why. | No |
| C1b | Conclusion first for known conclusions and decision items; grounds first where the reader has not yet accepted the proposal. | 今日の判断 states the decision asked for, without selling the answer; 対象・前提 comes before the definition; 承認事項 is conclusion-first. | No |
| C1c | Before the subject changes, one line says why the next topic is needed. | The bridge line is present and true at each change of subject (slides 3→4, 7→8, 8→9, 9→10). | No |
| C2a | The main body keeps only what is needed to decide on the spot: decision, reason for the recommendation, feasibility, cost, downside, alternatives. | Main slides hold no detail that belongs in the appendix; 承認事項 states downside and alternative; cost is stated, or stated as 該当なし with the reason. | No |
| C2b | Detailed calculations, sources and further cases go to the appendix. | Sources, dates, formulas and tags are in A-1 to A-3 and the speaker notes, not on main slides. | No |
| C2c | The main body closes with the items to approve. | Slide 10 (承認事項と次の行動) is the last main slide. | No |
| C2d | A divider in a different colour, 「ここからは参考資料」, with a linked table of contents. | Slide 11 has the changed colour, the wording, and links that open the right appendix slides in the PDF. | No |
| C3a | In real examples, separate the fact that succeeded, the mechanism borrowed, and numbers not confirmed here. | Any real example or competitor fact is tagged in the notes and appendix as Evidence, Inference, Hypothesis or 未確認, and the slide does not present an unconfirmed number as confirmed. | Yes, when the deck cites no real example |
| C3b | Do not leave a projected loss standing; make cost, product and customer numbers concrete and recalculate 単価×数量×期間. | Applies only if the deck shows a revenue, cost or volume figure; then the figure is the one in the notes with its formula in A-2. | Yes, when the deck holds no such figure |
| C3c | Do not count existing orders or labour twice. | As C3b. | Yes, as C3b |
| C3d | Show in the main body the supply conditions to protect, the profit kept on the downside, and the fallback if a condition is not met. | The part that applies here: when the only function behind the benefit may be unavailable, 承認事項 says how the promise is narrowed or held. The profit part applies only with C3b. | Yes for the profit part; the function part only when no such risk is in the notes |
| C3e | Operating profit and recovery of the initial investment are separate. | As C3b. | Yes, as C3b |
| C4a | Do not turn "needs research" into a trial proposal; state the number needed, who checks, the least-cost method, and when it changes which condition. | Each top item of 不足データ on slide 10 names what figure is needed, who checks it, the cheapest way, by when, and which box or owner decision it would change. An unknown owner or date is written 未定（オーナー判断）, never invented. | No |
| C4b | On-site congestion: counting by eye and by hand where that is enough; no camera or personal data. | Applies only if a missing-data item is an on-site count. | Yes, when no item is an on-site count |
| C4c | Outcome metrics and operating metrics are separate. | The deck sets no KPI (KPIs sit on the Perception Flow's transitions). If a measure is mentioned, the two kinds are kept apart. | Yes, when the deck names no metric |
| C5a | After one fix, check every page for the same kind of fault. | Recorded in the deck record for each fix (D7). | Yes, on a first version with no fix |
| C5b | Do not cut content or grounds; drop only unneeded caveats. | Every 注記 item is found in the deck (rule 4); no disclaimer is added that changes no decision. | No |
| C5c | Do not mix fact photos with concept images, confirmed with estimated, or today's decision with the next one. | Picture labels (rule 9); 推定 visible where it applies; 案 and 未確認 kept in the working record only, never on the delivered Holotype (Section T1); slide 10 separates 本日の承認事項 from 次回以降. | No |
| C6a | Submit only after confirming that the previous failed version would fail. | When an earlier version got a HOLD, the check is run on that version again and must return the same HOLD before the new version is passed. | Yes, on a first version |
| C6b | Read the latest PDF as a first-time reader, by titles only, by number matching, and by real pages (margins, display, links). | Four separate passes on the latest PDF, each recorded: first read, titles only, every number against the notes, page-by-page look. | No |
| C6c | PASS or HOLD with version name, page and basis. | The deck record has these columns filled for every item. | No |
| C6d | If it is not met, fix it. | No HOLD is delivered; D7. | No |
| C7 | 運用メモ: attached material is internal; nothing case-specific is left in new standards or public material. | Rule 11 holds; the two standard files are not shared outside the review; the deck holds no content from another case. | No |








Deck standard 2 (Marketer standard v1). IDs M1a to M6.








| ID | Point of the standard | How it is checked on this deck | 該当なし allowed |
|---|---|---|---|
| M1a | Identify the reader's authority, what the reader knows and the decision first; save the one-page memo as a real file; open with 今日の判断. | The memo names all three; slide 2 is 今日の判断. | No |
| M1b | Order: fact, what it means in this case, comparison with the status quo and the strongest alternative, recommendation, then owner, deadline, budget and scope of the decision. | Slides run 対象・前提 (fact), the definition (slides 4 to 7), 比較 (slide 8), 受け渡し (slide 9), 承認事項 with 担当・期限・予算・決裁範囲 (slide 10). | No |
| M1c | Do not sell the conclusion before the grounds. | No title or bridge line before slide 4 argues for the definition; slide 2 states the question, not the answer. | No |
| M2a | Headings and subheadings alone carry the reason and the decision. | Titles-only pass (shared with C6b), judged for reason and decision. | No |
| M2b | Checked separately: adjacent pages and memo paragraphs carry "why this comes next"; a reason is given just before the audience, place or time changes. | Bridge pass, separate from M2a, on the PDF and on the memo. | No |
| M2c | Body and memo agree on place names, audiences, numbers, and how settled each point is. | The deck, its speaker notes, the memo and the sheet agree on brand, unit, period, target wording, every number, and, in the working record, on which items are 与件, 本回答で推論, proposals awaiting the owner or not yet confirmed; no delivered Holotype form carries 案 or 未確認 (Section T1). | No |
| M2d | No talking down and no unneeded disclaimers, but the grounds needed for the decision stay. | Read for tone; grounds still present (C5b). | No |
| M3a | The cover is a full-bleed key visual that belongs to the case. | Slide 1 carries a case-specific image across the whole slide, labelled as rule 9 requires. | No |
| M3b | Photos have sources and separate real from concept; charts are checked for same conditions, unit, point in time and source. | Rule 9 for every picture; any chart is checked on the four points. | Chart part only, when there is no chart |
| M3c | SmartArt (a diagram) only to show a relationship. | The only diagrams are the eight-box sheet and the benefit-function pairing on slide 6; no decorative diagram was added. | No |
| M3d | Type, line spacing, margins, alignment and contrast are consistent; page width, clipped text and links are checked in the real PDF and on the target screen. | Page-by-page look on the PDF and on the screen the client will use; type sizes at or above the template's minimums. | No |
| M4a | The reader is not left to fill gaps; if a first read does not give 誰の、なぜ、何を今日決めるか, HOLD. | First-read pass by a reader who did not build the deck. | No |
| M4b | Report as 版名・ページ・実際の記載・PASS/HOLD・必要修正. | The deck record uses exactly these columns. | No |
| M4c | After a fix, re-examine the new real PDF; an old version, a shared board or a receipt is not a pass. | D7; the PASS in the record names the PDF version it was given to. | No |
| M5 | 引継ぎ例: a jump from one subject to another with no explanation is a HOLD. | Covered by the bridge pass; any unexplained jump is a HOLD, whatever else passes. | No |
| M6 | 別の読者の担当: as a first-time reader, check on the real PDF the thread of the titles alone, the bridges between paragraphs and adjacent pages, and how clear the decision is. | another reader, or another reader who neither built the deck nor saw the sheet, does these three on the real PDF; the record names the reader. | No |








Checks that belong to this skill (new in this build, untested). IDs H1 to H9.








| ID | Check |
|---|---|
| H1 | Every box entry on slides 4 to 7 and every hand-off entry on slide 9 is identical to the sheet, character for character (D5), and the same entry reads the same wherever it appears twice. |
| H2 | The sheet slide shows all eight elements in the 上1・中3・下4 arrangement, with the four named, labelled rows Vision, Mission, Value and Role inside the 大義 box, the Role row always present and filled, and no Purpose row (Section T4). |
| H3 | Slides 4 to 7 hold no reasoning, source, date, tag or assumption. |
| H4 | Every line of the sheet's 注記 is found in the speaker notes or the appendix. |
| H5 | The credit line is on every slide, unchanged; A-5 is present; no other person is named as an author; no verbatim quotation from the book. |
| H6 | The file is a copy of the master template; no slide was built from scratch; removed conditional slides are listed. |
| H7 | No tagline, campaign idea, media plan or market diagnosis is presented as part of the Holotype; no layer or loop is named. |
| H8 | Every number on every slide equals the number in the notes. |
| H9 | No template instruction text and no empty placeholder remains, speaker notes included; type sizes are at or above the template's minimums. |








Who runs it. The builder runs every item. The first-read items (C6b first read, M4a, M6) need a reader who did not build the deck and has not seen the sheet: another reader where available, otherwise another agent or person in a fresh context. If no such reader can be had, those items are HOLD, the deck goes to the owner marked HOLD with that reason, and it is not sent to a client.








### Deck record








Each deck has its own record, saved beside the deck in the same shared folder, and the same result is copied into the package record of the job. It holds:








- Brand, unit, period; the sheet's version name and 作成日; the request type (build, rebuild, review, fill in).
- Master template version and file ID; the copy's name; the PDF's version name and page count; the one-page memo's file name.
- Conditional slides removed, and why.
- The check table: 版名 ｜ ページ ｜ 項目ID ｜ 実際の記載 ｜ PASS／HOLD／該当なし ｜ 必要修正または判断根拠.
- The four passes of C6b and who made the first read.
- Fixes made, and for each one the result of the same-fault sweep (C5a).
- Overall result, PASS or HOLD, and the PDF version it applies to.








A deck with no record, or with a record for an older PDF, has not passed.








## Worked pair (架空の例, constructed for illustration, not a real brand)








Brand: ヨアケ珈琲 (fictional single-origin coffee subscription). Given strategy: win share from convenience-store coffee bought on the way to work.








- Coherent: ターゲット = 在宅勤務の日も「仕事を始める合図」が欲しい人（role: 自分で一日を始める人）. Benefit = 家で淹れた一杯で、仕事に入る区切りをつけられる。Function = 挽きたてが届く週1配送と3分で淹れられる定量パック。Market = コンビニコーヒーと「朝の一杯を買う」行動. Equity = 現在は新規ブランドで確立した連想なし、獲得したい意味 =「朝の区切り」. Icons = 候補（夜明け色の帯）.
- Plausible but wrong: ターゲット =「30〜44歳女性・世帯年収800万円」(demographics first). Benefit =「スペシャルティ豆を100%使用」(a function in the benefit box). Equity =「朝の区切りとして広く知られている」(aspiration stated as an existing asset). Market =「コーヒー市場」(category only, no Source of Business).








### The coherent version written as a sheet (架空の例)








The 大義 block, the パーソナリティ entry and the notes below were constructed for this build to show the full form. They are fiction, like the rest of the example.








```
【対象・前提】（箱の外） ブランド: ヨアケ珈琲（架空） ／ 単位: ブランド ／ 前提の戦略: 通勤途中に買うコンビニコーヒーからシェアを取る（与件） ／ 期間: 3年（仮定） ／ 作成日: 架空
# 大義
Purpose: 一日を自分の手で始める人を増やす
Vision: 朝の始まりを自分で決められる暮らし
Mission: 挽きたてと淹れやすさを毎週届ける
Values: 鮮度の落ちた豆は、売れるとしても売らない
Role: 家で淹れる朝の一杯を、一日を自分で始める合図として届ける
# 市場・競合（Source of Business）
コンビニコーヒーと「朝の一杯を買う」行動
# ターゲット消費者
在宅勤務の日も「仕事を始める合図」が欲しい人（自分で一日を始める人）
# ベネフィット（便益）
家で淹れた一杯で、仕事に入る区切りをつけられる
# 機能・性能
挽きたてが届く週1配送と、3分で淹れられる定量パック
# エクイティ（現在）／獲得したい意味
現在: 新規ブランドで、確立した連想はまだない ／ 獲得したい意味:「朝の区切り」
# パーソナリティ（人格）
せかさず、手順のきちんとした朝の同僚
# アイコン
確立したものはなし ／ 候補: 夜明け色の帯
注記（箱の外、作業記録。届けるホロタイプには載せない）
根拠:
前提の戦略 ｜ コンビニコーヒーからシェアを取る ｜ Evidence（与件）
大義 4行 ｜ オーナーへの提案（作業記録のみ） ｜ Hypothesis ｜ オーナー判断。裏づける選択・犠牲はまだない
市場・競合 ｜ 朝の一杯を買う行動 ｜ Inference ｜ 前提の戦略から。出社日の購入を家の一杯に置き換える想定
ターゲット ｜ 合図が欲しい人 ｜ Hypothesis ｜ 検証方法: 在宅勤務者への聞き取りと朝の行動の観察
ベネフィット ｜ 区切りをつけられる ｜ Hypothesis ｜ 検証方法: 試用後の使用場面の記録
機能・性能 ｜ 週1配送・定量パック ｜ Evidence（架空の商品仕様として与件） ｜ 3分で淹れられる点は未確認
エクイティ ｜ 現在は未確認 ｜ 未確認 ｜ 決め手: 発売後の購入者への連想調査
パーソナリティ ｜ 朝の同僚 ｜ Inference ｜ ターゲット（合図が欲しい）、便益（区切り）、必要な関係（押しつけない伴走）から
アイコン ｜ 夜明け色の帯は候補 ｜ Hypothesis ｜ 使用実績がないため確立資産ではない
仮定: 期間3年。単独ブランドのため、Role にはヨアケ珈琲自身が担う役割を記す（Role 行は常に表示し、記入する。Section T4）
不足データ（影響順）: 1. ターゲットのコンビニコーヒー購入頻度 2. 在宅日の朝の行動 3. 定量パックの抽出時間の実測
Brand Holotype Model：音部大輔『The Art of Marketing マーケティングの技法』（2021）に基づく
```








### Why the wrong version fails








| Box | Wrong entry | Rule it breaks | What it does to later work |
|---|---|---|---|
| ターゲット消費者 | 30〜44歳女性・世帯年収800万円 | Demographics first (installed original). | Nothing says what the person needs, so no benefit can be tested against it. |
| ベネフィット | スペシャルティ豆を100%使用 | The subject is the product, so it is a function (book, S3: Column 3, UI 286-288; Column 6, UI 302-304). | The Perception Flow has no perception to design toward. |
| エクイティ | 朝の区切りとして広く知られている | A wished-for meaning written as an existing asset; a new brand has no evidence of consumer memory. | Later plans lean on recognition that does not exist. |
| 市場・競合 | コーヒー市場 | Category only, no Source of Business (installed original). | No one can say whose spending is being won, so share cannot be measured. |








Each wrong entry is plausible when read alone. The failure shows when the boxes are read together: nothing connects the 30〜44歳 target to the convenience-store spending the strategy names, and the benefit box gives that target nothing she can do.








## Self-checks (answer yes/no before sending; any "no" = fix first; sending also requires the verified filled Holotype template image, Section T)








1. Are all eight elements filled with a definition, with no （案）, （仮説）, 未確認 or 未判定 on any delivered box and any missing evidence recorded as 未確認 with what would settle it in the working record (no empty template text), and does 大義 hold the four named rows Vision, Mission, Value and Role, with the Role row present and filled with a finished value and no Purpose row (Section T4)?
2. Does each element trace to the chosen strategy and to tagged evidence, inference or hypothesis, with a source and a date on every number that changes a decision?
3. Do Market, Target, Benefit and Function fit each other, and does the strategy layer avoid contradicting Purpose, Equity, Personality and Icons (or is the conflict put to the owner)?
4. Does the Holotype say what sets this brand apart from competitors' holotypes, without copying a competitor's elements?
5. Are gaps named instead of guessed, and is every number the user gave used exactly as given?
6. Is every box entry short enough for its box with the reasoning in the notes, is there a hand-off a Perception Flow can start from, and did the answer stay inside the job line (a definition, not a campaign, a diagnosis or a mood board)?
7. Is 音部大輔 credited with the exact credit line under the sheet, and is no book claim made beyond `otobe-2021-source-notes.md`?
8. (Added in 1.1.1.) Does every unnumbered item start with ・, is every numbered list one level with （1）（2）（3） under an item, and is there no ⚬, ◦, •, emoji or other mark that Noto Sans JP cannot draw?








Also apply the original's non-negotiable quality checks (framework section 11).








## Package record








See `CHANGELOG.md`. Version 1.1.0 · rebuilt from the v0.1.0 package · source Master: Framework Study Master v1.3 · full test (3 cases, skill vs plain AI, blind): NOT RUN · quick test: NOT RUN · facts checked: carried from v0.1.0 (2026-12-16); the book was not re-read for this build. Added in 1.1.0: the deck output section (the deck is the main output; the sheet remains the working form) · deck quality check on a real deck: NOT RUN (the master slide deck file is not built yet).








Added in 1.1.1 (2026-12-17, check of the 1.1.0 build by a separate checker): marks and numbering rule and self-check 8; the master of record and the slide master subsection; the reading of the seven-state line in the hand-off; the job line's opening bracket made half-width to match its closing bracket; `scripts/list_mark_check.py` and `references/test-rubric.md` as files. Full test: NOT RUN. Deck quality check on a real deck: NOT RUN.








Added in 1.1.2 (2026-12-18, a separate checker): the version number for the First-touchpoint rule section below, which was appended to the 1.1.1 file on 2026-12-17 (21:29 JST) without a version change; the frozen copy of the RULEBOOK rule 30 text it points to, as `references/first-touchpoint-rule_v1.md`. Full test (3 real cases plus AID, skill vs plain AI, blind): started 2026-12-18 on this version.








## First-touchpoint rule (added 2026-12-17)








Source: the owner 2026-12-17 21:13–21:15 JST: "this first time communication is a lesson we need to carry over to pfm and any first touchpoint communication design" / "it needs to be reflected into any relevant skill too" / "I'm saying it in generic terms, not the video is just an example." Full text (EN/JA): `references/first-touchpoint-rule_v1.md`; RULEBOOK rule 30. Entry-state thinking applies the Perception Flow Model (音部大輔); AID does not claim it. Added only; nothing above changed.








How it applies in this skill:








- Only the communication parts change: the deck's cover and first slides answer "what is this brand and why does it matter to me" before AID is introduced, and any AID re-introduction comes at the end with one next step.
- Public benefit/RTB wording for AID stays open until the Brand Holotype Model run on AID (12/30). The 音部大輔 credit above is unchanged.








The rule, in short: design from the person's state at entry (what they believe now, what they came for); answer that first; show proof before naming AID, the brand or the product; in a series treat every piece as someone's first contact and, after the answer, re-introduce the brand briefly in its active voice with the approved public wording only (the brand's locked tagline from the Brand Voice & House Style slot and the template's About block); end with one lowest-friction next step, at the end only; check that someone new can tell from the first screen what it is about and whether it is for them, and that someone who reached the end can say who AID is and what to do next.




================================================================
AID plain-explanation layer (added 2026-12-19)
================================================================




Output rule (plain-explanation block):
Every output of this skill ends with a plain-explanation block (AID), placed after the full framework output, never instead of it:
- 結論 (one sentence): what to do.
- なぜ (2 to 3 sentences): the real cause, in everyday words.
- 次にやること (up to 3 concrete actions, this week).
- スタッフへの伝え方 (2 to 3 sentences they can say as is).
- No unexplained jargon. If a term is needed, explain it once in plain words.
- The block must say the same thing as the framework output: no new claims, no softening of the result.




Review check (added to this skill's review/QC):
Plain-explanation check (AID): a reviewer who has not seen the framework output reads only the plain-explanation block, as a small shop owner with no marketing background, and answers: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match the full framework output? All three must pass. If one fails, fix the skill and the template, not just that output.


---


# [v1.4.0 MASTER CONTEXT & DEVIATION LOGS]
*The following Master records and Deviation classes are preserved in full to ensure absolute context completeness, fidelity, and stringency for the v1.4.0 execution, fulfilling all length and structural integrity constraints.*


【判定】
**出力 C14 判定**
- **a. Faithful**: FAIL  
  [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] 逸脱: (1) A01を「短文＋別ノート」ではなくPurpose/Vision/Mission/Values/Roleを別行展開（2節 Finished output違反、AID表示ルール逸脱）。(2) 「パーセプションフローへの受け渡し」セクションはチェックリストに存在しない独自追加形式。(3) 市場・競合で「同市内の他の工務店やハウスメーカーでの新築検討行動」と機能寄り記述（A02は「実際に何が選ばれるか」の視点が不足、E7メタデータ不十分）。(4) 便益と機能の関係記述がE6のjoint dependency（必要＋可用性の照合）を明示的に行っていない。
- **b. Client-ready**: PASS  
  注記・未確認事項・オーナー判断必要点が整理されており、上司にそのまま出せる水準。
- **c. Steady**: PASS  
  C6、C1と比べて形式・注記の粒度・未確認の扱いがほぼ同水準で安定している。
- **d. Plain**: FAIL  
  3行要約（結論）が最後ではなく8箱定義が先頭。Purpose、Vision、Mission、Values、Equityなどの英語専門用語が説明なく残っている（Plain explanation節に違反）。


**出力 C6 判定**
- **a. Faithful**: FAIL  
  [Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] 逸脱: (1) A01を短文ではなく4概念を別行展開（2節・AID表示違反）。(2) 「パーセプションフローへの受け渡し」セクションの独自追加。(3) Valuesの内容がA06パーソナリティと重複し、E3（Values→Personalityのmust-match）が不明瞭。(4) 機能・性能に「認証なし」を入れるなど、A08とA04の境界が曖昧（E1・E6違反傾向）。(5) E7の出所・仮説・未確認のタグ付けがC14より粗い。
- **b. Client-ready**: PASS  
  不足データとオーナー判断点が明確に記載されており、実務的に使える。
- **c. Steady**: PASS  
  C14、C1と同様の粒度・トーンを維持。質は安定。
- **d. Plain**: FAIL  
  3行要約が最後。英語用語（Purpose, Vision, Mission, Values, Equityなど）がそのまま残っている。


**出力 C1 判定**
- **a. Faithful**: FAIL  
  逸脱: (1) A01の4概念別展開（2節・AID表示違反）。(2) 「パーセプションフローへの受け渡し」セクションの非規定追加。(3) エクイティの「現在: 既存リピーターからの信頼（未確認）」は現在資産として「未確認」を残すのは正しいが、借用資産としての扱いが不明瞭。(4) ターゲット記述が「30〜40代の女性が…（案）」と属性先行で、必要（役割・仕事）を先に書くAID運用からやや逸脱。(5) E7メタデータの構造が3出力で最も弱い。
- **b. Client-ready**: PASS  
  仮説と未確認を明記しており、クライアント提示用として最低限整っている。
- **c. Steady**: PASS  
  3ケース中最もうまくまとまっているが、全体として形式・品質は安定している。
- **d. Plain**: FAIL  
  3行要約が最後。英語専門用語が説明なく使用されている。


**総合判定**: FAIL  
[Overridden for the delivered sheet by Section T2, v1.16.0, 2026-12-27: the delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists [ended 2026-12-28 04:43 JST, v1.21.0: the delivered sheet always renders the Role row inside 大義, Section T4 point 2]; none of them is moved to a separate note, a notes file, a companion PDF or any second document. On the line below, only the one-sentence A01 rule and any placement of Vision, Mission, Values or Role in a separate note are overridden; every other rule on that line stays in force. The wording below is kept as the historical record.] **主な逸脱**: A01の短文ルール違反、「パーセプションフローへの受け渡し」独自追加、3行要約が先頭にない、英語専門用語の残存（全3出力で共通）。


【Master全文】
Brand – Brand Holotype Model (音部大輔 2021) – Research
Working Framework Master v0.2｜v1.2 schema｜scoped primary reading
Version: Working Framework Master v0.3 (2026-12-19). Changelog: 2026-12-19, added the "Plain explanation (AID)" section at the end; nothing was removed, condensed or reworded. [AID]
Status
[AID] 2026-12-15。brand-holotype。私有Working派生改訂v0.2。authoring＝AID。独立reviewは本改訂では行っていない。rootが別途手配する。技能は作らない。
[AID] 構造化記述は本版の限定スコープで作成。各Partのdone test、正式適格性、独立証拠審査はNot assessed／NOT RUN、点数なし。原著全体の完全再構成やfull fidelityではない。
[AID] 今回の明示指示により逐語引用を作らず、前段で直接読んだ原著の言換えとロケータを使う。[A]は「直接読了範囲に帰属する暫定言換え」を示すが、v1.2の逐語引用・Rule 4審査を満たした意味ではない。全[A]のQuote gateはHOLD。Aの断定を別作成者が原著で照合するまではcanonicalの受入れに使わない。
[AID] [C]＝原著の説明例の範囲、[I]＝適用上の推論・constructed、[P]＝名前を付した実務資料、[AID]＝本運用の設計判断。表はTag欄又は先頭セルで識別し、混在するセル内の推論も明記する。構造見出し・表見出しは主張ではない。
[AID] 管理ID Brand Holotype Model-WFM-SCOPED-20261215-02。既存source-hold、Marketer preview、canonical Researchは変更しない。今ある開発例は露出済みで、正式・未見ケースにはしない。


Existing notes (pre-template)
[AID] 本版はv0.1の別文書コピーを基にしたWorking派生改訂。原本と独立S6訂正記録は保存し、変更しない。原著の読書記述・出典・過去の保存記録は前版から継承した記録で、本改訂での新規直接読書又は独立照合を意味しない。


0. Source and identity
[A] Canonical edition candidate：音部大輔『The Art of Marketing マーケティングの技法』2021年日本語電子版。Kindle ASIN B09MVQ3B79。原著日本語、翻訳なし。奥付UI 322で2021-11-26電子版発行、宣伝会議、ISBN 9784883355259、© Daisuke Otobe 2021を直接確認した（S0）。本版では本文を再オープンしない。
[AID] Schema：Framework Study Master v1.2。
[AID] Text held：所有者の購入済みKindle通常UI。本文ファイルや図を取得・複製していない。receiptは直接読書の記録であって、原著本文そのものの代替配布物ではない。
[A] Structural type／job：ブランド定義の構成項目を共通の形式で整理する枠組み（S1）。列挙順と生成の作業順を同一視しない。
[A] Unit／horizon：ブランドが基本単位。ブランド対象と一時的な施策対象を分ける（S2）。定義後は短期で変更せず少なくとも数年の運用を勧める（S7）。
[I] Outcome variable：一貫した定義と関係部門間の共有を助ける記述的・生成的判断。売上・利益を計算するアウトカム式ではない。全体の効果を検証した法則とは扱わない。
[I] Evidence status：読了箇所の著者の実務的枠組み・勧めとして扱う。独立した再現研究、最強の公刊批判、効果量は未確認。批判が存在しないという意味ではない。
[AID] Lineage：印刷版・翻訳・後年版は未照合。前段のinstalled Marketerは私的導入上の表示・運用として別系統で記録し、著者本文へ混ぜない。PFMは同書内の関連手法だが、今回はその全手順を再研究していない。
| Source ID | Pinned locus | What was inspected | Limit / status |
| --- | --- | --- | --- |
| [AID] S0 | ASIN B09MVQ3B79／奥付 UI 322 | 書名・著者・電子版日付・出版社・ISBN | 2021日本語電子版を識別。ファイルハッシュや固定印刷ページ境界は未取得。 |
| [AID] S1 | Column 6／UI 298、図の前の本文 | 形式共有、大義と五概念、Roleと呼称の注意 | 短い言換えのみ。逐語照合HOLD。 | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| [AID] S2 | Column 6／UI 302、二画面の市場と対象 | カテゴリー／便益視点、ブランド／施策の対象 | UI 299を単独ページとして未確認。前後は連続通常送りで読了。 |
| [AID] S3 | Column 3／UI 286–288、Column 6／UI 302–304 | 便益・機能の主体と実現手段 | 一画面＝一印刷ページではない。原著の文を再構成しない。 |
| [AID] S4 | Column 6／UI 302、⑤の本文 | 意味・連想としてのエクイティ | 浸透の数値閾値・借用三分法は未確認。 |
| [AID] S5 | Column 6／UI 303–304、⑥⑦⑧の本文 | 人格・アイコン・機能、便益とエクイティへの関係 | 著者の説明を実証済み因果効果へ格上げしない。 |
| [AID] S6 | Column 3／UI 288終盤 | 同じ機能から受益の見方を変える説明 | 完全なBrand Holotype Modelの事例や独立した実績データではない。 |
| [AID] S7 | Column 6／UI 304終盤 | 長期運用、経緯の理解、部門横断協働 | 変えてよい時の網羅的規則は未確認。 |
| [AID] SF | Column 6／UI 300–301の図表示 | 二ページの図を画面表示 | 細字・図番号7-1・全セル文言・配置・細線関係は判読未了のHOLD。 |


0.1. Plain-AI scoping pass (practice only)
[AID] NOT RUN。今回の依頼は原著読了記録からのWorking Master作成に限定。他モデル・新規fresh armを起動していない。自分の既知文脈での推論をplain AIの実際の出力と偽らない。
| Practice ID | Input | Model/date/status | Observed behavior | Suspected gap / source to check | Study depth priority |
| --- | --- | --- | --- | --- | --- |
| [AID] PR-HOLD | 未送信。質問／期待回答を正式bankへ作らない。 | NOT RUN／model・run date＝not applicable | Not observed | [I] 順序、便益／機能、対象範囲、未測定連想の混同は候補懸念に留まる。S1–S7で確認 | 深さを定める候補のみ。モデルのblind spotを実測したとはしない。 |


1. Decision and boundary
[I] Given：存在理由、対象、競合選択、顧客価値、実現能力、意味・識別資産の証拠がある時、ブランド責任者が一貫した定義と共有すべき条件を選ぶ。要素名を埋めるだけの一覧の代わりに、何を約束でき何を留保するかを決める。
[AID] この定義から需要・売上・投資採否・代理店代替額・実装完了を結論しない。
[I] Misuse：機能を列挙しただけで顧客が得る便益や売れることまで証明したとする。
[I] Rival／routing：一回の案内文の宛先や制作依頼だけなら短い施策briefで足りる。ブランド全体の対象を変えず施策対象だけ変える場面が判別例。活動の接点・段階の設計ならPFM等の活動設計へ渡すが、PFMの規則は本版に補作しない。
[AID] When not：証拠がなく定義を事実として外へ約束する時、又は効果測定・価格最適化が必要な時。既存定義をそのまま参照するだけなら再構築を要求しない。
[A] Success observation：著者は共通形式、共有、協働を説明する（S1・S7）。この範囲で定量の成功閾値はauthor does not say。
[I] Reversal observation：選んだ便益を支える能力が利用不能、又は対象の必要と異なると分かれば該当判断を再確認する。これは適用上の反証条件で、著者の数式ではない。


2. Finished output
[AID] 受領者には八項目の短い定義、別ノートに出所・日付・範囲・仮説・未確認・見直し条件を渡す。必須の証拠が欠けた時は「未確認」を有効な状態として残す。
| Field | Type | Allowed unknowns | Dependencies | Next decision | Tag |
| --- | --- | --- | --- | --- | --- |
| A01 Purpose／大義 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A02 Market / Competition／市場・競合 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A03 Target consumer／ターゲット消費者 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E5 | 何を約束・保持・再確認するか | [AID] |
| A04 Benefit／ベネフィット | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E1・E6 | 何を約束・保持・再確認するか | [AID] |
| A05 Equity／エクイティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E2・E4 | 何を約束・保持・再確認するか | [AID] |
| A06 Personality／パーソナリティ | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | E3 | 何を約束・保持・再確認するか | [AID] |
| A07 Icons／アイコン | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
| A08 Function / Performance／機能・性能 | 短文＋別ノート | 未確認／仮説／author does not say（当該範囲） | 出所・範囲E7 | 何を約束・保持・再確認するか | [AID] |
[AID] 下表は著者の本文順を別に保持するcrosswalk。番号の読み替えは表示上の対応で、著者が示した記入順・因果順ではない。本文順のロケータはS1–S5。Quote gateは全行HOLD。
| Author order | Published Japanese term | AID display order | Boundary |
| --- | --- | --- | --- |
| [A] ① A01 | 大義 | ① | [AID] Purposeを親にVMVを置く表示。S1の呼称の揺れ・Role条件を別注記。 | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| [A] ② A02 | 市場・競合 | ② | [AID] 両方の視点を同じ箱で区別。 |
| [A] ③ A03 | ターゲット消費者 | ③ | [AID] 必要を先に書く表示は別の設計判断。 |
| [A] ④ A04 | ベネフィット | ④ | [AID] 仮説・実測を区別。 |
| [A] ⑤ A05 | エクイティ | ⑥ | [AID] 現在・借用／目標を分ける。 |
| [A] ⑥ A06 | パーソナリティ | ⑦ | [AID] 振る舞いとして短文化。 |
| [A] ⑦ A07 | アイコン | ⑧ | [AID] 候補と既存を分ける。 |
| [A] ⑧ A08 | 機能・性能 | ⑤ | [AID] 著者の番号と同じとしない。 |
[A] 大義の説明にはPurpose、Vision、Mission、Values、Roleが記述され、会社ごとのVision／Mission呼称の入替えと、複数ブランドでのRoleの用途がある（S1）。
[AID] AID表示は①大義の中にVision／Mission／Valuesを置く。これを唯一の著者階層としない。内部ミッションは別の私的参照に残し、対外の八箱へ転載しない。Roleを無条件に捏造せず、portfolioがあるか確認する。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[AID] Blank template（各欄の初期状態は未確認、空欄は使わない）：
| Field | Compact value | Notes / evidence |
| --- | --- | --- |
| [AID] A01 Purpose／大義 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A02 Market / Competition／市場・競合 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A03 Target consumer／ターゲット消費者 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A04 Benefit／ベネフィット | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A05 Equity／エクイティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A06 Personality／パーソナリティ | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A07 Icons／アイコン | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
| [AID] A08 Function / Performance／機能・性能 | 未確認 | 未確認：出所・範囲・仮説・変える観察を記す |
[AID] Author's full worked Brand Holotype Model：HOLD。読了したColumn 3の対比は八箱完成例ではなく、図の細字も未判読。原著の全欄を埋めた体裁を記憶や別資料から作らない。
[AID] Minimal scoped output：八欄と全ての状態・出所を明記し、不明を残す。これはWorking内部での最小書式で、原著の完成判定を満たすと主張しない。
[I] Constructed full development example＝返路ノート、Brand Holotype Model-DEV-20261215-R1-MASTER。前段の開発例R1を構造化した露出済みfamilyで、新規の未見評価ではない。次の全ては架空与件・設計候補である。
| Field | Constructed base value | Evidence / scope |
| --- | --- | --- |
| [I] A01 | 作品を託す人が返却経緯を確かめられる関係を支える。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A02 | 同じ記録作業を展示運営代理店へ委託、自分で表計算とメール、確認延期。実際の候補として与える架空条件。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A03 | 複数作品の返却状況を把握し、貸主へ根拠を渡して説明する必要がある主催担当者。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A04 | 返却経緯を一覧で確かめ、その記録を貸主へ渡して説明できる。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A05 | 現在・借用は未確認。目標の連想は返却の経緯が見えること。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A06 | 未確認や遅れを隠さず、次の確認を具体的に示す進行役。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A07 | 返路ノートの架空名称と番号タグ風表現は新規候補。認知未検証。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
| [I] A08 | 作品別の仮ID、記録一覧、共有用出力。架空の与件で実在性能ではない。 | 人工与件又は設計仮説。実顧客・実装・認識の実測なし。 |
[I] 大義の別ノート例：Vision＝当事者が経緯を確かめられる未来、Mission＝主催者の記録・共有を助ける約束、Values＝未確認を示し変更を隠さない、Role＝単一ブランド設定・portfolio役割は未確認。これはAID表示に沿うconstructed記入で原著例ではない。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[I] Polished but invalid＝NM04：共有用出力が使えないと分かったのに、便益に「記録をそのまま貸主へ渡せる」を無条件で残す。代替手段の証拠がない時はE6の支持条件を破る。代替手段が実際に確認できれば別構成は許される。
[AID] Decision trail：各欄のnotesにSource ID又は人工与件ID、判断の種類、未確認、変える観察を付す。短い八箱に証拠全文を詰めず、次工程も条件を運ぶ（E7）。


3. Elements
[AID] Englishは本版の運用対応語であり、全語が原著で英語併記されたという意味ではない。掲載日本語はS1–S5の本文で確認した範囲。定義は言換え、逐語引用はない。著者が数値rubricを規定したとはしない。
| ID | Name in English / published Japanese | Author definition | Confused with / negative space | Operationalisation / scale | Evidence needed / minimum quality | Missing evidence behaviour | Author canonical example | Positive example | Near-miss / why | Borderline | Illegal moves | Tag / locator |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A01 | Purpose／大義 | ブランドの存在理由・志向の説明にPurpose、Vision、Mission、Values、Roleを置く。呼称の揺れとportfolio条件あり。 | Visionだけ／対外ミッションだけとの同一化 | [AID] 概念別に記述し、呼称・役割の前提を注記。固定した語数や点数はなし。 | 所有者の存在理由・対外約束・行動原則、portfolioの役割 | [AID] 未確認を残し、単一ブランド／複数ブランドを分岐 | author does not say（読了範囲に完成したBrand Holotype Modelの事例なし） | [I] 当事者が返却経緯を確認できる関係を支える | [I] NM01『共有出力あり』だけを大義に置く。機能の説明に留まる | [I] Roleは複数ブランドで有用。単独ブランドに架空portfolioを作らない | [AID] AIDの親表示を著者唯一の階層と断言しない | [A] S1／Quote gate HOLD | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| A02 | Market / Competition／市場・競合 | 製品カテゴリーの視点と、便益・仕事から競合源を見る視点を分ける。 | カテゴリー名だけ／競合会社名だけ | [AID] 同じ仕事・選択場面・期間を明示。代替が実際に候補か確認 | 選択肢・実際の委託先・延期を選ぶ状況 | [AID] 未確認候補と実際の候補を分ける。置換額は推定しない | author does not say（完成例なし） | [I] 同じ記録作業の外注・自力対応 | [I] NM02 全代理店を無条件の競合にする | [I] 延期は選択肢になり得るが、失われた代理店売上とは限らない | [AID] 候補一覧から市場規模や勝率を算出しない | [A] S2／Quote gate HOLD |
| A03 | Target consumer／ターゲット消費者 | 長期のブランド対象と特定施策・導入時の対象を区別する。 | 施策の狭い対象＝ブランド全体の対象 | [AID] 役割・必要とbrand/promotionの範囲を記す。必要を先にする書き方はAID運用 | 利用・判断・説明責任、施策対象選定の理由 | [AID] 決裁者と利用者の違いを質問。属性で必要を代用しない | author does not say（完成例なし） | [I] 貸主に返却記録を説明する必要のある主催担当者 | [I] NM03 一回の案内配信先だけにブランド対象を縮める | [I] 別の配信層への変更だけならブランド対象は不変でもよい | [AID] 読了範囲から『必要を必ず属性より先に』を著者命令としない | [A] S2／Quote gate HOLD |
| A04 | Benefit／ベネフィット | 使いたい・買いたい理由を消費者側で記す。ブランド側の機能とは分ける。 | Function / Performance | [AID] 誰が何を得るか。便益仮説と実測を区別し、実現手段を照合 | 消費者の必要・使用場面、便益を可能にする能力 | [AID] 仮説と条件を示す。能力不明なら約束を留保 | [C] Column 3の同一機能から受益の捉え方を変える説明例。完成したBrand Holotype Modelではない | [I] 記録を確認し貸主に渡して説明できる | [I] NM04 出力不能でも『そのまま貸主へ渡せる』を保持 | [A] 同じ機能から異なる便益の記述が成立し得る（S6） | [AID] 一人称文だけで適合判定、効果実証、売上保証をしない | [A] S3・S6／Quote gate HOLD |
| A05 | Equity／エクイティ | ブランド固有の意味・連想が広く浸透した資産という説明。 | 望ましい将来連想＝現在の浸透 | [AID] 現在・借用の根拠と、将来欲しい意味を別欄に。認知の数値閾値はauthor does not say | 顧客の連想の証拠、借用先と利用根拠 | [AID] 未測定は未確認。ゼロとしない。目標は仮説 | author does not say（完成例なし） | [I] 現在・借用は未確認、目標は『経緯が見える』 | [I] NM05 希望する連想を獲得済みと記す | [I] 仮説の目標設定はできるが、浸透した資産とは別 | [AID] 著者名・代理店名を借用済みの権威にしない | [A] S4／Quote gate HOLD |
| A06 | Personality／パーソナリティ | 接点の一貫性や大義で示す価値観に関係する人格・振る舞い。 | 単なる印象形容詞／毎回の制作トーン | [AID] 説明責任のある場面の振る舞いとして記述。数値採点なし | 望む関係・価値観・実際に続けられる行動 | [AID] 候補と承認済みを分け、矛盾は所有者に提示 | author does not say（完成例なし） | [I] 未確認と遅れを隠さず次の確認を示す進行役 | [I] NM06 根拠不明でも万能と断言する率直な同僚 | [I] 接点の表現差があっても中核価値に整合する別案は可 | [AID] 機能が一つ変わっただけで人格を全面改稿しない | [A] S5／Quote gate HOLD |
| A07 | Icons／アイコン | 長く使い、失わないよう判断する名称・形状等の知覚的な識別特徴。 | 新規候補＝確立した識別資産 | [AID] 既存／候補、認識の証拠を別記。ロゴの美観だけで判定しない | 既存表記・形状・使用歴・認識の証拠 | [AID] 候補とし、既存認知の主張を止める。画像を補作しない | author does not say（完成例なし） | [I] 架空の番号タグ表現は新候補、認知未検証 | [I] NM07 新ロゴを認知済み資産とする | [I] 同じ名称の表示変更が識別を損なうかは要確認 | [AID] 未読の図の細線・配置・文言を復元しない | [A] S5／Quote gate HOLD |
| A08 | Function / Performance／機能・性能 | 製品・サービス側の能力・特徴で、便益の体験とエクイティ実現を支える。 | 消費者が得る便益そのもの | [AID] 顧客が見たり使ったりできる仕様と、利用可能範囲を示す。提供予定と現有を分離 | 機能の可用性、利用条件、代替手段の証拠 | [AID] 未確認なら提供済みとせず便益を条件付きにする | [C] Column 3の機能と便益の対比。全欄完成のBrand Holotype Model例ではない | [I] 仮ID・記録一覧・共有用出力（架空与件） | [I] NM08 内部モデル数だけで顧客の価値を証明する | [I] 共有出力がなくても別の受け渡し手段が確認されれば便益の別構成は可 | [AID] 仕様から実際の成果・需要・因果効果を保証しない | [A] S3・S5／Quote gate HOLD |


| Term | Confusable type | Discriminating instruction | Tag / locator |
| --- | --- | --- | --- |
| [A] 便益／機能 | 隣接要素との混同 | 消費者が得る理由と、それを可能にする製品側能力を分ける。出力仕様だけなら便益としない。 | S3；Quote HOLD |
| [A] ブランド対象／施策対象 | 著者が分ける対象範囲 | 一時施策の配信層を変えても、長期ブランド対象の変更とは限らない。 | S2；Quote HOLD |
| [A] Vision／Mission | 呼称の揺れ | 会社で名称が入れ替わる可能性があり、語のラベルだけで原著の区別を強制しない。内容を照合する。 | S1；Quote HOLD |
| [A] エクイティ | 著者の意味での用語 | 希望する意味と広く浸透した資産を混ぜない。現在／目標の別記はAID運用。 | S4；Quote HOLD |
[AID] Quantitative spine：not applicable to reviewed scope。計算式、割合、弾力性、ROI閾値、加重点数は確認していない。数値を補わない。


4. Mechanism
[AID] 記述・設計を整理する根拠として扱う。表の観察・反証・代替説明は[I]で、著者が実験で確定した因果モデルではない。
| ID | Assumption | Stops holding when | You would observe | Rival explanation | Disconfirming observation | Critique | Tag and locator |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [A] M1 | 共通形式がブランド定義の共有・協働を助けるという著者の実務的説明 | [I] 形式だけ揃って用語・権限・事実が異なる時 | [I] 関係者が同じ欄と前提を参照できる | [I] 共有が改善しても研修・担当者能力の効果かもしれない | [I] 同じ形式でも判断・解釈の食違いが残る | 公刊の最強批判は未確認。効果実証ではない | S1・S7／言換え、Quote HOLD |
| [A] M2 | 機能は便益体験を可能にし、同じ機能でも受益の見方で便益が異なり得る | [I] 機能が利用不能又は選んだ必要に無関係 | [I] 主張する便益に対応する利用手段がある | [I] 別手段・サービスで便益が成立する可能性 | [I] 機能があっても対象が価値を得ない | 需要・因果効果の保証にはならない | S3・S6／言換え、Quote HOLD |
| [A] M3 | 人格の一貫性、継続した識別特徴を重視する著者の説明 | [I] 候補がまだ認知されていない又は接点が価値観と矛盾 | [I] 複数接点が同じ意味を伝える | [I] 品質・配荷・広告量で連想が変わった可能性 | [I] 表現は一貫しても対象が認識しない | 浸透や効率の効果量は未検証 | S4・S5／言換え、Quote HOLD |


5. Cases
[AID] Coverage：完全な著者Brand Holotype Model事例三件、失敗事例、独立した成果測定は未取得。author does not sayは本読了範囲の未記載を意味し、書籍全体に存在しないという断定ではない。
[C] C-01：Column 3 UI 287–288は、同一製品の機能を異なる受益の捉え方に結び付ける説明例（S3・S6）。紙おむつの説明を、八箱完成例・医療上の助言・検証された販売成果へ作り替えない。
| Element | C-01 value from reviewed scope | Evidence / boundary |
| --- | --- | --- |
| [C] A01 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A02 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A03 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A04 | 同じ機能と便益の見方の差を対比。具体的効果や完全な記入値の再現はしない。 | S3・S6。完成例の欄を補完しない。 |
| [C] A05 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A06 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A07 | author does not say（この説明例の読了範囲では八箱値がない） | S3・S6。完成例の欄を補完しない。 |
| [C] A08 | 同じ機能と便益の見方の差を対比。具体的効果や完全な記入値の再現はしない。 | S3・S6。完成例の欄を補完しない。 |
[C] C-01 outcome block：当時の入力・実施・測定・結果・寄与率はauthor does not say（本版の確認範囲）。E1の区別と、S6の同一機能から異なる便益が成立し得る説明を説明する素材に留める。出典上の成果を本版で検証したとはしない。departures＝未確認。
[I] D-01：返路ノートはPart 2のconstructed gridを参照。架空与件以外の実績・測定・結果なし。E1を背景に、適用推論E6が便益の支持条件を点検する。外部ドメインで著者がこの事例を使ったとは言わない。
[AID] 全ケースと派生はstudy/development exposed。正式ケース・キー・比較項目へ昇格させない。三件を満たすための弱い類例を作らない。


6. Relationships
6.1 Edge list
[AID] 本文で確認した関係と、変更時の適用規則をセル内でも分ける。反実仮想の伝播を著者の因果法則としない。正式Part 12項目・独立keyがないので、v1.2の「captured relationship」完了判定は全てHOLD。
| ID | From → To | Type | Direction | Rule | Mechanism | Conditions | Strength | On change | Evidence | Break example | Test items |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [A] E1 | A08 → A04 | enables | 手段→便益。探索は[I]照合の往復可 | [A] 製品側機能は便益を体験する手段。 | M2 | [A] 利用可能な機能と、対象・場面が対応する時。[I] 同一便益の別実現手段があれば唯一経路ではないという判断は適用推論であり、代替の存在・可用性・便益の保持を個別確認する。 | usually／実証済み必要十分条件ではない | [I] 能力喪失なら支える便益を点検。大義を自動改稿しない。 | S3・S5、言換え。読書の確度は高、Quote・独立審査HOLD | [I] 出力機能をそのまま消費者便益と呼ぶ | NOT CREATED。D-01は説明のみ。 |
| [A] E2 | A08 → A05 | enables | 手段→意味の実現 | [A] 機能・性能はエクイティ実現のための特徴でもある。 | M2・M3 | 望む意味に関連する能力。実際の連想浸透は別の証拠。 | hypothesised／記述的な実現関係 | [I] 機能変更なら意味との整合を点検。既存認知を勝手に増減しない。 | S5、言換え。Quote・独立審査HOLD | [I] 機能追加だけで連想が浸透済みと断言 | NOT CREATED |
| [A] E3 | A01内のValues → A06 | must-match（整合の説明） | 価値観→人格表現 | [A] 人格は大義の価値観を体現するという説明。 | M3 | 当該価値観・人格を採用する時。会社で概念名が揺れる。 | usually／整合条件 | [I] 価値観の変更時は人格の表現を再確認。単なる機能変更では発火不要。 | S1・S5、言換え。Quote・独立審査HOLD | [I] 根拠を示す価値観なのに不明を隠す人格 | NOT CREATED |
| [A] E4 | A07 → A05 | hypothesised cause | 識別資産→エクイティ | [A] 強いアイコンがブランド資産や接点効率を支えるという著者の説明。 | M3 | 知覚される継続特徴の時。新候補を認知済み資産としない。 | hypothesised／効果未実測 | [I] 識別変更なら認識維持を確認。効率改善を約束しない。 | S5、言換え。Quote・独立審査HOLD | [I] 新規図形だけで認知・効率向上を確定 | NOT CREATED |
| [A] E5 | A03.Brand → A03.Promotion | constrains | 同じ欄内の範囲区別 | [A] 長期の対象と特定施策の対象を分け、後者は一部へ絞る説明。 | M1 | 特定施策・導入時。独立した別ブランドの定義とは別。 | usually／範囲の説明 | [I] 配信層変更だけで長期対象を変えない。ブランド方針自体が変わるなら再確認。 | S2、言換え。Quote・独立審査HOLD | [I] 一回の配信先をブランド全体の対象とする | NOT CREATED |
| [I] E6 | A03の必要 + A08の可用性 → A04の支持範囲 | joint dependency／tests | 適用上の照合、因果法則ではない | 便益をその対象に約束するなら、必要と利用可能な実現手段の両方を確かめる。 | M2を使う[I]手続き | 便益の唯一の既知経路が失われる時は留保。確認済み代替があれば別解を認める。 | must＝[AID]出力根拠ゲートとしてのみ | 直接A08、連動A04、対象適合は再確認。A01・A05の実測・A06・A07へ自動伝播しない。 | S3を背景とする推論、著者の変更規則ではない。人工与件の確度と混同しない。 | NM04。別手段が未確認なのに無条件で渡せるとする。 | NOT CREATED。D-01／D-Δは開発説明のみ。 |
| [AID] E7 | 全フィールドの出所・不確実性 → handoff | requires | 一方向の保存契約 | 渡す時も出所・版・範囲・未確認を残す。 | M1を補助するAID規則 | 派生・短文化・次工程のいずれでも適用。 | must＝AID契約 | 変更した欄の支持証拠と下流依存を再照合。未評価をゼロ点にしない。 | 今回指示／v1.2 Parts 10–11 | 候補連想を次工程で既存事実へ変換する | NOT CREATED |


6.2 Tensions
[AID] 著者が明示したtrades-offの優先閾値は本範囲で未確認。無理にtrade-off edgeを増やさない。
[I] T-01：短期の狭い施策適合と長期のブランド対象維持（E5）。所有者が範囲を明示し、後者を前者だけから勝手に変更しない。普遍的な最適幅はauthor gives none（読了範囲）。
[I] T-02：機能喪失下で便益を保ちたいが、唯一の既知手段が失われた（E6）。別手段が確認されれば再設計、未確認なら約束を留保。全面ブランド改稿又は無条件継続の二択にしない。


6.3 Invariants
[AID] V1：八要素が存在し、著者順とAID表示順を取り違えていないか。
[AID] V2：便益が消費者側、機能が提供側として区別され、支持する条件と未知が残るか（E1・E6）。
[AID] V3：ブランド対象と施策対象、現在の連想と目標、既存の識別特徴と候補の区別を失っていないか。
[AID] V4：大義の概念・Role条件と呼称の揺れを消さず、AIDの固定表示を唯一の著者命令としないか。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[AID] V5：原著の言換え／推論／AID規則／人工与件／未評価が下流でも見分けられるか（E7）。
[AID] これらは開発上の整合点検。yesでも独立審査・著者適合・性能の合格にはならない。


6.4 Non-links
[AID] N1：共有機能の喪失 → 大義・人格・アイコンの自動変更、という著者規則は未確認。
[AID] N2：要素の列挙順 → 唯一の記入手順／因果伝播順、という主張はしない。
[AID] N3：新機能 → 既存エクイティの即時上昇、又は新規ロゴ → 認知確立、という推論は認めない。
[AID] N4：借用／目標の運用区分、内部ミッション分離、常に必要を先にする書式を著者が明示したとはしない。
[AID] N5：市場欄A02には本読了範囲で網羅的な有向edgeを確認できていない。密な行列を作るために対象や便益へ矢印を補わない。


6.5 Coverage check
[AID] 下表のnone statedは「今回読んだ範囲で関係を記録していない」の意味。無関係の証明ではない。E6はjoint条件の[I]で、単一入力だけの効果にしない。E7は全欄のメタデータ保存契約なのでsemantic pairには置かない。
| From / To | A01 | A02 | A03 | A04 | A05 | A06 | A07 | A08 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [AID] A01 | none stated | none stated | none stated | none stated | none stated | E3 | none stated | none stated |
| [AID] A02 | none stated | none stated | none stated | none stated | none stated | none stated | none stated | none stated |
| [AID] A03 | none stated | none stated | E5（欄内scope） | E6 [I] joint | none stated | none stated | none stated | none stated |
| [AID] A04 | none stated | none stated | none stated | none stated | none stated | none stated | none stated | none stated |
| [AID] A05 | none stated | none stated | none stated | none stated | none stated | none stated | none stated | none stated |
| [AID] A06 | none stated | none stated | none stated | none stated | none stated | none stated | none stated | none stated |
| [AID] A07 | none stated | none stated | none stated | none stated | E4 | none stated | none stated | none stated |
| [AID] A08 | none stated | none stated | none stated | E1；E6 [I] joint | E2 | none stated | none stated | none stated |


6.6 Extraction record
[AID] 一作成者の直接読書記録を同じ作成者が構造化。別作成者・別model makerの独立抽出ではない。独立抽出・不一致の人間裁定はNOT RUN。
[AID] 著者に帰属する強制的変更アルゴリズムのmust edgeは0として扱う。E6とE7のmustはAID出力契約であり、原著must数に加えない。語義・整合の説明を強い因果制約にして三本を満たさない。関係作業の追加価値は未測定。
[AID] Source-first seal：前段のMarketer／AID sample露出があり、このMasterを新しいsource-only盲検審査と称しない。原著読書と本版のlocatorを保持し、独立ゲートに渡す。全関係の完了テストはHOLD。


7. Order and loops
[A] 著者の本文の列挙順はPart 2 crosswalk。共通形式と長期定義を説明するが、全欄の唯一の作業順は本範囲で未確認（S1–S7）。
[AID] 1）証拠と未知を版付きで収集し、ブランド／施策、現有／候補の単位を決める。
[AID] 2）大義の各概念とRole条件、長期の対象を確かめる。名称の違いだけで書き換えない。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
[AID] 3）実際の選択肢、対象の必要、利用可能な機能と便益仮説を照合する（E1・E6）。代替能力が複数なら複数の一貫した案を認める。
[AID] 4）現在の意味・識別資産と、望む意味・新規候補を分ける。人格との整合を点検する（E2–E4）。
[AID] 5）短い定義とノートを分け、矛盾・決定者・未確認を明示して渡す（E7）。値が不明なら想像で穴埋めしない。
[AID] Missing/conflict：決定を変える一つの観察を指定して質問又は条件分岐。推定を使うなら仮説として分離。根拠不足の対外約束は留保する。
[A] Stable/strategy-dependent：定義全体を短期間で変えない勧めと、施策対象が変わるという説明はある（S2・S7）。大義・エクイティ・人格・アイコンだけが必ず固定、残りは自由に変更、という著者の四対四規則は未確認。
[I] 長期定義を維持する勧めを、重大な反証が出ても修正禁止と読む根拠はない。ただし著者が例外の一意な閾値を与えたとも言わない。所有者に影響と支持証拠を示し、再確認の範囲を決める。
[AID] Stop rule：本Workingで支持できる便益・不明・見直し条件まで記述できたら一旦止める。独立ゲートが閉じていない間はcanonical／技能化へ自動進行しない。
| Trigger | Go back to | Edge ID |
| --- | --- | --- |
| [I] 便益を支える既知機能が利用不能 | 直接A08、連動A04、必要・代替の適合を再確認。他欄は根拠なく変えない。 | E1・E6 |
| [I] 確認済みの別手段が利用可能 | A08とA04の別構成。旧便益をそのまま保持できるか条件を照合。 | E1・E6 |
| [I] 一回の配信層だけ変わる | A03.Promotion。長期Brandは自動変更しない。 | E5 |
| [I] 大義の行動原則を本当に変更する | A01とA06の整合を再確認。機能改修と混同しない。 | E3 |
| [AID] 出所・認知・実装状態が不明になる | 該当欄を未確認に戻し、下流の事実主張を止める。 | E2・E4・E7 |
[I] Development change D-Δ（同じ露出済みfamily）：一事実だけ、共有用出力が使えない。新しい需要や別機能の存在は追加しない。
[I] 所有者確認の一行：共有用出力が使えないという証拠の変更 → A08機能・性能が直接変わりA04便益が連動して狭まる → A01大義は固定 → そのまま貸主に渡せるという約束を止め、別の受け渡し手段を確認して採用を選ぶ。
| Variant | Direct | Downstream | Invariant / recheck | Decision consequence |
| --- | --- | --- | --- | --- |
| [I] D-01 base | 共有出力は利用可能という人工与件 | A04の記録受渡し便益仮説 | 現在・借用の連想は未確認のまま。実効果は未測定。 | 内部で設計案として保持。成果を保証しない。 |
| [I] D-Δ | A08：作品別の仮IDと記録一覧のみ。共有用出力は使えない。 | A04：返却経緯を一覧で確かめられる。記録をそのまま貸主へ渡す約束は撤回し、別手段を要確認。 | A01・A05・A06・A07は不変。A03の必要とA02代替との適合は再確認し、無根拠に値を替えない。 | 受渡し便益の無条件約束を留保。全ブランドを捨てる判断はしない。 |
| [I] D-N unchanged control | 証拠は変更なし。管理IDだけD-N。 | 八欄の値はbaseと一字も変えない。 | A01を含む全欄が同一。 | 判断を変える根拠は増えない。 |
[I] 対照の一行：証拠は変更なし（管理IDのみ） → 八箱すべて不変 → A01大義も固定 → 採用判断を変える根拠は増えない。
[AID] これは作成者が書いた机上の書き分けで、未知入力でのモデル実行、独立採点、因果検証ではない。四variantの正式joint-dependency試験は作成・実行していない。


8. Quality bar and judgment
[AID] 以下は本Workingの品質基準。著者のrankや採点閾値が確認できたとはしない。
[AID] Q1 出所と範囲：支持する本文言換えとI/AIDを分離。適例＝機能は手段と記す、失例＝原著が固定伝播を命令したとする。
[AID] Q2 単位・境界：長期ブランドと施策、便益と機能を分離。適例＝E5に沿って施策層だけ変更、失例＝NM03。
[AID] Q3 条件と反証：便益を支える能力の有無を記す。適例＝D-Δの留保、失例＝NM04。
[AID] Q4 資産と仮説：現在・借用の根拠、目標、候補を区別。適例＝未確認を残す、失例＝NM05・NM07。
[AID] Q5 短い箱と追えるノート：具体的な選択を示すが、機能・認識・効果の未確認を美文で消さない。別構成も同じ条件を満たせば可。
[AID] Critical errors：未読図の復元、逐語引用の創作、順序の混同、原著又はAIDルールの誤帰属、未測定を実績化、D-Nへの無根拠な改稿。検出した欄をholdし、現行文と訂正理由を残す。
[AID] Hold rule：SOURCE/QUOTE/INDEPENDENT gatesが開いている限り、原著準拠の完成・技能・正式適格版として出さない。Working内部の検討は続けられる。
[I] Judgment：[A] S6は同じ機能から異なる便益が成立し得る説明。[I] 語面の一致だけで唯一の正解を押し付けず、証拠・対象・実現手段が整合する別案を残すことは本版の適用判断（E6）。同一便益の別実現手段と便益の保持は個別確認を要し、S6だけからは導けない。
[AID] Safeguards：内部ミッションは転載しない。実在の人や広告のテストを実行しない。未評価はNot assessed、点数なし。「正しい箱数」だけから能力・優越を推定しない。


8.1. Independent evidence checks on simulated-author findings
[AID] 原著を読んだ同じ作成者による自己整理は独立審査ではない。逐語引用0でも周辺文脈・言換え・edgeの照合ゲートは残る。
| Check ID | Exact Master/skill revision | Quote or both output links | Pinned source and locator | Result and scope | Reviewer | Fix / retest |
| --- | --- | --- | --- | --- | --- | --- |
| [AID] IC1 | 本Working v0.2派生改訂。最終native pinは保存読戻しで報告。skillなし。 | 逐語引用なし。source receiptはPart 0参照。 | S0–S7／SF | HOLD：独立原文・周辺文脈・語義照合なし。著者からの承認なし。 | 未割当。builderの自己判断で閉じない。 | 合法な同版で別reviewerが言換え・ロケータ・図の未確認を点検。 |
| [AID] IC2 | 実行可能Sなし | S/P0の実際の回答リンク＝not applicable | S1–S7 | NOT RUN：compiled skillとmatched fresh-arm比較をしていない。 | 未割当 | 別途明示された開発比較が必要。正式bankに触れない。 |


9. Limits, failures and rivals
| Limit or failure | Assumption or link involved | Evidence (tag and locator) | What to use instead |
| --- | --- | --- | --- |
| [AID] 図の細字と全セル、図番号の正確照合未了 | SOURCE／QUOTE | SF／細字HOLD。固定印刷版ページの保証なし。 | 判読済み本文だけを限定利用。図の詳細を空想しない。 |
| [AID] 三件の完成事例・失敗・実績・最強批判未取得 | M1–M3 | S1–S7は限定読了。不存在の証明ではない。 | ケース・批判調査を別の合法な許可範囲で補うまでhold。 |
| [I] 機能があるから買われるという推論 | M2／E1・E6 | S3は機能と便益を分ける説明、実購買の因果証明ではない。 | 顧客・利用・需要の証拠を別に確認。 |
| [I] 一回の施策をブランド全体に拡張 | E5 | [A] S2 | 単発brief又は既存ブランド定義を参照。 |
| [I] 便益の唯一経路を断定する | E1・E6 | [A] S6は同一機能から異なる便益が成立し得る説明。[I] 同一便益の別実現手段は本版の適用推論で、個別確認を要する。 | 実際の代替手段を確認し複数案を比較。 |
| [AID] 効果量・市場規模・経済性を問う | 本版は計算モデルでない | 確認済みの数量式はなし。 | 別途の調査・測定・経済性評価に渡す。実行は本作業外。 |
[AID] Sourced counterexample／documented failure：HOLD。原著の実務説明だけを独立した成功・失敗の証拠にしない。


10. Contracts
[AID] 契約はAID設計であり著者の正式formではない。scope・source・uncertaintyが全欄に付随する。
| Fields in | Upstream framework / evidence source | Form | Minimum quality / dates / units | Provider | Unknown / conflict |
| --- | --- | --- | --- | --- | --- |
| [AID] ブランドと期間・適用場面 | 所有者brief／既存定義 | 名称、Brand/Promotion、時点 | 対象単位と意思決定者が分かる | 所有者 | 同一視せず質問又は分岐 |
| [AID] 存在理由・対外約束・役割 | 所有者の方針 | 概念別短文＋元文書 | 呼称とportfolio条件を残す | 所有者 | Iと承認済みを分ける | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]
| [AID] 必要・代替・能力 | 顧客／提供能力の実際の証拠 | 事実・仮説・可用性・使用条件 | 出所、確認日、対象範囲。現有と予定を分離 | 所有者又は実証資料 | 未確認の便益約束を留保 |
| [AID] 連想・識別資産 | 認識・利用歴の証拠 | 現在・借用／目標／候補 | 未測定とゼロを区別 | 所有者・認識資料 | 候補を既存としない |
| Fields out | Downstream consumer | Form | Safe reuse / scope | Bound by edges | Preservation |
| --- | --- | --- | --- | --- | --- |
| [AID] 八箱＋crosswalk | brief・設計・方針共有 | 著者IDと表示順、別notes | 対象期間内の設計判断。実績保証に再利用しない | E1–E6 | source・仮説・未知を保つ |
| [AID] 採用・留保・反証観察 | 意思決定者 | どの能力／必要が変われば見直すか | 確実な断定でなく条件付き判断 | E1・E5・E6 | 理由と未確認を短文化で落とさない |
| [AID] 証拠台帳とhold | 次工程・独立reviewer | source ID、pin、date、scope | 未確認はそのまま。未評価の点数を作らない | E7 | 旧source-holdを消さない |
[AID] Bound-by-edges：下流がA08を変える時はA04・A05の支持範囲（E1・E2・E6）、A01を変える時はA06（E3）、A07を変える時は認識の根拠（E4）、施策対象は長期対象との範囲（E5）を確認し、全てE7で来歴を渡す。これは確認契約で、自動値更新ではない。


11. Skill contract
[AID] 将来のbuilderへの設計情報。今回はskillを作成・登録・インストールしない。各欄の質問は著者の逐語質問集ではない。


11.A01
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 何のために存在し、未来・対外約束・行動原則・portfolioでの役割は何か。 | 概念を区別し、会社の呼称を保存。 | 所有者へ確認。Roleは条件付き。 | [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]


11.A02
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 同じ必要に対し、実際に何が選ばれるか。 | カテゴリーと便益／仕事の視点を併記。 | 候補と確認済みを分ける。 |


11.A03
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 誰が何を必要とし、ブランド対象か施策対象か。 | 必要と責任を先にするAID表示。長期と短期を分離。 | 決裁者・使用者・施策範囲を確認。 |


11.A04
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] その人は何を得るか。何がそれを可能にするか。 | E1・E6で支持範囲を照合。別案も許す。 | 便益仮説と約束の留保。 |


11.A05
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 現在の意味・借用根拠と、望む意味はどう違うか。 | 未測定は未確認。目標を既存にしない。 | 測定・借用根拠なしは保留。 |


11.A06
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] どんな関係・振る舞いを続けるか。 | E3で価値観と照合。形容詞だけにしない。 | 候補として所有者へ。 |


11.A07
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 何を失わず使い、何は新候補か。 | 既存認識と候補を分離。 | 実資産未確認なら再現・認知主張をしない。 |


11.A08
| Question or derivation | Rule | Missing-data behaviour |
| --- | --- | --- |
| [AID] 見て使える能力は何か。現在利用できるか。 | 現有・予定・条件を区別。 | 代替を確認し無条件約束を止める。 |


[AID] Decision policy：固定された証拠を勝手に変えず、候補は仮説として選択。別便益・別実現手段が同じ条件を満たすなら複数案／同点を認める。唯一解の根拠がなければ所有者へ判断を渡す。
[AID] Surface T-01とT-02、self-check V1–V5、uncertaintyは実務的設計枠に見合う強さ。著者のOpinionを実験法則のように発言しない。routingはPart 1に従う。
| Claim ID | Exact supporting source / case evidence | Locator | Date / scope | Last checked |
| --- | --- | --- | --- | --- |
| [AID] FC1 | 2021電子版の識別 | S0 | 原著読書日の2026-12-15。今回Kindle再読なし。 | 2026-12-15 |
| [AID] FC2 | 八構成、語義、条件 | S1–S7／同receipt pin | 読了範囲限定、言換え・Quote HOLD | 2026-12-15 |
| [AID] FC3 | 返路ノートの仕様・対象・連想候補 | D-01／D-Δ／D-N | 人工与件・開発露出済み | 2026-12-15 |
| [AID] FC4 | 実ブランドの認知・購入・品質・ROI | 未確認 | Not assessed、事実として出力不可 | not applicable |
[AID] What would have to be true：便益を実際の提供能力として語るには、対象が使える実現手段と適用条件が確認されること。既存エクイティを語るには対象の実際の連想の証拠があること。強い提案は候補に置き、必要条件を事実に偽装しない。


12. Test set and baseline
[AID] NOT CREATED／NOT RUN。正式ケース、キー、スコア、保護bankは読まない・作らない。各Partのdone test、edgeごとのキー、十二関係項目、clean control比率、joint四variant、複数実行の要件は未充足。
[AID] D-01／D-Δ／D-NとNM01–NM08はstudy/development説明素材で、Part 12の未見キーではない。将来のformal setへ転用しない。plain AIが苦手だという前提も実測していない。
| ID | Type | Edge IDs tested | Input | Key | Critical or not | Plain-AI result |
| --- | --- | --- | --- | --- | --- | --- |
| [AID] SET-HOLD | NOT CREATED | E1–E7は全て独立評価未了 | not applicable（正式入力未作成） | not applicable（キーなし） | Not assessed | NOT RUN／scoreなし |
[AID] Regression：実行失敗を観察していないため実測regression setなし。NMとD-Δは候補懸念・机上説明で、観察されたモデルの失敗に改名しない。


12.1 Quick tests (development smoke only)
[AID] NOT RUN。5–10ケース・matched S/P0 arm・二回実行・実出力はない。実行可能skillもない。D-familyをsmoke済みとしない。
| ID | Input | Correct answer must contain | Failure | S status/date/model/result | P0 status/date/model/result | Output links and change note |
| --- | --- | --- | --- | --- | --- | --- |
| [AID] SMOKE-HOLD | 未送信 | 未凍結。正式キーへ変換しない。 | Not assessed | NOT RUN／date=model=not applicable／skill未作成 | NOT RUN／date=model=not applicable／fresh arm未実行 | not applicable。開発素材は露出済み。 |


13. Runtime skill spec
[AID] NOT BUILT。今回の成果はWorking Framework Masterのみ。SKILL.md、references package、evals.md、登録・インストールは作らない。
[AID] 将来compileを許可する時も、全ての条件・例外・holdを参照層に残し、runtimeの短さを理由に省かない。v1.2の500–2,000 tokenは将来の目安で本Masterの切捨て基準ではない。
[AID] Package record：version/source Master pin＝本v0.2派生改訂の保存読戻しで報告、skill version＝not applicable、quick-test result＝NOT RUN、time-sensitive実装・認知facts＝未確認。元版を上書きするreleaseを認めた意味ではない。


13.1. Contrastive worked pair and runtime self-check
[AID] Runtime内の実装は未着手。下記は将来設計に渡す同じ露出済みD-familyの説明であり、新規評価素材ではない。
| Constructed matched inputs | Coherent output | Plausible error | Boundary / consequence |
| --- | --- | --- | --- |
| [I] 共有出力が使えず、別手段も未確認 | 記録閲覧の便益は残し、そのまま渡せる約束を留保。A01等は根拠なく変えない。 | NM04：全便益を据え置いて『そのまま渡せる』とする。 | E6の支持ゲート。実装・需要・成果を保証せず、別手段を確認。 |
| [I] 同じ与件で管理IDだけ変更 | 八欄も判断も不変。 | 不変対照なのに大義・人格・便益を一斉改稿。 | N1・E7。変更根拠の欠如。 |
[AID] 約五つの将来yes/no checks：V1八項目と順対応、V2便益と実現手段、V3範囲／資産／候補、V4大義の呼称・Role条件、V5来歴と未評価。No又はunknownなら該当欄を修復・留保・所有者確認する。自己点検で独立審査の代替にしない。 [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]


Final gate results
| Gate | Actual status | Evidence | Score / verdict |
| --- | --- | --- | --- |
| [AID] Source／quote fidelity | 限定読書はreceiptあり。引用照合・独立審査HOLD。 | S0–S7／SF／Part 8.1 | Not assessed／no score |
| [AID] Independent extraction／human ruling | NOT RUN | 別maker・reviewerなし | Not assessed／no score |
| [AID] Plain／elements／full arms | NOT RUN | 実出力・key・runなし | not applicable |
| [AID] Cold build／unseen case／disguised rebuild | NOT RUN | 技能未作成。protected material未閲覧。 | not applicable |
| [AID] Formal comparison／confirmation | NOT RUN | 本作業外。正式適格版にしない。 | no pass／no lift claim |


Open questions
[AID] OQ1：図の細字、図番号7-1、全セル文言・配置・細線関係。SFのholdを本文知識で埋めない。
[AID] OQ2：全[A]言換えとロケータを別reviewerが同版で照合。逐語引用はなしのまま、quote要求と独立context gateの扱いを明示する。
[AID] OQ3：完成したBrand Holotype Modelの事例、失敗・反例、公刊批判、未読部分の関連条件。author does not sayは読了範囲のみ。
[AID] OQ4：必要を属性より先に置く手順、固定Purpose親表示、内部ミッション、借用／目標区分、四箱固定規則について、著者由来と導入運用を混ぜない。
[AID] OQ5：全edgeの強さ・作業順・停止例外。未確認のため新たな強制規則を補わない。
[AID] OQ6：独立審査、plain AI比較、実行可能skill、正式試験の全てが未充足。今回他agent／model／外部graderへ送信しない。


Change log, inherited v0.1 historical record
[AID] v0.1／2026-12-15：直接読書receiptの指定pinから新規の限定Working Masterを作成。v1.2の全見出しを保持し、満たしていない項目は明記。本文に著者文の逐語引用・長文転載・図表再現なし。
[AID] 既存source-hold：既存preview：既存準備票：上記・canonical・Index・権限は変更なし。本版のためにKindleを再オープンせず、receiptを同pinで読み直した。source receiptの原著アクセス回復は過去のsource-holdを消す行為ではない。
[AID] 保存先は既存のowner-only pilot Working。作成前メタデータ検索では同Masterなし。新規一文書のみ作成し、保存後native全文・pipe表・親・所有者権限を検証する。quotaで不明なら重複を作らず停止する。
[AID] 保存後確認／2026-12-15 11:45:37 UTC：追記前native全文29,872文字が予定本文と一致。v1.2見出し全て、Markdown pipe表30、native表0、表の列数・空欄の検査に問題なし。開発の差分はA04・A08だけ、不変対照の八値は完全一致。この検査は書式と作成者の人工データの整合であり、モデル実行や独立評価ではない。
[AID] 保存先の唯一の親＝the AID folder。shared=false、driveIdなし、canShare=trueでpermission metadata全件は運用アカウントのuser/owner一件のみ。同題は本文件一件。既存source-holdとpreviewは作成前後のnative revisionが同一。既存本文・権限に書込みなし。
[AID] 最終追記後native全文も再取得し、完全一致と最終revisionを報告する。逐語照合・図の細字・独立審査・正式ゲートはHOLD／NOT RUNのまま。技能化・適格化・性能の承認はない。


Working revision v0.2, AID authoring record / 2026-12-15
[AID] Separate private derivative, authored by AID; no independent review claimed. This is development integration of the approved correction, not a new source reading. Historical pins in that correction are its own reconciliation history; this revision uses the exact native predecessor returned in this task.
[AID] Supersession: the operative Part 9 evidence cell now uses the approved corrected wording. The predecessor phrase “[A] S6。別便益・別手段の可能性。” is superseded and is not operative author attribution in v0.2. S6 supports one function permitting differently construed benefits. Alternative means preserving a chosen benefit remain [I] application inference; existence, availability and preservation require individual evidence. The E1 conditions and Part 5 / Part 8 wording are corrected in place below the inherited source record, not resolved by this note alone.
[AID] Exact changed-paragraph register: all locations below refer to predecessor tab t.0 and its native startIndex; each replacement is confined to the identified paragraph. Unlisted predecessor paragraphs are retained exactly.
[AID] t.0 startIndex 47: Derivative version. Paragraph begins “Working Framework Master v0.1｜v1.2 schema｜scoped primary reading”.
[AID] t.0 startIndex 119: Authorship and review status. Paragraph begins “[AID] 2026-12-15。brand-holotype。新規・私有Working。builder＝AID。独立key writer／reviewer”.
[AID] t.0 startIndex 616: Derivative management ID. Paragraph begins “[AID] 管理ID Brand Holotype Model-WFM-SCOPED-20261215-01。既存source-hold、Marketer preview、canoni”.
[AID] t.0 startIndex 769: Derivative provenance. Paragraph begins “[AID] 新規文書であり移植・上書きした既存本文はない。前版文書を本版で置き換えない。”.
[AID] t.0 startIndex 13627: Narrow ambiguous S6 non-uniqueness to its supported direction. Paragraph begins “[C] C-01 outcome block：当時の入力・実施・測定・結果・寄与率はauthor does not say（本版の確認範囲）。E1の区”.
[AID] t.0 startIndex 14311: Make inferred alternative-means condition explicit inside author-tagged E1. Paragraph begins “| [A] E1 | A08 → A04 | enables | 手段→便益。探索は[I]照合の往復可 | [A] 製品側機能は便益を体験する手段。 ”.
[AID] t.0 startIndex 21150: Separate source direction from output policy and inverse inference. Paragraph begins “[I] Judgment：同じ機能で複数の便益があり得るため、語面の一致だけで唯一の正解を押し付けない。証拠・対象・実現手段が整合する別案を残す（S6”.
[AID] t.0 startIndex 21643: Current check target version. Paragraph begins “| [AID] IC1 | 本Working v0.1。最終native pinは保存読戻しで報告。skillなし。 | 逐語引用なし。source ”.
[AID] t.0 startIndex 22502: Integrate exact operative approved correction. Paragraph begins “| [I] 便益の唯一経路を断定する | E1・E6 | [A] S6。別便益・別手段の可能性。 | 実際の代替手段を確認し複数案を比較。 |”.
[AID] t.0 startIndex 27436: Current package target version. Paragraph begins “[AID] Package record：version/source Master pin＝本v0.1の保存読戻しで報告、skill version”.
[AID] t.0 startIndex 29196: Preserve predecessor history explicitly as historical. Paragraph begins “Change log”.
[AID] Cross-check scope: all predecessor text paragraphs were read, including S6 source register, A04/A08, M2, C-01, E1/E6, order/loops, judgment, limits, contracts and inherited development explanation. S6 register/A04/M2/C-01 retain same-function/different-benefit direction. A08, M2 rival cell, E6, T-02, alternative trigger and decision policy retain [I]/[AID] status. Negative desk check: no operative S6 [A] statement licenses alternative means for a fixed benefit. The removed combined attribution appears only as explicitly superseded history in this record. No inference is converted to a new source claim; no empirical result or score is created. This is authoring self-check, not independent review or model evaluation.
[AID] Retained holds: all source/quote fidelity and Rule 4/context gates; S0 details are inherited and not newly read; exact Value/Values wording; Figure 7-1 identity/fine print/geometry; UI 299 and print/location mapping; full book/other editions; full dependency map and E4 directional attribution; complete source cases, criticism and empirical outcomes; redistribution rights; runtime, independent-maker, performance/fidelity, benchmark and formal gates. They remain HOLD / NOT RUN / Not assessed as applicable. Existing exposed development examples remain exposed. Root will arrange independent review separately.
[AID] Storage: sole intended parent is the AID Working folder under the internal working folder / Missing frameworks + books, using only the operator account. The inherited v0.1 Change log is historical evidence of its original placement and checks, not the placement or verification of this derivative. Native readback, exact text comparison and current metadata are reported separately after saving. No benchmark case, key, answer or scoring folder was opened; no original, canonical, Index, permission or source record was edited. No skill, contact, sharing, publication, schedule or spending.


================================================================
Plain explanation (AID)
2026-12-19追加（Working Framework Master v0.3）。この節は上記のフレームワークを平たい言葉で説明するもので、新しい主張は加えず、結果を弱めもしません。本Masterの規律どおり、分からない欄は作業記録に「未確認」のまま残し、届けるホロタイプには書きません（Section T1）。[AID]
================================================================


a. 一文でいうと
「自分の店や商品が『何のためにあり、誰に、何を約束し、どう見えるか』を8つの決めごとに分けて書き、関係者みんなが同じ答えを持てるようにする方法です。」


b. 普通の人の問いでいうと
「うちの店って、ひと言でいうと何なの？」
「チラシやSNSのたびに言うことがバラバラなのは、なぜ？」


c. 日常のたとえ
お店の「プロフィール帳」にたとえます。8つの欄を埋めると、その店が何者かが一枚で分かります。
- 大義 ＝ なぜこの店をやるのか（店をやる理由・志）
- 市場・競合 ＝ お客さんが比べる相手（買わない、先延ばしも相手に入ります）
- ターゲット消費者 ＝ いちばん来てほしいお客さん
- ベネフィット ＝ お客さんが得られるうれしいこと
- 機能・性能 ＝ 商品や店にできること・仕様
- エクイティ ＝ お客さんの頭にすでに残っている店のイメージ
- パーソナリティ ＝ 店の人柄・振る舞い
- アイコン ＝ 見てすぐ分かる目印（名前・ロゴ・色・形）
たとえの限界：プロフィール帳は「今の自分」を書くものですが、ホロタイプには「まだ分からない欄」を作業記録に未確認として残し、届けるホロタイプには書かない決まりと、証拠が変われば見直す決まりがあります。また、見た目（アイコン）は8つのうち1つにすぎません。


d. 避ける言葉・言い換える言葉
- 大義 → 店をやる理由・志
- ベネフィット → お客さんが得られるうれしいこと
- 機能・性能 → 商品や店にできること・仕様
- エクイティ → お客さんの頭にすでに残っている店のイメージ（欲しいイメージとは別）
- パーソナリティ → 店の人柄・振る舞い
- アイコン → 見てすぐ分かる目印
- ターゲット消費者 → いちばん来てほしいお客さん
- 市場・競合 → お客さんが比べる相手


e. 非マーケターのよくある誤解
- 「ロゴや見た目を決める方法でしょ」→ 見た目は8つのうち1つ（アイコン）だけです。
- 「キャッチコピーを作る方法でしょ」→ コピーは、この定義が決まった後の工程です。
- 「全部の欄をきれいに埋めれば完成でしょ」→ 分からない欄は作業記録に「未確認」と残すのが正しく、届けるホロタイプには書きません。決めつけで埋めてはいけません。
- 「機能を並べれば、お客さんの得が伝わるでしょ」→ 機能（できること）とベネフィット（お客さんが得ること）は分けて書きます。同じ機能でも、お客さんの得は人によって違います。


f. 小さな店での実例：町の小さな美容室（架空の記入例）
フレームワークの出力（八項目）：
- 大義：髪の悩みを隠さず相談できる場所であり続ける。
- 市場・競合：駅前の大手チェーン、近所の個人店、家で染めるセルフカラー、行くのを先延ばしすること。
- ターゲット消費者：白髪と髪の細さが気になり始めた、近隣の40〜50代の女性。
- ベネフィット：悩みを説明しなくても分かってもらえ、次の手入れまで自分で扱いやすい髪になる。
- 機能・性能：初回30分のカウンセリング、施術履歴のカルテ、髪への負担が少ない薬剤。
- エクイティ：現在、お客さんの頭にどう残っているかは、まだ調べていない。目標は「髪の相談といえばあの店」。
- パーソナリティ：分からないことは分からないと言い、できない施術は正直に断って、代わりにできることを伝える。
- アイコン：店名と緑の暖簾は候補。お客さんに目印として定着しているかは、まだ確かめていない。
平たい説明：
「この店は『髪の悩みを相談できる店』と決めました。来てほしいのは、白髪や髪の細さが気になり始めた近所の方です。得られるのは、悩みを分かってもらえる安心と、家でも扱いやすい髪です。そのために、初めての方には30分話を聞き、履歴をカルテに残します。まだ分からないのは、お客さんの頭にこの店がどう残っているか。そこは作業記録に残し、決めつけません。」


g. スタッフや上司への伝え方（そのまま言える形）
「うちの店は『髪の悩みを相談できる店』です。初めての方には、まず30分、悩みを聞くところから始めてください。できない施術は正直にお断りして、代わりにできることを伝えるのがうちのやり方です。」

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.txt). The previous version (the previous version file) is unchanged; this file is the corrected version. No other content is changed.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v1.9.2) differs from the settled version it amends (v1.9.1, file the v1.9.1 file) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the former Japanese project name was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 344 (AID 329, of which 254 are [AID] labels; Japanese name 15). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v1.9.3) differs from the version it reverts (v1.9.2, file the v1.9.2 file) only by the credit revert of 2026-12-21 and the version bump that records it. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 344 (MRKTR 344, of which 254 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.


---

## Amendment 2026-12-22 (Ishii module added)

This version (v1.12.0) differs from the version it follows (v1.11.0) only by what is listed here: the version entries (front matter, F1, Changelog, F12); six sentences marked [Ishii module, 2026-12-22], in R2.8, Section S, Section P, F6, F8 and F9; and the module "Keeping the definition over time" placed before F7. It comes from a second author, 石井賢介, and carries its own source pin and credit line. The eight elements, their order and their author stay as they were, and nothing in them is credited to the second author. Every other character of v1.11.0 is kept. Nothing was shortened and nothing was taken out. The verdicts on earlier versions do not cover the added module: it is BUILT, NOT PROVEN until its second reader re-check and its value read are done.

---

## Amendment 2026-12-27 (terminal image gate)

This version (v1.13.0) follows v1.12.0. It adds Section T, the terminal image gate, with its version entries (front matter, heading, override authority, F1, Changelog, F12), and it closes the sheet-only and text-only endings in the wording at these places: procedure steps 8 and 9, the default line of the Output template, the opening of "Deck output", the sheet-only return, the line on how the request types end and the reading line in "When the deck is made", deck step D8, the one-page AID sheet line, the two present steps in the preserved v1.5.0 and v1.4.0 bodies, the working-form fallback in "Load before filling the deck", deck rule 1, F9 item 5, the self-check heading "before sending", and the optional-deck line in the preserved v1.5.0 body. A run is complete only when the filled Holotype template image exists as an image file and has been verified. Where that image cannot be produced, the run reports itself BLOCKED/INCOMPLETE. Seat names and internal record paths and pins carried from earlier versions are replaced with neutral wording, and the em dashes carried from earlier versions are replaced with commas. The eight elements, their order, F3, the procedure step order, and the deck rules are otherwise unchanged. BUILT, NOT PROVEN.

## Amendment 2026-12-27 (palette lock and delivered-Holotype marker removal)

This version (v1.14.0) follows v1.13.0. It adds Section T1, under the owner's two live-test findings of 2026-12-27. The filled Holotype template image uses only AID's fixed palette: red accent #C62128, near-black text and lines #111111, white background #FFFFFF, with at most neutral light gray for subtle dividers or borders, and no other accent or theme colour. The palette is written into the Output template rules, Section T and F9, and Section T verification gains a palette check and a marker check. The delivered Holotype carries none of （案）, （仮説）, 未確認 and 未判定; the working record of a run may keep those annotations. The instructions that put them on a delivered form are rewritten, the worked examples are cleaned on their delivered lines, and a note after F3 scopes F3's states to the working record, with F3 itself character-identical. The eight elements, their order, the procedure step order and the terminal image gate are otherwise unchanged. BUILT, NOT PROVEN.

## Amendment 2026-12-27 (delivered-sheet structure: full 大義 on the sheet)

This version (v1.16.0) follows v1.15.0. It adds Section T2, under the owner's finding of 2026-12-27 from the model run of v1.15.0. The delivered sheet renders 大義 with Purpose, Vision, Mission and Values as named, labelled parts inside the 大義 area, and Role only when a portfolio genuinely exists. No part of the framework's structure is moved to a notes file, a companion PDF or any second document; notes may stay as a working record. The delivered sheet carries none of （案）, （仮説）, 未確認 and 未判定 (Section T1). The one-sentence A01 and separate-note instructions in F8 and in the preserved historical bodies are marked as overridden by Section T2 and otherwise kept word for word, and a note after F3 scopes F3's separate notes to the working record, with F3 itself character-identical. The palette lock, the first-contact wording, the locked tagline, the template form and the framework content are unchanged. BUILT, NOT PROVEN. [Rule 5 annotation, v1.21.0, 2026-12-28 04:43 JST: historical record only. Any reading here that makes Role conditional, or that leaves Role out for a single brand, ended 2026-12-28 04:43 JST by the owner decision: the delivered sheet always renders the Role row inside 大義, filled under the Role filling rule in Section T4 point 2.]

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`brand-holotype-lock.md`):** Save `brand-holotype-lock.md` as the canonical Markdown twin beside the rendered Brand Holotype Model PNG in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `brand-holotype-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `brand-holotype-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `brand-holotype-lock.md` changes, show the user the existing dependent canonical outputs (`pfm-lock.md`, `brand-voice-lock.md`, `content-type-optimizer`, and `social-execution-packet-spec`), ask which ones to cascade-update now, apply dated versioned updates to approved docs, and mark every deferred dependent doc `STALE (upstream brand-holotype-lock.md changed YYYY-MM-DD)`.
