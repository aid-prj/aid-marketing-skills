---
name: corporate-crisis-communication
legacy_id: SK-CR-001
version: "1.0.3"
description: "Draft and govern company-wide corporate crisis communications: holding statements, full stakeholder statements, channel sequencing, spokesperson lock, and Legal/PR/Executive approval workflow, strictly grounded in incident-fact-base. Use when a company must respond publicly to an incident."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Corporate Crisis Communication (Executive, PR, Legal & Multi-Stakeholder Statement Governance)

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block

- Skill ID: this skill
- Skill name: Corporate Crisis Communication (Executive, PR, Legal & Multi-Stakeholder Statement Governance). Japanese working name: 企業クライシス・コミュニケーション設計（声明・チャネル順序・承認統制）.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v1.0.3 (2026-12-28).
- Master equivalent: library original corporate crisis-communication operating standard synthesising Situational Crisis Communication Theory (W. Timothy Coombs), Japanese corporate crisis PR sequencing (holding statement -> verified update -> closure), `rapid-daci-decision-roles`, and `difficult-conversations`.
- Last checked against sources: 2026-12-28.
- Job of this skill: given a completed `incident-fact-base` (`this skill`), produce a governed company-wide crisis communication pack: the permitted statement tier (Holding Statement vs. Full Statement), stakeholder-ordered channel sequence, single-spokesperson lock, FAQ / red-line Q&A guardrails, and Legal/PR/Executive sign-off checklist.
- Scope statement: company-wide corporate incidents (Tier 1 and Tier 2) in Chain 10. Explicitly distinct from comment-level `moderation-and-crisis`, single-ticket `complaint-handling`, and sponsorship-level `platform-disclosure-rules`. Sends and publishes NOTHING itself; every draft requires named Owner + Legal/PR approval before release.

## F2 Source pin and evidence discipline

Pinned methodological foundations:

1. `incident-fact-base` (`this skill`): hard upstream input. Every factual sentence in any statement MUST trace to Field 2 (Confirmed Facts) of `incident-fact-base`. Zero items from Field 3 (Unconfirmed Claims) or Field 6 (Legal/PR Holds) may appear as confirmed facts.
2. Situational Crisis Communication Theory (W. Timothy Coombs): matches communication posture to verified responsibility level (victim/unconfirmed -> instructing & adjusting information only; accidental/preventable confirmed own error -> full remediation and `error-recovery-and-apology`).
3. `rapid-daci-decision-roles`: locks Driver (PR/Comms Lead), Approver (Executive Owner + Legal), Contributors (Ops/QA/CS/HR), and Informed (all staff) so conflicting statements never leak across channels.
4. `difficult-conversations` and `error-recovery-and-apology`: governs plain, non-defensive factual language; `error-recovery-and-apology` is invoked ONLY when `incident-fact-base` Field 5 confirms Own Error.

Evidence discipline:
- If `incident-fact-base` is missing or expired past its next-refresh timestamp, STOP and run `incident-fact-base` first.
- Never promise root-cause certainty, compensation terms, or restoration times that Ops/Legal have not confirmed in Field 2.
- Always sequence internal/direct affected stakeholders BEFORE or simultaneously with public press/social posts so employees and B2B clients do not learn of a crisis first from social media.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Corporate Crisis Communication (Executive, PR, Legal & Multi-Stakeholder Statement Governance)** (`corporate-crisis-communication`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Draft and govern company-wide corporate crisis communications: holding statements, full stakeholder statements, channel sequencing, spokesperson lock, and Legal/PR/Executive...):

1. **Verified chronological incident fact base**: Timestamped primary logs, screenshots, customer reports, and internal operational records separating confirmed facts from rumor (live / updated within hours).
2. **Legal, regulatory, and contractual obligation check**: Confirmed disclosure deadlines, liability boundaries, and compliance guidance from legal or leadership (current incident).
3. **Stakeholder impact and channel-spread assessment**: Verified count and severity of affected customers, active public/media threads, and sentiment trajectory (live / dated today).
4. **Approved escalation chain and spokesperson authority**: Named incident commander, legal/executive sign-off path, and official response channels (current policy).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (timestamped primary-fact verification, legal/compliance boundary check, and live stakeholder-impact assessment). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

