# Chain Router v6.1 L0 Reuse Freshness Gate Wiring (Additive Addendum to Router v6)

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace
**Type:** Additive addendum. Router v6 is not edited by this document. The existing Layer 0 wiring addendum (docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md) is not edited by this document. Parallel router PRs can land without merge conflict because every rule here is written as a cross-chain stage gate or an additive contract referencing v6 stages by number.
**Scope:** 100% brand-agnostic, domain-agnostic, model-agnostic, and tool-agnostic. Any organization's voice, visual identity, or governance overlay enters only through generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).

## 0. Purpose and Trigger Context

Router v6 (`docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`) routes an incoming marketing problem to one pre-built chain across C1 to C21 and runs that chain stage by stage. PR #66 merged `reuse-freshness-gate` v1.0.1 onto main as a Layer 0 universal meta-process: before anything made or decided in the past is applied, reused, handed on, or acted on, it is checked against the current upstream inputs and returns `Fresh`, `Possibly Stale`, or `HOLD: Research Required`. Only `Fresh` items may proceed.

The existing Layer 0 wiring addendum wires four other Layer 0 skills as cross-chain gates `L0-G1` through `L0-G4` across C1 to C21. It does not wire a reuse-freshness gate. Without that gate, chains that reuse prior outputs can carry stale decisions into live surfaces. Typical reuse already written into Router v6 and its addenda includes:

- shared Stage 1 maturity-record reuse between C14 and C15
- C15 Stage 3L reuse of a C12 Stage 4L Native-Language Skill Authoring Decision Record
- C9 Stage 8 reuse of `boss-agreement-kit` for the final approval memo
- recurring content calendars, weekly social loops, and series production in C6
- approved packets re-sent to publishing (C5, C6, C19)
- C12 living-chain refresh, locked guidelines, and approved sample sets handed to C6
- locked taglines, bios, templates, prior drafts, memory notes, and earlier instructions reused in a later run

This addendum wires `reuse-freshness-gate` as the next Layer 0 cross-chain gate, maps it per chain C1 to C21, states boundaries against neighboring skills that exist on main, defines the stage-to-stage handoff contract, and records the Japanese corporate-marketer needs it solves.

### 0.1 Sources Inspected (on `main`)

| Source | Path / Ref | Version |
|---|---|---|
| Router v6 | `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md` | v6 |
| Layer 0 meta-process gate wiring | `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md` | additive addendum; gates `L0-G1` through `L0-G4` |
| Content entry pair wiring | `docs/Chain_Router_Content_Entry_Pair_Wiring.md` | additive addendum |
| C12 regression guardrail loop | `docs/Router_v6_C12_Regression_Guardrail_Loop_Addendum.md` | additive addendum |
| C13 to C15 handoff sync | `docs/Router_v6_C13_C15_v1_1_0_Handoff_Sync_Addendum.md` | additive addendum; shared Stage 1 reuse |
| C19 humor gate | `docs/Chain_Router_v6_C19_Humor_Gate_Addendum.md` | additive addendum |
| Threads organic growth | `docs/Router_Addendum_Threads_Organic_Growth.md` | additive addendum |
| Reuse Freshness Gate | `skills/reuse-freshness-gate/SKILL.md` | v1.0.0 (2026-12-29) |
| Delete and Rebuild Rule | `skills/delete-and-rebuild-rule/SKILL.md` | v1.0.0 (2026-12-29) |
| Feedback-to-System Loop | `skills/feedback-to-system-loop/SKILL.md` | v1.0.1 (2026-12-29) |
| Decision Research Readiness Gate | `skills/decision-research-readiness-gate/SKILL.md` | v1.0.1 (frontmatter); F1 header still records v1.0.0 |
| Front-door triage | `skills/front-door-triage/SKILL.md` | v0.3.6; does not list Layer 0 gates |

Open pull requests inspected on 2026-12-29 for gate-ID collision: #34 (`G0` research-readiness wiring), #35 (Router v6.1 C6 growth-loop file), #37, #38, #40 (living-doc and cascade edits to Router v6 and selected skills), #41, #42, #46, #49, #50, #52, #58. None of those pull requests assign `L0-G5` or any later `L0-G` identifier. `L0-G1` through `L0-G4` (including `L0-G2a` and `L0-G2b`) exist only in `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md` on main.

### 0.2 Gate ID choice

