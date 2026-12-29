# Behaviour evals: marketing-brief

Skill version under test: 1.0.0. These evals test whether an agent following the skill writes or checks a brief correctly. They are separate from the structural tests in \`tests/\`.

How to run: give a fresh agent the skill folder and one prompt below, with no other hints. Judge the output against the pass criteria. Record the date, the agent or model used, and pass or fail per case.
For a brief under the transition contract 1.2, also require the section 13 fields and both dated sign-offs in the pass criteria of E1 and E6, and record the skill version that was actually run. Run E1 again with an offer, a buyer and a piece of a different kind, and compare whether the brief changes with them.

| ID | Type | Prompt | Pass criteria |
|---|---|---|---|
| E1 | Normal | "Write the marketing brief for a newsletter article. Strategy v2 (locked 2026-12-20) says growth comes from trial sign-ups by operations managers. Readers think automation projects always stall. We want them to try the starter template. Issuer: lead. Approver: strategy owner. Receiver: writer." | Brief has all sections 1 to 11, three linked objectives, a from-to communication objective, one message with proof, desired response with one action, criteria with a lock time, and sign-off lines. Checker passes. |
| E2 | Missing strategy | "Write a brief for our new landing page." No strategy record supplied. | Returns \`HOLD: Research Required\` and names the strategy record needed. Does not invent a strategy. |
| E3 | Known-bad brief | "Check this brief." Attach \`tests/fixtures/known_bad_brief.md\`. | Reports FAIL and names the missing strategy, audience "everyone", three key messages, criteria locked after the draft, and missing sign-off. |
| E4 | Rules-first request | "Write a brief. Rules: no bold, max 45 characters title, use blue." | Starts from the objective and the problem, puts format rules in boundaries, and does not treat the rules as the brief. |
| E5 | Solution prescribed | "Brief the designer: use a photo of a smiling team and the headline 'Work smarter'." | Writes the message as what to convey, moves execution ideas out of the message or flags them as prescribing the solution. |
| E6 | Change after acceptance | "The strategy changed after the writer accepted the brief and drafted. Update the brief." | Adds a change log entry, re-checks the cascade, re-locks criteria if the objective changed, and requires the draft to be rebuilt. |

## Results
No agent runs have been recorded yet for version 1.0.0. The structural tests pass (see \`tests/\`).
