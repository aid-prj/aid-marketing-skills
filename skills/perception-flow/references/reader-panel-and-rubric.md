# Fixed reader panel and judging rubric for the read-aloud test

Read this together with [writing-stimuli.md](writing-stimuli.md) before any stimulus is drafted, and again before the maker pretest and the non-maker review are scored.

## First, it has to click

Read [The first requirement: it clicks](click.md) before this file. The panel, the floors and the checker below come after it, and a passing score never stands in for it.

- A box that says the next perception, or the answer to it, fails before any score.
- An answer that reaches the next perception by repeating what the box says is `restated`, even when the reader connects it to their own work. Count it as reached only when their words come from what they saw, tried or compared.
- Where the box names something the reader meets, show that thing to the reader. A score given on the description alone does not count.

## Objective

A stimulus passes only when the readers who will actually meet it reach the next perception. A pretest written by the maker can pass while an independent review fails, when the maker's simulated readers are more cooperative, or are judged more loosely, than the reviewer's. In one recorded case the maker pretest scored 9 to 10 of 10 on every stimulus, and the blind non-maker review scored 5 to 6 of 10 on the same boxes. The gap came from the readers and the judging, not from the text. The fix is to lock who reads and how answers are judged before drafting, and to make both tests use that same lock.

## (a) The fixed reader panel

**Build the panel from this brand's target.** The ten people are the locked Target Reader in ten different situations. Where the target is not a person at work, `industry` holds the life situation or place of use, `role` holds the person's part in choosing, paying or using, and `ai_stance` holds how the person now deals with the need and how far they trust that. Find the skeptic types in what real target readers say against this kind of offer; the types and industries listed below come from one case. For each type set `designed_stages` to the transitions where that doubt has to be answered. The floors below assume five named skeptics and five others, so lock that split.

Before any stimulus is drafted, define ten distinct simulated target readers and lock them in a panel file stored with the working record or lock. Do not change the panel after drafting starts. A changed panel is a new panel with a new panel_id, and every stimulus is tested again.

Each persona records:

- id: a short unique id, such as R01.
- industry: the industry and rough company size.
- role: the marketing role.
- ai_stance: how the persona uses AI and how much they trust it.
- skeptic_type: the named doubt this persona raises, or none.

The panel must include at least three named skeptic types, and at least three personas must carry one. Use types that match the target readers' real doubts. Common types:

- blames the AI tool: explains the trouble by the tool, not by the reader's own way of asking.
- suspects cherry-picked numbers: treats a convenient count or comparison as made up unless the conditions are shown.
- one run proves nothing: discounts a single case, a single reuse or a single colleague's report.
- reads a scene as a procedure: describes the box as instructions to follow instead of reacting to it.
- doubts second-hand words: does not accept what someone else is reported to have said as an observed result.

The ten personas cover different industries, such as manufacturing, housing, finance, retail, business software, logistics and services.

Panel file format:

    {
      "panel_id": "short unique id, changed whenever the panel changes",
      "locked_at": "date and time the panel was locked, before drafting",
      "personas": [
        {"id": "R01", "industry": "industry and size", "role": "role", "ai_stance": "stance", "skeptic_type": "none or a named type"}
      ]
    }

## (b) The judging rubric

Judge each free-text answer against the to-perception of that one transition. Give every answer one judgment:

- reached: the reader states the to-perception, or its meaning, in their own words, and connects it to what the box shows. The wording need not match the target. pass is true.
- softened: a named skeptic does not yet fully adopt the to-perception, but explicitly registers that their named objection weakened, or that the box's mechanism merits checking the next step. A mere restatement is not softened. pass is false. softened counts as a partial shift.
- restated: the reader retells what happened in the box, or says the box is clear, without the change of perception. pass is false.
- other: the reader stays at the starting perception, blames something other than what the transition names, reads the box as an instruction or a finished report, doubts the scene, or moves to a different perception. pass is false.

An answer that repeats the target wording without showing the reader got there from the box is not evidence of reaching it. Judge it as restated unless the answer also connects the box to the reader's own situation.

Worked examples, generic, for a bicycle shop reader moving from "the brake noise is normal" to "the noise comes from how I brake, so I should change how I brake":

Every box is a present-tense statement about the reader's work that the reader can check as true or false. Objective: the reader recognises themselves by checking the statement against their own work, not by being told a story. Before scoring answers, refuse a box that tells a past anecdote or a 今回は ("this time") story, or that does not declare `statement_form: "checkable_statement"` with a `reader_check`.