| Candidate | Status | Decision |
|---|---|---|
| `L0-G1` | Taken: `pre-flight-skill-discovery` | Do not reuse |
| `L0-G2a` / `L0-G2b` | Taken: `delegation-contract-enforcer` | Do not reuse |
| `L0-G3` | Taken: `first-glance-taste-and-craft-critique` | Do not reuse |
| `L0-G4` | Taken: `root-cause-before-action` | Do not reuse |
| `G0` | Used by open PR #34 for research readiness, not an `L0-G` identifier | Distinct; no collision |
| **`L0-G5`** | Unused on main and in open PR docs | **Assigned to `reuse-freshness-gate` v1.0.1** |

### 0.3 Composition with existing gates

`L0-G5` composes with the gates already named on main and with the open research-gate addendum, without restating their rules:

- `L0-G1` still locks the Execution Manifest before a stage builds. `L0-G5` then checks any past item that stage is about to apply.
- `L0-G2a` / `L0-G2b` still govern delegated dispatch and return. A delegated brief that attaches a past template, packet, or locked line runs `L0-G5` on that past item before dispatch.
- `L0-G3` still inspects a rendered deliverable before presentation. A `Fresh` verdict from `L0-G5` does not replace `L0-G3`.
- `L0-G4` still diagnoses a flagged flaw. A `Possibly Stale` hold is a reuse pause, not a quality-gate failure. If the same stale-reuse pattern keeps reaching a live surface, the pattern goes to `feedback-to-system-loop`.
- `decision-research-readiness-gate` decides whether evidence is sufficient for a decision. `reuse-freshness-gate` decides whether a past item may be applied. A missing required input on either gate returns `HOLD: Research Required` and stops the consuming stage.
- Crisis first still holds. A live incident routes to C10 at R1. `L0-G5` never delays C10 start. Inside C10, any past statement, FAQ, or approved packet reused for a public surface still runs `L0-G5` before that reuse.

---

## 1. Cross-Chain Gate Placement

Every chain in Router v6 (C1 through C21) inherits `L0-G5`. No chain needs to copy or restate the skill's rules; the chain invokes the gate at its trigger point.

| Gate ID | Skill Slug and Version | Exact Trigger Point Across C1 to C21 | Core Output Record | Blocking Rule |
|---|---|---|---|---|
| **L0-G5** | `reuse-freshness-gate` v1.0.1 | **Any stage that consumes an artifact not produced in the current run.** This includes an approved packet, locked tagline, slogan, or bio, template, prior draft, rule, memory note, earlier instruction, living-doc record, prior chain-stage output reused in a new run, shared Stage 1 record, or approved packet re-sent to publishing. The gate fires immediately before that item is applied, reused, copied, handed on, placed on a live surface, or acted on as a remembered rule. | `Reuse Freshness Record` | Only items with verdict `Fresh` may proceed. A locked or previously approved label does not skip the check. |

### 1.1 What counts as a past artifact

An artifact is a reuse item when it was made or decided before the current run, even if the current run later edits it. Current-run outputs that have not yet left the producing stage are not reuse items. A later stage in the same run that consumes an earlier stage of that same run is a normal handoff, not `L0-G5`, unless the earlier output is being reused after a pause, a new run, a new chain, or a living-doc store.

Locked, approved, and previously published items receive the same check as drafts. Locking protects a decision from casual re-debate. It does not preserve the decision after the reasons for it change.

### 1.2 Verdict handling (all chains)

| Verdict | What the consuming stage does | Route |
|---|---|---|
| `Fresh` | Apply the item. Record the one-line reason required by the skill. | Continue the named v6 stage. |
| `Possibly Stale` | Do not apply the item. Pause any action already in motion that carries it. Mark the gap with a visible placeholder. | Return the item to its Originating Process for revalidation against current upstream inputs. After revalidation, run `L0-G5` again. If the item cannot be revalidated and the deliverable containing it fails review, hand the failed deliverable to `delete-and-rebuild-rule`. |
| `HOLD: Research Required` | Do not apply the item. Name each missing required input and the record that must supply it. Never invent origin dates, upstream versions, or revalidation records. | Propagate the existing HOLD rule: the holding stage does not run onward, downstream stages wait, the owner is told, and the chain does not invent the missing record to continue. Resume at the same `L0-G5` check when the missing inputs arrive. |

If reuse reveals that several items depend on the same changed upstream input, hand that change to the upstream change cascade process (whole-impact map). `L0-G5` itself remains the point-of-use check on each item.

### 1.3 Chain-by-chain application matrix (C1 to C21)

The table maps the primary reuse points already written into Router v6 and its main-branch addenda. The standing trigger in Section 1 still applies to any other past item a stage consumes.

