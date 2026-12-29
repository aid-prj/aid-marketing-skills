# Writing perceptual stimuli for the Perception Flow Model

## Objective

Each of the seven stimulus boxes holds the thing the target reader actually meets, so that reading that box alone starts the move from the current perception to the next one, as the opening of a real advertisement or article would. That move is what prepares the reader for the Target CTA of the stage.

A box that only describes a kind of stimulus, such as "open with a scene where the reader pauses before a meeting", tells the writer what to plan but gives the reader nothing to react to. The team then cannot tell whether the stimulus works until the article or advertisement is already made.

## Write the stimulus itself

Start from the locked perception change of that one transition. Ask what single moment, sentence, figure or object would make this reader say the next perception without being told it.

- Put the actual scene, line, sourced figure or artifact into the 知覚刺激 box, in the everyday words the target reader uses.
- Carry one transition per box. Do not copy the next perception into the box as an instruction; the concrete material should lead the reader there.
- Use figures only with their real meaning and population. Mark clearly in the working record whether a scene is recorded, sourced or illustrative. Never present an invented customer result as evidence.
- Keep placement and production notes, such as where the box will appear, in the carrier field or the working record.
- The sheet box and the working record use the same words whenever they fit. If the locked sheet cannot hold the whole passage, shorten both to one passage that fits and test that passage. The read-aloud test reads exactly what appears on the sheet.

## Example

Transition for a bicycle shop reader: from "a bit of noise from my bicycle is normal" to "the brake noise means I should get the brakes checked before my next ride".

| | 知覚刺激 |
| --- | --- |
| Bad | Show a common scene of bicycle trouble and explain why maintenance matters. |
| Good | 「雨の朝、交差点でブレーキを握ったら、いつもよりキーッと鳴って、止まるまでが長かった。」 |

The bad example names a category. The good example is the moment itself.

## Read-aloud test

Run this for every stimulus after Procedure step 4 and before locking the sheet. Rerun it for any stimulus whose words or transition change.

1. Define ten distinct simulated target readers. For each stimulus, give each reader only that persona and the starting perception.
2. Show the reader the single stimulus box text exactly as it will appear on the sheet, and ask them to read it aloud and answer: 「読んで、あなたはどう思いましたか。自分の言葉で一文で話してください。」 Do not show the intended next perception, the other boxes, the strategy or the expected answer.
3. Record the reader's answer word for word. Count a pass only when the answer expresses the intended next perception in the reader's own meaning. Count a failure when the reader stays where they were, describes the box as an instruction, moves to a different perception, or merely says the text is clear. Record which part of the stimulus caused the answer.
4. Pass bar: at least 8 of 10 readers pass, separately for each of the seven stimuli.
5. If a stimulus fails, discard it and write a new one from the transition. Do not keep adding phrases to a failing stimulus. Keep the failed round in the working record and test the new one with all ten readers.
6. Save the record with the working record, never on the sheet. Simulated answers are planning evidence; actual reader behaviour is measured after release.

Check the saved record with standard Python:

    python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py read-aloud.json sheet-data.json

The checker exits 1 when any stimulus is missing, a stimulus differs between the test record and the sheet, answers are missing, personas repeat, or fewer than 8 of 10 pass. It checks the record; judging what a reader meant remains the scorer's job, and a reviewer who did not write the stimuli should check that judgment.

Record format:

    {
      "method": "who or what simulated the readers, and the date",
      "stimuli": [
        {
          "id": 1,
          "from": "starting perception",
          "to": "next perception",
          "stimulus": "exact box text",
          "responses": [
            {"persona": "reader 1", "answer": "reader's own words", "pass": true, "evidence": "part of the stimulus that caused it"}
          ]
        }
      ]
    }

The example shows one stimulus and one response for brevity. A real record contains seven stimuli with ten responses each.
