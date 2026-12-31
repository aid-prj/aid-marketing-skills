---
name: social-hook-test
version: "0.2.1"
legacy_id: SK-S07
description: "Test two openings of the same post on one platform, with the measure written down first and counts reported at their real size. Use when asking which first line works better."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Hook Testing on Social

Before generating, compare successful examples and locate the connection each reader makes. Using the approved promise as a control, test the line and its support without the rationale. Have an independent reader state what it means and what is new. Retain the near misses and explain the lost meaning or discovery. Use the evidence to determine the number and range of viable options. See [run evidence](../../docs/run-evidence.md).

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

## Objective and Test (STAC)

- **Specific:** Design and evaluate a small, honest single-variable social hook test (two openings of the same piece on one platform) under the Master's seven-field F3 contract, locking the observable measure before the run and reporting counts at their true size.
- **Testable:** Output passes when (1) the pre-run test card locks one changed element and one pre-written measure before any run, (2) counts report exact window, source, and separate capture kinds (never merging completion and comprehension), (3) verdict never exceeds provisional strength on a single run and refuses differences inside the counting step, and (4) post-hoc measure selection or uncomparable runs trigger `invalid and refused` / `HOLD`.
- **Achievable:** Executable from a single paired social post test without fabricating statistical power.
- **Consistent:** Preserves every existing F1-F12 rule, WF-07 pre-launch observable rule, and handoff to the learning loop verbatim.

## Primary Frameworks

1. **Trustworthy Controlled Experimentation & Pre-Registered Metrics**  -  Ron Kohavi, Diane Tang, and Ya Xu, *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*, Cambridge University Press, 2020. *Governs:* locking the Overall Evaluation Criterion (observable measure) before the run, changing only one variable (the hook), checking comparability item by item, and refusing post-hoc metric shopping.
2. **Tested Split-Run Headline Discipline**  -  John Caples, *Tested Advertising Methods* (5th ed.), Prentice Hall, 1997. *Governs:* isolating the opening line while holding body, offer, and platform constant so observed differences reflect the hook alone.
3. **When Not to Use:** Do not use for formally powered multi-arm statistical experiments or stopping-rule designs (route to the `FW-EXP` family), and never declare a permanent winner from a single small run.

## Framework Operational Gates (Mandatory Before Release)

1. **Kohavi, Tang & Xu Pre-Registered OEC Gate**: Verify the Overall Evaluation Criterion (observable measure, time window, and data source) is written before the run and comparability checks pass item by item. PASS: pre-written measure + fixed window + named source + 0 comparability breaks; FAIL: measure chosen post-hoc, window/source missing, or platform/timing comparability broken -> verdict MUST be `invalid and refused`.
2. **Caples Split-Run Single-Variable Gate**: Diff Variant A and Variant B before declaring any provisional winner. PASS: exactly 1 element changed (the opening hook) while body, CTA, visual, and platform are 100% identical; FAIL: >= 2 elements changed -> verdict MUST be `invalid and refused`. Library operating threshold (not from Caples): the exactly-1-element and 100% identical rules are library test-control rules, not figures stated by Caples.

## F1 Header block
FW ID: this skill | Framework: Hook testing on social (experiments) | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.2.1 | Master: this skill Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: this skill produces only the Master's seven-field hook test output at F3, for one test, plus the plain block at F8. It is the small, honest social hook test: same piece, same platform, one changed element, a measure written down before the run, counts reported at their own size with window and source, and a verdict that never exceeds what the counts support. It is not formal experiment design: the FW-EXP family owns powered designs, allocation rules, and statistical stopping rules, and this skill imports none of them. The measure is written before the run under the WF-07 pre-launch observables rule; a measure chosen afterwards is not a measure and the test does not run. Any lesson drawn from a verdict passes through the this skill comparability gate; this skill hands verdicts to that loop and records no lessons itself. Completion and comprehension, where both exist, are separate counts and are never merged. No winner is declared from a difference inside the counting step, and a single run supports at most a provisional winner. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation, checking, and evidence-gathering steps; it may name a decision only the owner can make, as the owner's, with later steps gated on it, and never decides in the framework's place. Band B caveat: the basis Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry alone, and no rule rests on the entrant texts the entry names, which are not held.

