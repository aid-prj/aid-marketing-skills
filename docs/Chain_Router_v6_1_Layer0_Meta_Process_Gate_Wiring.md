# Chain Router v6.1 Layer 0 Meta-Process Gate Wiring (Additive Addendum to Router v6)

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace
**Type:** Additive addendum. Router v6 is not edited by this document. Parallel router PRs (such as research-gate wiring, C6 growth-loop upgrades, and C1/C2 gate updates) can land without merge conflict because every rule here is written as a cross-chain stage gate or an additive contract referencing v6 stages by number.
**Scope:** 100% brand-agnostic, domain-agnostic, model-agnostic, and tool-agnostic. Any organization's voice, visual identity, or governance overlay enters only through generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).

## 0. Purpose and Trigger Context

Router v6 (`docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`) routes an incoming marketing problem to one pre-built chain across C1 to C21 and runs that chain stage by stage. However, Router v6 does not yet wire the four Layer 0 universal meta-process skills merged in PR #53 (`v1.0.0`, 2026-12-29):

1. `pre-flight-skill-discovery` (`skills/pre-flight-skill-discovery/SKILL.md`, v1.0.0)
2. `delegation-contract-enforcer` (`skills/delegation-contract-enforcer/SKILL.md`, v1.0.0)
3. `first-glance-taste-and-craft-critique` (`skills/first-glance-taste-and-craft-critique/SKILL.md`, v1.0.0)
4. `root-cause-before-action` (`skills/root-cause-before-action/SKILL.md`, v1.0.0)

Without these four gates wired across C1 to C21, four repeatable execution failures survive even when domain skills exist:
- Teams build from memory instead of scanning the actual skill and template inventory, silently skipping governing skills or proposing duplicate rules.
- Delegated handoffs to internal teammates, agencies, contractors, or AI workers paraphrase governing skills in vague briefs, and returns are accepted without proof that required skills, templates, or gates ran.
- Rendered visuals, slides, diagrams, and long-form documents pass mechanical checklists while still looking like rough prototypes at first glance.
- When an output fails a gate or draws criticism, teams immediately patch the symptom or bolt on another rule instead of diagnosing the root cause.

This addendum wires all four Layer 0 skills as cross-chain stage gates (`L0-G1` through `L0-G4`) across all 21 chains (C1 to C21), defines explicit stage-to-stage handoff contracts, and strengthens Chain 12 (Marketing AI Adoption, Governance and Output Quality) for corporate marketing teams.

### 0.1 Sources Inspected (on `main`)

| Source | Path / Ref | Version |
|---|---|---|
| Router v6 | `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md` | v6 |
| Pre-Flight Skill Discovery | `skills/pre-flight-skill-discovery/SKILL.md` | v1.0.0 (2026-12-29) |
| Delegation Contract Enforcer | `skills/delegation-contract-enforcer/SKILL.md` | v1.0.0 (2026-12-29) |
| First-Glance Taste and Craft Critique | `skills/first-glance-taste-and-craft-critique/SKILL.md` | v1.0.0 (2026-12-29) |
| Root Cause Before Action | `skills/root-cause-before-action/SKILL.md` | v1.0.0 (2026-12-29) |

### 0.2 Composition with Evidence Gates

Each of the four Layer 0 skills already runs `decision-research-readiness-gate` as its Stage 0 evidence gate and halts with `HOLD: Research Required` when any required evidence input is missing or unconfirmed. These four gates therefore compose cleanly with the v6.1 research-gate wiring addendum: evidence readiness governs whether a gate can run, while `L0-G1` through `L0-G4` govern discovery, delegation fidelity, rendered craft, and failure routing.

---

## 1. Cross-Chain Gate Placement Map (Chains C1 to C21)

Every chain in Router v6 (C1 through C21) inherits four cross-chain Layer 0 stage gates. No chain needs to copy or restate their rules; the chain simply invokes each gate at its trigger point.

