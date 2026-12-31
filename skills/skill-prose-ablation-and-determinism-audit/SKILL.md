---
name: skill-prose-ablation-and-determinism-audit
version: "1.0.1"
description: "Audits a skill document for prose bloat and rules that are not enforced. Use when a skill is long or its rules are only prose. Tags each rule as checkable, judgment, or human gate, proposes checks, and keeps a prose section only if a blinded comparison shows it improves the result. Holds if real briefs or a rubric are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Skill Prose Ablation and Determinism Audit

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
- The skill document, real briefs, and a scoring rubric.

**Outputs**
- A rule inventory, proposed checks, and a keep or remove decision for prose sections based on a blinded comparison.

**Failure behaviour**
- If real briefs or a rubric are missing, hold.

## F1 Header block
Skill slug: skill-prose-ablation-and-determinism-audit | Skill: Skill Prose Ablation and Determinism Audit | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: auditing the text of any skill, procedure, playbook, checklist, or instruction document, in any domain, to decide which rules belong in deterministic checks, which prose earns its place by measured lift, and which prose can be pruned.
Scope statement: this skill produces only the Skill Prose Ablation and Determinism Audit Report at F3. It solves one problem: instruction text tends to grow with every fix, and rules that could be enforced mechanically stay written as requests. It inventories rules, tags them on the determinism ladder, moves checkable rules toward checks, and measures whether each prose section changes outcomes on real briefs. It does not publish a new skill version, does not approve changes, and does not mine past defects itself (that is `regression-guardrail-mining`). Every project, brand, or domain specific enters only through explicit generic input slots: Target Skill, Existing Check Inventory, Real Briefs, Scoring Rubric, Keep Threshold, Replicate Count, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal script path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## Required Evidence Inputs
Before any audit output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Skill (required):** the skill document or documents to audit, with version and date. If missing, stop.
2. **Existing Check Inventory (required):** the list of deterministic checks, linters, validators, schemas, or structural checklists that already run on the Target Skill's outputs, each with the rule it enforces and the stage where it runs. If none exist, the requester must state "none" explicitly; an unstated inventory is treated as missing.
3. **Real Briefs (required):** 1 to 2 real, representative briefs that the Target Skill is actually used on, with their expected deliverable. Synthetic, invented, or idealized briefs do not satisfy this input.
4. **Scoring Rubric and Keep Threshold (required, pre-registered):** the rubric used to grade outputs, and the keep threshold (the minimum rubric lift a prose section must show to be kept). Both must be written down and dated before any ablation run starts.
5. **Replicate Count (optional):** isolated runs per variant. Default 3.
6. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 3 (Real Briefs) or input 4 (Scoring Rubric and Keep Threshold) is missing, synthetic, or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 1 or 2 is missing, also return `HOLD: Research Required`. Never invent briefs, never grade from memory, and never set the keep threshold after seeing results. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: determinism ladder and ablation-before-keeping standard (2026-12-29): every rule is either mechanically checkable, a matter of judgment, or a human gate; prose is kept only when a measured, blinded comparison shows it lifts outcomes.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[MEASURED]` a result from a recorded run; `[PROPOSED]` a candidate not yet verified; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Determinism ladder.** A rule that a script, schema, regular expression, parser, count, or structural validator can verify is `checkable`. A rule that needs contextual reasoning or trade-off evaluation is `judgment`. A rule that needs explicit owner approval, a taste call, or an irreversible external decision is `human-gate`.
  2. **Checks beat requests.** A checkable rule guarded only by prose is a request. It is a candidate to move into a deterministic check, placed at the earliest stage that can catch the failure.
  3. **No prose over code.** Prose that only restates what an existing check already enforces adds length without adding control, and is flagged for removal.
  4. **Only a measured run decides prose.** An inventory or heuristic tag proposes candidates; it never declares a prose section dead. A section is pruned only after the blinded ablation shows it does not lift the rubric.
  5. **Pre-registration.** The rubric, keep threshold, variants, briefs, and replicate count are fixed and dated before the first run. Changing any of them after results are seen invalidates the run.
  6. **Recurring failures become checks.** When the same failure repeats across runs or variants, the fix is a new deterministic check or a structural change, not another paragraph of instruction.
  7. **Model-agnostic and tool-agnostic.** Runs may use any execution environment and any grader the requester chooses; the report never names or requires a specific AI model, vendor, or tool.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On any missing required input, output `HOLD: Research Required` with each gap named, and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

### Stage 1: Rule Inventory and Determinism Tagging
1. Split the Target Skill by section.
2. Extract every normative rule or constraint (every must, must not, always, never, required, stop, or equivalent statement), one row per rule, with its section and line or locator.
3. Tag each rule `checkable`, `judgment`, or `human-gate`, with a one-line reason.
4. For each `checkable` rule, record guard status against the Existing Check Inventory: `GUARDED` (an existing check enforces it), `PARTIAL` (a related check exists but does not enforce this exact rule), or `UNGUARDED`.
5. For each `judgment` and `human-gate` rule, record whether it is stated once, clearly, and in the section where the decision happens.

### Stage 2: Earliest Deterministic Check and Redundant Prose Removal
1. For every `UNGUARDED` or `PARTIAL` `checkable` rule, propose the simplest deterministic check (a count, a pattern match, a schema field, a presence test, a structural validator) and name the earliest workflow stage that can catch the failure. Mark each proposal `[PROPOSED]` until it has been observed failing on a real defect example.
2. Flag every prose passage that merely restates a rule already enforced by an existing check. Propose its removal, keeping at most a pointer to the check where a reader needs orientation.
3. Do not convert `judgment` or `human-gate` rules into checks. Record them as candidates for the ablation in Stage 3.
4. Hand each proposed check to `regression-guardrail-mining` when a past defect example exists, so the check is accepted only after it is seen failing (red) and passing (green).

### Stage 3: Blinded Ablation Protocol
1. **Build three variants** of the Target Skill:
   - **Full:** the current skill text, unchanged.
   - **Domain-Only:** judgment and domain heuristics kept; redundant process prose and prose that restates checkable rules removed.
   - **Minimal:** the stripped baseline: inputs, output contract, and human gates only.
   Record exactly which sections each variant keeps or removes.
2. **Pre-register the keep rule** before any run: a prose section is kept only if the variant that contains it beats the leaner variant without it by at least the pre-registered keep threshold on the pre-registered rubric, across the isolated runs. Ties and differences below the threshold go to the leaner variant.
3. **Run** each variant on each Real Brief, with the Replicate Count isolated runs per variant (default 3). Isolated means each run starts fresh, with no memory of other runs or variants.
4. **Grade blind:** shuffle and anonymize all outputs so the grader cannot see which variant or run produced each one; grade each against the pre-registered rubric; then unblind and tabulate.
5. **Decide** per section: `KEEP`, `PRUNE`, or `MOVE TO CHECK`, with the measured scores.
6. **Recurring failures:** list every failure that appears in two or more runs, and propose a deterministic check or structural change for each instead of new prose.

### Mandatory Structured Output Contract
```
# Skill Prose Ablation and Determinism Audit Report
Target Skill: <slug, version, date>
Existing Check Inventory: <count and list, or "none">
Real Briefs: <1 to 2 briefs, source and date>
Scoring Rubric and Keep Threshold: <rubric name, threshold, pre-registration date>
Replicate Count: <n, default 3>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Rule Inventory and Determinism Tags
| # | Section | Rule (short) | Tag (checkable / judgment / human-gate) | Guard status (GUARDED / PARTIAL / UNGUARDED / n/a) | Reason |
|---|---|---|---|---|---|

