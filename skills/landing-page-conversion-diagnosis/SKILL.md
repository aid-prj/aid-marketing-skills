---
name: landing-page-conversion-diagnosis
legacy_id: SK-EX-LP-DIAGNOSIS
description: "Diagnose why a corporate landing page, inquiry form, or lead-follow-up step fails to convert across search, organic, paid social, and B2B/B2C traffic, combining the 3-step competitor offer comparison table with form-friction and post-submit sales-handoff bottleneck checks."
version: "1.0.3"
---

# Traffic Is Up, LP Is Read, Still Not Selling: Diagnosis & Competitor Comparison Fix

Status: PRODUCTION v1.0.0 (2026-12-28). Originally drafted 2026-12-21 from execution discovery (Row 21, queue entry Q21-01, 145 saves); upgraded 2026-12-28 to corporate production v1.0.0 per the Chain C2 to C6 meta-audit to cover full corporate landing pages, B2B/B2C inquiry flows, and post-submit lead follow-up. Execution layer: the weekly update applies (Section W). This skill changes nothing on any page itself; it produces the diagnosis record of F3 and the corporate branch diagnosis below.

## F1 Header block

- FW ID: this skill
- Framework name: "Traffic Is Up, LP Is Read, Still Not Selling" Diagnosis & 3-Step Competitor Comparison Table Fix. Japanese working name: アクセスはあるのに売れないLP診断と比較表の直し方.
- Author credit: Library maintainers only, in the exact credit line at F3.
- Skill version: v1.0.1 (2026-12-28); supersedes v0.1 DRAFT and v0.1.1.
- Master equivalent: the held discovery source pinned at F2. There is no book or Master document for this line; the source is one practitioner's X post, held in the discovery Doc export, and every part below carries that pin.
- Last checked against sources: 2026-12-28.
- Job of this skill: given one landing page that search-ad traffic arrives at and reads without converting, run the source's branch diagnosis and its 3-step competitor comparison table fix in the source's order (list the competitors with their size; list the deciding-factor offers across their pages; mark the distribution and name the gaps), and produce the diagnosis record of F3, so the page is fixed at the gap the table shows instead of being redesigned blind.
- Scope statement: the diagnosis and table fix for high-intent search-ad and comparison traffic only. Not discovery work when traffic itself is near zero (the caution at F2 sends that case to the Row 1 and Row 29 lines first), not ad account operation (Row 8 lines), and not a full page redesign.
- Disposition of the batch: Row 21 holds exactly one candidate and this is it. The source also serves Row 8 and Row 2 ground, but it is built once, here, in its home row; no second build is made for those rows. The other thin rows in this batch are different jobs and each converts as its own line in this folder.

## F2 Source pin and evidence discipline

Pinned source, held locally:

1. X post by 大澤 (@osawa_FlyEdge), 2024-06-25, https://x.com/osawa_FlyEdge/status/1805735941572903154. Popularity as read 2026-12-21: 145 saves, 16 reposts, 1 quote, 158 likes, views as shown on post. Held text: the candidate block in the shared discovery Doc export (372,090 characters, the same export the build queue was compiled from), at export lines 2451 to 2460. Queue entry: Q21-01. Record note: the queue entry lists no quote count for this post; the held block records 1 quote. This skill follows the held block, per the earlier rows' judging precedent, and the difference is recorded here, never silently resolved.

The source's technique, in the source's own order (this is the whole of what this skill may teach):

1. Diagnose the branch: because search-ad visitors already want the category, high reads with low conversions mean visitors are comparing competitors and choosing someone else, not just on price, but on offer, service scope, and proof.
2. Fix step 1: list 4 or more competitors along with their business size in a spreadsheet, instead of endlessly studying 1 to 3 leaders.
3. Fix step 2: list the concrete deciding-factor offers and features seen across their landing pages. The source's examples: B2C, free shipping, 20% off coupon, free bonus, email-only offer; B2B, 30-day trial, free audit, demo account, unlimited revisions, 24h support, ¥0 cancellation fee.
4. Fix step 3: mark ○ for each competitor to see the distribution and spot the gaps the reader's page is missing or failing to communicate, then add or clarify those elements on the page and re-check CVR.

The source writes from 100+ web-marketing engagements; that basis is the source's own and is carried as such, never as this skill's claim.

Tools the source names: spreadsheet, search ads （リスティング広告）.