| Chain | Chain Name (Router v6) | Past artifacts typically reused | Where L0-G5 fires | Possibly Stale return | HOLD: Research Required |
|---|---|---|---|---|---|
| **C1** | Root-Problem to Strategy and Decision (Default) | Prior StrategyDecisionRecord, journal entry, locked memo, earlier diagnosis, remembered strategy instruction | Before Stage 1 strategy construction consumes a prior decision; before the optional post-approval deck reuses a locked memo or quadrant text; before a later cycle reuses a journal prediction | Originating C1 stage that produced the record (Stage 0, Stage 1, or the journal stage), or C1 Stage 0 if the governing assumption itself is in doubt | Stop the consuming C1 stage; name the missing Reuse Item fields, Current Upstream Inputs, Originating Process, or Owner |
| **C2** | Brand Positioning, Architecture and Differentiation Rebuild | Locked Brand Holotype Model, positioning statement, brand mantra, tagline, slogan, prior brand-definition pack | Before Stage 5 brand definition reuses a locked holotype or mantra; before a locked tagline or slogan is reused; before BrandDefinitionPack is handed to C5 or C6 | Brand definition, positioning, or internal brand mantra: C2 Stage 5 (brand-holotype, positioning-statement, brand-mantra) or C2 Stage 4 if the positioning choice changed. Locked taglines and customer-facing slogans: Originating Process is `tagline` v0.1.5 in **Revalidation Mode** (C2 Stage 9, Router v6.0.9 Section 7.8); the owner chooses among the revalidated options, and the skill never declares a winner | Stop Stage 5 or the C5/C6 handoff; do not ship a locked line whose upstream inputs are unconfirmed |
| **C3** | Funnel, Growth and Conversion Bottleneck Fix | Prior bottleneck report, earlier fix specification, reused page-copy template, logged C1 clearance | Before Stage 7 fix design reuses a prior fix spec or template; before a returned C1-to-C3 case reuses the logged clearance as current | C3 Stage 7, or C3 Stage 1 if the repeat-fix guard or clearance is the reused item | Stop Stage 7 or the return-rule check; do not treat an undated clearance as current |
| **C4** | New Product, Category and Market Entry Launch | Prior discovery synthesis, willingness-to-pay record, earlier launch memo, reused offer template | Before Stage 4 offer design reuses prior discovery; before LaunchDecisionMemo is handed to C5 or C6 | C4 Stage 3 (discovery) or Stage 4 (offer), matching the originating process | Stop the consuming stage; missing interview or offer records stay missing |
| **C5** | Campaign, Creative and Media Execution | Approved strategy hand, locked Brand Holotype Model, prior campaign brief, reused creative template, approved packet re-sent to production or publishing | Before Stage 2 brief reconciliation consumes the strategy hand and holotype; before Stage 6 production reuses an approved packet; before Stage 9 launch reuses a prior launch record | C2 Stage 5 for brand lines; C5 Stage 2 for the brief; C5 Stage 4 or Stage 6 for creative or production packets | Stop the consuming C5 stage; an approved packet with missing origin or upstream versions stays held |
| **C6** | Owned Content, SEO/GEO and Organic Distribution Engine | Prior calendar, voice system, article template, series bible, weekly social slot plan, approved article packet, reused hook or bio | Before Stage 3 voice reuse; before Stage 4 calendar reuse; before Stage 5 per-article planning reuses a template or prior outline; before Stage 9 distribution reuses a prior post, hook, or packet | C6 Stage 3, Stage 4, Stage 5, or Stage 9, matching the originating process; C2 Stage 5 if the reused line is a locked brand line | Stop the consuming C6 stage; a recurring calendar does not proceed on unconfirmed upstream strategy or audience |
| **C7** | Retention, Churn and Customer Expansion | Prior retention playbook, win-back sequence, health-portfolio record, reused lifecycle template | Before Stage 6 retention design reuses a prior loop or sequence; before Stage 10 handoff reuses a prior RetentionPlan | C7 Stage 6, or C7 Stage 2/3 if the reused item is a health or churn record | Stop Stage 6; do not send a lifecycle template whose audience or offer inputs are unconfirmed |
| **C8** | Pricing, Commercial Offer and Revenue Economics | Prior pricing memo, tier sheet, offer template, earlier unit-economics record | Before Stage 4 offer structure reuses a prior tier or bundle sheet; before Stage 12 customer communication reuses a prior price-change notice | C8 Stage 3 or Stage 4 for the offer; C8 Stage 12 for the notice | Stop the consuming stage; a prior price sheet with missing cost or offer inputs stays held |
| **C9** | Agency, Vendor, Budget and Proposal Audit | Owner strategy statement, prior audit verdict, locked Owner Mandate, reused `boss-agreement-kit` memo at Stage 8 | Before Stage 1 audit consumes the strategy statement; before Stage 5 mandate lock reuses a prior mandate; before Stage 8 reuses `boss-agreement-kit` for the final approval memo | C1 or the strategy owner for the strategy statement; C9 Stage 5 for the mandate; C9 Stage 8 for the reused memo | Stop the consuming C9 stage; a reused approval memo with missing origin or mandate version stays held |
| **C10** | Incident, Crisis and Competitive Threat Response | Prior crisis statement, FAQ, holding line, approved packet from an earlier incident | C10 starts immediately. Before Stage 4 reuses any past statement or FAQ on a public surface; before Stage 8 resumes a paused chain with a prior packet | C10 Stage 4 originating process, after the fact base is current; paused chain's originating stage if the reused item belongs to that chain | C10 start is not held. Public reuse of a past statement stays held until required freshness inputs are supplied |
| **C11** | Measurement, Reporting and Iteration | Prior Commitment Record, earlier results report, reused chart template, prior presenting-results pack | Before Stage 5 journal review consumes a prior Commitment Record; before Stage 7 presentation reuses a prior report template | Originating chain that wrote the journal, or C11 Stage 5 if the review record itself is reused | Stop Stage 5 or Stage 7; a missing journal is recorded as missing, never invented |
| **C12** | Marketing AI Adoption, Governance and Output Quality | Locked AI guideline, Owner Mandate, AI Output Quality Standard, Stage 4L language record, approved sample set, prior Refresh Log, templates handed to C6 | Before Stage 2 reuses an earlier guideline; before Stage 4 reuses a locked language record or voice reference; before Stage 5 reuses an approved sample; before Stage 6 hands the pack to C6; during the weekly Living-Chain Refresh when a prior skill, rule, or sample is applied again | C12 Stage 2, Stage 3, Stage 4L, Stage 4, or Stage 5, matching the originating process; C12-R when the reused item is a Refresh Log finding | Stop the consuming C12 stage; C12 already returns HOLD: Research Required on Stage 4L when required inputs are missing, and L0-G5 uses the same stop |
| **C13** | Internal Brand, Purpose Alignment and Organizational Penetration | Prior purpose statement, credo draft, workshop kit, penetration program, internal handbook line | Before Stage 2 reuses a prior purpose draft; before Stage 5 reuses a prior program; before an executive deck reuses a locked internal line | C13 Stage 2a/2b for purpose; C13 Stage 4 for credo; C13 Stage 5 for the program | Stop the consuming C13 stage; a previously approved purpose line still needs current upstream inputs |
| **C14** | Marketing Organization, Brand Management System and Leader Advisory | Shared Stage 1 maturity record, Brand Decision History Log, prior operating model, handover notes | Before Stage 1 reuses a prior maturity record; before Stage 3 reuses the decision history log; before Stage 5 development reuses a prior plan | C14 Stage 1 for the maturity record; C14 Stage 3 for the history log; C14 Stage 5 for the development plan | Stop the consuming C14 stage; a maturity record without origin date or current upstream inputs stays held |
| **C15** | Marketing Capability Building and Training Program Design | Shared Stage 1 maturity record from C14, C12 Stage 4L language record reused at Stage 3L, prior curriculum, practice kit, reusable trainee templates | Before Stage 1 reuses the shared maturity record; before Stage 3L reuses a C12 Stage 4L record; before Stage 3 or Stage 4 reuses a prior kit or template | C14/C15 Stage 1 for the maturity record; C12 Stage 4L or C15 Stage 3L for the language record; C15 Stage 2/3 for curriculum or kit | Stop the consuming C15 stage. C15 Stage 3L already returns HOLD: Research Required when language inputs are missing; L0-G5 adds the reuse check when a prior record is applied |
| **C16** | Executive Memo and Deck Bulletproofing | Supplied memo or deck draft, locked one-page memo, prior slide blueprint, reused figure pack | Before Stage 1 locks or rebuilds from a supplied memo; before Stage 3 builds a deck from a locked memo produced in an earlier run | C16 Stage 1 for the memo; the owning chain (C1, C9, or C11) if the locked source came from that chain | Stop Stage 1 or Stage 3; a supplied draft with missing origin or upstream decision stays held |
| **C17** | B2B Landing Page Diagnosis and Trust Redesign | Current live page, prior wireframe, reusable next-time template, locked brand line on the page | Before Stage 1 redesign reuses the current page copy, proof card, or next-time template; before Stage 6 republish reuses an approved page packet | C17 Stage 1 for page copy and template; C2 Stage 5 if the reused line is a locked brand line | Stop Stage 1 or the republish handoff; missing page origin or current offer inputs stay missing |
| **C18** | Owned Media and B2B Newsletter Launch | Prior platform decision, hub architecture, onboarding sequence, newsletter template, monthly audit record | Before Stage 2 reuses a prior hub plan; before Stage 4 reuses a prior sequence; before Stage 7 monthly audit reuses last month's pack | C18 Stage 1, Stage 2, Stage 4, or Stage 7, matching the originating process | Stop the consuming C18 stage; a launch packet with missing consent or platform inputs stays held |
| **C19** | Anti-Slop Pre-Flight Publishing | Finished or nearly finished draft from C5 or C6, prior cleared packet, reused hook, hub edition, or newsletter digest | Before Stage 1 line edit consumes a draft produced in an earlier run; before Stage 5 repurposing reuses a cleared article; before Stage 6 publishing reuses an approved packet | Owning chain drafting stage (C5 or C6), or C19 Stage 5 for a digest that adds a new claim | Stop Stage 1 or Stage 6; a previously cleared draft still needs current upstream inputs before it is treated as ready to publish |
| **C20** | Proof and Case-Study Packaging | Receipt library item, prior proof card, reusable template, customer quote, permission record | Before Stage 1 packaging reuses a receipt, quote, or template; before Stage 4 newsletter issue reuses a proof card | C20 Stage 1 for the card or template; the originating evidence owner if the quote or permission record is the reused item | Stop Stage 1; missing permission, origin date, or current claim inputs stay held |
| **C21** | Visual Explainer and Business Manga QA | Approved source explanation, prior rendered diagram or manga pages, reused visual template | Before Stage 0 intake consumes a source explanation or rendered pages from an earlier run; before Stage 4 release reuses an approved visual packet | Owning creation chain (C6 or C5) for the source explanation; the visual producing process for the rendered pages | Stop Stage 0 or Stage 4; missing source origin or current offer inputs stay held |

