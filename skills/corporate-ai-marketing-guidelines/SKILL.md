---
name: corporate-ai-marketing-guidelines
legacy_id: SK-AI-002
version: "1.0.4"
description: "Corporate marketing AI governance and usage rules for Japanese in-house teams. Covers tool-agnostic data confidentiality tiers, copyright/IP guardrails, Japanese regulatory and platform disclosure rules (citing platform-disclosure-rules), enterprise privacy settings vs. public/consumer tiers, mandatory rapid-daci-decision-roles and boss-agreement-kit sign-off before rollout, and the standing weekly Living-Chain Refresh Protocol."
---

# Corporate AI Marketing Guidelines (Governance and Usage Rules)

## F1 Header block
Skill ID: this skill | Skill: Corporate AI Marketing Guidelines (Governance and Usage Rules) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-28) | Scope: Stage 2 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams.
Scope statement: this skill produces only the eight-field Draft AI Marketing Guideline and Governance Pack specified at F3 (scope and permitted/prohibited use tiers, data confidentiality and input classification, copyright/IP and commercial-use guardrails, Japanese regulatory and platform disclosure rules, tool-agnostic security vetting and incident handling, mandatory Stage 3 governance sign-off gate via `rapid-daci-decision-roles` and `boss-agreement-kit`, standing weekly Living-Chain Refresh Protocol, and Stage 2 to Stage 3/4 handoff contract with boss-ready line). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or vendors, and governs privacy settings, contractual terms, and human review duties across whatever tool or model the organization uses. It does not replace legal counsel on binding contracts, does not audit external vendor quotes (Chain C9), and does not build text-drafting style standards (Stage 4 `ai-output-quality-and-voice-control`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] library original corporate AI governance protocol for Chain C12 in Marketer Problem-Spectrum Chain Router v4 (2026-12-28), integrating `platform-disclosure-rules` (v0.1.3) for disclosure and stealth-marketing compliance, `rapid-daci-decision-roles` and `boss-agreement-kit` (v1.0.0) for Stage 3 Owner Mandate lock, and `decision-journal-and-kill-criteria` for post-approval commitment tracking.
- Tool and model neutrality rule: all governance rules are written as verifiable contractual, privacy-setting, and workflow requirements (for example, enterprise privacy-protected tier with training opt-out vs. public/consumer tier), never tied to a named AI model or vendor.
- Evidence labels: [SUPPLIED] Stage 1 `AI Adoption Readiness Record`, existing company security/legal policies, and named approvers; [PUBLIC] verified Japanese statutory or platform policy requirements checked with date (for example, Act against Unjustifiable Premiums and Misleading Representations / 景品表示法 and stealth-marketing notice / ステルスマーケティング告示); [Local] local governance structure and refresh protocol.
- Absent company policy inputs are written "not supplied" (材料なし) and flagged as mandatory legal/security review items before Stage 3 sign-off, never invented.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Corporate AI Marketing Guidelines (Governance and Usage Rules)** (`corporate-ai-marketing-guidelines`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Corporate marketing AI governance and usage rules for Japanese in-house teams. Covers tool-agnostic data confidentiality tiers, copyright/IP guardrails, Japanese regulatory and...):

