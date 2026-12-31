---
name: cta-achievement-reader-test
version: "1.1.1"
description: "Checks a finished deliverable with 10 skeptical target readers and records whether each would take the locked target action now. Use after a draft, before release. Pass needs at least 9 of 10. On failure it maps the friction to the upstream gap and requires a fresh re-test. Holds if the reader or the locked action is missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# CTA Achievement Reader Test (10-Persona Binary Conversion Gate)

For a [preflight rebuild](../../docs/preflight-rebuild.md), read references/rules.md first. Keep the target fixed and retest every action-bearing alternative independently. Keep the detailed scorecards internal.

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

- **Specific:** Stress-test a finished deliverable with 10 skeptical target readers (from the Brand Holotype Model) to determine whether each would take the locked Target CTA right now, requiring >= 9/10 (90%) to PASS and mapping any failure to its upstream root cause before a fresh re-test.
- **Testable:** Output passes when (1) all 10 skeptical personas emit binary Yes/No verdicts with cited deliverable evidence, (2) PASS requires >= 9/10 (90%) with zero rounding up, (3) any FAIL includes the Root-Cause Friction Map and Upstream Revision and Re-Test Directive, and (4) missing finished deliverable, missing Target Reader, or missing locked Target CTA triggers an immediate `HOLD`.
- **Achievable:** Deterministic pre-release binary conversion gate across articles, pages, slides, and posts.
- **Consistent:** Preserves every existing F3 rule, 10-persona table, >= 90% pass bar, v1.0.1 objective anchor/score ledger rules, Handoff Contract, and `references/` files verbatim.

## Primary Frameworks

1. **Behavior Model (B = MAP: Motivation, Ability, Prompt)** - BJ Fogg, *Tiny Habits: The Small Changes That Change Everything*, Houghton Mifflin Harcourt, 2019. *Governs:* diagnosing why each hesitant persona says No to taking the Target CTA right now (motivation gap, friction/ability gap, or unclear prompt).
2. **Persuasion Knowledge Model** - Marian Friestad and Peter Wright, "The Persuasion Knowledge Model: How People Cope with Persuasion Attempts", *Journal of Consumer Research*, Vol. 21, No. 1, pp. 1-31, 1994. *Governs:* keeping all 10 simulated personas genuinely skeptical rather than compliant cheerleaders.
3. **System 1 / System 2 Decision Friction** - Daniel Kahneman, *Thinking, Fast and Slow*, Farrar, Straus and Giroux, 2011. *Governs:* testing whether the CTA makes sense immediately and survives analytical scrutiny when a busy marketer decides whether to act.
4. **When Not to Use:** Never run without a locked Target CTA and Target Reader (issue `HOLD`), and never patch scores without an upstream fix and fresh re-test.

## Framework Operational Gates (Mandatory Before Release)

1. **Fogg B=MAP Conversion Diagnosis Gate**: For every persona voting `No` among the 10 skeptical readers, classify the exact failure root in the Root-Cause Friction Map as Motivation (M), Ability/Friction (A), or Prompt (P). PASS: >= 9/10 (`>= 90%`) vote `Yes` with all 3 B=MAP factors satisfied; FAIL: < 9/10 -> every `No` MUST cite M, A, or P plus the upstream fix required. Library operating threshold (not from Fogg): the >= 9/10 (90%) pass bar is the library CTA test floor, not a figure stated by Fogg.
2. **Friestad & Wright PKM Skepticism Calibration Gate**: Verify that all 10 personas evaluate persuasion intent critically (not compliant cheerleaders). PASS: 100% of persona verdicts cite a specific trust/proof line from the deliverable or flag a concrete PKM skepticism objection; FAIL: generic un-cited 'Yes' votes -> test invalid and must be re-run. Library operating threshold (not from Friestad & Wright): the 100% cited-verdict rule is a library completeness check, not a figure stated by Friestad & Wright.
3. **Kahneman System 1/2 Friction Gate**: Confirm the CTA is understood immediately (System 1) and withstands analytical risk/effort scrutiny (System 2). PASS: 0 personas report confusion about what happens after clicking/copying or hidden effort cost; FAIL: >= 2 personas cite unclear next step or hidden effort -> score < 9/10 (FAIL). Library operating threshold (not from Kahneman): the >= 2 persona trigger and < 9/10 floor are library test rules, not figures stated by Kahneman.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The finished deliverable, the locked Target CTA, and the Target Reader from the Brand Holotype Model.

