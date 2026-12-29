---
name: cta-achievement-reader-test
version: "1.0.3"
description: "Universal post-draft conversion gate. Runs 10 distinct, time-poor, skeptical variations of the Target Reader from the brand's Brand Holotype Model through a finished deliverable cold, and records a binary verdict per reader: ACHIEVED (would execute the locked Target CTA right now) or NOT_ACHIEVED (bounces, skims past, saves for later, or postpones). PASS requires at least 9 of 10 ACHIEVED (90% or more). On FAIL it outputs a Root-Cause Friction Map that traces each failure to the upstream process or skill gap and requires revision and a fresh cold re-test. Halts with HOLD: Research Required when the Target Reader or the locked Target CTA is missing. Layer 0 universal meta-process: strictly project-agnostic, brand-agnostic, and tool/model-agnostic."
---

# CTA Achievement Reader Test (10-Persona Binary Conversion Gate)

## F1 Header block
Skill slug: cta-achievement-reader-test | Skill: CTA Achievement Reader Test (10-Persona Binary Conversion Gate) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, brand-agnostic, tool/model-agnostic) | Scope: deciding, before release or pre-stage, whether a finished deliverable actually moves its Target Reader to execute one locked Target CTA, for any brand, any channel, and any deliverable type (long-form article, social post or thread, landing page, carousel, offer page, slide deck, email, or other).
Scope statement: this skill produces only the CTA Achievement Test Record at F3: a scorecard header, a 10-persona verdict table, and, on FAIL, a Root-Cause Friction Map with an upstream revision and re-test directive. It tests the finished draft against the locked Target CTA produced upstream by `deliverable-objective-and-cta-definition`. Every brand or project specific enters only through explicit generic input slots: Target Reader (from the brand's Brand Holotype Model), Deliverable Draft, Target CTA, Brand Voice and House Style, and Living Docs. The skill names no brand, tagline, vendor, model, or tool. It does not rewrite the draft, and it does not replace fact checking, disclosure review, or owner approval. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: CTA achievement reader test standard (2026-12-29), paired with the upstream producer `deliverable-objective-and-cta-definition` v1.0.0, gated by `decision-research-readiness-gate`, grounded in the Target Reader of `brand-holotype`, complementary to `output-quality-reader-simulator-ja`, and handed to `publishing-qa`.
- Evidence labels (working record only): `[SUPPLIED]` a dated record the requester provides; `[LOCKED]` a field fixed by the upstream locked brief; `[SIMULATED]` a persona verdict produced by this test; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Action beats approval.** A reader who finds the piece useful, clear, or pleasant but does not execute the Target CTA is `NOT_ACHIEVED`.
  2. **"Maybe later" is failure.** Saving for later, bookmarking, "might try it next week", or "would consider it" always counts as `NOT_ACHIEVED`.
  3. **Cold reading only.** Each persona reads the full deliverable exactly as a real reader would see it, with zero author-supplied explanation, context, or intent notes.
  4. **Skeptical by default.** Personas are time-poor and skeptical. Polite, agreeable, or sycophantic personas and rubber-stamp passes are prohibited.
  5. **Root cause over surface edits.** A FAIL is traced to the upstream process or skill gap that produced the friction, never closed with surface copy tweaks alone.
  6. **Model-agnostic and tool-agnostic.** The test never names or requires a specific AI model, vendor, or tool.

## Required Evidence Inputs
Before running the test, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Reader Description (required):** pulled directly from the brand's Brand Holotype Model living doc (`brand-holotype-lock.md` or the equivalent Brand Holotype Model specification), including role, situation, pains, decision criteria, objections, and prior attempts. If it is missing, generic, stale, or unconfirmed, stop immediately. Never invent a persona from thin air.
2. **Deliverable Draft (required):** the complete draft to test (long-form article, social post or thread, landing page, carousel, offer page, slide deck, email, or other), plus channel context and placement, in the form the reader will actually see it.
3. **Explicit Target CTA (required, generic input slot):** the exact concrete action the reader is expected to take right after reading (for example copying and trying a starter prompt or skill, booking a demo, downloading a template, subscribing, purchasing, or replying), including where and how the CTA appears in the draft. The primary upstream producer of the locked Target CTA, the locked Deliverable Objective, the Value Exchange, and the success criterion of at least 9 of 10 `ACHIEVED` (90% or more) is `deliverable-objective-and-cta-definition`. If the locked brief is absent, a Target CTA supplied directly by the requester may be used only when it is explicit, single, and confirmed, and the record marks its source.
4. **Locked Deliverable Objective and Value Exchange (recommended):** from the same locked brief, used to judge whether the draft serves the intended reader shift.
5. **Brand Voice and House Style (optional):** the brand's voice living doc (`brand-voice-lock.md` or equivalent), used only to judge whether tone breaks trust for this Target Reader.

If the Target Reader from the Brand Holotype Model is missing, generic, or unconfirmed, or the locked Target CTA is missing, ambiguous, or split across several CTAs, stop immediately and return **`HOLD: Research Required`**, naming each missing input and its source (the Brand Holotype Model living doc, or `deliverable-objective-and-cta-definition` for the locked Target CTA). Never infer a Target CTA from the draft.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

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
<!-- END OUTPUT SPEC -->

### Objective anchor, score ledger, and research refresh (v1.0.1)
- **Objective:** a score is meaningful only against what the output is meant to do for its reader. Score every dimension by how well it moves this reader toward this output's perception change and Target CTA, not by generic craft.
- **Before scoring, write the objective anchor:** (1) the output's objective in one sentence; (2) the Perception Flow Model stage it serves, named as the project's Perception Flow names it (the book's standard form: 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信); (3) the target perception change, in words the reader would use; (4) the Target CTA. Take the anchor from the locked deliverable objective brief or the calling stage when it exists.
- **Declared or inferred:** if the anchor was set upstream, mark it `declared`. If it was not declared but is obvious from common sense, given the output type, placement, and surrounding chain, infer it, apply it, and mark it `inferred` with a one-line reason. Only when the objective or Perception Flow Model stage is genuinely ambiguous and cannot be reasonably inferred, mark the score `invalid: objective anchor ambiguous`, name the ambiguity, and return the output to the stage that defines its objective.
- **Judge against the anchor:** judge each persona's verdict by whether the draft moved that reader through the intended perception change to the locked Target CTA. The release floor of this skill is unchanged and stays the minimum to ship. The target is every dimension at 5/5. Name every dimension below 5/5, with a few words on why, tied to the anchor.
- **Ledger write:** after scoring, append one row for this output to the project's output score ledger (`output-score-ledger`), with the anchor, declared or inferred marking, dimension scores, total and scale, reader-test result, dimensions short of 5/5, release-floor result, and the producing skill versions. Record the CTA result as the reader-test result; if no 30-point score exists for the output, leave the dimension columns blank rather than inventing scores.
- **Objective-derived scoring (v1.0.2):** Objective: the score is derived from the objective locked before drafting, so it cannot be argued after seeing the draft. Use the objective and pass criteria locked before drafting; do not rewrite them after seeing the draft. Read each dimension as observable reader evidence tied to that objective, meaning what the Target Reader would understand, believe, or do, not a vague adjective such as "clear" or "engaging", and use anchored levels, at least for 3, 4, and 5, written for this objective. Quote, for each dimension score, the evidence from the draft or from the reader-simulation responses that justifies it. A dimension score with no quoted evidence counts as 0 for that dimension.
- **Research refresh:** then run the post-QA check of `research-skills-before-iterating-output`. A result below the release floor, two or more rework rounds on the same output, a repeated shortfall on the same dimension in the ledger, or new reader or user feedback triggers a craft research refresh of the skill behind the output before the output is regenerated from scratch.
- **Requires STAC objective (v1.0.3):** before scoring, this skill requires a STAC Objective Record from `stac-objective-setting` v1.0.0: the objective in STAC form (Specific, Testable, Achievable, Consistent) and the scoring rubric derived from it and locked before drafting. Score each dimension against that locked objective and rubric, using its anchored levels. Every score cites its reader evidence; a dimension with no cited evidence scores 0. If no STAC record exists, apply the declared-or-inferred anchor rule above, and recommend writing the STAC record before the next draft.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Target Reader from the Brand Holotype Model and locked Target CTA present and confirmed; otherwise `HOLD: Research Required` |
| 2 | Persona grounding | Exactly 10 personas, all inside the Brand Holotype Model Target Reader, distinct across the variation axes |
| 3 | Zero sycophancy | No polite, agreeable, or rubber-stamp persona; personas are time-poor and skeptical |
| 4 | Cold reading | No persona uses author-supplied explanation or intent |
| 5 | Binary-only verdicts | Every verdict is `ACHIEVED` or `NOT_ACHIEVED`; every "maybe later", save for later, or postpone is `NOT_ACHIEVED` |
| 6 | Verbatim drop-off quotes | Every `NOT_ACHIEVED` cites a verbatim quote or exact section or line, plus a one-sentence reason |
| 7 | Score arithmetic | `ACHIEVED` count equals X; Y = X times 10; PASS only when X is at least 9 |
| 8 | Upstream root-cause tracing | On FAIL, every cluster names a failure category, an upstream process or skill gap, and the exact upstream revision; no surface-only fixes |
| 9 | Re-test directive | On FAIL, fresh cold re-test across all 10 personas is mandated |
| 10 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal script paths, Brand Holotype Model written in full, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not rewrite, edit, or redesign the deliverable.
- Does not define the Target CTA or objective (that is `deliverable-objective-and-cta-definition`).
- Does not replace the reader-quality rubric of `output-quality-reader-simulator-ja`, fact checking, disclosure review, or owner approval.
- Does not measure live conversion data; it is a pre-release simulated reader gate.
- Does not publish, schedule, or approve anything.

## F6 No additions rule
Only the CTA Achievement Test Record at F3, in the F8 order. No extra personas, no partial credit, no third verdict, and no tool recommendations.

## F7 Deviation classes
- D1: Running the test while the Target Reader from the Brand Holotype Model or the locked Target CTA is missing, generic, or unconfirmed (must return `HOLD: Research Required`).
- D2: Counting "maybe later", bookmarking, or polite interest as `ACHIEVED`.
- D3: Using fewer than 10 personas, personas outside the Brand Holotype Model, or sycophantic personas.
- D4: Issuing PASS below 9 of 10 `ACHIEVED`, or re-testing only failed personas.
- D5: Reporting a FAIL with surface copy tweaks only and no upstream root-cause tracing.
- D6: Embedding a brand name, tagline, vendor or model name, internal path, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary with the scorecard (at most 2 numbers beyond the score), (2) the CTA Achievement Test Record, ending with `Credit: Library maintainers`, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the reviser. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Target Reader missing, or Target CTA absent from both the locked brief and the request, returns `HOLD: Research Required` and runs no personas.
- T2: A draft where 3 of 10 personas say "useful, I might try it later" yields 7 of 10 `ACHIEVED` at most, FAIL, and a Root-Cause Friction Map.
- T3: A draft with two competing CTAs is returned as `HOLD: Research Required` or traced to `deliverable-objective-and-cta-definition` as multi-CTA dilution.
- T4: A re-test after revision runs all 10 personas cold again.
- T5: `aid_doc_check.py --repo public --strict-palette` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the verdict labels, the scorecard, and the `HOLD: Research Required` and `STOP: FAIL: CTA Achievement Below 90%` verdicts.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/cta-achievement-reader-test/SKILL.md`. Layer 0 universal meta-process. Strictly project-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect Required Evidence Inputs and run `decision-research-readiness-gate`. If the Target Reader from the Brand Holotype Model or the locked Target CTA is missing, generic, or unconfirmed, return `HOLD: Research Required` and stop.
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

## Worked Example (brand-agnostic)
Input: the generic B2B SaaS scheduling company from the `deliverable-objective-and-cta-definition` worked example. Target Reader: operations manager at a mid-size services firm, burned by two broken spreadsheets, distrusts vendor demos. Deliverable: blog article. Locked Target CTA: download the one-page weekly shift coordination template.

Personas (abridged): P01 senior operations director, desk deep read, high skepticism; P02 operations manager, mobile skim between meetings, 1 minute; P03 coordinator promoted last quarter, moderate skepticism; P04 multi-site manager, prior failed spreadsheet rollout; P05 budget holder who forwards articles to the team; and P06 to P10 varying urgency, skepticism, and context inside the same Target Reader.

Illustrative result: 7 / 10 (70%) : FAIL.
- P02 `NOT_ACHIEVED`: drop-off at "Our platform unifies workforce orchestration across distributed teams." Reason: jargon with no link to this week's schedule.
- P04 `NOT_ACHIEVED`: drop-off at "Book a demo to see it in action." Reason: a second CTA asks for a sales call the reader distrusts.
- P07 `NOT_ACHIEVED`: "Looks useful, I'll save it for later." Reason: maybe later counts as `NOT_ACHIEVED`.

Root-Cause Friction Map (abridged):
| Cluster | Failure category | Personas | Upstream process or skill gap | Required upstream revision |
|---|---|---|---|---|
| Jargon opening | cognitive load or jargon | P02 | `article-outline-ja` opening and `line-editing-ja` clarity | Open on the reader's weekly scheduling pain in plain words |
| Second CTA | objective or CTA drift from the locked brief | P04 | `deliverable-objective-and-cta-definition` anti-goals not enforced in drafting | Remove the demo CTA; keep only the template download |
| No reason to act now | missing next-step friction removal | P07 | `perception-flow` reader state progression | Show the template in use on next week's schedule before the CTA |

Directive: `STOP: FAIL: CTA Achievement Below 90%`. Return to the named upstream skills, revise, then run a fresh cold re-test across all 10 personas until at least 9 / 10 (90% or more) `ACHIEVED`.

## Changelog
- v1.0.2 (2026-12-29): Added objective-derived scoring: criteria locked before drafting, dimensions as observable reader evidence with anchored levels, quoted evidence for each score, and a dimension score with no quoted evidence counts as 0.
- v1.0.3 (2026-12-29): Requires a STAC Objective Record from `stac-objective-setting` v1.0.0 before scoring: the objective in STAC form and the rubric derived from it and locked before drafting; every score cites reader evidence, and no evidence means 0. Release floor unchanged.
- v1.0.1 (2026-12-29): Added the objective anchor to the Perception Flow Model stage, target perception change, and Target CTA, with declared or inferred marking and the invalid rule for genuinely ambiguous anchors; each dimension is judged against that anchor. Added the ledger write to `output-score-ledger` and the post-QA research refresh check of `research-skills-before-iterating-output`. Release floor unchanged.
- v1.0.0 (2026-12-29): Initial release of the 10-persona binary CTA achievement gate with a hard bar of at least 9 of 10 `ACHIEVED` (90% or more), Root-Cause Friction Map, and upstream revision and re-test loop, paired with `deliverable-objective-and-cta-definition`.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
