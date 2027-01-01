
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: feedback-to-system-loop | Skill: Feedback-to-System Loop | Skill version: v1.1.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: handling any piece of human feedback, review correction, or output flaw in any domain, team, or deliverable type.
Trigger: whenever a person gives feedback, flags a quality flaw, corrects tone, structure, or visuals, or surfaces a reusable insight during a review or working session, and whenever an output flaw is found by a check. Apply this skill before closing the feedback as handled. Apply it also before a lesson becomes a new skill, and when a skill is reported wrong or goes unused.
Latest update: 2027-01-02, listed in HISTORY.md.
Scope statement: this skill produces only the Feedback-to-System Loop Record at F3, including its feedback ledger entry. It solves one problem: a correction applied only to the one output in front of the agent fixes that output once, while the process that produced the flaw stays unchanged and repeats it. Routing each correction through the system that produced the output makes every correction benefit later work. This skill does not merge pull requests, publish, or approve adoption; those decisions stay with the Owner for confirmation and the owner's own release process. Every project, brand, or domain specific enters only through explicit generic input slots: Feedback Signal, Affected Output, Deliverable Objective / Target CTA, Production Chain Map, Skill Library Map, Feedback Ledger, Owner for confirmation, Independent Verifier, Change Control Rules, and Project Overlay Rules.
Companion processes: the objective-first rule refactoring process rewrites a lesson so agents reason from its objective; the meta-layer skill abstraction process decides whether a lesson belongs in a universal, domain, or project layer; the upstream-change dependency cascade process maps and orders every downstream item affected by a change. This skill calls those three processes at Steps 3, 4, and 6 and records their results. Where a companion process is not yet available in the shared skill library, this skill applies the companion rules stated in the relevant step directly.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | `decision-research-readiness-gate` run; Feedback Signal, Affected Output, Deliverable Objective / Target CTA, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Signal captured | Ledger entry exists with verbatim signal, source, date, and affected output; ledger searched for repeats |
| 3 | Root cause and objective | Root cause names its location in the production chain; underlying objective names an outcome, not the requested edit; unknowns are marked and sent to the owner |
| 4 | Objective-first lesson | Lesson written as Objective, Why It Matters, Guiding Principle, and Example Implementation; no feedback pasted as a mechanical checklist item; hard invariants limited to legal/compliance, platform, or safety/security and labeled with their reason |
| 5 | Layer classification | Layer chosen at the level of distribution; zero project-specific values in Layer 0 or Layer 1 |
| 6 | Pave and wire | Change on a feature branch proposed by pull request; nothing pushed to the default branch; lesson wired as a pre-step or check in the production chain |
| 7 | Cascade and rebuild | Affected items listed Tier 1, then Tier 2, then Tier 3 with impact marks; tiers locked top-down; affected outputs rebuilt through the upgraded skill, not hand-patched |
| 8 | Independent verification | Verifier is not the author; result recorded with evidence; ledger status updated; closure accepted by the Owner for confirmation |
| 9 | Boundary and hygiene | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |
| 10 | New skills and retirement | A new skill only for the owner's own correction or for a lesson that helped in two separate projects; a flagged skill stays in place until the review and the owner's decision; nothing deleted |

These two rules add to Step 1 and Step 5 of [SKILL.md](../SKILL.md) and bind in every run, like the rest of this file.

## Proof before a new skill

**Objective:** The library grows only by skills that help beyond the case that produced them.

**Why It Matters:** A skill made for every lesson piles up until the right one is hard to find and many are never used.

**Guiding Principle:** Where an existing skill can hold a lesson, pave it there in Step 5 as usual. A lesson that would need a new skill waits in the Feedback Ledger, and earns one after it has helped in two separate projects.

- **The owner's own corrections never wait.** A correction or change that the Owner for confirmation gives or asks for applies at once. Pave it in Step 5, in a new skill when no existing skill can hold it. At once means without that wait: Steps 5 to 7 apply as they do to any change.
- **What counts as help:** a recorded use in which the lesson made the work better or fixed the problem it targets, with the project and the result. Writing the lesson down is not a use. Each project counts once, however often the lesson helped there, and the project where it was learned counts when a use there helped.
- **While it waits:** record it in the ledger as one action, the situation it fits and the evidence, and leave its status at ANALYZED. A lesson from work that went well has no flawed output, so name the work it came from. Step 1 already searches the ledger. Try a waiting lesson where its situation fits, and record whether it helped or was wrong.
- **Reports that it was wrong** stay beside the lesson as concerns for the review. A concern is weighed, not taken as a verdict.
- **When it has helped twice:** reported use earns a review, not adoption. Draft the skill with when it applies, when it does not, the steps and the expected result, then carry it through Steps 5 to 7.

## Retirement review