Cross-cutting suites inherit the same trigger:

- **Section 4A.1 social execution output suite:** before packet assembly reuses a prior packet, hook, bio, or Brand Holotype Model, run `L0-G5`. `Possibly Stale` returns to the owning chain stage that produced the packet or brand line.
- **Section 4A.2 universal executive slide deck pair:** before corporate-slide-deck-architecture-and-design consumes a locked memo, quadrant text, or `boss-agreement-kit` memo from an earlier run, run `L0-G5`. `Possibly Stale` returns to the owning chain's lock stage.

**Locked taglines and slogans in any chain (Router v6.0.9):** Every customer-facing surface should carry a promise that matches the current strategy. Any chain whose L0-G5 check returns `Possibly Stale` for a locked tagline or customer-facing slogan sends it to its Originating Process, `tagline` v0.1.5 in **Revalidation Mode**. Keep the line out of new deliverables until the owner chooses. Save the owner-approved line to `brand-voice-lock.md` and run L0-G5 again.

---

## 2. Boundaries with neighboring skills on main

Only skills that exist as `SKILL.md` files on main are referenced by slug below. The upstream change cascade is named because `reuse-freshness-gate` v1.0.1 names it as a neighboring process. No skill folder for that cascade exists on main at inspection, so this addendum does not cite a cascade slug or version.