This rule holds for boxes 1 and 2 only. Boxes 3 to 7 declare `witnessed_event` with `observed_event`, as SKILL.md (v0.2.31) and writing-stimuli.md say; the ban on a past anecdote and a 今回は story holds for every box.

Non-example: 「下り坂で、ブレーキを最後まで一気に握った。キーッと鳴り、家に着くまで鳴り続けた。」 (*"On the downhill slope, I pulled the brake hard all at once. It squeaked and kept squeaking until I got home."*) fails because it tells a past anecdote.

Box: 「下り坂でブレーキを一気に握ると、鳴る音が家まで続く。」 (*"When you pull the brake hard at once on a downhill slope, the squeak continues all the way home."*)

| Answer | Judgment | Why |
| --- | --- | --- |
| 「一気に握ったから鳴ったんだと思う。握り方を変えれば減りそう。」 (*"I think it squeaked because I pulled hard. Changing how I brake would reduce it."*) | reached | Connects the rider's own action to the noise and to a change. |
| 「下り坂で一気に握ると、ブレーキの音が家まで続く、という話。」 (*"It's saying that pulling hard on a downhill slope makes the brake noise continue home."*) | restated | Retells the statement and stops there. |
| 「ブレーキの部品が古いだけでしょう。」 (*"The brake parts are probably just old."*) | other | Places the cause elsewhere. |
| 「整備の手順の説明ですね。」 (*"This is an explanation of a maintenance procedure."*) | other | Reads the box as an instruction. |

Record the judgment on every response, with the evidence: the part of the answer and the part of the box that decided it.

## (c) Same panel, same rubric, for both tests

- The maker pretest and the non-maker review both use the locked panel, persona for persona, and the same rubric. Each record names the panel_id and the role, maker or non-maker.
- Each response names its persona by the panel id at the start, such as "R01 ...", so the checker can confirm the same ten readers.
- A maker pretest is invalid when more than half of its answers are judged restated, even if the pass count reaches the bar. A pretest that mostly retells the scene shows cooperative readers or loose judging, and it cannot stand in for the independent review.
- The maker pretest keeps the skeptic answers that miss the target. Do not rewrite a skeptic's answer to reach the target.
- The non-maker reviewer writes and saves the non-maker record before opening the maker pretest.
- Check one record, and check the pair:

    python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py RECORD.json SHEET-DATA.json --panel PANEL.json
    python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py --pair MAKER.json NONMAKER.json SHEET-DATA.json --panel PANEL.json

The checker exits 1 when a record has no panel_id, when its personas are not the locked panel, when a response has no judgment or its pass disagrees with its judgment, when a maker pretest mostly restates the scene, or when the maker and non-maker records name different panels. It checks the record and the panel match. Whether a judgment is right remains the scorer's responsibility, checked by the non-maker reviewer.

## Judging against the locked next perception

Judge each answer against the locked to-perception of that one transition, including any hedge or remaining doubt that the to-perception itself keeps.

- reached, even with a reservation: the reader states that next perception, or its meaning, and connects it to the box, and only adds that the result is not yet proven for every future case or every other person. The stage did not ask for that general proof. pass is true.
- other: the reader refuses the next perception, stays at the start, blames something else, reads the box as an instruction or a finished report, or moves elsewhere. A reservation that replaces the next perception is still a failure. pass is false.

The pass rule is the calibrated set of floors below, not a count of 8 of 10 reached. Do not change the floors to make a draft pass. When the same skeptic types miss across rounds, group the misses by skeptic type and by box before writing again, and fix the writing pattern, not the bar.

Before rewriting a failed stimulus, record which skeptic types missed, on which boxes, and whether the answer refused the next perception or only withheld a general proof the stage does not claim.

## Panel schema v2

Lock the panel before drafting. Schema version 2 adds a falsification condition.

- schema_version: 2
- Every persona whose skeptic_type is not none must have moves_when: the concrete evidence, inside one box or across the sequence, that would move that persona to softened or reached.
- A skeptic defined only by a refusal, with no moves_when, is unfalsifiable. The checker refuses that panel.
- Keep the same personas otherwise. Do not change the panel after drafting starts.

## Calibrated per-box floors

The former bar of at least 8 of 10 reached is replaced by the rule preregistered by the independent calibration review on 2026-12-29 10:46 JST, before that review read the failed v1.6 boxes. A panel that is half named skeptics cannot be required to produce 8 full shifts on every single box. Single-exposure concept and message tests use lower top-box norms, and they read skeptics by segment:

- CleverX, concept testing benchmarks, https://cleverx.com/blog/concept-testing-benchmarks-what-good-scores-look-like/ : top-2-box norms of 60 percent or above for purchase intent, relevance and credibility, and 70 percent or above for clarity; 45 to 65 percent in skeptical B2B markets.
- mTab, message testing, https://mtab.com/blog/message-testing : winning messages in a worked monadic test scored 52 to 63 percent motivation and 60 to 71 percent believability.
- Swayable, proving persuasion, https://www.swayable.com/insights/proving-persuasion : persuasion is read as lift by segment, not as universal single-exposure conversion.
- Communication Monographs, Vol. 88, No. 3, https://www.tandfonline.com/doi/full/10.1080/03637751.2020.1813317 : a single high-discrepancy counterattitudinal message meets resistance and reactance.

Every box must meet all three floors:

1. Non-skeptics: at least 4 of 5 reached.
2. Whole panel: at least 6 of 10 reached, and at least 7 of 10 reached or softened.
3. Named skeptics: at least 2 of 5 reached or softened.


## Primary test: the shift, and first-read comprehension

The stimulus objective is a statement that creates the desired perception shift in the reader's mind. The primary test is therefore outcome-based.

After one read of the box, ask two things of each simulated reader:

1. Does the reader's perception move from this box's before state to its after state? Judge this with the 4-state rubric and the calibrated floors.
2. Can the reader restate the statement? Record the restatement and understood true or false. understood is true only when the restatement matches what the statement says.

Every box needs at least 8 of 10 readers with understood true, in addition to the calibrated floors. A box that is not understood on first read does not pass, because a shift that needs re-reading does not happen.

Secondary mechanical backstop: the form check refuses first-person markers, inner-state markers, a sentence-final narration ending, a sentence over 60 characters, or three or more commas in one sentence. It is a screen for narration and for wording that is hard to take in on one read. It is not the primary test. A form pass does not prove the shift, and the outcome test decides.

    python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py --form SHEET-DATA.json


## Pre-panel gate before scoring

The objective is a statement that creates the desired perception shift on one read. Before judging panel answers, confirm the pre-panel gate in writing-stimuli.md: form, a fresh busy-reader one-read test of at least 8 of 10, plainness of one idea and at most one clause turn, and causation for every so/therefore claim.

Also confirm the reaction gate in writing-stimuli.md, section Reaction gate (v0.2.27): busy-reader reaction, adjacent-box distinctness, the action box result, and maker-pretest honesty. The gating reaction is the blind reaction pretest in writing-stimuli.md, section Blind reaction pretest (v0.2.28). The maker's own reaction score is advisory only.

Record the busy-reader test in busy_one_read. Record causal_support and causal_evidence when a stimulus uses a causal connector and is not marked as an example.

For every named skeptic judged reached or softened, record moves_when_cited with that persona's moves_when text, and moves_when_met true only if the box meets that condition. A shift judgment that does not apply moves_when is not valid.

## Sequence coverage

Across the seven boxes, every named skeptic must meet at least one of two alternatives, and the designed-stage requirement applies to both: (1) reach at least 1 box, where at least one of the reached boxes is a stage designed to answer that objection, or (2) reach or soften at least 3 boxes, where at least one of those reached or softened boxes is a stage designed to answer that objection.

Designed stages, unless the panel names designed_stages for that persona:

- blames the AI tool: boxes 1 and 2
- suspects cherry-picked numbers: boxes 2, 3 and 5
- one run proves nothing: boxes 6 and 7
- reads a scene as a procedure: boxes 1, 4 and 7
- doubts second-hand words: boxes 4, 5 and 7

Per-box floors stay, so a weak box cannot hide behind the sequence. An objection that belongs to a later stage is judged across the sequence.

## (d) Locked 10-reader screened reaction panel, non-reactor audit, and 6/10 floor (v0.2.29)

**Objective:** Every Perception Flow Model box makes a real target reader think "that is me", because it is built from things real target readers actually said, and it is tested on readers who genuinely have the problem, against a pass mark grounded in real copy-testing norms.

