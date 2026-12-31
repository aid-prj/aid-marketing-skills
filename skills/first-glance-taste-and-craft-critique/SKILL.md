---
name: first-glance-taste-and-craft-critique
version: "1.0.1"
description: "Inspects a rendered visual, slide, diagram, chart, or long-form deliverable before it is shown. Use before presenting finished work. Asks whether it looks publication-grade, whether every word earns its place, and whether a senior practitioner would share it. Anything short of a clear yes sends it back to be rebuilt."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# First-Glance Taste and Craft Critique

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The rendered artifact, and the reader it is for.

**Outputs**
- A pass, or a fail that sends the artifact back to be rebuilt.

**Failure behaviour**
- If the artifact was not rendered, do not pass it. Anything short of a clear yes fails.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Rendered Artifact (required):** the actual rendered output as its audience will see it, such as image exports of slides, diagrams, or charts, or the rendered page of a long-form document, with its version or date. Source files, markup, or check exit codes alone do not satisfy this input. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves.
3. **Target Reader (required):** who will see the artifact, in what context, and on which viewing conditions, such as desktop, phone width, print, or projected screen. If missing, stop.
4. **Brand Voice & House Style (optional):** the voice, tone, and visual identity rules supplied for this deliverable, used only as input.
5. **Domain Taste and Design Gates (required, may be "none available"):** the slugs or paths of the domain gates that hold detailed criteria for this deliverable type. If none exist, the requester states "none available" explicitly.
6. **Gate Results (required, may be "not yet run"):** the results of the domain gates and mechanical checks already run on this artifact. If not yet run, record "not yet run"; the critique may proceed, but the artifact cannot be presented as ready until required gates have passed.
7. **Owner for confirmation (required):** the role authorized to accept an artifact, or to accept a presentation with a recorded exception. Record the role in the working record.
8. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 7 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If the artifact cannot be viewed as rendered, return `HOLD: Research Required` and do not judge from source files. Never invent gate results, reader reactions, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Open the Rendered Artifact Cold
- **Objective:** See exactly what the Target Reader will see, under the conditions in which they will see it.
- **Why It Matters:** Source files and passing check results can hide cramped layouts, weak hierarchy, or overflow that only appear in the render. Judging with knowledge of the maker's intent makes flaws look acceptable.
- **Guiding Principle:** Open the rendered artifact itself. View it at every viewing condition named in the Target Reader input, such as desktop and phone width. Set aside the history of how it was made. Note the first impression before reading details.
- **Example Implementation:** Record the rendered files viewed, the viewing conditions, and a one-line first impression.

### Step 2: Answer the Three First-Glance Questions
- **Objective:** Decide whether the artifact earns visual and editorial trust from a discerning reader at first glance.
- **Why It Matters:** Checklist-passing mediocrity survives because no step asks whether the result is actually good. These three questions ask that directly.
- **Guiding Principle:** Answer each question with yes, maybe, or no, and one line of observed evidence from the render:
  - **Question 1, publication-grade or prototype:** At first glance, does the artifact look like finished, publication-grade work that a professional team would release, rather than a prototype, draft, or hand-made wireframe?
  - **Question 2, every word earning its pixels:** Does every word in the artifact add meaning the reader needs, with nothing that could be cut or shortened without loss?
  - **Question 3, senior practitioner pride:** Would a senior practitioner in this field, or the Target Reader, be proud to save, share, or present this artifact, and does it move the reader toward the Target CTA?
  For the detailed criteria behind each question, consult the Domain Taste and Design Gates for this deliverable type and record which gate informed the answer. Do not restate those criteria here.
- **Example Implementation:** A three-row table with question, answer, observed evidence, and informing gate.

### Step 3: Decide Pass or Fail
- **Objective:** Present only artifacts that clearly pass all three questions.
- **Why It Matters:** Presenting a maybe as ready trains reviewers to accept mediocrity and spends their attention on flaws the maker could have caught.
- **Guiding Principle:** If any answer is maybe or no, the artifact fails. Do not present it as ready. If all three answers are a clear yes, the critique passes, provided the required domain gates have passed or are recorded as none available.
- **Example Implementation:** Record the verdict PASS or FAIL, and list each question that did not receive a clear yes.