| Gate ID | Skill Slug and Version | Exact Trigger Point Across C1 to C21 | Core Output Record | Blocking Rule |
|---|---|---|---|---|
| **L0-G1** | `pre-flight-skill-discovery` v1.0.1 | **Chain entry** (immediately after `R8 RouteRecord` locks the chain, before Stage 1 builds or delegates) AND **before any stage** starts a non-trivial deliverable, revision, re-render, delegation, or new skill/rule proposal | `Pre-Flight Skill Discovery Record` (with locked `Execution Manifest`) | No stage builds, delegates, or proposes a new rule/skill until `Execution Manifest` is locked from a literal inventory scan. |
| **L0-G2a** | `delegation-contract-enforcer` v1.0.0 (Dispatch) | **Before dispatching** any stage-to-stage handoff or within-stage task delegated to a worker, subagent, teammate, contractor, agency, or external agent | `Delegation Contract Record` (Sections 1 and 2: Five-Part Handoff Contract + Dispatch Check) | No brief is sent unless `Dispatch decision = DISPATCH` (all 5 parts present, exact `SKILL.md` and template paths verified, zero paraphrased summaries). |
| **L0-G2b** | `delegation-contract-enforcer` v1.0.0 (Return) | **On return** of any delegated work, before passing the returned artifact to domain gates, `L0-G3`, or `Owner for confirmation` | `Delegation Contract Record` (Sections 3 and 4: Return Check + Return Decision) | If `Proof-of-Execution Provenance Manifest` is missing, incomplete, or shows any `skipped`, `failed`, or `unknown` item, return is `REJECTED AND REDIRECTED` before the owner sees it. |
| **L0-G3** | `first-glance-taste-and-craft-critique` v1.0.1 | **Before presenting** any rendered visual, slide, diagram, chart, carousel, graphic, landing-page mockup, or long-form document to its owner, reviewer, or audience (and after every rebuild), immediately prior to Owner sign-off / `publishing-qa` | `First-Glance Critique Record` (Cold Inspection, Three First-Glance Questions, Verdict, Rounds) | Artifact is presented as ready only when all three questions receive a clear `yes` (a hesitant `maybe` counts as `no`) and required `Domain Taste and Design Gates` pass. `FAIL` triggers template-based rebuild, never cosmetic patching. |
| **L0-G4** | `root-cause-before-action` v1.0.0 | **On any flagged flaw**, rejected output, failed stage gate (including `L0-G1`, `L0-G2b`, `L0-G3`, `publishing-qa`, or domain gates), or impulse to add a new rule or skill | `Root Cause Triage Record` (Diagnostic Pause, File Inspection, Classification, Routing, Verification) | Mandatory pause before any edit or new rule. Classify into exactly one primary bucket (`Wrong Objective`, `Missing Skill`, `Unwired Skill`, `Skipped Skill`) and apply strictly the matching remedy. |

### 1.1 Chain-by-Chain Application Matrix (C1 to C21)

Every chain runs `L0-G1` at entry and `L0-G4` on any failure. `L0-G2` fires whenever any stage is delegated, and `L0-G3` fires before presenting any rendered deliverable. The table below maps the primary stage checkpoints for each v6 chain.

