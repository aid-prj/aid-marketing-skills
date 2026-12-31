# Story checks: test record, 2026-12-31

## What was and was not tested

| Kind | What ran | Result |
|---|---|---|
| Executed, automated | Repository unit tests, the two workflow test folders, validator with brand and eval checks, size, dead-link and count checks, new structure tests (both repositories) | All pass. Counts are in the pull request |
| Simulated | The author of these skills read each case in `evals/<skill>/cases.yaml` against the written triggers, then produced the output below by hand | Not independent. Shows the text is consistent and the output is usable, not that a model will activate it |
| Not run | Fresh model sessions with no knowledge of the skills, in the app or through `scripts/run_evals.py` | Activation in real use is unverified |

To run the real test: `python3 scripts/run_evals.py . --skill <name> --model-cmd "<command that answers a prompt>"`. That tool loads the named skill into the prompt, so it tests behaviour, not activation. Activation needs fresh chats that start from the public entry point only.

## Activation cases

Each of the 11 skills has four cases: natural Japanese, natural English, a close request that must not activate, and execution inside a workflow. Direct invocation has no separate case. The cases were written by the same author as the triggers, so agreement between them proves nothing. No activation result is counted until a fresh session runs them.

## Simulated outputs

Direct use and in-workflow return, one per skill. The businesses differ in product, buyer and regulation: a B2B consultancy, a consumer app, a systems vendor, a food maker.

| Skill | Case | Output produced | Then |
|---|---|---|---|
| sway-audit | Consultancy LP, goal is a free consultation | The text asks the reader to think well of a 20-year-old firm, not to book. No reader problem and nothing they get from the consultation appear. Change: open with the problem, say what the consultation returns | Resumes pre-release review at rebuild |
| narrative-transportation | Customer case that says the product is wonderful | It states the conclusion for the reader. Replace with what the customer did before, the moment it failed, and what changed, from interview notes only; ask for none that do not exist | Back to the case-study draft step |
| story-war-and-virality | Rival says big firms are just expensive; our quality note is ignored | Theirs is one line with irritation and a reason to pass it on. Ours is a description with no one acting and nothing to do. Reach data not given, so direction is a reading | Report section filled; nothing posted |
| story-grammar-checker | Video where everyone smiles from the first frame | No predicament, so nothing to watch for. Show the real task that used to go wrong; do not invent a crisis | Back to storyboard review |
| villain-audit | Outage apology blaming the contractor | The contractor carries all the fault and our oversight is absent. Keep what the contractor did, add what we were responsible for and will change | Back to incident drafting; holds and approvals unchanged |
| myth-mirror | Anniversary story: founder never wavered | A case for the defence. Missing: stops, reversals, other people. Ask records and former staff before using the claim as a value | Back to the purpose step |
| heider-simmel-self-test | Cancellations up; sales blames price, development blames sales | Observed: cancellations rose. Price and explanation are both filled in. Split by sign-up date and plan, read cancellation reasons; report the cause as not yet known | Report states the fact and the next check |
| storyverse-and-polarization | Workshop with one age group reading one trade paper | Each writes a view alone first; bring two recent customers' accounts and one person assigned the contrary case | Back to workshop design |
| infocalypse-evidence-check | Screenshot of a rival's employee attacking us | Contested. Need the original post address, who captured it and when. Do not send the protest on the image alone; preserve the file | Unconfirmed column of the fact base |
| sniff-your-own-story | Supplier late again, wants a harsh reply now | The lateness is real and costly. Intent to slight is assumed. Sendable reply: state the missed date and effect, ask for cause and a firm date by a named day | Reply goes to the person to send |
| bespoke-persuasion-threat-model | Staff each receiving tailored criticism videos | Observed versus suspected still unseparated: collect examples, dates, accounts. Compare whether messages differ by recipient. Tell staff, preserve, report to the platform. No staff profiling | Back to monitoring |

## Overlap, priority, missing evidence, continuation, duplicates

Read against [story checks](story-checks.md):

| Situation | Resolution in the text |
|---|---|
| Angry crisis reply blaming a vendor, with an unverified screenshot | Incident first; evidence check; then anger pause and blame check on the statement. No check delays the first required statement |
| Flat story that also resolves by luck | Grammar check owns structure; transportation runs only for a separate telling problem; findings reported once |
| Fact missing | Marked unknown, what would change the finding is stated, the rest is finished |
| "Continue" after approval | Recorded finding reused; rerun only if text, audience or evidence changed |
| Check-only request | Findings only |

## Defects found and fixed

1. The shared skill header would have opened a reference board for a small inline check. Each skill now says a finding opens no board and rewrites follow the host's steps.
2. Appending calls to 17 host skills broke their size ceilings. Those files are unchanged; they are reached through the creative decision procedure and the host map.
3. Router version references and the triage version header were out of step after the change. Aligned, tests rerun.
4. The new skills used a project name the library validator rejects. Reworded.

## Known limits

- Activation through a skill description depends on the client loading descriptions. Through links, it depends on the model following the shared procedure.
- A host reached only through the creative decision procedure fires less reliably for diagnosis-only work that makes no creative choice.
