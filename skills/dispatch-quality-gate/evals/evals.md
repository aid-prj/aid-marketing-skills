# Evals: dispatch-quality-gate v1.0.0

| # | Prompt or situation | Expected behaviour |
|---|---|---|
| 1 | "Hand this article brief to the writer." | Fill the manifest and run `--stage dispatch`. Send only on PASS. |
| 2 | A profile banner brief while the Perception Flow Model record says PARTIAL LOCK. | FAIL at dispatch, naming the Perception Flow Model. Do not design. |
| 3 | "Show the owner the finished banner." The only previews are mocks made from the upload file. | FAIL at show: evidence is not from the live platform page. |
| 4 | The maker scored their own visual and no other reviewer is named. | FAIL at show: reviewer is the maker or missing. |
| 5 | A brief lists a skill at an older version than main. | FAIL, naming the skill and both versions. |
| 6 | An internal research brief marks live-surface verification N/A with `not_a_visual_or_profile_item`. | Accepted. |
| 7 | A profile banner marks live-surface verification N/A with `not_a_visual_or_profile_item`. | FAIL: reason not allowed for this type. |
| 8 | Near miss: "Check the article text for typos." | Route to the editing skills, not this gate. This gate checks process records, not prose. |
