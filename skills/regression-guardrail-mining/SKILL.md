---
name: regression-guardrail-mining
version: "1.0.1"
description: "Turns past rejected drafts, failed quality runs, and review findings into checks that catch the same defect again. Use when past failures should become guardrails. Clusters repeat defects by cause, and accepts a check only after it fails on the defect and passes on a corrected example. Holds if past defect records are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Regression Guardrail Mining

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
- Past rejected drafts, failed quality runs, or review findings.

**Outputs**
- Proposed checks, each accepted only after it fails on the defect and passes on a corrected example, plus coverage against the target.

**Failure behaviour**
- If past defect records are missing, hold.

## F1 Header block
Skill slug: regression-guardrail-mining | Skill: Regression Guardrail Mining | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic), with an optional Layer 1 brand-agnostic marketing defect catalog in the appendix | Scope: converting an archive of past rejected drafts, failed quality runs, reader or reviewer findings, and incident notes, in any domain, into verified deterministic guardrails and a tracked coverage ledger.
Scope statement: this skill produces only the Regression Guardrail Mining Report and Defect-to-Guardrail Ledger at F3. It solves one problem: the same defects return across deliverables because each fix stays on the one draft that was rejected. It clusters repeat defects by root cause, proposes the simplest check for each unguarded cluster, and counts a check as a guardrail only after it has been observed failing on the real defect. It does not fix individual drafts, does not publish checks, and does not decide skill prose pruning (that is `skill-prose-ablation-and-determinism-audit`). Every project, brand, or domain specific enters only through explicit generic input slots: Defect Ledger / Review Archive, Current Guardrail Inventory, Coverage Target Bar, Workflow Stage Map, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal script path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## Required Evidence Inputs
Before any mining output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Defect Ledger / Review Archive (required):** past rejected drafts, failed quality runs, review findings, reader-test friction records, or incident notes, each with its source, date, and at least one concrete defect example. If missing, empty, or summarized without concrete examples, stop.
2. **Current Guardrail Inventory (required):** the deterministic checks, validators, linters, schemas, or structural checklists that run today, each with the defect it catches and the stage where it runs. If none exist, the requester must state "none" explicitly; an unstated inventory is treated as missing.
3. **Coverage Target Bar (configurable generic slot):** the share of repeat defect clusters that must be guarded. Default: at least 90% of repeat defect clusters guarded.
4. **Workflow Stage Map (optional):** the ordered stages of the workflow, used to place each check at the earliest stage that can catch its defect.
5. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1 (Defect Ledger / Review Archive) is missing or has no concrete defect examples, stop immediately and return **`HOLD: Research Required`**, naming the missing archive and the records that must supply it. If input 2 is missing, also return `HOLD: Research Required`. Never reconstruct past defects from memory. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: regression-driven guardrail and shift-left standard (2026-12-29): every correction is traced to the step that let the defect through, and a new guardrail counts only after it has been seen catching the real defect.
- Evidence labels (working record only): `[SUPPLIED]` a dated record the requester provides; `[OBSERVED]` a check result recorded on a real example; `[PROPOSED]` a candidate not yet verified; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Root cause, not surface edit.** Cluster defects by the underlying cause (a missing input, a missing definition step, an unenforced structural rule, a stale upstream decision), not by the wording of the fix.
  2. **Seen failing or it does not count.** A check is a guardrail only when a failing fixture drawn from the archive exists and the check has been observed failing on it (red), and passing on a corrected example (green). A rule written only in prose is UNGUARDED.
  3. **Simplest check first.** Prefer a count, presence test, pattern match, schema field, or structural validator over a judgment review, and prefer a check over new prose.
  4. **Shift left.** Place each accepted check at the earliest workflow stage that can detect the defect, so later stages do not spend review effort on it.
  5. **Coverage is measured.** Past-defect guardrail coverage = guarded repeat clusters / total repeat clusters, compared with the Coverage Target Bar.
  6. **Model-agnostic and tool-agnostic.** Checks may be implemented by any mechanism the requester chooses; the report never names or requires a specific AI model, vendor, or tool.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On any missing required input, output `HOLD: Research Required` with each gap named, and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

### Stage 1: Defect Collection and Root-Cause Clustering
1. Collect every past defect from the Defect Ledger / Review Archive with its source, date, and concrete example.
2. Deduplicate symptoms: merge records that describe the same defect in different words.
3. Count occurrences of each defect.
4. Cluster defects by underlying root cause. Give each cluster an ID, a root-cause statement, the member defects, total occurrences, and a severity (high, medium, low) based on impact on the deliverable's objective.
5. Mark a cluster as a repeat cluster when it has two or more occurrences, or when the requester defines repeat differently in Project Overlay Rules.