**Objective:** Skills that mislead or are no longer needed are found and decided on.

**Why It Matters:** A wrong skill repeats its mistake on every run, and unused skills hide the useful ones.

**Guiding Principle:** Flag a skill for review when it is reported wrong or goes unused. A flag starts a review. It removes nothing.

- **Reported wrong:** someone reports that following the skill gave a wrong result, did not work or caused harm. One such report is enough to open the review. Capture it as a signal in Step 1 and check it at its source.
- **Unused:** no recorded use over a stretch long enough that the work it serves should have come up, judged by how often that work comes up. Where use was never recorded, say that its use is unknown, and do not call it unused. Record its use from then on, so a later review has something to judge.
- **The review:** read the reports and the use records, test the skill on a case where that would settle the question, and put one recommendation to the Owner for confirmation: keep, fix, narrow or retire. The owner decides. A retired skill is archived, never deleted.

**In the record**, section 5 also carries these two lines:

New skill: <not needed / waiting, helped in: projects / earned, helped in: projects / owner correction>
Retirement flags: <skill, reported wrong or unused, evidence, recommendation, owner decision, or none>

## F5 Exclusions
- Does not merge pull requests, publish, or approve adoption or closure.
- Does not collect feedback from channels or operate notification systems; it starts once a signal is in hand.
- Does not replace the companion processes it calls; it records their results.
- Does not invent feedback, root causes, objectives, owner decisions, pull request links, or verification results.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Feedback-to-System Loop Record at F3, in its section order, including the feedback ledger entry. No merged change presented as final, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a loop record while the Feedback Signal, Affected Output, Deliverable Objective / Target CTA, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Dismissing a signal as a one-off, or fixing only the affected output and closing the feedback.
- D3: Recording a root cause that names the symptom, or an objective that restates the requested edit.
- D4: Pasting feedback verbatim as a mechanical checklist item, or adding a numeric quota in place of a principle.
- D5: Placing a universal or domain lesson only in a project overlay, or writing a project-specific value into Layer 0 or Layer 1.
- D6: Pushing a change directly to the default branch, or saving a lesson without wiring it into the production chain.
- D7: Rebuilding Tier 3 outputs before Tier 1 and Tier 2 are locked, or hand-patching affected outputs instead of rerunning them through the upgraded skill.
- D8: The author verifying their own change, closing an entry without a recorded verification result, or claiming a pull request or verification that does not exist.
- D9: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.
- D10: Making a new skill from a lesson that has not helped in two separate projects when it is not the owner's own correction, or making the owner's correction wait for that.
- D11: Removing or archiving a skill on a flag alone, deleting a retired skill, or calling a skill unused when its use was never recorded.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Feedback-to-System Loop Record with its eight sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A partial record may be delivered with its hold and current ledger status clearly stated.

## F10 Test hooks
- T1: Feedback Signal missing: returns `HOLD: Research Required` and produces no loop record.
- T2: A reviewer says "this section is confusing": the signal is logged, not fixed silently, and the loop continues to root cause.
- T3: Feedback asks for "3 examples in every guide": the lesson becomes an objective-derived principle about comprehension, not a quota.
- T4: Feedback corrects one brand's locked wording: the value stays in Layer 2, and any reusable mechanism is extracted upward.
- T5: A lesson is saved to a skill but no pre-step or check uses it: Step 5 fails.
- T6: The author reports verification of their own change: Step 7 fails.
- T7: No Independent Verifier is named: Step 7 returns `HOLD: Research Required`.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.
- T9: A lesson from one project would need a new skill: it waits in the ledger and no skill is made.
- T10: The same lesson arrives as the owner's own correction: it is paved at once.
- T11: A skill is reported wrong once: it is flagged for review and stays in place until the owner decides.
- T12: A skill has no use records at all: its use is reported as unknown, not as unused.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the layer names, the ledger status tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/feedback-to-system-loop/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Hand-patching the output.** Editing only the deliverable that drew the feedback, then closing it. The output looks right once, and the next output repeats the flaw. Correct the output if needed, but continue the loop until the system is upgraded and verified.
- **Mechanical checklist pasting.** Copying the feedback wording into a skill as a new rule, quota, or fixed placement. The agent learns one case and cannot judge similar ones. Refactor the lesson objective-first instead.
- **Overlay leakage into Layer 1.** Writing one project's name, voice, palette, tagline, or locked values into a shared domain or universal skill while paving a lesson. Keep project values in Layer 2 and pass them through generic input slots.
- **Dismissing repeats.** Treating a recurring signal as a new one-off each time. Link repeats in the ledger; recurrence shows the system still allows the flaw.
- **Self-verification.** The author confirming their own change. Use an Independent Verifier.
- **Direct writes to the default branch.** Bypassing review. Use a feature branch and a pull request.