| Neighbor | Slug and version on main | Trigger | What it decides or does | Boundary with L0-G5 |
|---|---|---|---|---|
| Reuse Freshness Gate (this gate) | `reuse-freshness-gate` v1.0.1 | A past item is about to be applied or reused | Checks that one item against the current upstream inputs and returns `Fresh`, `Possibly Stale`, or `HOLD: Research Required` | Point-of-use check. Does not map every downstream dependency, rebuild deliverables, or change the production system. |
| Upstream change cascade | Not present as a skill folder on main. Named by `reuse-freshness-gate` v1.0.1 as the upstream change dependency cascade process | An upstream input changes | Maps all downstream dependencies and updates them from the top down | Whole-impact map when upstream changes. `L0-G5` works backward from one item at the moment of reuse and catches items the cascade has not yet reached. If reuse reveals that several items depend on the same changed input, hand that change to the cascade. |
| Delete and Rebuild Rule | `delete-and-rebuild-rule` v1.0.2 | A deliverable fails a quality gate or receives substantive feedback | Fixes the upstream process, archives the failed output, and regenerates the deliverable from scratch. Failed outputs are regenerated, never patched. | `L0-G5` only decides whether a past item may still be used. If a `Possibly Stale` item cannot be revalidated and the deliverable containing it fails review, hand it to `delete-and-rebuild-rule`. |
| Feedback-to-System Loop | `feedback-to-system-loop` v1.0.1 | A person gives feedback or a check finds a flaw | Turns the feedback into a lasting improvement to the production system | `L0-G5` handles the immediate reuse decision. If stale items keep reaching reuse, send that pattern to `feedback-to-system-loop`. |
| Decision Research Readiness Gate | `decision-research-readiness-gate` v1.0.2 | A decision stage is about to commit a direction, price, or public statement | Separates verified facts from critical unknowns and returns `GO` or `HOLD: Research Required` | Evidence readiness governs whether a decision can run. `L0-G5` governs whether a past item may be applied. Either `HOLD: Research Required` stops the consuming stage. `reuse-freshness-gate` itself returns HOLD from its own Required Evidence Inputs; it does not replace the decision-research gate. |

