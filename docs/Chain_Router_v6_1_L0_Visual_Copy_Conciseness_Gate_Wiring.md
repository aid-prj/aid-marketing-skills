# Chain Router v6.1 L0 Visual Copy Conciseness Gate Wiring (Additive Addendum to Router v6)

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_1_L0_Visual_Copy_Conciseness_Gate_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace
**Type:** Additive addendum. Router v6 is not edited by this document. The existing Layer 0 wiring addenda (docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md, docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md, and docs/Chain_Router_v6_1_Layer0_Feedback_PlainLanguage_ObjectiveFirst_Wiring.md) are not edited by this document. Parallel router PRs can land without merge conflict because every rule here is written as a cross-chain stage gate or an additive contract referencing v6 stages by number.
**Scope:** 100% brand-agnostic, domain-agnostic, model-agnostic, and tool-agnostic. Any organization's voice, visual identity, or governance overlay enters only through generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`, and the skill's own `Brand Palette / Visual Style` slot).

## 0. Purpose and Trigger Context

Router v6 (`docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`) routes an incoming marketing problem to one pre-built chain across C1 to C21 and runs that chain stage by stage. PR #49 merged `visual-copy-conciseness` onto main as a Layer 0 universal meta-process, and wired it as a mandatory pre-render copy step inside `slide-quality-review-simulator-ja` v1.0.3. The skill on main is now v1.0.2: v1.0.1 added Principle 6, Aspect Ratio Follows Objective, and v1.0.2 added Principles 7 to 9, Comprehension Floor, Heading-to-Body Contrast and Generous Whitespace, and Plain Words by Default. This addendum wires the skill as it stands on main at v1.0.2.

The skill maximizes comprehension-per-second inside any visual (slide, diagram, chart, carousel card, framework sheet, comparison card, or summary card) on desktop and at 390px phone width, by removing prose bloat from the visual's copy before rendering. Its trigger is: before rendering any visual whose copy has been drafted, and whenever a rendered visual is cramped, needs zooming on a phone, or repeats itself across zones.

The existing Layer 0 wiring addendum wires `first-glance-taste-and-craft-critique` as `L0-G3`, which inspects a rendered visual cold **before presenting** it. It does not check the copy that goes inside a visual **before** that visual is rendered. Without a pre-render check, wordy copy is rendered first and only then found cramped, repetitive, or unreadable on a phone, which wastes a render cycle and invites cosmetic patching of the finished visual. Typical visual deliverables already written into Router v6 include:

- the optional post-approval executive slide deck in C1, and the conditional approval and results decks in C9 Stage 11 and C11 Stage 9 (Section 4A.2)
- campaign images, carousels, covers, and thumbnails in C5 Stage 6, and social image and carousel packets in C6 Stage 9 (Section 4A.1)
- diagrams and framework sheets inside owned articles and explainers in C6 Stage 6
- executive decks from C13, C14, and C15 exit packs, and training slides and SNS PR packets in C15 Stage 4
- the executive deck in C16 Stages 3 to 6, including diagrams and charts checked at C16 Stage 6
- proof cards and comparison charts in C20 Stages 1 and 2
- diagrams, charts, and business manga pages checked in C21 Stages 2a and 2b

This addendum wires `visual-copy-conciseness` as the next Layer 0 cross-chain gate, sequences it before `L0-G3`, maps it per chain C1 to C21, states boundaries against neighboring skills that exist on main, defines the stage-to-stage handoff contract, and records the Japanese corporate-marketer needs it solves.

### 0.1 Sources Inspected (on `main`)

