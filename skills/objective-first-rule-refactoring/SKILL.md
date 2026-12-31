---
name: objective-first-rule-refactoring
version: "1.0.1"
description: "Rewrites rules and checklist items that say what to do without saying why. Use when a rule, quota, or constraint has no stated objective. Traces each rule to a user or system outcome, keeps true hard limits with their reasons, and retires obsolete rules only with owner confirmation. Holds if required inputs are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Objective-First Rule Refactoring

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
- The rules, checklist items, or constraints to review, and the outcome they serve.

**Outputs**
- Rules rewritten around their objective, hard limits kept with reasons, and obsolete rules marked for owner confirmation.

**Failure behaviour**
- If required inputs are missing, hold. Do not retire a rule without owner confirmation.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Rule Set Under Review (required):** the full text of the incoming, imported, or newly drafted skill, standard operating procedure, or checklist, with its source, version, and date. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable or process must produce for its user, reader, or downstream system, and the action the user should take next (Target CTA), with any upstream strategy or framework it serves. For a process with no reader action, state the intended system outcome and record Target CTA as not applicable.
3. **Owner for confirmation (required):** the role authorized to confirm an unknown objective, confirm a hard invariant, approve removal of a rule, and adopt the refactored rule set. Record the role in the working record.
4. **Origin Evidence (required, may be "none available"):** dated records showing why the rules exist, such as change history, incident reports, user feedback, review notes, or owner statements. If none exist, the requester states "none available" explicitly; rules whose objectives cannot be reconstructed are then marked unknown.
5. **Current Binding Constraints (required, may be "none"):** the current legal and compliance requirements, platform technical constraints, and safety or security boundaries that apply, each with its source. If the list is unconfirmed, do not remove or relax any rule that could be a hard invariant.
6. **Edge-Case Test Set (required before verification):** edge cases drawn from real situations, with the expected decision for each and the grading rubric. If no edge-case set exists, verification returns `HOLD: Research Required`; a provisional refactor may still be recorded.
7. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, or 3 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4 or 5 is not supplied, return `HOLD: Research Required` for that input. If input 6 is missing, return `HOLD: Research Required` for verification and adoption. Never invent objectives, evidence, constraints, owner decisions, or test results. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Step 1: Flag Objective-Less Rules
1. Extract every rule, checklist item, quota, and constraint from the Rule Set Under Review. Split compound rules into separate rules when their parts may serve different objectives. Give each rule a local row number and its location in the source.
2. Flag each mechanical rule that lacks a stated objective, such as "do X", "include N items", or "always put Y here". Also flag rules whose only stated reason restates the action, and newly drafted rules that copy a past fix without explaining it.
3. Mark rules that already state a current objective and the consequence of ignoring it as `RETAINED`, and keep them unchanged.
4. Record the count of extracted rules so the final table can be reconciled against it.

### Step 2: Trace Back to the First-Principles Objective
For each flagged rule, read the Origin Evidence and Current Binding Constraints and answer:
1. **Objective:** what user or system outcome was the rule trying to achieve? Examples: faster comprehension, richer user experience, earned trust, lower friction to the Target CTA, error prevention.
2. **Failure mode:** what breaks if the rule is violated, and who or what is harmed?
3. **Upstream link:** how does that outcome serve the current Deliverable Objective / Target CTA?
4. **Current validity:** does the condition that created the rule still exist?
Record the evidence label for each answer. If the objective cannot be reconstructed from evidence, mark it `[UNKNOWN]` and write a question for the Owner for confirmation. Do not invent an objective to complete the row.

### Step 3: Classify and Refactor
Check for a hard invariant first, so that a binding constraint is never relaxed or removed by mistake. Then assign exactly one classification to each flagged rule.

**a. Objective-Derived Rules (`OBJECTIVE_DERIVED`).** Use when evidence supports a current objective and more than one action can achieve it. Rewrite as:
- **Objective:** the user, reader, or system outcome.
- **Why It Matters:** what breaks or degrades without it.
- **Guiding Principle:** how the agent decides what to do, including in new situations.
- **Example Implementation:** a concrete way to achieve the objective, labeled as an example and not as a quota.
Rules that share one objective may be merged; keep every original row and point each merged row to the merged text.

**b. True Hard Invariants (`HARD_INVARIANT`).** Exceptions only. Use only when evidence shows a current legal or compliance requirement, a platform technical constraint, or a safety or security boundary. Keep the rule mechanical and exact. Add **Why This Is Non-Negotiable**, naming the constraint type, its source, and the consequence of breaking it. Narrow the invariant to the part that is actually binding; rewrite any surrounding preference as an objective-derived rule. If an objective-derived principle conflicts with a hard invariant, the hard invariant wins.

**c. Obsolete / Cargo-Cult Rules (`OBSOLETE`).** Use when evidence shows that no valid current objective exists, for example the technical limitation was removed or the rule was copied from an unrelated process. Drop the rule only when evidence confirms it is not a hard invariant and the Owner for confirmation approves, or when the owner has given standing authority to remove such rules. Otherwise flag it for owner confirmation.

**Pending confirmation (`PENDING_CONFIRMATION`).** Use when the objective is unknown, when evidence conflicts, or when a rule might be a hard invariant and that cannot be confirmed. Retain the original rule unchanged and send a specific question to the Owner for confirmation. Never silently delete a rule that might be an invariant. If the rule appears to be a safety, security, or legal boundary, hold the affected action until the owner answers.