**Outputs**
- Ten reader verdicts, ACHIEVED or NOT_ACHIEVED, and PASS only when at least 9 of 10 are ACHIEVED.

**Failure behaviour**
- If the Target CTA is not locked, do not run the test.
- On FAIL, return the fixes. Do not mark the deliverable ready.

## Required Evidence Inputs
Before running the test, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Reader Description (required):** pulled directly from the brand's Brand Holotype Model living doc (`brand-holotype-lock.md` or the equivalent Brand Holotype Model specification), including role, situation, pains, decision criteria, objections, and prior attempts. If it is missing, generic, stale, or unconfirmed, stop immediately. Never invent a persona from thin air.
2. **Deliverable Draft (required):** the complete draft to test (long-form article, social post or thread, landing page, carousel, offer page, slide deck, email, or other), plus channel context and placement, in the form the reader will actually see it.
3. **Explicit Target CTA (required, generic input slot):** the exact concrete action the reader is expected to take right after reading (for example copying and trying a starter prompt or skill, booking a demo, downloading a template, subscribing, purchasing, or replying), including where and how the CTA appears in the draft. The primary upstream producer of the locked Target CTA, the locked Deliverable Objective, the Value Exchange, and the success criterion of at least 9 of 10 `ACHIEVED` (90% or more) is `deliverable-objective-and-cta-definition`. If the locked brief is absent, a Target CTA supplied directly by the requester may be used only when it is explicit, single, and confirmed, and the record marks its source.
4. **Locked Deliverable Objective and Value Exchange (recommended):** from the same locked brief, used to judge whether the draft serves the intended reader shift.
5. **Brand Voice and House Style (optional):** the brand's voice living doc (`brand-voice-lock.md` or equivalent), used only to judge whether tone breaks trust for this Target Reader.

If the Target Reader from the Brand Holotype Model is missing, generic, or unconfirmed, or the locked Target CTA is missing, ambiguous, or split across several CTAs, stop immediately and return **`HOLD: Research Required`**, naming each missing input and its source (the Brand Holotype Model living doc, or `deliverable-objective-and-cta-definition` for the locked Target CTA). Never infer a Target CTA from the draft. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### 1. Evidence gate
Record the inputs, their sources and dates, and the `decision-research-readiness-gate` result. On `HOLD: Research Required`, output only the hold, the missing inputs, and the sources that must supply them.

### 2. 10-Persona Skeptical Target-Reader Simulation (core engine)
Instantiate exactly 10 distinct, realistic, time-poor, skeptical variations derived strictly from the Brand Holotype Model Target Reader. Vary them across these axes, and record which axes each persona varies:
- seniority or role authority (individual contributor, manager, director, executive approver);
- immediate urgency and time budget (under 1 minute, a few minutes, a planned read);
- baseline skepticism (mild, moderate, high);
- prior failed attempts with similar offers, tools, or content;
- reading context (mobile skim, desk deep read, between meetings, forwarded by a colleague).

Rules:
- Every persona stays inside the Brand Holotype Model Target Reader. A persona outside it is invalid and must be replaced.
- No polite, agreeable, or sycophantic persona. No rubber-stamp pass. No persona is told the author's intent.
- Each persona reads the full deliverable cold.

Each persona outputs:
1. Persona profile: one line, a grounded variation of the Brand Holotype Model Target Reader.
2. Reading mode and attention budget.
3. Binary verdict: `ACHIEVED` (would actually execute the exact Target CTA right now, unprompted) or `NOT_ACHIEVED` (bounces, skims past, saves for later, or postpones).
4. Exact friction point or drop-off line cited: a verbatim quote, or the exact section or line where momentum broke or trust failed, plus a one-sentence plain reason. An `ACHIEVED` persona cites the line that carried it to act, or states "no blocking friction" with the line that resolved its main objection.

### 3. Hard pass bar (at least 90%)
- **PASS:** at least 9 of 10 (90% or more) `ACHIEVED` verdicts. The deliverable is cleared for release or pre-stage and handed to the next QA gate.
- **FAIL (fewer than 9 of 10):** hard stop, `STOP: FAIL: CTA Achievement Below 90%`. Output the Root-Cause Friction Map and the upstream revision and re-test directive.

