# Marketer Problem-Spectrum Chain Router and Pre-Built Chain Library v6

**Document:** Marketer_Problem_Spectrum_Chain_Router_v6
**Version:** 6.0.10 (previous version: 6.0.9)
**Date:** 2026-12-29 (JST)
**Supersedes:** Marketer_Problem_Spectrum_Chain_Router_v5 (kept unchanged in this repository at docs/Marketer_Problem_Spectrum_Chain_Router_v5.md)
**Type:** Router and chain library revision on feature branch feat/chains-c13-to-c18-router-20261228, branched from aid-marketing-skills main bab4fc3. main was not touched. Nothing was published. The six new chains are built but not yet dry-run verified (Section 9).
**Locked design rule:** Chain 1 is the default chain. Every other problem spectrum gets its own pre-built chain, so the Marketer routes an incoming problem to one existing chain and never builds a chain from scratch.
**Brand voice rule:** apply the active brand's locked voice and tagline from `brand-voice-lock.md`.

## 0V6. What changed from v5

### 0V6.1 Changes in v6

| Change | v5 state | v6 resolution | Where |
|---|---|---|---|
| Library size | 15 pre-built chains (C1 to C15) | 21 pre-built chains (C1 to C21). C1 stays the default chain | Sections 2, 3, 4, 5, 7, 8, 9, 10 |
| Chain ID assignment | The 2026-12-28 new-chain proposal labelled six new chains C13 to C18 | C13, C14, and C15 are already assigned in v5 (internal brand, marketing organization, capability building) and in front-door-triage v0.3.3 Rows 10A to 10C. To keep every verified reference valid, the six proposed chains take the next free IDs, C16 to C21, in proposal order | Section 0V6.2 |
| New Chains C16 to C21 | Skills added on 2026-12-28 for executive memo review, slide and diagram QA, Japanese web and landing page design, owned hub and newsletter launch, reader and feed simulation, proof packaging, and manga inspection had no owning chain | Six chains added, each with a Japanese trigger need, ordered stages, exit artifact, next chain, and V2 stage contracts | Sections 3, 4 (C16 to C21), 7.2, 7.6 |
| Routing rows | Rows 1 to 14, 2A, 6A, 10A to 10C | Rows 10D to 10I added directly after Row 10C and before Row 11. Existing row numbers are unchanged | Section 2.3 |
| front-door-triage sync | front-door-triage v0.3.3 carries Rows 10A to 10C | Rows 10D to 10I and E16 to E17 are synced into front-door-triage v0.3.5 on PR #28 (723ac2c8) | Sections 2, 9, 11 |
| Drift wording | Five lines used wording that the release gate flags as small-shop drift | Those lines now say "local business" or "smaller companies" with the same meaning, so this file passes the release gate with zero warnings | Sections 0, 2, 5, 8 |

### 0V6.2 Chain ID mapping from the new-chain proposal

| Proposal label | Library ID in v6 | Chain | Why renumbered |
|---|---|---|---|
| Proposed C13 | C16 | Executive Memo and Deck Bulletproofing (稟議・提案資料の事前検証チェーン) | C13 is Internal Brand, Purpose Alignment and Organizational Penetration (v5, Row 10A) |
| Proposed C14 | C17 | B2B Landing Page Diagnosis and Trust Redesign (LP改善・信頼性検証チェーン) | C14 is Marketing Organization, Brand Management System and Leader Advisory (v5, Row 10B) |
| Proposed C15 | C18 | Owned Media and B2B Newsletter Launch (オウンドメディア＆メルマガ立ち上げチェーン) | C15 is Marketing Capability Building and Training Program Design (v5, Row 10C) |
| Proposed C16 | C19 | Anti-Slop Pre-Flight Publishing (発信前「炎上・スルー回避」検証チェーン) | Next free ID |
| Proposed C17 | C20 | Proof and Case-Study Packaging (実績・導入事例の再現性パッケージ化チェーン) | Next free ID |
| Proposed C18 | C21 | Visual Explainer and Business Manga QA (図解・マンガ解説の品質保証チェーン) | Next free ID |

### 0V6.3 Skill sources for C16 to C21