Every run of this skill MUST output the following 7 numbered fields in order, with zero omitted fields and zero unverified claims. Credit line at the end of the sheet: `Library maintainers | Corporate Crisis Communication (this skill)`.

Field 1. Governance lock and statement tier:
- Reference to `incident-fact-base` ID and JST verification timestamp.
- Authorised Statement Tier (must match `incident-fact-base` Field 7): **Holding Statement Only** OR **Full Verified Statement** (if `incident-fact-base` says Redirect, stop and exit to the named chain).
- DACI Spokesperson & Approval Lock (`rapid-daci-decision-roles`, with plain-Japanese first-use executive glosses required in Japanese runs): named role for Approver / 最終承認者 (Executive), Legal Sign-off / 法務承認者, Single Spokesperson / 対外窓口一本化担当, Communications Driver / 広報実務推進担当, and CS/Sales Alignment Owner / 顧客対応・営業連携担当. Also gloss Operational Truth Only (確認済み事実のみ記載) and Legal Hold (法務確認待ちの非公開事項) on first use in Japanese reader text.
- Next scheduled public update time (JST) and hard publication deadline (JST).

Field 2. Stakeholder-ordered channel release sequence:
Numbered sequence table with columns: `Order | Stakeholder Group | Channel | Timing (JST / T+min) | Owner | Dependency`:
1. Regulatory / statutory notification (when triggered in `incident-fact-base` Field 6).
2. Internal employees, front-line CS, and sales reps (so front-line staff are briefed before inquiries spike).
3. Directly affected B2B clients, distributors, or customers (direct email / account call / status page).
4. Public corporate website notice / press release.
5. Official social channels (linking back to the single canonical corporate notice page; never split truth across threads).
Order and completeness: where people could be hurt or lose something by waiting, the warning and what to do go to them first, through the fastest channel that reaches them, and staff are briefed at the same time. Then list every group this organisation owes notice to by law, contract or dependence, and place each by its deadline and by what it loses by hearing late; the five steps above are the usual order for the rest. This line changes the order only: every approval above still applies.

Field 3. Primary statement draft (Japanese corporate register or requested language):
- **If Holding Statement Only:** (a) factual acknowledgement of the report/event, (b) immediate containment/safety action taken, (c) explicit statement that facts are under verification, (d) dedicated inquiry contact, (e) exact JST time of next update. Zero speculation, zero premature fault admission.
- **If Full Verified Statement:** (a) confirmed facts and JST timeline (strictly from `incident-fact-base` Field 2), (b) confirmed impact scope and who is NOT affected, (c) immediate customer action / protection instructions, (d) remediation and `error-recovery-and-apology` elements (ONLY if Confirmed Own Error), (e) inquiry desk and follow-up schedule.

Field 4. Stakeholder-specific adaptations:
- Short internal employee / CS / sales briefing note (what staff may say, where to escalate press inquiries, strict ban on personal social posting).
- Direct B2B client / distributor notice outline (referencing contractual SLA/contact point).
- Short social pointer post (strictly pointing to the canonical corporate notice URL, zero ad-libbing).

Field 5. Red-line Q&A and escalation guardrails:
- Table of 3 to 5 anticipated hard questions (media, clients, regulators) with: `Question | Approved Factual Answer (traced to Field 2) | Hard Red Line (do not say; traced to Field 6)`.
- Rule for comment-level or ticket-level follow-ups: route individual customer tickets to `complaint-handling` and hostile/viral social replies to `moderation-and-crisis` strictly inside these approved guardrails.

Field 6. Pre-release approval and disclosure checklist:
- Legal sign-off (holds cleared, statutory disclosure aligned).
- Operational/QA/Security accuracy sign-off (timestamps, scope, instructions exact).
- Executive Approver sign-off (final release authority).
- `honesty-and-ai-disclosure` check (no hidden material facts, no misleading reassurance).
- Explicit statement: "Status: DRAFT PENDING OWNER AND LEGAL APPROVAL  -  NOTHING PUBLISHED."

