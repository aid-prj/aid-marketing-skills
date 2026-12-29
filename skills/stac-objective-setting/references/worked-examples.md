# STAC Objective Setting: worked examples

All examples use a made-up company: a scheduling-software company selling to operations teams. They show the shape of the record; the full field list is in [objective-template.md](objective-template.md).

## Example 1: a good STAC objective (verdict LOCKED)

```markdown
# STAC Objective Record
Output: "A lighter way to fix next week's shifts" | Type: article | Channel slot: company blog, reached from the newsletter
Record version: v1 | Supersedes: none
Objective anchor: declared
Verdict: LOCKED

## Objective anchor
- Target Reader: operations manager at a mid-size services firm who loses hours each week to manual shift coordination, has tried two spreadsheets that broke, and distrusts vendor demos (Brand Holotype Model, 2026-12-20)
- Perception Flow Model stage: 3 興味 (interest)
- Perception change: from "fixing shift coordination means another tool rollout" to "I can test a lighter coordination method on next week's schedule without a rollout"
- Target CTA: download the one-page weekly shift coordination template

## S: Specific
An operations manager at the interest stage moves from expecting a tool rollout to believing a lighter method can be tested next week, and downloads the template.
S check: PASS

## T: Testable
- Test method: simulated panel of 10 target readers reads the draft cold before release; the 30-point reader rubric scores it.
- Reader evidence of success: at least 9 of 10 simulated readers say they would download the template now; readers can restate the lighter method in one sentence.
- Pass bar: at least 27/30, no dimension below 4/5; target 30/30; at least 9 of 10 readers achieve the Target CTA.
- Gate rule: a draft that fails the test does not ship; it is regenerated from scratch.
T check: PASS

## A: Achievable
- Reader starting point: believes any fix means a rollout and distrusts vendor demos.
- Proof and assets available: the one-page template, a worked example on one week of shifts, no sales contact needed.
- Why one output can make this step: the reader only needs to believe a small test is possible, not to buy.
A check: PASS

## C: Consistent (bottom-up trace)
| Order | Layer | What it says | Source and date | Consistent? |
|---|---|---|---|---|
| 1 | Strategy | Grow through self-serve trials, not demos | strategy lock, 2026-12-15 | yes |
| 2 | Canonical Quadrant | Benefit: coordination without rollout; target: operations managers tired of broken spreadsheets | quadrant lock, 2026-12-16 | yes |
| 3 | Brand Holotype Model | Reader distrusts vendor demos | Brand Holotype Model, 2026-12-20 | yes |
| 4 | Perception Flow Model | Interest stage: show a believable small first step | Perception Flow, 2026-12-21 | yes |
| 5 | Brief | Objective and template download CTA as above | locked brief, 2026-12-22 | yes |
C check: PASS

## Locked scoring rubric (derived from the objective, locked before drafting)
Scoring skill and version: reader rubric, 6 dimensions | Scale: 6 x 5 = 30

### D1: Perception change
- Objective link: the article must move the reader from "rollout" to "small test".
- Observable reader evidence: the simulated reader restates, in their own words, that they could try a lighter method next week without a rollout.
- 1: reader still says fixing this means a rollout or a new tool.
- 2: reader notices an alternative but still expects a big change.
- 3: reader sees a lighter method but doubts it applies to their team.
- 4: reader says a lighter method could work for their team, with one remaining doubt.
- 5: reader says they could test it on next week's schedule without a rollout.
- Evidence requirement: quote the simulated reader's restatement and cite the section that caused it.

(D2 to D6 follow the same fields.)

Rubric rules:
- Every score cites its evidence. No evidence means 0 for that dimension.
- The rubric is locked before drafting and is not rewritten after seeing a draft.

## Lock
Locked before drafting: yes
Lock date and time: 2026-12-22 10:00 JST
```

Why it passes: the reader, stage, change, and action are named; the test and its bar are written before drafting; the step is small enough for one article; and every upstream layer is cited and agrees.

## Example 2: a bad objective (verdict FAIL)

```markdown
# STAC Objective Record
Output: "Shift scheduling tips" | Type: article | Channel slot: company blog
Objective anchor: declared
Verdict: FAIL

## Objective anchor
- Target Reader: operations managers
- Perception Flow Model stage: not stated
- Perception change: explain our scheduling features
- Target CTA: download the template, book a demo, and subscribe

## S: Specific
Introduce the product.
S check: FAIL (topic, not a reader change; no stage; three CTAs)

## T: Testable
- Test method: review after publishing and see how it performs.
T check: FAIL (no test before release, no reader evidence, no pass bar)

## A: Achievable
Make every operations manager switch to our software after reading.
A check: FAIL (one article cannot move a distrustful reader to switching)

## C: Consistent (bottom-up trace)
| Order | Layer | What it says | Source and date | Consistent? |
|---|---|---|---|---|
| 1 | Strategy | Grow through self-serve trials, not demos | strategy lock, 2026-12-15 | no (demo CTA) |
C check: FAIL (trace incomplete; demo CTA contradicts the strategy)

## Lock
Locked before drafting: no
```

What to do: rewrite the objective as a reader change with one CTA, write the reader test and bar before drafting, narrow the step to what one article can do, complete the upward trace, remove the CTA that contradicts the strategy, derive and lock the rubric, and only then draft.

## Example 3: an inferred objective (verdict LOCKED (inferred))

Input: a short social post at the end of a series that walks readers through a starter prompt. The post has no stated objective. Its placement, after the walkthrough, and the series plan make the intent clear from common sense.

```markdown
# STAC Objective Record
Output: closing post of the starter-prompt series | Type: post | Channel slot: social feed
Record version: v1 | Supersedes: none
Objective anchor: inferred (the post closes a walkthrough series whose stated aim is for readers to try the starter prompt; no other stage or action fits its placement)
Verdict: LOCKED (inferred)

## Objective anchor
- Target Reader: operations manager at a mid-size services firm (Brand Holotype Model, 2026-12-20)
- Perception Flow Model stage: 5 試用 (trial)
- Perception change: from "this looks useful" to "I can try this on my own schedule today"
- Target CTA: copy and try the starter prompt
```

The rest of the record is filled as in Example 1, with the rubric derived from the inferred objective. The ledger row records the anchor as `inferred` with the same reason.

Contrast: if the same post could plausibly be a launch announcement asking readers to book a demo, and nothing upstream settles which, the objective is genuinely ambiguous. Return `HOLD: Objective Ambiguous`, name both readings, and lock nothing.