| Chain | Chain Name (Router v6) | L0-G1 Entry / Pre-Build | L0-G2 Delegated Handoffs | L0-G3 Rendered Presentation Gate | L0-G4 Failure Triage Return |
|---|---|---|---|---|---|
| **C1** | Root-Problem to Strategy and Decision (Default) | After R8, before Stage 1 diagnosis; before strategy deck/memo build | Any delegated research, synthesis, or executive deck production | Before presenting executive strategy memo or deck to Owner | On rejected strategy diagnosis, failed decision gate, or flawed deck |
| **C2** | Brand Positioning, Architecture and Differentiation Rebuild | After R8, before positioning/brand-architecture build | Delegated competitor/customer research or brand-system authoring | Before presenting positioning deck, brand architecture visual, or voice guide | On positioning conflict, rejected brand document, or skipped voice rule |
| **C3** | Funnel, Growth and Conversion Bottleneck Fix | After R8, before funnel diagnosis and experiment build | Delegated analytics audit, page redesign, or test asset creation | Before presenting funnel diagnosis report, wireframes, or experiment brief | On invalid diagnosis, failed measurement check, or rejected redesign |
| **C4** | New Product, Category and Market Entry Launch | After R8, before WTP interviews, synthesis, and launch pack | Delegated interview synthesis, pricing work, or launch creative | Before presenting launch strategy deck or customer-facing launch assets | On failed validation gate or rejected launch package |
| **C5** | Campaign, Creative and Media Execution | After R8, before brief reconciliation and creative/media build | **High frequency:** agency, contractor, media, and creative handoffs | Before presenting campaign deck, ad visuals, carousels, or landing creatives | On off-brief creative, skipped template, or failed pre-flight check |
| **C6** | Owned Content, SEO/GEO and Organic Distribution Engine | After R8, before content calendar, article, and social suite builds | **High frequency:** writers, editors, designers, and AI content workers | Before presenting long-form articles, diagrams, slides, or social packets (prior to `publishing-qa`) | On AI-sounding prose, failed visual/CTA gate, or skipped voice standard |
| **C7** | Retention, Churn and Customer Expansion | After R8, before churn diagnosis and retention playbook build | Delegated customer health analysis or lifecycle message authoring | Before presenting retention playbook, executive review deck, or lifecycle templates | On ungrounded churn diagnosis or rejected lifecycle messaging |
| **C8** | Pricing, Commercial Offer and Revenue Economics | After R8, before pricing research, tiering, and proposal audit | Delegated pricing modeling or offer-sheet design | Before presenting pricing memo, tier comparison table, or commercial proposal | On failed unit-economics check or rejected pricing deck |
| **C9** | Agency, Vendor, Budget and Proposal Audit | After R8, before mandate lock and vendor audit | Delegated benchmark gathering or RFP/proposal scoring | Before presenting vendor audit deck, budget memo, or negotiation brief | On incomplete audit evidence or skipped evaluation rubric |
| **C10** | Incident, Crisis and Competitive Threat Response | After R8, before fact-base lock and crisis statement drafting | Delegated monitoring, legal/PR review, or statement drafting | Before presenting crisis statement, FAQ, or executive briefing to Owner | On unverified claim, failed disclosure check, or off-mandate statement |
| **C11** | Measurement, Reporting and Iteration | After R8, before measurement trust check and report build | Delegated data pulls, chart generation, or dashboard authoring | Before presenting monthly/quarterly report deck, charts, or executive summary | On untrusted metrics, unreadable charts, or recurring reporting errors |
| **C12** | Marketing AI Adoption, Governance and Output Quality | After R8, before Stage 1 readiness, Stage 4 quality standard, and any new AI rule proposal (Duplicate Check) | **Core workflow:** internal team, agency, and AI worker handoffs governed by Stage 4/Stage 5 | **Stage 5 mandatory gate** before `publishing-qa` on every rendered sample (text, slide, visual) | **Stage 5/Stage 6 mandatory router** preventing rule inflation when AI output fails (see Section 3) |
| **C13** | Internal Brand, Purpose Alignment and Organizational Penetration | After R8, before alignment diagnosis and internal program build | Delegated internal survey analysis or workshop/deck creation | Before presenting purpose deck, internal handbook, or recruiting story | On misaligned internal narrative or rejected leadership materials |
| **C14** | Marketing Organization, Brand Management System and Leader Advisory | After R8, before operating-model and advisory brief build | Delegated org-design documentation or role-matrix drafting | Before presenting org operating model, brand governance deck, or advisory brief | On ambiguous decision roles or rejected advisory memo |
| **C15** | Marketing Capability Building and Training Program Design | After R8, before maturity assessment and curriculum design | Delegated training module, workbook, or slide production | Before presenting training slides, curriculum map, or participant workbooks | On unfocused curriculum or prototype-grade training materials |
| **C16** | Executive Memo and Deck Bulletproofing | After R8, before memo/deck audit and rebuild | Delegated slide rebuild or financial/evidence verification | **Core gate:** cold executive/creative-director inspection of rendered deck before approval meeting | On rejected executive memo/deck or recurring clarity failures |
| **C17** | B2B Landing Page Diagnosis and Trust Redesign | After R8, before LP diagnosis and section blueprint | Delegated copywriting, design mockup, or proof packaging | Before presenting rendered LP wireframe, visual mockup, or copy blueprint | On failed trust/conversion critique or skipped section blueprint |
| **C18** | Owned Media and B2B Newsletter Launch | After R8, before editorial charter, issue design, and launch kit | Delegated newsletter drafting, visual header design, or distribution setup | Before presenting rendered newsletter layout, editorial deck, or launch issue | On off-voice draft, weak layout hierarchy, or skipped editorial gate |
| **C19** | Anti-Slop Pre-Flight Publishing | After R8, before anti-slop rewrite and final pre-publish check | Delegated rewrite, fact-check, or visual polish | **Core gate:** cold first-glance inspection right before `publishing-qa` | On AI-slop relapse, unverified claim, or rejected publication candidate |
| **C20** | Proof and Case-Study Packaging | After R8, before evidence audit and case-study authoring | Delegated interview synthesis, proof verification, or case-study layout | Before presenting rendered case-study PDF, slide, or web page | On unverified customer claim or prototype-grade case-study layout |
| **C21** | Visual Explainer and Business Manga QA | After R8, before visual/manga storyboard and rendering | Delegated illustration, diagramming, or manga panel production | **Core gate:** cold first-glance inspection of every rendered panel/diagram at desktop and phone widths | On illegible visual, wordy panels, or skipped template/clarity gate |

---

## 2. Explicit Stage-to-Stage Handoff Contracts

Each contract below follows the Router v6 Section 7.1 `HandoffContract` schema and uses the exact input, output, status, and handoff field names defined in the four `SKILL.md` files on `main`.

Two processes named in the return routes, `upstream-change-dependency-cascade` and `meta-layer-skill-abstraction`, have no skill folder in this library. For the first, use the cascade in Router v6 Section 4C and Step 6 of `feedback-to-system-loop`; for the second, use Step 4 of `feedback-to-system-loop`.