### Stage 2: Minimal Check and Red-Green Verification Gate
1. For each cluster, record guard status against the Current Guardrail Inventory: `GUARDED` or `UNGUARDED`.
2. For each unguarded cluster, propose the simplest deterministic check, and attach at least one concrete failing example (regression fixture) drawn from the archive.
3. Classify each unguarded cluster as `checkable` or `judgment`. A judgment cluster gets the earliest review question or human gate that can catch it, and stays UNGUARDED for coverage unless a deterministic proxy check is verified.
4. **Mandatory acceptance rule:** accept a new check only after all three hold:
   - **Red:** the check is observed failing on the real defect example.
   - **Green:** the check is observed passing on a corrected example of the same deliverable.
   - **Earliest stage:** the check is placed at the earliest workflow stage that can catch the defect.
   A check that has not been observed failing stays `[PROPOSED]` and the cluster stays UNGUARDED.

### Stage 3: Guardrail Coverage Tracking and Prioritized Backlog
1. Compute past-defect guardrail coverage = guarded repeat clusters / total repeat clusters, as a percentage. If the ledger supplies severity weights, also report weighted coverage, and state which figure is compared with the bar.
2. Compare coverage with the Coverage Target Bar (default at least 90%). Report `MEETS_TARGET` or `BELOW_TARGET`.
3. List all unguarded clusters prioritized by severity x frequency, each with its proposed check or review question and next action.
4. Output the Defect-to-Guardrail Ledger.

### Mandatory Structured Output Contract
```
# Regression Guardrail Mining Report
Defect Ledger / Review Archive: <source, date range, record count>
Current Guardrail Inventory: <count and list, or "none">
Coverage Target Bar: <value, default at least 90%>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Root-Cause Clusters
| Cluster ID | Root cause | Member defects | Occurrences | Severity | Repeat cluster (yes / no) | Guard status |
|---|---|---|---|---|---|---|

## 2. Proposed Checks and Red-Green Verification
| Cluster ID | Proposed simplest check | Failing fixture (source) | Red observed (yes / no) | Green observed (yes / no) | Earliest stage | Status (ACCEPTED / PROPOSED) |
|---|---|---|---|---|---|---|

## 3. Coverage
Guarded repeat clusters: <n> / Total repeat clusters: <n> = <coverage>%
Coverage Target Bar: <value> | Verdict: MEETS_TARGET | BELOW_TARGET

## 4. Prioritized Unguarded Backlog
| Priority | Cluster ID | Severity x frequency | Checkable or judgment | Proposed check or review question | Next action |
|---|---|---|---|---|---|

## 5. Defect-to-Guardrail Ledger
| defect_id | source | defect | occurrences | root_cause_cluster | guardrail_check | failing_fixture | seen_failing | seen_passing_corrected | earliest_stage | guarded |
|---|---|---|---|---|---|---|---|---|---|---|

## Handoff
- To check owner: <accepted checks and their earliest stages>
- To skill-prose-ablation-and-determinism-audit: <accepted checks for the Existing Check Inventory; prose-only rules>
- To publishing-qa or release gate: <coverage verdict and blocking unguarded clusters>
```

Credit: Library maintainers
END OUTPUT SPEC

## Appendix: Optional Layer 1 Marketing Defect Catalog (brand-agnostic starter taxonomy)
Optional. Use only when the deliverables are marketing deliverables and the archive is thin. It is a starter taxonomy for clustering, never a substitute for the Defect Ledger / Review Archive, and it never counts toward coverage by itself.
| Class | Defect class | Typical root cause | Typical simplest check |
|---|---|---|---|
| M1 | Missing evidence citation | Claim written without a source record | Presence test: every factual claim has a source and date |
| M2 | Unverified or stale claim | Source not re-checked before drafting | Date test: cited source within its recency rule |
| M3 | Formatting or punctuation artifact | Leftover characters after edits or token removal | Pattern match for stray spaces, doubled punctuation, or broken markup |
| M4 | Placeholder leakage | Template field not filled before review | Pattern match for placeholder markers and unfilled brackets |
| M5 | Broken call-to-action alignment | Closing action differs from the locked objective or target action | Structural test: closing action matches the locked target action |
| M6 | Count or list mismatch | Declared item count differs from listed items | Count parity test |
| M7 | Undefined internal reference | Text points to a step, item, or section not defined in the deliverable | Reference resolution test |
| M8 | Duplicated block | Same preview, summary, or list repeated | Duplicate block detection within a window |
| M9 | Missing proof of a promised result | Result described hypothetically instead of shown | Presence test for a verbatim output or recorded result |
| M10 | Stale upstream dependency | Upstream strategy, reader, or objective changed after the draft | Dependency freshness test against upstream record dates |
| M11 | Internal jargon in reader-facing copy | Draft written for reviewers, not readers | Term list match against a reader-facing banned-term list |

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Defect Ledger / Review Archive with concrete examples and Current Guardrail Inventory supplied; otherwise `HOLD: Research Required` with each gap named |
| 2 | Collection | Every archived defect recorded with source, date, and example |
| 3 | Clustering | Symptoms deduplicated; clusters defined by root cause, not surface edit |
| 4 | Fixtures | Every proposed check has at least one concrete failing example from the archive |
| 5 | Red-green | Every ACCEPTED check observed failing on the defect example and passing on a corrected example |
| 6 | Earliest stage | Every ACCEPTED check placed at the earliest stage that can catch the defect |
| 7 | Coverage | Coverage computed as guarded repeat clusters / total repeat clusters and compared with the Coverage Target Bar |
| 8 | Backlog | All unguarded clusters listed, prioritized by severity x frequency, each marked checkable or judgment |
| 9 | Ledger | Defect-to-Guardrail Ledger complete; prose-only rules marked unguarded |
| 10 | Optional catalog | Appendix used only as a starter taxonomy and never counted as coverage |
| 11 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal script paths, Brand Holotype Model written in full if mentioned, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not fix or rewrite individual rejected drafts.
- Does not publish, deploy, or approve checks; it proposes and verifies them for the check owner.
- Does not decide which skill prose to prune (that is `skill-prose-ablation-and-determinism-audit`).
- Does not approve release; it reports coverage to `publishing-qa` or the release gate.
- Does not invent past defects or fixtures.