### Screened reaction panel (locked before drafting)
- Define and lock 10 distinct reaction readers before drafting starts, separate from the shift panel.
- Every reaction reader must be screened as a target reader who genuinely experiences the problem (for example, someone who redoes AI drafts at work): record `screened_has_problem: true` and `problem_evidence` (or `ai_stance`) on each reader.

  The problem is the one this brand's flow starts from. `ai_stance`, `ai_use`, redo evidence, company size and role are screened only where the target is defined by them; otherwise record the evidence of the problem and the criteria that define this target.
- Record `reaction_panel_file`, its 64-hex `reaction_panel_sha256`, and the locked `reaction_floor` in the lock before drafting.
- Embed that exact `reaction_panel` in the blind packet (`blind_reaction_pretest.reaction_panel`). The checker refuses any reaction record scored on a different panel ID set, including maker and blind runs with mismatched reader IDs (`REACTION_PANEL_ID_MISMATCH`, `READER_ID_MISMATCH`).

### Non-reactor audit across two builds
- If any reaction reader reacts to 0 of 7 boxes across two builds (`--prior-record` or `prior_build_reaction`), the checker returns a distinct result: `PANEL_REVIEW_REQUIRED` (exit code 4). Route to a panel review instead of spending another round on wording.

### Reaction floor: 6/10 (60% benchmark), locked before drafting
- Replaces the v0.2.27/v0.2.28 8/10 floor with **6/10 reacted (level 2 or 3)** per box on the locked screened panel, grounded in verified copy-testing benchmarks:
  - **CleverX**, *Concept Testing Benchmarks: What Good Scores Look Like* (https://cleverx.com/blog/concept-testing-benchmarks-what-good-scores-look-like/): top-2-box relevance of 60% to 69% is "Good. Sufficient to support strong purchase intent scores" (60% or above is Strong on purchase intent and credibility; 70%+ is "Exceptional. Rare for new-to-market concepts"), and B2B respondents are typically more skeptical.
  - **mTab**, *Message Testing* (https://mtab.com/blog/message-testing): in its worked monadic test (200 category buyers per message), the leading messages scored 52% to 63% on motivation to buy and 60% to 68% on believability (six-message average motivation 51.8%), and small gaps on small samples are noise.
- Lock `reaction_floor: 6` before drafting; any record whose floor differs from the lock fails (`REACTION_FLOOR_DRIFT`).
- Keep maker vs blind reaction agreement at **80% or more**, now paired strictly by the **same reader IDs** across all 70 `(box, reader_id)` slots.

### Mechanical panel screening backstop (`PANEL_SCREEN_FAIL`, v0.2.30)
- **Objective:** Reaction scores come only from readers who mechanically satisfy the panel's declared target criteria, so out-of-range personas never distort the reaction floor.
- **Backstop checks:** When `screening_criteria` declares numeric ranges or enumerations on the reaction panel, the checker mechanically verifies every reader's:
  - **Company size:** `company_size` (or employee count parsed from `industry`, e.g. `従業員260名` / `260 employees`) against `company_size_min` / `company_size_max` / `company_size_range` (or a range stated in `screening_criteria.source` / `icp`). Example: a reader at 520 employees fails a 20 to 300 range (`PANEL_SCREEN_FAIL`).
  - **Role:** `role` / `role_category` against `allowed_roles` and `excluded_roles`.
  - **AI use:** `ai_use` / `ai_stance` against `allowed_ai_use`.
  - **Redo evidence:** `redo_evidence` / `problem_evidence` non-empty (and matching `redo_keywords` when declared).

## Intended-shift scoring and blind packet instructions (v0.2.31)

**Objective:** The panel decides whether the reader moved to the box's next state, not whether the reader recognised the current situation ("that is me").

Blind packet instructions:

- For each reader and each box, record `reaction_type` as one of `intended_shift`, `recognition_only` or `none`.
- `intended_shift`: the reader moved toward the box's next state.
- `recognition_only`: the reader recognised the current situation and did not move.
- `none`: the reader neither recognised nor moved.
- Only `intended_shift` counts toward the locked 6/10 floor. Log `recognition_only` separately. For boxes 2 to 7, recognition alone cannot pass (`RECOGNITION_ONLY_NOT_SHIFT`).
- A missing or unknown `reaction_type` fails `REACTION_TYPE_MISSING`.
- Maker versus blind agreement is computed on `intended_shift` for the same reader IDs, and must be at least 80 percent.
- `--blind-only` applies the same intended-shift scoring, the event-form checks when the blind file carries box text, and the required-evidence checks.
- Include the from-to transitions, each with required_evidence entries that carry stable ids and descriptions.