### 2.1 Gate L0-G1: `pre-flight-skill-discovery` v1.0.1

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain)
  from_stage: R8 RouteRecord (chain entry) OR any stage N prior to build/revision/re-render/delegation/new-rule proposal
  to_stage: Stage N execution OR Gate L0-G2a (delegation-contract-enforcer)
  output_artifact: Pre-Flight Skill Discovery Record (containing locked Execution Manifest)
  output_fields:
    - Request (quoted, requester, date)
    - Deliverable Objective / Target CTA
    - Owner for confirmation
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - Search Frame (Deliverable type, Domain, Stages, Quality bars, Search terms)
    - Inventory Scan (Libraries searched, Candidates found, Candidate table)
    - Match Decisions (Candidate, Decision: governs / related / not relevant, Reason)
    - Execution Manifest (Locked at, Locked by, skills_to_execute, templates_to_use, qa_gates_required, Excluded matches)
    - Duplicate Check (when a new skill or rule is proposed: Proposed skill or rule, Closest existing skills, Coverage: full / partial / none, Decision)
    - Proof of Execution (before delivery: Manifest entry, Evidence of execution, Status: executed / not executed / unverifiable)
    - QC Gate
    - Handoff (To builder or worker, To delegation contract, To Owner for confirmation)
  input_required:
    - Request (required)
    - Deliverable Objective / Target CTA (required)
    - Skill Library Inventory (required)
    - Template Library Inventory (required, may be "none available")
    - Known Run Records (optional)
    - Proposed New Skill or Rule (required when a new skill or rule is proposed)
    - Owner for confirmation (required)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Literal inventory scan recorded with search terms (never built from memory)
    - Execution Manifest locked before work begins with exact slugs/paths and versions
    - Every excluded matching candidate has an explicit Exclusion reason and Evidence label
    - If a new skill or rule is proposed, Duplicate Check confirms Coverage != full
    - Before delivery, Proof of Execution marks every manifest entry as executed with evidence
  hold_behavior:
    - Return HOLD: Research Required if Request, Deliverable Objective / Target CTA, Skill Library Inventory, or Owner for confirmation is missing/unconfirmed
    - Return HOLD: Research Required for template portion if Template Library Inventory is missing and not declared "none available"
    - Return HOLD: Research Required for duplicate check if a new skill or rule is proposed without Proposed New Skill or Rule
  reject_route:
    - On missing manifest or silent omission: halt stage build and re-run L0-G1 literal inventory scan
    - On duplicate new-skill proposal (Coverage = full): cancel new-skill build and route to L0-G4 (root-cause-before-action) to check Unwired Skill vs Skipped Skill
    - On Proof of Execution entry = not executed or unverifiable before delivery: block release and route to L0-G4 (root-cause-before-action)
  owner_gate: Owner for confirmation resolves unclear objectives, accepts exclusion reasons, and approves or rejects any surviving new skill proposal
~~~

### 2.2 Gate L0-G2a: `delegation-contract-enforcer` v1.0.0 (Dispatch Check)

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, whenever a stage or task is delegated)
  from_stage: Gate L0-G1 (locked Execution Manifest) at Stage N
  to_stage: Delegated worker, subagent, teammate, contractor, agency, or external agent
  output_artifact: Delegation Contract Record (Sections 1 and 2: Five-Part Handoff Contract + Dispatch Check)
  output_fields:
    - Delegation Request (quoted, delegator, worker, date)
    - Deliverable Objective / Target CTA
    - Owner for confirmation
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - 1. Handoff Contract:
        (a) Objective and Target CTA
        (b) Skill files to read and execute verbatim (exact SKILL.md paths + versions, or full embedded text if worker cannot open paths; never a summary)
        (c) Template paths (exact paths, or "none available" stated by requester; ad-hoc substitutes forbidden when template exists)
        (d) Mandatory quality and taste gates (exact slugs/paths + pass conditions)
        (e) Required Proof-of-Execution provenance manifest on return (Return Manifest Template)
    - 2. Dispatch Check table (Part, Present, Specific, Path verified, Note)
    - Dispatch decision: DISPATCH / FIX BEFORE DISPATCH / HOLD: Research Required
  input_required:
    - Delegation Request (required)
    - Deliverable Objective / Target CTA (required)
    - Execution Manifest (required: locked skills_to_execute, templates_to_use, qa_gates_required from L0-G1)
    - Skill Library Inventory (required)
    - Template Library Inventory (required, may be "none available")
    - Required Quality and Taste Gates (required)
    - Worker Access Conditions (required)
    - Owner for confirmation (required)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - All five parts (a) to (e) are present and specific
    - Every skill, template, and gate path is verified in the inventories and matches the locked Execution Manifest (or any difference has a recorded reason)
    - Part (b) provides exact paths or full embedded text, never a hand-written summary or bullet paraphrase
    - Dispatch decision = DISPATCH
  hold_behavior:
    - Return HOLD: Research Required if Delegation Request, Deliverable Objective / Target CTA, Execution Manifest, or Owner for confirmation is missing/unconfirmed
    - Return HOLD: Research Required for dispatch check if Skill Library Inventory, Required Quality and Taste Gates, or Worker Access Conditions is missing
  reject_route:
    - On FIX BEFORE DISPATCH: do not send brief; fix missing/unverified parts or return to L0-G1 to lock Execution Manifest, then re-check
  owner_gate: Owner for confirmation approves dispatch or records any explicit exception
