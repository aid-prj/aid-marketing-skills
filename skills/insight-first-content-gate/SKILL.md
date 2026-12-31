---
name: insight-first-content-gate
version: "1.0.1"
description: "Checks that a piece has one non-obvious, evidence-backed insight before structure or outline work. Use after friction-seed-stage-zero and before outlining an article, slide deck, post, thread, or carousel. Requires a passed so-what test. Returns PASS or HOLD. Holds if the friction seed record is missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Insight-First Content Gate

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

## Required Evidence Inputs
Before any verdict is produced, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Friction Seed Record (required):** the record from the Friction Seed Stage Zero skill, with `friction_source` (including its locator and date), `banned_consensus_take`, `crucible_attack_and_defense`, and `surviving_thesis`. If the record is missing, incomplete, or has no `surviving_thesis`, stop and return **HOLD**. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. **Format (required):** long-form article, slide deck, short social post or thread, carousel, or another named format.
3. **Target Reader (required):** who the piece is for, their role and situation, and what they already believe. If missing, stop, because non-obviousness is judged from the reader's side.
4. **Deliverable Objective / Target CTA (required):** the outcome the piece must produce and the concrete action the reader should take next. If missing, stop, because the So What test needs the reader's next action.
5. **Evidence Store (required):** the recorded evidence that supports the insight, each item with a locator and a date. The insight must be evidence-backed, not invented. If missing, stop.
6. **Senior Practitioner Profile (required):** the experienced practitioner who must be surprised by the insight and who might defend the opposite.
7. **Brand Voice & House Style (optional):** register and terminology rules supplied by the requester, used only as input and never written into this skill.
8. **Owner for confirmation (required):** the role authorized to confirm the insight, accept a HOLD, and decide what happens next.
9. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If the Friction Seed Record is missing or incomplete, return **HOLD** and send the request back to the Friction Seed Stage Zero skill. If input 2, 3, 4, 5, 6, or 8 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. Never invent the Friction Seed Record, evidence, the reader's next action, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 1a: Evidence gate and seed intake
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If the Friction Seed Record is missing or incomplete, output HOLD and return the request to the Friction Seed Stage Zero skill. On any other missing or unconfirmed required input, output `HOLD: Research Required` with each gap named.

### Stage 1b: Apply the four rules
Each rule states Objective, Why It Matters, Guiding Principle, and Example Implementation.

#### Rule 1. Single Non-Obvious Insight in One Plain Sentence
- **Objective:** the piece carries one insight, stated in one plain sentence, that a senior practitioner would not already assume.
- **Why It Matters:** a piece with several competing points, or with a point everyone already accepts, gives the reader nothing to hold on to. A senior practitioner who is not surprised will not trust, save, or share the piece.
- **Guiding Principle:** start from `surviving_thesis` in the Friction Seed Record and state it as one plain sentence: the insight sentence. Keep one insight only; if several compete, choose the one that best serves the Deliverable Objective / Target CTA and record the others as supporting points or cuts. Ask whether a senior practitioner matching the Senior Practitioner Profile would be surprised, or would say "I had not put it that way, and it changes how I see this." Then run the **Opposite Test**: write the opposite statement, starting from `banned_consensus_take`, and ask who would defend it. If no smart person would defend the opposite, the insight is a truism: return **HOLD**. Check that the insight sentence is supported by the Evidence Store; if it is not, return `HOLD: Research Required` and name the evidence needed.
- **Example Implementation:** insight sentence: "Report the result that matches the campaign's promise, because a rise in clicks can hide a fall in the result the campaign was meant to produce." Opposite statement, from the banned Consensus Take: "Report every metric, and more clicks always mean a better campaign." A practitioner who reports clicks as the headline result would defend the opposite, so the insight passes the Opposite Test.

#### Rule 2. Mandatory "So What" Action Test
- **Objective:** the insight changes what the reader does next.
- **Why It Matters:** an interesting claim that leaves the reader's next action unchanged is trivia. The piece then entertains without serving the Deliverable Objective / Target CTA.
- **Guiding Principle:** write the reader's next concrete action if the insight is true, and the next concrete action if it were removed or false. If the two actions are the same, removing the claim does not change the reader's next concrete action, and the piece fails: return **HOLD**. The action must be concrete enough to observe, such as changing a reported metric, a decision, or a first step.
- **Example Implementation:** with the insight, the reader puts qualified sign-ups, not clicks, at the top of the monthly report. Without it, the reader keeps reporting clicks first. The action changes, so the test passes.

#### Rule 3. Ban Framework-First and Completeness-First Patterns
- **Objective:** structure exists only to carry and prove the insight.
- **Why It Matters:** a piece organized as a tour of a framework, or padded to cover every part of a topic, buries the insight and spends the reader's attention on material that changes nothing.
- **Guiding Principle:** before any outline, record what the structure must do: carry the insight and prove it. Any planned section, slide, post, or card that neither carries nor proves the insight is textbook padding and is cut or moved out of the piece. A framework may appear only as a tool that proves the insight, never as the organizing spine by default. This rule is checked again on the outline when one exists; if the outline tours a framework or pads for completeness, return **HOLD**.
- **Example Implementation:** a carousel planned as "five parts of a reporting framework" is a framework tour. Replanned as the insight, the evidence from the post-mortem, and the changed reporting step, it carries and proves the insight.

