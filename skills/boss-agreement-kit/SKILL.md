---
name: boss-agreement-kit
legacy_id: SK-DM-026
version: "1.0.6"
description: "Turn a finished result into the internal case for agreement, in one of four formats: one-page memo, pyramid, SCQA opening or project proposal. Use when 上司の合意 or an owner's yes is needed for a decision already worked out."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Boss-Agreement Kit （上司の合意キット）, skill

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

- ID: boss-agreement-kit
- Version: v1.0.1 (2026-12-28, production; V4 UX pilot polish on v1.0.0)
- The current version is the one in the front matter; the line above records an earlier release.
- Master: boss-agreement-kit Master v1.1 (catalogue entry 597; v1.0 with items 8, 9 and 12 of the output specification replaced on 2026-12-22)
- Chain layer: execution
- Job, one sentence: turn one completed framework result (or one front door result) into the internal case for agreement, carried in one of four formats, always with one page the reader can hand to the decider as it is, without changing the result.
- Source basis: library original kit. Two formats are the library's own layouts: the one-page meeting paper (template T001) and the paper with a plan sheet. Two formats are live skills: the Pyramid Principle (pyramid-principle) and SCQA (scqa-opening), both from Barbara Minto, The Pyramid Principle (1987 text). Credit: Library maintainers for the kit and its two layouts. Nothing is claimed from any external author beyond what the two base skills already credit.
- What the author does not give: Minto's text covers the opening and the order of reasons. It gives no one-page paper for a decider, so that page is never presented as Minto's, or as any other author's or company's.
- Files this skill depends on: pyramid-principle and scqa-opening only. If either one leaves the library, take its letter out of item 8. Formats (a) and (d) are written out in full below and need no other file.
- What this skill is not for: running a framework, choosing a strategy, or deciding. The run comes first and stays upstream; the named decider decides.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs

One completed framework result or front door result (its conclusion, facts and numbers, exclusions, open points); the name or role of the person whose agreement is needed; the decision asked of them. No completed run means no kit: finish the run first. One exception, for a reader with a date to meet, is in step 1 of the procedure. Second exception, added in v0.3.0: a solo owner who has no finished analysis and no date pressure may use the Solo-Owner Intake below, which builds a short intake record from the owner's own words; that intake record then counts as the result this kit carries, marked 仮の案. A result marked provisional counts as a result and is carried as 仮の案. A handoff memo from an earlier chat (引き継ぎメモ) counts as a result when it names something that was decided; use what it says and never ask for it again.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Boss-Agreement Kit （上司の合意キット）, skill** (`boss-agreement-kit`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Turn a finished result into the internal case for agreement, in one of four formats: one-page memo, pyramid, SCQA opening or project proposal. Use when 上司の合意 or an owner's yes...):

1. **Verified fact base on the problem or proposal**: Primary financial, operational, or customer data establishing the current baseline and why a decision is needed now (dated within 60 days).
2. **Named decision owners, stakeholders, and veto holders**: Confirmed list of who recommends, agrees, executes, and approves, plus their stated priorities and constraints (current cycle).
3. **Explicit alternatives and downside/risk evidence**: At least two concrete options with dated cost, timeline, and failure-mode evidence rather than a single pre-baked choice (current cycle).
4. **Pre-committed kill criteria and review milestones**: Measurable indicators and review dates that define success, course-correction, or stop conditions (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (primary fact-base verification, stakeholder/decision-rights mapping, and multi-option risk/kill-criteria review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## MANDATORY OUTPUT RULES

The output specification below is the Master's, character for character. Produce only this output. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The v1.0.0 Corporate Executive Alignment & Decision-Mandate Layer adds no extra section: for corporate Chain 9 runs, its three Owner Mandate fields are carried inside existing 出力仕様 items 1, 5, and 6, as addition C below states.

=== OUTPUT SPECIFICATION BEGINS ===

## Procedure

1. Confirm the input is a completed run with a conclusion, facts, and open points. If not, and the reader is a solo owner with no finished analysis, offer the Solo-Owner Intake (section below) and build the intake record; then carry on from step 2 with the intake record as the result. If the reader does not want the intake, stop and say what is missing. Ask for it with one short question at a time, three at most, and never ask what the reader has already said. If there is still no conclusion and the reader has a date to meet, fill the one-page paper only: 提案 asks for agreement to check the named unknowns by a date before anything is decided, marked 仮の案. In that case the check dates come after the decision date, 決まったら、最初にすること is the first of those checks, and the reply holds only the paper, the words to say while handing it over, one line naming the run to finish next, and the credit line. If the input names no next run, that line sends the reader back to the first consultation (the front door skill). Give no opinion on the open choice itself.
2. Name the decider and the decision asked (specification item 1).
3. Copy the conclusion into the answer field, unchanged, marked as a do proposal or a do-not-do proposal (item 2).
4. Fill the do list and the stop list from the run only (items 3 and 4).
5. Fill budget and expected result from the run's figures, each with its source in the run; mark anything absent (items 5 and 6).
6. List the likely objections; answer each from the run's facts; mark the unanswered ones 答えは要確認 (item 7).
7. Pick one format by the situation rule in item 8 and state why; lay items 2 to 7 into that format's own output specification (item 9). Whatever the format, the one-page paper is there, between its two marks, ready to hand over.
8. Name the decider and the deadline (item 10); list every unknown (item 11); close the framework layer with the credit line (item 12).
8a. Run the Blocker-Specific Concern Check (addition A) and write the concern into item 7 and the paper.
8b. If the honest conclusion is まだ決めない or やらない and the condition in addition B holds, write the bounded small trial after the paper, with its cap, stop rule and check-in date.
9. Run the runtime self-check below and record the result with the build records. Never show the self-check, its items, or its answers in an output.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: 出力仕様（boss-agreement-kit 上司の合意キット）; Solo-Owner Intake (added in v0.3.0; used only when there is no completed run); Honesty rules (binding on every field); Exclusions (named); Reader layers (output rule); Runtime self-check (run at the end of every output; recorded with the build, never shown to the reader); Amendment 2026-12-22 (retired formats replaced); Amendment 2026-12-26 (v0.3.0 working draft: solo-owner fixes); Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）; Delivered-Sheet Gate (2026-12-27 Standing Override); Design Specification (Self-Contained; Certification Gate); Corporate Executive Alignment & Decision-Mandate Layer (v1.0.0, 2026-12-28); One-Page Internal Decision Sheet for a Meeting the Requester Does Not Attend (v1.0.4, draft trial).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28); Version note (2026-12-29).