~~~

### 2.3 Gate L0-G2b: `delegation-contract-enforcer` v1.0.0 (Return Manifest Check)

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, on return of any delegated work)
  from_stage: Delegated worker returning artifact + Proof-of-Execution Provenance Manifest
  to_stage: Named domain quality and taste gates, Gate L0-G3 (first-glance-taste-and-craft-critique), and Owner for confirmation
  output_artifact: Delegation Contract Record (Sections 3, 4, 5, and Handoff)
  output_fields:
    - 3. Return Check:
        - Returned Proof-of-Execution Provenance Manifest (skills_executed, template_used, qa_gates_passed, output_files, Deviations from the contract, Open questions for the delegator)
        - Verification table (Contract item, Manifest entry, Evidence, Status: conforms / skipped / failed / unknown)
    - 4. Return Decision: ACCEPTED FOR REVIEW / REJECTED AND REDIRECTED | Missing or skipped items
    - 5. QC Gate
    - Handoff (To worker, To named gates, To Owner for confirmation)
  input_required:
    - Checked Five-Part Handoff Contract from L0-G2a
    - Returned artifact and output files
    - Returned Proof-of-Execution Provenance Manifest
  acceptance_check:
    - Proof-of-Execution Provenance Manifest is present and complete
    - Every skill in part (b) is listed as Read = yes and Applied = yes with verifiable evidence
    - Every template in part (c) is listed as Used = yes with evidence (when a template was named)
    - Every gate in part (d) is listed with Result meeting its pass condition and evidence
    - All listed output_files exist
    - Zero items marked skipped, failed, or unknown
    - Return Decision = ACCEPTED FOR REVIEW
  hold_behavior:
    - Any unverifiable claim in the manifest is marked [UNKNOWN]; an [UNKNOWN] item cannot pass as conforms
  reject_route:
    - On REJECTED AND REDIRECTED: do NOT show the artifact to Owner for confirmation as ready; return the exact same Five-Part Handoff Contract to the worker naming every missing, skipped, failed, or unknown item
    - On repeated skips or suspected system gap: pass the contract and returned manifest as Run Records evidence to Gate L0-G4 (root-cause-before-action)
  owner_gate: Owner for confirmation receives exceptions and final delivery decisions only after Return Decision = ACCEPTED FOR REVIEW
~~~

### 2.4 Gate L0-G3: `first-glance-taste-and-craft-critique` v1.0.1

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, before presenting any rendered visual, slide, diagram, chart, carousel, graphic, or long-form document)
  from_stage: Stage N maker / Gate L0-G2b (ACCEPTED FOR REVIEW) + Domain Taste and Design Gates
  to_stage: Owner for confirmation AND/OR publishing-qa
  output_artifact: First-Glance Critique Record
  output_fields:
    - Rendered Artifact (files, version or date)
    - Deliverable Objective / Target CTA
    - Target Reader (who, context, viewing conditions)
    - Owner for confirmation
    - Domain Taste and Design Gates (slugs or paths, or "none available")
    - Gate Results (results, or "not yet run")
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - 1. Cold Inspection (Rendered files viewed, Viewing conditions, First impression)
    - 2. Three First-Glance Questions table (Q1 Publication-grade or prototype, Q2 Every word earning its pixels, Q3 Senior practitioner pride; Answer: yes / maybe / no; Observed evidence; Informing gate)
    - 3. Verdict (PASS / FAIL | Questions without a clear yes)
    - 4. Diagnosis and Rebuild (on FAIL: Failed question, Bottleneck observed, Gate or template to use, Rebuilt version)
    - 5. Rounds (Round, Rendered version, Q1, Q2, Q3, Verdict)
    - 6. QC Gate
    - Handoff (To maker, To Owner for confirmation, To publishing check)
  input_required:
    - Rendered Artifact (required: actual rendered output as audience sees it; source/markup/exit codes alone do NOT satisfy)
    - Deliverable Objective / Target CTA (required)
    - Target Reader (required: who, context, viewing conditions)
    - Brand Voice & House Style (optional generic slot)
    - Domain Taste and Design Gates (required, may be "none available")
    - Gate Results (required, may be "not yet run")
    - Owner for confirmation (required)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Actual rendered files inspected cold across all named viewing conditions (e.g., desktop and phone width)
    - All three questions (Q1, Q2, Q3) receive a clear yes (maybe counts as no)
    - Required Domain Taste and Design Gates have passed (or are recorded as "none available")
    - Verdict = PASS
  hold_behavior:
    - Return HOLD: Research Required if Rendered Artifact (or ability to view it as rendered), Deliverable Objective / Target CTA, Target Reader, or Owner for confirmation is missing/unconfirmed
    - Never judge from source files, scripts, or check exit codes alone
  reject_route:
    - On Verdict = FAIL (any Q1/Q2/Q3 answer is maybe or no): do NOT present as ready; return rebuild notes to maker naming each failed question, observed bottleneck, and real template/governing skill to rebuild from scratch (no cosmetic patching); re-inspect cold in a new round until all three are yes
    - If failure suggests a recurring or system-level gap: route to Gate L0-G4 (root-cause-before-action)
  owner_gate: Owner for confirmation receives final PASS verdict or must record an explicit exception to present a non-passing artifact
