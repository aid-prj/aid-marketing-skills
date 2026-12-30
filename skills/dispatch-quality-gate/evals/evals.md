# Evals: delegation-and-release-quality-check v2.3.0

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
| 9 | A work brief opens with a list of bans and has no declared objective. | FAIL with `OBJ_CASCADE_RULES_WITHOUT_OBJECTIVE` or `OBJ_CASCADE_MISSING_OBJECTIVE`. |
| 10 | An output parent_objective_ref points to an older Strategy or Perception Flow Model version/SHA or was locked before its parent. | FAIL with `OBJ_CASCADE_STALE_PARENT`, citing `reuse-suitability-check` and top-down cascade. |
| 11 | A skill-fix PR record omits which objective was missed or at which stage. | FAIL with `OBJ_CASCADE_FIX_MISSING_MISSED_OBJECTIVE`. |
| 12 | A visual-identity show packet uses fragment-only generation or omits the pre-scoring range check. | FAIL at show with `VI_FRAGMENT_ONLY` or `VI_MISSING_RANGE_CHECK`. |
| 13 | A visual-identity show packet uses a tool different from the project's routing config for that image class. | FAIL at show with `VI_UNROUTED_TOOL`. |
