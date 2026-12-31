---
name: feedback-to-system-loop
version: "1.0.3"
description: "Turns feedback or an output flaw into a lasting system upgrade instead of a one-off patch. Use when a person reports a flaw or an output fails review. Traces the cause, rewrites the lesson around the objective, wires the fix into the chain through a pull request, rebuilds affected outputs, and closes only after independent verification."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Feedback-to-System Loop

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
- The feedback or flaw, the output it concerns, and the skill or chain that produced it.

**Outputs**
- A system change wired through a pull request, rebuilt affected outputs, and a ledger entry after independent verification.

**Failure behaviour**
- If the feedback or the responsible skill is missing, hold. Do not close the loop on an unverified fix.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Feedback Signal (required):** the exact feedback or flaw, quoted verbatim where possible, with its source, date, and the context in which it was given. If missing, stop. Content-led and open-source products have far more free readers and users than paid clients, so most real-world friction evidence comes from people who do not pay. Treat feedback from free readers and open-source users as first-class primary evidence, on equal footing with paid client feedback. Examples are article comments, social replies and quote-posts, repository issues and discussions, and short feedback forms. Give special weight to cases where free users got stuck while running a starter prompt or a skill, because those points stop users at the start. A free-user signal meets the same source-quality bar as any other source: record its locator and date, and verify it through a pattern across several independent users or by reproducing the stuck point. A single anonymous comment that is not yet verified stays `[PROVISIONAL]` in the Feedback Ledger until it is corroborated; it is never excluded just because the person did not pay.
2. **Affected Output (required):** the deliverable, skill, template, or process where the flaw appeared, with its version or date.
3. **Deliverable Objective / Target CTA (required):** the outcome the affected output must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For an output with no reader action, state the intended system outcome and record Target CTA as not applicable.
4. **Owner for confirmation (required):** the role authorized to confirm an unclear objective, approve a change to a shared skill, approve removal of a rule, and accept or reject the closure of a ledger entry. Record the role in the working record.
5. **Production Chain Map (required):** the ordered list of skills, checks, and handoffs that produced the affected output, and the other outputs that use the same chain. If the chain cannot be identified, root cause tracing and wiring return `HOLD: Research Required`.
6. **Skill Library Map (required):** the list of shared skills and their layers (Layer 0 universal, Layer 1 brand-agnostic domain, Layer 2 thin project overlay), used to classify the lesson and to find where it should be paved.
7. **Feedback Ledger (required, may be "none yet"):** the existing ledger of earlier signals, used to detect repeats. If no ledger exists, the requester states "none yet" and this run creates the first entry from the template at F3.
8. **Independent Verifier (required before Step 7):** the role or process that checks the rebuilt output and the paved change, and that did not author either. If none is named, Step 7 returns `HOLD: Research Required`.
9. **Change Control Rules (optional):** the repository, branch, and review rules that govern changes to the shared skill library. When not supplied, the default applies: changes go on a feature branch and are proposed through a pull request, never pushed directly to the default branch.
10. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 4 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 5 or 6 is missing, return `HOLD: Research Required` for Steps 2, 4, 5, and 6; the signal may still be captured in the ledger. If input 8 is missing, return `HOLD: Research Required` for verification and closure. Never invent feedback, root causes, objectives, owner decisions, pull request links, or verification results. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Name the Missed Objective and Stage, and Capture the Signal
- **Objective:** Trace every piece of feedback or output flaw to the exact objective and stage it missed, and preserve it as a durable system record.
- **First Question (Mandatory):** Start every loop by answering: **which objective was missed, at which stage?** Record the missed `objective_id` and stage per `dispatch-quality-gate` (`references/objective-cascade.md`) alongside the verbatim signal; check upstream freshness via `reuse-freshness-gate` and cascade upstream changes top-down.
- **Why It Matters:** Feedback that lives only in a conversation or in the memory of one run disappears, and the same flaw returns without anyone noticing it is a repeat.
- **Guiding Principle:** Treat every signal as evidence about the system, never as a one-off to be quietly fixed. Record it before changing anything.
- **Example Implementation:** Add a ledger row with the verbatim signal, source, date, and affected output. Search the Feedback Ledger for earlier signals with the same flaw or cause, and link them as repeats. Repeats raise priority because they show the system still allows the flaw.