~~~

### 2.5 Gate L0-G4: `root-cause-before-action` v1.0.0

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, on any flagged flaw, rejected output, failed stage gate, or impulse to add a new rule or skill)
  from_stage: Any failed gate (L0-G1, L0-G2b, L0-G3, publishing-qa, or domain gate) OR any reviewer/user flaw signal
  to_stage: Strictly the stage/process matching the single primary bucket (see reject_route / return routes below)
  output_artifact: Root Cause Triage Record
  output_fields:
    - Flaw Signal (verbatim, source, date)
    - Affected Output (name, version or date)
    - Deliverable Objective / Target CTA
    - Owner for confirmation
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - 1. Diagnostic Pause (Pause started, Files opened, Patch proposed during pause: none)
    - 2. File Inspection table (File or record, Question answered, Finding, Evidence label)
    - 3. Classification table (Bucket, Question answered, Evidence, Primary / Secondary / No) + Primary bucket
    - 4. Routing (Primary bucket statement, Matching remedy, Remedies from other buckets avoided)
    - 5. Hand Off and Verification (Receiver, Remedy status, Rebuilt output check: PASS / FAIL / HOLD: Research Required)
    - 6. QC Gate
    - Handoff (To remedy owner, To feedback-to-system loop, To Owner for confirmation)
  input_required:
    - Flaw Signal (required)
    - Affected Output (required, with access to actual file)
    - Deliverable Objective / Target CTA (required)
    - Production Chain Map (required)
    - Skill Library Inventory (required)
    - Run Records (required, may be "none available": execution manifest, delegation brief, returned provenance manifest, gate logs)
    - Owner for confirmation (required)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Diagnostic pause observed with zero patches or new rules proposed during pause
    - Actual output file, brief, skills, templates, and run records inspected
    - Exactly one Primary bucket chosen from {Wrong Objective, Missing Skill, Unwired Skill, Skipped Skill} (or marked [UNKNOWN] and escalated to Owner)
    - Only the remedy matching the Primary bucket is routed; remedies from other buckets are explicitly avoided
    - Rebuilt output passes verification after remedy lands
  hold_behavior:
    - Return HOLD: Research Required if Flaw Signal, Affected Output, Deliverable Objective / Target CTA, Owner for confirmation, Production Chain Map, or Skill Library Inventory is missing/unconfirmed
    - If Run Records is declared "none available" and the bucket cannot be decided, record candidate buckets, mark classification [UNKNOWN], and escalate to Owner for confirmation
  reject_route (Return Routes by Primary Bucket):
    - Wrong Objective -> Correct upstream objective, audience, brief, or format with Owner for confirmation; cascade top-down via upstream-change-dependency-cascade; re-enter chain at its objective/strategy stage (or route E1 to Chain 1)
    - Missing Skill -> Design new skill or refactor defective skill at the right meta layer (objective-first via objective-first-rule-refactoring and meta-layer-skill-abstraction), run feedback-to-system loop, then rebuild from scratch
    - Unwired Skill -> Add a clean cross-reference or mechanical trigger in the chain, orchestrator, producing skill, or gate (never duplicate the skill text); re-run the affected stage
    - Skipped Skill -> Enforce L0-G1 (pre-flight-skill-discovery) and L0-G2 (delegation-contract-enforcer) with Proof-of-Execution manifest; do NOT write a duplicate skill or rule; re-run the affected stage from scratch
  owner_gate: Owner for confirmation resolves [UNKNOWN] buckets, confirms objective corrections, and approves the routed remedy
~~~

---

## 3. Strengthening Chain 12 (Marketing AI Adoption, Governance and Output Quality)

### 3.1 Why Chain 12 Needed Layer 0 Gate Wiring

In Router v6, Chain 12 solves the first wave of corporate AI adoption: assessing readiness (Stage 1), drafting guidelines (Stage 2), locking a governance mandate (Stage 3), writing an output quality and voice standard (Stage 4), and checking text samples (Stage 5).

