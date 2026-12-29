---
name: landing-page-conversion-diagnosis
legacy_id: SK-EX-LP-DIAGNOSIS
description: "Diagnose why a corporate landing page, inquiry form, or lead-follow-up step fails to convert across search, organic, paid social, and B2B/B2C traffic, combining the 3-step competitor offer comparison table with form-friction and post-submit sales-handoff bottleneck checks. Use when a landing page or inquiry form is not converting."
version: "1.0.4"
---

# Traffic Is Up, LP Is Read, Still Not Selling: Diagnosis & Competitor Comparison Fix

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Status: PRODUCTION v1.0.0 (2026-12-28). Originally drafted 2026-12-21 from execution discovery (Row 21, queue entry Q21-01, 145 saves); upgraded 2026-12-28 to corporate production v1.0.0 per the Chain C2 to C6 meta-audit to cover full corporate landing pages, B2B/B2C inquiry flows, and post-submit lead follow-up. Execution layer: the weekly update applies (Section W). This skill changes nothing on any page itself; it produces the diagnosis record of F3 and the corporate branch diagnosis below.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Traffic Is Up, LP Is Read, Still Not Selling: Diagnosis & Competitor Comparison Fix** (`landing-page-conversion-diagnosis`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose why a corporate landing page, inquiry form, or lead-follow-up step fails to convert across search, organic, paid social, and B2B/B2C traffic, combining the 3-step...):

1. **Verified funnel and page-level analytics baseline**: Traffic source breakdown, bounce/scroll depth, form-start to form-submit rate, and lead-to-close rate (last 30 to 90 days).
2. **Qualitative visitor-friction evidence**: Session recordings, heatmaps, chat/inquiry transcripts, or user-testing observations showing where visitors hesitate or drop off (dated within 90 days).
3. **Traffic-message match audit**: Actual upstream ad copy, search queries, or referral posts paired side-by-side with the live landing page (checked within 30 days).
4. **Technical and follow-up speed baseline**: Verified mobile page-load speed, form error logs, and actual inquiry response-time SLA from CRM (checked within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (funnel/form analytics export, visitor-friction or inquiry-log review, upstream message-match check, and mobile/SLA audit). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES

BEGIN OUTPUT SPEC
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
END OUTPUT SPEC
Branch fit: Field 2 states the cause the evidence supports, which may not be competitor comparison. Where the drop sits in Branch B or C of `references/rules.md`, or the evidence points to a cause before or outside the comparison, record that cause and its evidence in Field 2, write Fields 3 to 5 as "not performed" with the reason, and tie Field 6 to the cause found.
Row numbers in this skill are build labels and lead to no file. For discovery work, choose the library skill that fits how this offer's buyers look for it.

## Procedure

Order of work: state the situation and run the branch check (Field 1); record the diagnosis (Field 2); list 4 or more competitors with their size (Field 3); list the deciding-factor offers across their pages (Field 4); mark the distribution and name the gaps (Field 5); record the fixes made and the CVR re-check (Field 6); close with the hold and open line (Field 7); then run the F4 self-check and record it with the build.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with the build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Section W: weekly update (execution layer); Working Verification Material (Self-Contained; Never Printed in Reader Output); Corporate Production Extension (v1.0.0): Full-Funnel Page, Form & Lead-Follow-Up Diagnosis; Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-28); Changelog.
