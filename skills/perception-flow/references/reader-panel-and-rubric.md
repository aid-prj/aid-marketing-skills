# Fixed reader panel and judging rubric for the read-aloud test

Read this together with [writing-stimuli.md](writing-stimuli.md) before any stimulus is drafted, and again before the maker pretest and the non-maker review are scored.

## Objective

A stimulus passes only when the readers who will actually meet it reach the next perception. A pretest written by the maker can pass while an independent review fails, when the maker's simulated readers are more cooperative, or are judged more loosely, than the reviewer's. In one recorded case the maker pretest scored 9 to 10 of 10 on every stimulus, and the blind non-maker review scored 5 to 6 of 10 on the same boxes. The gap came from the readers and the judging, not from the text. The fix is to lock who reads and how answers are judged before drafting, and to make both tests use that same lock.

## (a) The fixed reader panel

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
- restated: the reader retells what happened in the box, or says the box is clear, without the change of perception. pass is false.
- other: the reader stays at the starting perception, blames something other than what the transition names, reads the box as an instruction or a finished report, doubts the scene, or moves to a different perception. pass is false.

An answer that repeats the target wording without showing the reader got there from the box is not evidence of reaching it. Judge it as restated unless the answer also connects the box to the reader's own situation.

Worked examples, generic, for a bicycle shop reader moving from "the brake noise is normal" to "the noise comes from how I brake, so I should change how I brake":

Box: 「下り坂で、ブレーキを最後まで一気に握った。キーッと鳴り、家に着くまで鳴り続けた。」

| Answer | Judgment | Why |
| --- | --- | --- |
| 「一気に握ったから鳴ったんだと思う。握り方を変えれば減りそう。」 | reached | Connects the rider's own action to the noise and to a change. |
| 「下り坂でブレーキが鳴って、家まで鳴り続けた、という話。」 | restated | Retells the scene and stops there. |
| 「ブレーキの部品が古いだけでしょう。」 | other | Places the cause elsewhere. |
| 「整備の手順の説明ですね。」 | other | Reads the box as an instruction. |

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

This does not change the pass bar. At least 8 of 10 readers must pass, separately for each stimulus. Do not lower the bar to make a draft pass. When the same skeptic types miss across rounds, group the misses by skeptic type and by box before writing again, and fix the writing pattern, not the bar.

Before rewriting a failed stimulus, record which skeptic types missed, on which boxes, and whether the answer refused the next perception or only withheld a general proof the stage does not claim.