For a Japanese in-house corporate marketing team, however, passing Stages 1 to 5 once is rarely where AI operations break down. In daily practice, four recurring operational failures stall AI rollout even after guidelines exist:

1. **"We wrote company AI rules and quality standards, yet our internal team, agencies, and outsourced writers keep returning work that skips our standards."**
   - *Operational cause:* Standards sit in a shared folder while handoff briefs summarize the task in two lines. Workers improvise from memory, and reviewers accept drafts without checking whether the standard or template was actually used.
   - *Chain 12 fix:* Wire **`L0-G1` (`pre-flight-skill-discovery`)** before Stage 4/Stage 5 execution and **`L0-G2a` / `L0-G2b` (`delegation-contract-enforcer`)** onto every internal or external AI-assisted handoff. Every brief attaches the exact governing standard files, templates, and gates; every return carries a Proof-of-Execution manifest. Non-conforming returns are rejected and redirected before the marketing manager ever reviews them.

2. **"Our AI-assisted slides, diagrams, and long-form articles pass every spelling, fact, and policy check, yet they still look like rough prototypes that we are embarrassed to send to executives or customers."**
   - *Operational cause:* Text-only checks (`ja-en-anti-slop`, `line-editing-ja`, `fact-checking-ja`) catch awkward phrasing and factual errors, but no step inspects the actual rendered artifact cold as a demanding reader or senior creative director.
   - *Chain 12 fix:* Wire **`L0-G3` (`first-glance-taste-and-craft-critique`)** into Stage 5 immediately before `publishing-qa` (and before Owner approval of the sample set). Every rendered sample is inspected cold against the three first-glance questions. Anything that receives a `maybe` or `no` is rebuilt from real templates rather than patched cosmetically.

3. **"Every time an AI output goes wrong, we add another rule to our AI guideline. Now nobody reads our 40-page manual, and the same mistakes keep happening."**
   - *Operational cause:* Teams treat every failed output as a missing rule. In reality, most failures happen because an existing rule was skipped (`Skipped Skill`), never triggered at the right step (`Unwired Skill`), or aimed at the wrong brief (`Wrong Objective`).
   - *Chain 12 fix:* Wire **`L0-G4` (`root-cause-before-action`)** as the mandatory failure router between Stage 5, Stage 4, Stage 2, and Stage 6 (and into the C11 periodic review). Adding a new rule to the AI guideline is allowed **only** when `L0-G4` classifies the failure as `Missing Skill` AND `L0-G1`'s Duplicate Check confirms no existing standard covers it.

4. **"Team members keep inventing ad-hoc prompts from memory instead of using the approved templates and workflows we already built."**
   - *Operational cause:* Operators rely on memory of what templates or checklists exist rather than checking the actual library before starting.
   - *Chain 12 fix:* Wire **`L0-G1` (`pre-flight-skill-discovery`)** into Stage 0 entry and Stage 4/Stage 5 pre-build so every run locks its `Execution Manifest` (`skills_to_execute`, `templates_to_use`, `qa_gates_required`) from a literal inventory scan before drafting begins.

### 3.2 Additive Stage-Level Contracts for Chain 12 (Extending Router v6 Section 7.4)

The five contracts below extend Router v6 Section 7.4 (`C12-01` through `C12-12`) additively without modifying any existing C12 contract row.

