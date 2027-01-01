# Chain Router v6.1 Layer 0 Feedback, Plain-Language and Objective-First Gate Wiring (Additive Addendum to Router v6)

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_1_Layer0_Feedback_PlainLanguage_ObjectiveFirst_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace. It continues the cross-chain Layer 0 gate series started by docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md (gates `L0-G1` to `L0-G4`) and continued by docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md (gate `L0-G5`).
**Type:** Additive addendum. Router v6 is not edited by this document. Parallel router PRs (such as research-gate wiring, C6 growth-loop upgrades, C13 to C15 handoff sync, and C1/C2 gate updates) can land without merge conflict because every rule here is written as a cross-chain stage gate or an additive contract referencing v6 stages by number.
**Scope:** 100% brand-agnostic, domain-agnostic, model-agnostic, and tool-agnostic. Any organization's voice, visual identity, or governance overlay enters only through generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).

## 0. Purpose and Trigger Context

Router v6 (`docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`) routes an incoming marketing problem to one pre-built chain across C1 to C21 and runs that chain stage by stage. The Layer 0 Meta-Process Gate Wiring addendum wired four Layer 0 skills as cross-chain gates `L0-G1` to `L0-G4`. Router v6.0.1 (PR #68) added Section 2.7, which lists twelve Layer 0 skills, including these three, as grouped cross-chain triggers with one "when to route there" line each. Section 2.7 does not name the chain stages each skill gates, does not define stage-to-stage handoff contracts, and does not state PASS, HOLD, or return-to-stage rules. Before this addendum, the three skills stood as follows:

1. `feedback-to-system-loop` (`skills/feedback-to-system-loop/SKILL.md`, v1.0.1, merged in PR #51). Mentioned only in passing in the Layer 0 Meta-Process Gate Wiring addendum (as a handoff target of `L0-G4`), and listed as a Section 2.7 trigger, never wired as a stage gate with contracts.
2. `plain-language-as-intelligence-test` (`skills/plain-language-as-intelligence-test/SKILL.md`, v1.0.0, merged in PR #54). Listed as a Section 2.7 trigger only, with no stage placement or contract.
3. `objective-first-rule-refactoring` (`skills/objective-first-rule-refactoring/SKILL.md`, v1.0.0, merged in PR #48). Referenced inside the `L0-G4` `Missing Skill` remedy line and listed as a Section 2.7 trigger, never wired as a gate with contracts.

Without these three gates, three repeatable failures survive even when domain skills and the `L0-G1` to `L0-G4` gates exist:
- Feedback and QA failures are fixed on the one output in front of the team, or closed without a record, so the process that produced the flaw stays unchanged and repeats it. Feedback from free readers and open-source users is easy to overlook because those people did not pay.
- Drafts, slides, offers, and skill documents pass line edits and fact checks while still sounding impressive and saying little, or while hiding unfinished thinking behind dense jargon.
- Rules, checklists, and quotas are copied or added without their objective, so agents fill quotas, repeat outdated workarounds, and fail in situations the original author did not foresee.

This addendum wires the three Layer 0 skills as cross-chain stage gates (`L0-G6`, `L0-G7`, and `L0-G8`) across all 21 chains (C1 to C21), defines explicit stage-to-stage handoff contracts with PASS, FAIL, HOLD, and return-to-stage rules that make the Section 2.7 triggers operational, and strengthens Chain 12 (Marketing AI Adoption, Governance and Output Quality) for corporate marketing teams.

### 0.1 Sources Inspected (on `main`)

| Source | Path / Ref | Version |
|---|---|---|
| Router v6 | `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md` | v6.0.1 (Section 2.7 cross-chain Layer 0 skills, PR #68) |
| Layer 0 Meta-Process Gate Wiring (format template, `L0-G1` to `L0-G4`) | `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md` | merged in PR #65 |
| Content Entry Pair Wiring | `docs/Chain_Router_Content_Entry_Pair_Wiring.md` | merged in PR #62 |
| C12 Regression Guardrail Loop Addendum | `docs/Router_v6_C12_Regression_Guardrail_Loop_Addendum.md` | merged in PR #61 |
| Threads Organic Growth Addendum | `docs/Router_Addendum_Threads_Organic_Growth.md` | merged in PR #59 |
| C19 Humor Gate Addendum | `docs/Chain_Router_v6_C19_Humor_Gate_Addendum.md` | merged in PR #60 |
| Feedback-to-System Loop | `skills/feedback-to-system-loop/SKILL.md` | v1.0.1 (2026-12-29) |
| Plain Language as Intelligence Test | `skills/plain-language-as-intelligence-test/SKILL.md` | v1.0.0 (2026-12-29) |
| Objective-First Rule Refactoring | `skills/objective-first-rule-refactoring/SKILL.md` | v1.0.0 (2026-12-29) |
| Root Cause Before Action | `skills/root-cause-before-action/SKILL.md` | v1.0.0 (2026-12-29) |
| Delete and Rebuild Rule | `skills/delete-and-rebuild-rule/SKILL.md` | v1.0.0 (2026-12-29) |
| Decision Research Readiness Gate | `skills/decision-research-readiness-gate/SKILL.md` | v1.0.1 |

### 0.2 Referenced Companion Processes and Path Verification

`feedback-to-system-loop` names three companion processes: the objective-first rule refactoring process (Step 3), the meta-layer skill abstraction process (Step 4), and the upstream-change dependency cascade process (Step 6). Its own header states that where a companion process is not yet available in the shared skill library, the skill applies the companion rules stated in the relevant step directly.

| Companion named by the task or by the skill | Path checked on `main` | Status on `main` | How this addendum handles it |
|---|---|---|---|
| `root-cause-before-action` | `skills/root-cause-before-action/SKILL.md` | Exists (v1.0.0), wired as `L0-G4` | Referenced as gate `L0-G4` |
| `objective-first-rule-refactoring` | `skills/objective-first-rule-refactoring/SKILL.md` | Exists (v1.0.0) | Wired as gate `L0-G8` |
| `delete-and-rebuild-rule` | `skills/delete-and-rebuild-rule/SKILL.md` | Exists (v1.0.0) | Referenced as the failed-output handling step |
| Meta-layer skill abstraction process | `meta-layer-skill-abstraction` (skill not on `main`) | **Not present on `main`** | Not referenced as a skill path. `L0-G6` Step 4 applies the layer rules written in `feedback-to-system-loop` Step 4 directly |
| Upstream-change dependency cascade process | `upstream-change-dependency-cascade` (skill not on `main`) | **Not present on `main`** | Not referenced as a skill path. `L0-G6` Step 6 applies the Tier 1, Tier 2, Tier 3 cascade rules written in `feedback-to-system-loop` Step 6 directly |

If either missing companion is later merged on `main`, `L0-G6` Steps 4 and 6 call that skill by its path, and the step rules in `feedback-to-system-loop` remain the fallback.

### 0.3 Composition with Evidence Gates and Existing Layer 0 Gates

Each of the three skills already runs `decision-research-readiness-gate` as its Stage 0 evidence gate and halts with `HOLD: Research Required` when any required evidence input is missing or unconfirmed. The three gates therefore compose cleanly with the v6.1 research-gate wiring addendum: evidence readiness governs whether a gate can run, while `L0-G6` to `L0-G8` govern feedback routing, plain-language clarity of thinking, and objective-first rules.

| Existing gate | Relationship to the new gates |
|---|---|
| `L0-G1` `pre-flight-skill-discovery` | Runs at chain entry and before builds. Its Duplicate Check result is evidence for `L0-G4` and `L0-G6` when a new rule is proposed. |
| `L0-G2a` / `L0-G2b` `delegation-contract-enforcer` | A `REJECTED AND REDIRECTED` return that repeats or suggests a system gap is a flaw signal that enters `L0-G4`, then `L0-G6`. |
| `L0-G3` `first-glance-taste-and-craft-critique` | Asks whether every word in a rendered artifact earns its pixels. `L0-G7` asks whether each word says something the reader can grasp and whether the thinking behind it is finished. `L0-G7` runs on the text before rendering; `L0-G3` runs on the rendered artifact. A recurring `L0-G3` failure enters `L0-G4`, then `L0-G6`. |
| `L0-G4` `root-cause-before-action` | The triage entry step. `root-cause-before-action` states that it does not replace the feedback-to-system loop; it decides which remedy that loop or another owner carries out. `L0-G6` carries every systemic remedy through paving, cascade, rebuild, and verification. |

---

## 1. Cross-Chain Gate Placement Map (Chains C1 to C21)

**Gate IDs.** `L0-G1` to `L0-G4` are taken by the Layer 0 Meta-Process Gate Wiring addendum. `L0-G5` is assigned to `reuse-freshness-gate` v1.0.1 by `docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md` (merged in PR #69). This addendum therefore uses `L0-G6`, `L0-G7`, and `L0-G8`, and does not edit that file.

Every chain in Router v6 (C1 through C21) inherits three cross-chain Layer 0 stage gates. No chain needs to copy or restate their rules; the chain simply invokes each gate at its trigger point.

| Gate ID | Skill Slug and Version | Exact Trigger Point Across C1 to C21 | Core Output Record | Blocking Rule |
|---|---|---|---|---|
| **L0-G6** | `feedback-to-system-loop` v1.0.1 | **Whenever a feedback signal arrives**: human feedback, a review correction, a reusable insight, reader or user feedback from any channel (including free readers and open-source users), or an output flaw found by a check. Also **whenever `L0-G4` routes a systemic remedy** (a change to a shared skill, chain, or upstream objective), and **whenever `delete-and-rebuild-rule` hands over a systemic change** | `Feedback-to-System Loop Record` (including its Feedback Ledger entry) | No feedback or QA failure is closed as handled until the ledger entry is `VERIFIED` and the Owner for confirmation accepts closure. The affected deliverable is never patched in place; it is rebuilt from scratch under `delete-and-rebuild-rule`. |
| **L0-G7** | `plain-language-as-intelligence-test` v1.0.1 | **Pre-QA gate**: after the draft text of a content, slide, offer, skill, standard, brief, memo, or plan deliverable exists, and **before** its first line-editing, reader-simulation, taste, or `publishing-qa` stage. Also whenever a reviewer says a text is hard to follow, sounds impressive but says little, or sounds dumbed down. Re-run after every rebuild. | `Plain Language as Intelligence Test Record` (Before/After Rewrite Table, Upstream Returns, Terms Kept, Reader Check, QC Gate) | No deliverable enters QA while any core claim lacks a plain statement, any rewritten row records "Insight preserved?" as no, or any passage is listed in Upstream Returns. Unfinished thinking returns upstream; it is never polished. |
| **L0-G8** | `objective-first-rule-refactoring` v1.0.1 | **Before adopting, importing, or drafting** any rule, checklist item, quota, or constraint that states what to do without stating why. Also **at `L0-G6` Step 3** on every lesson, **on the `L0-G4` `Missing Skill` remedy** when a skill or rule is designed or refactored, and **when the Deliverable Objective / Target CTA changes** (rerun on the affected rules) | `Objective-First Rule Refactoring Record` (Rule Classification Table, Refactored Rule Set, Owner Confirmation Questions, Verification Log, QC Gate) | No objective-less rule, checklist item, or quota is adopted until it is classified and refactored. Adoption requires Verification Log `Verdict = PASS`; a missing edge-case set returns `HOLD: Research Required` for adoption. |

### 1.1 Chain-by-Chain Application Matrix (C1 to C21)

Every chain runs `L0-G6` when feedback or a QA failure arrives, `L0-G7` as a pre-QA gate on every text deliverable it produces, and `L0-G8` before any rule, checklist, or standard it writes or imports is adopted. The table below maps the primary stage checkpoints for each v6 chain. Stage numbers are taken from Router v6 Section 4 on `main`.

| Chain | Chain Name (Router v6) | L0-G6 Feedback and QA-Failure Entry | L0-G7 Plain-Language Pre-QA Gate | L0-G8 Objective-First Rule Gate |
|---|---|---|---|---|
| **C1** | Root-Problem to Strategy and Decision (Default) | On rejected strategy diagnosis, failed Stage 2 decision gate, or post-decision feedback loop finding | On the strategy kernel, decision memo, and any executive memo text, before Stage 2 `strategic-decision-check` | Before adopting any decision checklist or rule set used in Stage 2 |
| **C2** | Brand Positioning, Architecture and Differentiation Rebuild | On positioning conflict, rejected brand document, or stakeholder feedback on the brand definition | On the positioning statement, brand definition sheet, and brand mantra, before `brand-holotype-check` and owner approval | Before adopting brand rules or voice rules written into the BrandDefinitionPack |
| **C3** | Funnel, Growth and Conversion Bottleneck Fix | On invalid diagnosis, failed measurement check, or a fix that did not move the constraint | On the BottleneckReport and fix specification copy, before Stage 8 `publishing-qa` | Before adopting any fix checklist or measurement rule |
| **C4** | New Product, Category and Market Entry Launch | On failed validation gate, rejected launch package, or early-user feedback after launch (via C11) | On the offer and value proposition (Stage 4) and the decision memo (Stage 7), before Stage 8 decision quality check | Before adopting launch checklists or validation thresholds copied from past launches |
| **C5** | Campaign, Creative and Media Execution | On off-brief creative, rejected creative, or audience replies to live campaign posts | On Stage 4 creative copy and the social execution output suite copy, before Stage 5 creative pre-test and Stage 6 `publishing-qa` | Before adopting creative checklists, brand-safety checklists, or quotas in the brief |
| **C6** | Owned Content, SEO/GEO and Organic Distribution Engine | **High frequency:** article comments, social replies and quote-posts, feedback-form answers, and Stage 8 QA failures | On Stage 6 article text and Stage 9 social packet copy, before Stage 8 `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa` | Before adopting editorial checklists, content quotas, or voice rules in Stage 3 |
| **C7** | Retention, Churn and Customer Expansion | On customer complaints, churn-interview findings, or rejected lifecycle messaging | On lifecycle, win-back, and renewal messages (Stage 6), before owner approval | Before adopting retention playbook checklists |
| **C8** | Pricing, Commercial Offer and Revenue Economics | On failed unit-economics check, rejected pricing deck, or customer reaction to a price announcement | On the offer and tier description and Stage 12 customer communication, before Stage 9 `strategic-decision-check` | Before adopting pricing rules or discount rules copied from past practice |
| **C9** | Agency, Vendor, Budget and Proposal Audit | On incomplete audit evidence, skipped evaluation rubric, or vendor dispute | On the audit verdict, negotiation brief, and conditional approval deck, before Stage 7 `strategic-decision-check` | Before adopting vendor evaluation rubrics or scoring checklists |
| **C10** | Incident, Crisis and Competitive Threat Response | On post-mortem findings (Stage 7) and public replies to a statement; crisis stabilization itself is never delayed by this gate | On the drafted statement and FAQ (Stage 4), before the statement check and owner approval, without delaying stabilization | Before adopting crisis playbook rules |
| **C11** | Measurement, Reporting and Iteration | **Periodic review entry:** results that miss expectations, reviewer comments on reports, and recurring reporting errors | On Stage 7 presentation text and the conditional results deck, before owner approval | Before adopting reporting templates' checklists; rerun when the decision objective changes |
| **C12** | Marketing AI Adoption, Governance and Output Quality | **Stage 5 and Stage 5A entry** for failed samples, reviewer findings, and user reports that AI output or a shared skill failed (see Section 3) | On the Stage 2 guideline, Stage 4 AI Output Quality Standard, and Stage 5 sample text, before Stage 5 checks | **Stage 2, Stage 4, and before Stage 4A:** every guideline rule, quality rule, and imported checklist is refactored objective-first before Stage 4A ablation (see Section 3) |
| **C13** | Internal Brand, Purpose Alignment and Organizational Penetration | On employee feedback, workshop findings, or a purpose statement rejected at Stage 2b | On the purpose and vision statement, credo draft, and workshop pre-reads, before Stage 2b `purpose-statement-validity-check` and before internal distribution | Before adopting internal brand rules or penetration checklists |
| **C14** | Marketing Organization, Brand Management System and Leader Advisory | On rejected operating model, advisory memo, or leader feedback | On the operating model, brand management system, and Stage 4 leader advisory brief, before Stage 6 decision | Before adopting role or process checklists |
| **C15** | Marketing Capability Building and Training Program Design | On trainee feedback, exercise results, or rejected curriculum | On curriculum text, practice materials, model answers, and reusable prompt or skill templates (Stage 3 and Stage 3L), before owner approval | **Core gate:** before adopting training rubrics, exercise checklists, or reusable skill templates written for trainees |
| **C16** | Executive Memo and Deck Bulletproofing | On rejected memo or deck, or approver questions that reveal a recurring clarity failure | On the Stage 1 memo and Stage 3 deck text and slide labels, before Stage 2 approver-view review and Stage 4 executive slide review | Before adopting memo or deck checklists |
| **C17** | B2B Landing Page Diagnosis and Trust Redesign | On failed trust or conversion simulation, or visitor and inquiry feedback | On Stage 1 redesigned page copy, before Stage 3 CRO and design QA | Before adopting landing-page checklists |
| **C18** | Owned Media and B2B Newsletter Launch | On subscriber replies, unsubscribe reasons, or Stage 7 monthly audit findings | On Stage 3 signup and onboarding copy and Stage 4 newsletter sequence copy, before their 30-point gates and the Stage 5 test | Before adopting newsletter or list-hygiene checklists |
| **C19** | Anti-Slop Pre-Flight Publishing | On rejected publication candidate, reader replies after publishing, or `差し戻し` verdicts | On the Stage 0 draft, before Stage 1 `line-editing-ja`; again on Stage 5 repurposed assets before Stage 6 `publishing-qa` | Before adopting pre-publish checklists |
| **C20** | Proof and Case-Study Packaging | On reader distrust of proof, unverified claims, or click-to-trial results | On the Stage 1 proof card and Stage 4 newsletter issue, before Stage 3 reader simulation | Before adopting proof or case-study checklists |
| **C21** | Visual Explainer and Business Manga QA | On illegible visuals, wordy panels, or `差し戻し` from Stage 3 | On diagram labels, chart titles, and manga lettering text, before Stage 2a and Stage 2b inspection | Before adopting visual or manga checklists |

Cross-cutting suites: Section 4A.1 social execution output suite and Section 4A.2 universal executive slide deck pair run `L0-G7` on their copy and slide text before their own QA tracks, and `L0-G6` when their outputs draw feedback or fail a gate.

---

## 2. Explicit Stage-to-Stage Handoff Contracts

Each contract below follows the Router v6 Section 7.1 `HandoffContract` schema and uses the exact input, output, status, and handoff field names defined in the three `SKILL.md` files on `main`. The additive field `hold_propagation` follows the Content Entry Pair Wiring addendum.

### 2.1 Gate L0-G6: `feedback-to-system-loop` v1.0.1 (Feedback and QA-Failure Entry)

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, whenever feedback or a QA failure arrives)
  from_stage: Any feedback source (reviewer, owner, reader, user, free reader, open-source user) OR any failed gate (L0-G2b, L0-G3, L0-G7, L0-G8, publishing-qa, domain gates, reader simulations) OR L0-G4 root-cause-before-action (systemic remedy) OR delete-and-rebuild-rule (systemic change)
  to_stage: L0-G4 root-cause-before-action (Step 2 diagnosis), then L0-G8 objective-first-rule-refactoring (Step 3), then the layer decision (Step 4), paving and wiring (Step 5), cascade and rebuild (Step 6), independent verification (Step 7)
  output_artifact: Feedback-to-System Loop Record (including its Feedback Ledger entry)
  output_fields:
    - Feedback Signal (verbatim, source, date)
    - Affected Output (name, version or date)
    - Deliverable Objective / Target CTA
    - Owner for confirmation
    - Independent Verifier (role, not the author)
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - 1. Signal Capture (ledger row created; repeats found or none)
    - 2. Root Cause and Underlying Objective (root cause and chain location, evidence label; underlying objective, evidence label)
    - 3. Objective-First Lesson (Objective, Why It Matters, Guiding Principle, Example Implementation; hard invariant, if any)
    - 4. Meta Layer (Layer 0 / Layer 1 / Layer 2; reason at the level of distribution; extracted upward from Layer 2: yes/no)
    - 5. Pave and Wire (changed skill and version; branch; pull request; wiring point)
    - 6. Cascade and Rebuild (Tier, Item, Impact: high impact / targeted align / no change needed, Action, Status)
    - 7. Independent Verification and Knowledge Capture (verifier, checks run, result: PASS / FAIL / HOLD: Research Required, ledger status)
    - 8. QC Gate
    - Handoff (To Owner for confirmation, To Independent Verifier, To maintainer)
  input_required:
    - Feedback Signal (required: verbatim where possible, with source, date, and context)
    - Affected Output (required, with version or date)
    - Deliverable Objective / Target CTA (required)
    - Owner for confirmation (required)
    - Production Chain Map (required for Steps 2, 4, 5, and 6)
    - Skill Library Map (required for Steps 2, 4, 5, and 6)
    - Feedback Ledger (required, may be "none yet")
    - Independent Verifier (required before Step 7)
    - Change Control Rules (optional; default: feature branch and pull request, never a direct push to the default branch)
    - Project Overlay Rules (optional)
    - Root Cause Triage Record from L0-G4 (when the signal was triaged first)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Ledger entry exists with verbatim signal, source, date, and affected output; ledger searched for repeats
    - Root cause names its location in the production chain; underlying objective names an outcome, not the requested edit
    - Lesson written as Objective, Why It Matters, Guiding Principle, and Example Implementation; no feedback pasted as a mechanical checklist item; no numeric quota in place of a principle
    - Layer chosen at the level of distribution; zero project-specific values in Layer 0 or Layer 1
    - Change on a feature branch proposed by pull request; lesson wired as a pre-step or check in the production chain
    - Affected items listed Tier 1, then Tier 2, then Tier 3 with impact marks; tiers locked top-down; affected outputs rebuilt through the upgraded skill, not hand-patched
    - Independent Verifier is not the author; result = PASS; ledger status = VERIFIED; closure accepted by the Owner for confirmation
  pass_state:
    - Step 7 result = PASS and ledger status = VERIFIED, then CLOSED once the Owner for confirmation accepts closure
  hold_behavior:
    - Return HOLD: Research Required if Feedback Signal, Affected Output, Deliverable Objective / Target CTA, or Owner for confirmation is missing or unconfirmed
    - Return HOLD: Research Required for Steps 2, 4, 5, and 6 if Production Chain Map or Skill Library Map is missing; the signal may still be captured in the ledger
    - Return HOLD: Research Required for verification and closure if no Independent Verifier is named
    - A single anonymous free-user comment that is not yet verified stays [PROVISIONAL] in the Feedback Ledger until corroborated by a pattern across several independent users or by reproducing the stuck point; it is never excluded because the person did not pay
    - hold_propagation: a HOLD stops closure of the feedback entry; the affected deliverable stays held under delete-and-rebuild-rule until the upstream fix is available
  reject_route (Return-to-Stage Rules):
    - Step 7 result = FAIL: return the entry to the step where the failure began (Step 2 root cause, Step 3 lesson, Step 4 layer, Step 5 paving and wiring, or Step 6 cascade and rebuild), then rerun forward
    - Rebuilt deliverable fails its QA gates again: restart delete-and-rebuild-rule from its Step 1 (fix the upstream skill or framework), and reopen the ledger entry
    - Signal shows the objective, audience, brief, or format was wrong: L0-G4 primary bucket Wrong Objective; correct the upstream objective with the Owner for confirmation, cascade top-down, and re-enter the chain at its objective or strategy stage
    - Signal is praise, a neutral comment, or a question that needs no change: delete-and-rebuild-rule classification "no change needed"; record the signal in the ledger only if it is a reusable insight, and close without a system change
    - Classification unclear: ask the Owner for confirmation; hold the deliverable until answered
  owner_gate: Owner for confirmation confirms unclear objectives, approves changes to shared skills, approves removal of a rule, decides the merge of the pull request, and accepts or rejects closure of the ledger entry
~~~

#### 2.1.1 First-Class Feedback Inputs

Feedback from free readers and open-source users is first-class primary evidence, on equal footing with paid client feedback and internal review. `L0-G6` accepts, without lower priority:

| Feedback source | Examples of what arrives | Locator recorded in the ledger |
|---|---|---|
| Article comments | A reader comment on a published long-form article saying a step was unclear | Comment location and date |
| Social replies and quote-posts | A reply or quote-post on a social platform saying a post or carousel could not be followed or tried | Post or reply location and date |
| Repository issues and discussions | An open-source skill user reporting that a skill step failed or was confusing | Issue or discussion location and date |
| Short feedback forms | A 30-second feedback form answer naming where the user got stuck | Form response identifier and date |
| Paid client feedback and internal review | Reviewer corrections, owner comments, QA gate results | Review record and date |

Give special weight to cases where free users got stuck while running a starter prompt or a skill, because those points stop users at the start. Every free-user signal meets the same source-quality bar as any other source: record its locator and date, and verify it through a pattern across several independent users or by reproducing the stuck point.

#### 2.1.2 Internal Step Routing of L0-G6

| L0-G6 step | Receives | Runs | Hands to | Step PASS condition | Return rule |
|---|---|---|---|---|---|
| Step 1 Signal Capture | Feedback Signal from any source in 2.1.1, or a QA failure record | Create the ledger row; search the ledger for repeats | Step 2, and `delete-and-rebuild-rule` classification of the affected deliverable | Ledger row exists; repeats linked | Missing signal: `HOLD: Research Required` |
| Step 2 Root Cause and Underlying Objective | Ledger row, Production Chain Map, Skill Library Map, Root Cause Triage Record from `L0-G4` when present | `L0-G4` `root-cause-before-action` diagnoses and classifies the primary bucket (Wrong Objective, Missing Skill, Unwired Skill, Skipped Skill); the loop records the root cause location and the underlying objective | Step 3 | Root cause located in the chain; objective names an outcome | Either unknown: mark `[UNKNOWN]` and ask the Owner for confirmation |
| Step 3 Refactor Objective-First | Lesson from Step 2 | `L0-G8` `objective-first-rule-refactoring` (contract 2.3) | Step 4 | Objective-first lesson recorded; hard invariants labeled with why | `L0-G8` `FAIL`: revise the lesson and rerun `L0-G8`; `L0-G8` `HOLD: Research Required`: provisional lesson recorded, adoption held |
| Step 4 Classify the Meta Layer | Refactored lesson | Layer rules in `feedback-to-system-loop` Step 4 (Layer 0, Layer 1, Layer 2 at the level of distribution); the meta-layer skill abstraction process once it exists on `main` | Step 5 | Layer chosen; zero project-specific values in Layer 0 or Layer 1 | Project value found in a shared layer: return to Step 4 and move it to Layer 2 |
| Step 5 Pave and Wire | Layer decision | Write the lesson into the skill at the chosen layer as a new version; propose on a feature branch by pull request; wire as a pre-step or check | Step 6 | Change proposed by pull request; wiring point named | Lesson saved but not wired: Step 5 fails; wire it before Step 6 |
| Step 6 Cascade and Rebuild | Paved change | Tier 1, Tier 2, Tier 3 impact list and top-down lock order from `feedback-to-system-loop` Step 6; the upstream-change dependency cascade process once it exists on `main`. Each affected deliverable is rebuilt through `delete-and-rebuild-rule` (archive, regenerate from scratch, provenance `generation_mode: from_scratch`) | Step 7 | Tier list recorded; rebuilt outputs recorded with new versions, or "no cascade needed" with the reason | Tier 3 rebuilt before Tier 1 and Tier 2 locked, or hand-patched: return to Step 6 |
| Step 7 Independent Verification and Knowledge Capture | Paved change and rebuilt outputs | Independent Verifier checks against the underlying objective, the Deliverable Objective / Target CTA, and any hard invariant, and reruns the upgraded chain on the same or a similar case | Owner for confirmation (closure), maintainer (ledger) | Result = PASS; ledger status = VERIFIED | FAIL: return to the step where the failure began |

### 2.2 Gate L0-G7: `plain-language-as-intelligence-test` v1.0.1 (Pre-QA Gate)

~~~
HandoffContract
  chain_id: C1..C21, 4A.1, 4A.2 (cross-chain, pre-QA on every content, slide, offer, skill, standard, brief, memo, or plan text)
  from_stage: The drafting or build stage that produced the text (for example C6 Stage 6 Writing, C16 Stage 1 memo build or lock, C19 Stage 0 draft), or a rebuild under delete-and-rebuild-rule
  to_stage: The chain's first QA stage (line editing, reader simulation, taste or craft critique L0-G3, domain gate, or publishing-qa)
  output_artifact: Plain Language as Intelligence Test Record
  output_fields:
    - Text Under Review (name, deliverable, version, date)
    - Deliverable Objective / Target CTA
    - Target Reader (role, situation, prior knowledge)
    - Reader Working Vocabulary (terms, or none beyond everyday words)
    - Language Pack (language, register, pack source, confirmed yes/no)
    - Evidence gate (decision-research-readiness-gate = GO | HOLD: Research Required)
    - 1. Before/After Rewrite Table (#, Before, Core claim (plain), Principle applied (P1 to P5 / HI), After, Insight preserved? (yes / no, what), Thinking status (clear / unfinished, returned upstream))
    - 2. Upstream Returns (#, Passage, What is unclear (claim / cause / condition / consequence), Question for the owner of the thinking)
    - 3. Terms Kept (Term, In Reader Working Vocabulary?, Precision added, Defined once at first use?)
    - 4. Reader Check (reader test: who, method, date, or not run; Restated claim, reason, stakes: yes/no; Status: [READER TEST] / [PROVISIONAL])
    - 5. QC Gate
    - Handoff (To Owner for confirmation, To upstream owner of the thinking, To line editing or downstream skill)
  input_required:
    - Text Under Review (required)
    - Deliverable Objective / Target CTA (required)
    - Target Reader (required)
    - Reader Working Vocabulary (required, may be "none beyond everyday words")
    - Language Pack (required; an unconfirmed pack holds the language-specific checks)
    - Upstream Thinking Record (required, may be "none available")
    - Required Text (required, may be "none")
    - Brand Voice & House Style (optional generic slot)
    - Owner for confirmation (required)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Every passage in the Text Under Review has a row in the Before/After Rewrite Table
    - Every core claim has a plain statement, or is returned upstream with the unclear part named
    - Every rewritten row records "Insight preserved?" as yes
    - Every kept specialist term is in the Reader Working Vocabulary, adds precision, and is defined once where any intended reader may not share it
    - Required Text unchanged (HI1); no fact, number, condition, claim, or certainty changed (HI2); no invented specifics (HI3)
    - Register kept as set by the Language Pack and the supplied Brand Voice & House Style
    - No fixed limit on sentence length, word length, or number of terms imposed
    - Upstream Returns table is empty
  pass_state:
    - All acceptance checks met: the rewritten text and record pass to line editing or the next QA stage. A Reader Check marked [PROVISIONAL] does not block the handoff, but the record carries that status forward
  hold_behavior:
    - Return HOLD: Research Required if Text Under Review, Deliverable Objective / Target CTA, Target Reader, or Owner for confirmation is missing or unconfirmed
    - Return HOLD: Research Required for the affected input if Reader Working Vocabulary, Language Pack, Upstream Thinking Record, or Required Text is not supplied and not explicitly marked as stated
    - hold_propagation: while L0-G7 is on HOLD, the chain's QA stages do not start on this text
  reject_route (Return-to-Stage Rules):
    - Any row in Upstream Returns (thinking unfinished): return the passage and its question to the upstream owner of the thinking, which is the stage that produced the claim (for content chains, the content entry pair Stage 0/1 or the strategy or brief stage; for C16, the memo author stage). The text does not enter QA until the thinking is clarified and L0-G7 reruns
    - "Insight preserved?" = no on any row: restore the lost insight, stakes, causal link, condition, or certainty in plain words, then rerun L0-G7 on the affected rows
    - HI1, HI2, or HI3 broken: reject the rewrite, restore the original meaning or Required Text, and rerun L0-G7
    - Reviewer later says the text is hard to follow, empty, or dumbed down: rerun L0-G7 before further editing; if the same flaw recurs, treat it as a flaw signal for L0-G4 and L0-G6
    - Text fails a later QA stage and is rebuilt from scratch: rerun L0-G7 on the rebuilt text before QA
  owner_gate: Owner for confirmation confirms the Target Reader and vocabulary, accepts an upstream return, and approves the rewritten text
~~~

### 2.3 Gate L0-G8: `objective-first-rule-refactoring` v1.0.1 (Rule Adoption Gate)

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain, before adopting any rule, checklist item, quota, or constraint without a stated objective)
  from_stage: Any stage that drafts, imports, or proposes a rule set (for example C12 Stage 2 guideline or Stage 4 quality standard, C15 practice rubrics), OR L0-G6 Step 3, OR the L0-G4 Missing Skill remedy, OR an upstream change to the Deliverable Objective / Target CTA
  to_stage: The stage that adopts or applies the rule set (for C12, Stage 4A skill-prose-ablation-and-determinism-audit when its condition holds, otherwise Stage 5), OR L0-G6 Step 4 (layer decision), OR the Owner for confirmation for adoption
  output_artifact: Objective-First Rule Refactoring Record
  output_fields:
    - 1. Rule Classification Table (#, Original rule and location, Objective, Failure mode, Evidence, Classification: RETAINED / OBJECTIVE_DERIVED / HARD_INVARIANT / OBSOLETE / PENDING_CONFIRMATION, Disposition) + Reconciliation (extracted rules = rows)
    - 2. Refactored Rule Set (objective-derived rule: Objective, Why It Matters, Guiding Principle, Example Implementation; hard invariant: Rule, Why This Is Non-Negotiable; retained and pending rules)
    - 3. Owner Confirmation Questions (#, Question, Evidence needed, Current handling)
    - 4. Verification Log (Pre-registration date, Versions compared, Isolated runs per version per case, Blind grading; Case, Expected decision, Raw checklist score, Refactored score, Invariant violations; Verdict: PASS / FAIL / HOLD: Research Required)
    - 5. QC Gate
    - Handoff (To Owner for confirmation, To maintainer, To skill prose ablation and determinism audit)
  input_required:
    - Rule Set Under Review (required, with source, version, and date)
    - Deliverable Objective / Target CTA (required)
    - Owner for confirmation (required)
    - Origin Evidence (required, may be "none available")
    - Current Binding Constraints (required, may be "none")
    - Edge-Case Test Set (required before verification)
    - Project Overlay Rules (optional)
  acceptance_check:
    - decision-research-readiness-gate = GO
    - Every original rule has a row; extracted count equals row count
    - Every reconstructed objective cites evidence; unreconstructable objectives are marked [UNKNOWN]
    - Every objective-derived rule has Objective, Why It Matters, Guiding Principle, and Example Implementation; no arbitrary quota remains
    - Every hard invariant is a legal/compliance requirement, platform technical constraint, or safety/security boundary, stays mechanical, and states why it is non-negotiable
    - Every removed rule is confirmed not to be an invariant and its removal is approved; unknown or possibly binding rules remain PENDING_CONFIRMATION and unchanged
    - Verification Log shows pre-registered edge cases, isolated runs, blind grading, and Verdict = PASS
  pass_state:
    - Verdict = PASS: the verified rule set goes to the maintainer and, where applicable, to skill-prose-ablation-and-determinism-audit; adoption follows the Owner for confirmation's own release process
  hold_behavior:
    - Return HOLD: Research Required if Rule Set Under Review, Deliverable Objective / Target CTA, or Owner for confirmation is missing or unconfirmed
    - Return HOLD: Research Required for the affected input if Origin Evidence or Current Binding Constraints is not supplied
    - Return HOLD: Research Required for verification and adoption if no Edge-Case Test Set exists, isolated runs or blind grading are not possible, or no result is logged; a provisional refactor may still be recorded
    - If a PENDING_CONFIRMATION rule appears to be a safety, security, or legal boundary, hold the affected action until the owner answers
    - hold_propagation: a rule set on HOLD for adoption is not written into any skill, standard, or chain
  reject_route (Return-to-Stage Rules):
    - Verdict = FAIL (tie, worse score, or any invariant violation): revise the refactor, return to Step 2 or Step 3, and rerun verification; if the test set is reused after revision, record that reuse and add fresh edge cases where possible
    - A quota replaced by another quota: return to Step 3 and derive a guiding principle
    - Deliverable Objective / Target CTA changes upstream: rerun L0-G8 on the affected rules before they are reused
    - Rule set later draws feedback or causes a repeated failure: enter L0-G6 with the feedback signal
  owner_gate: Owner for confirmation confirms unknown objectives, confirms hard invariants, approves removal of a rule, and adopts the refactored rule set
~~~

---

## 3. Strengthening Chain 12 (Marketing AI Adoption, Governance and Output Quality)

### 3.1 Why Chain 12 Needs These Three Gates

In Router v6, Chain 12 assesses AI adoption readiness (Stage 1), drafts guidelines (Stage 2), locks a governance mandate (Stage 3), writes an output quality and voice standard (Stage 4), and checks text samples (Stage 5). The C12 Regression Guardrail Loop Addendum adds Stage 4A (prose and determinism audit) and Stage 5A (regression guardrail mining). For a Japanese in-house corporate marketing team, three recurring failures still stall AI operations:

1. **"Readers and users keep telling us where our AI-assisted content or shared prompts fail, but we only fix the one piece, and the same problem comes back next week."**
   - *Operational cause:* Feedback is treated as a correction to one output. Comments from free readers, social replies, repository issues, and feedback-form answers are easy to skip because they come from people who did not pay.
   - *Chain 12 fix:* Wire **`L0-G6` (`feedback-to-system-loop`)** after Stage 5 and Stage 5A, and on any incoming reader or user feedback. Every signal is logged in the Feedback Ledger, diagnosed by `L0-G4`, refactored objective-first by `L0-G8`, paved into the right layer by pull request, cascaded, rebuilt from scratch, and closed only after independent verification.

2. **"Our AI guideline and quality standard are full of impressive terms, and team members say they cannot tell what to actually do."**
   - *Operational cause:* Dense jargon and compressed compounds make unfinished rules sound finished, and line edits fix sentences without asking whether the rule can be said plainly.
   - *Chain 12 fix:* Wire **`L0-G7` (`plain-language-as-intelligence-test`)** on the Stage 2 guideline, the Stage 4 AI Output Quality Standard, and Stage 5 sample text before Stage 5 checks. Passages whose thinking is unfinished return to Stage 2 or Stage 4 instead of being polished.

3. **"Every time an AI output fails, someone adds a rule like 'always include three examples'. The manual grows, and the team follows the letter without understanding the point."**
   - *Operational cause:* Fixes are copied in as mechanical instructions or quotas, without the outcome they exist to produce.
   - *Chain 12 fix:* Wire **`L0-G8` (`objective-first-rule-refactoring`)** on Stage 2 and Stage 4 rule sets, and before Stage 4A. `objective-first-rule-refactoring` states that it runs before the skill prose ablation and determinism audit, which then decides how the restored rules are enforced. A new rule is adopted only when `L0-G4` classifies the cause as `Missing Skill` and `L0-G8` verification returns `PASS`.

### 3.2 Additive Stage-Level Contracts for Chain 12 (Extending Router v6 Section 7.4)

The contracts below extend Router v6 Section 7.4 and the C12 Regression Guardrail Loop Addendum additively without modifying any existing C12 contract row.

The IDs C12-L0-06 to C12-L0-08 are also used, for different contracts, in the Layer 0 Reuse Freshness Gate wiring. Both sets apply; name the file with the ID when you cite one.

| # | From | To | Gate Wired | Output Artifact and Fields | Acceptance Check | Reject Route |
|---|---|---|---|---|---|---|
| **C12-L0-06** | Stage 2 Draft AI Marketing Guideline | Stage 3 governance mandate lock | **L0-G8** (`objective-first-rule-refactoring` v1.0.1), then **L0-G7** (`plain-language-as-intelligence-test` v1.0.1) | Objective-First Rule Refactoring Record; Plain Language as Intelligence Test Record | Every guideline rule classified and traced to an objective; `Verdict = PASS` or provisional with adoption held; every guideline passage has a plain statement with insight preserved and no upstream returns | `L0-G8` `FAIL`: return to Step 2 or Step 3 of `L0-G8`. `L0-G7` upstream return: back to Stage 2 to clarify the rule. HOLD: stay until the missing input is supplied |
| **C12-L0-07** | Stage 4 AI Output Quality Standard | Stage 4A (when its condition holds) or Stage 5 | **L0-G8**, then **L0-G7** | Same two records for the quality standard | Same as C12-L0-06, applied to the quality standard; restored objectives preserved for Stage 4A | `L0-G8` `FAIL`: revise and rerun. `L0-G7` upstream return: back to Stage 4. HOLD: Stage 4A and Stage 5 do not start |
| **C12-L0-08** | Stage 5 sample text (before `ja-en-anti-slop`) | Stage 5 `ja-en-anti-slop` -> `line-editing-ja` -> `fact-checking-ja` -> `publishing-qa` | **L0-G7** | Plain Language as Intelligence Test Record for each sample | Every sample claim can be said plainly; insight preserved; no upstream returns | Upstream return: back to the sample author or Stage 4 standard. Insight lost: restore and rerun `L0-G7` |
| **C12-L0-09** | Stage 5 failed samples, Stage 5A defect clusters, weekly C12-R findings, or any reader or user feedback on AI output or shared skills | `L0-G4` `root-cause-before-action`, then the matching remedy | **L0-G6** (`feedback-to-system-loop` v1.0.1) | Feedback-to-System Loop Record and Feedback Ledger entry | Signal captured with locator and date; root cause located; lesson objective-first; layer chosen; change proposed by pull request and wired; cascade recorded; independent verification `PASS` | Step 7 `FAIL`: return to the step where the failure began. HOLD: ledger entry stays open; no closure |
| **C12-L0-10** | `L0-G6` Step 6 cascade and rebuild | Stage 5 re-check of rebuilt samples, then Stage 5A | `delete-and-rebuild-rule` v1.0.2 | Delete and Rebuild record with `generation_mode: from_scratch`, `upstream_skill_fix_ref`, `archived_output_ref` | Failed sample archived, not patched; rebuilt from the fixed standard or skill; all Stage 5 checks rerun | Rebuilt sample fails again: restart `delete-and-rebuild-rule` Step 1 and reopen the ledger entry |

---

## 4. User Needs Solved (Plain Business Language)

The table below translates each wired Layer 0 gate into the everyday business problem it solves for an in-house corporate marketing manager.

| Everyday Problem a Corporate Marketer Faces | Gate That Solves It | Plain-Language Fix | Chains Most Impacted |
|---|---|---|---|
| "People keep pointing out the same problems in our articles, posts, and shared prompts, including readers who never paid us, and we fix each piece by hand without fixing how it was made." | **L0-G6** (`feedback-to-system-loop`) | Every piece of feedback or failed check is written down, traced to the step that allowed it, turned into a lasting improvement of the shared instructions, and checked by someone other than the author before it is closed. Free reader and open-source user feedback counts the same as client feedback. | All chains C1 to C21 (especially C6, C11, C12, C19) |
| "Our plans, slides, and guidelines sound impressive, but colleagues and executives cannot say what we actually mean, and sometimes the thinking behind them is not finished." | **L0-G7** (`plain-language-as-intelligence-test`) | Before quality checks, each claim must be sayable in everyday words without losing its point. Wording that cannot be said plainly goes back to the person who owns the thinking, instead of being polished. | All chains C1 to C21 that produce text (especially C5, C6, C12, C15, C16, C17, C19) |
| "Our manuals and checklists keep growing with rules like 'always add three examples', and people follow them without knowing why, so they fail in new situations." | **L0-G8** (`objective-first-rule-refactoring`) | Before a rule is adopted, it is traced to the result it is meant to produce and rewritten around that result. Only legal, platform, or safety rules stay mechanical, and outdated rules are retired with the owner's approval. | All chains C1 to C21 that write rules (especially C12 and C15) |

---

## 5. Verification and Merge-Safety Notes

- **Zero conflict with Router v6 and open PRs:** This file is strictly additive (`docs/Chain_Router_v6_1_Layer0_Feedback_PlainLanguage_ObjectiveFirst_Wiring.md`). It does not modify `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`, `skills/front-door-triage/SKILL.md`, any existing addendum, or any existing skill file, so it merges cleanly alongside open router PRs (#34, #35, #40, #41, and others).
- **Public repository boundary hygiene:** Contains zero brand-specific overlays, zero internal repository references, zero vendor/model/tool names, and uses only generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).
- **No arbitrary quotas:** No gate in this addendum sets a count of rewrites, examples, visuals, or terms. Each gate passes on its skill's own objective-based conditions.
- **Missing companions:** `meta-layer-skill-abstraction` and `upstream-change-dependency-cascade` are not on `main` and are not referenced as skill paths (Section 0.2).

## Skills Executed

- `feedback-to-system-loop` v1.0.1: inspected verbatim and wired as cross-chain gate L0-G6
- `plain-language-as-intelligence-test` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G7
- `objective-first-rule-refactoring` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G8
- `root-cause-before-action` v1.0.0: diagnosis step inside L0-G6 Step 2 verified against its bucket and handoff rules
- `delete-and-rebuild-rule` v1.0.0: handling of outputs that did not pass QA, inside L0-G6, verified against its classification and rebuild rules
- `decision-research-readiness-gate` v1.0.1: Stage 0 evidence-gate composition verified across L0-G6 through L0-G8