1. **Current org structure, roles, and workload baseline**: Verified headcount, role charters, decision-rights map, and time-allocation audit across internal staff and external partners (dated within 90 days).
2. **Skill-maturity and capability-gap diagnosis**: Dated team self-assessments, manager evaluations, or work-sample audits showing concrete skill gaps (dated within 6 months).
3. **Business strategy and marketing-mandate alignment**: Confirmed 12-month commercial priorities, executive expectations, and budget/hiring constraints (current fiscal year).
4. **Existing workflow, tooling, and governance inventory**: Current approval paths, external-partner contracts, and policy or compliance requirements (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (org/workload baseline audit, skill-gap work-sample assessment, and leadership mandate/budget confirmation). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Field 1. Scope, covered teams, and permitted vs. prohibited use tiers:
- Anchor directly to the Stage 1 `AI Adoption Readiness Record` from `marketing-ai-adoption-readiness` (verify `readiness_verdict` is `GO TO GUIDELINES` or `PILOT ONLY (PROBE FIRST)`; if Stage 1 returned `HOLD / NO-GO`, stop and return to Stage 1).
- Define who the guideline covers (in-house marketing staff, contractors, and agency partners handling company assets under company rules).
- Separate usage into three clear operational tiers:
  - **Permitted (HITL required)**: workflows approved as `AI-CANDIDATE (HITL)` in Stage 1, strictly inside approved enterprise privacy-protected accounts with mandatory human review.
  - **Restricted / Human-Only**: workflows marked `HUMAN-ONLY` in Stage 1 (for example: final legal claims, unverified customer promises, executive crisis statements, primary research fabrication).
  - **Strictly Prohibited**: unapproved shadow-AI accounts, entering Red-tier data into public/consumer AI tiers, publishing unreviewed AI outputs, or bypassing named human reviewers.

Field 2. Data confidentiality and input classification (Green / Amber / Red tiers):
- Classify every marketing input before entry into any AI tool:
  - **Green (Public / Non-Confidential)**: already-published website copy, public press releases, generic structural templates, anonymized public queries. Permitted in approved accounts with standard HITL review.
  - **Amber (Internal Non-PII)**: internal campaign plans, draft owned-media briefs, non-public aggregated metrics without customer identifiers. Permitted ONLY in company-approved enterprise privacy-protected tiers where contractual zero-training / data-opt-out terms are verified; prohibited on public/consumer tiers.
  - **Red (Strictly Restricted)**: personally identifiable information (PII / 個人情報), individual customer or CRM records, unreleased financial results, M&A or unannounced product specs, NDA-bound partner materials, and authentication credentials. Strictly prohibited from external AI input unless explicitly cleared in writing by Legal and Information Security under a dedicated isolated environment.
- Require redaction/anonymization verification before any Amber-tier material is pasted into an approved workspace.

Field 3. Copyright, IP, and commercial-use guardrails:
- **Training opt-out and retention**: verify that the active account tier disables model training on company inputs and outputs under commercial enterprise terms.
- **Originality and similarity check**: prohibit prompting to imitate a living creator's distinctive copyrighted style, third-party trademarks, or competitor proprietary copy verbatim; require human similarity/originality review before external publication.
- **Third-party assets**: prohibit uploading licensed stock assets, external research reports, or partner creative files whose license terms forbid AI processing.
- **Commercial-use and rights clarity**: confirm commercial-use rights under the organization's approved workspace terms and note that purely machine-generated material without substantive human creative contribution may carry limited copyright protection; require documented human editorial direction and revision on key brand assets.

Field 4. Japanese regulatory and platform disclosure rules:
- Wire `platform-disclosure-rules` as a mandatory check for all public-facing AI-assisted marketing outputs (and `honesty-and-ai-disclosure` conditionally when customer-facing AI disclosure wording is needed).
- **Act against Unjustifiable Premiums and Misleading Representations (景品表示法)**: every product performance claim, comparison, statistic, or customer benefit in an AI-assisted draft must be substantiated by verified primary evidence before release (no unverified superlatives or invented proof).
- **Stealth-marketing rules (ステルスマーケティング告示)**: PR, sponsored, or affiliated posts assisted by AI carry the exact same clear disclosure duties as human-written posts.
- **Platform AI-content labels**: apply required platform-specific synthetic/AI-generated media labels (for realistic images, audio, video, or disclosures required by publishing platforms) before publication.
- **No fabricated reviews or testimonials**: strictly ban generating fake customer quotes, synthetic case-study personas presented as real customers, or unverified employee endorsements.

Field 5. Tool-agnostic security vetting and incident handling checklist:
- Define the minimum security and privacy vetting checklist required before Information Security / IT approves any AI workspace for marketing use (strictly tool-agnostic, zero vendor or model names):
  1. **Enterprise privacy tier vs. public/consumer tier**: written enterprise terms confirming inputs/outputs are excluded from model training.
  2. **Data retention and deletion**: documented retention window and contractual deletion controls.
  3. **Access governance**: company-managed accounts, role-based access, SSO/MFA, and audit logging.
  4. **Shadow-AI prohibition**: clear rule against personal/free consumer accounts for company work, paired with an approved request path so staff are not pushed underground.
- **Incident handling and C10 escalation**: if an accidental confidential data input, copyright dispute, or public backlash over an AI-generated claim occurs, stop distribution immediately, log the exact facts, notify Legal/Security, and escalate live public incidents immediately to **Chain C10** (`incident-fact-base` -> `corporate-crisis-communication`) under rule **E2**, then return to C12 to patch the guideline.

Field 6. Mandatory Stage 3 governance sign-off gate (before rollout):
- State explicitly as a hard gate: **no team-wide rollout, tool purchase commitment, or live operational use under this guideline starts until Stage 3 governance sign-off is locked.**
- Required Stage 3 sequence:
  1. Run `rapid-daci-decision-roles` to name exactly one **Decider** and the formal **Approver(s)** (Marketing Lead, Legal/Compliance, Information Security) for the guideline.
  2. Run `boss-agreement-kit` (v1.0.0) to lock the **Owner Mandate**: exact rollout scope (full vs. pilot-only), non-negotiable red lines, named Approver and Driver, and human review duties.
  3. Obtain recorded Owner approval of the guideline and rollout scope.
  4. Record the commitment in `decision-journal-and-kill-criteria` with explicit leading indicators, review date, and kill criteria (conditions that pause or roll back AI usage).

Field 7. Standing Living-Chain Refresh Protocol (weekly continuous research loop):
- Embed the standing **Living-Chain Refresh Protocol** so corporate AI guidelines and quality assumptions never go stale:
  1. **Monitor (weekly, Monday 9:00 AM JST)**: run the weekly C12 continuous research check across three strictly tool-agnostic areas: (a) Japanese AI governance, statutory guidance, stealth-marketing enforcement, and platform disclosure policy shifts; (b) corporate marketing AI adoption practices and governance failure lessons reported by Japanese organizations; and (c) shifts in general generative AI capability boundaries, privacy-term standards, and recurring Japanese AI-phrasing / quality drift patterns logged from Stage 4/5. Record every finding with primary source and date; unsourced findings are never used.
  2. **Compare and log**: compare each sourced finding against the current versions of C12 skills (`marketing-ai-adoption-readiness`, `corporate-ai-marketing-guidelines`, `ai-output-quality-and-voice-control`) and shared checks (`platform-disclosure-rules`, `stop-ai-slop-jp`, `fact-checking-ja`, `line-editing-ja`, `publishing-qa`), writing a weekly **C12 Refresh Log** with one verdict per finding: `NO CHANGE`, `SKILL UPDATE REQUIRED`, or `NEW SKILL REQUIRED`.
  3. **Trigger thresholds**: any statutory/regulatory change, platform disclosure policy change, new data-privacy risk class, or repeated quality-drift pattern (2+ logged recurrences) triggers an immediate guideline/skill revision without waiting for the next cycle.
  4. **Zero-winging rule**: if a guideline rule or C12 skill is outdated against the latest C12 Refresh Log, hold affected rollout steps until updated.
  5. **Mandate notice**: any guideline revision that alters a locked Owner Mandate (scope, red lines, or data tiers) must be re-approved by the named Owner before taking effect.

Field 8. Handoff contract, boss-ready line, and next action:
- Emit the **Draft AI Marketing Guideline with Disclosure Rules** handoff to Stage 3 (`rapid-daci-decision-roles` -> `boss-agreement-kit` -> `decision-journal-and-kill-criteria`) and, once locked, to Stage 4 (`ai-output-quality-and-voice-control`), carrying: `permitted_workflows`, `input_classification_rules`, `disclosure_requirements`, `security_vetting_checklist`, `pending_legal_security_checks`, `mandate_lock_status` (`PENDING OWNER LOCK`), and `refresh_log_baseline`.
- Provide one boss-ready sentence summarizing the red lines, privacy tier rule, and sign-off gate, plus one concrete action for this week naming who executes it and what Owner decision unlocks rollout.

Credit line, written exactly as the last line of the framework output:
出典：corporate-ai-marketing-guidelines「コーポレートAIマーケティング・ガイドライン（社内利用ルールとガバナンス設計）」はライブラリの独自メソッドです。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AG1. Does Field 1 anchor directly to Stage 1 `AI Adoption Readiness Record` and refuse to proceed if Stage 1 returned `HOLD / NO-GO`?
- AG2. Does Field 2 define clear Green / Amber / Red input tiers separating enterprise privacy-protected tiers (training opt-out) from prohibited public/consumer tiers?
- AG3. Do Fields 3 and 4 cover copyright/IP guardrails, 景品表示法 substantiation, stealth-marketing disclosure, and platform AI-content labels citing `platform-disclosure-rules`?
- AG4. Is Field 5 strictly tool-agnostic and model-agnostic (zero specific AI model names, vendor names, or model comparisons), with a clear C10 incident escalation path?
- AG5. Does Field 6 hard-gate rollout behind `rapid-daci-decision-roles`, `boss-agreement-kit` Owner Mandate lock, recorded Owner approval, and `decision-journal-and-kill-criteria`?
- AG6. Does Field 7 include the full standing weekly Living-Chain Refresh Protocol (Monday 9:00 AM JST check, C12 Refresh Log verdicts, trigger thresholds, zero-winging rule, Owner Mandate notice) using canonical native Japanese slugs (`fact-checking-ja`, `line-editing-ja`)?
- AG7. Are zero facts or legal clearances invented, missing company policies marked "not supplied" / 材料なし, and the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Naming, ranking, comparing, or recommending specific AI models or model vendors; permitting team-wide rollout before Stage 3 `rapid-daci-decision-roles` and `boss-agreement-kit` Owner Mandate lock; presenting this guideline as binding legal advice without Legal/Security review; allowing Red-tier PII or confidential data into public/consumer AI tiers; auditing external AI-vendor quotes or contracts (belongs to C9); writing text-style or editing rules inside Stage 2 (belongs to Stage 4 `ai-output-quality-and-voice-control`); inventing statutory citations or company policy approvals.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no vendor/model comparison tables, and no drafting prompts inside Stage 2.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming or recommending a specific AI model or vendor, or skipping the Stage 3 mandate lock.
- D10/D11 (structure): omitting any of the eight F3 fields, data tiers, disclosure rules, or Living-Chain Refresh Protocol elements.
- D13 (scope drift): drafting Stage 4 prompt/voice standards or conducting C9 vendor contract audits inside Stage 2.
- D17 (strength inflation): marking legal or security clearance as approved when not supplied.
- D19 (fact provenance): inventing statutory rules or company security approvals without supplied source.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 8, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AG1 to AG7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified corporate AI marketing guideline document is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is requested and rendering is available, verify readability, zero clipping/overlap, `#FFFFFF` ground, `#111111` text, and single `#C62128` accent.

## F10 Test hooks
- T1 (Missing Stage 1 clearance): Requester asks for guidelines after Stage 1 issued `HOLD / NO-GO` -> Field 1 halts and returns to `marketing-ai-adoption-readiness`.
- T2 (Full corporate guideline build): B2B SaaS team with `GO TO GUIDELINES` and customer CRM data -> Field 2 locks CRM/PII as Red tier, Field 4 wires `platform-disclosure-rules`, Field 6 gates rollout on `rapid-daci-decision-roles` + `boss-agreement-kit`, Field 7 establishes the weekly Monday 9:00 AM JST Living-Chain Refresh Protocol.
- T3 (Live AI data leak or backlash): Incident already public -> Field 5 triggers E2 escalation to Chain C10 (`incident-fact-base`) before guideline revision.
- T4 (Model-neutrality check): Requester asks which AI vendor to buy -> Field 5 applies tool-agnostic security criteria only and redirects any external vendor proposal audit to C9.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where handoff contracts, disclosure checks, governance lock, or refresh protocol require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Procedure
1. Verify Stage 1 `AI Adoption Readiness Record` (`GO TO GUIDELINES` or `PILOT ONLY`) and existing company legal/security policies.
2. Define operational scope and Permitted / Human-Only / Strictly Prohibited tiers (Field 1).
3. Establish Green / Amber / Red input classification separating enterprise privacy-protected tiers from public/consumer tiers (Field 2).
4. Set copyright/IP and commercial-use guardrails (Field 3) and wire `platform-disclosure-rules` + Japanese statutory disclosure duties (Field 4).
5. Write the tool-agnostic security vetting checklist and C10 incident escalation path (Field 5).
6. Lock the mandatory Stage 3 sign-off gate (`rapid-daci-decision-roles` -> `boss-agreement-kit` -> Owner approval -> `decision-journal-and-kill-criteria`) (Field 6).
7. Embed the standing weekly Living-Chain Refresh Protocol with explicit trigger thresholds and zero-winging rule (Field 7).
8. Emit the Stage 2 handoff contract, boss-ready line, and next action (Field 8); run F4 self-check (AG1 to AG7), verify zero model/vendor names, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Elements
1. Scope and permitted vs. prohibited use tiers
2. Data confidentiality and Green/Amber/Red input classification
3. Copyright, IP, and commercial-use guardrails
4. Japanese regulatory and platform disclosure rules (`platform-disclosure-rules`)
5. Tool-agnostic security vetting and C10 incident escalation
6. Stage 3 governance sign-off gate (`rapid-daci-decision-roles` + `boss-agreement-kit`)
7. Standing weekly Living-Chain Refresh Protocol
8. Handoff contract, boss-ready line, and next action

## Changelog
- v1.0.3 (2026-12-28, BC-R3-001): Switched the operational shared-check slugs in the weekly Living-Chain Refresh Protocol (L69, L88) from `fact-checking-je` / `line-editing-je` to the canonical native Japanese QA slugs `fact-checking-ja` / `line-editing-ja`. `-je` stays scoped to English written by Japanese writers. Merge dependency: `feat/ja-writing-and-voice-skills-20261228` (`cd522970`), which carries `line-editing-ja` / `fact-checking-ja` v1.0.1, merges into main first. Earlier changelog entries below are kept as history.
- v1.0.1 (2026-12-28, UX-C12-02): Converted terminal PNG hard gate to dual-mode (copy-pasteable Japanese Markdown default + optional PNG); aligned canonical Stage 5 slugs (`line-editing-je`, `fact-checking-je`); added 3-4 plain-Japanese questions/turn cap and Stage 1 Provisional Skeleton passthrough.
- v1.0.2 (2026-12-28, BC-R2-003): Marked the terminal PNG optional in AG7 and Procedure step 8 (copy-pasteable Japanese Markdown record is the default).
- v1.0.0 (2026-12-28): Initial production release for Chain C12 Stage 2 (`this skill`). Built strictly model-agnostic and tool-agnostic with Green/Amber/Red data tiers, Japanese statutory/platform disclosure wiring, mandatory Stage 3 Owner Mandate lock, and standing weekly Living-Chain Refresh Protocol.

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `corporate-ai-marketing-guidelines` is **complete** once the structured Japanese guideline and governance tables (including any `PROVISIONAL SKELETON` banner and `[REVIEWER PLACEHOLDER]` carried from Stage 1) are delivered in copy-pasteable Japanese Markdown ready for ringi/document paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block guideline drafting on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the Green/Amber/Red data tiers, top non-negotiable red lines, Stage 3 sign-off gate owners, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core governance verdict or red-line boundary.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
