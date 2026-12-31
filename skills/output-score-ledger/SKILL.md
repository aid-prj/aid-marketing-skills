---
name: output-score-ledger
version: "1.0.3"
description: "Keeps one score ledger per project for every scored creative or analytical output. Use when recording a score, or when checking repeated shortfalls. Records the objective anchor, dimension scores, reader-test result, release-floor result, and any research refresh. Repeated shortfalls trigger research-skills-before-iterating-output. The release floor stays the minimum to ship; 30/30 is the target."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Output Score Ledger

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The scored output, its chain and stage, skill versions, the objective anchor, dimension scores, and the reader-test result.

**Outputs**
- One ledger row per scored output, including dimensions short of full marks and the release-floor result.

**Failure behaviour**
- If the objective anchor is missing, do not record a score as if it were anchored.
- A score without evidence is not entered.
- If the ledger cannot be read, stop and say so.

## F1 Header block
Skill slug: output-score-ledger | Skill: Output Score Ledger | Skill version: v1.0.3 (2026-12-29) | Layer: Layer 1 brand-agnostic domain skill | Scope: every output that receives a quality score or reader test, in any project.
Core objective: make quality visible over time and turn every shortfall into a signal for improving the skill behind it. A score that is seen once and forgotten cannot show whether quality is compounding. A ledger that records the objective of each output, each dimension, and each shortfall shows which skill keeps falling short, and where.
Scope statement: this skill defines the ledger file, its columns, the rules for writing a row after scoring, and the rules for reading the ledger to spot repeated shortfalls. It does not score outputs itself; the chain's QA and reader-test skills score, and this skill records. Every project specific enters only through generic input slots: Project Name, Ledger Path, Release Floor, Target Score, and Project Overlay Rules.

## Required Evidence Inputs
1. **Scored Output (required):** the output, its type, chain, and stage, and the versions of the skills that produced and scored it.
2. **Objective Anchor (required):** the output's objective, the Perception Flow Model stage it serves, the target perception change, and the Target CTA, from the locked deliverable objective brief or the calling stage. See Step 1 for missing anchors.
3. **Scores (required):** the score per dimension and the total, with the scale used by the scoring skill, and the scoring skill's name and version.
4. **Reader-Test Result (required when a reader test ran):** for example the share of simulated readers who achieved the Target CTA, or the trial-intent verdicts.
5. **Refresh Decision (optional):** the Refresh Decision Record from `research-skills-before-iterating-output`, if the check has run.

If input 1 or 3 is missing, do not write a row; return `HOLD: Research Required`.

## F2 Source pin and evidence discipline
- Basis: the standing rule that every output is tracked in a running ledger, that the release floor stays the minimum to ship, and that 30/30 is the target, with every dimension judged against the output's objective in the Perception Flow Model.
- Evidence discipline: record only scores that a scoring skill actually issued. Never fill a missing score by estimation. Mark simulated reader tests as simulated.

## F3 MANDATORY OUTPUT RULES

### Step 1: Anchor the score to the output's objective
- Objective: a score means something only against what the output was meant to do. The same craft can be right for one Perception Flow Model stage and wrong for another.
- Write down, before recording scores:
  1. **Objective:** what this output is for, in one sentence.
  2. **Perception Flow Model stage:** the stage the output serves, named as the project's Perception Flow names it. The book's standard form (legacy) uses eight states: 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信. A project that uses a variant form names its own stages.

     The eight names in the line above are the earlier edition's. The current standard form is in `perception-flow` (references/rules.md, "Canonical v5.0 eight-state split"); use it where the project has not named its own stages.
  3. **Target perception change:** what the reader should think or feel after the output, compared with before, in words the reader would use.
  4. **Target CTA:** the one action the output should move the reader toward.
- **Declared or inferred.** If the anchor was set upstream, mark it `declared`. If it was not declared but is obvious from common sense, given the output type, placement, and surrounding chain, the scorer infers it, applies it, and marks it `inferred` with a one-line reason.
- **Requires STAC objective (v1.0.2):** the objective anchor should come from a STAC Objective Record (`stac-objective-setting` v1.0.0), which writes the objective in STAC form (Specific, Testable, Achievable, Consistent) and locks the rubric derived from it before drafting. When a record exists, record its version beside the anchor in the Objective column, for example `STAC record v1`. A ledger row never changes a locked rubric.
- **Invalid.** Only when the objective or Perception Flow Model stage is genuinely ambiguous and cannot be reasonably inferred, mark the score `invalid: objective anchor ambiguous`, name what is ambiguous, and send the output back to the stage that defines its objective. An invalid score does not count toward release and does not count as a shortfall.

### Step 1b: Check that the objective and scoring criteria were locked before drafting (v1.0.1)
- Objective: defining the objective is the most important step, and the score must be derived from that objective so it cannot be argued after seeing the draft.
- Record whether the objective and its pass criteria were written and locked before drafting. If they were written or changed after the draft was seen, mark the row `criteria not locked before drafting`, and do not count the score toward release until the objective is locked and the output is scored again.
- Each scoring dimension is written as observable reader evidence tied to the objective: what the Target Reader would understand, believe, or do (for example, "can retell the point to their boss in one sentence" or "copies the starter prompt"), not a vague adjective such as "clear" or "engaging". Each dimension has anchored levels, at least for 3, 4, and 5, for this objective.
- Each dimension score quotes the evidence from the draft or from the reader-simulation responses that justifies it. A dimension score with no quoted evidence is recorded as 0 for that dimension, and the total is recalculated.