### Step 2: Trace Root Cause and Underlying Objective
- **Objective:** Identify where in the production chain the flaw was allowed to happen, and name the user, reader, or system outcome the feedback protects.
- **Why It Matters:** Without the root cause, the fix lands on the symptom and the flaw recurs in the next output. Without the objective, the fix becomes a mechanical instruction that fails in new situations.
- **Guiding Principle:** Ask why the flaw was possible, not only what is wrong with this output. Walk back through the Production Chain Map to the first step, skill, or missing check that allowed it. Then state the outcome the feedback protects, such as faster comprehension, richer user experience, earned trust, dual-audience utility, lower friction to the Target CTA, or safety.
- **Example Implementation:** Record the root cause with its location in the chain (for example, a skill that never states the objective, or a check that does not exist), and record the underlying objective with its evidence label. If either cannot be reconstructed, mark it `[UNKNOWN]` and write a question for the Owner for confirmation.

### Step 3: Refactor Objective-First
- **Objective:** Turn the lesson into a rule that future agents can reason from, so they make good decisions in situations the feedback did not cover.
- **Why It Matters:** Pasting the feedback verbatim as a new checklist item teaches agents to comply with one case. They then miss similar cases, or apply the fix where it does not help.
- **Guiding Principle:** Run the objective-first rule refactoring process on the lesson. Rewrite it as Objective, Why It Matters, Guiding Principle, and Example Implementation. Keep a mechanical rule only when it is a true hard invariant: a legal or compliance requirement, a platform technical constraint, or a safety or security boundary. Even then, label why the invariant is non-negotiable. Drop or flag for owner confirmation any lesson that has no valid current objective.
- **Example Implementation:** Feedback "the diagram repeats the headline" becomes an objective-derived principle: every element in a visual should add meaning the reader does not already have, because repeated text uses space and attention without adding understanding. It does not become "never repeat the headline in a diagram".

### Step 4: Classify the Meta Layer
- **Objective:** Place the lesson in the layer where everyone who can benefit from it will receive it, without leaking project-specific rules into shared layers.
- **Why It Matters:** A universal lesson buried in one project's overlay never reaches other projects. A project-specific value written into a shared layer contaminates every project that reuses that layer.
- **Guiding Principle:** Run the meta-layer skill abstraction process and decide at the level of distribution:
  - **Layer 0, universal meta-process:** the lesson applies to any project, team, or domain.
  - **Layer 1, brand-agnostic domain capability:** the lesson applies to any organization working in one domain, and project specifics can enter through generic input slots.
  - **Layer 2, thin project or brand overlay:** the lesson is true only for one project or brand, such as its identity, voice, palette, or locked values.
  When a fix inside Layer 2 solves a recurring structural problem, extract the reusable mechanism up into Layer 0 or Layer 1 and leave only the project-specific configuration in Layer 2.
- **Example Implementation:** Feedback that a checklist was pasted without its reasons is a Layer 0 lesson. Feedback that a domain article format confuses readers of that domain is a Layer 1 lesson. A correction to one brand's locked wording is a Layer 2 value, while the general rule it illustrates may still be extracted upward.

### Step 5: Pave and Wire into the Production Chain
- **Objective:** Make the lesson part of the system that produces future outputs, so it applies automatically without anyone remembering the feedback.
- **Why It Matters:** A lesson saved in a memo or a ledger but not wired into the chain is not used. The next run repeats the flaw even though the lesson exists.
- **Guiding Principle:** Write the refactored lesson into the skill at the layer chosen in Step 4, as a new version beside the old one. Propose the change on a feature branch through a pull request, and never push directly to the default branch. Then wire the lesson into the production chain where it prevents the flaw: as an automatic pre-step before the stage that produced it, or as a check at the stage that should have caught it. Wiring is itself a change and follows the same feature-branch and pull request rule.
- **Example Implementation:** Add the principle to the producing skill, and add a matching check to the review skill that follows it. Open one pull request per repository, list the ledger entry it closes, and leave merging to the Owner for confirmation.

### Step 6: Cascade and Rebuild
- **Objective:** Bring every output and document affected by the upgraded system into line with it, in an order that prevents stale drift.
- **Why It Matters:** Upgrading a skill while downstream outputs still reflect the old version leaves the library and the outputs inconsistent, and hand-patching those outputs one by one recreates the original problem.
- **Guiding Principle:** Run the upstream-change dependency cascade process. Halt premature reruns until the full impact is listed. Map every affected item top-down: Tier 1 foundational documents, Tier 2 system documents derived from Tier 1, Tier 3 production deliverables. Mark each item as high impact, targeted align, or no change needed. Lock Tier 1 first, then Tier 2, then Tier 3. Rebuild affected outputs by rerunning them through the upgraded skill instead of hand-patching them.
- **Example Implementation:** Record the tier list with each item's impact mark, the order in which tiers were locked, and the rebuilt outputs with their new versions. If the lesson changes nothing downstream, record "no cascade needed" with the reason.