| Source | Path / Ref | Version |
|---|---|---|
| Router v6 | `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md` | v6.0.1 |
| Layer 0 meta-process gate wiring | `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md` | additive addendum; gates `L0-G1` through `L0-G4` |
| L0 reuse freshness gate wiring | `docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md` | additive addendum; gate `L0-G5` (PR #69) |
| Layer 0 feedback, plain-language, and objective-first wiring | `docs/Chain_Router_v6_1_Layer0_Feedback_PlainLanguage_ObjectiveFirst_Wiring.md` | additive addendum; gates `L0-G6` through `L0-G8` (PR #72) |
| Content entry pair wiring | `docs/Chain_Router_Content_Entry_Pair_Wiring.md` | additive addendum |
| Visual Copy Conciseness | `skills/visual-copy-conciseness/SKILL.md` | v1.0.2 (2026-12-29); introduced by PR #49 |
| Slide Quality Review Simulator (Japanese) | `skills/slide-quality-review-simulator-ja/SKILL.md` | v1.0.3; mandatory pre-render copy step naming `visual-copy-conciseness` v1.0.2 |
| First-Glance Taste and Craft Critique | `skills/first-glance-taste-and-craft-critique/SKILL.md` | v1.0.0 |
| Delete and Rebuild Rule | `skills/delete-and-rebuild-rule/SKILL.md` | v1.0.0 (2026-12-29) |
| Feedback-to-System Loop | `skills/feedback-to-system-loop/SKILL.md` | v1.0.1 (2026-12-29) |
| Decision Research Readiness Gate | `skills/decision-research-readiness-gate/SKILL.md` | v1.0.1 (frontmatter); F1 header still records v1.0.0 |
| Diagram Clarity and Taste Gate (Japanese) | `skills/diagram-clarity-and-taste-gate-ja/SKILL.md` | v1.0.0 |
| Slide Visual QA Loop (Japanese) | `skills/slide-visual-qa-loop-ja/SKILL.md` | v1.0.3 |
| Front-door triage | `skills/front-door-triage/SKILL.md` | not edited by this addendum |

Open pull requests inspected on 2026-12-29 for gate-ID collision and duplication: #35, #40, #50, #58, #75, and #76. Open PR #75 assigns `L0-G9` and `L0-G10`. No open pull request assigns `L0-G11` or any later `L0-G` identifier, and none of them wires `visual-copy-conciseness` into the router. #50 (pending) adds a pre-render visual copy conciseness step inside `note-long-form-article-ja`; it changes a producing skill, not the router, so this addendum does not duplicate it and treats it as pending. #58 (pending) routes `slide-visual-qa-loop-ja` QA failures to `delete-and-rebuild-rule`; it is consistent with the failure routing in Section 3 and is not duplicated here.

### 0.2 Gate ID choice

| Candidate | Status | Decision |
|---|---|---|
| `L0-G1` | Taken: `pre-flight-skill-discovery` | Do not reuse |
| `L0-G2a` / `L0-G2b` | Taken: `delegation-contract-enforcer` | Do not reuse |
| `L0-G3` | Taken: `first-glance-taste-and-craft-critique` | Do not reuse |
| `L0-G4` | Taken: `root-cause-before-action` | Do not reuse |
| `L0-G5` | Taken: `reuse-freshness-gate` (PR #69) | Do not reuse |
| `L0-G6` | Taken on main: `feedback-to-system-loop` (PR #72, merged 2026-12-29 07:36 JST) | Do not reuse |
| `L0-G7` | Taken on main: `plain-language-as-intelligence-test` (PR #72) | Do not reuse |
| `L0-G8` | Taken on main: `objective-first-rule-refactoring` (PR #72) | Do not reuse |
| `L0-G9` | Claimed by open PR #75: `deliverable-objective-and-cta-definition` | Do not reuse |
| `L0-G10` | Claimed by open PR #75: `cta-achievement-reader-test` | Do not reuse |
| **`L0-G11`** | Unused on main and in open PR branches | **Assigned to `visual-copy-conciseness` v1.0.2** |

The task brief named this gate `L0-G6`. That identifier was free when the brief was written, but PR #72 merged `L0-G6` through `L0-G8` onto main at 07:36 JST, before this branch was cut. Open PR #75 later claimed `L0-G9` and `L0-G10` for the CTA objective pair. To keep every `L0-G` identifier unique on main and in open pull requests, this addendum assigns the next free identifier, `L0-G11`.

### 0.3 Composition with existing gates

`L0-G11` composes with the gates already named on main, without restating their rules:

- `L0-G1` still locks the Execution Manifest before a stage builds. When that manifest includes a visual, `L0-G11` runs later, on the drafted copy of that visual, before rendering.
- `L0-G2a` / `L0-G2b` still govern delegated dispatch and return. When a stage delegates the drafting or rendering of a visual, the dispatch brief names `L0-G11` as a required pre-render step, and the return check confirms that the Visual Copy Conciseness Record came back with the visual.
- `L0-G5` still checks any past item at the point of reuse. When a past slide, diagram, chart, or carousel is reused and then re-rendered, `L0-G5` runs first on the reused item, and `L0-G11` then runs on its copy before the re-render.
- **`L0-G11` runs before rendering; `L0-G3` runs after rendering.** `L0-G11` prepares the copy that goes inside the visual. After rendering, the skill completes its Markdown twin binding and its 390px and desktop readability proof on the real render. Only then does `L0-G3` inspect the rendered visual cold, before it is presented. A passing `L0-G11` record does not replace `L0-G3`, and `L0-G3` does not replace `L0-G11`.
- `L0-G4` still diagnoses a flagged flaw. When `L0-G11` or a later visual check fails, `L0-G4` can locate the cause before `delete-and-rebuild-rule` fixes the upstream process.
- `L0-G6` (`feedback-to-system-loop`) still turns feedback into a lasting system improvement. If wordy visual copy keeps reaching rendering across runs, that pattern goes to `L0-G6`.
- `L0-G7` (`plain-language-as-intelligence-test`) checks plain-language judgment on text deliverables before QA. `L0-G11` applies the skill's Principle 9, Plain Words by Default, only to the copy inside a visual. Neither replaces the other.
- `decision-research-readiness-gate` is the Stage 0 evidence gate inside `visual-copy-conciseness`. A missing required input returns `HOLD: Research Required` and stops rendering of that visual.
- Crisis first still holds. A live incident routes to C10 at R1. `L0-G11` never delays C10 start. Inside C10, any visual prepared for a public surface still runs `L0-G11` before it is rendered.

---

## 1. Cross-Chain Gate Placement

Every chain in Router v6 (C1 through C21) inherits `L0-G11`. No chain needs to copy or restate the skill's rules; the chain invokes the gate at its trigger point whenever it renders or re-renders a visual.

| Gate ID | Skill Slug and Version | Exact Trigger Point Across C1 to C21 | Core Output Record | Blocking Rule |
|---|---|---|---|---|
| **L0-G11** | `visual-copy-conciseness` v1.0.2 | **Before rendering or re-rendering any slide, diagram, chart, carousel card, framework sheet, comparison card, summary card, or other visual whose copy has been drafted**, and whenever a rendered visual is cramped, needs zooming on a phone, or repeats itself across zones. Sequenced before `L0-G3`, which inspects the rendered visual before presentation. | `Visual Copy Conciseness Record` | The visual is rendered only with the final zone copy handed off by a record whose Evidence gate is `GO` and whose pre-render QC rows pass. After rendering, the twin binding and readability proof must pass before the visual goes to `L0-G3`. |

### 1.1 What counts as a visual for L0-G11

The skill's scope is the text placed inside any visual that a reader takes in at a glance: slides, diagrams, charts, carousel cards, framework sheets, comparison cards, and summary cards. The gate applies to each such visual separately, including each card of a carousel and each slide of a deck.

The gate does not decide whether a visual should exist at all; that belongs to the upstream visual decision for the deliverable. It does not edit the prose body of an article or document outside a visual, does not choose colors, fonts, or layout systems, and does not render images.

The 390px and desktop proof is for visuals read on a screen. Where the reader meets the visual somewhere else, run the same proof at that surface's real size and viewing distance, and record the screen rows as not applicable with the reason.

### 1.2 Result handling (all chains)

| Result | What the producing stage does | Route |
|---|---|---|
| Pre-render QC rows PASS, Evidence gate `GO` | Render the visual using the final zone copy in the record's Handoff "To rendering". | Render, then complete the Markdown twin binding and the 390px and desktop readability proof on the real render. |
| Proof PASS after rendering | Attach the completed record to the rendered visual. | `L0-G3` cold inspection before presentation, alongside the chain's domain visual gates. |
| Any QC row FAIL (before or after rendering) | Do not present the visual. Do not patch the drafted copy or the rendered visual in place. | Hand the failed visual or drafted visual copy to `delete-and-rebuild-rule` v1.0.2: fix the upstream producing skill, template, or framework first, archive the failed output, and regenerate the visual copy from scratch. Then re-run `L0-G11` before re-rendering, and `L0-G3` after re-rendering. |
| `HOLD: Research Required` | Do not edit the copy and do not render. Name each missing required input and the record that must supply it. Never invent the objective, the reader, required text, or proof results. | Propagate the existing HOLD rule: the holding stage does not run onward, downstream stages wait, the owner is told, and the chain does not invent the missing record to continue. Resume at the same `L0-G11` check when the missing inputs arrive. |

### 1.3 Chain-by-chain application matrix (C1 to C21)

The table maps the visual deliverables already written into Router v6 and its main-branch addenda. The standing trigger in Section 1 still applies to any other visual a chain renders or re-renders. "Conditional" means the gate fires only when that chain actually produces the named visual.

| Chain | Chain Name (Router v6) | Visual deliverables | Where L0-G11 fires (pre-render) | Where L0-G3 follows (post-render) |
|---|---|---|---|---|
| **C1** | Root-Problem to Strategy and Decision (Default) | Optional post-approval executive slide deck (Section 4A.2); conditional | On the slide-by-slide blueprint copy from `corporate-slide-deck-architecture-and-design`, before the deck is rendered | Before presenting the executive strategy deck to the Owner |
| **C2** | Brand Positioning, Architecture and Differentiation Rebuild | Conditional positioning deck, brand architecture visual, or Brand Holotype Model sheet shown as a framework sheet | On the drafted copy of that visual, before rendering | Before presenting the positioning deck or brand architecture visual |
| **C3** | Funnel, Growth and Conversion Bottleneck Fix | Conditional funnel chart or section blueprint wireframe from Stage 7 fix design | On the drafted chart or wireframe copy, before rendering | Before presenting the funnel diagnosis report or wireframes |
| **C4** | New Product, Category and Market Entry Launch | Conditional launch strategy deck or launch visual assets | On the drafted copy of each launch visual, before rendering | Before presenting the launch strategy deck or customer-facing launch assets |
| **C5** | Campaign, Creative and Media Execution | **Core:** ad visuals, banners, single images, carousels, covers, and thumbnails from Stage 6 production and the social execution output suite (Section 4A.1, Track B) | On the drafted real-text layer of each image or carousel card, before rendering | Before presenting campaign deck, ad visuals, carousels, or landing creatives |
| **C6** | Owned Content, SEO/GEO and Organic Distribution Engine | **Core:** diagrams, charts, and framework sheets inside articles and explainers (Stage 6); social image and carousel packets (Stage 9, Section 4A.1) | On the drafted copy of each included in-article visual, before rendering; on each social image or carousel card, before rendering | Before presenting long-form articles, diagrams, slides, or social packets (prior to `publishing-qa`) |
| **C7** | Retention, Churn and Customer Expansion | Conditional retention playbook visual, cohort chart, or executive review deck | On the drafted copy of that visual, before rendering | Before presenting the retention playbook or executive review deck |
| **C8** | Pricing, Commercial Offer and Revenue Economics | Conditional tier comparison table or chart, or pricing deck | On the drafted copy of the comparison table, chart, or deck, before rendering | Before presenting the tier comparison table or pricing deck |
| **C9** | Agency, Vendor, Budget and Proposal Audit | Conditional approval deck (Stage 11, Section 4A.2) | On the slide blueprint copy, before the approval deck is rendered | Before presenting the vendor audit deck or budget memo |
| **C10** | Incident, Crisis and Competitive Threat Response | Conditional executive briefing visual or statement graphic; C10 start is never delayed | On the drafted copy of that visual, before rendering, after the fact base is locked | Before presenting the executive briefing to the Owner |
| **C11** | Measurement, Reporting and Iteration | **Core when presented as slides or charts:** results charts (Stage 7) and the conditional results deck (Stage 9, Section 4A.2) | On the drafted chart titles, labels, and slide copy, before rendering | Before presenting the monthly or quarterly report deck or charts |
| **C12** | Marketing AI Adoption, Governance and Output Quality | Stage 5 rendered samples when a sample is a slide or visual (see Section 4) | On the drafted copy of each slide or visual sample, before it is rendered | Stage 5, before `publishing-qa` on every rendered sample |
| **C13** | Internal Brand, Purpose Alignment and Organizational Penetration | Conditional executive or purpose deck (Section 4A.2); workshop visuals | On the drafted slide or visual copy, before rendering | Before presenting the purpose deck or internal materials |
| **C14** | Marketing Organization, Brand Management System and Leader Advisory | Conditional executive deck (Section 4A.2); operating-model or role visuals | On the drafted slide or visual copy, before rendering | Before presenting the org operating model or brand governance deck |
| **C15** | Marketing Capability Building and Training Program Design | Conditional training slides, curriculum map, and SNS PR packets from Stage 4b (Section 4A.1) | On the drafted slide, curriculum map, or packet image copy, before rendering | Before presenting training slides, curriculum map, or participant materials |
| **C16** | Executive Memo and Deck Bulletproofing | **Core:** executive deck (Stages 3 to 6), including diagrams and charts (Stage 6) | On the Stage 3 slide-by-slide blueprint copy, before the export-and-render bridge; `slide-quality-review-simulator-ja` v1.0.3 checks at Stage 4 that the record is attached before marking an outline ready for rendering | Stage 5 rendered visual QA and `L0-G3` before Stage 7 owner approval |
| **C17** | B2B Landing Page Diagnosis and Trust Redesign | Conditional proof receipt card or visual mockup from Stage 1 wireframe and copy redesign | On the drafted copy inside the proof card or mockup visual, before rendering; page prose outside a visual is out of scope | Before presenting the rendered LP wireframe or visual mockup |
| **C18** | Owned Media and B2B Newsletter Launch | Conditional hub architecture diagram, newsletter header, or editorial deck | On the drafted copy of that visual, before rendering | Before presenting the rendered newsletter layout or editorial deck |
| **C19** | Anti-Slop Pre-Flight Publishing | Conditional proof receipt card or visual from Stage 5 owned-hub repurposing, or a visual attached to the draft | On the drafted copy of that visual, before it is rendered or re-rendered | Before `publishing-qa` at Stage 6 |
| **C20** | Proof and Case-Study Packaging | **Core:** side-by-side proof card (Stage 1) and any comparison chart or diagram in it (Stage 2) | On the drafted proof card and comparison chart copy, before rendering | Before presenting the rendered case-study card, slide, or page |
| **C21** | Visual Explainer and Business Manga QA | **Core:** diagrams and charts (Stage 2a) and business manga pages (Stage 2b) | When only source text exists, on the drafted diagram labels, chart text, or manga lettering in the upstream creation bridge, before rendering; when rendered pages arrive at Stage 0 and are cramped, need zooming, or repeat across zones, before any re-render | Stage 2a and Stage 2b inspection and `L0-G3` on every rendered panel or diagram at desktop and phone widths |

Cross-cutting suites inherit the same trigger:

- **Section 4A.1 social execution output suite:** before rendering the real-text layer of any banner, single image, carousel card, cover, or thumbnail, run `L0-G11`. The rendered asset then goes to `generated-asset-acceptance-check` and `L0-G3`.
- **Section 4A.2 universal executive slide deck pair:** before rendering any slide from the `corporate-slide-deck-architecture-and-design` blueprint, run `L0-G11`. The rendered deck then goes to `readable-slide-design-check` and `L0-G3`.

---

## 2. Boundaries with neighboring skills on main

Only skills that exist as `SKILL.md` files on main are referenced by slug below.

| Neighbor | Slug and version | Trigger | What it decides | Boundary with L0-G11 |
|---|---|---|---|---|
| First-Glance Taste and Craft Critique | `first-glance-taste-and-craft-critique` v1.0.1 (`L0-G3`) | Before presenting any rendered visual, and after every rebuild | Whether the rendered artifact is publication-grade, whether every word earns its space, and whether a senior practitioner would be proud of it | `L0-G11` works on drafted copy before rendering. `L0-G3` inspects the rendered result after rendering. `L0-G11` never replaces the post-render visual quality review. |
| Slide Quality Review Simulator (Japanese) | `slide-quality-review-simulator-ja` v1.0.3 | Before finalizing or distributing any slide deck, and when reviewing a pre-render outline | Executive slide review, and whether the pre-render copy step ran | Already names `visual-copy-conciseness` v1.0.2 as its mandatory pre-render copy step. `L0-G11` extends the same step to every chain that renders a visual, not only slide review. |
| Diagram Clarity and Taste Gate (Japanese) | `diagram-clarity-and-taste-gate-ja` v1.0.0 | Post-render check of diagrams and charts | Takeaway clarity, complexity budget, connectors, label legibility, taste, chart honesty, and the paired Markdown twin | Runs after rendering. `L0-G11` prepares the diagram copy before rendering. Design taste for diagrams and charts stays with this gate. |
| Slide Visual QA Loop (Japanese) | `slide-visual-qa-loop-ja` v1.0.3 | Post-render inspection of rendered slide images | Page-strength rhythm, font safety, and rendered-image defects | Runs after rendering. A failure there follows `delete-and-rebuild-rule`, and the regenerated copy runs `L0-G11` again before re-rendering. |
| Delete and Rebuild Rule | `delete-and-rebuild-rule` v1.0.2 | A deliverable fails a quality gate or receives substantive feedback | Fixes the upstream process, archives the failed output, and regenerates the deliverable from scratch. Failed outputs are regenerated, never patched. | `L0-G11` decides whether the visual copy is ready to render. When its QC gate fails, the failed visual or drafted visual copy goes to `delete-and-rebuild-rule`. |
| Root Cause Before Action | `root-cause-before-action` v1.0.0 (`L0-G4`) | On any flagged flaw or failed stage gate | Where the failure sits and which remedy matches | A repeated `L0-G11` failure can be diagnosed by `L0-G4` before the upstream fix. |
| Feedback-to-System Loop | `feedback-to-system-loop` v1.0.1 (`L0-G6`) | A person gives feedback or a check finds a flaw | Turns the feedback into a lasting improvement to the production system | If wordy visual copy keeps reaching rendering, send that pattern to `L0-G6`. |
| Plain Language as Intelligence Test | `plain-language-as-intelligence-test` v1.0.1 (`L0-G7`) | Before presenting or handing on a text deliverable | Whether the thinking behind the text is finished and can be said plainly | `L0-G11` applies Plain Words by Default only inside a visual. Prose outside a visual stays with `L0-G7` and the chain's editing stages. |
| Reuse Freshness Gate | `reuse-freshness-gate` v1.0.1 (`L0-G5`) | Before applying anything made or decided in the past | Whether a past item may still be used | A reused visual is checked by `L0-G5` first; if it is re-rendered, `L0-G11` then checks its copy. |
| Decision Research Readiness Gate | `decision-research-readiness-gate` v1.0.2 | Before a decision or copy decision runs on its inputs | Whether required inputs are supplied, specific, and confirmed | `visual-copy-conciseness` runs it at Stage 0 on its Required Evidence Inputs. |

`L0-G11` does not publish, approve release, or choose among design options.

---

## 3. Explicit Stage-to-Stage Handoff Contract

The contract follows the Router v6 Section 7.1 `HandoffContract` schema and uses the exact input, output, and handoff field names defined in `skills/visual-copy-conciseness/SKILL.md` v1.0.2, including its Mandatory Structured Output Contract and Handoff lines.

### 3.1 Gate L0-G11: `visual-copy-conciseness` v1.0.2

~~~
HandoffContract
  chain_id: C1..C21 (cross-chain), plus Section 4A.1 and Section 4A.2 when those suites render a visual
  from_stage: Any stage N that has drafted the copy of a visual and is about to render or re-render it (slide, diagram, chart, carousel card, framework sheet, comparison card, summary card, or manga lettering), or any stage holding a rendered visual that is cramped, needs zooming on a phone, or repeats itself across zones
  to_stage: Rendering of the visual with the final zone copy; after rendering, the Markdown twin record, then Gate L0-G3 (first-glance-taste-and-craft-critique) and the chain's domain visual gates before presentation
  output_artifact: Visual Copy Conciseness Record
  output_fields:
    - Visual Under Review (name, type, version, date)
    - Asset type and aspect ratio (Principle 6): asset type | ratio | matches objective: yes/no
    - Deliverable Objective / Target CTA
    - Target Reader and surfaces
    - Language Pack (language, pack source, confirmed yes/no)
    - Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required
    - 1. Before/After Copy Table (per zone): Zone | Before | After | Principle applied (P1 to P9 / HI) | Reason (meaning kept or lost) | Required Text? (yes/no) | Chars before | Chars after | Zone Character Target (if supplied)
    - 2. Markdown Twin: Twin location | Image SHA-256 | Twin-recorded SHA-256 | Match: yes/no | Full verbatim grounding
    - 3. Readability Proof: Surface (390px phone, Desktop) | Render checked | Readable without zoom? | Action if not
    - 4. QC Gate: # | Check | Result (PASS / FAIL / HOLD) | Note
    - Handoff: To rendering (final zone copy) | To Markdown twin record (twin and SHA-256) | To visual quality review (record and proof)
  input_required:
    - Visual Under Review (required): the drafted copy of the visual, split by zone (for example headline, subhead, body boxes, labels, axis text, footer, source line), with the visual type and its intended display surfaces
    - Deliverable Objective / Target CTA (required): the outcome the parent deliverable must produce and the action the reader should take next, plus the point this visual is meant to prove
    - Target Reader (required): who reads the visual, in what situation, and on which surfaces (desktop, projected, 390px phone, or other)
    - Language Pack (required): the language of the visual copy and that language's list of prose-padding patterns
    - Zone Character Targets (optional): reference targets per zone supplied by the template, brand, or platform; not quotas
    - Required Text (required, may be "none"): legally or contractually required text, platform-required labels, safety notices, source attributions, and verbatim quotations that must stay exact
    - Brand Palette / Visual Style (optional): supplied only as input for the rendered proof
    - Markdown Twin Convention (optional): where the paired Markdown twin is stored and how it is bound to the image
    - Brand Voice & House Style (optional generic slot)
    - Project Overlay Rules (optional)
  acceptance_check (pass condition):
    - Evidence gate: decision-research-readiness-gate = GO
    - Before rendering: every zone appears in the Before/After Copy Table with the principle applied and the reason; QC rows 2 (no duplicate string across zones), 4 (no banned hedge or padding), 5 (load-bearing test recorded), 6 (diagram grammar), 8a (asset type declared and aspect ratio matches objective), 8b (comprehension floor), 8d (plain words), 9 (hard invariants HI1, HI2, HI4), 10 (no quotas), and 11 (boundary and hygiene) are PASS
    - After rendering: QC rows 7 (twin exists and recorded SHA-256 matches the final image, HI3), 8 (readable at 390px without zoom), and 8c (heading-to-body contrast) are PASS
    - Required Text is unchanged and stays where it must appear; no fact, number, condition, or claim changed
    - The rendered visual then passes L0-G3 before presentation
  hold_behavior:
    - Return HOLD: Research Required if Visual Under Review, Deliverable Objective / Target CTA, Target Reader, Language Pack, or Required Text is missing or unconfirmed
    - If Required Text is unconfirmed, do not cut any text that could be required
    - Name each missing input and what record must supply it
    - Do not edit the copy and do not render the visual while it is on hold
    - Never invent the objective, the reader, required text, or proof results
    - Propagate the existing HOLD rule: the holding stage does not run onward, downstream stages wait, the owner is told, and the chain does not invent the missing record to continue
  reject_route:
    - On any QC row FAIL before rendering: do not render; hand the failed drafted visual copy to delete-and-rebuild-rule v1.0.2 (fix the upstream producing skill, template, or framework first; archive the failed draft; regenerate the copy from scratch; never patch in place); re-run L0-G11 on the regenerated copy
    - On a readability proof or post-render QC row FAIL: do not present the visual; hand the failed rendered visual to delete-and-rebuild-rule v1.0.2 (fix upstream, archive the failed render, regenerate from scratch, never patch); re-run L0-G11 before re-rendering, then L0-G3 after re-rendering
    - If L0-G3 later fails a visual for wordy, repetitive, or cramped copy: route through L0-G4 and delete-and-rebuild-rule, and re-run L0-G11 before the rebuild is rendered
    - If wordy visual copy keeps reaching rendering across runs: send that pattern to feedback-to-system-loop v1.0.1 (L0-G6)
  owner_gate: The chain's Owner for confirmation receives the visual only after L0-G11 and L0-G3 pass, or records an explicit exception under the L0-G3 owner gate. Design choice stays with the owner.
~~~

### 3.2 Downstream handoffs named by the skill

- **To rendering:** receives the final zone copy and renders the visual.
- **To Markdown twin record:** receives the twin with full verbatim grounding and the image SHA-256 after rendering.
- **To visual quality review:** receives the record and proof; in router terms this is `L0-G3` and the chain's domain visual gates.

### 3.3 HOLD propagation (existing rule)

Router v6 and its main-branch addenda already stop a stage on `HOLD: Research Required`: the missing input or source is named, the owner is told, and downstream stages wait. `L0-G11` uses the same stop. A HOLD is not converted into a FAIL, and a FAIL is not converted into HOLD.

---

## 4. Strengthening Chain 12 (Marketing AI Adoption, Governance and Output Quality)

### 4.1 Why Chain 12 needs L0-G11

In Router v6, Chain 12 assesses readiness, drafts guidelines, locks a governance mandate, writes an output quality and voice standard, and checks samples at Stage 5. The existing Layer 0 wiring addendum already places `L0-G3` at Stage 5 before `publishing-qa` on every rendered sample. It does not check the copy inside a slide or visual sample before that sample is rendered.

For a Japanese in-house corporate marketing team, two visual-copy failures show up in AI-assisted samples:

1. **"AIが作ったスライドや図解は文章がびっしりで、役員が読まない。"**
   - *Operational cause:* the drafting step writes document prose into boxes, repeats the headline in body zones, and keeps politeness padding, so the rendered sample is cramped before anyone reviews it.
   - *Chain 12 fix:* run **`L0-G11`** on the drafted copy of every slide or visual sample before it is rendered at Stage 5, then run `L0-G3` on the render.

2. **"スマホで見ると図の文字が小さく、拡大しないと読めない。"**
   - *Operational cause:* copy volume forces small type, and phone readability is checked only after the sample is finished.
   - *Chain 12 fix:* `L0-G11` records the 390px readability proof on the real render; a failure goes to `delete-and-rebuild-rule`, not to a cosmetic patch.

### 4.2 Additive Stage-Level Contracts for Chain 12 (Extending Router v6 Section 7.4)

The contracts below extend Router v6 Section 7.4 additively without modifying any existing C12 contract row. They are numbered after the highest `C12-L0` row on main (`C12-L0-10`).

| # | From | To | Gate Wired | Output Artifact and Fields | Acceptance Check | Reject Route |
|---|---|---|---|---|---|---|
| **C12-L0-11** | Stage 5 drafted copy of a slide or visual sample | Rendering of that sample | **L0-G11** (`visual-copy-conciseness` v1.0.2) | `Visual Copy Conciseness Record` (Before/After Copy Table per zone, QC Gate, Handoff to rendering) | Evidence gate `GO`; pre-render QC rows PASS; Required Text unchanged | QC FAIL: `delete-and-rebuild-rule` v1.0.2, then re-run `L0-G11`. HOLD: stop rendering and name the missing inputs |
| **C12-L0-12** | Rendered slide or visual sample with completed twin and readability proof | Stage 5 `L0-G3` and `publishing-qa` | **L0-G11** proof rows, then **L0-G3** | `Visual Copy Conciseness Record` (Markdown Twin, Readability Proof) attached to the sample | Twin SHA-256 matches the image; readable at 390px without zoom; heading-to-body contrast PASS | Proof FAIL: `delete-and-rebuild-rule` v1.0.2; regenerate, re-render, and re-check. Repeated pattern: `feedback-to-system-loop` v1.0.1 |

---

## 5. User Needs Solved (Plain Business Language)

The table below translates `L0-G11` into everyday problems a Japanese in-house corporate marketing manager actually asks.

| Everyday Problem a Corporate Marketer Faces | Gate That Solves It | Plain-Language Fix | Chains Most Impacted |
|---|---|---|---|
| 「役員向けスライドが文字だらけで、誰も読まない」 | **L0-G11** (`visual-copy-conciseness`) | Before the slides are made, the words inside each slide are trimmed to what the decision needs, so executives can grasp the point at a glance. | C1, C9, C11, C13, C14, C16 |
| 「カルーセルの各カードが説明文のように長く、途中で離脱される」 | **L0-G11** (`visual-copy-conciseness`) | Each card says one thing in short, plain words, and the same headline is not repeated in every box, so readers keep swiping. | C5, C6, C15, C19 |
| 「スマホで図解を見ると小さくて、拡大しないと読めない」 | **L0-G11** (`visual-copy-conciseness`) | Shorter copy leaves room for readable type, and the finished visual is checked on a phone-width view without zooming. | C6, C11, C20, C21 |
| 「短くしたら意味が抜けて、かえって分かりにくくなった」 | **L0-G11** (`visual-copy-conciseness`) | Cutting stops where the cause, the stakes, or required notices would be lost, and the full detail is kept in the paired text record. | C6, C16, C20, C21 |
| 「描画してから文字を直す手戻りが多い」 | **L0-G11** (`visual-copy-conciseness`) | The copy is checked before rendering, so fewer visuals need to be remade after review. When a visual still fails, the upstream process is fixed and the visual is remade from scratch. | C5, C6, C12, C16, C21 |

---

## 6. Verification and Merge-Safety Notes

- **Zero conflict with Router v6 and the existing L0 wiring addenda:** this file is strictly additive (`docs/Chain_Router_v6_1_L0_Visual_Copy_Conciseness_Gate_Wiring.md`). It does not modify `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`, `docs/Chain_Router_v6_1_Layer0_Meta_Process_Gate_Wiring.md`, `docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md`, `docs/Chain_Router_v6_1_Layer0_Feedback_PlainLanguage_ObjectiveFirst_Wiring.md`, `skills/front-door-triage/SKILL.md`, or any existing skill file. PR #69 added its addendum as a single new file without a pointer in the Layer 0 wiring doc or router index, so this addendum follows the same pattern.
- **Open router and skill PRs:** #40 edits Router v6. #75 wires the CTA objective pair as `L0-G9` and `L0-G10` (pending). #76 edits Router v6 for a C5 brand-sheet entry gate. #50 adds a pre-render conciseness step to `note-long-form-article-ja` (pending). #58 routes slide visual QA failures to `delete-and-rebuild-rule` (pending). This addendum adds a different file and names v6 stages by their current main-branch numbers.
- **Public repository boundary hygiene:** contains zero brand-specific overlays, zero internal repository references, zero vendor, model, or tool names, and uses only generic input slots (`Brand Voice & House Style`, `Project Overlay Rules`, `Brand Palette / Visual Style`).
- **Mechanical checks:** `aid_doc_check.py` and `aid_release_gate.py` are not present in this repository (no `scripts/` or `tools/` directory on main). They were run from the shared workspace copy on this file; results are recorded in the pull request.

## Skills Executed

- `visual-copy-conciseness` v1.0.2: inspected verbatim and wired as cross-chain gate L0-G11
- `slide-quality-review-simulator-ja` v1.0.3: existing pre-render copy step verified
- `first-glance-taste-and-craft-critique` v1.0.0: sequence verified; L0-G3 stays post-render, after L0-G11
- `delete-and-rebuild-rule` v1.0.0: failure route verified; outputs that do not pass are regenerated, never patched
- `feedback-to-system-loop` v1.0.1: boundary verified; repeated wordy-visual patterns go to the loop
- `decision-research-readiness-gate` v1.0.1: Stage 0 evidence gate verified