## 2. Check Candidates and Redundant Prose
| # | Rule | Proposed deterministic check | Earliest stage | Status |
|---|---|---|---|---|
| # | Section | Prose that restates an existing check | Existing check | Proposed removal |
|---|---|---|---|---|

## 3. Ablation Design and Pre-Registration
| Variant | Sections kept | Sections removed |
|---|---|---|
Pre-registered keep rule: <text> | Pre-registered on: <date> | Runs per variant: <n>

## 4. Blind Grading Results
| Brief | Variant | Run 1 | Run 2 | Run 3 | Mean |
|---|---|---|---|---|---|

## 5. Keep / Prune Decisions
| Section | Decision (KEEP / PRUNE / MOVE TO CHECK) | Measured lift vs threshold | Reason |
|---|---|---|---|

## 6. Recurring Failures to Turn into Checks
| Failure | Runs or variants where seen | Proposed check or structural change | Earliest stage |
|---|---|---|---|

## Handoff
- To skill maintainer for review: <proposed revised skill text, not published>
- To regression-guardrail-mining: <proposed checks needing red-green verification>
- To owner approval: <human-gate decisions>
```

Credit: Library maintainers
END OUTPUT SPEC
Coverage before pruning: list the ways the cases this skill serves can differ, and choose real briefs that differ on them, using more than two where two cannot cover them. A section that none of the briefs called on is untested, so it stays; record it as untested instead of giving it PRUNE. The maintainer or owner decides every removal.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Target Skill, Existing Check Inventory, Real Briefs, and Scoring Rubric and Keep Threshold supplied; otherwise `HOLD: Research Required` with each gap named |
| 2 | Inventory coverage | Every section of the Target Skill scanned; every normative rule has one row |
| 3 | Tagging | Every rule tagged exactly one of `checkable`, `judgment`, `human-gate`, with a reason |
| 4 | Guard status | Every `checkable` rule marked GUARDED, PARTIAL, or UNGUARDED against the Existing Check Inventory |
| 5 | Earliest check | Every UNGUARDED or PARTIAL checkable rule has a proposed check and an earliest stage |
| 6 | Redundant prose | Every passage restating an enforced check is flagged for removal |
| 7 | Pre-registration | Rubric, keep threshold, variants, briefs, and replicate count dated before the first run |
| 8 | Ablation | Three variants, 1 to 2 real briefs, at least 3 isolated runs per variant, blind grading recorded |
| 9 | Keep rule | Every section decision follows the pre-registered keep rule; no section pruned on inventory alone |
| 10 | Recurring failures | Each recurring failure mapped to a check or structural change, not new prose |
| 11 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal script paths, Brand Holotype Model written in full if mentioned, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not publish, version, or approve a revised skill; it proposes changes for the maintainer and owner.
- Does not mine past rejected drafts into guardrails (that is `regression-guardrail-mining`).
- Does not rebuild a process design from first principles; when the audit shows the process itself is wrong, it hands off to a process-first workflow rebuild.
- Does not prune `judgment` or `human-gate` prose without a measured ablation result.
- Does not invent briefs, rubrics, or scores.

## F6 No additions rule
Only the Skill Prose Ablation and Determinism Audit Report at F3, in its section order. No rewritten skill published as final, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Running the audit or issuing keep or prune decisions while Real Briefs or the Scoring Rubric are missing, synthetic, or unconfirmed (must return `HOLD: Research Required`).
- D2: Setting or changing the keep threshold, rubric, or variants after results are seen.
- D3: Declaring a prose section dead from the inventory or a heuristic tag without a measured, blinded ablation.
- D4: Grading outputs that are not anonymized, or running fewer than 3 isolated runs per variant without recording why.
- D5: Adding new prose to fix a recurring failure instead of proposing a check or structural change.
- D6: Embedding a brand name, tagline, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Skill Prose Ablation and Determinism Audit Report with its six sections and handoff block, ending with `Credit: Library maintainers`, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the skill maintainer. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F10 Test hooks
- T1: Real Briefs missing, or only synthetic briefs supplied: returns `HOLD: Research Required` and runs no ablation.
- T2: Scoring Rubric supplied but keep threshold not pre-registered: returns `HOLD: Research Required` naming the keep threshold.
- T3: A checkable rule (for example "the output lists exactly three options") has no existing check: Stage 2 proposes a count check at the earliest stage and marks it `[PROPOSED]`.
- T4: A section scores equal on Full and Domain-Only: the pre-registered keep rule prunes it in favor of the leaner variant.
- T5: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the report field names, the determinism tags, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/skill-prose-ablation-and-determinism-audit/SKILL.md`. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. On any missing required input, especially Real Briefs or the Scoring Rubric and Keep Threshold, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Stage 1: inventory every rule by section and tag each `checkable`, `judgment`, or `human-gate`; record guard status for checkable rules.
3. Stage 2: propose the earliest deterministic check for each unguarded checkable rule; flag prose that restates an existing check for removal.
4. Stage 3: build Full, Domain-Only, and Minimal variants; pre-register the keep rule; run 3 isolated runs per variant on 1 to 2 real briefs; grade blind; decide KEEP, PRUNE, or MOVE TO CHECK per section.
5. Turn recurring failures into proposed checks or structural changes.
6. Run the F4 self-check and hand off the report.