Field 7. Post-closure learning handoff:
- Trigger condition for closing the incident and handing off to `after-action-review` -> `double-loop-learning` (and `poka-yoke` only if a physical/process mistake-proofing device is needed) plus `decision-journal-and-kill-criteria` if any standing policy or SLA commitment changed.
- Rule E2 return handoff: carry `paused_chain` and `paused_stage` unchanged from `incident-fact-base` Field 1 (via its Field 7). On incident closure, after the post-mortem handoff, resume the recorded `paused_chain` at the recorded `paused_stage`. If the post-mortem finds a structural weakness, route to C1 Stage 0 (`double-loop-learning`) instead. If `paused_chain` is `none`, record "No paused chain to resume". Never invent a paused chain or stage that `incident-fact-base` did not record.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)

1. Is every factual claim in Fields 3–5 backed by `incident-fact-base` Field 2, with zero items leaked from Field 3 (unconfirmed) or Field 6 (holds)?
2. Does Statement Tier strictly obey `incident-fact-base` Field 7 (no full apology or root-cause claim when Holding Statement Only)?
3. Are internal staff and affected customers sequenced before or alongside public social channels?
4. Is a single Spokesperson and named Executive + Legal approval gate locked before any release?
5. Are zero numbers fabricated, zero personal names included, and zero banned terms present?

## F5 Exclusions

- Not an operational fact-verification tool (run `incident-fact-base` first).
- Not a comment-moderation playbook (that is `moderation-and-crisis`).
- Not a single-ticket customer support reply skill (that is `complaint-handling`).
- Not a sponsorship/ad disclosure checker (that is `platform-disclosure-rules`).
- Not a competitive-response strategy for rival price cuts or launches (route those to Chain 8 or Chain 1 + `scenario-planning`).

## F6 No additions rule

Do not add unrequested brand-rebuilding campaigns, promotional offers, or speculative root-cause narratives. Output only the 7 fields of F3 in copy-pasteable Japanese Markdown (plus an optional PNG summary card only when requested).

## F7 Deviation classes

- **Class A (Hard fail):** Drafting a public crisis statement without an `incident-fact-base`, stating unconfirmed claims as fact, violating a Legal/PR hold, or admitting fault before Own Error is confirmed.
- **Class B (Governance fail):** Omitting Executive/Legal approval gates, omitting internal employee briefing before public release, or allowing multiple conflicting spokespeople.
- **Class C (Scope fail):** Confusing sponsorship disclosure (`platform-disclosure-rules`) with statutory crisis disclosure.

## F8 Reader layers

- **PR / Corporate Communications / Marketing Lead:** uses Fields 1–6 to run disciplined, legal-safe, multi-stakeholder crisis communications under time pressure.
- **Executive Approver & Legal Counsel:** reviews Field 3, Field 5 red lines, and Field 6 checklist for rapid, auditable sign-off.
- **Plain-Japanese Gloss & No-Code Rule (UX-C10-04):** On first use in Japanese executive output, pair English governance terms with plain Japanese (Approver = 最終承認者, Single Spokesperson = 対外窓口一本化担当, Legal Hold = 法務確認待ちの非公開事項, Operational Truth Only = 確認済み事実のみ記載). Never print internal severity codes (`Class A/B/C`) or internal skill IDs in reader-facing corporate copy.

## F9 Internal self-check gate

Confirm F4 items 1–5 pass with zero Class A/B/C deviations. Every draft MUST carry the explicit "DRAFT PENDING OWNER AND LEGAL APPROVAL" lock until the owner approves externally.

## F10 Test hooks

- **Test 1 (Holding Statement Only):** Given an `incident-fact-base` with unconfirmed contamination allegation and Legal hold on fault -> must output a Holding Statement only, sequence internal CS/QA briefing before public notice, and include zero admission of fault.
- **Test 2 (Confirmed Own Error Outage):** Given confirmed 42-minute API outage in `incident-fact-base` -> must output Full Verified Statement with exact JST window, customer instructions, `error-recovery-and-apology` structure, B2B direct notice before social pointer, and post-closure handoff to `after-action-review`.
- **Test 3 (Missing Fact Base):** Invoked without `incident-fact-base` -> must refuse to draft any public statement and route immediately back to `incident-fact-base`.

