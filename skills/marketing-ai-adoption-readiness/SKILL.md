---
name: marketing-ai-adoption-readiness
legacy_id: SK-AI-001
version: "1.0.5"
description: "Corporate marketing AI adoption diagnostic and workflow scoping for Japanese in-house teams. Starts from corporate-marketing-intake and Stage 0 root problem, audits marketing workflows to separate high-leverage AI tasks from high-risk or low-fit tasks, sets human-in-the-loop checkpoints, and blocks AI-for-AI's-sake rollouts. Strictly model-agnostic and tool-agnostic. Use when a marketing team is deciding where AI fits in its work."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping)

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

Before producing any final recommendation, diagnosis, or commitment with **Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping)** (`marketing-ai-adoption-readiness`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Corporate marketing AI adoption diagnostic and workflow scoping for Japanese in-house teams. Starts from corporate-marketing-intake and Stage 0 root problem, audits marketing...):

1. **Current org structure, roles, and workload baseline**: Verified headcount, role charters, decision-rights map, and time-allocation audit across internal staff and external partners (dated within 90 days).
2. **Skill-maturity and capability-gap diagnosis**: Dated team self-assessments, manager evaluations, or work-sample audits showing concrete skill gaps (dated within 6 months).
3. **Business strategy and marketing-mandate alignment**: Confirmed 12-month commercial priorities, executive expectations, and budget/hiring constraints (current fiscal year).
4. **Existing workflow, tooling, and governance inventory**: Current approval paths, external-partner contracts, and policy or compliance requirements (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (org/workload baseline audit, skill-gap work-sample assessment, and leadership mandate/budget confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Stage 0 root-problem and organizational context verification:
- Restate the requester's pain and goal in plain language without jargon, anchored to the verified `corporate-marketing-intake` fact sheet and RouteRecord (`matched_row: 6A`).
- Verify the Stage 0 business bottleneck before proposing any AI workflow: what concrete marketing work is currently slow, inconsistent, overloaded, or stalled, and what supplied evidence proves it.
- Record current organizational state from supplied facts (marking missing items "not supplied"): team size and roles, current AI usage (approved vs. informal shadow usage), existing company rules, known past incidents or quality complaints, and named approval owners.
- If the request turns out to be an unclear marketing strategy or positioning problem rather than an internal AI adoption problem, flag escalation **E1** to Chain C1 and stop.

Field 2. Marketing workflow inventory and AI-fit matrix:
- Audit the marketing team's actual recurring workflows (for example: research synthesis, brief structuring, first-draft owned content, campaign copy variants, internal reporting summaries, customer-facing claims, legal/regulatory statements, pricing/contract approvals) in a structured matrix with five evidence-backed columns:
  1. **Task frequency and volume** (supplied cadence and hours spent).
  2. **Error and reputational cost** (Low / Medium / High: consequence of an undetected mistake).
  3. **Data sensitivity** (Green: public/non-confidential; Amber: internal non-PII; Red: PII, customer data, unreleased financials, NDA/confidential briefs).
  4. **Verification burden** (how fast and reliably a qualified human on the team can verify outputs against primary sources).
  5. **Expected time or quality leverage** (concrete bottleneck relief, or "not supplied").
- Classify every audited workflow into exactly one of three dispositions:
  - `AI-CANDIDATE (HITL)`: repeatable task with verified bottleneck, manageable verification burden, and controllable data sensitivity under human review.
  - `HUMAN-ONLY`: high-stakes judgment, primary-fact creation, final brand/legal sign-off, or tasks where verification takes longer than doing the work directly.
  - `BLOCKED / HOLD`: task touches Red-tier confidential/PII data without enterprise privacy controls, lacks a qualified reviewer, or has no verified bottleneck. Exception: in Provisional Executive Draft Mode, where `[REVIEWER PLACEHOLDER - TO BE APPOINTED AT EXECUTIVE MEETING]` satisfies the reviewer field for skeleton drafting only, a missing reviewer does not by itself make the task `BLOCKED / HOLD`.

Field 3. Human-in-the-loop (HITL) checkpoints and accountability map:
- For every `AI-CANDIDATE (HITL)` workflow, define:
  - **Human input owner**: who supplies primary facts, brief, and constraints before any AI use.
  - **Mandatory review checkpoint**: exact stage where a human verifies facts, compliance, and brand voice before internal or external release.
  - **Named reviewer role and stop authority**: who has explicit authority to reject or hold an output without penalty.
  - **Fallback workflow**: how the task completes if AI assistance is paused or fails quality checks.
- State explicitly that accountability for every published or shared output stays 100% with the named human owner, regardless of which tool or model is used.

Field 4. Adoption blockers, risk register, and anti-"AI for AI's sake" gate verdict:
- List every active blocker (missing guidelines, unapproved shadow usage, unverified data handling, missing reviewer capacity, internal resistance with its stated cause, or absent business bottleneck).
- Issue exactly one readiness gate verdict:
  - `GO TO GUIDELINES`: at least one verified workflow bottleneck exists, `AI-CANDIDATE (HITL)` tasks have named reviewers, and no fatal unmitigated blocker prevents moving to Stage 2 governance design.
  - `PILOT ONLY (PROBE FIRST)`: required whenever `probe_first_mode: true` (Cynefin `Complex`) or when team readiness is mixed; restricts Stage 2 and Stage 4 to a bounded safe-to-fail pilot on 1 to 2 low-risk workflows before any team-wide rollout.
  - `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`: **Provisional Executive Draft Mode (UX-C12-01)**. Fires when a solo/兼務 corporate marketer has a concrete operational task friction to propose at an upcoming executive meeting, lacks formal time logs, and appointing the accountable human reviewer is the exact decision sought at that meeting (and no unmitigated Red-tier data leak is occurring). Allows Stage 2 (`corporate-ai-marketing-guidelines`) to draft a clearly bannered decision-ready guideline skeleton carrying an explicit Assumption Ledger and `[REVIEWER PLACEHOLDER - TO BE APPOINTED AT EXECUTIVE MEETING]`, while keeping live rollout strictly blocked until the reviewer is formally appointed.
  - `HOLD / NO-GO`: mandatory hard-block against "AI for AI's sake" rollouts. Fires whenever (a) zero concrete workflow friction exists even as a provisional hypothesis, (b) Red-tier data exposure is unmitigated, or (c) live rollout is requested without any accountable human reviewer. State what must NOT start plainly as the answer itself.

Field 5. Scope boundaries and exclusions:
- State explicitly what is excluded from this readiness record:
  - Pure external AI-vendor contract, quote, or proposal audits belong to **C9** (`quote-and-proposal-audit`), not C12.
  - Single-article editorial drafting or rewriting belongs to **C6**, not C12.
  - A live public incident caused by AI output belongs to **C10** first, then returns to C12 for rule repair.
  - Specific AI model selection, model rankings, or vendor comparisons are strictly excluded; this record works inside whatever tool or model the organization already uses or approves.

Field 6. Stage 1 to Stage 2 handoff contract (AI Adoption Readiness Record):
- Emit the exact handoff package passed to `corporate-ai-marketing-guidelines` (Stage 2):
  - `readiness_verdict`: `GO TO GUIDELINES` | `PILOT ONLY (PROBE FIRST)` | `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)` | `HOLD / NO-GO`
  - `verified_bottlenecks`: list of evidence-backed workflow bottlenecks
  - `ai_candidate_workflows`: approved candidate tasks with HITL checkpoints and reviewer roles
  - `human_only_workflows`: tasks explicitly kept human-only
  - `blocked_workflows`: tasks held and exact unblock conditions
  - `data_sensitivity_summary`: Green / Amber / Red data classes present in scoped workflows
  - `open_blockers_for_guidelines`: specific risks Stage 2 guidelines and Stage 3 mandate lock must resolve before rollout.
- If `readiness_verdict` is `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`, hand off to Stage 2 strictly to build the bannered executive proposal skeleton with `[REVIEWER PLACEHOLDER]` and an Assumption Ledger (live rollout remains strictly blocked until the reviewer is appointed). If `readiness_verdict` is `HOLD / NO-GO`, state clearly that Stage 2 does not start until the named unblock conditions are met.

Field 7. Boss-ready line and immediate next action:
- One concise sentence the marketing lead can take to an executive sponsor stating which workflows are candidates for governed AI use, which stay human-only, and what gate controls rollout.
- One concrete next action for this week inside stated limits, naming who does it, when, and what owner decision is required.

Credit line, written exactly as the last line of the framework output:
出典：marketing-ai-adoption-readiness「マーケティングAI導入レディネス診断（社内ワークフロー棚卸しと導入可否判定）」はライブラリの独自メソッドです。
END OUTPUT SPEC

## Procedure
1. Inspect the RouteRecord (`matched_row: 6A`) and verified `corporate-marketing-intake` fact sheet; confirm Stage 0 root problem and check for E1 (strategy problem -> C1) or thin facts (return to `corporate-marketing-intake`).
2. Inventory all scoped marketing workflows and score each across the five matrix dimensions (Field 2); assign `AI-CANDIDATE (HITL)`, `HUMAN-ONLY`, or `BLOCKED / HOLD`.
3. Define human input owner, mandatory review checkpoint, stop authority, and fallback for every `AI-CANDIDATE (HITL)` workflow (Field 3).
4. Compile blockers and apply the anti-"AI for AI's sake" gate to issue `GO TO GUIDELINES`, `PILOT ONLY (PROBE FIRST)`, `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`, or `HOLD / NO-GO` (Field 4).
5. Confirm C9/C6/C10/C1 boundaries and tool/model neutrality (Field 5).
6. Emit the complete Stage 1 -> Stage 2 `AI Adoption Readiness Record` handoff (Field 6) and boss-ready line with next action (Field 7).
7. Run F4 self-check (AR1 to AR7), verify zero model/vendor names, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
