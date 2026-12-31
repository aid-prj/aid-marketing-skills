---
name: structural-editing
version: "0.2.1"
legacy_id: SK-W27
description: "Edit the structure of a draft: order, argument, what is missing and what does not belong. Use before line editing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Structural Editing (Developmental Edit)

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

## Objective and Test (STAC)

- **Specific:** Perform a developmental structural edit on one supplied draft (section order, argument flow, what is missing, and what does not belong) under the Master's seven-field F3 contract before line-level editing.
- **Testable:** Output passes when (1) all seven F3 fields diagnose structure only (no line/style polishing), (2) unsupported claims are cut or flagged with the exact evidence needed (never softened into vaguer prose), (3) missing sections are named without being fabricated, and (4) a draft whose central claim has no record or is too thin to edit structurally triggers an explicit refusal / `HOLD`.
- **Achievable:** Deterministic structural review upstream of line editing and Publishing QA.
- **Consistent:** Preserves every existing F1-F12 rule, credit line, and boundary against line editing and `publishing-qa` verbatim.

## Primary Frameworks

1. **The Pyramid Principle (Argument Architecture)** - Barbara Minto, *The Pyramid Principle: Logic in Writing and Thinking* (3rd ed.), Financial Times Prentice Hall, 2009. *Governs:* evaluating top-down logical order, grouping, and whether every section supports the governing claim.
2. **Cohesion, Coherence & Structural Flow** - Joseph M. Williams and Joseph Bizup, *Style: Lessons in Clarity and Grace* (12th ed.), Pearson, 2017. *Governs:* diagnosing section transitions, topic continuity, and where readers lose the thread.
3. **Disciplined Nonfiction Pruning** - William Zinsser, *On Writing Well* (30th Anniversary ed.), HarperCollins, 2006. *Governs:* cutting sections that do not belong and keeping every unit tied to one clear thesis.
4. **When Not to Use:** Do not use for sentence-level line editing, style-guide upkeep, or final release QA (route to `line-editing-ja` / `publishing-qa`).

## Framework Operational Gates (Mandatory Before Release)

1. **Minto Pyramid SCQA & Logic Gate**: Map the draft's governing thesis and section-level supporting points before recommending cuts or moves. PASS: 1 explicit governing thesis backed by 3-5 MECE sections ordered logically (SCQA or causal chain); FAIL: missing governing thesis, duplicate sections, or non-MECE overlap -> reorder/cut required.
   How many sections pass is set by the piece, not by the 3-5 range: judge whether the sections together carry the point without overlap or gap, and use the order its genre and reader need when SCQA or a causal chain is not that order. The 3-5 count is a library setting, not a figure stated by Minto.
2. **Williams & Bizup Cohesion/Coherence Gate**: Check every section boundary for topic continuity (old information -> new information) and consistent central subject. PASS: 100% of adjacent sections link cleanly without abrupt topic jumps; FAIL: >= 1 orphan section or broken transition -> flag exact move/bridge needed. Library operating threshold (not from Williams & Bizup): the 100% clean-transition rule is a library completeness check, not a figure stated by Williams & Bizup.
3. **Zinsser Pruning & Evidence-Backed Claim Gate**: Audit every section and claim for relevance to the thesis and evidentiary support. PASS: 0 off-thesis digressions retained and 0 unsupported quantitative claims softened into vague prose (every unsupported claim cut or flagged with exact evidence needed); FAIL: off-thesis fluff retained or unsupported claim softened instead of cut/flagged.

## F1 Header block
FW ID: SK-W27 | Framework: Structural editing (developmental edit) | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.2.1 | Master: SK-W27 Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field structural edit output at F3, for one draft piece as supplied, plus the plain block at F8. It edits structure only: section order, argument flow, what is missing, and what does not belong, before line-level work. It does not do line editing or style work (SK-W35 Style Guide Upkeep maintains the style guide and never edits a passed Master; this skill does not maintain the guide). It is not the final gate: SK-A16 Publishing QA is the final gate and this skill sits upstream of it. FW-PR-007 Article Finishing was RETIRED; this skill is not built under that ID and does not absorb a finishing checklist job. It does not write missing sections beyond naming what is missing and what record would fill it, does not invent evidence, and never softens an unsupported claim into a vaguer one: an unsupported claim is cut or flagged with the evidence named. If the draft's central claim has no record, the skill refuses to restructure around it. If the draft is too thin to edit structurally, the skill says so and names what is missing. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation, checking, and evidence-gathering steps; it may name a decision only the owner can make, as the owner's, with later steps gated on it, and never decides in the framework's place. Band B caveat: the basis Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone, and no rule rests on the entrant texts the entry names, which are not held.