### Step 2: Judge each dimension against the anchor
- Each dimension is scored by how well it moves this reader toward this output's perception change and Target CTA, not by generic craft.
- Record the scoring skill's own dimensions and scale. For 30-point rubrics, record all six dimensions out of 5 and the total out of 30. For rubrics on another scale, such as a 7-dimension 35-point slide review, record the native dimensions and total and the native scale; do not convert scales.

### Step 3: Record shortfalls against the target
- **Release floor:** the scoring skill's existing minimum to ship stays unchanged (for 30-point rubrics: at least 27/30 and no dimension below 4/5, plus any further conditions that skill sets).
- **Target:** 30/30, meaning every dimension at 5/5.
- Any output below the target lists each dimension below 5/5 in the `Dimensions short of 5/5` column, with a few words on why, tied to the anchor.
- Record whether the output met the release floor, separately from the target.

### Step 4: Write the row
- One living file per project. Default path: `ledgers/output-score-ledger.md` in the project workspace, unless the project sets another path.
- Append one dated row per scored output, and one new row per re-score after a rebuild, so rounds of the same output can be compared. Never overwrite or delete earlier rows.
- After the post-QA refresh check, fill the `Refresh triggered` column.
- **Weekly rotation queue.** When a skill has no research receipt or its receipt is stale, write `refresh queued: no/stale receipt (<skill slug>)` in that column. This applies whether the check found it before drafting or after scoring. If another refresh also ran for a different skill in the same row, record both, separated by a semicolon. A queued entry is not a score and does not count as a shortfall. The weekly rotation reads these entries and skips a skill once a newer research receipt exists beside it.

### Ledger format
```markdown
# Output Score Ledger: <project name>
Release floor: <from the scoring skills> | Target: 30/30 (every dimension 5/5)

| Date (JST) | Output | Type | Chain | Stage | Producing skill versions | Scoring skill and version | Objective | Perception Flow Model stage | Target perception change | Target CTA | Anchor: declared / inferred (reason) | Dimension scores | Total / scale | Reader-test result | Dimensions short of 5/5 | Release floor met | Refresh triggered |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
```

### Step 5: Read the ledger for repeated shortfalls
- Objective: catch a skill that keeps losing points in the same place, even when its outputs still ship.
- Group rows by producing skill and dimension. A repeated shortfall exists when the same dimension is below 5/5 on two or more scored outputs from the same skill since that skill's last research receipt, or on two rounds of the same output.
- When a repeated shortfall exists, name the skill and dimension and hand them to `research-skills-before-iterating-output` as Trigger T3.
- Report trends in plain language: which skills are moving toward 30/30, which dimensions keep falling short, and which refreshes were triggered.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every row has an objective anchor marked declared or inferred, or is marked invalid with the ambiguity named.
- Dimension scores add up to the recorded total.
- Every total below the target lists its short dimensions.
- Earlier rows were not changed.

## F5 Exclusions
- Does not score outputs or change any scoring skill's release floor.
- Does not decide creative winners.

## F6 No additions rule
Do not add columns beyond those listed unless the project overlay supplies them as input.

## F7 Deviation classes
- Minor: column wording. Record it.
- Major: scoring without an anchor when one could be declared or inferred, or editing earlier rows. Not allowed.

## F8 Reader layers
The ledger is a working record. Summaries for the owner are in plain language.

## F9 Internal self-check gate
Confirm the anchor, the arithmetic, and the shortfall list before appending the row.

## F10 Test hooks
- T-A: A post scores 28/30 with one dimension at 4. The row lists that dimension as short of 5/5 and records the release floor as met.
- T-B: A slide review scores 33/35. The row records the native 35-point scale and lists dimensions below 5/5.
- T-C: An article arrives with no declared objective, but it is clearly a first-touch explainer meant to make readers try a prompt. The anchor is inferred and marked `inferred` with a one-line reason.
- T-D: An output could plausibly serve two different stages with different Target CTAs, and nothing upstream settles it. The score is marked invalid.

## F11 No leakage
No internal framework IDs, private file paths, client names, personal names, or brand taglines.

## F12 Custody
- Maintainer: the maintainer of the shared skill library
- Target Repo: `aid-prj/aid-marketing-skills`

## Procedure
1. Collect the scored output, its anchor, and its scores.
2. Anchor the score (Step 1) and judge dimensions against the anchor (Step 2).
3. Record shortfalls (Step 3) and append the row (Step 4).
4. Read the ledger for repeated shortfalls (Step 5) and hand any to `research-skills-before-iterating-output`.

## Handoff Contract
### Upstream Inputs
- QA and reader-test skills: scores, verdicts, and the objective anchor.
### Downstream Handoffs
- `research-skills-before-iterating-output`: repeated shortfalls and ledger rows.
- The project owner: plain-language trend summaries.

## Changelog
- v1.0.1 (2026-12-29): Added Step 1b: record whether the objective and pass criteria were locked before drafting, require scoring dimensions written as observable reader evidence with anchored levels, and record a dimension score with no quoted evidence as 0.
- v1.0.2 (2026-12-29): The objective anchor should come from a STAC Objective Record (`stac-objective-setting` v1.0.0); record the STAC record version beside the anchor when one exists.
- v1.0.0 (2026-12-29): Initial release of the per-project output score ledger with objective anchoring to the Perception Flow Model, declared or inferred marking, the invalid rule for genuinely ambiguous anchors, shortfall tracking against the 30/30 target, and repeated-shortfall handoff to the research refresh.

## Skills Executed
- `objective-first-rule-refactoring`: PASS: each step states the objective it serves.
- `publishing-qa`: PASS: hygiene and release gate check of this file before the integration pull request.