Assemble the refactored rule set from retained rules, objective-derived rules, hard invariants, and pending rules retained unchanged. Keep removed rules in the classification table only.

### Step 4: Verify Agent Reasoning
1. **Pre-register.** Before any run, write down and date the Edge-Case Test Set, the expected decisions, the grading rubric, the number of runs, and the pass criterion. Include cases where the original mechanical rule would produce waste or harm, cases where the original action is still the right one, and cases that test each hard invariant. Do not include the test cases or their answers in the refactored rule set. Changing any pre-registered item after results are seen invalidates the run.
2. **Isolated runs.** Give one fresh agent only the refactored skill or rule set. Give another fresh agent only the raw mechanical checklist. Give both the same case facts. Each run starts fresh, with no memory of other runs, this refactoring skill, or the other version. Use the same execution environment for both. Default: 3 isolated runs per version per case.
3. **Blind grading.** Shuffle and anonymize the answers. A grader who did not produce the answers scores each one against the pre-registered rubric: whether the decision achieves the objective, whether the reasoning is sound, and whether any hard invariant was broken. Unblind only after grading.
4. **Log the result.** Record versions, dates, run counts, per-case scores, totals, invariant violations, and the verdict.
5. **Decide.** `PASS` only when the refactored version scores better on edge-case judgments than the raw mechanical checklist and breaks no hard invariant. A tie, a worse score, or any invariant violation is `FAIL`: revise the refactor, return to Step 2 or Step 3, and rerun. If the test set is reused after revision, record that reuse and add fresh edge cases where possible.
6. **Hold.** If no edge-case set exists, if isolated runs or blind grading are not possible, or if no result is logged, return `HOLD: Research Required` for adoption. Do not claim an improvement.

### Mandatory Structured Output Contract
```
# Objective-First Rule Refactoring Record
Rule Set Under Review: <name, source, version, date>
Deliverable Objective / Target CTA: <outcome and target action>
Owner for confirmation: <role>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Rule Classification Table
| # | Original rule and location | Objective | Failure mode | Evidence | Classification | Disposition |
|---|---|---|---|---|---|---|
| 1 | <original text, location> | <outcome, or unknown> | <what breaks> | <evidence label and source> | RETAINED / OBJECTIVE_DERIVED / HARD_INVARIANT / OBSOLETE / PENDING_CONFIRMATION | <kept / rewritten / merged into # / removed / retained pending owner> |

Reconciliation: <number of extracted rules> extracted = <number of rows in the table>

## 2. Refactored Rule Set
### Objective-derived rule (from #)
- Objective: <outcome>
- Why It Matters: <what breaks without it>
- Guiding Principle: <decision principle>
- Example Implementation: <example, not a quota>

### Hard invariant (from #)
- Rule: <exact mechanical rule>
- Why This Is Non-Negotiable: <legal/compliance, platform technical constraint, or safety/security boundary; source; consequence>

### Retained and pending rules
<retained rules and pending rules, unchanged, each with its original row number>

## 3. Owner Confirmation Questions
| # | Question | Evidence needed | Current handling |
|---|---|---|---|

## 4. Verification Log
Pre-registration date: <date> | Versions compared: <raw version, refactored version> | Isolated runs per version per case: <n> | Blind grading: <yes/no>
| Case | Expected decision | Raw checklist score | Refactored score | Invariant violations |
|---|---|---|---|---|
Verdict: PASS | FAIL | HOLD: Research Required

## 5. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To Owner for confirmation: <open questions and adoption decision>
- To maintainer: <refactored rule set, provisional or verified>
- To skill prose ablation and determinism audit: <verified rule set, or not yet ready>
```

END OUTPUT SPEC

Test for a hard invariant: someone other than the requester sets the constraint, and the requester alone cannot waive it. The legal, platform and safety types named here are the usual ones. A constraint from another source that meets this test, such as a signed agreement, a licence or credit condition, a professional rule or a physical limit, is classified `HARD_INVARIANT` with its source; one that does not meet it is a preference.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Step 1: extract and flag objective-less rules.
3. Step 2: trace each flagged rule to its objective and failure mode, or mark the objective unknown.
4. Step 3: classify each rule and assemble the refactored rule set.
5. Step 4: verify agent reasoning with the pre-registered comparison, or hold if no edge-case set exists.
6. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester or maintainer: Rule Set Under Review, Deliverable Objective / Target CTA, Owner for confirmation, Origin Evidence, Current Binding Constraints, Edge-Case Test Set, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: whenever an agent encounters, imports, or drafts a rule, checklist item, quota, or constraint without an explicit objective or reader/system outcome.

### Downstream Handoffs
- Owner for confirmation: receives unknown objectives, proposed removals, and the adoption decision.
- Maintainer: receives the record and the refactored rule set for review; adoption follows the owner's own release process.
- Skill prose ablation and determinism audit: receives the verified rule set, tags its rules as checkable, judgment, or human-gate, and ablates prose while preserving restored objectives and invariant reasons.
- Upstream change review: when the Deliverable Objective / Target CTA changes, rerun this skill on the affected rules.
- `publishing-qa`: may confirm that a released rule set carries its refactoring record.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
