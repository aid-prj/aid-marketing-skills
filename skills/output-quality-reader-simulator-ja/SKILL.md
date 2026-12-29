---
name: output-quality-reader-simulator-ja
legacy_id: SK-RS-001
version: "1.1.3"
description: "Scores Note articles, explainers, X posts, and visual explainers with simulated Japanese corporate marketer readers on mobile. Use before publishing Japanese content. Uses a 30-point reader rubric, with a passing bar of 27/30, and gives before-and-after fixes until the draft passes."
---

# Output Quality Reader Simulator (日本語コンテンツ 読み手シミュレーション検証)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Score Note articles, explainers, X posts/threads, and rendered visual explainers through simulated Japanese corporate marketer readers on mobile against the 30-point reader rubric (passing bar >= 27/30, target 30/30) anchored to the deliverable's locked objective, returning concrete before-and-after fixes until PASS.
- **Testable:** Output passes when (1) every dimension score cites observable reader evidence from the supplied draft, (2) scoring is anchored to the locked objective (or explicitly marked inferred when obvious), (3) failing drafts (< 27/30) receive concrete before-and-after fixes rather than vague impressions, and (4) missing draft text or genuinely ambiguous objectives trigger `HOLD`.
- **Achievable:** Pre-publish simulated reader gate across Japanese text and visual deliverables.
- **Consistent:** Preserves every existing Input/Output/Failure contract and `references/` rubric verbatim.

## Primary Frameworks

1. **Elaboration Likelihood Model (Reader Scrutiny & Value Perception)** - Richard E. Petty and John T. Cacioppo, *Communication and Persuasion: Central and Peripheral Routes to Attitude Change*, Springer-Verlag, 1986. *Governs:* judging whether a busy corporate marketer sees substantive, actionable value rather than surface polish.
2. **System 1 Mobile Scanning & Comprehension** - Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011; Jakob Nielsen, "How Users Read on the Web", *Nielsen Norman Group*, 1997. *Governs:* mobile first-screen readability, cognitive friction, and immediate relevance checks.
3. **Behavior Model (B = MAP)** - BJ Fogg, *Tiny Habits: The Small Changes That Change Everything*, Houghton Mifflin Harcourt, 2019. *Governs:* testing whether the reader is motivated and able to try the next step after reading.
4. **When Not to Use:** Do not score an unsupplied draft or wing scores without citing specific text/visual evidence (issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **Petty & Cacioppo ELM Central-Value Gate**: Verify whether simulated Japanese corporate marketers cite concrete central-route value (usable steps, verified numbers, decision clarity) vs. hollow peripheral polish. PASS: >= 4/5 on substance/value dimensions backed by quoted draft lines; FAIL: generic summary prose with 0 actionable mechanism -> score < 27/30 (FAIL). Library operating threshold (not from Petty & Cacioppo): the >= 4/5 dimension score and 27/30 floor are library scoring rules, not figures stated by Petty & Cacioppo.
2. **Kahneman & Nielsen Mobile First-Screen Gate**: Check the first mobile screen (first ~150 JA chars / 3-4 lines) for immediate relevance and scannability. PASS: target reader recognizes their own problem on screen 1 with 0 dense wall-of-text paragraphs (> 160 JA chars); FAIL: generic '昨今' opener or dense prose block -> FAIL and rewrite. Library operating threshold (not from Kahneman & Nielsen): the ~150 JA char, 3-4 line and > 160 JA char limits are library first-screen limits, not figures stated by Kahneman or Nielsen.
3. **Fogg B=MAP Trial-Intent Gate**: Audit the closing step for Motivation, Ability, and Prompt. PASS: reader states a concrete next action they can try in <= 10 minutes with existing tools; FAIL: vague ending ('参考にしてみてください') with no concrete prompt -> score < 27/30. Library operating threshold (not from Fogg): the <= 10 minutes trial limit and 27/30 floor are library rules, not figures stated by Fogg.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The draft Note article, explainer, X post or thread, or rendered visual explainer.
- The locked objective and the reader rubric.

- The target reader named by the locked objective. The readers are built from that person, as references/rules.md section 2 says; corporate marketers are the readers only when they are the target.
- The time and means for the first step. Set one limit from what this target reader has available before scoring, and use it wherever this skill or its rubric gives a number of minutes.

**Outputs**
- A 30-point reader score from simulated readers, and Before to After fixes until the passing bar is met.

**Failure behaviour**
- If a required reading file cannot be read, stop and say so.
- Below the passing bar, the draft is not ready to publish.

### Binary failure note (diagnosis only)
Objective: choose the fix from a clear yes-or-no on a named failure, without changing the release score.

- Keep the 0 to 5 scores, the >= 27/30 floor, the >= 4/5 dimension floor, and the ledger scale unchanged.
- For each dimension scored below 5, add one line: the named failure, present or absent, and the quoted line from the draft or the reader response.
- Use that line, plus the Gulf label from delete-and-rebuild-rule Step 0b, to decide the fix.
- Do not replace the 30-point score with this note, and do not use it to pass a draft that missed the floor.

Put these diagnostic lines under section 5 of the existing output contract, beside the fixes they explain, so the 7-section output stays as defined.

## Skills Executed
- `publishing-qa` v0.1.5, aid-marketing-skills: PASS: hygiene and release gate check of this file before the integration pull request.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F3 MANDATORY OUTPUT RULES; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v1.1.2 (2026-12-29)
- Objective: the diagnostic-note eval passes only when the final score is unchanged. The binary-failure-note-keeps-scores eval now asks for a final score line and requires that whole line to equal Final score: 26/30. Fix record: the automatic answer check accepted any answer containing 26, so an answer that mentioned the old score and reported a different final score could pass.

### v1.1.1 (2026-12-29)
- Objective: the fix is chosen from a clear yes-or-no on a named failure, without changing the release score. Added Binary failure note (diagnosis only), which records for each dimension below 5 the named failure, present or absent, and a quoted line, and uses it with the Gulf label from delete-and-rebuild-rule Step 0b only to choose the fix; the 0 to 5 scores, floors and ledger are unchanged. Added an eval case that checks the note leaves scores unchanged. Fix record: at the scoring output stage, a dimension below 5 carried only its score and a short reason, with no separate statement of whether a named failure was present.

### v1.1.0 (2026-12-29)
- Operationalized Petty & Cacioppo ELM Central-Value (>= 4/5), Kahneman & Nielsen Mobile First-Screen (<= 150 JA chars relevance), and Fogg B=MAP Trial-Intent (<= 10 min action) gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Petty & Cacioppo 1986; Kahneman 2011; Nielsen 1997; Fogg 2019), and extended `evals/output-quality-reader-simulator-ja/cases.yaml` with a known-bad refusal case.
- Preserved all existing contracts, `references/` files, and existing eval case verbatim. Retired rules: none.