Tool dependency judgment (the wide-acceptance rule): a spreadsheet is a generic, widely available category and no step requires a named product; search ads are the traffic source the diagnosis presupposes, a standard platform service the reader already uses if this case applies. Pass.

Recorded caution from the discovery record, carried in full and never presented as the source's own words: the procedure focuses on high-intent search-ad and comparison traffic; if traffic itself is near zero, diagnose discovery (Row 1 / Row 29) first. Consequence recorded: Field 1 carries that branch check, and a run whose traffic is near zero stops there and names the prior job instead of building the table.

Evidence discipline: a fact the reader does not supply is recorded as not supplied and never filled. A competitor's offer enters the table only as the reader found it on that competitor's page. A CVR figure enters the record only as the reader counted it, before or after the fix; no figure is stated as an expected improvement, because the source names none.

Drops, with reasons: none. The source's "Why it fits the reader" line is discovery record, not technique, and is not carried beyond what the caution already states.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Traffic Is Up, LP Is Read, Still Not Selling: Diagnosis & Competitor Comparison Fix** (`landing-page-conversion-diagnosis`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose why a corporate landing page, inquiry form, or lead-follow-up step fails to convert across search, organic, paid social, and B2B/B2C traffic, combining the 3-step...):

1. **Verified funnel and page-level analytics baseline**: Traffic source breakdown, bounce/scroll depth, form-start to form-submit rate, and lead-to-close rate (last 30 to 90 days).
2. **Qualitative visitor-friction evidence**: Session recordings, heatmaps, chat/inquiry transcripts, or user-testing observations showing where visitors hesitate or drop off (dated within 90 days).
3. **Traffic-message match audit**: Actual upstream ad copy, search queries, or referral posts paired side-by-side with the live landing page (checked within 30 days).
4. **Technical and follow-up speed baseline**: Verified mobile page-load speed, form error logs, and actual inquiry response-time SLA from CRM (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (funnel/form analytics export, visitor-friction or inquiry-log review, upstream message-match check, and mobile/SLA audit). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES

<!-- BEGIN OUTPUT SPEC -->
The output is one diagnosis record with the following fields in this order, followed by the credit line as the last line.

Field 1. The situation as the reader states it. The landing page; the search-ad traffic arriving at it and the read state (visitors arrive and read but do not convert), each as the reader reports them. The branch check from the caution: if traffic itself is near zero, the record stops here and names discovery (the Row 1 and Row 29 lines) as the prior job, and no table is built.

Field 2. The diagnosis record. The branch finding, stated only from Field 1's facts: visitors who already want the category are comparing competitors and choosing someone else, on offer, service scope, and proof, not price alone. Where Field 1's facts do not support the branch, the record says so and names what is missing.

Field 3. Fix step 1 record (the competitor list). 4 or more competitors, each with its business size, in a spreadsheet, as the reader listed them. Fewer than 4 is recorded with the reader's reason, and the gap is named at Field 7.

Field 4. Fix step 2 record (the deciding factors). The concrete deciding-factor offers and features seen across the competitors' pages, listed as the reader found them. The source's examples (B2C: free shipping, 20% off coupon, free bonus, email-only offer; B2B: 30-day trial, free audit, demo account, unlimited revisions, 24h support, ¥0 cancellation fee) stand in the record as the source's examples, never as the reader's competitors' offers.

Field 5. Fix step 3 record (the distribution and the gaps). The ○ marking per competitor across the Field 4 factors; the distribution it shows; and the gaps named from it: the elements the reader's page is missing, or has but is failing to communicate, each tied to its table row.

Field 6. The fix and re-check record. The elements added or clarified on the reader's page, tied to Field 5's gaps. The CVR re-check after the change, as the reader counted it over the period the reader states, or recorded as not yet re-checked. No conversion improvement is promised anywhere in the record.

Field 7. Hold and open line. Every step not performed, every count not yet in, and the run's state.

出典行：最後に次の1行をそのまま書く。
出典：ライブラリ管理者「this skill アクセスはあるのに売れないLP診断」v0.1、2026-12-21。土台はXの実務投稿1件（大澤 @osawa_FlyEdge、2024-06-25、保存145件）であり、外部の著者の理論ではない。手順は投稿の順序のままに記し、追加は[Local]と明記した箇所だけである（本スキルに追加はない）。ツール名と利用条件は2026-12-21時点の記録であり、使用前に各ツールの現在の案内で再確認する。
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output)