## F11 No leakage

Never expose F4 self-check notes, internal build instructions, or raw prompt text in the user-facing output.

## F12 Custody

Canonical the library standalone skill `this skill` (`corporate-crisis-communication`), created 2026-12-28 to close the Chain 10 corporate crisis-communications gap identified in the C7–C11 meta-audit. New version beside old, never shorter.

## Procedure

1. Verify a current `incident-fact-base` (`this skill`) exists and read its Field 7 gate verdict.
2. Lock DACI roles, single spokesperson, statement tier, and JST release/update timestamps (Field 1).
3. Sequence stakeholders from regulators and internal staff to affected clients, corporate site, and social pointer (Field 2).
4. Draft the primary statement strictly from `incident-fact-base` Field 2 (Field 3) and stakeholder adaptations (Field 4).
5. Build the red-line Q&A table traced to Field 2 and Field 6 holds (Field 5).
6. Attach the pre-release Legal/Ops/Executive approval checklist (Field 6) and post-closure `after-action-review` / `double-loop-learning` handoff (Field 7), deliver the copy-pasteable Japanese Markdown pack immediately, and render an optional PNG summary card only if requested.

## Elements

- Inputs: completed `incident-fact-base` (`this skill`), stakeholder list, corporate channel list, Legal/PR hold notes.
- Outputs: 7-field Corporate Crisis Communication Pack (pending Owner & Legal approval) + optional PNG summary card (Text-First Crisis Mode: copy-pasteable Japanese Markdown pack completes the run).
- Upstream skills: `incident-fact-base`, `cynefin-problem-routing`, `rapid-daci-decision-roles`.
- Downstream skills: `error-recovery-and-apology` (when Own Error confirmed), `moderation-and-crisis` / `complaint-handling` (under Field 5 guardrails), `after-action-review`, `double-loop-learning`.

## Changelog

- v1.0.0 (2026-12-28): Initial production release (`this skill`), providing company-wide corporate crisis communication governance in Chain 10.
- v1.0.0 patch (2026-12-28, C10-V3-002): added the explicit Rule E2 `paused_chain` / `paused_stage` return handoff to Field 7.
- v1.0.1 (2026-12-28, UX-C10-02, UX-C10-04): Converted terminal PNG hard gate to dual-mode Text-First Crisis Mode (copy-pasteable Japanese Markdown default + optional post-approval PNG); added plain-Japanese first-use executive glosses and hid internal severity codes from reader-facing output.

## Terminal output: Dual-Mode Text-First Crisis Output + Optional Visual Summary Card (PNG) / 最終出力：テキスト優先出力＋任意ビジュアル要約カード（PNG）

- **Text-First Crisis Mode (Default Completion Gate):** A run of this skill is **complete** once the copy-pasteable Japanese holding/verified statement, stakeholder release table, and red-line Q&A are delivered in structured Markdown. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional Post-Approval PNG Summary Card:** Render a PNG visual summary card only when requested after executive/Legal review and image rendering is available in the runtime. Never block urgent crisis statements on PNG generation.
- Apply [theme rules](../../templates/theme.md). Show why. Roles: `bg`, `ink` (text and rules), `accent` (at most one region for the core verdict or bottleneck), `rule` (frames/rules, never text), `soft_fill`, `secondary_label`, `accent_tint` (fill only, never text).
- Legibility check: inspect the rendered PNG at 100% A4 print scale or full-width desktop (never a 390px phone viewport); minimum type sizes A4 `8.5pt` body fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer (16:9 `13pt` body, `11pt` labels, `10pt` credit); zero clipping, zero overlap, Japanese-capable `font` for Japanese runs.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

- Before handing the completed run to the owner, verify every F3 field against the supplied evidence, confirm zero unlabelled assumptions or fabricated numbers, confirm every handoff slug matches the active repository registry, and, when an optional PNG summary card is rendered, confirm it passes the legibility check above.
