
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: research-skills-before-iterating-output | Skill: Research Skills Before Iterating Output (Craft Research Refresh) | Skill version: v1.2.3 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: every chain stage or one-off deliverable route that produces or scores a creative or visual output, in any domain.
Core objective: quality should compound from one chain run to the next. When an output falls short, the cause is usually the skill that produced it, not the wording of the latest draft. This step improves the skill, so every later output of that skill gets better, not only the one in front of us.
Scope statement: this skill produces only the Refresh Decision Record and, when a refresh runs, the dated Research Receipt at F3. It decides whether the skills behind a creative output need new craft research, runs that research when they do, and records the result so the next run can see it. Every project or domain specific enters only through explicit generic input slots: Creative Output and its Objective Anchor, Producing Skills and their versions, QA and reader-test results, Output Score Ledger rows, Feedback Items, Research Receipts, Freshness Window, and Project Overlay Rules.

### Boundaries with neighboring skills
| Skill | What it does | Boundary with this skill |
|---|---|---|
| `output-score-ledger` | Records every scored output with its objective anchor, dimension scores, and shortfalls | Supplies the evidence for repeated shortfalls. This skill reads the ledger and writes back which refresh, if any, was triggered. |
| `root-cause-before-action` | Traces one flagged flaw to its cause | Runs first on a single failure. This skill takes over when the cause is a missing or weak stage in the skill, or when the same shortfall keeps coming back. |
| `delete-and-rebuild-rule` | Discards a failed output and regenerates it from scratch after the upstream fix | This skill supplies the upstream skill fix. The failed output is then discarded and regenerated under that rule, never patched. |
| `feedback-to-system-loop` | Turns feedback into a lasting process improvement | Feedback that names a quality of the output, such as "reads like a summary", is a refresh trigger here. |
| `reuse-freshness-gate` | Checks a past item against current upstream inputs before reuse | A research receipt is itself a past item. Before a receipt is trusted as current, it passes that gate against the latest upstream strategy. |
| `pre-flight-skill-discovery` | Inventories existing skills before building | Used inside the refresh to inventory the skills behind the output. |

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Both check points were run, or the record says why one did not apply.
- Every trigger decision cites evidence, not an impression.
- Every lesson in a receipt cites a real source.
- The failed output was regenerated from scratch, not patched.
- The receipt and the ledger row agree on which refresh was triggered.

## F5 Exclusions
- Does not choose creative winners. The owner makes creative picks.
- Does not replace fact checking, disclosure review, or owner approval.
- Does not change release floors. The release floor stays the minimum to ship; 30/30 stays the target.

## F6 No additions rule
Do not add triggers, sources, or steps that are not listed here unless the project overlay supplies them as input.
The three source families in Step 3 are the minimum. When the failure is about something none of them can show, add the kind of source that can, and record why in the receipt.

## F7 Deviation classes
- Minor: wording of a record field. Record it.
- Major: skipping a check point, researching without a trigger, or patching a failed output. Not allowed.

## F8 Reader layers
The records are working records for the people and agents running the chain. Reports to the owner are written in plain language: the triggers, the lessons, what changed in the skill, and the before and after scores.

## F9 Internal self-check gate
Confirm the receipt path, the trigger evidence, and the ledger update before handing back to the chain.

## F10 Test hooks
- T-A: An article scores 25/30. T1 fires; the refresh runs; the receipt records before and after scores.
- T-B: Three tagline outputs from the same skill each score 28/30 but lose a point on the same dimension. T3 fires even though each cleared the release floor.
- T-C: A skill has a current receipt, no shortfalls, and no new feedback. The record says `No refresh due`.
- T-D: A free reader's comment says the starter prompt was confusing to try. T4 fires for the skill that writes starter prompts.
- T-E: A skill has no research receipt, and none of T1 to T4 holds. If the deliverable cites no research record either, return `HOLD: Research Required` and do not show the output. If the deliverable cites a current existing receipt, record that receipt and continue.

## F11 No leakage
No internal framework IDs, private file paths, client names, personal names, or brand taglines.

## F12 Custody
- Maintainer: the maintainer of the shared skill library
- Target Repo: `aid-prj/aid-marketing-skills`

## Requires STAC objective (v1.0.1)
- Before a refresh regenerates an output, confirm the output has a STAC Objective Record from `stac-objective-setting` v1.0.0, with the objective in STAC form and the rubric locked before drafting. If it has none, write it first, so the regenerated output is judged against a locked objective. A refresh never loosens a locked rubric to let an output pass.