### 4. Root-Cause Friction Map (required on FAIL)
- Cluster every `NOT_ACHIEVED` friction point by failure category: target or positioning mismatch; missing proof or evidence; weak value-to-effort ratio on the CTA; premature or buried CTA placement; cognitive load or jargon; missing next-step friction removal; objective or CTA drift from the locked brief; other (named).
- Trace each cluster back to the upstream process or skill gap that produced it, for example `brand-holotype` (Target Reader), `perception-flow` (reader state progression), `category-entry-points` (entry context), `deliverable-objective-and-cta-definition` (objective, CTA, value exchange), `article-outline-ja` (structure and CTA placement), `note-long-form-article-ja` or `b2b-landing-page-wireframe-and-copy-ja` (drafting), or `line-editing-ja` (clarity). Never close a cluster with surface copy tweaks alone.
- Specify the exact upstream revision required for each cluster.
- Mandate a fresh cold re-test across all 10 personas after revision, repeated until at least 9 of 10 (90% or more) `ACHIEVED`. Re-testing only the failed personas is not allowed.

### 5. Output template
```
# CTA Achievement Test Record
Deliverable: <title> | Type: <type> | Channel slot: <channel and placement>
Target Reader source: <Brand Holotype Model living doc, version or date>
Target CTA: <exact action> | CTA source: deliverable-objective-and-cta-definition brief <version or date> | requester-supplied
Evidence gate: GO | HOLD: Research Required

## Scorecard
<X> / 10 (<Y>%) : PASS | FAIL

## 10-Persona Verdict Table
| # | Persona profile (Brand Holotype Model variation) | Reading mode and attention budget | Verdict | Friction point or drop-off line (verbatim) | Reason |
|---|---|---|---|---|---|
| P01 | ... | ... | ACHIEVED / NOT_ACHIEVED | "..." | ... |
| ... | ... | ... | ... | ... | ... |
| P10 | ... | ... | ... | ... | ... |

## Root-Cause Friction Map (FAIL only)
| Cluster | Failure category | Personas | Verbatim friction | Upstream process or skill gap | Required upstream revision |
|---|---|---|---|---|---|

## Upstream Revision and Re-Test Directive (FAIL only)
STOP: FAIL: CTA Achievement Below 90%
- Return to: <upstream skills, in order>
- Revise: <exact upstream revisions>
- Re-test: fresh cold run of cta-achievement-reader-test across all 10 personas until at least 9 / 10 (90% or more) ACHIEVED

## Next handoff
PASS: <next QA gate, for example output-quality-reader-simulator-ja where applicable, then publishing-qa>
```

Credit: Library maintainers
END OUTPUT SPEC
**Fitting the test to this reader:** keep the five persona axes, but take the values on each axis from this Target Reader's own situation. For role authority, use who decides, who pays, who uses and who influences in this purchase, and use the places and moments where this reader really meets the piece.

**When the final act happens later or in another place:** the locked Target CTA is the nearest observable step this reader can take at the moment of contact. Judge `ACHIEVED` on that step, and record the later act it leads to. The 9 of 10 bar does not change.

