# STAC Objective Record: template

Copy this template for each output. Keep the field labels exactly as written, because the structural check (`scripts/validate_stac_objective.py`) looks for them. Replace every `<...>` placeholder. Write `not supplied` for anything missing; never invent it.

```markdown
# STAC Objective Record
Output: <working title> | Type: <article, post, thread, carousel, slide deck, landing page, email, short line, other> | Channel slot: <where the reader meets it>
Record version: v<n> | Supersedes: <none, or earlier version and reason>
Objective anchor: declared | inferred (<one-line reason>)
Verdict: LOCKED | LOCKED (inferred) | HOLD: Research Required | HOLD: Objective Ambiguous | FAIL

## Objective anchor
- Target Reader: <role, situation, starting belief; source and date>
- Perception Flow Model stage: <stage name, as the project's Perception Flow names it>
- Perception change: from "<current belief in the reader's words>" to "<target belief in the reader's words>"
- Target CTA: <exactly one action>

## S: Specific
<One or two sentences stating who changes, at which stage, from what to what, and what they do.>
S check: PASS | FAIL (<reason>)

## T: Testable
- Test method: <reader simulation or reader test, number of simulated readers, when it runs (before release)>
- Reader evidence of success: <what the simulated reader would say, understand, believe, or do>
- Pass bar: <release floor of the scoring skill, for example at least 27/30 and no dimension below 4/5; target 30/30; reader-test bar if one applies>
- Gate rule: a draft that fails the test does not ship; it is regenerated from scratch.
T check: PASS | FAIL (<reason>)

## A: Achievable
- Reader starting point: <what the reader believes or does now>
- Proof and assets available: <examples, data, templates, prompts, space or length>
- Why one output can make this step: <reason>
A check: PASS | FAIL (<reason>)

## C: Consistent (bottom-up trace)
| Order | Layer | What it says | Source and date | Consistent? |
|---|---|---|---|---|
| 1 | Strategy | <...> | <...> | yes / no |
| 2 | Canonical Quadrant | <...> | <...> | yes / no |
| 3 | Brand Holotype Model | <...> | <...> | yes / no |
| 4 | Perception Flow Model | <...> | <...> | yes / no |
| 5 | Brief | <...> | <...> | yes / no |
Foundation-order check (if the project has one): <result or not run>
C check: PASS | FAIL (<reason>)

## Locked scoring rubric (derived from the objective, locked before drafting)
Scoring skill and version: <name and version> | Scale: <for example 6 dimensions x 5 = 30>

### D1: <dimension name>
- Objective link: <how it serves the perception change and Target CTA>
- Observable reader evidence: <what the target reader would understand, believe, say, or do>
- 1: <reader evidence at this level>
- 2: <reader evidence at this level>
- 3: <reader evidence at this level>
- 4: <reader evidence at this level>
- 5: <reader evidence at this level>
- Evidence requirement: <what the scorer must cite>

### D2 to D6 (or the scoring skill's own dimensions)
<same fields for each dimension>

Rubric rules:
- Every score cites its evidence. No evidence means 0 for that dimension.
- The rubric is locked before drafting and is not rewritten after seeing a draft.
- A change to the rubric creates a new dated record version with the reason; every draft is re-scored under the new version.

## Lock
Locked before drafting: yes | no
Lock date and time: <YYYY-MM-DD HH:MM, time zone>

## Handoff
- To drafting: <skills>
- To scoring and reader tests: <skills>
- To ledger: deliverable-score-tracking
```
