---
name: marketing-ai-adoption-readiness
legacy_id: SK-AI-001
version: "1.0.3"
description: "Corporate marketing AI adoption diagnostic and workflow scoping for Japanese in-house teams. Starts from corporate-marketing-intake and Stage 0 root problem, audits marketing workflows to separate high-leverage AI tasks from high-risk or low-fit tasks, sets human-in-the-loop checkpoints, and blocks AI-for-AI's-sake rollouts. Strictly model-agnostic and tool-agnostic."
---

# Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping)

## F1 Header block
Skill ID: this skill | Skill: Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: Stage 1 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams (B2B, B2C, SaaS, and brand organizations).
Scope statement: this skill produces only the seven-field AI Adoption Readiness Record specified at F3 (Stage 0 root-problem and organizational context verification, marketing workflow inventory and AI-fit matrix, human-in-the-loop checkpoints and accountability map, adoption blockers and anti-AI-for-AI's-sake gate verdict, scope boundaries and exclusions, Stage 1 to Stage 2 handoff contract to `corporate-ai-marketing-guidelines`, and boss-ready line with immediate next action). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or vendors, and works inside whatever tool or model the corporate marketer already uses. It does not draft internal governance rules (Stage 2 `corporate-ai-marketing-guidelines`), lock executive sign-off (Stage 3 `rapid-daci-decision-roles` and `boss-agreement-kit`), set text quality standards (Stage 4 `ai-output-quality-and-voice-control`), or audit external vendor contracts (Chain C9). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] library original corporate adoption diagnostic built for Chain C12 in Marketer Problem-Spectrum Chain Router v4 (2026-12-28), anchored on `corporate-marketing-intake` (v1.0.1) for verified organizational facts and `front-door-triage` (v0.3.0, Row 6A) for deterministic routing. No external author doctrine is claimed.
- Tool and model neutrality rule: every assessment criterion evaluates the marketing task, its risk profile, and the team's human verification capacity, never a named AI vendor or model.
- Evidence labels: [SUPPLIED] verified internal workflow logs, headcount, incident records, or stakeholder facts from `corporate-marketing-intake` / Stage 0 with source and date; [Local] local readiness scoring structure and gate rules.
- Absent evidence is written "not supplied" (in Japanese reader text: 材料なし), never guessed or filled from industry benchmarks. An executive directive to "introduce AI" is recorded in Field 1 as a stakeholder request, never treated as proof of a verified workflow bottleneck.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Marketing AI Adoption Readiness (Corporate Diagnostic and Workflow Scoping)** (`marketing-ai-adoption-readiness`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Corporate marketing AI adoption diagnostic and workflow scoping for Japanese in-house teams. Starts from corporate-marketing-intake and Stage 0 root problem, audits marketing...):

1. **Current org structure, roles, and workload baseline**: Verified headcount, role charters, decision-rights map, and time-allocation audit across internal staff and external partners (dated within 90 days).
2. **Skill-maturity and capability-gap diagnosis**: Dated team self-assessments, manager evaluations, or work-sample audits showing concrete skill gaps (dated within 6 months).
3. **Business strategy and marketing-mandate alignment**: Confirmed 12-month commercial priorities, executive expectations, and budget/hiring constraints (current fiscal year).
4. **Existing workflow, tooling, and governance inventory**: Current approval paths, external-partner contracts, and policy or compliance requirements (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (org/workload baseline audit, skill-gap work-sample assessment, and leadership mandate/budget confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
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
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AR1. Did Field 1 verify a concrete Stage 0 workflow bottleneck from supplied facts rather than accepting "we should adopt AI" as sufficient justification?
- AR2. Did Field 2 evaluate every scoped workflow across all five matrix dimensions (frequency, error cost, data sensitivity, verification burden, leverage) and assign exactly one disposition (`AI-CANDIDATE (HITL)`, `HUMAN-ONLY`, `BLOCKED / HOLD`)?
- AR3. Does every `AI-CANDIDATE (HITL)` workflow in Field 3 name a human input owner, mandatory review checkpoint, reviewer with stop authority, and fallback workflow, except in Provisional Executive Draft Mode, where `[REVIEWER PLACEHOLDER - TO BE APPOINTED AT EXECUTIVE MEETING]` satisfies the reviewer field for skeleton drafting only?
- AR4. Did Field 4 issue one exact readiness verdict (`GO TO GUIDELINES`, `PILOT ONLY (PROBE FIRST)`, `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`, or `HOLD / NO-GO`), honoring `probe_first_mode: true` for Complex cases and hard-blocking "AI for AI's sake" rollouts?
- AR5. Are zero specific AI model names, vendor names, model rankings, or vendor comparisons present anywhere in the output?
- AR6. Does Field 6 emit all required handoff fields for `corporate-ai-marketing-guidelines` (Stage 2), and are C9/C6/C10/C1 boundaries respected?
- AR7. Are zero facts invented, all missing inputs marked "not supplied" / 材料なし, and the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Recommending, naming, ranking, or comparing specific AI models or model vendors; approving an "AI for AI's sake" rollout without a verified workflow bottleneck; bypassing `corporate-marketing-intake` when organizational facts are thin; drafting full legal/company guidelines inside Stage 1 (belongs to Stage 2 `corporate-ai-marketing-guidelines`); auditing external AI-vendor quotes or contracts (belongs to C9); editing a single article (belongs to C6); softening a `HOLD / NO-GO` verdict into an ungoverned pilot; inventing time-savings estimates or benchmark numbers.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no vendor comparison tables, no model-selection advice, and no downstream guideline text drafted inside Stage 1.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming or recommending a specific AI model or vendor.
- D10/D11 (structure): omitting any of the seven F3 fields or handoff fields.
- D13 (scope drift): writing full governance policies (Stage 2) or prompt templates (Stage 4) inside Stage 1.
- D17 (strength inflation): approving `GO TO GUIDELINES` when no verified bottleneck exists or when facts are thin.
- D19 (fact provenance): inventing team hours, error rates, or time savings not supplied in the case record.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 7, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AR1 to AR7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified 7-field AI Adoption Readiness Record is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is also requested and rendering is available, verify readability, zero clipping/overlap, `#FFFFFF` ground, `#111111` text, and single `#C62128` accent.

## F10 Test hooks
- T1 (AI for AI's sake): Executive asks team to "use AI everywhere" with zero bottleneck data and no reviewer capacity -> Field 4 issues `HOLD / NO-GO` and blocks rollout until a verified bottleneck and named reviewers exist.
- T2 (Corporate B2B team with verified bottleneck): Team spends 15 hours/week drafting recurring webinar follow-ups and blog outlines while legal/pricing copy stays high-risk -> Field 2 separates `AI-CANDIDATE (HITL)` from `HUMAN-ONLY`, Field 3 sets HITL checkpoints, Field 4 issues `GO TO GUIDELINES`, Field 6 hands off to `corporate-ai-marketing-guidelines`.
- T3 (Complex domain with internal resistance): `probe_first_mode: true` -> Field 4 issues `PILOT ONLY (PROBE FIRST)` scoped to 1 to 2 low-risk workflows before team-wide rollout.
- T4 (External vendor quote audit): Requester asks to evaluate an external AI agency proposal -> Field 5 redirects to C9 (`quote-and-proposal-audit`).

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where Field 1, Field 5, or Field 6 handoff contracts require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Procedure
1. Inspect the RouteRecord (`matched_row: 6A`) and verified `corporate-marketing-intake` fact sheet; confirm Stage 0 root problem and check for E1 (strategy problem -> C1) or thin facts (return to `corporate-marketing-intake`).
2. Inventory all scoped marketing workflows and score each across the five matrix dimensions (Field 2); assign `AI-CANDIDATE (HITL)`, `HUMAN-ONLY`, or `BLOCKED / HOLD`.
3. Define human input owner, mandatory review checkpoint, stop authority, and fallback for every `AI-CANDIDATE (HITL)` workflow (Field 3).
4. Compile blockers and apply the anti-"AI for AI's sake" gate to issue `GO TO GUIDELINES`, `PILOT ONLY (PROBE FIRST)`, `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`, or `HOLD / NO-GO` (Field 4).
5. Confirm C9/C6/C10/C1 boundaries and tool/model neutrality (Field 5).
6. Emit the complete Stage 1 -> Stage 2 `AI Adoption Readiness Record` handoff (Field 6) and boss-ready line with next action (Field 7).
7. Run F4 self-check (AR1 to AR7), verify zero model/vendor names, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Elements
1. Stage 0 root-problem and organizational context verification
2. Marketing workflow inventory and five-dimension AI-fit matrix
3. Human-in-the-loop checkpoints and accountability map
4. Adoption blockers and anti-"AI for AI's sake" gate verdict
5. Scope boundaries and tool/model-neutrality guard
6. Stage 1 to Stage 2 handoff contract (`AI Adoption Readiness Record`)
7. Boss-ready line and immediate next action

## Changelog
- v1.0.0 (2026-12-28): Initial production release for Chain C12 Stage 1 (`this skill`). Built strictly model-agnostic and tool-agnostic with Stage 0 bottleneck verification, five-dimension workflow matrix, HITL accountability map, hard anti-"AI for AI's sake" gate, and clean handoff to `corporate-ai-marketing-guidelines`.
- v1.0.1 (2026-12-28, UX-C12-01, UX-C12-02): Added Provisional Executive Draft Mode (`PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)`) with Assumption Ledger and reviewer placeholder for executive-meeting prep; converted terminal PNG hard gate to dual-mode Markdown default + optional PNG; added 3-4 plain-Japanese questions/turn pacing cap.
- v1.0.2 (2026-12-28, BC-R2-007, BC-R2-003): Added `PROVISIONAL SKELETON (DO NOT ROLL OUT - PENDING REVIEWER APPOINTMENT)` to the AR4 and Procedure step 4 verdict lists; allowed `[REVIEWER PLACEHOLDER - TO BE APPOINTED AT EXECUTIVE MEETING]` to satisfy the reviewer field in Provisional Executive Draft Mode (Field 2 `BLOCKED / HOLD` and AR3) for skeleton drafting only; marked the terminal PNG optional in AR7 and Procedure step 7.

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `marketing-ai-adoption-readiness` is **complete** once the verified 7-field readiness record and workflow table are delivered in copy-pasteable Japanese Markdown ready for ringi/executive document paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block ringi or guideline drafting on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the readiness verdict, workflow disposition counts (`AI-CANDIDATE`, `HUMAN-ONLY`, `BLOCKED`), key HITL checkpoints, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or readiness verdict.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