- CL1. Does the record run the branch check at Field 1 first, and stop with the prior job named where traffic is near zero?
- CL2. Does the table carry 4 or more competitors with business size, or the shortfall recorded with the reader's reason?
- CL3. Is every offer in Field 4 one the reader found on a competitor's page, with the source's examples kept labelled as the source's?
- CL4. Is every gap in Field 5 tied to a table row, and every fix in Field 6 tied to a gap?
- CL5. Is every CVR figure one the reader counted, with none stated as an expected improvement?
- CL6. Is the credit line exact and last?

## F5 Exclusions

Promising a conversion improvement or any CVR figure; entering a competitor offer the reader did not find on that competitor's page; presenting the source's B2C or B2B examples as the reader's market facts; building the table where traffic is near zero instead of naming the discovery job first; studying only 1 to 3 leaders and calling it this procedure; and changing the reader's page or ad account by the skill itself.

## F6 No additions rule

Only the F3 output, in the F8 layers. No addition is admitted in this skill: no [Local] field and no merged step from any other entry. Where a reader needs a neighbouring job, it is a separate line, per the dispositions recorded at F1.

## F7 Deviation classes

D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D17 on any number or popularity figure stated without its F2 locator; D19 on the source's own structure (the branch diagnosis and the three fix steps, in the source's order).

## F8 Reader layers

Order: ① the governing box (the F1 header facts and the F2 tool note in short form), ② the full output (the F3 fields in order, credit line exact and last), ③ the plain block in the standard shape: 結論 / なぜ / 次にやること (at most 3, this week, in scope, with who, when, what, effort and money) / スタッフへの伝え方. The plain block explains the run to the reader in plain words; it never adds a step the source does not have, and it never turns a re-check into a promise about sales.

## F9 Internal self-check gate

Check F3, F4, F5, F6, F8, the D sweep, and the F2 pin before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks

No test pack exists yet for this line. The first judged run builds one from a worked run on a fictional local service page, and records it beside this skill before the line is offered.

## F11 No leakage

No queue IDs, save counts, gate language, or builder commentary in the reader-facing record. Locators live in F1 and F2 only. (The disposition record at F1 is build record, not reader output.)

## F12 Custody

Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Upgraded from local DRAFT v0.1 to production v1.0.0 on 2026-12-28 with corporate in-house scope, chain handoff contracts, and hygiene verification.

## Section W: weekly update (execution layer)

This skill sits on surfaces that move: ad platforms change their reporting, and competitors change their offers, which is the table's raw material. Its last-checked date is in F1. A weekly refresh re-checks: the source post itself, for edits or follow-up posts by the author; and the spreadsheet category's basic behaviour the table relies on. A run always rebuilds its table from the competitors' pages as they stand at run time; the skill carries no stored competitor facts. Moved ground in the source means a new version of this skill and a fresh fidelity check. Framework skills carry no such cadence; this one does.

## Procedure

Order of work: state the situation and run the branch check (Field 1); record the diagnosis (Field 2); list 4 or more competitors with their size (Field 3); list the deciding-factor offers across their pages (Field 4); mark the distribution and name the gaps (Field 5); record the fixes made and the CVR re-check (Field 6); close with the hold and open line (Field 7); then run the F4 self-check and record it with the build.

## Working Verification Material (Self-Contained; Never Printed in Reader Output)

The verification checklists and test definitions below are embedded directly inside this skill so a runner can execute and certify every named check from the pack alone. Per F9/F11/S5, working verification checks and results live in internal working records only and are never printed in reader-facing outputs.

### Deviation Classes D1 to D21 (Verbatim from Prevention Pack)
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認）.
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

### Master Section 14 Fidelity Test Pack
NOT HELD: Master Section 14 fidelity test pack is not held in the accessible Drive/repo sources for `this skill`. Settling source: this skill Master v1.0. Never reconstruct missing test items; hold Section 14 certification open until the settling source is supplied.

## Version note (2026-12-28)
- v0.1.1 (2026-12-28): Batch 1 class fix applied: Item 3 (verbatim D1-D21); Item 3 (Sec 14 NOT HELD note).

## Corporate Production Extension (v1.0.0): Full-Funnel Page, Form & Lead-Follow-Up Diagnosis

To serve Japanese in-house corporate marketing teams (B2B, B2C, SaaS, enterprise lead generation, and e-commerce) inside Chain C3, v1.0.0 extends the original search-ad diagnosis without altering or shortening the pinned 3-step competitor comparison table method:

1. **Mandatory Pre-Entry Gate:** Before running this diagnosis, confirm that `funnel-measurement-trust-check` returned `TRUSTED` or `PROVISIONAL` (so a tracking break or channel-mix expansion is not misdiagnosed as a page failure) and that `constraint-closest-to-sales` identified the binding bottleneck step.
2. **Prior-Failed-Fix Loop Guard:** Check whether the target page or form has undergone **two or more true structural redesigns** (offer, value proposition, or full page architecture) in the last 12 months without conversion lift. **Cosmetic-Edit Distinction (UX-C3-02):** minor colour, banner, or button-copy tweaks do NOT trigger Chain C1 escalation; keep those in Chain C3. Only if two or more structural redesigns failed without lift, record those prior failed fixes explicitly and flag the case for Chain C1 (`workflow-strategy` / `double-loop-learning`) root-problem escalation instead of prescribing another cosmetic redesign. **Post-C1 Re-Entry Clause:** If Chain C1 has already cleared the root problem (confirming it is strictly conversion execution at the page, form, or inquiry step, not positioning or offer fit) and explicitly returned the case to Chain C3 with a logged C1 clearance (the C1 exit record naming C3, the confirmed binding step, and the prior failed fixes reviewed), do not re-loop to Chain C1. Record the logged C1 clearance beside the prior failed fixes and proceed into C3 Stage 1 and the diagnosis branches below. Without a logged C1 clearance, the escalation to Chain C1 still applies.
3. **Three Corporate Diagnosis Branches (select based on where the verified drop sits):**
   - **Branch A - Page & Offer Gap (High-Intent Traffic -> CTA Click):** Run the pinned 3-step competitor comparison table fix (list named competitors with scale/positioning; list deciding-factor offers, proof, pricing transparency, and risk-reversal terms; mark the distribution and name the exact missing deciding-factor gap). Applies to search ads, organic search, comparison traffic, and high-intent B2B solution pages.
   - **Branch B - Form, Trial & Purchase Friction (CTA Click -> Form Submit / Order):** Audit field count and corporate approval friction (mandatory phone/budget/department fields, missing privacy/security reassurance, unclear next-step expectation after submit, broken mobile/enterprise-browser rendering, or mismatched offer promise between ad/link and form header).
   - **Branch C - Post-Submit Inquiry & Lead-Follow-Up Drop (Form Submit / MQL -> SQL / Meeting / Closed Won):** When the page converts visitors into inquiries but pipeline stalls, diagnose response-time SLA (hours/days to first human follow-up), lead-routing drops between marketing automation and CRM/sales, qualification mismatch (wrong buyer seniority or missing problem-fit criteria), and missing pre-meeting proof assets. Do NOT rewrite the landing page when the binding drop is in Branch C. **Direct Handoff (UX-C3-02):** Route Branch C findings directly into `sales-marketing-handoff-alignment` (**Mode A: Lead Follow-Up & SLA Repair**) with the verified response-time and routing-drop evidence attached.
4. **Handoff Contract to `landing-page-section-blueprint`:** Output the single diagnosed binding gap (never a wish-list of ten unrelated edits), the exact branch (A, B, or C), and the verified competitor/customer evidence anchor so `landing-page-section-blueprint` runs in **Mode A (Surgical Single-Constraint Fix Specification)** rather than a blind whole-page rewrite.

## Changelog
- v1.0.1 (2026-12-28): Added the Post-C1 Re-Entry Clause to the prior-failed-fix loop guard, from the C2 to C5 V3 dry-run: a case returned by Chain C1 with a logged C1 clearance proceeds into C3 without re-looping to Chain C1. No other change.
- v1.0.0 (2026-12-28): Upgraded from DRAFT v0.1.1 to production v1.0.0; expanded beyond search-ad-only to full corporate landing-page, form-friction, and post-submit inquiry/lead-follow-up diagnosis; added `funnel-measurement-trust-check` entry gate, prior-failed-fix loop guard, and Mode A surgical handoff to `landing-page-section-blueprint`; cleaned legacy seat-name reference.
- v0.1.1 (2026-12-28): Batch 1 class fix applied (verbatim D1-D21; Section 14 NOT HELD note).
- v0.1 (2026-12-21): Initial execution discovery draft.

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `landing-page-conversion-diagnosis` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the locked fixed palette (white ground `#FFFFFF`, primary text `#111111`, single red accent `#C62128`) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