| # | From | To | Gate Wired | Output Artifact and Fields | Acceptance Check | Reject Route |
|---|---|---|---|---|---|---|
| **C12-L0-01** | Stage 0 / Stage 4 entry | Stage 4 `ai-output-quality-and-voice-control` (or any new guideline/rule proposal in Stage 2) | **L0-G1** (`pre-flight-skill-discovery` v1.0.1) | `Pre-Flight Skill Discovery Record` + locked `Execution Manifest` (`skills_to_execute`, `templates_to_use`, `qa_gates_required`, `Excluded matches`, plus `Duplicate Check` if proposing a new rule) | Literal inventory scan completed; manifest locked; no duplicate rule proposed when `Coverage = full` | Halt build or rule addition; re-scan inventory or route duplicate rule impulse to `C12-L0-05` |
| **C12-L0-02** | Stage 4 `AI Output Quality Standard` | Any delegated internal teammate, agency, contractor, or AI worker producing Stage 5 samples (or ongoing C6 production) | **L0-G2a** (`delegation-contract-enforcer` v1.0.0 Dispatch) | `Delegation Contract Record` Sections 1-2 (Five-Part Handoff Contract + Dispatch Check) | All 5 parts present; exact governing file and template paths verified; zero paraphrased summaries; `Dispatch decision = DISPATCH` | `FIX BEFORE DISPATCH`: complete missing paths/gates or return to `C12-L0-01` |
| **C12-L0-03** | Delegated worker returning sample + manifest | Stage 5 `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` | **L0-G2b** (`delegation-contract-enforcer` v1.0.0 Return) | `Delegation Contract Record` Sections 3-4 (`Proof-of-Execution Provenance Manifest` + Return Check + Return Decision) | Manifest complete; every contracted skill, template, and gate status = `conforms`; `Return Decision = ACCEPTED FOR REVIEW` | `REJECTED AND REDIRECTED` back to worker with missing/skipped items named; never shown to Owner as ready |
| **C12-L0-04** | Stage 5 `fact-checking-ja` (and rendered sample export) | Stage 5 `publishing-qa` and Owner sample approval | **L0-G3** (`first-glance-taste-and-craft-critique` v1.0.1) | `First-Glance Critique Record` (Cold Inspection, Q1-Q3 answers + evidence, Verdict, Rounds) | Actual rendered sample inspected cold across target viewing conditions; Q1, Q2, and Q3 all clear `yes`; `Verdict = PASS` | `Verdict = FAIL`: rebuild sample from real templates and governing skills (no cosmetic patching), then re-inspect cold; if systemic, route to `C12-L0-05` |
| **C12-L0-05** | Any Stage 5 failure, rejected sample, or Stage 6/C11 quality complaint | Matching Stage 0 / Stage 2 / Stage 4 / Stage 5 remedy | **L0-G4** (`root-cause-before-action` v1.0.0) | `Root Cause Triage Record` (Diagnostic Pause, File Inspection, Primary Bucket, Routing, Verification) | Pause observed; actual run files inspected; exactly one primary bucket selected; strictly matching remedy routed | `Wrong Objective` -> Stage 0 / C1; `Missing Skill` -> Stage 2/4 standard update (objective-first); `Unwired Skill` -> add stage trigger/cross-ref; `Skipped Skill` -> enforce `C12-L0-01` and `C12-L0-02/03` without adding new rules |

---

## 4. User Needs Solved (Plain Business Language)

The table below translates each wired Layer 0 gate into the everyday business problem it solves for an in-house corporate marketing manager.

| Everyday Problem a Corporate Marketer Faces | Gate That Solves It | Plain-Language Fix | Chains Most Impacted |
|---|---|---|---|
| "My team, agency, or AI worker keeps returning drafts that ignore our brand rules and templates." | **L0-G2** (`delegation-contract-enforcer`) | Every handoff sends the exact rule files, templates, and check criteria (never a vague summary) and requires a simple completion checklist with proof on return. Incomplete returns go back before the manager ever sees them. | C5, C6, C12, C16, C17, C18, C20, C21 (all delegated work) |
| "We already built great templates and guidelines, but people forget they exist and keep reinventing prompts from scratch." | **L0-G1** (`pre-flight-skill-discovery`) | Before starting any non-trivial job, the team checks the actual list of approved templates and workflows, locks which ones will be used, and checks for duplicates before proposing any new rule. | All chains C1 to C21 (chain entry and pre-build) |
| "Our AI-assisted slides, diagrams, and articles pass every spelling and policy check, yet they still look like rough prototypes." | **L0-G3** (`first-glance-taste-and-craft-critique`) | Before showing work to leadership or customers, someone opens the finished visual cold and asks three plain questions: does it look publication-grade, does every word earn its space, and would a senior pro be proud to share it? Any "maybe" or "no" triggers a real rebuild. | C1, C2, C5, C6, C11, C12, C16, C17, C18, C19, C20, C21 |
| "Every time something goes wrong we add another rule to our manual, yet quality never improves and the manual gets unreadable." | **L0-G4** (`root-cause-before-action`) | Before editing a single line or adding a new rule, the team pauses, checks the actual files from the failed run, and identifies whether the goal was wrong, a rule was truly missing, an existing rule was not connected to the workflow, or an existing rule was simply skipped. Only the matching fix is applied. | All chains C1 to C21 (especially C12 governance and C11 iteration) |

---

## 5. Verification and Merge-Safety Notes

- **Zero conflict with Router v6 and open PRs:** This file is strictly additive (`docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md`). It does not modify `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`, `skills/front-door-triage/SKILL.md`, or any existing skill file, so it merges cleanly alongside open router PRs (#34, #35, #40, #56, and others).
- **Public repository boundary hygiene:** Contains zero brand-specific overlays, zero internal repository references, zero vendor/model/tool names, and uses only generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).

## Skills Executed

- `pre-flight-skill-discovery` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G1
- `delegation-contract-enforcer` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G2a / L0-G2b
- `first-glance-taste-and-craft-critique` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G3
- `root-cause-before-action` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G4
- `decision-research-readiness-gate` v1.0.0: Stage 0 evidence-gate composition verified across L0-G1 through L0-G4