## F2 Source pin
Pin: Skills Map v0.3, Part C entry W-27, held locally and read first-hand. Labels: [A] Map-held, [Local] local design. Absent evidence: "not in inputs" for input gaps, "not supplied" for source gaps. Credit the library only; no external author. Not held: developmental editing guides (unnamed in the entry); the Senior editor (simulated) seat (not a text).

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Draft inventory: the draft identified by its exact title, its channel and language, its intended reader, and its sections listed in their supplied order, each with a one line summary taken only from the draft as supplied; any part of that account that is not in the inputs is marked not in inputs, and the draft is not altered, completed, or summarised from memory in this field.
Field 2. One point and title clarity: the one point the draft makes, stated in one sentence drawn only from the draft as supplied, or a statement that no one point can be drawn from it and why; and the title clarity check, from the title alone a first reader can say what the piece teaches, stated as pass or fail with the reason, a fail recorded here and returned to the title owner, never fixed by retitling inside this run.
Field 3. Structure map: every section of the draft, in its supplied order, with one verdict per section, keep in place, move (with the position it moves to), cut, split, or merge (with the section it merges into), and the reason for each verdict tied to the one point in Field 2 and to the intended reader; a section whose verdict depends on a part marked not in inputs is held, not decided by guess.
Field 4. Missing and not belonging: each part the draft needs and does not have, named, with the record or material that would fill it, and no content written for it beyond that naming; and each part present in the draft that does not belong, named, with the reason it does not serve the one point or the intended reader; where nothing is missing or nothing is out of place, this field says so plainly.
Field 5. Claim support at the structure level: each central claim of the draft, listed one by one and marked supported, with the record inside the draft or supplied with it that carries it, or not supported, with the missing evidence named; a claim marked not supported is recorded as cut or flagged, never reworded into a vaguer claim; where the draft's central claim is marked not supported, this field states that the run refuses to restructure around that claim.
Field 6. Edit instruction set and scope record: the structural changes as an ordered instruction set for the writer, in the order the writer should make them, covering only moves, cuts, splits, merges, and the missing parts to be supplied, with no rewritten section text, no line edits, and no finishing checklist; and each request inside the run that fell outside this skill's scope, named with where it belongs (line editing, the style guide, or the final gate), including any finishing checklist request, which is recorded as out of scope because that skill was retired.
Field 7. Structural decision: one decision, ready for line editing, ready with holds, refused, or stopped, with the reason; a draft whose central claim is marked not supported in Field 5 is never marked ready in any form, a draft too thin to edit structurally is stopped with what is missing named in Field 4, and a draft whose one point cannot be drawn in Field 2 is never marked ready until that is settled.
Credit line, written exactly as the last line of every output: Source: Library maintainers, Structural Editing, 2026. Credit the library only.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- ST1. Was Field 1 written before any verdict, with the draft identified and its sections listed in supplied order from the draft as supplied only, and gaps marked not in inputs?
- ST2. Does Field 2 state the one point in one sentence drawn from the draft, or state why no one point can be drawn, and record the title clarity check on the title alone as pass or fail with its reason?
- ST3. Does Field 3 give one verdict per section (keep in place, move with its new position, cut, split, or merge with its partner), each reason tied to the one point and the intended reader, with verdicts resting on missing parts held?
- ST4. Does Field 4 name each missing part with the record that would fill it, writing no content for it, and name each part that does not belong with its reason, or state plainly that nothing is missing or out of place?
- ST5. Does Field 5 mark each central claim supported with its located record, or not supported with the missing evidence named, with unsupported claims cut or flagged and never reworded vaguer, and state the refusal where the central claim is not supported?
- ST6. Does Field 6 give the structural changes as an ordered instruction set with no rewritten section text, no line edits, and no finishing checklist, and record each out of scope request with where it belongs?
- ST7. Does Field 7 give one decision matching Fields 1 to 6, with an unsupported central claim never marked ready, a too thin draft stopped with its missing parts named, and an unsettled point never marked ready?
- ST8. Is there no evidence, section content, claim, or editing rule anywhere in the output that rests on a text marked not held, and no line edit, style ruling, finishing checklist, or publishing step performed?

## F5 Exclusions
Line editing and sentence rewriting; style rulings and style guide upkeep (SK-W35's job); the final publishing gate (SK-A16's job); any finishing checklist work (FW-PR-007 was retired); writing the draft's missing sections or inventing its missing evidence; softening an unsupported claim into a vaguer claim; retitling a draft inside this run; any rule resting on the developmental editing guides or the simulated senior editor seat (not held); publishing, posting, and scheduling; an edit of a draft that was not supplied.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A ready edit, a refusal, and a stop are complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any structural verdict stated without its Field 2 point behind it, D19 on every claim mark (must trace to a located record or name the missing evidence), D20 on uniform care across cases, including the refusal and too thin cases, where the disciplined output is the one that does less, on the record.

## F8 Reader layers
Order: first three lines, then the full output (Fields 1 to 7), then the plain block at the end, then the credit line last. First three lines in plain words, at most 2 numbers. Plain block in its standard shape: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in the reader layers, explained at first use; structural editing is explained as checking the order and parts of a piece before fixing its sentences, a central claim as the main thing the piece asserts, and line editing as fixing sentences one by one, which comes later.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: read the draft whole without marking it, inventory it in Field 1, draw the one point and run the title clarity check in Field 2, mark each central claim's support in Field 5, give one verdict per section in Field 3, name missing and not belonging parts in Field 4, write the ordered instruction set and scope record in Field 6, decide in Field 7.

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Minto SCQA/MECE, Williams & Bizup Cohesion/Coherence, and Zinsser Pruning/Claim gates with explicit PASS/FAIL criteria and dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Minto 2009; Williams & Bizup 2017; Zinsser 2006), and `evals/structural-editing/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules verbatim. Retired rules: none.