## F6 No additions rule
Only the Regression Guardrail Mining Report and Defect-to-Guardrail Ledger at F3, in section order, plus the optional appendix when used. No draft rewrites, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing clusters, checks, or coverage while the Defect Ledger / Review Archive is missing or has no concrete examples (must return `HOLD: Research Required`).
- D2: Marking a check ACCEPTED or a cluster GUARDED before the check is observed failing on the real defect example.
- D3: Accepting a check without a green result on a corrected example, or placing it later than the earliest stage that can catch the defect.
- D4: Clustering by surface edit instead of root cause.
- D5: Counting a prose-only rule, or an appendix catalog class, as a guardrail.
- D6: Embedding a brand name, tagline, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Regression Guardrail Mining Report with its five sections and handoff block, ending with `Credit: Library maintainers`, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the check owner. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F10 Test hooks
- T1: No past defect or review records supplied: returns `HOLD: Research Required` and mines nothing.
- T2: A proposed check has a failing fixture but has not been run on it: status stays PROPOSED and the cluster stays UNGUARDED.
- T3: A check fails on the defect example but also fails on the corrected example: not accepted; revise the check.
- T4: Coverage computed below the Coverage Target Bar: verdict BELOW_TARGET with the unguarded backlog prioritized.
- T5: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the report field names, the ledger column names, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/regression-guardrail-mining/SKILL.md`. Layer 0 universal meta-process, with an optional Layer 1 brand-agnostic marketing defect catalog. Strictly project-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If the Defect Ledger / Review Archive is missing or has no concrete examples, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Stage 1: collect defects, deduplicate symptoms, count occurrences, and cluster by root cause.
3. Stage 2: mark guard status; propose the simplest check and a failing fixture for each unguarded cluster; accept only after red, green, and earliest-stage placement.
4. Stage 3: compute coverage against the Coverage Target Bar; build the prioritized unguarded backlog and the Defect-to-Guardrail Ledger.
5. Run the F4 self-check and hand off the report.

## Handoff Contract
### Upstream Inputs
- Reviewer, quality owner, or requester: Defect Ledger / Review Archive, Current Guardrail Inventory, optional Coverage Target Bar, optional Workflow Stage Map, optional Project Overlay Rules.
- Reader tests, review rounds, and failed quality runs: rejected drafts and findings with concrete examples.
- `skill-prose-ablation-and-determinism-audit`: proposed checks and recurring failures that need red-green verification.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: after every review round, reader test, or quality run that rejects a deliverable, and before a release gate is updated.

### Downstream Handoffs
- Check owner: receives ACCEPTED checks with fixtures and earliest stages for implementation.
- `skill-prose-ablation-and-determinism-audit`: receives accepted checks for its Existing Check Inventory, and prose-only rules that remain unguarded.
- `publishing-qa`: receives the coverage verdict and any blocking unguarded clusters before release.
- Release gate owner: receives accepted checks to add at their earliest stages.
- Process-first workflow rebuild: when clusters trace to a broken process design rather than a missing check, hand off for a rebuild of the process itself.

## Worked Example (brand-agnostic)
Input: a generic online education company reviews its course landing pages. Defect Ledger / Review Archive: 14 review findings from the last two months, each with the rejected draft. Current Guardrail Inventory: a broken-link check and a placeholder check. Coverage Target Bar: default, at least 90%.

Illustrative result (abridged):
- Stage 1: 14 findings deduplicated to 9 defects, grouped into 6 root-cause clusters, 5 of them repeat clusters.
- Stage 2: cluster R2 (declared "3 bonuses" but lists 2) gets a count parity check; red observed on the archived draft, green observed on the corrected draft, placed at the drafting stage: ACCEPTED. Cluster R4 (closing action differs from the page objective) gets a structural alignment check; not yet run on its fixture: PROPOSED, stays UNGUARDED.
- Stage 3: guarded repeat clusters 4 / 5 = 80%, below the 90% bar: BELOW_TARGET. Backlog priority 1: R4, high severity, checkable.
- Ledger: R4 row records guardrail_check as proposed, seen_failing no, guarded no.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 defect collection, root-cause clustering, red-green check acceptance, earliest-stage placement, and coverage tracking against a configurable Coverage Target Bar, with an optional Layer 1 brand-agnostic marketing defect catalog.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