### Step 4: Diagnose and Rebuild on Fail
- **Objective:** Fix the cause of the failed first impression, not only its most visible symptom.
- **Why It Matters:** Cosmetic edits to a failed artifact often leave the underlying weakness, such as the wrong template or bloated copy, in place.
- **Guiding Principle:** For each question that did not receive a clear yes, name the bottleneck observed, such as layout, hierarchy, framing, template fidelity, or wordiness, and point to the domain gate or template that addresses it. Rebuild using the real templates and the governing skills rather than patching the render by hand. If the failure suggests a system gap, route it through the root-cause-before-action triage process.
- **Example Implementation:** A rebuild note listing each failed question, the bottleneck, the gate or template to use, and the rebuilt version.

### Step 5: Re-Inspect Cold Until All Three Are Yes
- **Objective:** Confirm that the rebuilt artifact passes on its own merits.
- **Why It Matters:** A rebuild can fix one weakness and introduce another, and the maker may see the intended fix rather than the result.
- **Guiding Principle:** Inspect the rebuilt render cold, as in Step 1, and answer the three questions again. Repeat until all three are a clear yes, or until the Owner for confirmation records an explicit exception. Record every round.
- **Example Implementation:** A rounds table with round, rendered version, three answers, and verdict.

### Mandatory Structured Output Contract
```
# First-Glance Critique Record
Rendered Artifact: <files, version or date>
Deliverable Objective / Target CTA: <outcome and target action>
Target Reader: <who, context, viewing conditions>
Owner for confirmation: <role>
Domain Taste and Design Gates: <slugs or paths, or none available>
Gate Results: <results, or not yet run>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Cold Inspection
Rendered files viewed: <list> | Viewing conditions: <list> | First impression: <one line>

## 2. Three First-Glance Questions
| # | Question | Answer (yes / maybe / no) | Observed evidence | Informing gate |
|---|---|---|---|---|
| 1 | Publication-grade or prototype | | | |
| 2 | Every word earning its pixels | | | |
| 3 | Senior practitioner pride | | | |

## 3. Verdict
PASS / FAIL | Questions without a clear yes: <list>

## 4. Diagnosis and Rebuild (on FAIL)
| Failed question | Bottleneck observed | Gate or template to use | Rebuilt version |
|---|---|---|---|

## 5. Rounds
| Round | Rendered version | Q1 | Q2 | Q3 | Verdict |
|---|---|---|---|---|---|

## 6. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To maker: <rebuild notes>
- To Owner for confirmation: <final verdict, any exception request>
- To publishing check: <passed artifact and record>
```

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: open the rendered artifact cold at every named viewing condition.
3. Step 2: answer the three first-glance questions with observed evidence.
4. Step 3: decide PASS or FAIL; any maybe or no is FAIL.
5. Step 4: on FAIL, diagnose the bottleneck and rebuild from real templates and governing skills.
6. Step 5: re-inspect cold until all three answers are yes, or an owner exception is recorded.
7. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Maker, requester, or maintainer: Rendered Artifact, Deliverable Objective / Target CTA, Target Reader, optional Brand Voice & House Style, Domain Taste and Design Gates, Gate Results, Owner for confirmation, optional Project Overlay Rules.
- Domain taste and design gates: their results on this artifact.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before presenting any rendered visual, slide, diagram, chart, or long-form deliverable, and after every rebuild.

### Downstream Handoffs
- Maker: receives rebuild notes on FAIL.
- Root-cause-before-action triage process: receives a failed critique that suggests a system gap.
- Owner for confirmation: receives the final verdict and any exception request.
- `publishing-qa`: receives the passed artifact and its critique record before publication.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Order of review: top down

Use this order when noting causes in Step 4, and when the person asks for review or revision notes on a storyboard, ad or slide. It changes no question, verdict or record section.

1. The one message or decision claim.
2. Whether the picture is understood at once, with no sound and no presenter.
3. The framing, or the side-by-side contrast that makes the point.
4. Type, spacing and finish.

While level 1 or level 2 fails, hold the level 4 notes and say they are held. Polish on a piece whose point does not land invites attachment to the wrong version. Where sound or a presenter is part of how the piece is really met, still test level 2 without them and report the result as a risk, not as an automatic fail.

- Don't use when: the person asked for one narrow edit (make that edit, and mention a level 1 or 2 failure in one line), or the piece is a compact routine notice whose message is already fixed.

Lineage: judging against criteria agreed before execution draws on Dr. Holtzman (ArtCenter). The four levels and their order are this library's own.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