#### Rule 4. Universal Scope
- **Objective:** the same depth test applies to every content format, so no format becomes a place where truisms pass.
- **Why It Matters:** short formats and visual formats are often excused as too small for an insight, and they then fill with safe generalities.
- **Guiding Principle:** apply Rules 1 to 3 to long-form articles, slide decks, short social posts and threads, and carousels. The format changes how the insight is carried, never whether it is required. A passing insight sentence looks like this in each format:
  - **Long-form article:** "Teams that review AI drafts line by line spend more time than teams that first check whether the draft answers the brief."
  - **Slide deck:** "The approval stalls at the handoff between teams, not at the analysis, so the deck asks for one named owner per handoff."
  - **Short social post or thread:** "Posting more often did not grow replies for us; replying to other people's posts did."
  - **Carousel:** "A checklist card gets saved when it names the decision it helps with, not when it lists more steps."
  Each example passes only when recorded evidence supports it.
- **Example Implementation:** a thread whose first post says "Consistency is key to growth" fails Rule 1, because no smart person defends the opposite.

#### Hard invariants (labeled with why)
- **HI1. No invented evidence.** Every evidence reference points to a dated item in the Evidence Store or the Friction Seed Record. Why non-negotiable: accuracy boundary; an invented insight presented as fact misleads the reader and every downstream step.
- **HI2. No verdict without the seed.** No PASS is issued without a complete Friction Seed Record. Why non-negotiable: system integrity; a standalone verdict would bypass Stage 0 and let topic-born or consensus content through.

### Stage 1c: Verdict
- **PASS:** the Friction Seed Record is complete, Rules 1 to 4 pass, and the insight is evidence-backed. Structure, outline, and visual work may start.
- **HOLD:** any rule fails, the insight is a truism, the So What test fails, or the Friction Seed Record is missing. Record which rule failed and what must change. Return to the Friction Seed Stage Zero skill when the thesis itself must change.
- **`HOLD: Research Required`:** a required input or the evidence for the insight is missing.

### Mandatory Structured Output Contract
```
# Insight-First Content Gate Record
Friction Seed Record: present / missing | friction_source: <from record> | surviving_thesis: <from record> | banned_consensus_take: <from record>
Format: <long-form article / slide deck / short social post or thread / carousel / other>
Target Reader: <role, situation, current belief>
Deliverable Objective / Target CTA: <outcome and next concrete action>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Gate Output
- insight sentence: <one plain sentence, built from surviving_thesis>
- opposite statement: <the opposite, starting from banned_consensus_take>
- who would defend it: <the smart person or group who would defend the opposite, or none>
- action changed: <reader's next concrete action with the insight> vs <without it> | changed: yes / no
- evidence refs: <locator and date for each supporting item>
- structure role: <how the planned structure carries and proves the insight; padding named>
- verdict: PASS / HOLD / HOLD: Research Required | failed rule: <rule, or none>

## 2. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- On PASS: to the outlining, structure, or design skill for the format: <insight sentence, evidence refs, structure role>
- On HOLD: to the Friction Seed Stage Zero skill or the Owner for confirmation: <failed rule and what must change>
```

END OUTPUT SPEC
This gate is written for pieces whose job is to change what the reader believes or decides. When a piece has another job (to announce, to instruct, to warn, to make an offer, or to be enjoyed), record that job first, then test the one thing the reader must notice, do or feel, whether the evidence supports it, and what would be lost without it. Do not return HOLD only because nobody would defend the opposite, and use the people who know this reader best in place of the Senior Practitioner. The worked sentences in this skill show form only; never reuse their subject or wording.

## Procedure
1. Collect the Required Evidence Inputs, including the Friction Seed Record, and run `decision-research-readiness-gate`. Stop on a missing seed record or any other missing required input.
2. Rule 1: build the insight sentence from `surviving_thesis`, check that it is single, plain, and surprising, and run the Opposite Test from `banned_consensus_take`.
3. Rule 2: run the So What action test.
4. Rule 3: record what the structure must carry and prove, and name padding.
5. Rule 4: confirm the same rules were applied for the format.
6. Issue PASS, HOLD, or `HOLD: Research Required`, run the F4 self-check, and hand off.

## Handoff Contract
### Upstream Inputs
- The Friction Seed Stage Zero skill: the Friction Seed Record (`friction_source`, `banned_consensus_take`, `crucible_attack_and_defense`, `surviving_thesis`).
- Requester: Format, Target Reader, Deliverable Objective / Target CTA, Evidence Store, Senior Practitioner Profile, optional Brand Voice & House Style, Owner for confirmation, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.

### Downstream Handoffs
- On PASS, the outlining, structure, or design skill for the format: receives the insight sentence, evidence refs, and structure role before any outline or layout.
- `output-quality-reader-simulator-ja`: later checks the finished draft, including whether it stayed true to the passed insight.
- On HOLD, the Friction Seed Stage Zero skill or the Owner for confirmation: receives the failed rule and what must change.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns; 1. Gate Output.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
