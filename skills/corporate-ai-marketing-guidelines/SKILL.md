---
name: corporate-ai-marketing-guidelines
legacy_id: SK-AI-002
version: "1.0.6"
description: "Corporate marketing AI governance and usage rules for Japanese in-house teams. Covers tool-agnostic data confidentiality tiers, copyright/IP guardrails, Japanese regulatory and platform disclosure rules (citing platform-disclosure-rules), enterprise privacy settings vs. public/consumer tiers, mandatory rapid-daci-decision-roles and boss-agreement-kit sign-off before rollout, and the standing weekly Living-Chain Refresh Protocol."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Corporate AI Marketing Guidelines (Governance and Usage Rules)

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

Before producing any final recommendation, diagnosis, or commitment with **Corporate AI Marketing Guidelines (Governance and Usage Rules)** (`corporate-ai-marketing-guidelines`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Corporate marketing AI governance and usage rules for Japanese in-house teams. Covers tool-agnostic data confidentiality tiers, copyright/IP guardrails, Japanese regulatory and...):

1. **Current org structure, roles, and workload baseline**: Verified headcount, role charters, decision-rights map, and time-allocation audit across internal staff and external partners (dated within 90 days).
2. **Skill-maturity and capability-gap diagnosis**: Dated team self-assessments, manager evaluations, or work-sample audits showing concrete skill gaps (dated within 6 months).
3. **Business strategy and marketing-mandate alignment**: Confirmed 12-month commercial priorities, executive expectations, and budget/hiring constraints (current fiscal year).
4. **Existing workflow, tooling, and governance inventory**: Current approval paths, external-partner contracts, and policy or compliance requirements (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (org/workload baseline audit, skill-gap work-sample assessment, and leadership mandate/budget confirmation). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Scope, covered teams, and permitted vs. prohibited use tiers:
- Anchor directly to the Stage 1 `AI Adoption Readiness Record` from `marketing-ai-adoption-readiness` (verify `readiness_verdict` is `GO TO GUIDELINES` or `PILOT ONLY (PROBE FIRST)`; if Stage 1 returned `HOLD / NO-GO`, stop and return to Stage 1). (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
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
END OUTPUT SPEC

## Procedure
1. Verify Stage 1 `AI Adoption Readiness Record` (`GO TO GUIDELINES` or `PILOT ONLY`) and existing company legal/security policies.
2. Define operational scope and Permitted / Human-Only / Strictly Prohibited tiers (Field 1).
3. Establish Green / Amber / Red input classification separating enterprise privacy-protected tiers from public/consumer tiers (Field 2).
4. Set copyright/IP and commercial-use guardrails (Field 3) and wire `platform-disclosure-rules` + Japanese statutory disclosure duties (Field 4).
5. Write the tool-agnostic security vetting checklist and C10 incident escalation path (Field 5).
6. Lock the mandatory Stage 3 sign-off gate (`rapid-daci-decision-roles` -> `boss-agreement-kit` -> Owner approval -> `decision-journal-and-kill-criteria`) (Field 6).
7. Embed the standing weekly Living-Chain Refresh Protocol with explicit trigger thresholds and zero-winging rule (Field 7).
8. Emit the Stage 2 handoff contract, boss-ready line, and next action (Field 8); run F4 self-check (AG1 to AG7), verify zero model/vendor names, deliver the copy-pasteable Japanese Markdown record (render and visually verify the optional PNG summary card only when requested), and deliver in F8 layers.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Elements; Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