### Objective anchor, score ledger, and research refresh (v1.0.1)
- **Objective:** a score is meaningful only against what the output is meant to do for its reader. Score every dimension by how well it moves this reader toward this output's perception change and Target CTA, not by generic craft.
- **Before scoring, write the objective anchor:** (1) the output's objective in one sentence; (2) the Perception Flow Model stage it serves, named as the project's Perception Flow names it (the book's standard form (legacy): 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信); (3) the target perception change, in words the reader would use; (4) the Target CTA. Take the anchor from the locked deliverable objective brief or the calling stage when it exists.
- **Declared or inferred:** if the anchor was set upstream, mark it `declared`. If it was not declared but is obvious from common sense, given the output type, placement, and surrounding chain, infer it, apply it, and mark it `inferred` with a one-line reason. Only when the objective or Perception Flow Model stage is genuinely ambiguous and cannot be reasonably inferred, mark the score `invalid: objective anchor ambiguous`, name the ambiguity, and return the output to the stage that defines its objective.
- **Judge against the anchor:** judge each persona's verdict by whether the draft moved that reader through the intended perception change to the locked Target CTA. The release floor of this skill is unchanged and stays the minimum to ship. The target is every dimension at 5/5. Name every dimension below 5/5, with a few words on why, tied to the anchor.
- **Ledger write:** after scoring, append one row for this output to the project's output score ledger (`output-score-ledger`), with the anchor, declared or inferred marking, dimension scores, total and scale, reader-test result, dimensions short of 5/5, release-floor result, and the producing skill versions. Record the CTA result as the reader-test result; if no 30-point score exists for the output, leave the dimension columns blank rather than inventing scores.
- **Objective-derived scoring (v1.0.2):** Objective: the score is derived from the objective locked before drafting, so it cannot be argued after seeing the draft. Use the objective and pass criteria locked before drafting; do not rewrite them after seeing the draft. Read each dimension as observable reader evidence tied to that objective, meaning what the Target Reader would understand, believe, or do, not a vague adjective such as "clear" or "engaging", and use anchored levels, at least for 3, 4, and 5, written for this objective. Quote, for each dimension score, the evidence from the draft or from the reader-simulation responses that justifies it. A dimension score with no quoted evidence counts as 0 for that dimension.
- **Research refresh:** then run the post-QA check of `research-skills-before-iterating-output`. A result below the release floor, two or more rework rounds on the same output, a repeated shortfall on the same dimension in the ledger, or new reader or user feedback triggers a craft research refresh of the skill behind the output before the output is regenerated from scratch.
- **Requires STAC objective (v1.0.3):** before scoring, this skill requires a STAC Objective Record from `stac-objective-setting` v1.0.0: the objective in STAC form (Specific, Testable, Achievable, Consistent) and the scoring rubric derived from it and locked before drafting. Score each dimension against that locked objective and rubric, using its anchored levels. Every score cites its reader evidence; a dimension with no cited evidence scores 0. If no STAC record exists, apply the declared-or-inferred anchor rule above, and recommend writing the STAC record before the next draft.

## Procedure
1. Collect Required Evidence Inputs and run `decision-research-readiness-gate`. If the Target Reader from the Brand Holotype Model or the locked Target CTA is missing, generic, or unconfirmed, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Confirm the Target CTA, Deliverable Objective, Value Exchange, and success criterion against the locked brief from `deliverable-objective-and-cta-definition`.
3. Instantiate 10 distinct skeptical personas inside the Brand Holotype Model Target Reader.
4. Run each persona cold through the full deliverable and record profile, reading mode, binary verdict, verbatim friction point, and reason.
5. Count `ACHIEVED` verdicts and write the scorecard.
6. On PASS (at least 9 of 10), clear the deliverable for the next QA gate.
7. On FAIL, write the Root-Cause Friction Map, trace each cluster to its upstream process or skill gap, issue the upstream revision and re-test directive, and repeat until PASS.
8. Run the F4 self-check and hand off.

## Handoff Contract
### Upstream Inputs
- `deliverable-objective-and-cta-definition`: primary upstream producer of the locked Deliverable Objective, Single Target CTA, Value Exchange, and the success criterion of at least 9 of 10 `ACHIEVED` (90% or more).
- `brand-holotype` and the Brand Holotype Model living doc (`brand-holotype-lock.md` or equivalent): Target Reader Description.
- Drafting skills, after editing and fact checks: the complete Deliverable Draft and channel context.
- Optional: Brand Voice and House Style living doc (`brand-voice-lock.md` or equivalent).
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.

### Downstream Handoffs
- PASS: `output-quality-reader-simulator-ja` where that reader-quality gate applies, then `publishing-qa`, then owner approval.
- FAIL: back to the upstream skill named in the Root-Cause Friction Map (for example `deliverable-objective-and-cta-definition`, `brand-holotype`, `perception-flow`, `article-outline-ja`, `note-long-form-article-ja`, `b2b-landing-page-wireframe-and-copy-ja`, or `line-editing-ja`), then a fresh cold re-test across all 10 personas.
- `publishing-qa`: verifies the PASS record for conversion-oriented or action-oriented deliverables before READY.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Fogg B=MAP Diagnosis (M/A/P root cause on every No, >= 9/10 bar), Friestad & Wright PKM Calibration (100% cited evidence), and Kahneman System 1/2 Friction gates with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Fogg 2019; Friestad & Wright 1994; Kahneman 2011), and `evals/cta-achievement-reader-test/cases.yaml` + `assertions.json`.
- Preserved all existing F3 rules, 10-persona binary gate (>= 9/10), Root-Cause Friction Map, Handoff Contract, and `references/` files verbatim. Retired rules: none.