`L0-G5` does not replace domain-specific rules that restrict reuse, such as limits on repeating quoted evidence. It does not publish, approve release, or choose among revalidated creative options.

---

## 3. Explicit Stage-to-Stage Handoff Contract

The contract follows the Router v6 Section 7.1 `HandoffContract` schema and uses the exact input, output, and handoff field names defined in `skills/reuse-freshness-gate/SKILL.md` v1.0.0, including the skill's Handoff Contract section.

### 3.1 Gate L0-G5: `reuse-freshness-gate` v1.0.1

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain), plus Section 4A.1 and Section 4A.2 when those suites consume a past artifact
  from_stage: Any stage N that is about to consume an artifact not produced in the current run
  to_stage: Stage N execution, but only for items whose verdict is Fresh; Originating Process for each Possibly Stale item; Owner for confirmation when a stale item was about to reach a live surface
  output_artifact: Reuse Freshness Record
  output_fields:
    - Item
    - Origin date
    - Upstream inputs
    - Latest upstream change
    - Verdict: Fresh / Possibly Stale / HOLD: Research Required
    - Action
    - Revalidation Handoff: item, Originating Process, upstream inputs that changed, paused action and placeholder; or "none" when every item is Fresh
    - Owner Notice: plain-language notice, or none
  input_required:
    - Reuse Item (required): the past item, its type, its origin date, and the upstream inputs it was based on
    - Intended Use (required): where and how the item will be applied, and whether it would reach a live surface
    - Current Upstream Inputs (required): the current versions of every upstream input the item depends on, each with its latest change date or version. Brand Voice & House Style and Project Overlay Rules enter here only when the item depends on them
    - Prior Revalidation Records (optional): dated records showing that the item was previously checked against later upstream inputs
    - Originating Process (required): the skill or process that created the item and can revalidate it
    - Owner for confirmation (required): the role that decides among revalidated options and is told when a stale item was about to reach a live surface
  acceptance_check:
    - Every past item about to be applied has one record, including locked and approved items
    - Every relevant current upstream input is compared by date or version and by content
    - Verdict is Fresh, and the record carries a one-line reason
    - No Possibly Stale or held item is applied
    - When a stale item was about to reach a live surface, an Owner Notice is recorded
  hold_behavior:
    - Return HOLD: Research Required if Reuse Item, Intended Use, Current Upstream Inputs, Originating Process, or Owner for confirmation is missing or unconfirmed
    - Name each missing input and what record must supply it
    - Do not apply the item while it is on hold
    - Never invent origin dates, upstream versions, or revalidation records
    - Propagate the existing HOLD rule: the holding stage does not run onward, downstream stages wait, the owner is told, and the chain does not invent the missing record to continue
  reject_route:
    - On Possibly Stale: do not apply the item; pause any action already in motion that carries it; mark the gap with a visible placeholder; return the item to its Originating Process for revalidation against current upstream inputs; re-run L0-G5 on the returned item
    - If a Possibly Stale item cannot be revalidated and the deliverable containing it fails review: hand the failed deliverable to delete-and-rebuild-rule v1.0.2 (archive and regenerate from scratch; do not patch)
    - If several reused items depend on the same changed upstream input: hand that change to the upstream change cascade process for the whole-impact map, while L0-G5 continues to check each item at the point of use
    - If stale items keep reaching reuse: send that pattern to feedback-to-system-loop v1.0.1
  owner_gate: Owner for confirmation receives the notice when a stale item was stopped before a live surface, and decides among revalidated options. Creative choice stays with the owner.
~~~

