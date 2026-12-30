
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

During preflight, verify that the requested action is currently available to the intended reader and that its actual destination is confirmed before introducing it. If proof is absent, omit the prompt, preserve the locked objective, record the exact gap and continue the supported draft under a hold. Never lower the objective to gain a pass. A genuinely action-free brief can skip this gate with a recorded reason. For every eligible alternative, run a fresh blind panel against the same target and threshold. Return failed friction points to the drafting assistant for revision and retest. Simulation never proves actual conversion.

## F1 Header block
Skill slug: cta-achievement-reader-test | Skill: CTA Achievement Reader Test (10-Persona Binary Conversion Gate) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.3 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, brand-agnostic, tool/model-agnostic) | Scope: deciding, before release or pre-stage, whether a finished deliverable actually moves its Target Reader to execute one locked Target CTA, for any brand, any channel, and any deliverable type (long-form article, social post or thread, landing page, carousel, offer page, slide deck, email, or other).
Scope statement: this skill produces only the CTA Achievement Test Record at F3: a scorecard header, a 10-persona verdict table, and, on FAIL, a Root-Cause Friction Map with an upstream revision and re-test directive. It tests the finished draft against the locked Target CTA produced upstream by `deliverable-objective-and-cta-definition`. Every brand or project specific enters only through explicit generic input slots: Target Reader (from the brand's Brand Holotype Model), Deliverable Draft, Target CTA, Brand Voice and House Style, and Living Docs. The skill names no brand, tagline, vendor, model, or tool. It does not rewrite the draft, and it does not replace fact checking, disclosure review, or owner approval. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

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