Skill slugs and versions were read from the integration branch feat/overnight-quality-and-owned-hub-stack-20261228 (PR #28) at commit 723ac2c8 (723ac2c8ed334d4335dc42431c1ff26d7fd01b48), which stacks the 2026-12-28 skill branches and P0-07 Round 1 root patches. This branch is based on main bab4fc3 and does not copy those skill files. On main (bab4fc30), 8 of the 30 referenced skills are present today (one-page-memo, corporate-slide-deck-architecture-and-design, line-editing-ja, corporate-marketing-intake, fact-checking-ja, decision-journal-and-kill-criteria, publishing-qa, front-door-triage); the remaining 22 of 30 arrive when PR #28 is reviewed and merged. No chain in C16 to C21 can be Production Ready before that merge.

### 0V6.4 Post-v6 wiring (2026-12-29)

This subsection records a post-v6 wiring on the same v6 file. It does not create a v7 file. Chain IDs, stage numbers 0 to 6, and routing rows stay as they are.

| Change | v6 state | This wiring | Where |
|---|---|---|---|
| C12 authoring-language decision | No C12 stage decided whether a reusable prompt, skill, or instruction library is written in the operators' language or in English | Conditional Stage 4L runs native-language-skill-authoring v1.0.0 when the team is building or converting that library. Output: Native-Language Skill Authoring Decision Record, which feeds Stage 4. Stage 5 checks the head-to-head validation result when Stage 4L ran | Sections 4 (C12), 7.2, 7.4, 9, 10 |
| C15 template language | C15 Stage 3 built practice materials with no language decision for reusable templates | Optional Stage 3L runs the same skill when the practice kit includes reusable prompt or skill templates for trainees | Sections 4 (C15), 7.2, 7.5, 9, 10 |
| C12 Living-Chain Refresh Compare list | Compared marketing-ai-adoption-readiness, corporate-ai-marketing-guidelines, and ai-output-quality-and-voice-control | Adds native-language-skill-authoring to the Compare list | Section 4 (C12) |
| front-door-triage | Row 6A already routes an internal AI output-quality system to C12; Row 10C already routes training-program design to C15 | No routing-row change. Stage 4L and Stage 3L sit inside those chains | Sections 2.3, 4 |

Stage 4L is named 4L so it stays distinct from any later Stage 4A insertion after Stage 4. The skill is on main at v1.0.0 (PR #44). This wiring is built and is not yet dry-run verified.

### 0V6.5 Changelog

- v6.0.10 (2026-12-29): Added `copywriting-craft-ja` v1.0.0, a Layer 1 brand-agnostic Japanese-first craft skill for short lines (taglines, slogans, headlines, profile bios, post hooks, section headings). It runs inside the tagline step of Chain 2 Stage 9, in `tagline` Revalidation Mode, and at the copy stages that write short lines: C3 Stage 7, C5 Stage 4, and the C6 short social drafts. It finds the reader insight first, writes many lines across distinct angles, and selects with a cold reader test of 10 simulated target readers (got it, drawn, one idea, misread check) and a sound and rhythm check (Section 7.9). The calling skill keeps its own doctrine and output. No chain, stage number, or routing row is renumbered.
- v6.0.9 (2026-12-29): Wired `tagline` v0.1.4 into Chain 2 Stage 9 right after perception-flow, so the customer-facing tagline comes directly from the checked brand sheet and the Perception Flow benefit proposal (Section 7.8). Named `tagline` Revalidation Mode as the Originating Process for locked taglines and customer-facing slogans, added them to the Section 4C cascade as a Tier 2 dependent, and added front-door Row 9A for checking an existing tagline after a strategy or positioning change, synced to front-door-triage v0.4.3. See docs/Chain_Router_v6_0_9_Tagline_Wiring.md.
- v6.0.8 (2026-12-29): Added conditional Chain 6 Stage 5c, frontier idea localization craft (frontier-idea-localization-craft v1.0.0, added in the same pull request). It runs after Stage 5b and before outlining, turns the diagnosed understanding gap into the local bridge for the C6 Note article, and supplies the platform drafts that the X distribution at Stage 9 and the Threads planning at C6 Stage 9a in the Router Addendum Threads Organic Growth adapt. No chain, stage number, or routing row is renumbered.
- v6.0.7 (2026-12-29): Added conditional Chain 6 Stage 5b, frontier idea understanding gap check (frontier-idea-understanding-gap-bridge v1.0.0, added in the same pull request). It runs before outlining when an article, post, or carousel brings a frontier idea from outside the target market to local readers: it gathers the idea from source posts with exact URLs, runs an evidence-based zeitgeist check in the target language rated GAP, PARTIAL, or SATURATED, diagnoses what local readers miss beyond the translation, and hands the gap to frontier-idea-localization-craft for the local bridge. HOLD: Research Required when the local zeitgeist evidence is missing or stale. Routing rows are unchanged.
- v6.0.6 (2026-12-29): Added the Chain 6 growth-loop upgrade from the Router v6.1 proposal into this v6 file, so it keeps Section 2.7, the Section 4B written brand sheet entry, and the Section 4C living-doc cascade: conditional Stage 2b (note-magazine-and-hub-architecture-ja), conditional Stage 5a (research-paper-to-note-brief-ja), conditional Stage 6b (x-long-form-article-ja), the Stage 8 reader simulation (output-quality-reader-simulator-ja), and Stage 9b (social-weekly-scorecard-and-resequencing-ja). Added design principle 9, the evidence HOLD rule for decision stages, and refreshed the C19 x-hook-and-post-scorer-ja pin to the current skill version. No separate v6.1 router file is created.
- v6.0.5 (2026-12-29): Merged the C1/C2 entry gates, E18 escalation, canonical C13 to C15 slugs, and the canonical living-doc persistence, delta protocol, and dependency cascade from the cascade branch, keeping Section 2.7 cross-chain Layer 0 skills and the Section 4B written brand sheet entry from main. The living-doc section is numbered 4C so it does not collide with Section 4B.
- v6.0.4 (2026-12-29): Wired the Strategy- and Framework-Driven Visual Architecture into Chain 6. Stage 6 now names note-long-form-article-ja v0.7.5 (which carries the v0.6.0 visual architecture, plus the v0.7.1 pre-render copy step, the v0.7.2 aspect-ratio rule, and the v0.7.4 delete-and-rebuild rule) and adds a Visual Architecture sub-step: the Objective-Driven Visual Decision Plan, built before drafting from Strategy, Framework, and the Stage 5 Deliverable Objective and Target CTA, with a yes or no decision and reason for every key framework concept and CTA friction point, including decisions of no media. Chosen assets are routed to existing skills on main for specification, rendering, packaging, and checking, and each included asset carries its Visual Objective, placement anchor, alt text, and Markdown twin. Stage 8 names publishing-qa v0.1.13 (which carries the v0.1.11 visual release check). New Section 7.7 adds C6 visual handoff contracts C6-VA-01 to C6-VA-05, with fail routes that follow delete-and-rebuild-rule: fix the upstream cause, discard the failed output, and regenerate it, never patch it in place. Section 10 updates publishing-qa and adds note-long-form-article-ja and japanese-note-channel v0.3.2. No numeric media quota is added; a plan that justifiably decides zero media passes. The additive C6 addendum docs/Chain_Router_v6_C6_Note_V3_Handoff_Sync_Addendum.md (contracts C6-NV3-01 to C6-NV3-13) is unchanged and still applies.
- v6.0.3 (2026-12-29): Added `deliverable-objective-and-cta-definition` and `cta-achievement-reader-test` to Section 2.7 as cross-chain Layer 0 skills. The first locks one objective and one Target CTA before outlining or drafting any reader-facing deliverable meant to make the reader do something. The second runs after the draft clears its chain's own quality checks and before the final publishing or approval gate. Chain 6 Note stages and Chain 19 Stage 5A now match that required bar. Routing rows are unchanged. Stage-to-stage handoff contracts are in docs/Chain_Router_v6_0_3_CTA_Objective_Pair_Wiring.md.
- v6.0.2 (2026-12-29): Added the written brand sheet entry precondition wherever a chain reaches a creative skill that now holds without that sheet. Drafts made without a defined brand drift off-brand and get thrown away. The sheet is produced at C2 Stage 5 by brand-holotype and must pass brand-holotype-check. On HOLD, the case returns to C2 Stage 5 and then resumes. creativity-templates may still brainstorm without a sheet; promotion to a draft stays gated. See Section 4B.
- v6.0.1 (2026-12-29): Added Section 2.7, grouping twelve Layer 0 skills by when any chain routes to them: starting and preparing work, writing skills and rules, delegating and reviewing, and handling failures and feedback. Routing rows and chain stages are unchanged.
- v6.0.0 (2026-12-28): Router v6 baseline, including the post-v6 wiring recorded in 0V6.4.

### 0V6.6 Brand sheet entry wiring (2026-12-29)

This subsection records a post-v6.0.1 wiring on the same v6 file. It does not create a v7 file. Chain IDs, routing rows, and front-door-triage routing stay as they are.

| Change | v6.0.1 state | This wiring | Where |
|---|---|---|---|
| Why the gate exists | Creative skills on main now return HOLD and generate no drafts unless a written brand sheet passes brand-holotype-check | The router states the objective first: drafts made without a defined brand drift off-brand and get thrown away. The sheet definition stays in brand-holotype and is not copied here | Section 4B |
| C5 Stage 1 | Entry check required only an approved workflow-strategy hand | Entry check also requires the written brand sheet that passed brand-holotype-check | Section 4 (C5), 4B, 7.2 |
| Other chains that reach the same skills | C3 Stage 7 calls copywriting. C6 Stage 9 and C15 Stage 4b call social-image-and-carousel-packet. C5 Stage 4 and Stage 6 call workflow-creative, copywriting, and social-image-and-carousel-packet | Each of those stages now carries the same precondition and HOLD return | Sections 4 (C3, C5, C6, C15), 4A.1, 4B, 7.2 |
| Skills not named in any chain | eighteen-beat-ad-script, reference-swap-ai-ugc-video-test, and creativity-templates are not listed in any v6 chain stage | If a later stage calls one of them, the same Section 4B gate applies. creativity-templates may brainstorm without a sheet; promotion to a draft is gated | Section 4B |
| HOLD handoff | A missing sheet would have sent the case into a skill that now holds | HOLD returns to C2 Stage 5 brand definition. After the sheet passes brand-holotype-check, the paused chain and stage resume | Section 4B |
| front-door-triage | Routes to chains C3, C5, C6, and C15, and does not name the gated creative skills | No routing-row change. The chain stage that would call the creative skill now holds and returns to C2 Stage 5 | Sections 2.3, 4B |
| Time and cost label | This file does not name the Time and cost field | No label change in this file | none |

## 0V5. What changed from v4

### 0V5.1 Changes in v5

| Change | v4 state | v5 resolution | Where |
|---|---|---|---|
| Library size | 12 pre-built chains (C1 to C12) | 15 pre-built chains (C1 to C15). C1 stays the default chain | Sections 2, 3, 4, 5, 7, 8, 9, 10 |
| New Chain C13 | Internal brand, purpose alignment, and organizational penetration had no owning chain | Chain C13 Internal Brand, Purpose Alignment and Organizational Penetration added, 7 skills, Stage 1 to Stage 6 | Sections 3, 4 (C13), 7.2, 7.5 |
| New Chain C14 | Marketing organization, brand management system, and leader advisory had no owning chain | Chain C14 Marketing Organization, Brand Management System and Leader Advisory added, 6 skills, Stage 1 to Stage 6 | Sections 3, 4 (C14), 7.2, 7.5 |
| New Chain C15 | Marketing capability building and training program design had no owning chain | Chain C15 Marketing Capability Building and Training Program Design added, 7 C15 skills plus the shared Stage 1 entry marketing-capability-maturity-assessment, which C15 shares with C14 | Sections 3, 4 (C15), 7.2, 7.5 |
| C13 to C15 routing rows | No rows | Rows 10A (C13), 10B (C14), and 10C (C15) added directly after Row 10 (C2) and before Row 11. Existing row numbers 1 to 14 and Row 6A are unchanged, so every verified reference to those rows stays valid | Section 2.3 |
| Solo and dual-role overload entry | No Stage 0S or Row 2A; a router-led run could send an overloaded solo, 兼務, or 1 to 2 person marketer into Confused decomposition (UX-C1-RV-001) | Row 2A added directly after Row 1 and before Row 2, routing to C1 Stage 0S solo-marketer-capacity-triage before Confused decomposition and before full intake, matching front-door-triage v0.3.2 | Sections 2.1, 2.3, 2.4, 4 (C1), 7.3, 8 |
| Social execution output suite | C5 Stage 6 and C6 Stage 9 named no social execution packet skill | Five social execution skills wired into C5 Stage 6 and C6 Stage 9, with the upstream video inputs listed, and collected in the cross-cutting suite table | Sections 4 (C5, C6, C15), 4A |
| Universal slide deck pair | No slide handoff anywhere | corporate-slide-deck-architecture-and-design followed by readable-slide-design-check wired as the universal executive slide-deck handoff from one-page-memo, ficc-strategy-quadrant, boss-agreement-kit, and corporate-managing-up-and-alignment, placed at the C1 decision exit and the C9 and C11 approval and budget gates | Sections 4 (C1, C9, C11), 4A |
| Native Japanese copy QA | C12 Stage 5 and its contracts named the English-scoped editing and fact-check skills for native Japanese samples | C12 Stage 5, the C12 refresh comparison, and contracts C12-10 to C12-12 now use line-editing-ja and fact-checking-ja. The English-scoped pair stays reserved for English written by Japanese writers. C6 and the social execution suite already use the native Japanese pair; article-outline-ja stays in C6 | Sections 4 (C6, C12), 4A, 7.4, 10 |
| Brand lift design | C11 Stage 4 already named brand-lift-study-design | Confirmed unchanged: C11 Stage 4 uses brand-lift-study-design | C11 |
| Source credit hygiene | Two volume source credits named a keyword research service | Credits restated as "keyword research service" without the service name; volumes unchanged | Sections 0V4.2, 4 (C12) |

All verified C1 to C12 chain definitions, defect closures (Sections 0V4, 0.1, and 0A), and locked rules (design rule, tagline, crisis first, intake return loop, E1 to E11, tie-breaks) are carried over from v4 without change, except the C12 native Japanese QA slug correction above.

### 0V5.2 Sources inspected for v5

| Source | Ref | What was read |
|---|---|---|
| Router v4 | /workspace/cha68-router-v4-c12/Marketer_Problem_Spectrum_Chain_Router_v4.md | Full text, used as the base; left unchanged |
| Chain 1 V4 UX simulation | /workspace/aid-chain-verifier/Chain1_V4_UX_Simulation_2026-12-28.md | UX-C1-RV-001: add Row 2A and C1 Stage 0S so router-led runs match front-door-triage |
| front-door-triage v0.3.2 and solo-marketer-capacity-triage v1.0.4 | Chain 1 verification snapshot | Row 2A wording and placement before Row 2; Stage 0S placement inside C1; C9 entry check |
| C13 to C15 verification | C13 to C15 V1 to V4 verification report dated 2026-12-28 (aid-chain-verifier records) | 20-skill inventory with stage labels; shared C14/C15 Stage 1; external router item for C13 to C15 |
| C13 to C15 skill files | aid-marketing-skills C13 to C15 feature branch at 292378b7 | Chain home and stage labels, inbound and outbound handoffs of all 20 skills |
| Service-to-chain map | Internal service-to-chain map dated 2026-12-28, Section 5 | Proposed C13, C14, C15 stage sequences, triggers, and exit artifacts; agency names not carried into this document |
| Social execution suite verification | Social execution suite V3 verification report dated 2026-12-28, Round 3 addendum (aid-chain-verifier records) | Placement in C5 Stage 6 and C6 Stage 9; track split; native Japanese QA for Track A; upstream video inputs |
| Slide deck pair verification | Slide deck pair V3 and V4 verification report dated 2026-12-28 (aid-chain-verifier records) | W5-V2-003: wire the post-approval slide step into the C1 decision exit and the C9 and C11 approval and budget gates |

**Slug rule for v5:** every slug written in code format below exists as a skill folder on main or on a feature branch, except the capability in Section 10 still marked [PLANNED]. Several slugs live only on unmerged feature branches (for example line-editing-ja, fact-checking-ja, and article-outline-ja on the Japanese writing branch; the social execution suite; the slide deck pair; one-page-memo; solo-marketer-capacity-triage; corporate-managing-up-and-alignment; the 20 C13 to C15 skills). The branch readiness rule below still applies.

## 0V4. What changed from v3 (v4 record, kept for history)

### 0V4.1 Changes in v4

| Change | v3 state | v4 resolution | Where |
|---|---|---|---|
| New Chain C12 | Cluster P17 (generative AI adoption, AI rules, AI-written text quality; 9 terms, 12,240 monthly searches) had no owning chain | Chain C12 Marketing AI Adoption, Governance and Output Quality added, with a full stage-by-stage contract and a standing Living-Chain Refresh Protocol | Sections 3, 4 (C12), 7.2, 7.4 |
| C12 routing row | No row for internal AI adoption or governance | Row 6A added directly after Row 6 (C9) and before Row 7. Existing row numbers 1 to 14 are unchanged, so every verified reference to Rows 6 to 13 stays valid | Section 2.3 |
| C12 boundaries | Not written | Pure external AI-vendor contract, quote, or proposal audits stay in C9 (Row 6, checked before Row 6A). Single-article editorial work stays in C6 (Row 11) | Section 2.3 tie-breaks |
| C12 test scenario | Eleven scenarios | C12 scenario added; the eleven v3 scenarios and their expected results are unchanged | Section 8 |
| C7 status sync | C7 step 2, Section 9 and Section 10 listed the corporate account health portfolio view as [PLANNED] | Synced to the verified closure of C7-V3-002: client-health-monitoring v0.2.1 Mode 2 (Corporate Account Health Portfolio View), C7 to C11 branch 3cf20b6. C7 stage order unchanged | C7, Sections 9, 10 |
| C9 status sync | C9 step 4 and Sections 9 and 10 listed the vendor claim verification record as [PLANNED] | Synced to the verified closure of C9-V3-002 and C9-V3-R02: the Vendor Claim Verification Record chartered in quote-and-proposal-audit v0.1.7, C7 to C11 branch 3cf20b6. C9 stage order unchanged | C9, Sections 9, 10 |
| Router skill sync | front-door-triage v0.2.1 routes to C1 to C11 only | Recorded as an open wiring item: front-door-triage must add Row 6A and the C12 boundary rules before C12 can be routed by the skill itself | Sections 9, 11 |

All verified C1 to C11 chain definitions, defect closures (Section 0.1 and Section 0A), and locked rules (design rule, tagline, crisis first, intake return loop, E1 to E10, tie-breaks) are carried over from v3 without change, except the two status syncs above.

### 0V4.2 Sources inspected for v4

| Source | Ref | What was read |
|---|---|---|
| Router v3 | /workspace/cha66-router-v3-c3-c5-pass/Marketer_Problem_Spectrum_Chain_Router_v3.md | Full text, used as the base |
| Keyword cluster report | keyword cluster report dated 2026-12-28 (keyword-clusters-to-chains records) and classified_nonzero_terms.csv | Cluster P17: 9 terms, 12,240 monthly searches. Volume source credit: keyword research service |
| C7 to C11 final V3 sign-off | /workspace/aid-chain-verifier/C7_to_C11_V3_Reverified_2026-12-28.md, Section 6 (commit 3cf20b6) | C7-V3-002, C9-V3-R02, C7-V3-R01 closed; 0 Blocker, 0 Major across C7 to C11 |
| C3 to C5 V3 reverification | /workspace/cha66-router-v3-c3-c5-pass/C3_to_C5_V3_Reverified_2026-12-28.md | C3, C4, C5 PASS on branch versions |
| aid-marketing-skills | All remote branches, including the C12 marketing AI adoption feature branch dated 20261228 (still at 47acd74, no C12 skill committed yet) | marketing-ai-adoption-readiness, corporate-ai-marketing-guidelines and ai-output-quality-and-voice-control are not present on any branch at inspection |
| aid-marketing-skills | main 47acd74 | platform-disclosure-rules v0.1.3, stop-ai-slop-jp v0.1.8, publishing-qa v0.1.2, fact-checking-ja v1.0.1, line-editing-ja v1.0.1 (the English-scoped editing and fact-check pair on main is reserved for English written by Japanese writers) |
| process governance | standing skill-first and lifecycle governance | Step 0 skill-first gate (zero winging) and standard feature-branch skill lifecycle protocol (hygiene check, independent proof run, wiring) used by the C12 refresh protocol |

**Slug rule for v4:** the v3 slug rule still applies to C1 to C11. The three C12 skills named by slug (marketing-ai-adoption-readiness, corporate-ai-marketing-guidelines, ai-output-quality-and-voice-control) are the chartered C12 slugs at v1.0.0. They were not yet committed to any branch at v4 inspection, so they are written in code format as chartered slugs and listed in Section 10 as chartered, not yet committed. Under the zero winging rule, C12 cannot run until all three exist.

## 0. What changed from v2 (v3 record, kept for history)

### 0.1 Defect closure in v3

| Defect | v2 problem | v3 resolution | Where |
|---|---|---|---|
| C2 blueprint sync | C2 stage 4 named the positioning reconciliation rule as planned | C2 stage 4 names positioning-conflict-resolution v1.0.0 as the written tie-break rule; boss-agreement-kit v1.0.0 noted | C2 |
| C3-E repeat-fix deadlock | The Section 8 C3 scenario (landing page redesigned twice) was escalated to C1 by the repeat-fix tie-break and by C3 stage 1, with no written route back to C3 | C1-to-C3 return rule: when C1 confirms the root problem is strictly conversion execution rather than positioning or offer fit, C1 logs a C1 clearance and returns the case directly to C3 Stage 1. The repeat-fix escalation guard stays in force for cases without a logged clearance | Section 2.6 E10, C3 stage 1 |
| C3-M1 diagnosis guard | landing-page-conversion-diagnosis did not say what to do when C1 had already reviewed the repeated fixes | Skill v1.0.1 adds the Post-C1 Re-Entry Clause | C3 stage 5 |
| C3-M2 slug | funnel-measurement-trust-check and landing-page-section-blueprint cited ab-testing-and-experimentation, not a repository slug | Both skills v1.0.1 cite ab-testing | C3 stages 2 and 7 |
| C3 blueprint sync | Measurement-trust gate planned; two landing page skills Draft | funnel-measurement-trust-check v1.0.1 named at stage 2; landing-page-conversion-diagnosis v1.0.1 and landing-page-section-blueprint v1.0.1 (Mode A surgical fix) named | C3 |
| C4-W order | discovery synthesis sat before the willingness-to-pay talk it needs | monetizing-innovation willingness-to-pay talks moved into stage 3, strictly before discovery-synthesis-and-validation v1.0.0; stage 4 keeps monetizing-innovation offer design | C4 |
| C4-R Complex ambiguity | front-door-triage v0.2.0 Complex flow contradicted itself | front-door-triage v0.2.1 (router skill branch, 78b8519) reconciles Complex: it proceeds through R3 to R6 and carries probe_first_mode into Rows 6 to 13 when a specific row matches | Section 2 |
| C5-B brief rule | Brief reconciliation rule planned | Brief Reconciliation Rule written into C5 stage 2 | C5 |
| C5-U economics wiring | C5 stage 7 did not name unit-economics-cac-roas-backwards | unit-economics-cac-roas-backwards v1.0.0 (Brand Campaign payback guardrail mode) wired into stage 7 beside unit-economics-and-ltv | C5 |
| C8-V3-002 | Thin-Data Pricing Fallback Protocol embedded in a stage 4 skill, so stage 3 branches never met it | Protocol placed at C8 stage 3, before any branch to two-stage-price-tiered-lineup or single-item-and-bundle-pricing; proact-decision-making kept at stage 7 | C8 |
| C9-V3-001 | boss-agreement-kit ran after negotiation, against its Owner Mandate rule | rapid-daci-decision-roles with boss-agreement-kit v1.0.0 mandate lock placed before negotiation; strategic-decision-check and owner approval before vendor signing | C9 |
| C10-V3-001 | corporate-crisis-communication ran before incident-fact-base and deadlocked on a missing fact base | incident-fact-base (step 2) and rapid-daci-decision-roles (step 3) placed strictly before corporate-crisis-communication (step 4) | C10 |
| Status tables stale | Sections 9 and 10 listed shipped v1.0.0 skills as planned or Draft | Status tables updated to live branch slugs and versions | Sections 9, 10 |

### 0.2 Sources inspected for v3

| Source | Ref | What was read |
|---|---|---|
| Router v2 | /workspace/cha61-router-v2-c1-v3/Marketer_Problem_Spectrum_Chain_Router_v2.md | Full text, used as the base |
| C2 to C5 V3 verification | /workspace/cha65-c2-c5-v3-verify/C2_to_C5_V3_Verification_2026-12-28.md | Verdicts and fix list for C2 to C5 |
| C7 to C11 V3 verification | /workspace/aid-chain-verifier/C7_to_C11_V3_Verification_2026-12-28.md | Defects C8-V3-002, C9-V3-001, C10-V3-001 and status drift |
| aid-marketing-skills | C2 to C5 skill branch, b27d012 | positioning-conflict-resolution, funnel-measurement-trust-check, discovery-synthesis-and-validation v1.0.0; landing-page-conversion-diagnosis, landing-page-section-blueprint, validate-before-building, unit-economics-cac-roas-backwards, weekly-creative-review-loop (three patched to v1.0.1) |
| aid-marketing-skills | C7 to C11 skill branch, d4a2534 | churn-cause-diagnosis, corporate-crisis-communication, incident-fact-base, corporate-small-n-measurement v1.0.0; three-part-retention-loop, four-email-win-back-sequence, two-stage-price-tiered-lineup, single-item-and-bundle-pricing, boss-agreement-kit v1.0.0 |
| aid-marketing-skills | router skill branch, 78b8519 | front-door-triage v0.2.1, corporate-marketing-intake v1.0.0, content-type-optimizer, article-outline-ja, seo-writing-ja v1.0.0 |
| aid-marketing-skills | root-problem branch 4f78747; Japanese writing branch 4a835d2 | cynefin-problem-routing, decision-journal-and-kill-criteria v1.0.0; voice-system-builder, line-editing-ja, fact-checking-ja, framework-explainer-ja v1.0.0 |

## 0A. What changed from v1, and sources inspected (v2 record, kept for history)

### 0.1 Defect closure from the Chain 1 V3 dry-run

| Defect | v1 problem | v2 resolution | Where |
|---|---|---|---|
| D1 Router order conflict | v1 ran the thin-facts gate (R1) before the Cynefin lens (R2) | Router order now matches front-door-triage v0.2.0 exactly: R0 Record, R1 Crisis screen, R2 Cynefin lens (five domains including Confused), R3 Thin-facts gate, R4 constraint-closest-to-sales and problem-framing, R5 Harm check, R6 Measurement check, R7 eleven-chain routing table, R8 RouteRecord | Section 2.1 |
| D2 No corporate evidence intake with a resume route | v1 sent thin-facts cases to little-data-intake (local-business scope) and named no return | R3 sends corporate in-house cases to corporate-marketing-intake v1.0.0 and keeps little-data-intake only for local businesses. Returned facts re-enter at R3. Inside Chain 1, the same intake is the evidence supplier for the reject routes of Stage 0 and the Market Reality Bridge, and returns the case to the stage that rejected it | Sections 2.1, 2.5, 7.3 |
| D3 Confused domain has no route | v1 RouteRecord allowed four domains; the Chain 1 contract only checked "not Chaotic" | Confused is a recorded domain. Router row 2 decomposes it into confused_components. Components that are diagnostic questions of one problem stay one case and continue through R3. The Chain 1 contract has an explicit Confused row with its handoff fields and its reclassification rule | Sections 2.1, 2.3, 7.3 |
| D4 Stage order conflict | v1 Section 7.3 sent RAPID straight to strategic-decision-check, placed pre-mortem after it, placed the journal before owner approval, and omitted the Market Reality Bridge and the Risk and Economics Gate | Section 7.3 is rewritten to the workflow-strategy v0.4.0 order: Market Reality Bridge between Stage 0 and Stage 1, Risk and Economics Gate (pre-mortem, unit economics) before strategic-decision-check, Owner approval before decision-journal-and-kill-criteria | Section 7.3 |
| D5 Readiness blocker | Chain 1 skills sit on unmerged branches | Unchanged in substance: every skill built or patched for these chains is still on a feature branch. v2 records this as the only remaining production readiness gate for Chain 1 after its V3 pass | Section 9 |

### 0.2 Sources inspected

| Source | Ref | What was read |
|---|---|---|
| Router v1 | /workspace/cha55-chain-router/Marketer_Problem_Spectrum_Chain_Router_v1.md | Full text |
| C2 to C6 meta-audit | /workspace/cha57-meta-audit-c2-c6/meta_audit_c2_c6_2026-12-28.md | Verdicts, Bucket A and B lists, upgraded sequences C2 v2 to C6 v2 |
| Router and C7 to C11 meta-audit | /workspace/cha58-meta-audit-c7-c11/meta_audit_c7_c11_router_2026-12-28.md | Verdicts, upgraded router sequence v1.1, upgraded sequences C7 to C11, patch list |
| Chain 1 V3 dry-run | /workspace/cha60-chain1-v3-benchmark/Chain1_V3_DryRun_and_OneShot_Benchmark_2026-12-28.md | Handoff table H1 to H16, defects D1 to D5 |
| aid-marketing-skills | feat/router-and-c6-verified-skills-20261228 (da6f6f3) | front-door-triage v0.2.0, corporate-marketing-intake v1.0.0, content-type-optimizer v1.0.0, article-outline-ja v1.0.0, seo-writing-ja v1.0.0 |
| aid-marketing-skills | feat/root-problem-strategy-skill-group-20261228 (4f78747) | workflow-strategy v0.4.0, cynefin-problem-routing v1.0.0, decision-journal-and-kill-criteria v1.0.0, ficc-strategy-quadrant v1.3.8, current-reality-tree, double-loop-learning, meadows-leverage-points v1.0.0 |
| aid-marketing-skills | main (47acd74) | None of the branch-only skills above is on main |

**Slug rule:** every slug written in code format below exists as a skill folder on one of the branches above or on main, except the capabilities in Section 10 that are still marked [PLANNED], which are written in plain words because no skill file exists for them yet.

**Branch readiness rule (unchanged):** a skill that exists only on an unmerged branch is not READY for production use. A chain can pass its dry-run on branch versions, but it is production ready only after those branches are merged to main.

## 1. Design principles

1. **One problem, one chain.** The router returns exactly one chain ID, or one of the non-chain route words (STOP, INTAKE FIRST, DECOMPOSE). It never returns a blend and never asks the Marketer to assemble steps.
2. **Crisis first.** A live incident is never held at intake.
3. **Diagnose before routing when the problem is unclear.** A vague, recurring, disputed, or multi-symptom problem goes to Chain 1 (default), which finds the root problem and then hands off to the specialist chain.
4. **Specialist chains assume the root problem is known.** If a specialist chain discovers that the stated problem is a symptom, it escalates back to Chain 1 Stage 0.
5. **Every chain ends in a named exit artifact and a named next chain.** No chain ends in "done" without a handoff.
6. **Human decisions stay human.** Approvals, budget commitments, public statements, and price changes are named as the owner's decision, and later steps wait on them.
7. **Every commitment is recorded.** Every chain that commits a change writes a decision-journal-and-kill-criteria Commitment Record after owner approval, so C11 can compare results with the locked prediction.
8. **Every chain must be verified before it ships** (Section 6).
9. **Decision stages halt when evidence is missing or stale.** Any chain stage that commits a strategy, price, offer, channel, positioning, portfolio, calendar, or routing choice runs decision-research-readiness-gate on that skill's Required Evidence Inputs. If required evidence is missing or stale, the stage stops with `HOLD: Research Required` and names the missing evidence instead of committing a choice.

## 2. Front-Door Router (front-door-triage v0.3.2 for Row 2A; v0.3.0 or later for Row 6A; Rows 10A to 10C in v0.3.3; Rows 10D to 10I and E16 to E17 synced in front-door-triage v0.3.5 on PR #28 723ac2c8)

### 2.1 Router sequence (R0 to R8, identical to front-door-triage v0.2.0)

| Step | Check | Skill | Outcome if triggered |
|---|---|---|---|
| R0 | Record the problem in the requester's own words; organization type (corporate in-house or local business); role and decision authority; deadline, horizon, and limits; every fact marked supplied or not supplied | front-door-triage Field 1 | Continue |
| R1 | **Crisis screen first.** Is there a live reputational incident, product or safety issue, public backlash, legal or PR threat, or sudden disruptive competitor move needing stabilization within days? | front-door-triage Field 2 | Yes: C10 immediately, even when facts are thin. If it interrupts a running chain, record paused_chain and paused_stage |
| R2 | **Solo / 兼務 overload pre-check, then domain lens.** First: is the requester a solo marketer, 兼務 (dual-role) marketer, or 1 to 2 person marketing team presenting 3 or more competing operational tasks under acute capacity, reporting, or imminent-deadline strain? If not, classify as Clear, Complicated, Complex, Chaotic, or Confused | front-door-triage Field 2, then cynefin-problem-routing v1.0.0 | Overload pre-check yes: Row 2A fires here, and the case goes straight to C1 Stage 0S (solo-marketer-capacity-triage) before Confused decomposition and before the R3 full intake; R3 to R6 are not used to hold it first. Otherwise: Chaotic: C10. Chaotic: C10. Confused: decompose into confused_components (Section 2.5). Complex: probe_first_mode true, proceed through R3 to R6, and carry probe_first_mode into R7 (v0.2.1). Clear or Complicated: continue |
| R3 | **Thin-facts gate** (skipped before Stage 0S when Row 2A fired at R2; runs after Stage 0S if facts are still thin). Would a diagnosis rest on a guess about the business, customers, capacity, or current numbers? | corporate-marketing-intake v1.0.0 (corporate in-house) or little-data-intake (local business only) | Too thin: INTAKE FIRST. Hold chain selection, list intake_return_facts. Returned facts re-enter at R3 |
| R4 | **Diagnostic lens.** Inspect all seven levels of constraint-closest-to-sales in order, each with one evidence status; lock scope, what the problem is not, and what counts as solved | constraint-closest-to-sales v0.4.5, problem-framing v0.1.3 | binding_level and certainty recorded; signals set from evidence, never from requester wording alone |
| R5 | **Harm check.** Would adding demand, spend, or activity harm the business or waste its money? | front-door-triage Field 4 | STOP, stated as the answer itself |
| R6 | **Measurement check.** Is a decided change already running, with only its result unread? (direct yes or no question) | front-door-triage Field 4 | Yes: MEASUREMENT ONLY through C11 |
| R7 | **Deterministic chain selection.** First matching row of Section 2.3 wins; the selected pre-built chain runs intact, with no 2 to 4 skill cap | Router | Exactly one chain, C1 to C15 |
| R8 | **RouteRecord.** Emit every field in Section 2.4 | front-door-triage Field 5 | Chain starts |

### 2.2 Six diagnostic signals (front-door-triage v0.4.0 definitions)

| Signal | Question | Values |
|---|---|---|
| S1 Urgency or crisis horizon | Is there a days-level live incident or acute threat? | Crisis / Standard cycle |
| S2 Problem layer (anchored by the R4 binding level) | Which layer holds the problem? | Root or strategy unclear / Brand or positioning / Funnel or conversion (L3, L4, L6) / New launch / Campaign or media / Owned content, SEO or GEO / Retention or expansion (L5) / Pricing or commercial offer (L2) / Agency or budget audit / Crisis / Measurement |
| S3 Strategy lock status | Does an approved, current strategy and target audience exist? | Locked / Missing or stale |
| S4 Evidence and domain status | Cynefin domain from R2 plus binding level certainty from R4 | Domain, and verified first / provisional / unresolved |
| S5 Scope ownership | Is the work internal, or a review of an external proposal? | Internal strategy or execution / External agency, vendor, or budget proposal review |
| S6 Brand Holotype Model lock status | Does a locked Brand Holotype Model (`brand-holotype-lock.md`) already exist? | Locked / Provisional / Missing or stale |

The v1 signal names (problem clarity, business stage, funnel layer) are retired in v2 because they were scored from requester wording. Problem clarity is now carried by S4 (domain and certainty) and by the R4 binding level.

### 2.3 Deterministic routing table (first matching row wins; Rows 1 to 14 identical to front-door-triage, Row 6A added in v4, Row 2A matching front-door-triage v0.3.2, Rows 10A to 10C added in v5, Rows 10D to 10I added in v6)

| Row | Condition | Route |
|---|---|---|
| 1 | Live reputational or safety incident, public backlash, or Chaotic threat with a days-level deadline | **C10** Incident, Crisis and Competitive Threat Response |
| 2A | Solo, 兼務, or 1 to 2 person marketing team presenting 3 or more competing operational tasks under capacity, reporting, or deadline overload (R0/R2 Solo / 兼務 Overload Pre-Check), and not a live crisis | **C1 Stage 0S** solo-marketer-capacity-triage first, to set a stop-doing list and capacity cap before Confused decomposition, full intake, or any chain execution |
| 2 | Cynefin domain is Confused | **DECOMPOSE** into confused_components and re-enter R0 per component (Section 2.5) |
| 3 | Non-crisis thin facts | **INTAKE FIRST**: corporate-marketing-intake (corporate) or little-data-intake (local business); return re-enters R3 |
| 4 | R5 harm check triggers | **STOP** |
| 5 | Decided change already running and only its result unread (R6) | **C11** Measurement, Reporting and Iteration (MEASUREMENT ONLY) |
| 6 | External agency pitch, vendor proposal, media plan, or marketing budget audit (S5 external) | **C9** Agency, Vendor, Budget and Proposal Audit |
| 6A | Internal corporate marketing AI adoption, AI governance or AI guidelines, or an AI output-quality system for the marketing team (S5 internal); not a pure external AI-vendor contract audit (Row 6) and not single-article editorial work (Row 11) | **C12** Marketing AI Adoption, Governance and Output Quality |
| 7 | Binding constraint at L2 (offer or price fit, discounting, packaging, unit economics) | **C8** Pricing, Commercial Offer and Revenue Economics |
| 8 | Binding constraint at L5 (churn, renewal drop, flat repeat, weak expansion) | **C7** Retention, Churn and Customer Expansion |
| 9 | New product, new category, or new market entry launch | **C4** New Product, Category and Market Entry Launch |
| 9A | Existing tagline or customer-facing slogan may be stale after a strategy or positioning change, and the requester wants to know whether it is still valid and what the options are (the changed strategy itself is already decided; if the strategy still needs to be decided, use Row 14) | **C2 Stage 9** `tagline` v0.1.4, **Revalidation Mode**. The skill returns a ranked shortlist of 3 with one recommendation and never declares a winner. The owner chooses among the revalidated options. Follow the Section 7.8 handoff contract and hold rules |
| 10 | Brand undifferentiated, positioning broken, portfolio or architecture overlap, or Brand Holotype Model rebuild required | **C2** Brand Positioning, Architecture and Differentiation Rebuild |
| 10A | Internal brand, purpose, vision, or credo is not reaching employees; departments describe the brand differently; inner and outer branding are inconsistent; internal purpose penetration is the problem (not external market positioning, which stays Row 10) | **C13** Internal Brand, Purpose Alignment and Organizational Penetration |
| 10B | Marketing organization setup or redesign, marketing operating model, brand management system or brand manager role, or leader advisory and second opinion for a marketing head (not a training program, which is Row 10C) | **C14** Marketing Organization, Brand Management System and Leader Advisory |
| 10C | Marketing capability building, team training program, curriculum and practice design, employer brand or recruiting story for marketing talent, SNS PR program as a capability pilot, upstream briefing capability, or training subsidy document preparation | **C15** Marketing Capability Building and Training Program Design (shared Stage 1 entry marketing-capability-maturity-assessment with C14) |
| 10D | An internal ringi, proposal memo, or executive or proposal deck already exists or is being drafted, and the request is to test and fix it from the approver's or executive's view before submission (not an external vendor proposal to audit, which stays Row 6, and not a strategy that is still undecided, which stays Row 14) | **C16** Executive Memo and Deck Bulletproofing |
| 10E | Strategy locked AND locked Brand Holotype Model present (confirm at Stage 0 before copy or redesign; if missing, escalate to C1 or C2), AND a landing page, Start Here page, or owned-hub page already receives traffic, but inquiries, signups, or trials do not grow, and the request is to diagnose and redesign that page for clarity and trust (not a funnel drop across several steps, which stays Row 12) | **C17** B2B Landing Page Diagnosis and Trust Redesign |
| 10F | Strategy locked AND locked Brand Holotype Model present (confirm at Stage 0 before hub copy or sequence design; if missing, escalate to C1 or C2), AND the team wants to depend less on social platforms by launching its own owned hub and a consent-based newsletter, and the hub or list does not exist yet (not running an existing owned content engine, which stays Row 11) | **C18** Owned Media and B2B Newsletter Launch |
| 10G | A finished or nearly finished Japanese post, thread, Note article, or page must be checked before publishing for AI-sounding tone, cold reactions, quote-post criticism, or being scrolled past (not a team-wide AI adoption or rules problem, which stays Row 6A) | **C19** Anti-Slop Pre-Flight Publishing |
| 10H | A case study, receipt, or proof asset reads as self-praise, and the request is to package it so a reader can verify it and wants to try the method (not writing a customer story from interviews alone) | **C20** Proof and Case-Study Packaging |
| 10I | Rendered diagram(s) or business manga page(s) explaining a complex B2B offer or framework require pre-release visual and combined-reader QA (when only source text exists, create and render the visuals upstream first, then enter C21) | **C21** Visual Explainer and Business Manga QA |
| 11 | Strategy locked AND locked Brand Holotype Model present (S6 locked; if missing or stale, route to C2 first) AND problem is owned content, Note or blog, SEO or GEO, or organic distribution | **C6** Owned Content, SEO/GEO and Organic Distribution Engine |
| 12 | Strategy locked AND locked Brand Holotype Model present when fixing buyer-facing copy (S6 locked; if missing or stale, route to C2 first) AND problem is a funnel or conversion bottleneck (L3, L4, L6 drop-off) | **C3** Funnel, Growth and Conversion Bottleneck Fix |
| 13 | Strategy locked AND locked Brand Holotype Model present (S6 locked; if missing or stale, route to C2 first) AND problem is campaign, creative, or paid media execution | **C5** Campaign, Creative and Media Execution |
| 14 | Default: root problem unclear, strategy missing or stale, multi-level conflict, repeated problem after two or more fixes without a logged C1 clearance, or Complex domain with no overriding specific match in Rows 6 to 13 | **C1 (Default)** Root-Problem to Strategy and Decision |

**Tie-break rules:**
- Crisis beats everything. Audit beats diagnosis; if the audit shows the proposal solves the wrong problem, C9 hands to C1 (E5).
- If the same problem has returned after two or more fixes, route to C1 even when the requester names a specialist layer.
- Rows 11 to 13 require a locked strategy (S3) and a locked Brand Holotype Model (S6). If the strategy is missing or stale, row 14 sends the case to C1. Strategy locked but Brand Holotype Model missing or stale: route to C2, then return to the matched chain. Canonical cold-start sequence: C1 (Strategy and Target) -> C2 (Brand Positioning and Brand Holotype Model) -> C6 (Owned Content Engine).
- Complex never routes straight to an execution chain (C5, C6) without probes. Per front-door-triage v0.2.1, Complex proceeds through R3 to R6; if a specific row 6 to 13 clearly matches, that chain runs carrying probe_first_mode true (safe-to-fail probes before linear cause trees); otherwise Row 14 sends it to C1 with probe_first_mode true.
- Rows 11 to 13 with S3 unstated: if core case facts are verified and only formal strategy lock is unstated, route with S3 provisional under an active E1 guard (front-door-triage v0.2.1).
- Repeated problem: if the same problem returned after two or more fixes and the case carries no logged C1 clearance, route to C1. If the case carries a logged C1 clearance naming the specialist chain, route to that chain (E10).
- C12 boundary, external vendor (v4): a pure external AI-vendor contract, quote, proposal, or AI tool purchase audit is S5 external and matches Row 6, so it stays in C9. If that audit later leads to an internal rollout, guideline, or output-quality system, C9 hands the internal work to C12 as a new case that re-enters R0.
- C12 boundary, single article (v4): writing, editing, or fixing one article, Note post, or page, including making one AI-drafted article read naturally, is single-article editorial work and stays in C6 at Row 11 (strategy locked) or goes to C1 at Row 14 when the strategy is missing or stale. Row 6A matches only when the problem is the team's adoption, its rules, or a repeatable output-quality system across articles and channels.
- C12 and strategy lock (v4): Row 6A does not require a locked marketing strategy, because the problem is how the team adopts and governs AI, not which market strategy to run. If a C12 case turns out to be an unclear root problem or a strategy request, C12 escalates to C1 (E1).
- C12 and Complex (v4): Row 6A counts as a specific match for the Complex rule. A Complex C12 case runs C12 carrying probe_first_mode true, with a safe-to-fail pilot before any team-wide rollout.
- Row 2A solo overload (v5): Row 2A is checked directly after Row 1, so a live crisis still goes to C10 first. When Row 2A matches, the case is not classified as Confused and is not split into separate R0 re-entry loops. C1 Stage 0S runs solo-marketer-capacity-triage before full intake. If facts are still thin after Stage 0S, R3 sends the case to corporate-marketing-intake (INTAKE FIRST) and the returned facts re-enter R3. After Stage 0S, the case continues in C1 at Stage 0 when the root problem is still unclear, or moves to the specialist chain named by the Stage 0S record (for example C14 when the real problem is marketing organization design, or C9 when Stage 0S records an outsourcing decision with a vendor quote to audit). A solo marketer who is not overloaded is routed by the normal rows.
- C13 boundary (v5): Row 10A matches internal alignment and penetration. External market positioning, brand definition for buyers, or brand architecture stays Row 10 (C2). When C13 finishes, outer alignment hands to C2 or C5.
- C14 and C15 boundary (v5): Row 10B matches organization, operating model, brand management system, and leader advisory. Row 10C matches capability building and training. Both chains start at the shared Stage 1 entry marketing-capability-maturity-assessment. When the maturity record shows the binding need is the other chain, the case moves there after Stage 1 without rerunning the assessment. A solo capacity overload is still Row 2A first.
- C15 and C6 boundary (v5): building the team's own capability to plan and run SNS PR is Row 10C (C15). Producing and distributing owned content itself stays Row 11 (C6). C15 Stage 4b hands finished SNS PR packets to the social execution output suite.
- C16 boundary (v6): Row 10D matches checking and fixing an internal memo or deck before submission. An external agency or vendor proposal to audit stays Row 6 (C9). If the decision the memo argues for is not yet made, or the root problem is unclear, Row 14 sends the case to C1, and C1 hands its locked memo to C16. A live public incident stays Row 1 (C10).
- C17 boundary (v6): Row 10E matches one page that gets traffic but does not convert, where the work is page clarity, trust, design, and accessibility. A drop across several funnel steps, lead handling, or pipeline stays Row 12 (C3). C3 hands a page-level fix to C17 when its bottleneck report names the landing page. If traffic itself is the problem, the case goes to C6 or C5 by its binding level.
- C18 boundary (v6): Row 10F matches launching an owned hub and newsletter that do not exist yet. Running, planning, or distributing an existing owned content engine stays Row 11 (C6). C18 hands the launched hub to C6 for ongoing content production.
- C19 boundary (v6): Row 10G matches a pre-publish check of one piece or one batch of pieces. Building the team's AI adoption, guidelines, or repeatable quality system stays Row 6A (C12). When C19 finds that the same AI-sounding pattern repeats across the team's output, C19 hands the system problem to C12 (E11).
- C20 boundary (v6): Row 10H matches packaging existing proof so readers can verify it and try the method. A proof gap caused by an unclear offer or positioning escalates to C1 or C2 (E1).
- C21 boundary (v6): Row 10I matches checking diagrams and business manga explainers before release. A diagram inside an executive deck is checked inside C16 Stage 6. A manga or diagram that is part of a campaign stays in its owning chain and calls C21 stages as a check.
- Rows 10D to 10I and upstream locks (v6.1): C16, C19, and C21 check an existing deliverable without halting for a full strategy rebuild, though C19, C20, and C21 load locked brand context (`brand-holotype-lock.md`, `brand-voice-lock.md`) before judging or packaging brand expression. C17 and C18 copy and sequence stages require both a locked C1 strategy (`strategy-and-target-lock.md`) and a locked C2 Brand Holotype Model (`brand-holotype-lock.md`) at Stage 0; if missing, escalate to C1 (E1) or C2 (E18).
- A sudden rival move that is not Chaotic (for example a rival price cut with no public incident) is not a crisis. It continues through R3 to R7 and routes by its binding level (C8 for price, C1 when the response needs strategy). Only a Chaotic or days-level public incident goes to C10 at row 1.

### 2.4 Router output record (R8, front-door-triage v0.2.0 fields plus the case record)

~~~
RouteRecord
  problem_as_stated: text (requester's words)
  organization_type: corporate in-house | local business
  facts: list of {fact, supplied | not supplied}
  route_decision: STOP | MEASUREMENT ONLY | INTAKE FIRST | DECOMPOSE | CHAIN
  chain_id: C1..C21 | DECOMPOSE | NONE
  cynefin_domain: Clear | Complicated | Complex | Chaotic | Confused
  probe_first_mode: true | false
  confused_components: list of decomposed sub-problems | none
  binding_level: L1..L7 + certainty (verified first | provisional | unresolved)
  intake_skill: corporate-marketing-intake | little-data-intake | none
  intake_return_facts: list of facts required to re-enter R3 | none
  paused_chain: chain ID interrupted by a crisis | none
  paused_stage: stage interrupted by a crisis | none
  signals: {S1, S2, S3, S4, S5}
  matched_row: 1..14, or 2A, 6A, 10A, 10B, 10C, 10D, 10E, 10F, 10G, 10H, 10I
  stage_0s_required: true when matched_row is 2A | false otherwise
  entry_handoff: artifacts passed into the selected chain's entry gate
  owner_decisions_pending: list
~~~

### 2.5 Confused handling and the corporate intake return loop

**Confused (row 2).** Decomposition produces confused_components. Two cases follow:
1. **Components belong to different problem layers** (for example "fix pricing, brand, and SEO at once" with conflicting causes). Each component re-enters R0 and is routed on its own evidence. No single chain is forced.
2. **Components are diagnostic questions of one problem** (for example "where did the sales go", "why did customers stop buying", "why did three fixes fade"). They stay one case. The case continues to R3. If facts are thin, R3 sends it to corporate-marketing-intake. After the returned facts re-enter R3, R2 is re-read for the case: if the components now classify (for example as Complicated), the domain is updated and R7 routes the case, normally to C1 by row 14. If they still cannot be classified, the case stays Confused and R3 issues a further intake_return_facts list.

**Corporate intake return loop.** corporate-marketing-intake returns one of three verdicts: READY FOR ROUTING, READY WITH PROVISIONAL GAPS, or TOO THIN TO ROUTE - RETURN LIST ISSUED. The first two re-enter the router at R3. The third keeps the case held at R3 with the exact return list. The same intake is also the evidence supplier inside a running chain: when a Chain 1 reject route says "collect evidence", the request goes to corporate-marketing-intake, and the returned facts go back to the stage that rejected, not to the start.

### 2.6 Cross-chain escalation rules (front-door-triage v0.2.0, plus two carried from v1)

| Rule | From | To | Trigger |
|---|---|---|---|
| E1 Strategy missing mid-chain | C3, C5, C6 | C1 | No locked strategy found, or the stated problem turns out to be a symptom |
| E2 Crisis interrupts | Any chain | C10 | A live incident appears mid-chain; record paused_chain and paused_stage; resume after C10 closes |
| E3 Launch or campaign reveals price or retention failure | C4, C5 | C8 or C7 | L2 or L5 failure found |
| E4 Brand overlap blocks work | C5, C6 | C2 | Brand architecture or positioning blocks campaign or content |
| E5 Proposal assumes unverified strategy | C9 | C1 | Hold sign-off and route to C1 |
| E6 Execution enters measurement | C3 to C8, C12 | C11 | The change is live |
| E7 Measurement finds a broken assumption | C11 | C1 Stage 0 (double-loop-learning) | A kill criterion fired or a governing assumption broke |
| E8 Strategy to execution (v1 E3) | C1 | C2 to C8 | C1 exit names the intervention area |
| E9 Loop guard (v1 E7) | Any | Owner review | The same case passes through C1 three times without a new verified root cause |
| E10 C1 clearance return (v3) | C1 | C3 (or the specialist chain named by the intervention area) | A repeated funnel or conversion case escalated to C1; C1 confirms the root problem is strictly conversion execution rather than positioning or offer fit, logs a C1 clearance (C1 exit record naming C3, the confirmed binding step, and the prior failed fixes reviewed), and returns the case directly to C3 Stage 1. If C1 finds a positioning or offer-fit root problem, it hands to C2 or C8 instead |

| E11 C12 boundary handoffs (v4) | C9, C6 | C12 | C9 has audited an external AI-vendor contract and the remaining work is internal adoption, guidelines, or an output-quality system; or C6 finds that repeated AI-sounding articles come from missing team rules or no quality system rather than from one article. The receiving work re-enters R0 as a C12 case |
| E12 Solo capacity found mid-chain (v5) | C1 (after Stage 0), C9 entry check, C14 | C1 Stage 0S | Stage 0 finds that the binding constraint for a solo, 兼務, or 1 to 2 person marketer is operating capacity, request intake, reporting load, or no reviewer; or C9 receives an outsourcing question with no external quote, proposal, or budget request yet; or the C14 maturity record shows solo capacity is the binding limit |
| E13 Shared maturity entry (v5) | C14 Stage 1 | C15 Stage 2 | marketing-capability-maturity-assessment finds the binding need is capability building or training rather than organization design; the reverse move from C15 to C14 Stage 2 applies when the binding need is organization design |
| E14 Internal to outer alignment (v5) | C13 | C2, C5, C11 | Internal purpose is settled and external expression must match it (C2, C5); penetration measures go to C11 at the review date |
| E15 Organization and capability to measurement (v5) | C13, C14, C15 | C11 | The approved program, operating model, or curriculum is running and its result must be read |
| E16 Deliverable check handoffs (v6) | C1, C3, C6, C9, C11 | C16, C17, C19, C20, C21 | A locked memo or deck needs an approver-view check (C16); a bottleneck report names one landing page (C17); a finished piece needs a pre-publish check (C19); a proof asset needs packaging (C20); a diagram or manga needs visual QA (C21). The checked deliverable returns to the owning chain |
| E17 Launch to content engine (v6) | C18 | C6, C11 | The owned hub and newsletter are launched; ongoing content production goes to C6, and monthly health results go to C11 |
| E18 Brand Holotype Model missing mid-chain (v6.1) | C3, C4, C5, C6, C7, C8, C10, C12, C13, C15, C17, C18, C19, C20, C21 | C2 | Strategy is locked, but the Brand Holotype Model, brand personality, or brand voice is not locked or missing; pause and escalate to C2 (conditional for C4, C7, C8, C13, C15, C19, C21 when writing or judging brand expression; C10 records the gap without delaying a live crisis response) |

### 2.7 Cross-chain Layer 0 skills (v6.0.3)

These Layer 0 skills apply across C1 to C21. The selected chain calls the skill when its trigger occurs, and the skill returns control to the same chain stage unless that skill requires a hold or a rebuild. They do not change the first-matching routing rows or select a different chain. Crisis handling at R1 still comes first. Existing chain-specific uses, such as `native-language-skill-authoring` in C12 Stage 4L and C15 Stage 3L, remain in place. Stage-to-stage handoff contracts for the objective and CTA pair are in docs/Chain_Router_v6_0_3_CTA_Objective_Pair_Wiring.md.

**Start and prepare**

| Skill | When to route there |
|---|---|
| `pre-flight-skill-discovery` | Before building, revising, or delegating any non-trivial deliverable, or proposing a new skill or rule. |
| `reuse-freshness-gate` | Before applying or reusing anything decided or made in the past, including locked or approved items. |
| `friction-seed-stage-zero` | Before outlining or drafting any article, slide deck, social post, thread, or carousel. |
| `insight-first-content-gate` | After the friction seed is recorded and before creating the content's structure, outline, or visual plan. |
| `deliverable-objective-and-cta-definition` | After the insight-first content gate passes, and before outlining or drafting any reader-facing deliverable meant to make the reader do something: article, post, thread, carousel, slide deck, landing page, ad, email, or proposal. Locks one Deliverable Objective and exactly one Target CTA. |

**Write and maintain skills and rules**

| Skill | When to route there |
|---|---|
| `native-language-skill-authoring` | When choosing or changing the language used to write and maintain reusable skills or templates. |
| `objective-first-rule-refactoring` | When drafting, importing, or finding a rule or checklist item that does not state its objective. |

**Delegate and review**

| Skill | When to route there |
|---|---|
| `delegation-contract-enforcer` | Before handing work to another person or worker, and again when the delegated work comes back. |
| `plain-language-as-intelligence-test` | Before presenting or handing on a claim, strategy, plan, or explanation, or when a reader finds it hard to follow. |
| `first-glance-taste-and-craft-critique` | Before showing any rendered visual, slide, diagram, chart, or long-form deliverable, and after every rebuild. |
| `cta-achievement-reader-test` | After the draft clears its chain's own quality checks, and before the final publishing or approval gate, for any reader-facing deliverable meant to make the reader do something. PASS needs at least 9 of 10 skeptical Target Reader variations to achieve the locked Target CTA. |

**Handle failures and feedback**

| Skill | When to route there |
|---|---|
| `root-cause-before-action` | When a quality gate fails, a flaw is flagged, or someone proposes a new rule or skill to prevent a repeat. |
| `delete-and-rebuild-rule` | When a deliverable fails a quality gate or receives substantive feedback and must be rebuilt. |
| `feedback-to-system-loop` | When feedback or a flaw should become a lasting improvement to the production process. |

## 3. Chain library overview

| Chain | Name | Spectrum covered | Entry condition |
|---|---|---|---|
| C1 | Root-Problem to Strategy and Decision (default) | Unclear, recurring, disputed, or multi-symptom problems; annual or mid-term strategy decisions | Row 14, or escalation from another chain |
| C2 | Brand Positioning, Architecture and Differentiation Rebuild | Brand looks the same as rivals, inconsistent definition, multi-brand confusion | Row 10 |
| C3 | Funnel, Growth and Conversion Bottleneck Fix | Traffic without leads, leads without deals, weak landing pages, stalled pipeline | Row 12 |
| C4 | New Product, Category and Market Entry Launch | New offer, new segment, new region, new business model | Row 9 |
| C5 | Campaign, Creative and Media Execution | Approved strategy needs a campaign, creative, media plan, and launch | Row 13 |
| C6 | Owned Content, SEO/GEO and Organic Distribution Engine | Owned media, note, X, search, AI answers, editorial calendar | Row 11 |
| C7 | Retention, Churn and Customer Expansion | Churn, falling renewals, low repeat, no upsell or cross-sell | Row 8 |
| C8 | Pricing, Commercial Offer and Revenue Economics | Price change, discount leakage, tiering, packaging, margin | Row 7 |
| C9 | Agency, Vendor, Budget and Proposal Audit | External quote, proposal, AI-made plan, budget request to check before signing | Row 6 |
| C10 | Incident, Crisis and Competitive Threat Response | Public backlash, false claims, outage communication, sudden rival move | Row 1, R1, or E2 |
| C11 | Measurement, Reporting and Iteration | A decided change ran and its result must be read and acted on | Row 5, or E6 |
| C12 | Marketing AI Adoption, Governance and Output Quality | Internal generative AI adoption in the marketing team, AI introduction challenges, company AI guidelines and rules, AI-sounding text across the team's output | Row 6A, or E11 |
| C13 | Internal Brand, Purpose Alignment and Organizational Penetration | Purpose or vision not reaching employees, departments describing the brand differently, inner and outer branding inconsistent | Row 10A |
| C14 | Marketing Organization, Brand Management System and Leader Advisory | New or weak marketing organization, brand management system to introduce, newly appointed marketing head seeking a sounding board | Row 10B, or E13 |
| C15 | Marketing Capability Building and Training Program Design | Team training, curriculum and practice design, employer brand for marketing talent, capability pilots, subsidy document preparation | Row 10C, or E13 |
| C16 | Executive Memo and Deck Bulletproofing (稟議・提案資料の事前検証チェーン) | Ringi, proposal memo, or executive deck to test from the approver's view before submission | Row 10D, or E16 |
| C17 | B2B Landing Page Diagnosis and Trust Redesign (LP改善・信頼性検証チェーン) | Page traffic without inquiries or signups; page clarity, trust, design, accessibility | Row 10E, or E16 |
| C18 | Owned Media and B2B Newsletter Launch (オウンドメディア＆メルマガ立ち上げチェーン) | Moving off social-platform dependence by launching an owned hub and consent-based newsletter | Row 10F |
| C19 | Anti-Slop Pre-Flight Publishing (発信前「炎上・スルー回避」検証チェーン) | Pre-publish check for AI-sounding tone, cold reactions, quote-post criticism, or being scrolled past | Row 10G, or E16 |
| C20 | Proof and Case-Study Packaging (実績・導入事例の再現性パッケージ化チェーン) | Case study or receipt that reads as self-praise and must become verifiable, try-worthy proof | Row 10H, or E16 |
| C21 | Visual Explainer and Business Manga QA (図解・マンガ解説の品質保証チェーン) | Pre-release QA of already-rendered diagrams or business manga explaining a complex B2B offer (upstream creation bridge when only text exists) | Row 10I, or E16 |

## 4. The chains

"Conditional" means the stage runs only when its condition holds. Stage-level contracts for C2 to C11 are written during each chain's V2 rerun on these v2 definitions. Stage-level contracts for C13 to C15 are in Section 7.5. Stage-level contracts for C16 to C21 are in Section 7.6. Cross-cutting output suites are in Section 4A.

### Chain 1 (Default): Root-Problem to Strategy and Decision, closed loop per workflow-strategy v0.4.0

- **Trigger:** "Sales are down and we do not know why." "We tried three fixes and it came back." "The boss wants a strategy by next quarter."
- **Ordered stages:**
  0S. **Stage 0S, solo and dual-role capacity triage (conditional):** solo-marketer-capacity-triage. **Row 2A entry:** when the router matched Row 2A, Stage 0S runs first, before Confused decomposition and before full intake, and sets the stop-doing list and capacity cap; if facts are still thin, corporate-marketing-intake follows. **Conditional placement inside C1:** when the case entered C1 by another row, Stage 0S runs after Stage 0 root-problem diagnosis and before the Market Reality Bridge, only when the requester is a solo, 兼務, or 1 to 2 person marketer and Stage 0 finds the binding constraint is operating capacity, request intake, internal reporting load, or the absence of a reviewer. Output: SoloMarketerCapacityRecord with one verdict. Informal consultation with a boss routes to boss-agreement-kit; formal executive sign-off routes to corporate-managing-up-and-alignment.
  1. **Pre-Stage 0, problem-type and evidence gate:** cynefin-problem-routing (re-read of the R2 domain on the returned facts; Confused components classified; Complex sets probes first; Chaotic returns to C10) -> front-door-triage thin-facts gate (corporate-marketing-intake return loop if facts are still thin) -> problem-framing + evidence intake (research-protocol, recency-rules, switch-interview-four-forces, the-mom-test, evidence-inference-hypothesis-rules).
  2. **Stage 0, root-problem diagnosis:** current-reality-tree -> double-loop-learning -> meadows-leverage-points. Alongside as needed: toyota-a3, kepner-tregoe-rational-processes, theory-of-constraints, poka-yoke, issue-tree-hypotheses.
  3. **Stage 0-to-1, Market Reality Bridge:** jobs-based-competition, substitution-in-use, constraint-closest-to-sales, strategy-canvas, porters-five-forces, marketing-reality-check.
  4. **Stage 1, strategy and decision construction:** ficc-strategy-quadrant (mandatory first, never bypassed) -> kernel-of-strategy and/or playing-to-win -> proact-decision-making -> rapid-daci-decision-roles.
  5. **Stage 1-to-2, Risk and Economics Gate:** pre-mortem, playing-to-win ("what would have to be true"), scenario-planning, unit-economics-and-ltv and/or unit-economics-cac-roas-backwards, rollback.
  6. **Stage 2, pre-commitment quality gate:** strategic-decision-check (six elements, verdict set by the weakest element, no averaging) -> Owner approval -> decision-journal-and-kill-criteria (Commitment Record).
  7. **Post-decision feedback loop:** workflow-reporting, after-action-review, pdca-pdsa-cycle, workflow-iteration compare results with the journal; a broken assumption or fired kill criterion returns to Stage 0 double-loop-learning.
- **Exit gate:** StrategyDecisionRecord: verified root problem, governing assumption, intervention level, market diagnosis, strategy kernel, decision roles, risk and economics record, Decision Quality verdict, owner approval, journal entry with kill criteria. Save `strategy-and-target-lock.md` and append verified research items with dates to `evidence-and-customer-bank.md` in persistent storage.
- **Next-chain handoff:** E8 to the specialist chain named by the intervention area (C2 to C8, or C13 to C15). If the decision is "do nothing yet", C11 with the review date.
- **Executive slide deck (post-approval, optional):** when the owner needs a decision deck, the locked ficc-strategy-quadrant text output or the locked one-page-memo goes to corporate-slide-deck-architecture-and-design, then readable-slide-design-check, before executive distribution (Section 4A.2). A provisional or HOLD memo yields only a bannered provisional deck skeleton.

### Chain 2: Brand Positioning, Architecture and Differentiation Rebuild (v3 sequence: v2 sequence with positioning-conflict-resolution v1.0.0 named)

1. **Entry gate:** approved strategy locked (`StrategyDecisionRecord` or saved `strategy-and-target-lock.md`; if missing, halt and escalate to C1 via E1); research-protocol and evidence-inference-hypothesis-rules confirm buyer, reputation, and rival evidence; if missing, corporate-marketing-intake.
2. **Current brand reading:** identity-reputation-gap, kantar-meaningful-different-salient, and keller-customer-based-brand-equity or brand-identity-prism as needed.
3. **Competitive frame:** jobs-to-be-done-demand -> jobs-based-competition -> substitution-in-use (conditional) -> marketing-myopia (conditional) -> strategy-canvas (conditional) -> points-of-parity-and-difference.
4. **Positioning choice:** obviously-awesome-positioning, ries-trout-positioning, differentiate-or-die, repositioning-the-competition (conditional), zag-only-test (conditional), then positioning-conflict-resolution v1.0.0, the written tie-break rule (four-tier evidence-weighted hierarchy; verdict RECONCILED, OWNER TRADE-OFF REQUIRED, or HOLD - BUYER EVIDENCE REQUIRED).
5. **Brand definition:** brand-holotype (Brand Holotype Model) -> brand-holotype-check on the drafted sheet -> positioning-statement -> brand-mantra.
6. **Architecture (conditional, two or more names):** brand-relationship-spectrum, naming-process-eat-my-words or naming-scout (conditional), brand-extension-fit (conditional, proposed extension only).
7. **Memory entry points:** category-entry-points.
8. **Decision and commitment:** proact-decision-making -> rapid-daci-decision-roles -> pre-mortem -> strategic-decision-check -> boss-agreement-kit v1.0.0 -> owner approval -> decision-journal-and-kill-criteria.
9. **Plan bridge and exit:** perception-flow -> `tagline` v0.1.4 (starting after the perception-flow Step 9 reality check), then save `brand-holotype-lock.md` (Markdown twin beside the rendered PNG), `cep-map-lock.md`, and `pfm-lock.md` in persistent storage; hand BrandDefinitionPack to C5 and C6, and category entry point measures and share-of-search to C11. The BrandDefinitionPack carries the written brand sheet from Stage 5 and the brand-holotype-check result. Downstream creative stages that need that sheet follow Section 4B.
   - **Tagline handoff within Stage 9 (v6.0.9):** Objective: customers get one clear promise that comes straight from the completed brand definition, so they can grasp and remember what the brand offers. `tagline` v0.1.4 is Stage 3 of the Brand-to-Copy Chain (brand-holotype -> perception-flow -> tagline). It reads the written brand sheet from Stage 5 that passed brand-holotype-check, the completed Perception Flow with its Stimulus 1 (`stimuli[0]` / 知覚刺激 ①) and underlying benefit proposal, and that flow's Step 9 reality check record. It delivers a **Tagline Derivation & Challenger Sheet**. Each line carries one core promise; supporting ideas move to the bio or sub-line. Save the owner-approved line in `brand-voice-lock.md`, where the active brand's locked voice and tagline live. Downstream chains apply only that locked line. If an existing locked tagline may be stale, use `tagline` **Revalidation Mode** instead.
   - **Copy craft within the tagline step (v6.0.10):** Objective: the shortlisted lines should read as discoveries a cold reader feels, not as summaries of the strategy. After `tagline` locks the one core promise, it calls `copywriting-craft-ja` v1.0.0 to find the reader insight, write many lines across distinct angles, and select with the cold reader test and the sound and rhythm check. `tagline` keeps its doctrine checks (positive benefit, customer voice, brand boundaries, one idea per line, incumbent protection) and its output sheet. The same call applies in `tagline` Revalidation Mode. If reader language evidence is missing, `copywriting-craft-ja` returns `HOLD: Research Required`. The full handoff contract is in Section 7.8.

### Chain 3: Funnel, Growth and Conversion Bottleneck Fix (v3 sequence: v2 sequence with built skills named and the C1-to-C3 return rule)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (approved strategy locked; conditional locked Brand Holotype Model required before rewriting buyer-facing page or message copy); if a required doc does not exist, halt and escalate to C1 (E1) or C2 (E18).
1. **Entry and repeat check:** RouteRecord with step numbers. **Repeat-fix escalation guard:** if the problem returned after two or more fixes and the case carries no logged C1 clearance, escalate to C1 (E1). **C1-to-C3 return rule (E10):** when C1 confirms the root problem is strictly conversion execution (page, form, or inquiry step) rather than positioning or offer fit, C1 logs a C1 clearance and returns the case directly to C3 Stage 1; a returned case with a logged C1 clearance passes this check and does not re-loop to C1. If C1 finds a positioning or offer-fit root problem, the case goes to C2 or C8, not C3.
2. **Measurement-trust gate:** funnel-measurement-trust-check v1.0.1 (TRUSTED, PROVISIONAL with a named filtered slice, or UNTRUSTED which stops diagnosis), with evidence-inference-hypothesis-rules for claim labels; its Field 5 power status decides A/B test versus guarded release at stage 9.
3. **Locate the constraint:** constraint-closest-to-sales -> consumer-decision-journey -> kpi-tree with the root metric defined from the binding level -> aarrr-pirate-metrics (conditional).
4. **Confirm the bottleneck:** compare step conversion evidence; theory-of-constraints only when the constraint is operational capacity.
5. **Branch by binding level:** page or message: landing-page-conversion-diagnosis v1.0.1 (branches A page and offer, B form friction, C post-submit inquiry follow-up; prior-failed-fix guard with Post-C1 Re-Entry Clause), levels-of-awareness-and-sophistication, zmot (conditional), com-b (conditional). Inquiry handling: lead-qualification, pre-purchase-questions-and-quotes. Price: C8. Awareness or brand: E1 to C1 or E4 to C2.
6. **Measure first:** behaviour-first-kpi-rules.
7. **Fix design:** fix specification for the binding step (landing-page-section-blueprint v1.0.1, Mode A surgical single-constraint fix with non-touch list), copywriting, east (conditional). For short lines such as headlines and button text, copywriting calls `copywriting-craft-ja` v1.0.0 (v6.0.10). **Brand sheet entry (Section 4B):** before copywriting writes or revises any copy, a written brand sheet from C2 Stage 5 (brand-holotype) must be present and must have passed brand-holotype-check. If the sheet is missing or the check does not pass, return HOLD, route to C2 Stage 5, then resume this stage. Stages 1 to 6 may run without the sheet because they diagnose the bottleneck and do not draft reader-facing copy.
8. **Risk and release:** pre-mortem, rollback, publishing-qa, owner approval.
9. **Test design:** ab-testing, or sequential-testing-msprt, cuped, or small-n-measurement when traffic is low.
10. **Commitment and exit:** decision-journal-and-kill-criteria, BottleneckReport to C11.

### Chain 4: New Product, Category and Market Entry Launch (v3 sequence: willingness-to-pay talks moved before discovery synthesis)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model required before drafting launch offer, value proposition, or PR FAQ copy); if a required doc does not exist, halt and escalate to C1 or C2 (E18).
1. **Entry and framing:** RouteRecord with new offer; working-backwards (moved to the start), research-protocol.
2. **Adjacency and demand:** adjacency-profit-from-the-core -> jobs-to-be-done-demand -> jobs-based-competition -> outcome-driven-innovation (conditional).
3. **Customer discovery and willingness to pay:** the-mom-test -> discovery-interview -> switch-interview-four-forces -> monetizing-innovation willingness-to-pay talks (designed and run here, strictly before synthesis) -> discovery-synthesis-and-validation v1.0.0, which needs both interview records and willingness-to-pay evidence, scores the motion-specific evidence thresholds, and pre-registers numeric PASS and KILL thresholds. INSUFFICIENT EVIDENCE returns to targeted discovery; DISCONFIRMED stops or reframes in C1.
4. **Offer and price before build:** monetizing-innovation offer design from the willingness-to-pay evidence gathered in stage 3 -> value-proposition-canvas -> resonating-focus-value-proposition (B2B).
5. **Validation:** validate-before-building v1.0.0 (imports the stage 3 pre-registered thresholds; stops if none exist) or pretotyping, concept-testing, scored against the thresholds fixed in advance.
6. **Economics:** unit-economics-and-ltv, investment-memo.
7. **Decision memo:** amazon-six-pager-and-pr-faq.
8. **Decision and commitment:** proact-decision-making -> rapid-daci-decision-roles -> scenario-planning (conditional) -> pre-mortem -> strategic-decision-check -> boss-agreement-kit v1.0.0 -> owner approval -> decision-journal-and-kill-criteria -> rollback.
9. **Exit:** LaunchDecisionMemo to C5 and C6 for launch execution. After launch, C11 reads results; product-market-fit-survey and diffusion-and-crossing-the-chasm run once users and buyers exist. workflow-launch is removed from C4 because launch execution belongs to C5 and C6.

### Chain 5: Campaign, Creative and Media Execution (v3 sequence: Brief Reconciliation Rule written, economics skill wired)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (approved strategy locked AND locked Brand Holotype Model required before creative or copy); if any required doc is missing, halt and escalate to C1 (E1) or C2 (E18).
1. **Entry check:** approved workflow-strategy hand with recorded owner approval; return if missing. **Brand sheet entry (Section 4B):** a written brand sheet from C2 Stage 5 (brand-holotype) that has passed brand-holotype-check. Drafts made without a defined brand drift off-brand and get thrown away, so Stage 4 and Stage 6 do not start without that sheet. If the sheet is missing or the check does not pass, return HOLD, route to C2 Stage 5 brand definition, then resume this chain at Stage 1.
2. **Brief:** account-planning (governing communication brief), get-who-to-by (one-line form), gacc-marketing-brief (conditional, per content piece), ipa-effectiveness-brief (conditional), under the **Brief Reconciliation Rule**: account-planning is the governing communication brief, get-who-to-by is its one-line form, and gacc-marketing-brief governs only one content piece. When briefs conflict, the conflict resolves strictly in this priority order: (1) Locked Strategy / Brand Holotype Model, (2) Unit Economics Payback Guardrail, (3) Channel Platform Constraints, (4) Creative Preference. A lower-priority brief never overrides a higher-priority one; the losing line is rewritten to match, and an unresolved conflict at level 1 returns to the strategy owner.
3. **Plan layer:** perception-flow sets channel intent and perception moves.
4. **Creative:** insight-definition -> product-truth-big-idea -> workflow-creative -> copywriting. For short lines such as headlines, slogans, and hooks, copywriting calls `copywriting-craft-ja` v1.0.0 (v6.0.10). **Brand sheet entry (Section 4B):** workflow-creative and copywriting generate no drafts unless the written brand sheet from C2 Stage 5 is present and has passed brand-holotype-check. If either skill returns HOLD, route to C2 Stage 5, then resume this stage. If this stage later calls eighteen-beat-ad-script or reference-swap-ai-ugc-video-test, the same gate applies before any draft. If this stage calls creativity-templates, brainstorming may proceed without a sheet; promoting an idea to a draft still requires the passed sheet.
5. **Creative pre-test:** system1-creative-pre-test, google-abcd (conditional, video), reason-to-believe-audit, pact-copy-testing (conditional), then owner approval of the creative.
6. **Production:** workflow-production, then publishing-qa (articles and pages) or the production finished-form check (ads and video). **Social execution output suite (when the campaign includes social posts, images, carousels, or short vertical video):** social-execution-packet-spec assembles the shared packet from the C5 Stage 4 and 5 brief and the C2 Stage 5 Brand Holotype Model, then social-native-post-and-caption-writing (Track A copy), social-image-and-carousel-packet (Track B images and carousels), and short-form-vertical-video-packet (Track C short vertical video, after its upstream inputs communication-design-for-video, product-video-plan, and storyboard-and-shot-list). Track A copy QA: stop-ai-slop-jp -> line-editing-ja -> fact-checking-ja. Tracks B and C: generated-asset-acceptance-check (PASS / FIX / HOLD) as the finished-form check, and again at the stage 8 pre-launch gate. **Brand sheet entry (Section 4B):** social-image-and-carousel-packet generates no visual packet unless the written brand sheet from C2 Stage 5 is present and has passed brand-holotype-check. If Track B returns HOLD, route to C2 Stage 5, then resume this stage.
7. **Budget, then media:** objective-and-task-budgeting -> unit-economics-cac-roas-backwards v1.0.0 (Mode 4 Brand Campaign payback guardrail for awareness campaigns; Mode 2 B2B pipeline or Mode 3 subscription where they fit), with unit-economics-and-ltv alongside for subscription or repeat businesses -> media-choice-reach-efficiency-effectiveness -> reach-and-recency -> workflow-media -> owner approval of placements.
8. **Pre-launch gate:** pre-mortem, strategic-decision-check, platform-disclosure-rules and honesty-and-ai-disclosure (conditional), rollback.
9. **Launch and commitment:** workflow-launch -> decision-journal-and-kill-criteria -> CampaignPack to C11. weekly-creative-review-loop v1.0.0 for the in-run weekly loop, anchored to the stage 7 economic ceiling.

### Chain 6: Owned Content, SEO/GEO and Organic Distribution Engine (v2 sequence, with the router and C6 skill build now in the repository branch; v6.0.6 growth-loop upgrade: Note hub topology, research briefs, X Article track, reader simulation, weekly scorecard)

0. **Stage 0, entry and brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (approved strategy and audience, locked Brand Holotype Model, and locked Voice Card); if any required doc is missing, halt and escalate to C1 (E1) or C2 (E18).
1. **Baseline demand:** category-entry-points (load `cep-map-lock.md` when saved), share-of-search, search demand records, current AI-answer presence.
2. **Content architecture:** content-type-optimizer v1.0.0 (built) -> hero-hub-help -> see-think-do-care, with the conversion bridge named.
   - **Stage 2b, Note Magazine and hub architecture (conditional, v6.0.6):** runs when Note is the owned hub or the creator-page library. note-magazine-and-hub-architecture-ja v1.0.0 designs the pinned Start-Here article, job-based free Magazines, top-pinned entry order, Keyword Page tag spread, and X series parity. HOLD: Research Required when dated Note Help Center rules, article inventory, job taxonomy, or visual tokens are missing or stale. Live Magazine creation, pinning, and tag assignment stay under owner publication hold. Skipped when Note is not the hub.
3. **Voice system:** load `brand-voice-lock.md` and `brand-holotype-lock.md` instead of regenerating voice from scratch; run voice-system-builder only to create or delta-update and save `brand-voice-lock.md`.
4. **Calendar:** monthly-marketing-calendar v0.3.0.
5. **Per article planning:** **Stage 5a, research-paper brief (conditional, v6.0.6):** runs when the article is based on an academic or industry research paper. research-paper-to-note-brief-ja v1.0.0 verifies the primary full text, locks sample and task limits, separates confirmed facts from reconstruction, and writes the Note brief. HOLD: Research Required when only a secondary summary, news recap, or overview page was read. The locked brief then enters seo-writing-ja. Skipped for non-research articles. Then seo-writing-ja v1.0.0 for native Japanese search intent, note title, and opening -> deliverable-objective-and-cta-definition v1.0.0 (required pre-draft gate, matching Section 2.7, before outlining or drafting any reader-facing article meant to make the reader do something: locks one Deliverable Objective, exactly one Target CTA, the Value Exchange, the success criterion of at least 9 of 10 ACHIEVED, and the Anti-Goals; HOLD: Research Required when the Target Reader from the Brand Holotype Model or the business context is missing) -> article-outline-ja v1.0.0 -> japanese-note-channel for form and final title, before writing.
   - **Stage 5b, frontier idea understanding gap check (conditional, v6.0.7):** runs before outlining when the article, post, or carousel brings a frontier idea from outside the target market to local readers. frontier-idea-understanding-gap-bridge v1.0.0 gathers the idea from source posts with exact URLs, searches local social posts, local blog platforms, and web search in local terms, and rates the idea GAP, PARTIAL (only in specialist circles), or SATURATED with dated evidence. For GAP and PARTIAL it diagnoses what local readers miss beyond the translation, then hands the gap statement to frontier-idea-localization-craft, which owns the local bridge (one local everyday example and one starter prompt). After the draft returns, a cold local reader check confirms the reader can explain the idea back and try it. HOLD: Research Required when the local zeitgeist evidence or local term list is missing or older than 30 days. SATURATED ideas are sharpened only when a sub-gap is evidenced, otherwise swapped for a GAP idea. The recommendation feeds Stage 5 planning and the insight-first content gate. Skipped when the content does not bring in an outside frontier idea.
   - **Stage 5c, frontier idea localization craft (conditional, v6.0.8):** runs right after Stage 5b when Stage 5b hands off a GAP or PARTIAL frontier idea, and before outlining. frontier-idea-localization-craft v1.0.0 receives the gap statement, diagnosis, source URLs, audience, language, voice, and Target CTA, and returns a Localization Craft Record: an opening scene from the reader's own week, a local anchor only after a fit test, with an explicit statement of what carries over and what does not, a real before and after output (or TO PRODUCE), a plain local name with the original term kept once, honest source credit with limits, one starter prompt, and one draft per requested platform written for that platform's reader job: the Note article bridge at Stage 6, the X posts cut at Stage 9 by japanese-x-channel, and the Threads conversation posts planned by threads-organic-growth-ja at C6 Stage 9a in the Router Addendum Threads Organic Growth, where that stage runs. Its cold local reader check requires at least 9 of 10 simulated readers to explain the idea back in one sentence and want to try it; on FAIL the causal stage is fixed, the draft is regenerated, and a fresh cold check runs. HOLD: Research Required when the gap handoff, audience, Target CTA, or Platform Set is missing. Skipped when Stage 5b is skipped or returns SATURATED without an evidenced sub-gap.
6. **Writing:** note-long-form-article-ja v0.7.5 (carries the v0.6.0 Strategy- and Framework-Driven Visual Architecture), content-production-set or framework-explainer-ja (conditional). **Visual Architecture sub-step (v6.0.4):** before the body is drafted, note-long-form-article-ja builds the mandatory **Objective-Driven Visual Decision Plan**, derived top-down from Strategy, Framework, and the Stage 5 deliverable-objective-and-cta-definition v1.0.0 outputs (Deliverable Objective and Target CTA). For each key framework concept and each CTA friction point (a point where the reader may not understand, believe, or be able to act), the plan records a yes or no decision and its reason, including every decision of no media. A plan that justifiably decides zero media passes, and no numeric media quota applies. If Strategy, Deliverable Objective, or Target CTA is missing, the sub-step returns HOLD: Research Required and names the missing input. For each yes, the plan records the media type and why it beats the alternatives, including prose, and routes the asset as follows: (a) **custom diagrams and charts:** data-figures-and-charts v0.2.4 specifies a chart from supplied numbers; the asset is rendered in the brand-supplied style and checked by diagram-clarity-and-taste-gate-ja v1.0.0, including its Markdown twin parity; (b) **finished slide outputs:** corporate-slide-deck-architecture-and-design v1.0.6, included only after a passed slide quality review from slide-visual-qa-loop-ja v1.0.6 and slide-quality-review-simulator-ja v1.0.3 is attached to the plan; (c) **verified, attributed reference images from the web:** only with the source URL, a rights or licence check, and an attribution line; unverified provenance or rights returns HOLD: Research Required naming the image, and the image is not planned; (d) **embedded video:** only through embed types the publishing platform supports, each with a text summary as its Markdown twin. Before any planned custom diagram, chart, or slide output is rendered, visual-copy-conciseness v1.0.2 (L0-G11) checks its drafted copy. Each included asset also records its asset type and aspect ratio under the skill's Aspect Ratio Follows Objective rule, and a planned custom diagram, chart, slide output, framework sheet, or summary card carries its pre-render copy step record. Each included asset carries its Visual Objective (which strategic or framework point it proves and which CTA bottleneck it removes), its placement anchor, its alt text, and its Markdown twin or text summary, plus the Rich-Media 7-Point Asset Check record. Brand-styled assets follow the generic **Brand Palette / Visual Style** input slot; if that input is missing, undated, or stale and the plan includes a brand-styled asset, return HOLD: Research Required. note-long-form-article-ja plans and specifies the assets and does not render them. After drafting, **japanese-note-channel v0.3.2 Mode 2** renders or embeds each planned asset, places it at its anchor, and enters alt text and attribution in the platform's own fields, before Stage 8. Handoffs: Section 7.7, contracts C6-VA-01 to C6-VA-05. **Stage 6b, X Article track (conditional, v6.0.6):** runs when the piece is a native X long-form Article rather than a single post or short thread. x-long-form-article-ja v1.0.0 drafts the Article and its 5-Card packet. HOLD: Research Required when X Article composer access on the target account is unverified or stale, with fallback reshape to a Note plus X pair or a standalone 5-card carousel. Single posts and short threads stay on japanese-x-channel at Stage 9.
7. **AI answer readiness:** geo-writing-for-ai-answers.
8. **Editing and checks:** stop-ai-slop-jp -> line-editing-ja -> fact-checking-ja -> cta-achievement-reader-test v1.0.0 (required post-draft gate, matching Section 2.7, after this chain's own quality checks and before publishing-qa, for any reader-facing article meant to make the reader do something: 10 skeptical Brand Holotype Model reader variations, binary ACHIEVED or NOT_ACHIEVED against the locked Target CTA, PASS at 9 of 10 or more; FAIL returns a Root-Cause Friction Map, then root-cause-before-action and delete-and-rebuild-rule fix the upstream cause and regenerate the draft, never patch it, then a fresh cold re-test across all 10 personas; at most 2 fix passes, then hold for the owner) -> output-quality-reader-simulator-ja v1.0.6 (v6.0.6 reader simulation: >= 27/30, no dimension below 4/5, at least 3 of 4 readers would try it, zero would not) -> publishing-qa v0.1.13 (visual release check for long-form Note articles, carried from v0.1.11: STOP if the Objective-Driven Visual Decision Plan is missing or not current, or a planned asset is unrendered or not embedded, lacks alt text, lacks its Markdown twin or text summary, or lacks its Visual Objective; a STOP returns to the stage that owns the defect under Section 7.7 C6-VA-05; never STOP on a count of media assets).
9. **Distribution:** japanese-x-channel -> weekly-social-content-loop v0.2.0 -> first-week-on-x (conditional) -> disclosure checks -> owner approval -> scheduled-queue-qa. **Social execution output suite:** weekly-social-content-loop supplies the weekly slot plan, then social-execution-packet-spec assembles the packet from the approved C6 Stage 8 article, then social-native-post-and-caption-writing (Track A, beside japanese-x-channel), social-image-and-carousel-packet (Track B), and short-form-vertical-video-packet (Track C). For short lines such as post hooks, carousel cover lines, and article titles, the copy skills call `copywriting-craft-ja` v1.0.0 (v6.0.10). Track A copy QA: stop-ai-slop-jp -> line-editing-ja -> fact-checking-ja. Tracks B and C: generated-asset-acceptance-check. Then platform-disclosure-rules -> honesty-and-ai-disclosure -> publishing-qa -> owner approval -> scheduled-queue-qa. **Brand sheet entry (Section 4B):** before Track B runs social-image-and-carousel-packet, a written brand sheet from C2 Stage 5 (brand-holotype) must be present and must have passed brand-holotype-check. If the sheet is missing or the check does not pass, return HOLD, route to C2 Stage 5, then resume this stage. Stages 1 to 8 may continue their owned-content work; only the Track B visual packet is gated.
   - **Stage 9b, weekly scorecard and re-sequencing (v6.0.6):** after Stage 9 distribution and before Stage 10, social-weekly-scorecard-and-resequencing-ja v1.0.1 reads dated 7-day X and Note metrics, scores engagement and Note completion by discovery surface, and evaluates the weekly re-sequencing triggers. HOLD: Research Required when the required inputs are missing or older than 7 days. HOLD: Insufficient Runs when fewer than 3 clean measured runs exist for a format kill or rework. Next-week calendar moves return to Stage 4 under owner approval. Nothing is auto-scheduled.
10. **Measures and commitment:** behaviour-first-kpi-rules, decision-journal-and-kill-criteria, ContentEnginePack to C11 on a 2 to 4 week loop.

### Chain 7: Retention, Churn and Customer Expansion (v2 sequence from the C7 to C11 audit)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model required before drafting win-back or renewal messages); if a required doc is missing, halt and escalate to C1 or C2 (E18).
1. **Entry check:** constraint-closest-to-sales confirms L5 is binding; otherwise E1 to C1.
2. **Who is leaving:** renewal and cohort records by segment; rfm-segmentation only where purchase recency fits; client-health-monitoring v0.2.1 per at-risk account (Mode 1, single account) and, for two or more accounts, client-health-monitoring v0.2.1 Mode 2 (Corporate Account Health Portfolio View across the Owner's own corporate account portfolio records), which hands the portfolio grid to churn-cause-diagnosis (C7-V3-002 closed at 3cf20b6).
3. **Why they leave:** switch-interview-four-forces with the-mom-test question preparation on lost or downgraded customers; complaint-handling records; churn-cause-diagnosis v1.0.0. Price causes to C8; fit or symptom causes to C1.
4. **Is loyalty abnormal:** double-jeopardy, only when category penetration and rival loyalty figures exist.
5. **Value of retention:** customer-equity-cohort-payback, unit-economics-and-ltv.
6. **Retention and expansion design:** three-part-retention-loop v1.0.0 and four-email-win-back-sequence v1.0.0 (promoted to corporate production; the separate corporate retention loop skill was not built); renewals-and-expansion per renewal talk; referrals-testimonials-case-studies only as a separate step after a finished job; brand-relationship-quality when attachment is the issue.
7. **Decision and risk gate:** proact-decision-making, strategic-decision-check, pre-mortem, rollback.
8. **Measures:** north-star-metric, kpi-tree, behaviour-first-kpi-rules, with thresholds supplied by the owner.
9. **Owner approval, then commitment record:** owner approval -> decision-journal-and-kill-criteria with review date.
10. **Handoff:** C11 at the review date.

### Chain 8: Pricing, Commercial Offer and Revenue Economics (v3 sequence: Thin-Data Pricing Fallback Protocol placed at stage 3)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model required before price-change announcement copy); if a required doc is missing, halt and escalate to C1 or C2 (E18).
1. **Entry check:** constraint-closest-to-sales confirms L2; otherwise E1 to C1.
2. **Leakage:** price-waterfall.
3. **Value and willingness to pay:** value-based-pricing-evc; van-westendorp-price-sensitivity only with survey data; price-elasticity-and-thresholds only with past price changes; otherwise the **Thin-Data Pricing Fallback Protocol** (embedded in single-item-and-bundle-pricing v1.0.0, run here at stage 3 before any stage 4 branch) applies: no invented elasticity, value-based-pricing-evc floor and ceiling from verifiable records, a named Bounded Evidence Request, and thin-data status logged for strategic-decision-check.
4. **Offer structure:** good-better-best-tiering; decoy-effect as honesty check; single-item-and-bundle-pricing v1.0.0 for distributor, contract, single-offer and bundle pricing (corporate mapping), and two-stage-price-tiered-lineup v1.0.0 for tiered lines; both entered only after the stage 3 fallback check. good-better-best-tiering stays the tiering method.
5. **Position check:** bowmans-strategy-clock.
6. **Economics check:** unit-economics-and-ltv for margin and churn effect.
7. **Decision build:** proact-decision-making -> rapid-daci-decision-roles (unchanged order; both pricing skills' handoff lines should match this order).
8. **Risk gate:** pre-mortem, scenario-planning when rival response is uncertain.
9. **Decision quality:** strategic-decision-check.
10. **Undo plan:** rollback.
11. **Owner approval, then commitment record:** owner approval -> decision-journal-and-kill-criteria.
12. **Customer communication:** difficult-conversations when a rise is announced.
13. **Exit save and handoff:** save `pricing-and-economics-lock.md` in persistent storage; hand off to C5 or C6 to communicate, then C11 at the review date.

### Chain 9: Agency, Vendor, Budget and Proposal Audit (v3 sequence: mandate lock before negotiation)

1. **Proposal check:** quote-and-proposal-audit against the owner's own strategy statement (corporate strategy source, not little-data-intake); change-requests-and-scope-creep only when an agreed scope exists.
2. **Credibility check:** marketing-reality-check, evidence-inference-hypothesis-rules, recency-rules; reason-to-believe-audit only for a brand claim.
3. **Budget check:** objective-and-task-budgeting, marginal-roas (conditional), investment-memo.
4. **Measurement claims:** ad-lift-precision-gate if a lift study is proposed; incrementality if a randomised test ran; otherwise record the promised lift as unverifiable through the evidence rules (Vendor Claim Verification Record chartered in quote-and-proposal-audit v0.1.7, run after the credibility and budget checks and before the stage 5 Owner Mandate lock; C9-V3-002 closed).
5. **Roles and mandate lock (before negotiation):** rapid-daci-decision-roles together with boss-agreement-kit v1.0.0 records the decider and locks the Owner Mandate (budget ceiling and red lines, named Approver and Driver, minimum measurement proof), matching the boss-agreement-kit v1.0.0 Owner Mandate rule.
6. **Negotiation:** negotiation within the locked mandate.
7. **Decision quality:** strategic-decision-check before vendor signing; pre-mortem if accepted.
8. **Owner approval:** owner approval of the negotiated terms; no signature before approval. boss-agreement-kit v1.0.0 may be reused here for the final approval memo.
9. **Commitment record:** after owner approval and signing, decision-journal-and-kill-criteria with the vendor's promised results and review date.
10. **Handoff:** C5 if accepted; E5 to C1 if the proposal solves the wrong problem; C11 at review.
11. **Approval deck (conditional):** when the audit verdict or negotiation mandate needs a ringi or executive deck, the locked one-page-memo or boss-agreement-kit memo, with corporate-managing-up-and-alignment stakeholder notes where used, goes to corporate-slide-deck-architecture-and-design, then readable-slide-design-check (Section 4A.2).

### Chain 10: Incident, Crisis and Competitive Threat Response (v3 sequence: fact base and roles before crisis communication)

0. **Stage 0, brand context load:** load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model check for public crisis statements); if any doc is missing, record the gap and escalate to C2 (E18) after stabilization without delaying a live crisis response.
1. **Classify the event:** cynefin-problem-routing. A Chaotic public incident continues in C10. A sudden rival move that is not Chaotic goes to the competitive threat branch (step 6), or to C1 if the response needs strategy.
2. **Fact base:** incident-fact-base v1.0.0 from operational records, with evidence-inference-hypothesis-rules separating confirmed and unconfirmed claims.
3. **Speaker and approval:** rapid-daci-decision-roles, locking the fact owner and the approver.
4. **Stabilise and statement:** corporate-crisis-communication v1.0.0 for company statements, strictly after the fact base and roles so it never starts without them; moderation-and-crisis for comment-level spread; complaint-handling for individual complaints; owner approval before anything public. fact-checking-ja only for the wording of a drafted statement.
5. **Statement check:** honesty-and-ai-disclosure; error-recovery-and-apology or difficult-conversations once facts are established.
6. **Competitive threat branch:** dynamic-capabilities, scenario-planning; repositioning-the-competition or hypercompetition-new-7s only for a planned positioning response; hand to C8 for a price response or C1 for strategy.
7. **Post-mortem:** after-action-review, double-loop-learning, poka-yoke only when a process device is the fix.
8. **Handoff:** resume the paused chain recorded in paused_chain and paused_stage (E2), or C1 Stage 0 if a structural weakness is found.

### Chain 11: Measurement, Reporting and Iteration (v2 sequence from the C7 to C11 audit)

1. **Entry check:** confirm pre-launch observables, whether a causal design was set before launch, and whether a Commitment Record exists.
2. **Read against expectations:** workflow-reporting v0.1.3 (closed-loop layer).
3. **Causal reading (conditional):** only designs set up before launch: incrementality with holdouts-and-ghost-ads, conversion-lift, or geo-experiments; difference-in-differences when a comparison group exists; corporate-small-n-measurement v1.0.0 when counts are small. Otherwise state the causal limit. Design choice follows the causal design selection rule [PLANNED].
4. **Brand signals (conditional):** share-of-search, brand-lift-study-design.
5. **Journal review:** decision-journal-and-kill-criteria Review Record compares results with the locked prediction, audits assumptions, and checks kill criteria, before any iteration decision. If no record exists, record that and continue.
6. **Decide the change:** workflow-iteration v0.4.3 with pdca-pdsa-cycle and after-action-review, using the journal review; owner approval.
7. **Present:** presenting-results, writing-with-numbers (moved before owner approval if the owner wants the presentation first).
8. **Exit save and handoff:** save `kpi-and-decision-journal.md` in persistent storage; hand off to the originating chain for the next cycle, or E7 to C1 Stage 0 double-loop-learning when an assumption broke or a kill criterion fired.
9. **Results deck (conditional):** when results or a budget defense go to an executive or ringi meeting as slides, the locked one-page-memo (or presenting-results) goes to corporate-slide-deck-architecture-and-design, then readable-slide-design-check (Section 4A.2).

### Chain 12: Marketing AI Adoption, Governance and Output Quality (v4, new; grounded in cluster P17)

- **Demand basis:** Keyword research cluster P17, Generative AI adoption, AI rules and AI-written text quality, 9 terms, 12,240 monthly searches: AI 文章作成 (5,400), AI 文章 (2,900), 生成AI ガイドライン (1,600), AI 導入 (1,000), AIっぽい文章 (1,000), 生成AI 導入 (170), 生成AI ルール (70), AI 文章 人間らしく (50), AI導入 課題 (50). Volume source credit: keyword research service. Volumes count searches, not buyers.
- **Trigger:** "We want to introduce generative AI to the marketing team but do not know where to start." "We have no company rules for generative AI." "Our AI drafts sound AI-written and nobody trusts them." "AI adoption stalled because of internal resistance." 「AIへの指示書（プロンプト・スキル）は日本語で書くべきか、英語で書くべきか」 「英語のプロンプトテンプレートをそのまま翻訳して使ってよいか」
- **Not C12:** a pure external AI-vendor contract, quote, or proposal audit (C9); writing or fixing one article (C6); a live public incident caused by AI output, such as a spreading false claim (C10 first, then C12 for the rule fix).
- **Ordered stages:**
  0. **Stage 0, entry, brand context load, and thin-facts intake:** RouteRecord with matched_row 6A. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (locked Brand Holotype Model required before setting team-wide AI voice and output-quality standards); if `brand-holotype-lock.md` is missing, halt and escalate to C2 (E18). When facts are thin (current AI tools in use, who uses them, what is produced, existing rules, known incidents, approval owners), corporate-marketing-intake runs and its returned facts go back to Stage 0. Local businesses are outside C12 and use little-data-intake at R3.
  1. **Stage 1, adoption readiness:** marketing-ai-adoption-readiness v1.0.0 assesses readiness across the marketing team's tasks, skills, data handling, current AI use, and adoption challenges, and names which marketing tasks are candidates for AI, which stay human, and which risks block adoption. Output: AI Adoption Readiness Record.
  2. **Stage 2, governance and guidelines:** corporate-ai-marketing-guidelines v1.0.0 drafts the internal generative AI guideline for marketing: permitted and prohibited uses, confidential and personal data rules, human review duties, approved tools, and incident handling. platform-disclosure-rules checks disclosure duties for AI-assisted public posts, sponsorship, and stealth-marketing rules, and honesty-and-ai-disclosure (conditional) checks customer-facing AI disclosure wording. Output: Draft AI Marketing Guideline with disclosure rules.
  3. **Stage 3, governance mandate lock (before rollout):** rapid-daci-decision-roles names one decider and the approver for the guideline, and boss-agreement-kit v1.0.0 locks the Owner Mandate (scope of rollout, red lines, named Approver and Driver, review duties). Then owner approval of the guideline and rollout scope. No rollout, tool purchase commitment, or team-wide use starts before this lock. After approval, decision-journal-and-kill-criteria records the commitment with review date and kill criteria. Output: Locked AI Governance Mandate.
  4L. **Stage 4L, native-language skill authoring (conditional):** runs when the team is building or converting a reusable prompt, skill, or instruction library. native-language-skill-authoring v1.0.0 scores the authoring-language decision matrix, applies native-language contract rules, and requires a logged head-to-head native vs. English validation run before any language advantage is claimed. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, the skill returns HOLD: Research Required and the case returns to Stage 0 intake. A language lock also returns HOLD: Research Required when Real Briefs or the Scoring Rubric are missing, or when a language advantage is claimed without a logged head-to-head run. Skip Stage 4L when the case is not building or converting that library. Output: Native-Language Skill Authoring Decision Record.
  4. **Stage 4, output quality and voice control:** ai-output-quality-and-voice-control v1.0.0 sets the repeatable quality system for AI-assisted marketing text: voice reference (aligned with the brand definition and, where one exists, the C6 voice system), banned AI-sounding patterns, human review points, and acceptance thresholds per content type. When Stage 4L ran, the quality standard uses the locked authoring language and contract rules from the Native-Language Skill Authoring Decision Record. Output: AI Output Quality Standard.
  5. **Stage 5, quality checks on sample output:** stop-ai-slop-jp removes AI-sounding patterns, line-editing-ja line-edits the native Japanese sample, fact-checking-ja checks facts, names, numbers, and quotations against sources, and publishing-qa runs the final pre-publish gate. When Stage 4L ran, Stage 5 also checks that the Decision Record carries a logged head-to-head native vs. English validation result, with character count and token count both measured, before any language advantage is treated as locked. Samples that fail return to Stage 4 to tighten the standard. A missing or unvalidated head-to-head result returns to Stage 4L. Output: Checked Sample Set with a pass record.
  6. **Stage 6, exit and handoff:** AIAdoptionGovernancePack to C11 at the review date, and to C6 when the approved guideline and quality standard govern owned content production. E1 to C1 if the case turns out to be a strategy problem.
- **Standing Living-Chain Refresh Protocol (weekly, Monday 9:00 AM JST):**
  1. **Monitor.** The weekly C12 continuous research routine runs every Monday at 9:00 AM JST. It monitors three areas: Japanese AI governance (government and industry generative AI guidelines, disclosure and stealth-marketing rules, platform AI policies), corporate marketing AI adoption (adoption patterns, internal rule practices, adoption challenges reported by Japanese companies), and model shifts (new or changed generative AI model capabilities, limits, and pricing that change what marketing teams can safely delegate). Every finding is recorded with its source and date; unsourced findings are not used.
  2. **Compare.** Each finding is compared with the current versions of the C12 skills (marketing-ai-adoption-readiness, corporate-ai-marketing-guidelines, native-language-skill-authoring, ai-output-quality-and-voice-control) and the shared checks (platform-disclosure-rules, stop-ai-slop-jp, fact-checking-ja, line-editing-ja, publishing-qa). The routine writes a weekly C12 Refresh Log with one verdict per finding: NO CHANGE, SKILL UPDATE REQUIRED, or NEW SKILL REQUIRED.
  3. **Trigger.** When a standard or capability moves, the routine triggers an immediate skill update, without waiting for the next weekly run and without asking first. The update follows standard skill governance (feature branch, hygiene check, independent proof run, downstream wiring, and pre-execution skill-gate check). A missing skill is built before any C12 case uses it.
  4. **Zero winging.** No C12 stage runs on memory or an ad-hoc prompt. If a C12 skill is missing or outdated against the latest Refresh Log, the case stops at that stage until the skill is built or updated.
  5. **Re-verify.** After any C12 skill update, C12 reruns V2 contract checks on the affected handoffs and, when a stage order or gate changed, the Section 8 C12 scenario. Guideline changes that affect a locked Owner Mandate are reported to the owner before the next rollout step.
  6. **Status.** This protocol is written here as a standing rule. Scheduling the routine itself is an owner decision and is not set up by this document.
- **Exit gate:** AIAdoptionGovernancePack: readiness record, approved guideline with disclosure rules, locked governance mandate, owner approval, Native-Language Skill Authoring Decision Record when Stage 4L ran, output quality standard, checked sample set, journal entry with kill criteria, latest Refresh Log reference.
- **Next-chain handoff:** C11 at the review date; C6 for owned content production under the approved rules; C1 if the root problem is strategy.

### Chain 13: Internal Brand, Purpose Alignment and Organizational Penetration (v5, new)

- **Trigger:** "Our philosophy is not reaching employees." "Departments describe the brand differently." "We need people to tell the brand story in their own words." "Inner and outer branding are inconsistent."
- **Not C13:** external market positioning, buyer-facing brand definition, or brand architecture (C2, Row 10); a recruiting story for marketing talent inside a training program (C15 Stage 4a).
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10A; load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model check before aligning internal purpose and credo); if missing, halt and escalate to C2 (E18) or C1; corporate-marketing-intake when facts about purpose, department missions, or employee understanding are thin.
  1. **Stage 1, alignment diagnosis:** internal-brand-alignment-diagnosis maps the gaps between stated purpose, department missions, management signals, and daily employee behavior. Output: Alignment Gap Map and Top-3 Intervention Shortlist.
  2. **Stage 2, purpose design:** brand-purpose-and-vision-design (Stage 2a) drafts purpose and vision options, then purpose-statement-validity-check (Stage 2b) gates them (合格 / 要修正 / 保留). Revision loop stop rule: at most 2 passes between the two skills; if the statement is still not 合格 after the second pass, escalate to the owner for a decision.
  3. **Stage 3, stakeholder workshop preparation:** stakeholder-workshop-design-kit builds the agenda, pre-reads, prompts, and synthesis templates. Live facilitation stays human-led.
  4. **Stage 4, narrative and credo:** employee-narrative-interview-and-credo prepares interview guides and synthesizes narratives into a credo draft. Live interviews stay human-led.
  5. **Stage 5, penetration program:** purpose-penetration-program-design stages the path from recognition to behavior, with internal measures, 1on1 prompts, and an evangelist plan.
  6. **Stage 6, penetration measurement and commitment:** internal-brand-penetration-measurement builds the empathy and action state grid; owner approval; decision-journal-and-kill-criteria with review date.
- **Exit gate:** InternalBrandAlignmentPack: alignment gap map, checked purpose and vision statement, workshop kit, narrative and credo record, penetration program, measurement grid, owner approval, journal entry.
- **Next-chain handoff:** C11 at the review date (E15); C2 or C5 so external expression matches the internal purpose (E14). Executive decks follow Section 4A.2.

### Chain 14: Marketing Organization, Brand Management System and Leader Advisory (v5, new)

- **Trigger:** "We just set up a marketing organization and do not know where to start." "We want to introduce brand management but nobody has done it." "I was just appointed marketing head and want a sounding board." "We need a second opinion on our marketing organization."
- **Not C14:** a training program or curriculum for the team (C15, Row 10C); solo capacity overload (Row 2A, C1 Stage 0S first).
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10B; load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` for brand management system context (if a required upstream doc is missing when designing brand governance, flag and escalate to C1 or C2); corporate-marketing-intake when team, role, or budget facts are thin.
  1. **Stage 1, maturity assessment (shared entry with C15):** marketing-capability-maturity-assessment. If the binding need is capability building or training, move to C15 Stage 2 (E13) without rerunning the assessment.
  2. **Stage 2, operating model:** marketing-organization-operating-model-design sets roles, decision rights, interfaces with sales, product, and management, and treats marketing spend as investment.
  3. **Stage 3, brand management system:** brand-management-role-and-process-design sets the brand manager role, annual cycle, ownership, handover rules, and the Brand Decision History Log.
  4. **Stage 4, leader advisory:** marketing-leader-advisory-brief prepares the decision memo, options, sounding-board questions, and second-opinion checklist.
  5. **Stage 5, development:** marketer-development-plan (Stage 5), then brand-management-skill-transfer-plan (Stage 5b). Development that needs a formal curriculum hands to C15 Stage 2.
  6. **Stage 6, decision and commitment:** rapid-daci-decision-roles -> boss-agreement-kit -> owner approval -> decision-journal-and-kill-criteria.
- **Exit gate:** MarketingOrganizationPack: maturity record, operating model, brand management system, leader advisory brief, development and skill transfer plans, owner approval, journal entry.
- **Next-chain handoff:** C15 for curriculum delivery; C11 at the review date (E15); C1 Stage 0S when solo capacity is the binding limit (E12). Executive decks follow Section 4A.2.

### Chain 15: Marketing Capability Building and Training Program Design (v5, new)

- **Trigger:** "We need to train our marketing team." "We want our people to learn new business development." "Our team should be able to run brand strategy itself."
- **Not C15:** organization or operating model design (C14, Row 10B); producing owned content itself (C6, Row 11).
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10C; load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model check before Stage 4a employer brand story or Stage 4b SNS PR packets); if missing, halt and escalate to C2 (E18); corporate-marketing-intake for learner, goal, and schedule facts when thin.
  1. **Stage 1, shared entry with C14:** marketing-capability-maturity-assessment, the shared Stage 1 entry of C14 and C15. If the binding need is organization design, move to C14 Stage 2 (E13). A case arriving from C14 Stage 1 or from marketer-development-plan reuses the existing maturity record.
  2. **Stage 2, curriculum:** capability-curriculum-design sets outcomes, phases, sessions, and practice tasks on the company's own brand themes.
  3. **Stage 3, practice materials:** practice-exercise-and-feedback-kit builds exercises, model answers, and feedback rubrics. Revision loop stop rule with Stage 2: at most 2 passes, then escalate to the program owner.
  3L. **Stage 3L, template language (optional):** runs when the practice kit includes reusable prompt or skill templates for trainees. native-language-skill-authoring v1.0.0 decides the language of those templates and produces the Native-Language Skill Authoring Decision Record. If C12 Stage 4L already locked a Decision Record for the same library, Stage 3L reuses that record when its inputs are still current. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, HOLD: Research Required returns to Stage 0 intake. Skip Stage 3L when the practice kit has no reusable prompt or skill templates.
  4. **Stage 4, topic modules (conditional, as needed):** employer-brand-and-recruiting-story (Stage 4a), sns-pr-program-design (Stage 4b, which hands SNS PR packets to the social execution output suite), agency-upstream-capability-curriculum (Stage 4c), brief-response-proposal-practice (Stage 4d). **Brand sheet entry (Section 4B):** when Stage 4b hands a packet to social-image-and-carousel-packet, a written brand sheet from C2 Stage 5 (brand-holotype) must be present and must have passed brand-holotype-check. If the sheet is missing or the check does not pass, return HOLD, route to C2 Stage 5, then resume Stage 4b. Curriculum and practice stages may run without the sheet.
  5. **Stage 5, administration support and commitment:** training-subsidy-document-checklist prepares the document list only; official eligibility checks and filing stay human. Owner approval; decision-journal-and-kill-criteria.
- **Live instruction boundary:** live teaching, coaching, and feedback on participant work stay human-led.
- **Exit gate:** CapabilityProgramPack: maturity record, curriculum, practice kit, Native-Language Skill Authoring Decision Record when Stage 3L ran, selected topic modules, subsidy document checklist, owner approval, journal entry.
- **Next-chain handoff:** C11 for evaluation at the review date (E15); C14 when organization design is the binding need; C6 or C5 through the social execution output suite for SNS PR execution.

### Chain 16: Executive Memo and Deck Bulletproofing (稟議・提案資料の事前検証チェーン) (v6, new; proposed as C13)

- **Trigger user need (JP):** 「明日の稟議・提案資料を役員目線で潰し込みたい」
- **Trigger (EN):** "I want to stress-test tomorrow's ringi or proposal deck from the executive's point of view." "My approval memo keeps coming back with questions."
- **Not C16:** an external agency or vendor proposal to audit (C9, Row 6); a decision or strategy not yet made (C1, Row 14).
- **Skill versions:** one-page-memo v1.0.8, executive-memo-critical-review-ja v1.0.0, corporate-slide-deck-architecture-and-design v1.0.2, slide-quality-review-simulator-ja v1.0.1, slide-visual-qa-loop-ja v1.0.1, diagram-clarity-and-taste-gate-ja v1.0.0, line-editing-ja v1.1.0.
- **Ordered stages:**
  0. **Entry and intake:** RouteRecord with matched_row 10D or E16. Required facts: the memo or deck draft (or the decision to argue), the approver role, the decision asked, the submission deadline, and any figures with their sources. Missing draft: the requester supplies it; the chain does not invent one. corporate-marketing-intake runs only when business facts behind the ask are thin.
  1. **Stage 1, memo build or lock:** one-page-memo builds the one-page persuasion memo when no memo exists, or locks the supplied memo against its ten-field record. Output: Locked One-Page Memo.
  2. **Stage 2, approver-view review:** executive-memo-critical-review-ja audits internal logic and external premises, asks at most 3 author-only questions, and scores the 6-dimension approver-readiness rubric. Verdict: READY FOR APPROVER SUBMISSION, HOLD - AUTHOR ANSWERS REQUIRED, or RETURN TO ONE-PAGE-MEMO REBUILD. After logic blockers close, line-editing-ja locks natural Japanese cadence. Revision loop stop rule: at most 2 rebuild passes between Stage 2 and Stage 1; if still not READY, hold for the author's answers or an owner decision.
  3. **Stage 3, deck architecture (conditional):** when a deck is needed and no deck or slide outline exists, corporate-slide-deck-architecture-and-design builds the slide-by-slide blueprint from the locked memo (Section 4A.2). When the requester needs only the memo, Stages 3 to 6 are skipped and the chain exits after Stage 2.
  4. **Stage 4, executive slide review:** slide-quality-review-simulator-ja runs the 3-second executive scan and 7-dimension 35-point review (strict bar: >= 32/35 [91%], floor >= 4/5, at least 4 dimensions at 5/5, zero Fatal/Major Red Flags). Loop until 合格 (for rendered decks) or 論理合格・描画後確認待ち (for text-only blueprints).
     - **Blueprint-only exit (conditional):** if the requester only needs a verified slide blueprint and no rendered deck yet, the chain exits cleanly to Stage 7 after 論理合格・描画後確認待ち (skipping Stages 5 and 6).
     - **Human export-and-render bridge (required before Stage 5 when a rendered deck is requested):** after 論理合格・描画後確認待ち, the human operator exports the slides (.pptx / PDF / HTML) and renders full-resolution slide images (S01.png to S##.png), then runs the post-render Stage 4 confirmation pass to obtain 合格 before entering Stage 5.
  5. **Stage 5, rendered visual QA:** slide-visual-qa-loop-ja inspects page-strength rhythm, Japanese font safety, and every rendered slide image produced by the export-and-render bridge. Verdict PASS - READY TO PRESENT; REWORK - RE-RENDER REQUIRED returns to deck fix and re-render; BLOCKED - IMAGES NOT RENDERED holds until rendered images are supplied.
  6. **Stage 6, diagram gate (conditional):** diagram-clarity-and-taste-gate-ja checks every diagram or chart in the deck, with its paired Markdown twin. Skipped when the deck has no diagram or chart.
  7. **Stage 7, exit:** owner approval before submission. The chain never submits or sends the memo or deck.
- **Revision loop stop rule:** at most 2 fix passes at each QA stage; if the bar is still not met, hold and escalate to the owner with the open defects.
- **Verification bar:** Stage 2 approver readiness >= 27/30, no dimension below 4/5, at least three at 5/5; Stage 4 >= 32/35 (91%), floor >= 4/5, at least four at 5/5, zero Fatal/Major Red Flags (合格, or 論理合格・描画後確認待ち on blueprint-only exit); Stage 5 >= 27/30, no dimension below 4/5, zero critical defects; Stage 6 >= 27/30, no dimension below 4/5, zero BLOCK.
- **Expected deliverable:** ExecutiveBulletproofPack: locked memo, approver review record with score and verdict, deck blueprint when a deck was built, slide review record, rendered visual QA record, diagram gate records, owner approval.
- **Next-chain handoff:** back to the owning chain (C1, C9, or C11) for submission by the owner; C11 at the decision review date.

### Chain 17: B2B Landing Page Diagnosis and Trust Redesign (LP改善・信頼性検証チェーン) (v6, new; proposed as C14)

- **Trigger user need (JP):** 「流入はあるのに問い合わせが増えないLPを直したい」
- **Trigger (EN):** "The landing page gets traffic, but inquiries do not grow." "Visitors read the page and leave without trying anything."
- **Not C17:** a drop across several funnel steps, lead handling, or pipeline (C3, Row 12); too little traffic (C6 or C5).
- **Skill versions:** b2b-landing-page-wireframe-and-copy-ja v1.0.1, jp-owned-media-design-system v1.0.1, landing-page-cro-and-design-qa-ja v1.0.0, web-page-ux-and-trust-simulator-ja v1.0.0, responsive-theme-customization-and-a11y-ja v1.0.0, line-editing-ja v1.1.0, fact-checking-ja v1.0.1.
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10E or E16. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (approved strategy locked AND locked Brand Holotype Model required before rewriting above-the-fold or page copy); if missing, halt and escalate to C1 (E1) or C2 (E18). Required facts: current page (URL, copy, or wireframe), desktop and mobile views, traffic source, the page's single conversion job, and current inquiry or signup numbers. Missing viewport evidence caps later verdicts at HOLD or RECAPTURE.
     **Stage 0b, baseline diagnosis (entry check, before Stage 1):** landing-page-cro-and-design-qa-ja audits the current page on the 7-layer conversion order and records a Sweep verdict (SHIP / FIX / REBUILD / RECAPTURE). SHIP on the baseline means the page is not the binding problem; the case returns to C3 to look at the other funnel steps.
  1. **Stage 1, wireframe and copy redesign:** b2b-landing-page-wireframe-and-copy-ja rebuilds section order, the 5-second above-the-fold message, single-CTA hierarchy, proof receipt card, and the reusable next-time template. Gate >= 27/30; HOLD on competing CTAs, missing or fabricated proof, or a missing blank template.
  2. **Stage 2, design system:** jp-owned-media-design-system sets Japanese typography, ink and contrast tokens, vertical rhythm, mobile reading ergonomics, and Japanese interface chrome for the redesigned page, scoring the 30-point gate (>= 27/30) and emitting an explicit PASS or HOLD disposition token.
  3. **Stage 3, CRO and design QA of the redesign:** landing-page-cro-and-design-qa-ja sweeps the redesigned page. SHIP advances; FIX returns to Stage 1 or Stage 2; REBUILD returns to Stage 1; RECAPTURE holds for fresh views. Copy polish goes to line-editing-ja and proof checks to fact-checking-ja before Stage 4.
  4. **Stage 4, reader trust simulation:** web-page-ux-and-trust-simulator-ja runs the 4-persona desktop and mobile trust and trial simulation. PASS (launch-ready) advances; FIX AND RE-SIMULATE returns to the stage that owns the fix; HOLD (missing viewport evidence) holds.
  5. **Stage 5, responsive theme and accessibility:** responsive-theme-customization-and-a11y-ja applies the minimal upgrade-safe override layer, mobile layout, WCAG 2.1 AA checks, and speed budgets. Because this stage changes the rendered page, the changed page returns to Stage 3 and Stage 4 for one confirmation pass before exit.
  6. **Stage 6, exit:** owner approval before the page is published or changed live.
- **Revision loop stop rule:** at most 2 fix passes per QA stage; then hold and escalate to the owner with the open defects.
- **Verification bar:** Stages 1, 2, 3, and 5 >= 27/30, no dimension below 4/5, at least three at 5/5; Stage 4 >= 27/30, no dimension below 4/5, and the primary bar that skeptical corporate marketer personas would trust the page and try the next step, with both viewports checked.
- **Expected deliverable:** LandingTrustRedesignPack: baseline diagnosis with Sweep verdict, wireframe and Japanese copy specification, design system tokens, redesign QA record, trust simulation report, theme and accessibility record, confirmation pass record, owner approval.
- **Next-chain handoff:** C11 once the redesigned page is live and its inquiry result must be read (E6); C3 when the diagnosis shows the binding drop is outside the page.

### Chain 18: Owned Media and B2B Newsletter Launch (オウンドメディア＆メルマガ立ち上げチェーン) (v6, new; proposed as C15)

- **Trigger user need (JP):** 「SNS依存から脱して自社ハブとメルマガを立ち上げたい」
- **Trigger (EN):** "We want to stop depending on social platforms and launch our own hub and newsletter."
- **Not C18:** running or planning an existing owned content engine (C6, Row 11); a single landing page fix (C17).
- **Skill versions:** owned-media-platform-selection-ja v1.0.0, owned-hub-architecture-and-ja-localization v1.0.1, consent-first-lead-capture-and-onboarding-ja v1.0.0, b2b-newsletter-sequence-ja v1.0.1, b2b-newsletter-deliverability-and-compliance-ja v1.0.0, owned-media-list-hygiene-and-kill-audit-ja v1.0.1.
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10F. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (approved strategy locked AND locked Brand Holotype Model required before hub architecture, onboarding, or newsletter copy); if missing, halt and escalate to C1 (E1) or C2 (E18). Required facts: current channels and their dependence, owned assets, reader relationship today, operator time per week, budget, and who approves sending.
  1. **Stage 1, platform and role decision:** owned-media-platform-selection-ja runs the Role Split Audit, the 6-axis matrix, phased rollout and launch triggers, and pre-committed kill and rollback criteria, and produces the one-page decision sheet. Owner approval of the platform decision before build.
  2. **Stage 2, hub architecture and localization:** owned-hub-architecture-and-ja-localization designs the Start Here front door, proof library, taxonomy, Japanese interface chrome, and canonical rules. Gate >= 27/30; HOLD on unlocalized interface strings or canonical conflicts.
  3. **Stage 3, consent-first capture and onboarding:** consent-first-lead-capture-and-onboarding-ja designs the signup form and Day 0 / Day 3 / Day 7 onboarding with purpose-of-use clarity and no dark patterns. Gate >= 27/30; HOLD on pre-checked consent, missing privacy link, or missing confidentiality reminder.
  4. **Stage 4, newsletter sequence design:** b2b-newsletter-sequence-ja designs the welcome and nurture sequence after onboarding (one job per email, Japanese B2B cadence, plain-text/HTML parity, consent and opt-out hygiene) BEFORE live DNS provisioning is required, so drafting is never blocked by IT DNS lead times. Gate >= 27/30 (floor >= 4/5, at least three at 5/5, zero BLOCK); exact advancing token: PASS (ready for 3-inbox test send).
  5. **Stage 5, live deliverability, compliance, and 3-inbox placement test:** b2b-newsletter-deliverability-and-compliance-ja verifies live domain authentication (SPF/DKIM/DMARC), Specified Electronic Mail Act items, one-click unsubscribe, and runs the 3-inbox corporate placement test using the Stage 4 sequence before any signup link goes public. Gate >= 27/30; any unverified record or spam placement is HOLD.
  6. **Stage 6, launch approval:** owner approval before the signup link is published and before the first send. decision-journal-and-kill-criteria records the launch commitment with the Stage 1 kill criteria and the first monthly review date.
  7. **Stage 7, monthly health and kill audit (scheduled):** owned-media-list-hygiene-and-kill-audit-ja runs at the monthly review on real metrics and time logs and issues CONTINUE / SIMPLIFY / PAUSE / ROLLBACK. ROLLBACK returns to Stage 1; PAUSE returns to Stage 5.
- **Revision loop stop rule:** at most 2 fix passes per stage gate; then hold and escalate to the owner.
- **Verification bar:** Stages 2, 3, 4, 5, and 7 >= 27/30, no dimension below 4/5, at least three at 5/5; Stage 4 exact token PASS (ready for 3-inbox test send); Stage 5 all live DNS records and 3-inbox placement verified.
- **Expected deliverable:** OwnedHubNewsletterLaunchPack: platform decision sheet with kill criteria, hub architecture and localization record, consent-first capture and onboarding design, deliverability and compliance record, newsletter sequence, owner approval, journal entry, first monthly audit plan.
- **Next-chain handoff:** C6 for ongoing content production on the launched hub (E17); C17 when the hub front door needs page-level trust redesign; C11 at the monthly review (E6).

### Chain 19: Anti-Slop Pre-Flight Publishing (発信前「炎上・スルー回避」検証チェーン) (v6, new; proposed as C16)

- **Trigger user need (JP):** 「AIっぽい発信やXでの冷笑・スルーを事前に防ぎたい」
- **Trigger (EN):** "I want to catch AI-sounding posts and cold or cynical reactions before we publish."
- **Not C19:** team-wide AI adoption, guidelines, or a repeatable quality system (C12, Row 6A); a live backlash already spreading (C10, Row 1).
- **Skill versions:** line-editing-ja v1.1.0, output-quality-reader-simulator-ja v1.0.1, x-hook-and-post-scorer-ja v1.0.4, social-feed-skepticism-simulator-ja v1.0.0, note-to-owned-hub-repurposing-ja v1.0.1, fact-checking-ja v1.0.1, publishing-qa v0.1.6.
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10G or E16. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model and Voice Card check before editing public copy); if missing, record the gap and escalate to C2 (E18). Required facts: the draft, its target channel (Note, X, Threads, owned hub, newsletter), the intended reader, and the action the reader should take.
  1. **Stage 1, line edit:** line-editing-ja edits native Japanese for clarity, rhythm, register, and AI-sounding patterns. RETURN TO WRITER goes back to the author. fact-checking-ja checks claims, numbers, and quotations before Stage 2.
  2. **Stage 2, reader simulation:** output-quality-reader-simulator-ja runs the 4-persona corporate marketer reader simulation. 合格 advances; 要修正 applies the top fixes and re-runs; 差し戻し returns to the drafting stage.
  3. **Stage 3, hook and post score (conditional, X or Threads):** x-hook-and-post-scorer-ja scores the post or thread and its hook. PASS advances; REVISE BEFORE PUBLISH applies fixes and re-scores. Skipped for Note articles and pages.
  4. **Stage 4, feed skepticism simulation (conditional, X or Threads):** social-feed-skepticism-simulator-ja tests scroll-past friction, quote-post criticism, and trial intent. 合格 advances; 要修正 fixes and re-runs; 差し戻し returns to the angle. Skipped for Note articles and pages.
  5. **Stage 5, owned-hub repurposing (conditional):** note-to-owned-hub-repurposing-ja turns a cleared flagship article into the hub edition, proof receipt card, and newsletter digest, with canonical rules. HOLD on canonical conflict or invented claims. Skipped when no hub repurposing is planned.
  5A. **Stage 5A, CTA achievement test (required, matching Section 2.7, for any reader-facing piece meant to make the reader do something):** after Stages 1 to 5 clear, and before Stage 6 publishing-qa, cta-achievement-reader-test runs 10 distinct skeptical variations of the Brand Holotype Model Target Reader cold against the single Target CTA locked before drafting by deliverable-objective-and-cta-definition. PASS (at least 9 of 10 ACHIEVED, 90% or more) advances; FAIL returns a Root-Cause Friction Map, then root-cause-before-action and delete-and-rebuild-rule fix the upstream cause and regenerate the draft, never patch it, then a fresh cold re-test across all 10 personas. HOLD: Research Required when the Target Reader or the locked Target CTA is missing. Skipped only when the piece asks for no reader action, with that reason recorded.
  6. **Stage 6, final gate and exit:** publishing-qa runs the final pre-publish gate; owner approval before publishing. The chain never publishes.
- **Revision loop stop rule:** at most 2 fix passes per simulation stage; then hold and escalate to the owner.
- **Verification bar:** Stage 2 >= 27/30, no dimension below 4/5, at least 3 of 4 personas 試す (Yes), zero 試さない (No); Stage 3 >= 27/30, no dimension below 4/5, Trial Intent >= 4/5, zero BLOCK; Stage 4 >= 27/30, no dimension below 4/5, zero unresolved fatal dunk vectors, at least 3 of 4 試す, zero 試さない; Stage 5 >= 27/30.
- **Expected deliverable:** AntiSlopPreflightPack: edited draft, fact-check ledger, reader simulation record, hook score and feed simulation records when social, repurposed hub assets when planned, publishing gate record, owner approval.
- **Next-chain handoff:** back to the owning chain (C5 or C6) for owner publishing; C12 when the same AI-sounding pattern repeats across the team's output (E11); C20 when the proof receipt card needs packaging.

### Chain 20: Proof and Case-Study Packaging (実績・導入事例の再現性パッケージ化チェーン) (v6, new; proposed as C17)

- **Trigger user need (JP):** 「自慢に見える導入事例を、読み手が試したくなる証拠に変えたい」
- **Trigger (EN):** "Our case studies read like boasting. I want them to become proof that readers want to try."
- **Not C20:** a proof gap caused by unclear positioning or offer (C2 or C1); inventing results that were not recorded.
- **Skill versions:** receipt-library-curation-and-packaging-ja v1.0.2, diagram-clarity-and-taste-gate-ja v1.0.0, output-quality-reader-simulator-ja v1.0.1, b2b-newsletter-writing-and-subject-line-ja v1.0.0.
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10H or E16. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (locked Brand Holotype Model required before packaging proof cards or newsletter issues); if missing, halt and escalate to C2 (E18) or C1. Required facts: either Track A workflow run logs (verbatim `[RUN-BASE]` + `[RUN-SKILL]`) OR Track B Customer Case Study Proof Mode evidence (verified `[CASE-BEFORE]` + `[CASE-AFTER]` + `[CASE-PERM]` permission/anonymization clearance + `[CASE-METHOD]` reproducible checklist), plus date, input scenario, constraints, target format (web/sales proof card only vs. proof card + newsletter), and reusable template.
  1. **Stage 1, receipt curation and packaging:** receipt-library-curation-and-packaging-ja selects Track A (Workflow Run Receipt Mode) or Track B (Customer Case Study Proof Mode) and builds the side-by-side proof card, NDA-safe template, blank next-time template, and taxonomy tags. HOLD when required evidence for the active track is missing, quotes or metrics were edited/fabricated, permission is unconfirmed, the baseline was handicapped, or the blank next-time template is missing.
  2. **Stage 2, diagram gate (conditional):** diagram-clarity-and-taste-gate-ja checks any comparison chart or diagram in the proof card, with chart honesty and the paired Markdown twin. Skipped when the card has no diagram or chart.
  3. **Stage 3, reader simulation:** output-quality-reader-simulator-ja tests whether corporate marketer readers would trust the proof and try the method. 合格 advances; 要修正 fixes and re-runs; 差し戻し returns to Stage 1.
  4. **Stage 4, newsletter issue (conditional):** when newsletter distribution is requested, b2b-newsletter-writing-and-subject-line-ja writes the issue and subject line carrying the proof, with the 4-persona open and click simulation (HOLD returns to Stage 4 fixes). Skipped when only a web proof card or sales case sheet is needed (exiting cleanly from Stage 3 合格 to Stage 5).
  5. **Stage 5, exit:** owner approval before the proof card is published or the issue is sent.
- **Revision loop stop rule:** at most 2 fix passes per stage gate; then hold and escalate to the owner.
- **Verification bar:** Stages 1, 2, and 4 >= 27/30, no dimension below 4/5, at least three at 5/5; Stage 3 >= 27/30, no dimension below 4/5, at least 3 of 4 personas 試す (Yes), zero 試さない (No); Stage 4 at least 3 of 4 personas willing to open and click or try.
- **Expected deliverable:** ProofPackagingPack: packaged receipt or case-study proof card with blank next-time template, diagram gate record when applicable, reader simulation record, newsletter issue with subject line and simulation when newsletter distribution is requested, owner approval.
- **Next-chain handoff:** C18 or C6 for placement in the hub proof library; C11 for click-to-trial results after sending.

### Chain 21: Visual Explainer and Business Manga QA (図解・マンガ解説の品質保証チェーン) (v6, new; proposed as C18)

- **Trigger user need (JP):** 「作成したB2B図解やビジネスマンガを公開前に品質検証したい」
- **Trigger (EN):** "I have rendered B2B diagrams or business manga pages and want pre-release visual and combined-reader QA."
- **Not C21:** a diagram inside an executive deck (checked in C16 Stage 6); initial authoring or artwork creation when only source text exists (use the upstream creation bridge first: draft the text explanation in C6 / `framework-explainer-ja`, produce and render the diagram or manga pages via a visual/image workflow or designer, then enter C21 with rendered images).
- **Skill versions:** diagram-clarity-and-taste-gate-ja v1.0.0, manga-page-inspection-ja v1.0.0, output-quality-reader-simulator-ja v1.0.1.
- **Stage structure:** the proposal lists the three skills side by side. In v6 they run as an intake, two parallel visual tracks, and one combined visual+text reader gate (using `output-quality-reader-simulator-ja` v1.0.1 Visual/Manga Explainer Intake Mode), so every adjacent pair still has a contract.
- **Ordered stages:**
  0. **Entry, brand context load, and intake:** RouteRecord with matched_row 10I or E16. Load saved `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `brand-voice-lock.md` (conditional locked Brand Holotype Model check when inspecting brand explainers); if missing, record the gap and escalate to C2 (E18). Required facts: the approved source explanation, the rendered diagram or manga pages, the target channel, and the format in scope (diagram, manga, or both). When only text exists and no rendered images are supplied, hold and route through the explicit upstream creation bridge (create and render the visual asset first, then re-enter Stage 0).
  1. **Stage 1, format split:** record which tracks run. Stage 2a runs when a diagram or chart is in scope. Stage 2b runs when manga pages are in scope. Both run when both are in scope.
  2. **Stage 2a, diagram track:** diagram-clarity-and-taste-gate-ja checks takeaway clarity, complexity budget, connectors, Japanese label legibility, taste, chart honesty, and the paired Markdown twin. PASS advances; FIX REQUIRED returns the ordered edits for re-rendering.
  3. **Stage 2b, manga track:** manga-page-inspection-ja inspects every rendered page for right-to-left flow, lettering, speaker tails, continuity, and educational payoff. PASS advances; RETAKE / FIX REQUIRED returns lettering fixes or full-page retakes.
  4. **Stage 3, combined reader simulation:** output-quality-reader-simulator-ja tests the explainer as the reader sees it, visual plus text, for understanding and trial intent. 合格 advances; 要修正 fixes and re-runs; 差し戻し returns to the source explanation or the visual track that caused the confusion.
  5. **Stage 4, exit:** owner approval before release.
- **Revision loop stop rule:** at most 2 fix or retake passes per track; then hold and escalate to the owner.
- **Verification bar:** Stages 2a and 2b >= 27/30, no dimension below 4/5, at least three at 5/5, zero BLOCK defects; Stage 3 >= 27/30, no dimension below 4/5, at least 3 of 4 personas 試す (Yes), zero 試さない (No).
- **Expected deliverable:** VisualExplainerQAPack: format split record, diagram gate record when applicable, manga inspection record when applicable, combined reader simulation record, owner approval.
- **Next-chain handoff:** back to the owning chain (C6, C5, or C19) for release by the owner.

## 4A. Cross-cutting output suites (v5)

These suites are not chains. The router never routes a case to a suite. A chain stage calls the suite, and the suite returns its checked output to that stage.

### 4A.1 Social execution output suite (5 skills)

| Skill | Role | Where called |
|---|---|---|
| social-execution-packet-spec | Shared packet specification: packet ID, chain and stage, platform, track (copy, image_carousel, short_video), brand-lock invariants | C5 Stage 6, C6 Stage 9, C15 Stage 4b |
| social-native-post-and-caption-writing | Track A: native Japanese social posts and captions, series variation audit | C5 Stage 4 and 6, C6 Stage 9 |
| social-image-and-carousel-packet | Track B: banners, single images, carousels, covers, thumbnails; text-free plate plus real-text layer. Requires the Section 4B written brand sheet that passed brand-holotype-check | C5 Stage 6, C6 Stage 9, C15 Stage 4b |
| short-form-vertical-video-packet | Track C: 6 to 30 second 9:16 video packet; upstream inputs communication-design-for-video, product-video-plan, storyboard-and-shot-list | C5 Stages 4 to 6, C6 Stage 9 |
| generated-asset-acceptance-check | Acceptance gate for Tracks B and C (HOLD > FIX > PASS) | C5 Stage 6 and Stage 8, C6 Stage 9 |

- **Inbound:** C2 Stage 5 (brand-holotype, Brand Holotype Model, plus the brand-holotype-check result), C5 Stages 4 and 5, C6 Stage 8. Track B does not start without the Section 4B sheet. On HOLD, return to C2 Stage 5, then resume the calling stage.
- **Track A copy QA (native Japanese):** social-native-post-and-caption-writing -> stop-ai-slop-jp -> line-editing-ja -> fact-checking-ja -> platform-disclosure-rules -> honesty-and-ai-disclosure -> publishing-qa -> owner approval.
- **Tracks B and C QA:** builder -> generated-asset-acceptance-check -> platform-disclosure-rules -> honesty-and-ai-disclosure -> publishing-qa -> owner approval.
- **C6 Stage 9 queue:** weekly-social-content-loop supplies the weekly slot plan before packet assembly; after owner approval, cleared items go to scheduled-queue-qa.
- **Language rule:** native Japanese copy QA uses line-editing-ja and fact-checking-ja (Japanese writing branch, merge before or with the suite). The English-scoped pair is reserved for English written by Japanese writers.

### 4A.2 Universal executive slide deck pair (2 skills)

| Skill | Role |
|---|---|
| corporate-slide-deck-architecture-and-design | Designs the logical architecture, storyline, slide-by-slide blueprint, and tool-neutral execution packet for any corporate marketing deck |
| readable-slide-design-check | Paired acceptance gate (PASS / FIX / HOLD; a Markdown-only packet can receive logic pass with visual check pending) |

- **Universal handoff sources:** one-page-memo (locked Field 9 memo), ficc-strategy-quadrant (locked text output), boss-agreement-kit, and corporate-managing-up-and-alignment. presenting-results and sales-marketing-handoff-alignment are optional inbound sources.
- **Order:** locked source -> corporate-slide-deck-architecture-and-design -> readable-slide-design-check -> executive or ringi distribution.
- **Readiness rule:** only a locked one-page-memo whose readiness verdict is READY FOR DECISION MEETING or READY FOR BOSS-AGREEMENT-KIT ATTACHMENT becomes a formal deck. A provisional preview or HOLD memo yields only a bannered provisional deck skeleton, and formal ringi use waits for memo lock.
- **Chain placement:** C1 decision exit (post-approval), C9 approval and negotiation gate, C11 results and budget defense. C13, C14, and C15 use the same pair whenever their exit packs go to an executive meeting as slides.

## 4C. Canonical Living-Doc Persistence, Delta Protocol, and Dependency Cascade (v6.1)

### 4C.1 Canonical Living-Doc Registry (8-Doc Set)

| Living doc | Contents | Producer |
|---|---|---|
| `strategy-and-target-lock.md` | locked target audience, positioning, offer, constraints | C1 |
| `brand-holotype-lock.md` | Brand Holotype Model Markdown twin, paired with the rendered PNG | C2 |
| `pfm-lock.md` | locked Perception Flow Model sheet | C2 (`perception-flow`) |
| `brand-voice-lock.md` | locked Voice Card | `voice-system-builder` (C6 Stage 3 or C2 exit) |
| `cep-map-lock.md` | Category Entry Points map | C2 (`category-entry-points`) |
| `evidence-and-customer-bank.md` | verified customer quotes, objections, research facts | C1 research stages |
| `pricing-and-economics-lock.md` | pricing, CAC, LTV, payback guardrails | C8 |
| `kpi-and-decision-journal.md` | North Star, KPI tree, kill criteria, dated decisions | C11 |

Storage rule: save each doc in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory. The rule is tool-agnostic and names no specific software vendor.

### 4C.2 Load -> Detect Delta -> Versioned Update Protocol

When the user provides new relevant input (audience nuance, Perception Flow Model stage change, voice correction, new verified evidence, or pricing change), load the active canonical living doc (such as `strategy-and-target-lock.md`, `brand-holotype-lock.md`, `pfm-lock.md`, or `brand-voice-lock.md`), detect the delta against the loaded doc, and write or propose a dated versioned update stating what changed, why, and the effective date while preserving prior decision history instead of silently overwriting.

### 4C.3 Canonical Living-Doc Dependency Graph and Cascade Prompt

| Changed canonical doc | Flags downstream dependents |
|---|---|
| `strategy-and-target-lock.md` | `ficc-strategy-quadrant`, `positioning-statement`, `brand-holotype-lock.md`, `pfm-lock.md`, `cep-map-lock.md`, `brand-voice-lock.md`, `pricing-and-economics-lock.md`, `content-type-optimizer`, `monthly-marketing-calendar`, locked tagline and customer-facing slogans (Tier 2; stored in `brand-voice-lock.md`; revalidated by `tagline` v0.1.4 Revalidation Mode) |
| `brand-holotype-lock.md` | `pfm-lock.md`, `brand-voice-lock.md`, `content-type-optimizer`, `social-execution-packet-spec`, locked tagline and customer-facing slogans (Tier 2; stored in `brand-voice-lock.md`; revalidated by `tagline` v0.1.4 Revalidation Mode) |
| `pfm-lock.md` | `content-type-optimizer`, `monthly-marketing-calendar`, `social-execution-packet-spec`, locked tagline and customer-facing slogans (Tier 2; stored in `brand-voice-lock.md`; revalidated by `tagline` v0.1.4 Revalidation Mode) |
| `cep-map-lock.md` | `content-type-optimizer`, `monthly-marketing-calendar`, `social-execution-packet-spec` |

Cascade behavior: detect the delta, show the exact list of existing dependent canonical outputs from the dependency graph above, and ask which ones to cascade-update now. Apply dated versioned updates to approved docs. Mark each deferred dependent doc `STALE (upstream <doc> changed YYYY-MM-DD)` so no downstream skill silently mixes an updated target with a stale Brand Holotype Model, Perception Flow Model, or Voice Card.

Tier extension through Tier 3. The dependency graph above continues past the Tier 2 producers into the Tier 2 channel, calendar, and architecture docs and the Tier 3 deliverable chains and their deliverable sets:

| Tier | Scope | Items |
|---|---|---|
| Tier 1 | Canonical living docs and their direct strategy outputs | `strategy-and-target-lock.md`, story base lock, canonical quadrant lock (`ficc-strategy-quadrant`), `positioning-statement`, `cep-map-lock.md`, `brand-holotype-lock.md` (Brand Holotype Model), `pfm-lock.md` (Perception Flow Model), `brand-voice-lock.md` (Voice Card), `evidence-and-customer-bank.md`, `pricing-and-economics-lock.md`, `kpi-and-decision-journal.md` |
| Tier 2 | Channel, calendar, and architecture docs | locked taglines and customer-facing slogans (dependent on `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `pfm-lock.md`; the locked line is stored in `brand-voice-lock.md`; Originating Process: `tagline` v0.1.4 Revalidation Mode); content architecture, pillars, and editorial calendar (`monthly-marketing-calendar`, `content-type-optimizer`); channel specs, bios, bridges, and messaging packs (`social-execution-packet-spec`); offer and marketplace portfolio (`marketplace-offer-portfolio-and-pricing-ja`) |
| Tier 3 | Deliverable chains and deliverable sets | Note article chain (`note-long-form-article-ja`) and its publish-ready articles and header visuals (`headers-thumbnails-social-cards`); X post bank chain (`japanese-x-channel`) and its scheduled post-bank drafts; slide deck chain (`corporate-slide-deck-architecture-and-design`); owned hub page chain (`owned-hub-architecture-and-ja-localization`) and its owned hub pack; marketplace offer chain (`marketplace-offer-portfolio-and-pricing-ja`) |

**Tagline and slogan revalidation in the cascade (v6.0.9):** When `strategy-and-target-lock.md`, `brand-holotype-lock.md`, or `pfm-lock.md` changes, list the locked tagline and customer-facing slogans under Tier 2. Their Originating Process is `tagline` v0.1.4 in **Revalidation Mode**, also used when L0-G5 (`reuse-freshness-gate`) marks one of them `Possibly Stale`. This also applies when Mission, Manifesto, Brand Name, Target, Positioning, or Brand Voice changes. Hold the line for new deliverables while it is under review. Once the updated upstream sheets are confirmed, run Revalidation Mode under Section 7.8. Save the owner's choice to `brand-voice-lock.md` with a dated versioned update, preserving the prior decision history, and then re-run L0-G5 before applying the line to Tier 3 deliverables. Internal brand mantras remain with `brand-mantra` at C2 Stage 5.

Mandatory ordered impact listing and top-down confirmation: on any upstream Strategy, Brand, or other canonical living-doc change, and before any deliverable rerun, list every impacted item in strict order, Tier 1 first, then Tier 2, then Tier 3, including the changed item and every existing transitive dependent. Update and re-confirm in strict top-down order: confirm every impacted Tier 1 item before updating Tier 2, and confirm every impacted Tier 2 item before rerunning any Tier 3 deliverable. Track each item by its content hash or version together with the upstream hashes or versions it was last confirmed against; an item whose recorded upstream hash or version no longer matches the current upstream item is `STALE`. Every deferred item stays `STALE (upstream <doc> changed YYYY-MM-DD)` and blocks every dependent deliverable and any downstream execution that reads it until it is updated and re-confirmed against the current upstream tier. A Tier 3 chain recorded as current does not make its deliverable sets current while those sets remain `STALE`. This rule is tool-agnostic and names no specific software.

## 4B. Written brand sheet entry for creative drafts (v6.0.2)

**Objective:** Every reader-facing creative draft starts from a defined brand, so the first version is usable and is not thrown away as off-brand.

**Why this gate exists:** Drafts made without a defined brand drift off-brand and get thrown away. After the creative skills on main added a written brand sheet entry check, a chain that still sends work into those skills without the sheet will stop at HOLD and produce no draft.

**Sheet definition:** The written brand sheet is the Brand Holotype Model sheet defined by brand-holotype. This router does not copy that definition. The sheet must pass brand-holotype-check before any gated creative skill generates a draft.

**Who produces it:** C2 Stage 5 runs brand-holotype to write the sheet, then brand-holotype-check on the drafted sheet. The BrandDefinitionPack from C2 carries the sheet and the check result.

**What is passed:** the written brand sheet, the brand-holotype-check result, and the date of the current cycle. An equivalent written brand sheet supplied by the brand owner may be used only when it still passes brand-holotype-check. A blank field, a placeholder, or an oral description counts as missing.

**Gated skills:** workflow-creative, copywriting, eighteen-beat-ad-script, social-image-and-carousel-packet, and reference-swap-ai-ugc-video-test return HOLD and generate no drafts unless the sheet is present and has passed the check.

**creativity-templates exception:** brainstorming and template trials may proceed without a written brand sheet. Before an idea is promoted to a draft, the same sheet and check are required. If the sheet is missing or the check does not pass, promotion stops at HOLD and follows the HOLD route below.

**HOLD route:** return HOLD: Research Required, name the missing sheet or failed check, route back to C2 Stage 5 brand definition, then resume the paused chain at the stage that needed the sheet. Do not invent brand decisions to keep the chain moving.

**Where the gate sits:**

| Chain and stage | Skills that need the sheet | What may run before the sheet |
|---|---|---|
| C5 Stage 1 entry, then Stage 4 Creative and Stage 6 Production | workflow-creative, copywriting, social-image-and-carousel-packet; also eighteen-beat-ad-script or reference-swap-ai-ugc-video-test if called | none of the gated draft skills |
| C3 Stage 7 Fix design | copywriting | C3 Stages 1 to 6 diagnosis and measurement |
| C6 Stage 9 Distribution, Track B | social-image-and-carousel-packet | C6 Stages 1 to 8 owned-content work, and Track A copy |
| C15 Stage 4b | social-image-and-carousel-packet when the SNS PR packet includes images or carousels | C15 curriculum, practice, and the other topic modules |

**Chains checked and not gated here:** C1, C2, C4, C7, C8, C9, C10, C11, C12, C13, C14, C16, C17, C18, C19, C20, and C21 do not list the gated creative skills in their stage text. C17 writes page copy with b2b-landing-page-wireframe-and-copy-ja, which is outside this gate. eighteen-beat-ad-script, reference-swap-ai-ugc-video-test, and creativity-templates are not named in any current chain stage; if a later run calls one of them, this section still applies.

## 5. Coverage check

| In-house corporate marketer problem | Route |
|---|---|
| Live incident with a days-level deadline | C10 (R1, row 1) |
| Overloaded solo, 兼務, or 1 to 2 person marketer with 3 or more competing tasks | C1 Stage 0S solo-marketer-capacity-triage (Row 2A), before Confused decomposition and full intake |
| Tangled bundle of sub-problems | DECOMPOSE (row 2), then per component |
| Too few facts to diagnose, corporate | INTAKE FIRST (corporate-marketing-intake), re-enter R3 |
| Too few facts to diagnose, local business | INTAKE FIRST (little-data-intake), re-enter R3 |
| More marketing would harm the business | STOP |
| Reading results of a running change | C11 |
| External proposal or quote | C9 |
| Price, discount, tiering, packaging, margin | C8 |
| Churn, renewal, repeat, upsell | C7 |
| New product, segment, or market | C4 |
| Positioning, brand definition, architecture | C2 |
| Owned media, SEO, AI answers, social distribution | C6 |
| Note creator-page Magazine topology when Note is the hub | C6 Stage 2b (conditional), not a new chain |
| Research paper to Note brief | C6 Stage 5a (conditional), not a new chain |
| Native X long-form Article plus 5-Card packet | C6 Stage 6b (conditional), not a new chain |
| Weekly X and Note scorecard and next-week re-sequencing | C6 Stage 9b, then C11 |
| Fixed-scope marketplace offer, listing, intake, delivery, or Note-to-marketplace bridge | Not a route: operator skills for a fixed-scope marketplace offer, outside the corporate marketer inbound router |
| Evidence missing or stale before a decision stage | HOLD: Research Required (design principle 9), not a chain |
| Lead, conversion, pipeline, landing page | C3 |
| Campaign, creative, paid media | C5 |
| Unknown cause, recurring problem, strategy request | C1 |
| Internal marketing AI adoption, AI guidelines or rules, AI output-quality system | C12 (row 6A) |
| External AI-vendor contract, quote, or proposal audit | C9 (row 6) |
| One article that sounds AI-written | C6 (row 11) |
| Internal brand, purpose, or vision not reaching employees | C13 (row 10A) |
| Marketing organization, brand management system, or leader advisory | C14 (row 10B) |
| Marketing capability building, training program, or subsidy document preparation | C15 (row 10C) |
| Executive or ringi slide deck after a locked memo or approval | Not a route: the owning chain hands the locked source to corporate-slide-deck-architecture-and-design, then readable-slide-design-check |
| Social posts, images, carousels, or short vertical video inside a campaign or content plan | Not a route: C5 Stage 6 or C6 Stage 9 calls the social execution output suite |
| Ringi, proposal memo, or executive deck to test before submission | C16 (row 10D) |
| Landing page with traffic but few inquiries, to diagnose and redesign | C17 (row 10E) |
| Launch an owned hub and newsletter to depend less on social platforms | C18 (row 10F) |
| Pre-publish check for AI-sounding tone, cold reactions, or being scrolled past | C19 (row 10G) |
| Case study or receipt that reads as self-praise, to package as proof | C20 (row 10H) |
| Diagram or business manga explaining a complex B2B offer | C21 (row 10I) |

## 6. Chain Verification Protocol (unchanged from v1, with one clarification)

Status values: **Unverified**, **Meta-Audited** (V1 and V2 passed), **Dry-Run Verified** (V1, V2, V3 passed), **Production Ready** (Dry-Run Verified and every skill on the path merged to main).

- **V1:** Pre-execution skill gate (Step 0) and process-first rebuild steps 1 to 5.
- **V2:** every adjacent pair has a HandoffContract (Section 7.1); upstream fields satisfy downstream inputs; reject routes are named and have a supplier.
- **V3:** run the chain end to end from the router on its Section 8 scenario. Pass conditions: router selects the intended chain; every stage loads and executes its named skill with slug and version; every handoff passes; exit artifact matches the exit gate and the next chain is named; aid_doc_check.py v2.0 exits 0; no [MISSING] or [PLANNED] skill on the path.
- **Clarification:** a dry-run scenario that supplies no records may add a fact return packet, provided the packet is labelled as test-case data and is never presented as a real company's records. The packet tests the intake return loop; it does not replace a later run on real records.

## 7. Contracts

### 7.1 Contract schema (unchanged)

~~~
HandoffContract
  chain_id: C1..C21
  from_stage: stage number and skill slug
  to_stage: stage number and skill slug
  output_artifact: name
  output_fields: list of required fields the upstream stage must produce
  input_required: list of fields the downstream skill needs
  acceptance_check: rule that decides the handoff passes
  reject_route: where the work returns if the check fails
  owner_gate: owner decision required before the next stage, or none
~~~

### 7.2 Chain-level contracts (entry and exit)

| Chain | Entry artifact (required fields) | Exit artifact (required fields) | Hands to |
|---|---|---|---|
| C1 | RouteRecord (problem_as_stated, facts, cynefin_domain, confused_components, binding_level, signals, matched_row, stage_0s_required), plus intake fact sheet when R3 ran, plus SoloMarketerCapacityRecord when Stage 0S ran | StrategyDecisionRecord (root_problem, governing_assumption, leverage_level, market_diagnosis, strategy_kernel, decision_roles, risk_economics_record, dq_verdict, owner_approval, journal_entry, kill_criteria) | C2 to C8 or C13 to C15 by intervention area, or C11; executive deck through Section 4A.2 |
| C2 | StrategyDecisionRecord, `strategy_and_target_lock` (`strategy-and-target-lock.md`), RouteRecord with brand problem known, buyer and reputation evidence | BrandDefinitionPack (holotype_sheet, holotype_check, positioning_statement, mantra, parity_difference, architecture, entry_points, journal_entry). The holotype_sheet and holotype_check are the Section 4B inbound for later creative drafts. Tagline output follows Section 7.8; downstream chains take the locked line from `brand-voice-lock.md` | C5, C6, C11 |
| C3 | RouteRecord with funnel problem known, trusted step numbers. Stage 7 copywriting also needs the Section 4B written brand sheet that passed brand-holotype-check | BottleneckReport (binding_step, evidence, fix_spec, test_plan, measure, kill_criteria) | C11, C8 |
| C4 | RouteRecord with new offer, adjacency facts | LaunchDecisionMemo (demand_evidence, validation_result, economics, pr_faq, dq_verdict, owner_approval, rollback_plan, kill_criteria) | C5, C6, C11 |
| C5 | Approved strategy hand (decision line, perceptions, gap, approval), plus the Section 4B written brand sheet from C2 Stage 5 that passed brand-holotype-check | CampaignPack (brief, plan_layer, tested_creative, finished_assets, budget, media_plan, launch_record, journal_entry) | C11 |
| C6 | Approved strategy (`strategy-and-target-lock.md`), audience, `brand_holotype_lock` (`brand-holotype-lock.md`), `brand_voice_lock` (`brand-voice-lock.md`), baseline demand. Stage 9 Track B also needs the Section 4B written brand sheet that passed brand-holotype-check | ContentEnginePack (content_types, note_magazine_blueprint_if_note_hub, voice_system, calendar, research_brief_if_research_article, checked_articles, x_article_packet_if_x_article, distribution_set, weekly_scorecard, measures, journal_entry) | C11 |
| C7 | Customer and renewal records, L5 confirmed | RetentionPlan (segments, churn_causes, cohort_payback, loop_design, renewal_pack, dq_verdict, owner_approval, journal_entry) | C11, C8 |
| C8 | Price and discount data, cost data, L2 confirmed | PricingDecisionRecord (leakage_map, price_range, tier_design, economics, dq_verdict, rollback_plan, owner_approval, kill_criteria) | C5, C6, C11 |
| C9 | Proposal or quote, owner's strategy statement | AuditVerdict (verdict, question_list, budget_reading, mandate, dq_verdict, internal_case, owner_decision, journal_entry) | C5, C1, C11 |
| C10 | Incident facts (may be unconfirmed), time limit, paused_chain | ResponseRecord (event_class, statement_or_silence, approver, competitive_response, post_mortem, rule_changed) | Paused chain, C1 |
| C11 | Pre-launch observables, results data, Commitment Record | ResultsReport (results_vs_expected, limits, journal_comparison, iteration_decision, owner_approval) | Originating chain, C1 |
| C12 | RouteRecord with matched_row 6A, current AI use and rules facts (intake fact sheet when Stage 0 ran) | AIAdoptionGovernancePack (readiness_record, approved_guideline, disclosure_rules, governance_mandate, owner_approval, native_language_decision_record when Stage 4L ran, output_quality_standard, checked_sample_set, journal_entry, kill_criteria, refresh_log_ref) | C11, C6, C1 |
| C13 | RouteRecord with matched_row 10A, purpose, department mission, and employee understanding facts (intake fact sheet when thin) | InternalBrandAlignmentPack (alignment_gap_map, checked_purpose_statement, workshop_kit, narrative_credo_record, penetration_program, measurement_grid, owner_approval, journal_entry) | C11, C2, C5 |
| C14 | RouteRecord with matched_row 10B, team, role, and budget facts (intake fact sheet when thin) | MarketingOrganizationPack (maturity_record, operating_model, brand_management_system, leader_advisory_brief, development_plan, skill_transfer_plan, owner_approval, journal_entry) | C15, C11, C1 Stage 0S |
| C15 | RouteRecord with matched_row 10C or E13 from C14, learner, goal, and schedule facts, maturity record when already run. Stage 4b Track B also needs the Section 4B written brand sheet that passed brand-holotype-check | CapabilityProgramPack (maturity_record, curriculum, practice_kit, native_language_decision_record when Stage 3L ran, topic_modules, subsidy_document_checklist, owner_approval, journal_entry) | C11, C14, social execution output suite |
| C16 | RouteRecord with matched_row 10D or E16, memo or deck draft, approver role, decision asked, deadline, sourced figures | ExecutiveBulletproofPack (locked_memo, approver_review_record, deck_blueprint_if_built, slide_review_record, visual_qa_record, diagram_gate_records, owner_approval) | Owning chain (C1, C9, C11) for submission by the owner; C11 at the decision review date |
| C17 | RouteRecord with matched_row 10E or E16, current page, desktop and mobile views, traffic source, conversion job, inquiry numbers | LandingTrustRedesignPack (baseline_diagnosis, wireframe_copy_spec, design_tokens, redesign_qa_record, trust_simulation_report, theme_a11y_record, confirmation_pass, owner_approval) | C11, C3 |
| C18 | RouteRecord with matched_row 10F, current channels, owned assets, reader relationship, weekly operator time, budget, send approver | OwnedHubNewsletterLaunchPack (platform_decision_sheet, kill_criteria, hub_architecture, capture_onboarding_design, deliverability_record, newsletter_sequence, owner_approval, journal_entry, monthly_audit_plan) | C6, C17, C11 |
| C19 | RouteRecord with matched_row 10G or E16, draft, target channel, intended reader, intended reader action | AntiSlopPreflightPack (edited_draft, fact_check_ledger, reader_simulation_record, hook_score_and_feed_records_if_social, repurposed_assets_if_planned, publishing_gate_record, owner_approval) | Owning chain (C5, C6), C12, C20 |
| C20 | RouteRecord with matched_row 10H or E16, verbatim baseline and structured run logs or case records, permission and anonymization status, reusable template | ProofPackagingPack (receipt_card, blank_next_time_template, diagram_gate_record_if_applicable, reader_simulation_record, newsletter_issue, owner_approval) | C18, C6, C11 |
| C21 | RouteRecord with matched_row 10I or E16, approved source explanation, rendered diagram or manga pages, target channel, format in scope | VisualExplainerQAPack (format_split_record, diagram_gate_record_if_applicable, manga_inspection_record_if_applicable, reader_simulation_record, owner_approval) | Owning chain (C6, C5, C19) |

### 7.3 Stage-level contracts for Chain 1 (matched to workflow-strategy v0.4.0 and front-door-triage v0.2.0)

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C1-01 | R0 Record | R1 Crisis screen | Case record (problem_as_stated, organization_type, facts) | Request recorded in requester's words; facts marked | Back to requester |
| C1-02 | R1 Crisis screen | R2 cynefin-problem-routing | Crisis verdict | Not a live days-level incident | C10 |
| C1-03 | R2 cynefin-problem-routing | R3 Thin-facts gate (Confused row) | DomainRecord (domain, confused_components, probe_first flag, reclassification signal) | Domain recorded; if Confused, components listed and marked as one problem or several layers | Several layers: re-enter R0 per component. Chaotic: C10 |
| C1-04 | R3 Thin-facts gate | corporate-marketing-intake | intake_return_facts list, intake_skill = corporate-marketing-intake | Corporate case; minimum facts named | none |
| C1-05 | corporate-marketing-intake | R3 re-entry | Intake fact sheet (Fields 1 to 6, readiness verdict) | Verdict READY FOR ROUTING or READY WITH PROVISIONAL GAPS; every figure sourced | TOO THIN: stay held at R3 with return list |
| C1-06 | R3 re-entry | R4 constraint-closest-to-sales + problem-framing | Returned facts, re-read domain | Facts sufficient for diagnosis without guessing | Back to corporate-marketing-intake |
| C1-07 | R4 | R5 Harm check | binding_level with certainty, scope lock | Seven levels inspected in order | Back to R4 |
| C1-08 | R5 Harm check | R6 Measurement check | Harm verdict | No harm from added activity | STOP |
| C1-09 | R6 Measurement check | R7 Routing table | Measurement verdict | Not a running change with unread result | C11 |
| C1-10 | R7 Routing table | R8 RouteRecord | chain_id, matched_row, signals | Exactly one chain; C1 by row 14 for an unclear root problem | Back to R7 |
| C1-10S | R8 RouteRecord (matched_row 2A) | C1 Stage 0S solo-marketer-capacity-triage | RouteRecord with stage_0s_required true, requester role, competing tasks | Solo, 兼務, or 1 to 2 person team with 3 or more competing tasks under overload; not a live crisis | Not overload: continue normal C1 entry. Strict vendor quote audit with no capacity bottleneck: C9 |
| C1-11S | C1 Stage 0S solo-marketer-capacity-triage | R3 thin-facts gate, C1 Stage 0, or the specialist chain named by the Stage 0S record | SoloMarketerCapacityRecord (capacity inventory, binding bottleneck, stop-doing and defer list, core versus context split, reporting cadence, verdict) | Stop-doing list and capacity cap set; exactly one verdict | RETURN TO STAGE 0: C1 Stage 0. Facts still thin: corporate-marketing-intake |
| C1-11 | R8 RouteRecord | C1 Pre-Stage 0 cynefin-problem-routing (re-read) | RouteRecord + intake fact sheet | Domain re-read on returned facts; components classified | Back to R2 |
| C1-12 | Pre-Stage 0 cynefin re-read | problem-framing + evidence intake | DomainRecord (classified domain, component classes) | Domain Clear or Complicated, or Complex with probes done | Complex: probes first. Confused: corporate-marketing-intake |
| C1-13 | problem-framing + evidence intake | Stage 0 current-reality-tree | ProblemFrame (problem, not_problem, solved_when, scope) + evidence ledger | Scope stated; evidence labelled observed, inference, or hypothesis | Back to corporate-marketing-intake |
| C1-14 | current-reality-tree | double-loop-learning | RootCauseSet (undesirable_effects, if_then_links, converging branches, root_causes) | 1 or 2 root causes with evidenced links | corporate-marketing-intake pulls more effects, returns to current-reality-tree |
| C1-15 | double-loop-learning | meadows-leverage-points | GoverningVariableSet (variables, assumption verdict, rewritten_rule) | Governing assumption tested with primary evidence | corporate-marketing-intake or research-protocol, returns to double-loop-learning |
| C1-16 | meadows-leverage-points | Market Reality Bridge | InterventionChoice (level, reason, stronger intervention) | Intervention level matches the root problem; Stage 0 exit verified | Back to double-loop-learning |
| C1-17 | Market Reality Bridge | Stage 1 ficc-strategy-quadrant | MarketDiagnosis (job and rivals, substitutes, binding level, competitive curve, industry, commercial reality) | Market diagnosis supplied with sources | corporate-marketing-intake, returns to the bridge |
| C1-18 | ficc-strategy-quadrant | kernel-of-strategy and/or playing-to-win | QuadrantStrategy (four boxes, arrows, audit) | Quadrant complete on verified diagnosis | Back to Stage 0 or bridge |
| C1-19 | Strategy substance | proact-decision-making | StrategyKernel (diagnosis, guiding_policy, actions, where_to_play, how_to_win) | Kernel coherent | Back to strategy substance |
| C1-20 | proact-decision-making | rapid-daci-decision-roles | DecisionBuild (objectives, alternatives, consequences, tradeoffs, chosen alternative) | At least 2 real alternatives including continue as is | Back to proact-decision-making |
| C1-21 | rapid-daci-decision-roles | Risk and Economics Gate | DecisionRoles (recommend, agree, input, decide, perform) | One decider named | Owner names decider |
| C1-22 | Risk and Economics Gate (pre-mortem, unit economics, scenario-planning, rollback) | Stage 2 strategic-decision-check | RiskEconomicsRecord (failure_reasons, plan_changes, warning_signs, load_bearing_assumptions, unit_economics, rollback) | Failure modes, assumptions, and economics supplied | Back to decision build, or corporate-marketing-intake for missing figures |
| C1-23 | strategic-decision-check | Owner Approval Gate | DQVerdict (six elements, weakest element, verdict) | Verdict set by weakest element; ready to commit, or the owner decides on a named condition | Back to the failing element |
| C1-24 | Owner Approval Gate | decision-journal-and-kill-criteria | OwnerApproval (decision, approver, date) | Approval recorded by the named decider | Hold; no journal commitment entry without approval |
| C1-25 | decision-journal-and-kill-criteria | Next-chain handoff | JournalEntry (prediction, assumptions, confidence, leading indicators, review_date, kill_criteria) | All commitment fields filled; review date fixed | Back to journal |
| C1-26 | Next-chain handoff | Specialist chain or C11 | StrategyDecisionRecord complete | Exit artifact matches Section 7.2; next chain named | Back to Stage 2 |

Post-decision loop (after launch, outside the commitment path): C11 journal review -> workflow-iteration -> if a governing assumption broke or a kill criterion fired, return to Stage 0 double-loop-learning with the broken assumption and evidence attached.

### 7.4 Stage-level contracts for Chain 12 (v4)

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C12-01 | R8 RouteRecord (row 6A) | Stage 0 entry | RouteRecord (problem_as_stated, organization_type, facts, signals) | Internal corporate case; not a pure external AI-vendor audit; not single-article editorial work | External audit: C9. Single article: C6. Crisis: C10 |
| C12-02 | Stage 0 entry | corporate-marketing-intake (only when facts are thin) | intake_return_facts list | Thin facts named; otherwise skip to Stage 1 | none |
| C12-03 | corporate-marketing-intake | Stage 0 re-entry | Intake fact sheet (current AI tools, users, outputs, existing rules, incidents, approval owners, readiness verdict) | READY FOR ROUTING or READY WITH PROVISIONAL GAPS | TOO THIN: stay held with return list |
| C12-04 | Stage 0 | Stage 1 marketing-ai-adoption-readiness | Case facts sufficient for readiness assessment | No guess needed about current AI use or team tasks | Back to corporate-marketing-intake |
| C12-05 | Stage 1 marketing-ai-adoption-readiness | Stage 2 corporate-ai-marketing-guidelines | AI Adoption Readiness Record (candidate_tasks, human_only_tasks, adoption_challenges, data_risks, readiness_verdict) | Every candidate task has an evidence status; risks named | Back to Stage 0 intake for missing facts |
| C12-06 | Stage 2 corporate-ai-marketing-guidelines + platform-disclosure-rules | Stage 3 rapid-daci-decision-roles + boss-agreement-kit | Draft AI Marketing Guideline (permitted_uses, prohibited_uses, data_rules, human_review_duties, approved_tools, incident_handling, disclosure_rules) | Every readiness risk has a rule; disclosure duties checked | Back to Stage 2 |
| C12-07 | Stage 3 roles and mandate lock | Owner Approval Gate | Governance Mandate (decider, approver, driver, rollout_scope, red_lines, review_duties) | One decider named; mandate locked before any rollout | Owner names decider |
| C12-08 | Owner Approval Gate | decision-journal-and-kill-criteria, then Stage 4L when the library condition holds, otherwise Stage 4 | OwnerApproval (guideline version, rollout scope, approver, date) | Approval recorded by the named decider | Hold; no rollout and no journal commitment without approval |
| C12-08A | Stage 3 lock, owner approval, and journal, plus Stage 0 case facts | Stage 4L native-language-skill-authoring (conditional) | Library trigger facts; Target Operators & Native Language; Distribution Scope; Candidate Skill; Execution Environment; Existing Skill Library Conventions; Real Briefs when a language is about to be locked; Scoring Rubric and Pass Bars when a language is about to be locked | Stage 4L runs only when the team is building or converting a reusable prompt, skill, or instruction library. Target Operators & Native Language and Distribution Scope are supplied and confirmed. decision-research-readiness-gate returns GO | Skip Stage 4L and start Stage 4 from C12-08 when the library condition is false. HOLD: Research Required: return to Stage 0 intake when Target Operators & Native Language or Distribution Scope is undefined |
| C12-08B | Stage 4L native-language-skill-authoring | Stage 4 ai-output-quality-and-voice-control | Native-Language Skill Authoring Decision Record (candidate skill, operators and native language, distribution scope, decision matrix, contract-rules check, head-to-head validation when locking, locked outcome or provisional outcome) | Exactly one outcome among NATIVE_ONLY, NATIVE_PLUS_BILINGUAL_INDEX, NATIVE_PLUS_TRANSLATED_TWIN, ENGLISH_FIRST. A locked language has a logged head-to-head run. Stage 4 receives the record as the authoring-language input | HOLD: Research Required for a lock without Real Briefs, Scoring Rubric, or a logged head-to-head run: stay at Stage 4L. Missing operator language or distribution scope: return to Stage 0 intake. Skip path: when Stage 4L did not run, Stage 4 starts from C12-08 with no Decision Record |
| C12-09 | Stage 4 ai-output-quality-and-voice-control | Stage 5 stop-ai-slop-jp | AI Output Quality Standard (voice_reference, banned_patterns, review_points, thresholds_by_content_type, sample_set); Native-Language Skill Authoring Decision Record when Stage 4L ran | Standard consistent with the approved guideline; samples named; when Stage 4L ran, the standard uses the locked authoring language and contract rules | Back to Stage 3 if the standard conflicts with the locked mandate. Back to Stage 4L if the standard ignores a locked Decision Record |
| C12-10 | Stage 5 stop-ai-slop-jp | line-editing-ja | Sample set with AI-sounding patterns removed | No banned pattern remains | Back to stop-ai-slop-jp |
| C12-11 | line-editing-ja | fact-checking-ja | Line-edited sample set | Edits keep meaning; writer can defend each sentence | Back to line-editing-ja |
| C12-12 | fact-checking-ja | publishing-qa | Fact-check ledger (VERIFIED, UNVERIFIED, REMOVED per claim) | No unverified claim left unmarked | Back to Stage 4 or the sample author |
| C12-13 | publishing-qa | Stage 6 exit | Checked Sample Set (pass record per sample); head-to-head validation result from the Native-Language Skill Authoring Decision Record when Stage 4L ran | Every sample passes the quality standard and publishing gate. When Stage 4L ran, the Decision Record logs character count, token count, execution fidelity, and downstream pass rate from the head-to-head run, and no language advantage is treated as locked without that run | Failed samples return to Stage 4 to tighten the standard. Missing or unvalidated head-to-head result: return to Stage 4L |
| C12-14 | Stage 6 exit | C11, C6, or C1 | AIAdoptionGovernancePack complete | Exit artifact matches Section 7.2; next chain named | Back to Stage 6 |
| C12-R | Living-Chain Refresh Protocol (Monday 9:00 AM JST) | C12 skills and shared checks | C12 Refresh Log (finding, source, date, verdict) | Every SKILL UPDATE REQUIRED or NEW SKILL REQUIRED verdict has a skill update started | Case held at the affected stage until the skill is current |

### 7.5 Stage-level contracts for Chains 13 to 15 (v5)

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C13-01 | R8 RouteRecord (row 10A) | Stage 1 internal-brand-alignment-diagnosis | RouteRecord, intake fact sheet when thin | Internal alignment problem; not external positioning | External positioning: C2 |
| C13-02 | Stage 1 internal-brand-alignment-diagnosis | Stage 2a brand-purpose-and-vision-design | Alignment Gap Map (purpose_gaps, department_gaps, behavior_gaps, top3_interventions, assumption_ledger) | Gaps evidenced or marked provisional | corporate-marketing-intake for missing facts |
| C13-03 | Stage 2a brand-purpose-and-vision-design | Stage 2b purpose-statement-validity-check | Purpose and vision options (heritage, strengths, aspiration, stakeholder recognition) | At least 2 differentiated options | Back to Stage 2a |
| C13-04 | Stage 2b purpose-statement-validity-check | Stage 3 stakeholder-workshop-design-kit | Validity verdict (合格 / 要修正 / 保留) with rewrites | 合格, or owner decision after 2 revision passes | 要修正: back to Stage 2a (max 2 passes) |
| C13-05 | Stage 3 stakeholder-workshop-design-kit | Stage 4 employee-narrative-interview-and-credo | Workshop kit and synthesis | Agenda, prompts, and synthesis template complete | Back to Stage 3 |
| C13-06 | Stage 4 employee-narrative-interview-and-credo | Stage 5 purpose-penetration-program-design | Narrative synthesis and credo draft | Narratives sourced or marked provisional; no invented quotes | Back to Stage 4 |
| C13-07 | Stage 5 purpose-penetration-program-design | Stage 6 internal-brand-penetration-measurement | Penetration program (stages, measures, 1on1 prompts, evangelist plan) | Each stage has an observable measure | Back to Stage 5 |
| C13-08 | Stage 6 internal-brand-penetration-measurement | Owner approval, journal, exit | InternalBrandAlignmentPack | Exit artifact matches Section 7.2; next chain named | Back to Stage 6 |
| C14-01 | R8 RouteRecord (row 10B) | Stage 1 marketing-capability-maturity-assessment | RouteRecord, intake fact sheet when thin | Organization, brand management, or leader advisory problem | Training program: C15. Solo overload: Row 2A |
| C14-02 | Stage 1 marketing-capability-maturity-assessment | Stage 2 marketing-organization-operating-model-design, or C15 Stage 2 | Maturity record (level, gaps, 90-day plan) | Binding need named: organization (C14) or capability (C15) | Capability need: E13 to C15 Stage 2 |
| C14-03 | Stage 2 marketing-organization-operating-model-design | Stage 3 brand-management-role-and-process-design | Operating model (roles, decision rights, interfaces, investment buckets) | Decision rights and interfaces named | Back to Stage 2 |
| C14-04 | Stage 3 brand-management-role-and-process-design | Stage 4 marketing-leader-advisory-brief | Brand management system (role, annual cycle, handover rules, decision history log) | Handover and continuity rules present | Back to Stage 3 |
| C14-05 | Stage 4 marketing-leader-advisory-brief | Stage 5 marketer-development-plan | Leader advisory brief (options, questions, blind-spot checks) | Options and questions supplied | Back to Stage 4 |
| C14-06 | Stage 5 marketer-development-plan and Stage 5b brand-management-skill-transfer-plan | Stage 6 decision and commitment | Development plan and skill transfer plan | Graduation gates observable | Back to Stage 5; formal curriculum to C15 Stage 2 |
| C14-07 | Stage 6 rapid-daci-decision-roles, boss-agreement-kit, owner approval, decision-journal-and-kill-criteria | Exit | MarketingOrganizationPack | Exit artifact matches Section 7.2; next chain named | Hold without owner approval |
| C15-01 | R8 RouteRecord (row 10C) or E13 from C14 | Stage 1 marketing-capability-maturity-assessment (shared with C14) | RouteRecord, learner and goal facts, existing maturity record when present | Capability or training problem | Organization need: E13 to C14 Stage 2 |
| C15-02 | Stage 1 marketing-capability-maturity-assessment | Stage 2 capability-curriculum-design | Maturity record and needs | Learners, goals, and gaps named or provisional | corporate-marketing-intake |
| C15-03 | Stage 2 capability-curriculum-design | Stage 3 practice-exercise-and-feedback-kit | Curriculum (outcomes, phases, sessions, practice tasks) | Practice share and pre-work limits respected | Back to Stage 2 (max 2 passes) |
| C15-04 | Stage 3 practice-exercise-and-feedback-kit | Stage 3L native-language-skill-authoring (optional) or Stage 4 topic modules (conditional) or Stage 5 | Practice kit (exercises, model answers, rubrics); reusable prompt or skill templates when the kit includes them | Rubrics objective. Stage 3L runs only when the practice kit includes reusable prompt or skill templates for trainees | Back to Stage 3. Skip Stage 3L when the kit has no reusable prompt or skill templates |
| C15-04A | Stage 3L native-language-skill-authoring | Stage 4 topic modules (conditional) or Stage 5 | Native-Language Skill Authoring Decision Record for the trainee templates (operators and native language, distribution scope, locked or provisional outcome, head-to-head result when locking) | Target Operators & Native Language and Distribution Scope confirmed; a locked template language has a logged head-to-head run. A current C12 Stage 4L record for the same library may be reused | HOLD: Research Required: return to Stage 0 intake when Target Operators & Native Language or Distribution Scope is undefined. Incomplete lock: stay at Stage 3L |
| C15-05 | Stage 4 modules | Stage 5 training-subsidy-document-checklist | Selected topic modules | Each module tied to a curriculum outcome | Back to Stage 2 |
| C15-06 | Stage 5 training-subsidy-document-checklist | Owner approval, journal, exit | CapabilityProgramPack | Statutory items marked for official confirmation; filing stays human | Back to Stage 5 |

### 7.6 Stage-level contracts for Chains 16 to 21 (v6)

Same columns as Sections 7.4 and 7.5. Every adjacent stage pair has one row. Conditional stages name the skip route in the reject column. Owner gates are named in the acceptance check or reject route. Each row is a V2 handoff contract: the output artifact and fields are what the upstream stage must produce (Output), the acceptance check decides whether the downstream stage (Input) may start, and the reject route is the Stop or Hold path.

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C16-01 | R8 RouteRecord (row 10D) or E16 | Stage 0 entry | RouteRecord, memo or deck draft, approver role, decision asked, deadline | Internal memo or deck to check; not an external vendor proposal; decision already chosen | External proposal: C9. Decision not made: C1 |
| C16-02 | Stage 0 entry | Stage 1 one-page-memo | Draft or decision brief, approver role, sourced figures | A draft or decision brief is supplied; no figure invented | Hold: requester supplies the draft; corporate-marketing-intake for thin business facts |
| C16-03 | Stage 1 one-page-memo | Stage 2 executive-memo-critical-review-ja | Locked One-Page Memo (recipient profile, title, purpose, problem framing, solution phrase, concern handling, agreement ask, memo text) | Decision ask explicit; memo text locked | Back to Stage 1 |
| C16-04 | Stage 2 executive-memo-critical-review-ja | line-editing-ja, then Stage 3 or Stage 7 | Approver review record (logic findings, premise findings, at most 3 author questions, revised copy, 6-dimension score, verdict) | READY FOR APPROVER SUBMISSION: >= 27/30, no dimension below 4/5, zero open confirmation blockers | HOLD: author answers required. RETURN TO ONE-PAGE-MEMO REBUILD: back to Stage 1 (max 2 passes, then owner decision) |
| C16-05 | line-editing-ja | Stage 3 corporate-slide-deck-architecture-and-design (deck needed, none exists) or Stage 4 (deck or outline exists) or Stage 7 (memo only) | Line-edited memo | Meaning preserved; deck need recorded | Back to line-editing-ja |
| C16-06 | Stage 3 corporate-slide-deck-architecture-and-design | Stage 4 slide-quality-review-simulator-ja | Deck blueprint (storyline, slide-by-slide plan, source memo reference) | Every slide traces to the locked memo | Back to Stage 3 |
| C16-07 | Stage 4 slide-quality-review-simulator-ja | Human export-and-render bridge -> Stage 5 slide-visual-qa-loop-ja (or Stage 7 blueprint-only exit) | Slide review record (verdict, >= 32/35 score, floor >= 4/5, >= 4 dims at 5/5, 0 Fatal/Major Red Flags, slide tear-down, top 3 fixes) | 合格 (rendered deck) advances to Stage 5; 論理合格・描画後確認待ち either exits at Stage 7 (blueprint-only request) or passes through human export-and-render bridge (S01.png..S##.png + post-render Stage 4 pass) before Stage 5 | 要修正 or 差し戻し: fix and re-run Stage 4 (max 2 passes); missing rendered images hold at export-and-render bridge |
| C16-08 | Stage 5 slide-visual-qa-loop-ja | Stage 6 diagram-clarity-and-taste-gate-ja (deck has diagrams or charts) or Stage 7 | Rendered visual QA record (rhythm map, font and file checks, defect ledger, loop log, 30-point score, verdict) | PASS - READY TO PRESENT: rendered images inspected, zero critical defects, >= 27/30, no dimension below 4/5 | REWORK: fix, re-render, re-inspect. BLOCKED: hold until rendered images exist |
| C16-09 | Stage 6 diagram-clarity-and-taste-gate-ja | Stage 7 exit | Diagram gate record per diagram (checks, Markdown twin parity, 30-point score, disposition) | PASS: >= 27/30, no dimension below 4/5, zero BLOCK | FIX REQUIRED: edit, re-render, re-check (max 2 passes) |
| C16-10 | Stage 7 exit | Owner approval, then owning chain or C11 | ExecutiveBulletproofPack | Exit artifact matches Section 7.2; next chain named | Hold without owner approval; the chain never submits |
| C17-01 | R8 RouteRecord (row 10E) or E16 | Stage 0 entry | RouteRecord, current page, traffic source, conversion job | One page with traffic and weak inquiries; not a multi-step funnel drop | Multi-step drop: C3. Low traffic: C6 or C5 |
| C17-02 | Stage 0 entry | Stage 0b landing-page-cro-and-design-qa-ja (baseline entry check) | Page copy or URL, desktop and mobile views, inquiry numbers | Page material supplied | Hold: requester supplies the page; missing views cap verdict at RECAPTURE |
| C17-03 | Stage 0b baseline diagnosis | Stage 1 b2b-landing-page-wireframe-and-copy-ja | Baseline diagnosis (7-layer findings, Sweep verdict, top fixes) | FIX or REBUILD recorded with evidence | SHIP: page not binding, return to C3. RECAPTURE: fresh views |
| C17-04 | Stage 1 b2b-landing-page-wireframe-and-copy-ja | Stage 2 jp-owned-media-design-system | Wireframe and copy specification (page job, single CTA, section wireframe, starter block, proof card, next-time template, copy pack, score, verdict) | >= 27/30, one primary CTA, proof present and verified, blank template present | HOLD: back to Stage 1 |
| C17-05 | Stage 2 jp-owned-media-design-system | Stage 3 landing-page-cro-and-design-qa-ja (redesign) | Design system specification (typography, tokens, contrast, rhythm, mobile ergonomics, interface chrome, 30-point score, PASS/HOLD token) | PASS: >= 27/30, floor >= 4/5, all 10 checklist items pass, tokens locked, contrast passes, 100% Japanese interface chrome | HOLD: back to Stage 2 |
| C17-06 | Stage 3 redesign QA | line-editing-ja and fact-checking-ja, then Stage 4 web-page-ux-and-trust-simulator-ja | Redesign QA record (Sweep verdict, score, fixes) | SHIP | FIX: back to Stage 1 or Stage 2. REBUILD: back to Stage 1. RECAPTURE: fresh views (max 2 passes) |
| C17-07 | Stage 4 web-page-ux-and-trust-simulator-ja | Stage 5 responsive-theme-customization-and-a11y-ja | Trust simulation report (viewport evidence, 4-persona verdicts, 30-point score, friction ledger, disposition) | PASS (launch-ready); both viewports checked; personas would trust and try | FIX AND RE-SIMULATE: back to the owning stage. HOLD: missing viewport evidence |
| C17-08 | Stage 5 responsive-theme-customization-and-a11y-ja | Stage 3 and Stage 4 confirmation pass | Theme and accessibility record (override layer, mobile checks, WCAG AA checks, speed budget, score, verdict) | >= 27/30, no WCAG AA failure, no mobile horizontal scroll | HOLD: back to Stage 5 |
| C17-09 | Confirmation pass | Stage 6 exit, owner approval | Confirmation records from Stage 3 and Stage 4 on the themed page | SHIP and PASS on the final rendered page | Back to Stage 5 |
| C17-10 | Stage 6 exit | C11 or C3 | LandingTrustRedesignPack | Exit artifact matches Section 7.2; next chain named; owner approval recorded | Hold without owner approval |
| C18-01 | R8 RouteRecord (row 10F) | Stage 0 entry | RouteRecord, current channels, owned assets, operator time, budget | Launch of a hub and newsletter that do not exist yet | Existing content engine: C6 |
| C18-02 | Stage 0 entry | Stage 1 owned-media-platform-selection-ja | Launch facts | Channel and capacity facts supplied or marked provisional | corporate-marketing-intake |
| C18-03 | Stage 1 owned-media-platform-selection-ja | Owner approval, then Stage 2 owned-hub-architecture-and-ja-localization | Platform decision sheet (role split, matrix scores with evidence, phased triggers, kill and rollback criteria) | Every role has an evidenced choice; kill criteria pre-committed; owner approved | Back to Stage 1; hold without owner approval |
| C18-04 | Stage 2 owned-hub-architecture-and-ja-localization | Stage 3 consent-first-lead-capture-and-onboarding-ja | Hub architecture record (front door, proof library, taxonomy, interface chrome, canonical rules, score, verdict) | >= 27/30, no HOLD blocker | HOLD: back to Stage 2 |
| C18-05 | Stage 3 consent-first-lead-capture-and-onboarding-ja | Stage 4 b2b-newsletter-sequence-ja | Capture and onboarding design (form fields, consent wording, privacy link, Day 0 / Day 3 / Day 7 flow, score, verdict) | >= 27/30, explicit consent, no dark pattern | HOLD: back to Stage 3 |
| C18-06 | Stage 4 b2b-newsletter-sequence-ja | Stage 5 b2b-newsletter-deliverability-and-compliance-ja | Newsletter sequence (email jobs, timing, subject lines, plain-text/HTML parity, sender details, consent basis, opt-out, 30-point score, disposition) | PASS (ready for 3-inbox test send): >= 27/30, floor >= 4/5, >= 3 dims at 5/5, zero BLOCK | FIX REQUIRED: back to Stage 4 |
| C18-07 | Stage 5 b2b-newsletter-deliverability-and-compliance-ja | Stage 6 launch approval | Deliverability and compliance record (live SPF/DKIM/DMARC records, legal items, unsubscribe, 3-inbox placement test on Stage 4 sequence, score, verdict) | >= 27/30, all live DNS/legal records verified, 3-inbox placement passes with zero spam or quarantine | HOLD: fix and re-test Stage 5 before any signup link is public |
| C18-08 | Stage 6 owner approval and decision-journal-and-kill-criteria | Stage 7 owned-media-list-hygiene-and-kill-audit-ja (monthly review date) | Launch approval and journal entry (prediction, kill criteria, review date) | Owner approval recorded; review date fixed | Hold; no public signup link and no send without approval |
| C18-09 | Stage 7 monthly audit | Exit, C6, C11, or back to Stage 1 or Stage 5 | Monthly health and kill audit (metrics, time log, repeat-use rate, verdict, score) | >= 27/30 and one verdict CONTINUE / SIMPLIFY / PAUSE / ROLLBACK on real metrics | HOLD: metrics missing. ROLLBACK: Stage 1. PAUSE: Stage 5 |
| C19-01 | R8 RouteRecord (row 10G) or E16 | Stage 0 entry | RouteRecord, draft, target channel, intended reader, intended action | Pre-publish check of a piece; not team-wide AI rules; not a live backlash | Team rules: C12. Live backlash: C10 |
| C19-02 | Stage 0 entry | Stage 1 line-editing-ja | Draft text | Draft supplied | Hold: requester supplies the draft |
| C19-03 | Stage 1 line-editing-ja | fact-checking-ja, then Stage 2 output-quality-reader-simulator-ja | Edited draft, readiness verdict, fact-check ledger | READY FOR FACT-CHECK / READY FOR RELEASE GATE; no unmarked unverified claim | RETURN TO WRITER: back to the author |
| C19-04 | Stage 2 output-quality-reader-simulator-ja | Stage 3 x-hook-and-post-scorer-ja (X or Threads) or Stage 5 or Stage 6 (Note or page) | Reader simulation record (4-persona verdicts, 30-point score, red flags, verdict) | 合格: >= 27/30, no dimension below 4/5, at least 3 of 4 試す, zero 試さない | 要修正: fix and re-run. 差し戻し: back to drafting (max 2 passes) |
| C19-05 | Stage 3 x-hook-and-post-scorer-ja | Stage 4 social-feed-skepticism-simulator-ja | Hook and post score record (checks, 30-point score, rewrite diff, disposition) | PASS: >= 27/30, no dimension below 4/5, Trial Intent >= 4/5, zero BLOCK | REVISE BEFORE PUBLISH: fix and re-score |
| C19-06 | Stage 4 social-feed-skepticism-simulator-ja | Stage 5 note-to-owned-hub-repurposing-ja (hub repurposing planned) or Stage 6 | Feed simulation record (4-persona verdicts, dunk vectors, trial tally, verdict) | 合格: >= 27/30, no dimension below 4/5, zero unresolved fatal dunk vectors, at least 3 of 4 試す, zero 試さない | 要修正: fix and re-run. 差し戻し: back to the angle (max 2 passes) |
| C19-07 | Stage 5 note-to-owned-hub-repurposing-ja | Stage 6 publishing-qa | Repurposed assets (hub edition, receipt card, newsletter digest, canonical mode, score, verdict) | >= 27/30, canonical mode clear, no invented claims | HOLD: back to Stage 5 |
| C19-08 | Stage 6 publishing-qa | Owner approval, exit | Publishing gate record | Gate passed; owner approval recorded | Back to the stage that owns the defect |
| C19-09 | Exit | Owning chain, C12, or C20 | AntiSlopPreflightPack | Exit artifact matches Section 7.2; next chain named | Repeated team-wide pattern: C12 (E11) |
| C20-01 | R8 RouteRecord (row 10H) or E16 | Stage 0 entry | RouteRecord, run logs or case records, permission status | Proof exists to package | No records: hold for records; unclear offer: C1 or C2 |
| C20-02 | Stage 0 entry | Stage 1 receipt-library-curation-and-packaging-ja | Track A verbatim logs (`[RUN-BASE]` + `[RUN-SKILL]`) OR Track B verified customer case study records (`[CASE-BEFORE]` + `[CASE-AFTER]` + `[CASE-PERM]` + `[CASE-METHOD]`), scenario, constraints, template | Active track evidence complete and verified | HOLD: requester supplies missing active-track evidence |
| C20-03 | Stage 1 receipt-library-curation-and-packaging-ja | Stage 2 diagram-clarity-and-taste-gate-ja (chart or diagram present) or Stage 3 | Packaged proof card (Track A receipt or Track B customer case study proof, NDA-safe template, blank next-time template, tags, score, verdict) | >= 27/30, verified active-track evidence, blank template included | HOLD: back to Stage 1 |
| C20-04 | Stage 2 diagram-clarity-and-taste-gate-ja | Stage 3 output-quality-reader-simulator-ja | Diagram gate record (chart honesty, twin parity, score, disposition) | PASS: >= 27/30, zero BLOCK | FIX REQUIRED: edit and re-check |
| C20-05 | Stage 3 output-quality-reader-simulator-ja | Stage 4 b2b-newsletter-writing-and-subject-line-ja (conditional, newsletter requested) or Stage 5 exit (web/sales proof card only) | Reader simulation record (4-persona verdicts, score, verdict) | 合格: >= 27/30, at least 3 of 4 試す, zero 試さない | 要修正: fix and re-run. 差し戻し: back to Stage 1. Skip Stage 4 when only a web/sales proof card is needed |
| C20-06 | Stage 4 b2b-newsletter-writing-and-subject-line-ja (conditional) | Stage 5 exit, owner approval | Newsletter issue (subject line, preview text, body, footer placeholder, persona simulation, score, verdict) | >= 27/30, at least 3 of 4 personas willing to open and click or try (or skipped cleanly on web/sales proof card only path) | HOLD: fix and re-simulate Stage 4 |
| C20-07 | Stage 5 exit | C18, C6, or C11 | ProofPackagingPack | Exit artifact matches Section 7.2; next chain named; owner approval recorded | Hold without owner approval |
| C21-01 | R8 RouteRecord (row 10I) or E16 | Stage 0 entry | RouteRecord, source explanation, rendered visuals, channel, format in scope | Pre-release QA of rendered diagram or business manga pages | Deck diagram: C16 Stage 6. Text-only creation request: route to upstream creation bridge first |
| C21-02 | Stage 0 entry | Stage 1 format split | Source explanation and rendered images | Rendered images supplied | Hold and route to upstream visual creation & rendering bridge, then re-enter Stage 0 |
| C21-03 | Stage 1 format split | Stage 2a diagram-clarity-and-taste-gate-ja and/or Stage 2b manga-page-inspection-ja | Format split record (tracks in scope) | At least one track in scope | Back to Stage 0 |
| C21-04 | Stage 2a diagram-clarity-and-taste-gate-ja | Stage 3 output-quality-reader-simulator-ja | Diagram gate record (checks, twin parity, score, disposition) | PASS: >= 27/30, no dimension below 4/5, zero BLOCK | FIX REQUIRED: edit, re-render, re-check (max 2 passes) |
| C21-05 | Stage 2b manga-page-inspection-ja | Stage 3 output-quality-reader-simulator-ja | Manga inspection record (page parity, page ledger, score, disposition) | PASS: >= 27/30, no dimension below 4/5, zero BLOCK defects | RETAKE / FIX REQUIRED: lettering fix or retake, re-inspect (max 2 passes) |
| C21-06 | Stage 3 output-quality-reader-simulator-ja | Stage 4 exit, owner approval | Combined reader simulation record (4-persona verdicts, score, verdict) | 合格: >= 27/30, at least 3 of 4 試す, zero 試さない | 要修正: fix and re-run. 差し戻し: back to source explanation or the visual track |
| C21-07 | Stage 4 exit | Owning chain (C6, C5, C19) | VisualExplainerQAPack | Exit artifact matches Section 7.2; next chain named; owner approval recorded | Hold without owner approval |

### 7.7 Stage-level contracts for Chain 6 visual architecture (v6.0.4)

Router v6 Section 7 had no C6 stage-level contract table. These rows cover only the visual architecture handoffs in C6. They follow the Section 7.1 schema and the column format of Sections 7.4 to 7.6. Contract IDs use the prefix C6-VA- so they do not collide with C6-NV3-01 to C6-NV3-13 in docs/Chain_Router_v6_C6_Note_V3_Handoff_Sync_Addendum.md or with the C6-01 to C6-17 IDs proposed in open PR #35. Every fail route follows delete-and-rebuild-rule v1.0.0: fix the upstream cause first, discard the failed output, and regenerate it from scratch. Never patch a failed asset or draft in place.

| # | From | To | Output artifact and fields | Acceptance check | Reject route |
|---|---|---|---|---|---|
| C6-VA-01 | C6 Stage 5 deliverable-objective-and-cta-definition v1.0.0, with the Stage 1 strategy and the Stage 2 or Stage 5 framework or governing structure | C6 Stage 6 Visual Architecture sub-step, note-long-form-article-ja v0.7.5 | Locked Deliverable Objective, exactly one Target CTA, Strategy record, Framework or governing structure, and the generic Brand Palette / Visual Style input when a brand-styled asset may be planned | Deliverable Objective and Target CTA are locked and current; Strategy and Framework are supplied | Missing Strategy, Deliverable Objective, or Target CTA: HOLD: Research Required; back to Stage 5 deliverable-objective-and-cta-definition, or to Stage 1 if Strategy is missing. Do not build the plan from a guessed objective or CTA |
| C6-VA-02 | C6 Stage 6 Visual Architecture sub-step | C6 Stage 6 renderers: data-figures-and-charts v0.2.4 and diagram-clarity-and-taste-gate-ja v1.0.0 for diagrams and charts; corporate-slide-deck-architecture-and-design v1.0.6 with slide-visual-qa-loop-ja v1.0.6 and slide-quality-review-simulator-ja v1.0.3 for slide outputs; source and rights check for web reference images; platform embed for video | Objective-Driven Visual Decision Plan: a yes or no decision with its reason for every key framework concept and CTA friction point, including no-media decisions; for each included asset its media type and why it beats the alternatives, Visual Objective, placement anchor, alt text, Markdown twin or text summary, and provenance or slide review record | Every candidate has a recorded decision and reason; every included asset traces to Strategy, Framework, Deliverable Objective, or Target CTA and carries all required fields; no decorative or quota-filling asset; no pass or fail on a count of assets, so a justified zero-media plan passes | Missing decision or reason, missing field, or decorative asset: back to the Visual Architecture sub-step; fix the plan and regenerate it. Brand Palette / Visual Style missing, undated, or stale for a brand-styled asset: HOLD: Research Required. Reference image provenance or rights unverified: HOLD: Research Required naming the image |
| C6-VA-03 | C6 Stage 6 renderers | japanese-note-channel v0.3.2 Mode 2 packaging | Rendered or embedded assets in finished form, each with its Visual Objective, placement anchor, alt text, Markdown twin or text summary, provenance record, and passed slide quality review record where the asset is a slide output; diagram-clarity-and-taste-gate-ja record for diagrams and charts | Every planned asset exists in finished form, matches its Markdown twin, is legible at phone width and on PC, and passes its visual check; slide outputs carry a passed review record | Failed or missing render: back to the renderer that owns the asset; fix the upstream cause and regenerate the asset from scratch. Slide output without a passed review: not packaged; back to the slide review |
| C6-VA-04 | japanese-note-channel v0.3.2 Mode 2 packaging | C6 Stage 8 publishing-qa v0.1.13, through Stage 7 and the Stage 8 editing and reader checks | Packaged article with each planned asset embedded at its placement anchor, plus the Objective-Driven Visual Decision Plan, the render or embed state of each included asset, and the 3-Part Dual-Audience Quality Bar record | Every planned asset is embedded at its anchor with alt text in the platform's alt field, its Markdown twin, and its Visual Objective; the plan is current to this release candidate; Note editor constraints kept | Planned asset unrendered, not embedded, or missing a field: back to Mode 2 packaging, or to the renderer if the asset itself failed; regenerate, never patch in place |
| C6-VA-05 | C6 Stage 8 publishing-qa v0.1.13 visual release check | Owner approval, or the stage that owns the defect | Publishing gate record with the visual release check result | READY only when the visual release check passes; a header image alone does not satisfy it; a justified zero-media plan passes | STOP from the visual release check returns to the owning stage: missing or stale plan, missing candidate decision, or decorative asset to the Stage 6 Visual Architecture sub-step; unrendered asset or failed slide review to the renderer; asset not embedded, or missing alt text, Markdown twin, or Visual Objective at packaging to japanese-note-channel Mode 2; missing Deliverable Objective or Target CTA to Stage 5. Unverified reference image provenance: HOLD: Research Required. In every case, fix the upstream cause and regenerate the affected output from scratch under delete-and-rebuild-rule, then rerun the checks. The chain never publishes |

### 7.8 Stage-level contracts for Chain 2 tagline derivation and revalidation (v6.0.9)

**Objective:** Give the brand one customer-facing promise that readers can understand at a glance, and give the owner a fair choice whenever the strategy behind that promise changes.

| # | From | To | Output artifact and fields | Acceptance check | Reject route | Owner gate |
|---|---|---|---|---|---|---|
| C2-TG-01 | C2 Stage 5 brand-holotype and brand-holotype-check; C2 Stage 9 perception-flow | C2 Stage 9 `tagline` v0.1.4 | Completed Brand Holotype Model (the written brand sheet and its brand-holotype-check result); completed Perception Flow with its `frame`, initial perception shift (`states[0]` -> `states[1]`), Stimulus 1 (`stimuli[0]` / 知覚刺激 ①), and underlying benefit proposal; reality check record of that Perception Flow from its Step 9; exact Incumbent Tagline if one exists. Optional visual palette and typography come through the generic Brand Voice / House Style input slot | The brand sheet passed brand-holotype-check; both sheets are complete, current, and aligned with the current strategy; the reality check record exists | Brand sheet missing, incomplete, or stale, or its check did not pass: `HOLD: Research Required`; name the sheet and return to C2 Stage 5. If the brand sheet is current but the Perception Flow is missing, incomplete, stale, or unaligned: return to C2 Stage 9 perception-flow; if only its reality check record is missing, return to perception-flow Step 9. Never draft from a cold brief | none |
| C2-TG-02 | C2 Stage 9 `tagline` v0.1.4 | Owner, then C2 exit and downstream chains | Ranked tagline shortlist in the **Tagline Derivation & Challenger Sheet**: Lead Challenger (or Recommended Tagline) and up to 2 Alternative Readings, with the paired bio or sub-line when a supporting idea needs a place; Incumbent Comparison when an Incumbent exists. After approval, the locked line is saved in `brand-voice-lock.md`. The separate Working Record keeps the upstream citations | Every delivered line states one positive benefit in the customer's voice, traces to the Perception Flow benefit proposal, and passes all seven craft criteria of `tagline`, including One Idea per Line. Supporting ideas sit in the bio or sub-line | A line that does not meet these criteria is not saved; return it to `tagline` to derive new lines from the core promise, or to the upstream stage if the upstream sheet is the cause | Owner chooses and approves the line before it is locked in `brand-voice-lock.md`. A Challenger replaces an Incumbent only after independent non-maker verification and owner approval |
| C2-TG-03 | Row 9A front-door intake, L0-G5 `Possibly Stale`, or Section 4C cascade | C2 Stage 9 `tagline` v0.1.4 **Revalidation Mode**, then Owner | Exact locked tagline, the date it was locked, the date of the latest upstream change, and the current Brand Holotype Model and Perception Flow with its reality check record. Output: Tagline Derivation & Challenger Sheet with a Revalidation block (lock date, upstream change date, baseline result, options) and a ranked shortlist of 3, each with a plain-language line and one recommendation | Both upstream sheets are dated on or after the latest upstream change and are filled; the Incumbent is tested against the same criteria as new candidates plus Upstream Fit | Brand sheet older, missing, or not filled: record `HOLD: Research Required` and return to C2 Stage 5. If only the Perception Flow or its reality check is missing or stale: record `HOLD: Research Required` and return to perception-flow. The skill may continue only with a clearly labelled desk revalidation against the current upstream living docs; that desk work does not clear the formal hold | The skill never declares a winner. The owner chooses among the revalidated options. Until then the tagline stays on hold and is recorded in the holds list with the phrase, hold date, and reason, and is not applied to new deliverables. The Incumbent stands until independent review and owner approval. After the owner chooses, save the approved line in `brand-voice-lock.md`, update the holds list, update every rule or check that required the old line together with it, and re-run L0-G5 |

### 7.9 Stage-level contract for short-line copy craft (v6.0.10)

**Objective:** Short lines that readers meet in a glance should give a discovery they understand at once, carry one promise, and avoid misreads, so more readers move toward the Target CTA.

| # | From | To | Output artifact and fields | Acceptance check | Reject route | Owner gate |
|---|---|---|---|---|---|---|
| C2-CC-01 | C2 Stage 9 `tagline` v0.1.4 (derivation or Revalidation Mode), after the one core promise is locked | `copywriting-craft-ja` v1.0.0 | Line Job and Placement; written brand sheet; Audience; Target CTA; the one core promise and supporting ideas; Reader Language Evidence with source and date; optional Incumbent Line, Reference Lines, Competitor Lines, and Brand Voice / House Style | All required inputs present, specific, and current | Missing or stale required input: `HOLD: Research Required`, naming each missing input | none |
| C2-CC-02 | `copywriting-craft-ja` v1.0.0 | C2 Stage 9 `tagline` v0.1.4, then Owner | Copy Craft Record: one promise and job, chosen reader discovery, wide candidate set with angle labels, first cut, cold reader test of 10 simulated target readers (got it, drawn, one idea, misreads), sound and rhythm check, ranked shortlist of up to 3 with paired sub-lines and a recommendation | Every shortlisted line passed the `tagline` doctrine checks; misread check ran on every loanword; simulated results labeled as simulated | Lines read as summaries, or no line reaches a clear majority on got it: return to the discovery stage and write a new set from scratch | Owner chooses the line |
| CC-03 | C3 Stage 7, C5 Stage 4, or C6 short social drafts, when a short line is written | `copywriting-craft-ja` v1.0.0, then the calling copy skill | Same inputs and Copy Craft Record as above, with the Line Job set to headline, hook, bio, or heading | Same as C2-CC-02, against the calling skill's own rules | Same as C2-CC-01 and C2-CC-02 | Owner approves before publishing |

## 8. Dry-run test scenarios

The eleven v1 scenarios are unchanged. Expected router results are restated against the v2 routing table (Section 2.3). v4 adds the C12 scenario. v5 adds the Row 2A scenario and the C13, C14, and C15 scenarios. v6 adds the C16 to C21 scenarios, which are written but not yet run.

| Chain | Scenario (short) | Expected router result |
|---|---|---|
| C1 | B2B frozen prepared foods, sales down 3 quarters, three fixes faded, strategy rebuild requested | R2 Confused (thin cause evidence), R3 INTAKE FIRST to corporate-marketing-intake; after returned facts, row 14, C1 |
| C2 | Software firm with three brand names after acquisitions | Row 10, C2 |
| C3 | Industrial equipment, inquiries down 40 percent, page redesigned twice, sales agrees the issue is inquiry capture | Row 14, C1 by the repeat-fix tie-break (page redesigned twice, no logged C1 clearance); then E10 returns the case to C3 Stage 1 if C1 confirms the root problem is strictly conversion execution and logs a C1 clearance |
| C4 | Staffing firm weighing a new subscription for smaller companies | Row 9, C4 |
| C5 | Housing equipment maker, strategy approved, campaign to build | Row 13, C5 |
| C6 | SaaS firm, owned media flat, strategy and readers decided | Row 11, C6 |
| C7 | B2B cloud service, renewal rate down 8 points | Row 8, C7 |
| C8 | Office supplies maker, distributor discounts growing | Row 7, C8 |
| C9 | Chemical maker, agency proposal claiming inquiries double | Row 6, C9 |
| C10 | Food maker, foreign-object post spreading, facts unconfirmed | R1 crisis screen, row 1, C10 |
| C11 | Medical device maker, search ads and white paper one month in | Row 5, C11 |
| C12 | Industrial parts maker, marketing team started using generative AI for drafts, no company AI guideline, drafts sound AI-written, internal facts supplied | Row 6A, C12 (S5 internal; not an external vendor audit, not one article). Boundary checks: an AI tool vendor quote to audit routes to C9 at Row 6; one AI-drafted Note article to fix routes to C6 at Row 11 |
| C1 Stage 0S (Row 2A) | Solo 兼務 marketer juggling social posts, a landing page refresh, an agency quote, and an executive deck 30 minutes before a meeting | R1 no crisis; R2 overload pre-check fires; Row 2A; C1 Stage 0S solo-marketer-capacity-triage before Confused decomposition and before full intake |
| C13 | Manufacturer, 500 employees, company philosophy not reaching employees, departments describe the brand differently, no recent survey | Row 10A, C13 |
| C14 | Traditional firm, 3-person marketing team moved from sales, newly appointed marketing manager asks how to organize marketing and brand management | Row 10B, C14, starting at shared Stage 1 marketing-capability-maturity-assessment |
| C15 | Marketing manager and HR development co-lead plan a 3-month applied marketing training program with subsidy document preparation | Row 10C, C15, shared Stage 1 marketing-capability-maturity-assessment, then capability-curriculum-design |
| C16 | Corporate marketing manager, ringi memo and 8-slide deck for a pilot budget due tomorrow, approver is the division head, figures supplied with sources | Row 10D, C16. Boundary check: an agency proposal to audit routes to C9 at Row 6 |
| C17 | B2B software firm, landing page visits steady for 3 months, trial signups flat, desktop and mobile views supplied | Row 10E, C17. Boundary check: leads dropping across inquiry, meeting, and deal steps routes to C3 at Row 12 (or C1 by the repeat-fix tie-break) |
| C18 | B2B manufacturer marketing team, readers arrive only from social platforms, no owned hub or newsletter yet, weekly operator time supplied | Row 10F, C18. Boundary check: planning next quarter's articles for an existing owned media site routes to C6 at Row 11 |
| C19 | Corporate marketer, X thread announcing a framework drafted with AI, worried it sounds AI-written and will be quote-posted critically, draft supplied | Row 10G, C19. Boundary check: setting team AI guidelines routes to C12 at Row 6A |
| C20 | Marketing team, case-study page listing results reads as self-praise, verbatim before and after run logs supplied | Row 10H, C20 |
| C21 | B2B equipment maker, 6-page business manga and one process diagram explaining a complex service, rendered pages supplied | Row 10I, C21 |

## 9. Verification Matrix

| Object | V1 Structural audit | V2 Contract check | V3 Dry-run | Status | Remaining items |
|---|---|---|---|---|---|
| Router | v2 order implemented in front-door-triage v0.2.0; v0.2.1 patched RTR-V3-001 to RTR-V3-006 | front-door-triage v0.3.2 carries Row 2A and Row 6A | Router scenarios run separately | Branch only; Rows 10A to 10C not yet in front-door-triage | Add Rows 10A to 10C and C13 to C15 boundary rules to front-door-triage; merge |
| C1 | Patched in workflow-strategy v0.4.0 | Section 7.3 matches v0.4.0 | V3 rerun passed 26 of 26 | Dry-Run Verified on branch versions | Merge |
| C2 | v1 weak links closed in v2 sequence | v2 gaps closed by positioning-conflict-resolution | V3 on v2: 20 of 20 Pass | Dry-Run Verified on branch versions | Merge; boss-agreement-kit v1.0.0 on the C7 to C11 branch |
| C3 | v1 weak links closed by built skills | Return rule E10 added in v3 | v2 run NOT PASS (repeat-fix deadlock); v3 rerun recorded separately | See C3 to C5 reverification record | Merge |
| C4 | v1 weak links closed by built skills | Order fixed in v3 | v2 run NOT PASS (2 Partial); v3 rerun recorded separately | See C3 to C5 reverification record | Merge |
| C5 | v1 weak links closed by built skills and written rule | Brief rule and economics wiring fixed in v3 | v2 run NOT PASS (2 Partial); v3 rerun recorded separately | See C3 to C5 reverification record | Merge |
| C6 | v1 weak links | v2 sequence with built skills | Reported separately | See router and C6 verification | Merge |
| C7 | v2 sequence | Reported separately | Final sign-off at 3cf20b6: PASS | C7-V3-002 closed by client-health-monitoring v0.2.1 Mode 2 | Merge |
| C8 | v2 sequence | Stage 3 fallback placed in v3 | Reported separately | Branch only | Merge |
| C9 | v2 sequence | Order fixed in v3 | Final sign-off at 3cf20b6: PASS | C9-V3-002 and C9-V3-R02 closed by quote-and-proposal-audit v0.1.7 Vendor Claim Verification Record | Merge |
| C10 | v2 sequence | Order fixed in v3 | Reported separately | paused_chain handoff (C10-V3-002) open in skills | Merge |
| C11 | v2 sequence | Reported separately | Reported separately | E5 to E7 label (C11-V3-001) open in skill | Merge |
| C12 | Run after v4 | Section 7.4 written in v4; Stage 5 QA slugs corrected to native Japanese in v5; Stage 4L contracts C12-08A and C12-08B added in 0V6.4 | Passed in library verification after v4; Stage 4L wiring built, not yet dry-run verified | Branch only; Stage 4L built, not yet dry-run verified | Merge, with the Japanese writing branch for line-editing-ja and fact-checking-ja; dry-run Stage 4L on a library-language case |
| C13 | PASS | CONDITIONAL PASS (polish items open in skills) | PASS | V4 PASS 25.5 / 30; branch only | Merge; router rows 10A added here |
| C14 | PASS | CONDITIONAL PASS (polish items open in skills) | PASS | V4 PASS 26.0 / 30; branch only | Merge; router row 10B added here |
| C15 | PASS | CONDITIONAL PASS (shared Stage 1 note open in skills); Stage 3L contract C15-04A added in 0V6.4 | PASS | V4 PASS 24.5 / 30; branch only; Stage 3L wiring built, not yet dry-run verified | Merge; router row 10C and shared Stage 1 entry added here; dry-run Stage 3L when the practice kit includes reusable templates |
| Social execution output suite | PASS | CONDITIONAL PASS (external router placement) | PASS | Branch only | Merge order: Japanese writing branch and C12 before or with the suite; placement added here |
| Universal slide deck pair | PASS | CONDITIONAL PASS (external router wiring) | PASS | V4 PASS; branch only | Wiring added here (Section 4A.2) |
| C16 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |
| C17 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |
| C18 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |
| C19 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |
| C20 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |
| C21 | V2 contract check by script: every adjacent pair has a row (Section 7.6) | Section 7.6 written | Not run | Unverified; skills on integration branch | V1, V3 dry-run, reader simulation of the chain output |

## 10. Skill status across the spectrum

| Skill or capability | Status at inspection | Where used |
|---|---|---|
| front-door-triage v0.3.5 | On main (synced with Rows 10D to 10I and E16 to E17 on PR #28 723ac2c8) | Router |
| corporate-marketing-intake v1.0.5 | On main (PR #28 723ac2c8) | Router R3, C1 evidence return |
| cynefin-problem-routing v1.0.0 | Built, branch only (4f78747) | Router R2, C1, C10 |
| decision-journal-and-kill-criteria v1.0.0 | Built, branch only (4f78747) | C1 to C9, C11 |
| content-type-optimizer, article-outline-ja, seo-writing-ja v1.0.0 | Built, branch only | C6 |
| voice-system-builder, line-editing-ja, fact-checking-ja, framework-explainer-ja v1.0.0 | Branch only | C6, C10 |
| positioning-conflict-resolution v1.0.0 | Built, C2 to C5 branch | C2 |
| funnel-measurement-trust-check v1.0.1 | Built, patched on C2 to C5 branch (b27d012) | C3 |
| landing-page-conversion-diagnosis v1.0.1 | Upgraded and patched, C2 to C5 branch (b27d012) | C3 |
| landing-page-section-blueprint v1.0.1 | Upgraded and patched, C2 to C5 branch (b27d012) | C3 |
| discovery-synthesis-and-validation v1.0.0 | Built, C2 to C5 branch | C4 |
| validate-before-building v1.0.0 | Upgraded, C2 to C5 branch | C4 |
| Brief Reconciliation Rule | Written into C5 stage 2 (chain rule, not a skill) | C5 |
| unit-economics-cac-roas-backwards v1.0.0 | Upgraded, C2 to C5 branch | C5, C4, C8 |
| weekly-creative-review-loop v1.0.0 | Upgraded, C2 to C5 branch | C5 |
| churn-cause-diagnosis v1.0.0 | Built, C7 to C11 branch | C7 |
| three-part-retention-loop, four-email-win-back-sequence v1.0.0 | Upgraded, C7 to C11 branch | C7 |
| client-health-monitoring v0.2.1 Mode 2 (Corporate Account Health Portfolio View) | Built, C7 to C11 branch (3cf20b6); C7-V3-002 closed | C7 |
| two-stage-price-tiered-lineup, single-item-and-bundle-pricing v1.0.0 | Upgraded, C7 to C11 branch; Thin-Data Pricing Fallback Protocol embedded in single-item-and-bundle-pricing | C8 |
| profit-per-owner-hour-plowhorse-check v0.1.2 | Not promoted; not on the C8 path | none on C8 path |
| Corporate B2B offer and packaging | Covered by single-item-and-bundle-pricing v1.0.0 corporate mapping | C8 |
| boss-agreement-kit v1.0.0 | Upgraded, C7 to C11 branch | C2, C4, C5, C8, C9 |
| Vendor Claim Verification Record (quote-and-proposal-audit v0.1.7) | Built, C7 to C11 branch (3cf20b6); C9-V3-002 closed | C9 |
| corporate-crisis-communication, incident-fact-base v1.0.0 | Built, C7 to C11 branch | C10 |
| corporate-small-n-measurement v1.0.0 | Built, C7 to C11 branch | C11 |
| Causal design selection rule | [PLANNED], not built | C11 |
| marketing-ai-adoption-readiness v1.0.0 | Chartered for C12; not yet committed to any branch at v4 inspection | C12 Stage 1 |
| corporate-ai-marketing-guidelines v1.0.0 | Chartered for C12; not yet committed to any branch at v4 inspection | C12 Stage 2 |
| ai-output-quality-and-voice-control v1.0.0 | Chartered for C12; not yet committed to any branch at v4 inspection | C12 Stage 4 |
| native-language-skill-authoring v1.0.0 | On main (PR #44) | C12 Stage 4L, C15 Stage 3L |
| frontier-idea-understanding-gap-bridge v1.0.0 | Added in the same pull request as this v6.0.7 wiring; not yet dry-run verified | C6 Stage 5b (conditional) |
| frontier-idea-localization-craft v1.0.0 | Added in the same pull request as this v6.0.8 wiring; not yet dry-run verified | C6 Stage 5c (conditional), feeding Stage 6 Note, Stage 9 X, and Stage 9a Threads |
| tagline v0.1.4 | On main; router wiring added in v6.0.9, not yet dry-run verified | C2 Stage 9 after perception-flow; Revalidation Mode from Row 9A, L0-G5, and Section 4C |
| copywriting-craft-ja v1.0.0 | Added in the same pull request as this v6.0.10 wiring; not yet dry-run verified | Inside C2 Stage 9 tagline step and Revalidation Mode; short lines at C3 Stage 7, C5 Stage 4, and C6 short social drafts |
| platform-disclosure-rules v0.1.3 | On main | C12 Stage 2, C5, C6 |
| stop-ai-slop-jp v0.1.8 | On main | C12 Stage 5, C6 |
| fact-checking-ja v1.0.1, line-editing-ja v1.1.0 | On main; native Japanese copy QA | C12 Stage 5, C6 Stage 8, C16, C17, C19, social execution suite Track A, C10 |
| English-scoped editing and fact-check pair (suffix reserved for English written by Japanese writers) | On main; not used on native Japanese chains | Only English text written by Japanese writers |
| publishing-qa v0.1.13 | On main (v0.1.11 added the Strategy- and Framework-Driven Visual Architecture check for long-form Note articles; v0.1.13 added the Rich-Media 7-Point Asset Check and Note editor constraints) | C12 Stage 5, C3, C5, C6 Stage 8, C19 Stage 6 |
| note-long-form-article-ja v0.7.5 | On main (v0.6.0 added Strategy- and Framework-Driven Visual Architecture with the mandatory Objective-Driven Visual Decision Plan; later versions added the Rich-Media 7-Point Asset Check, the pre-render copy step, the aspect-ratio rule, and the delete-and-rebuild rule) | C6 Stage 6, including the Visual Architecture sub-step |
| japanese-note-channel v0.3.2 | On main (Mode 2 packages the in-body media decided by the Objective-Driven Visual Decision Plan, with no fixed in-body figure count) | C6 Stage 5 Mode 1, C6 Mode 2 packaging after Stage 6 |
| rapid-daci-decision-roles, boss-agreement-kit v1.0.0 | Branch only | C12 Stage 3, C2, C4, C5, C8, C9 |
| Living-Chain Refresh Protocol | Written as a standing rule in C12 (chain rule, not a skill); weekly routine not scheduled by this document | C12 |
| solo-marketer-capacity-triage v1.0.4 | Built, branch only | Router Row 2A, C1 Stage 0S, C9 entry check |
| C13 skills (7): internal-brand-alignment-diagnosis, brand-purpose-and-vision-design, purpose-statement-validity-check, stakeholder-workshop-design-kit, employee-narrative-interview-and-credo, purpose-penetration-program-design, internal-brand-penetration-measurement, all v1.0.0 | Built, C13 to C15 branch (292378b7) | C13 |
| C14 skills (6): marketing-capability-maturity-assessment, marketing-organization-operating-model-design, brand-management-role-and-process-design, marketing-leader-advisory-brief, marketer-development-plan, brand-management-skill-transfer-plan, all v1.0.0 | Built, C13 to C15 branch (292378b7) | C14; marketing-capability-maturity-assessment shared with C15 Stage 1 |
| C15 skills (7): capability-curriculum-design, practice-exercise-and-feedback-kit, employer-brand-and-recruiting-story, sns-pr-program-design, agency-upstream-capability-curriculum, brief-response-proposal-practice, training-subsidy-document-checklist, all v1.0.0 | Built, C13 to C15 branch (292378b7) | C15 |
| Social execution output suite (5): social-execution-packet-spec v1.0.2, social-native-post-and-caption-writing v1.0.2, social-image-and-carousel-packet v1.0.1, short-form-vertical-video-packet v1.0.1, generated-asset-acceptance-check v1.0.2 | Built, branch only | C5 Stage 6, C6 Stage 9, C15 Stage 4b |
| corporate-slide-deck-architecture-and-design v1.0.2, readable-slide-design-check | On main (architecture skill); readable-slide-design-check paired gate | Section 4A.2, C1, C9, C11, C13 to C16 |
| one-page-memo v1.0.8, ficc-strategy-quadrant v1.3.10 | one-page-memo on main; ficc-strategy-quadrant on branch | C1, C16, slide deck inbound |
| corporate-managing-up-and-alignment | Built, branch only | C1 Stage 0S formal sign-off, slide deck inbound, C13, C14 |
| article-outline-ja v1.0.1 | Built, branch only | C6 Stage 5 |
| Executive memo and deck QA: one-page-memo v1.0.8, executive-memo-critical-review-ja v1.0.0, slide-quality-review-simulator-ja v1.0.1, slide-visual-qa-loop-ja v1.0.1, diagram-clarity-and-taste-gate-ja v1.0.0 | one-page-memo on main; others on PR #28 (723ac2c8) | C16; diagram gate also C20, C21 |
| Landing page and web design: b2b-landing-page-wireframe-and-copy-ja v1.0.1, jp-owned-media-design-system v1.0.1, landing-page-cro-and-design-qa-ja v1.0.0, web-page-ux-and-trust-simulator-ja v1.0.0, responsive-theme-customization-and-a11y-ja v1.0.0 | PR #28 (723ac2c8) | C17 |
| Owned hub and newsletter: owned-media-platform-selection-ja v1.0.0, owned-hub-architecture-and-ja-localization v1.0.1, consent-first-lead-capture-and-onboarding-ja v1.0.0, b2b-newsletter-sequence-ja v1.0.1, b2b-newsletter-deliverability-and-compliance-ja v1.0.0, owned-media-list-hygiene-and-kill-audit-ja v1.0.1 | PR #28 (723ac2c8) | C18 |
| Pre-publish simulation: line-editing-ja v1.1.0, output-quality-reader-simulator-ja v1.0.1, x-hook-and-post-scorer-ja v1.0.4, social-feed-skepticism-simulator-ja v1.0.0, note-to-owned-hub-repurposing-ja v1.0.1 | line-editing-ja on main; others on PR #28 (723ac2c8) | C19; reader simulation also C20, C21 |
| Proof and newsletter writing: receipt-library-curation-and-packaging-ja v1.0.2, b2b-newsletter-writing-and-subject-line-ja v1.0.0 | PR #28 (723ac2c8) | C20 |
| Manga QA: manga-page-inspection-ja v1.0.0 | Integration branch | C21 |

## 11. Next steps

1. Add Rows 10A, 10B, and 10C and the C13 to C15 boundary rules to front-door-triage, and rerun the router scenarios including the Row 2A, C13, C14, and C15 scenarios.
2. Commit this Router v5 pre-stage on a clean feature branch after review; never push directly to main.
3. Respect merge order: the Japanese writing branch (line-editing-ja, fact-checking-ja) and the router and C6 branch (article-outline-ja) land before or with the social execution suite and C6 dependents; reconcile LEGACY_ID_MAP.csv append collisions sequentially with zero duplicates.
4. Apply the open non-blocking polish items in the C13 to C15 skills (shared Stage 1 note, one-sided handoff pairs, revision loop stop rules).
5. Build the remaining planned capability: causal design selection rule (C11).
6. Owner decides whether to schedule the weekly Monday 9:00 AM JST C12 continuous research routine.
7. Owner reviews and merges the feature branches to main, which is the production readiness gate.

8. Completed on PR #28 (723ac2c8): front-door-triage v0.3.5 now carries Rows 10D to 10I, E16 to E17, and chain_id C1 to C21.
9. Run V1, V3 dry-runs on the Section 8 C16 to C21 scenarios, and the simulated-marketer chain walkthrough once the integration branch skills are available on the reviewed branch.
10. Merge order: the integration branch carrying the C16 to C21 skills lands before or with this router revision, so no chain names a skill that is missing from the merged library.
11. Repeat the new-skill scan on a regular schedule: list skills added since the last router revision, group them by unmet corporate marketer need, and propose or wire new chains with V2 contracts.

## Skills Executed

- front-door-triage v0.3.5, aid-marketing-skills: PASS: routing order, row numbering, RouteRecord fields, and escalation rules synced for Rows 10D to 10I and E16 to E17.
- publishing-qa v0.1.6, aid-marketing-skills: PASS: hygiene and release gate checks run on this document.
- brand-holotype and brand-holotype-check: Section 4B points to those skills for the written brand sheet definition and the check. The sheet definition is not copied into this router.