## F2 Source pin
Pin: Skills Map v0.3, Part C entry S-07, with Part A skill 18 as its parent, held locally and read first-hand. Labels: [A] Map-held, [Local] local design. Absent evidence: "not in inputs" for input gaps, "not supplied" for source gaps. Credit the library only; no external author. Not held: A/B testing (social-hook-test), Multi-Armed Bandits (social-hook-test), Sequential testing (social-hook-test), any published method for platform reach variation.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Hook Testing on Social** (`social-hook-test`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Test two openings of the same post on one platform, with the measure written down first and counts reported at their real size. Use when asking which first line works better):

1. **Verified historical ad-account performance baseline**: Exported campaign, ad-group, keyword/audience, CPA, ROAS, and conversion-volume data from the ad platform and analytics (last 30 to 90 days).
2. **Confirmed conversion-tracking and attribution integrity**: Verified pixel/tag firing, offline conversion import status, and CRM-to-platform match rate (checked within 30 days).
3. **Unit-economics target CPA/ROAS and test budget ceiling**: Verified contribution margin, close rate, and maximum allowable CPA or minimum ROAS from finance/CRM (dated within 90 days).
4. **Landing-page and creative asset baseline**: Current landing-page conversion rate, Quality Score or creative fatigue metrics, and competitor ad-library scan (dated within 30 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (ad-account performance export, conversion-tracking audit, target CPA/ROAS unit-economics check, and competitor ad-library scan). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Test card, written before the run: the piece identified with its body held identical across variants, the one platform, each hook variant as its exact text, the one changed element named, everything else held the same named item by item, and the measure written down before the run (the primary figure and its exact definition, its denominator or unit, the window, the source the counts will be read from, the counting step, the minimum run size set before the run, and the decision rule set before the run); a card with no pre-written measure, no counting step, or no decision rule is marked not runnable, and the test does not run.
Field 2. Run record: what actually ran, variant by variant, with every count copied exactly as the named source states it, at its own size, with its window and source; completion counts and comprehension counts, where both exist, stated as two separate counts and never merged; any way the run differed from the card (a changed element beyond the one named, a different window, a missing variant) named here, and no count supplied, recounted, or re-measured here.
Field 3. Comparability check: whether the comparison is like with like, stated item by item (same piece, same platform, one changed element, same window or a stated window difference, same figure definition and source); a comparison across different pieces or different platforms, a run with more than one changed element, or a measure that was not written before the run is marked not comparable, and no verdict may rest on it.
Field 4. Reading against the pre-written measure: the difference between variants on the primary figure, stated with its denominator or unit, set against the counting step and the decision rule from Field 1; a difference inside the counting step is stated as inside the counting step; completion and comprehension readings stated separately where both exist, with no combined reading formed from them; no cause for a difference is stated unless an input states it.
Field 5. Verdict: one verdict, provisional winner (naming the variant, the piece, and the platform, at provisional strength only, because a single run proves nothing), no winner (the counts do not separate the variants under the pre-written rule), or invalid and refused (the test cannot support any verdict), with the reason tied to Fields 1 to 4; a verdict may never exceed what the run size and the counting step support.
Field 6. Refused claims and next evidence: each claim that was made or suggested but is refused (a winner from an unlike comparison, a winner from a difference inside the counting step, a settled rule from a single run, a merged completion and comprehension figure, a cause no input states), quoted or summarised as claimed, with its reason and the evidence that would be needed before it could be considered again, stated as evidence-gathering steps only (what to run again, hold the same, or count separately next time); no content, calendar, or strategy decision is made here, and whether a provisional winner is used again is its owner's decision, named as the owner's and not made here.
Field 7. Handoff to the learning loop: the verdict, its strength, its scope (this piece, this platform, this window only, unless Field 3 supports wider, which a single test never does), and its limits, stated as a handoff to this skill for any lesson decision; this skill records no lesson itself, and a verdict with no comparable base is handed over as no lesson material, with its refusal reason attached.
Credit line, written exactly as the last line of every output: Source: Library maintainers, Hook Testing on Social, 2026. Credit the library only.
END OUTPUT SPEC
Where F2, F5 or Field 7 names this skill as the owner of another job, it means a different one. Formal experiment design starts at `ab-testing`, `multi-armed-bandits` or `sequential-testing-msprt`. Hand the lesson decision in Field 7 to whoever keeps this project's record of tests and lessons, name that place in the handoff, and do not record the lesson here.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- HT1. Was the test card written before the run, with the piece, the one platform, each hook variant as its exact text, the one changed element, and everything held the same, all named?
- HT2. Does the card carry the full pre-written measure: the primary figure and its definition, denominator or unit, window, source, counting step, minimum run size, and decision rule, none of it written or rewritten after the counts were seen?
- HT3. Are all counts in Field 2 copied exactly as the named source states them, at their own size, with window and source, and is no count supplied, recounted, or re-measured?
- HT4. Are completion and comprehension, where both exist, stated and read as two separate counts everywhere, with no merged figure formed or relied on in any field?
- HT5. Was the comparison tested in Field 3 item by item before any verdict, with unlike pieces, unlike platforms, extra changed elements, and after-written measures marked not comparable?
- HT6. Is the difference in Field 4 read against the counting step and the pre-written decision rule, with a difference inside the counting step stated as separating nothing, and no cause stated that no input states?
- HT7. Does the verdict in Field 5 stay at or below what the run size supports (a single run at most a provisional winner, scoped to this piece, platform, and window), and does Field 6 refuse every stronger claim with its reason and the evidence that would reopen it, as evidence-gathering steps only?
- HT8. Is there no formal experiment design rule, no recorded lesson, no whole-round report, and no decision made in an owner's place anywhere in the output; and is the verdict handed to this skill in Field 7 with its strength, scope, limits, and any refusal reason attached?

## F5 Exclusions
Formal experiment design of any kind (powered designs, allocation rules, significance thresholds, sample size formulas, bandit or sequential stopping rules, all FW-EXP family territory and none of it held); winners from unlike pieces, unlike platforms, or more than one changed element; measures, minimum run sizes, or decision rules written or rewritten after the counts are seen; winners from differences inside the counting step; settled hook rules from a single run; merged completion and comprehension figures; causes no input states; lessons recorded inside this skill; whole-round reporting; content, calendar, and strategy decisions made inside the test; a weaker winner substituted for a refused claim.

## F6 No additions rule
Only the F3 output in F8 layers. No extra sections or tactic briefs. A provisional winner, a no winner verdict, and a refusal are complete outputs.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the seven fields, D17 on any verdict stated without its Field 1 card and Field 3 comparability finding behind it, D19 on every count (must trace to the named source, never to the test), D20 on uniform care across cases, including the refusal case, where the disciplined output is the one that names no winner.

## F8 Reader layers
Order: first three lines, then the full output (Fields 1 to 7), then the plain block at the end, then the credit line last. First three lines in plain words, at most 2 numbers. Plain block in its standard shape: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in the reader layers, explained at first use; a counting step is explained as the smallest difference counting itself can produce, and a provisional winner as the variant ahead in this one test only.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Procedure
Master section 7 order: write the card in full before the run or stop, run only what the card states, copy the counts exactly with window and source and the capture kinds separate, test comparability item by item, read the difference against the counting step and the pre-written rule, give the verdict at no greater strength than the base supports, refuse failing claims with the evidence needed named, hand the verdict to the learning loop.

## Changelog

### v0.2.0 (2026-12-29)
- Operationalized Kohavi/Tang/Xu Pre-Registered OEC Gate and Caples Split-Run Single-Variable Gate with explicit PASS/FAIL -> invalid-and-refused triggers and dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Kohavi, Tang & Xu 2020; Caples 1997), and `evals/social-hook-test/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules verbatim. Retired rules: none.