### Step 7: Independent Verification and Knowledge Capture
- **Objective:** Confirm that the upgrade prevents the flaw and that the lesson is stored where future work can find it.
- **Why It Matters:** An author checking their own change tends to confirm their intent rather than the result. A lesson that is verified but not recorded cannot be reused or checked for repeats.
- **Guiding Principle:** The Independent Verifier, who is not the author of the change or the rebuild, checks the paved change and the rebuilt outputs against the underlying objective, the Deliverable Objective / Target CTA, and any hard invariant. The verifier also checks that the original signal no longer appears when the upgraded chain is run on the same or a similar case. Record the lesson, its layer, and the result in the Feedback Ledger. Close the entry only when verification passes and the Owner for confirmation accepts closure.
- **Example Implementation:** The verifier reruns the upgraded chain on the original case and on one similar case, records PASS or FAIL with evidence, and updates the ledger status. A FAIL returns the entry to the step where the failure began.

### Feedback Ledger Template
| Entry | Date | Signal (verbatim) | Source | Affected output | Repeat of | Root cause and chain location | Underlying objective | Layer | Paved change and PR | Cascade tiers | Rebuilt outputs | Verifier | Verification result | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <id> | <date> | <quote> | <who or what, where> | <name, version> | <entry id or none> | <cause, step or skill> | <outcome protected> | Layer 0 / Layer 1 / Layer 2 | <skill, version, pull request link> | <Tier 1 / Tier 2 / Tier 3 items and impact marks> | <outputs and versions> | <role, not the author> | PASS / FAIL / HOLD: Research Required | CAPTURED / ANALYZED / PAVED / CASCADED / VERIFIED / CLOSED / HOLD: Research Required |

### Mandatory Structured Output Contract
```
# Feedback-to-System Loop Record
Feedback Signal: <verbatim, source, date>
Affected Output: <name, version or date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Independent Verifier: <role, not the author>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Signal Capture
<ledger row created; repeats found or none>

## 2. Root Cause and Underlying Objective
Root cause and chain location: <cause, evidence label>
Underlying objective: <outcome protected, evidence label>

## 3. Objective-First Lesson
- Objective: <outcome>
- Why It Matters: <what breaks without it>
- Guiding Principle: <decision principle>
- Example Implementation: <example, not a quota>
Hard invariant, if any: <exact rule and why it is non-negotiable>

## 4. Meta Layer
Layer: Layer 0 / Layer 1 / Layer 2 | Reason at the level of distribution: <reason> | Extracted upward from Layer 2: <yes/no>

## 5. Pave and Wire
Changed skill and version: <skill, version> | Branch: <feature branch> | Pull request: <link or pending> | Wiring point: <pre-step or check, and where>

## 6. Cascade and Rebuild
| Tier | Item | Impact (high impact / targeted align / no change needed) | Action | Status |
|---|---|---|---|---|

## 7. Independent Verification and Knowledge Capture
Verifier: <role> | Checks run: <list> | Result: PASS / FAIL / HOLD: Research Required | Ledger status: <status>

## 8. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To Owner for confirmation: <open questions, merge decision, closure decision>
- To Independent Verifier: <paved change and rebuilt outputs to check>
- To maintainer: <ledger entry and changed skills>
```

END OUTPUT SPEC

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: capture the signal in the Feedback Ledger and search for repeats.
3. Step 2: trace the root cause in the production chain and the underlying objective.
4. Step 3: refactor the lesson objective-first.
5. Step 4: classify the lesson by meta layer at the level of distribution.
6. Step 5: pave the lesson into the chosen layer on a feature branch, propose it by pull request, and wire it into the production chain.
7. Step 6: cascade Tier 1, then Tier 2, then Tier 3, and rebuild affected outputs through the upgraded skill.
8. Step 7: have an independent verifier check the result, and update the ledger.
9. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester, reviewer, or maintainer: Feedback Signal, Affected Output, Deliverable Objective / Target CTA, Owner for confirmation, Production Chain Map, Skill Library Map, Feedback Ledger, Independent Verifier, optional Change Control Rules, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: any human feedback, review correction, reusable insight, or output flaw found by a check.

### Downstream Handoffs
- Objective-first rule refactoring process: receives the lesson at Step 3 and returns the refactored principle or hard invariant.
- Meta-layer skill abstraction process: receives the refactored lesson at Step 4 and returns its layer.
- Upstream-change dependency cascade process: receives the paved change at Step 6 and returns the tier list and lock order.
- Owner for confirmation: receives open questions, the pull request for merge, and the closure decision.
- Independent Verifier: receives the paved change and rebuilt outputs.
- Maintainer: receives the ledger entry and changed skills.
- `publishing-qa`: may confirm that a released skill version carries its ledger entry.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