### 3.2 Downstream handoffs named by the skill

- Calling skill or requester: receives the Reuse Freshness Record and applies only `Fresh` items.
- Originating Process: receives each `Possibly Stale` item for revalidation against current upstream inputs.
- Owner for confirmation: receives the notice for any stale item stopped before a live surface.
- Neighboring skills: receive work only as described in Section 2.

### 3.3 HOLD propagation (existing rule)

Router v6 and its main-branch addenda already stop a stage on `HOLD: Research Required`: the missing input or source is named, the owner is told, and downstream stages wait. C12 Stage 4L and C15 Stage 3L already use that stop. `L0-G5` uses the same stop. A HOLD is not converted into `Possibly Stale`, and `Possibly Stale` is not converted into HOLD. If open PR #34 later lands its `G0` research-readiness wiring, a `G0` HOLD and an `L0-G5` HOLD both stop the chain; neither gate replaces the other.

---

## 4. Strengthening Chain 12 (Marketing AI Adoption, Governance and Output Quality)

### 4.1 Why Chain 12 needs L0-G5

In Router v6, Chain 12 assesses readiness, drafts guidelines, locks a governance mandate, writes an output quality and voice standard, and checks text samples. After that first pass, daily AI operations reuse locked rules, templates, sample packets, and language-decision records. The existing Layer 0 wiring addendum already covers discovery, delegation, rendered craft, and failure routing for C12. It does not check whether those reused items still match current upstream inputs.

For a Japanese in-house corporate marketing team, three reuse failures show up after the guideline exists:

1. **"The guideline and quality standard were approved last year. Can the team keep using them as they are?"**
   - *Operational cause:* a locked or approved label is treated as permanent. Strategy, audience, disclosure duties, or the authoring-language decision can change after the lock.
   - *Chain 12 fix:* run **`L0-G5`** before Stage 2 reuses an earlier guideline, before Stage 4 reuses a locked language record or voice reference, and before Stage 6 hands the pack to C6.

2. **"After the strategy or audience changed, old templates and stock phrases still appear in AI drafts."**
   - *Operational cause:* Stage 5 samples and C6 production reuse templates and banned-pattern lists from the prior cycle without a point-of-use check.
   - *Chain 12 fix:* run **`L0-G5`** before Stage 5 reuses an approved sample or template, and again when C6 consumes the C12 pack.

3. **"Before we hand the pack to an agency or a successor, are old decisions still sitting in the rules?"**
   - *Operational cause:* living-chain refresh compares skills, but a previously approved sample set or mandate can still be handed on without a freshness check.
   - *Chain 12 fix:* run **`L0-G5`** during the weekly Living-Chain Refresh whenever a prior skill, rule, sample, or mandate is applied again, and before any handoff of the AIAdoptionGovernancePack.

### 4.2 Additive Stage-Level Contracts for Chain 12 (Extending Router v6 Section 7.4)

The contracts below extend Router v6 Section 7.4 (`C12-01` through `C12-14` and `C12-R`) additively without modifying any existing C12 contract row. They also sit beside the C12-L0-01 through C12-L0-05 rows in the existing Layer 0 wiring addendum, which this document does not edit.

The IDs C12-L0-06 to C12-L0-08 are also used, for different contracts, in the Layer 0 Feedback, Plain-Language and Objective-First wiring. Both sets apply; name the file with the ID when you cite one.

| # | From | To | Gate Wired | Output Artifact and Fields | Acceptance Check | Reject Route |
|---|---|---|---|---|---|---|
| **C12-L0-06** | Stage 0 case facts, or a prior approved guideline / mandate / quality standard / Stage 4L record | Stage 2, Stage 4L, or Stage 4, whichever is about to reuse that item | **L0-G5** (`reuse-freshness-gate` v1.0.1) | `Reuse Freshness Record` (Item, Origin date, Upstream inputs, Latest upstream change, Verdict, Action, Revalidation Handoff, Owner Notice) | Every reused locked or approved item has a record; verdict `Fresh` with a one-line reason; locked label did not skip the check | `Possibly Stale`: return to C12 Stage 2, Stage 3, Stage 4L, or Stage 4, matching the Originating Process. `HOLD: Research Required`: stop the consuming stage and name the missing inputs |
| **C12-L0-07** | Stage 4 AI Output Quality Standard and any reused sample, template, or voice reference | Stage 5 sample checks, and later C6 production under the approved rules | **L0-G5** (`reuse-freshness-gate` v1.0.1) | `Reuse Freshness Record` for each reused sample, template, or voice reference | Only `Fresh` items enter Stage 5 or the C6 handoff | `Possibly Stale`: return to C12 Stage 4, or to C6 Stage 3 if the reused item is a voice system produced there. Failed deliverable after failed revalidation: `delete-and-rebuild-rule` v1.0.2 |
| **C12-L0-08** | Weekly Living-Chain Refresh, or Stage 6 exit pack | C12-R compare step, Stage 6 handoff to C6 or C11 | **L0-G5** (`reuse-freshness-gate` v1.0.1) | `Reuse Freshness Record` for each prior skill finding, rule, sample, or mandate about to be applied again | Refresh does not treat last week's approved pack as current without a `Fresh` record | `Possibly Stale`: hold the affected C12 stage until the Originating Process revalidates. Repeated stale reuse: `feedback-to-system-loop` v1.0.1 |