## Handoff Contract
### Upstream Inputs
- Skill maintainer or requester: Target Skill, Existing Check Inventory, Real Briefs, Scoring Rubric and Keep Threshold, optional Replicate Count, optional Project Overlay Rules.
- `regression-guardrail-mining`: Defect-to-Guardrail Ledger and accepted checks, used as part of the Existing Check Inventory.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before a skill version is reviewed for release, after a skill grows through repeated fixes, or when the same failure keeps returning despite added instructions.

### Downstream Handoffs
- `regression-guardrail-mining`: receives proposed checks and recurring failures, and accepts a check only after red-green verification on a real defect example.
- Skill maintainer: receives the proposed revised skill text (pruned prose, pointers to checks) for review; publication follows the project's own release process.
- Process-first workflow rebuild: when the audit shows the underlying process design, not the prose, is the cause, hand off for a rebuild of the process itself.
- Owner approval: human-gate decisions stay with the owner.
- `publishing-qa`: may confirm that a revised skill carries its audit record before release.

## Worked Example (brand-agnostic)
Input: Target Skill is a generic "support reply drafting" skill, v0.3.0, used by a customer support team. Existing Check Inventory: a length limit check and a required-fields check. Real Briefs: two real support tickets from last month with their expected replies. Scoring Rubric: accuracy, tone fit, and resolution clarity, each 0 to 5. Keep threshold: a mean lift of at least 0.5 points. Replicate Count: 3.

Illustrative result (abridged):
- Stage 1: 22 rules; 9 `checkable`, 11 `judgment`, 2 `human-gate`. Of the 9 checkable rules, 4 GUARDED, 2 PARTIAL, 3 UNGUARDED.
- Stage 2: proposed a required-field presence check for the ticket reference number at the drafting stage; flagged 3 paragraphs that restate the length limit check for removal.
- Stage 3: Full mean 12.1, Domain-Only mean 12.0, Minimal mean 9.4. Domain-Only is within the threshold of Full, so the leaner Domain-Only text is kept; Minimal falls well below, so the judgment sections it removed are kept.
- Recurring failure: replies omit the next step in 4 of 9 runs; proposed a structural check that the reply ends with a next-step line, instead of adding a reminder paragraph.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 rule inventory, determinism tagging, earliest-check proposal, redundant prose removal, and blinded ablation protocol with a pre-registered keep rule.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