---

## 5. User Needs Solved (Plain Business Language)

The table below translates `L0-G5` into everyday problems a Japanese in-house corporate marketing manager actually asks.

| Everyday Problem a Corporate Marketer Faces | Gate That Solves It | Plain-Language Fix | Chains Most Impacted |
|---|---|---|---|
| 「去年承認された資料・コピーをそのまま使って大丈夫か」 | **L0-G5** (`reuse-freshness-gate`) | Before last year's approved deck, copy, or packet is used again, the team checks it against the current strategy, audience, and offer. An old approval only shows that the item was acceptable then. | C1, C5, C9, C12, C16, C19 |
| 「戦略が変わった後に古いテンプレや定型文が混ざる」 | **L0-G5** (`reuse-freshness-gate`) | After the audience, positioning, or goal changes, every reused template, calendar line, bio, and stock phrase is checked at the moment of reuse. A stale item is held and sent back to the process that made it. | C2, C5, C6, C12, C17, C18 |
| 「代理店・後任に渡す前に古い決定が残っていないか」 | **L0-G5** (`reuse-freshness-gate`) | Before a pack is handed to an agency, a successor, or the next chain, reused decisions, mandates, and locked lines are checked. Anything possibly stale is paused, the owner is told, and the originating process revalidates it. | C9, C12, C14, C15, C16 |
| 「C14で作った成熟度診断を、C15の研修設計でそのまま使ってよいか」 | **L0-G5** (`reuse-freshness-gate`) | Shared Stage 1 reuse is allowed only when the maturity record is still Fresh against current team, role, and goal inputs. | C14, C15 |
| 「承認済みの原稿を、公開キューにもう一度載せてよいか」 | **L0-G5** (`reuse-freshness-gate`) | An approved packet re-sent to publishing is checked again. If a live use is stopped, the owner receives a plain notice of what was paused and what happens next. | C5, C6, C19, C20 |

---

## 6. Verification and Merge-Safety Notes

- **Zero conflict with Router v6 and the existing L0 wiring addendum:** this file is strictly additive (`docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md`). It does not modify `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`, `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md`, `skills/front-door-triage/SKILL.md`, or any existing skill file. `front-door-triage` on main does not list Layer 0 gates, so no one-line pointer was added there.
- **Open router PRs:** #34 adds `docs/Chain_Router_v6_1_Research_Gate_Wiring.md` (`G0`). #35 adds `docs/Marketer_Problem_Spectrum_Chain_Router_v6_1.md`. #40 and #41 edit Router v6. This addendum adds a different file and names v6 stages by their current main-branch numbers.
- **Public repository boundary hygiene:** contains zero brand-specific overlays, zero internal repository references, zero vendor, model, or tool names, and uses only generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`).
- **Mechanical checks:** `aid_doc_check.py` and `aid_release_gate.py` are not present in this repository (no `scripts/` or `tools/` directory on main). See the pull request verification notes for the commands attempted and the local hygiene checks that were run on this file.

## Skills Executed

- `tagline` v0.1.4: PASS: inputs, outputs, and Revalidation Mode read and named as the Originating Process for locked taglines and customer-facing slogans (Router v6.0.9).

- `reuse-freshness-gate` v1.0.0: inspected verbatim and wired as cross-chain gate L0-G5
- `delete-and-rebuild-rule` v1.0.0: boundary verified; outputs that do not meet the quality bar are regenerated, never patched
- `feedback-to-system-loop` v1.0.1: boundary verified; repeated stale-reuse patterns go to the loop
- `decision-research-readiness-gate` v1.0.1: boundary verified; evidence HOLD and reuse HOLD both stop the consuming stage
- Upstream change cascade: named by `reuse-freshness-gate` v1.0.0; no skill folder on main; whole-impact map remains outside L0-G5
