---
name: copywriting-craft-ja
version: "1.0.2"
description: "Layer 1 brand-agnostic Japanese-first copy craft for short lines a reader meets in a glance: taglines, slogans, headlines, profile bios, post hooks, and section headings. Finds the reader insight or discovery first, writes many lines across distinct angles without judging, then selects with a cold reader test (10 simulated target readers: got it, drawn, one idea, misread check) and a sound and rhythm check, and pairs the chosen line with a sub-line. Every brand, audience, voice, and platform specific enters through generic input slots. Returns HOLD: Research Required when required inputs are missing. Strictly brand-agnostic, model-agnostic, and tool-agnostic."
---

# Copywriting Craft (Japanese-first short lines)

## F1 Header block
Skill slug: copywriting-craft-ja | Skill: Copywriting Craft (Japanese-first short lines) | Skill version: v1.0.2 (2026-12-29) | Layer: Layer 1 domain capability (brand-agnostic copy craft for any brand, audience, language, and platform) | Scope: writing and choosing short reader-facing lines that must be understood, felt, and remembered in a glance.

Scope statement: this skill produces only the Copy Craft Record at F3: an evidence gate, the one promise, the reader insight, a wide candidate set across distinct angles, a cold reader test, a sound and rhythm check, and a ranked shortlist with paired sub-lines. It owns the craft of the line. It does not decide strategy, positioning, or the brand definition; those arrive as inputs. It does not write page bodies, long-form articles, or post bodies, and it does not replace editing, fact checking, disclosure review, or owner approval. It never publishes and never declares a final winner; the owner chooses.

Why a separate skill: the existing page copy skill improves copy unit by unit and drafts two or three candidates per unit, and the tagline skill reads lines off an upstream benefit proposal. Neither owns the craft steps that turn a strategy statement into a line a cold reader feels: finding the discovery, writing in volume across angles, separating writing from choosing, checking sound, and checking misreads. This skill supplies those steps and hands its shortlist back to the calling skill or stage.

Every brand, audience, language, platform, and voice specific enters only through explicit generic input slots: Line Job, Brand Context, Audience, Target CTA, Core Promise, Reader Language Evidence, Placement, Competitor Lines, Incumbent Line, Reference Lines, Brand Voice / House Style, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal path.

## Required Evidence Inputs
Before any writing, verify that all required inputs are supplied, specific, and current (gated by `decision-research-readiness-gate`):

1. **Line Job (required):** what kind of line is needed (tagline, slogan, headline, profile bio, post hook, section heading), where it appears, and whether it usually stands alone or sits beside a sub-line.
2. **Brand Context (required):** the written brand sheet or equivalent: brand name, what the brand offers, who it is for, what makes it different, and what it must never say. A blank field or an oral description counts as missing.
3. **Audience (required):** the target reader by role and situation, in plain words, including what they already know and believe about the topic.
4. **Target CTA (required):** the single action the line should move the reader toward, for example opening a profile, reading on, or copying and trying a starter prompt.
5. **Core Promise (required):** the one promise the line carries, taken from the upstream strategy, positioning, or benefit proposal. If the upstream material holds several promises, the requester or the calling skill names which one is the core; the others are listed as supporting ideas for the sub-line.
6. **Reader Language Evidence (required):** real words the audience uses about the problem or the outcome, from interviews, comments, replies, reviews, survey answers, or search terms, with source and date. Summaries written by the brand do not count as reader language.
7. **Placement (recommended):** the surfaces where the line will be seen (beside the logo, in a profile, at the end of an article, on a slide) and any platform length limits.
8. **Competitor Lines (recommended):** lines used by comparable brands, to test whether a candidate could belong to anyone.
9. **Incumbent Line and Reference Lines (optional):** the line currently in use, and any line proposed by the owner or team. Reference lines are tested on the same grid as new candidates and are never trimmed or edited to fit.
10. **Brand Voice / House Style (optional):** supplied by the requester and applied only to reader-facing wording, including banned words and punctuation.
11. **Project Overlay Rules (optional):** project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1, 2, 3, 4, 5, or 6 is missing, stale, or too vague to use, stop and return **`HOLD: Research Required`**, naming each missing input and where it should come from. Never invent reader language, a core promise, or a brand decision.

## F2 Source pin and evidence discipline
- Basis: copywriting skill research (2026-12-29), covering open-source AI agent copywriting skills, classic copy craft, and Japanese copywriting craft. The research report is kept with the build records.
- Core finding: a short line works when it gives the reader a discovery, a new way of seeing the thing, rather than restating what the reader already knows or summarizing the strategy. Discovery comes from the reader's own situation and words, and it is found by writing many lines across different angles and choosing afterwards.
- Evidence labels (working record only): `[INPUT]` a supplied input; `[READER]` reader language evidence with source; `[INSIGHT]` the chosen discovery; `[CANDIDATE]` a generated line; `[SIMULATED]` a cold reader verdict; `[SOUND]` a sound and rhythm note; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Reader first.** Start from what the reader lives and says, not from the brand's strategy wording.
  2. **Discovery over description.** A line that only describes the offer in nicer words is a summary, even when it is accurate.
  3. **Write wide, then choose.** Generate without judging; judge in a separate stage.
  4. **One promise per line.** Supporting ideas move to the sub-line.
  5. **Test cold.** Judge by what a cold reader understands, not by what the writer meant.
  6. **Objective over quota.** Counts in this skill are working defaults that serve an objective, not pass or fail quotas.
  7. **Model-agnostic and tool-agnostic.** Never name or require a specific AI model, vendor, or tool.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Record the run date and inputs 1 to 6 with their sources and dates. Run `decision-research-readiness-gate`. On `HOLD: Research Required`, output only the hold, the missing inputs, and where they come from, and stop. Confirm the upstream inputs are current; if an upstream strategy or brand input changed after an input was made, treat that input as stale.

### Stage 1: Fix the one promise and the line's job
- Reader objective: comprehension. A reader who glances at the line should take away one promise.
- Why it matters: a line that tries to carry two promises makes both weaker, and the reader remembers neither clearly.
- Do: write the Core Promise as one plain sentence in the reader's voice. List supporting ideas separately for the sub-line. Decide the line's job: does it need to explain what the brand is (readers do not yet know the category), or to make a known kind of offer feel worth caring about? Trying to do both in one line usually produces neither.
- Output: one promise sentence, the supporting ideas list, and the job (explain or resonate).

### Stage 2: Find the reader insight or discovery
- Reader objective: engagement and a change of view. The reader should feel that the line shows them something they had not seen, not that it repeats what they already know.
- Why it matters: lines derived straight from a strategy statement tend to restate the strategy in shorter words. Readers already know the obvious facts about a category, so a restatement gives them no reason to look again. A discovery connects the offer to the reader's own situation in a way that changes how they see it.
- Guiding principle: look for the gap between what the reader already knows and what would make the offer matter to them. Ask: what does the reader believe now, what do they not yet see, and what would make them think "that is about my work"?
- Derived execution:
  1. Write what the reader already knows about the topic in one or two sentences. Any line that only says this is a description.
  2. Read the Reader Language Evidence and list the reader's own phrases, frustrations, and wishes.
  3. Write three to five candidate discoveries, each as "The reader thinks ___, but ___." or "The reader has not noticed that ___."
  4. Choose one discovery that is true to the Core Promise, specific to this audience, and not already obvious to them.
  5. Check the discovery against the brand boundaries. A discovery that needs an unprovable claim is dropped.
- Failure modes: a discovery that is really the strategy sentence; a clever twist with no link to the promise; a discovery borrowed from another category.

### Stage 3: Write wide across distinct angles
- Reader objective: choice. The best line is rarely the first one, so the selection stage needs many genuinely different lines to choose from.
- Why it matters: when writing and judging happen together, the writer keeps polishing the first acceptable line, and first lines are usually summaries. Writing in volume across different angles produces lines the writer would not reach by refining one idea.
- Guiding principle: separate writing from choosing. In this stage, judgement is off. Write every line that fits the promise and the discovery, including weak ones.
- Angles (use several; add others when they fit the audience):
  1. **Reader's own words:** the promise said in a phrase the audience actually uses.
  2. **Action or invitation:** what the reader does, as a verb phrase.
  3. **New use or new scene:** a situation where the offer matters that the reader had not connected to it.
  4. **Shift of viewpoint:** the same thing seen from a different side, such as turning a weakness into a strength.
  5. **Concrete image:** an object, scene, or moment the reader can picture.
  6. **Everyday comparison:** a familiar comparison, only when the match is real.
  7. **Plain naming:** the shortest plain statement of the one promise.
  8. **Rhythm-led:** a line built for how it sounds, such as a balanced pair or a familiar beat.
  9. **Question or address:** a line that speaks to the reader directly, when the Line Job allows it.
- Working default: write about 30 lines or more, spread across at least five angles, with several lines per angle. For a small job such as a section heading, fewer lines are acceptable if the angles are still distinct. Record the angle of every line.
- Include the Incumbent Line and any Reference Lines in the candidate list, marked as such, unchanged.
- Keep each line to the one promise. If a line needs a second idea to make sense, note the second idea for the sub-line instead of adding it to the line.
- Output: the full candidate list with angle labels. No scores yet.

### Stage 4: First cut before the reader test
- Reader objective: fairness and focus. The reader test should spend its attention on lines that could really work.
- Do: set the candidates aside, then review them fresh. Remove lines that break a brand boundary, state an unprovable claim, repeat another line with only a word changed, or clearly describe rather than discover. Keep lines from different angles so the shortlist is not one idea in many wordings. Keep the Incumbent and Reference Lines regardless, so they are judged on the same grid.
- Working default: carry about 8 to 12 lines into the reader test.

### Stage 5: Cold reader test with 10 simulated target readers
- Reader objective: truth to the reader. The line is judged by people who see it cold, not by the people who wrote it.
- Why it matters: writers know the strategy behind a line and fill in meaning the reader does not have. Cold readers reveal summaries, overload, and misreads that the writer cannot see.
- Do: define 10 distinct simulated readers drawn from the Audience, varying role, company type, familiarity with the topic, skepticism, and reading situation (for example on a phone in a train). Show each reader each line cold, in its Placement, beside the brand name when the Placement includes it.
- For each reader and line, record:
  1. **Got it:** did the reader understand the intended meaning? Record the reader's own restatement.
  2. **Drawn:** does the reader want to take the Target CTA, such as looking further or trying it? "Maybe later" counts as no.
  3. **One idea:** how many distinct promises does the reader perceive?
  4. **Misread check:** did the reader take any word in a different sense from the intended one? Check every loanword and katakana word, every word with a common everyday meaning in the reader's trade, and every word that can sound technical, childish, or dated. Record the misreading in the reader's words.
- These are simulated desk judgements, not real reader data. Say so in the record. When real reader reactions exist, they outweigh the simulation.
- Output: a table of got it, drawn, one idea, and misreads per line, plus a reader by reader grid.

### Stage 6: Sound and rhythm check
- Reader objective: memorability and ease. A line that sounds good is easier to say, remember, and repeat to someone else.
- Why it matters: short lines are heard as well as read, in conversation and in the reader's head. A line that stumbles when spoken is harder to remember, even when it is clear on the page.
- Do: read each surviving line aloud, or simulate reading it aloud by counting its beats. Record:
  1. Can it be said in one breath?
  2. Does the rhythm feel natural in the Target Language? In Japanese, beats of five and seven sounds are often pleasant, but natural sound matters more than fitting a pattern.
  3. Are there tongue-twisters, awkward sound repeats, or a flat ending?
  4. Could the reader repeat it to a colleague from memory?
- Sound never rescues a line that fails got it or the misread check.

### Stage 7: Select, pair with a sub-line, and report
- Reader objective: a clear choice for the owner. The owner should see the strongest lines, why each works, and what each gives up.
- Do:
  1. Rank lines by got it first, then misreads, then drawn, then one idea, then sound. A line that most cold readers misread cannot lead when it stands alone.
  2. For each shortlisted line, write one sub-line that carries the most useful supporting idea or clears up a likely misreading. The sub-line explains; it does not add a second promise to the line itself.
  3. If a strong line works only beside its sub-line, say where it stands alone and where it needs the sub-line.
  4. If no line reaches a clear majority on got it, or most lines read as summaries, return to Stage 2, find a different discovery, and write a new set from scratch. Do not trim or patch failed lines.
  5. Present up to three lines with a recommendation. The owner chooses. An Incumbent Line stays in use until the owner approves a replacement.
- Reader-facing wording follows the Brand Voice / House Style and Project Overlay Rules supplied as inputs.

### Output template
```
# Copy Craft Record
Run date:
Line Job and Placement:
Inputs and sources (1 to 6):
Evidence gate: PASS or HOLD: Research Required

## 1. One promise and job
Core promise (reader's voice):
Supporting ideas for the sub-line:
Job: explain or resonate

## 2. Reader insight
What the reader already knows:
Reader language (with sources):
Candidate discoveries:
Chosen discovery:

## 3. Wide candidate set
| # | Line | Angle | Note |

## 4. First cut
Carried forward:
Removed, with reason:

## 5. Cold reader test (10 simulated target readers)
| Line | Got it | Drawn | One idea | Misreads |

## 6. Sound and rhythm
| Line | One breath | Rhythm | Repeatable | Note |

## 7. Shortlist
| Rank | Line | Sub-line | Stands alone? | Why | Gives up |
Recommendation:
Owner decision: pending
```
<!-- END OUTPUT SPEC -->

### Objective anchor, score ledger, and research refresh (v1.0.1)
- **Objective:** a score is meaningful only against what the output is meant to do for its reader. Score every dimension by how well it moves this reader toward this output's perception change and Target CTA, not by generic craft.
- **Before scoring, write the objective anchor:** (1) the output's objective in one sentence; (2) the Perception Flow Model stage it serves, named as the project's Perception Flow names it (the book's standard form: 1 現状, 2 認知, 3 興味, 4 購入, 5 試用, 6 満足, 7 再購入, 8 発信); (3) the target perception change, in words the reader would use; (4) the Target CTA. Take the anchor from the locked deliverable objective brief or the calling stage when it exists.
- **Declared or inferred:** if the anchor was set upstream, mark it `declared`. If it was not declared but is obvious from common sense, given the output type, placement, and surrounding chain, infer it, apply it, and mark it `inferred` with a one-line reason. Only when the objective or Perception Flow Model stage is genuinely ambiguous and cannot be reasonably inferred, mark the score `invalid: objective anchor ambiguous`, name the ambiguity, and return the output to the stage that defines its objective.
- **Judge against the anchor:** judge got it, drawn, one idea, and misreads by whether the line moves a cold reader toward the intended perception change and the Target CTA. The release floor of this skill is unchanged and stays the minimum to ship. The target is every dimension at 5/5. Name every dimension below 5/5, with a few words on why, tied to the anchor.
- **Ledger write:** after scoring, append one row for this output to the project's output score ledger (`output-score-ledger`), with the anchor, declared or inferred marking, dimension scores, total and scale, reader-test result, dimensions short of 5/5, release-floor result, and the producing skill versions. Record got it, drawn, one idea, and misread counts as the reader-test result; if no 30-point score exists for the line, leave the dimension columns blank rather than inventing scores.
- **Research refresh:** then run the post-QA check of `research-skills-before-iterating-output`. A result below the release floor, two or more rework rounds on the same output, a repeated shortfall on the same dimension in the ledger, or new reader or user feedback triggers a craft research refresh of the skill behind the output before the output is regenerated from scratch.
- **Requires STAC objective (v1.0.2):** before scoring, this skill requires a STAC Objective Record from `stac-objective-setting` v1.0.0: the objective in STAC form (Specific, Testable, Achievable, Consistent) and the scoring rubric derived from it and locked before drafting. Score each dimension against that locked objective and rubric, using its anchored levels. Every score cites its reader evidence; a dimension with no cited evidence scores 0. If no STAC record exists, apply the declared-or-inferred anchor rule above, and recommend writing the STAC record before the next draft.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Evidence gate ran, and every required input has a source and date.
2. One core promise was fixed before writing, and supporting ideas were moved to the sub-line.
3. A reader insight or discovery was written before any line.
4. Candidates were written across distinct angles, with judgement held until the first cut.
5. The Incumbent Line and Reference Lines were tested unchanged on the same grid.
6. Ten simulated target readers scored got it, drawn, one idea, and misreads for every tested line.
7. Every loanword and trade word in the shortlist was checked for misreads.
8. The sound and rhythm check ran on every shortlisted line.
9. Every shortlisted line has a paired sub-line, and the record says where the line stands alone.
10. No failed line was trimmed or patched; a failed set was regenerated from a new discovery.
11. Reader-facing lines follow the supplied Brand Voice / House Style.
12. The record names no brand-specific rule that was not supplied as an input.

## F5 Exclusions
- Strategy, positioning, and brand definition: upstream inputs.
- Page bodies, long-form articles, post bodies, and email sequences: other writing skills.
- Editing and proofreading of finished text: editing skills.
- Live A/B tests with real readers: testing skills. This skill prepares the candidates for such tests.
- Publishing, posting, and final approval: owner decisions.

## F6 No additions rule
The skill produces only the Copy Craft Record. It does not add campaign plans, visual designs, or posting schedules.

## F7 Deviation classes
- Invented reader language or evidence.
- Lines written before the discovery stage.
- Judging while writing, so that only a few near-identical lines are produced.
- Skipping the misread check for loanwords.
- Declaring a winner instead of giving the owner a shortlist.
- Trimming a failed line instead of regenerating.

## F8 Reader layers
The record is a working document for the requester and the owner. Only the shortlisted lines and sub-lines are reader-facing, and they follow the supplied Brand Voice / House Style.

## F9 Internal self-check gate
Run F4 before handing the record on. Any failed item returns the run to the stage that owns it.

## F10 Test hooks
- A run with no Reader Language Evidence must return `HOLD: Research Required`.
- A run whose candidates are all restatements of the Core Promise must return to Stage 2.
- A Reference Line that cold readers misread must be reported with the misreading, not edited.

## F11 No leakage
No internal codes, file paths, or project-only rules appear in reader-facing lines. Working labels stay in the working record.

## F12 Custody
Every change is a new version. Record the version and date in the changelog.

## Procedure
1. Stage 0 evidence gate.
2. Stage 1 one promise and job.
3. Stage 2 reader insight or discovery.
4. Stage 3 write wide across angles.
5. Stage 4 first cut.
6. Stage 5 cold reader test.
7. Stage 6 sound and rhythm.
8. Stage 7 select, pair, and report.

## Handoff Contract
### Upstream Inputs
- Brand definition and benefit proposal from the brand and perception stages, or the calling skill.
- Reader language evidence from research, comments, replies, or reviews.
### Downstream Handoffs
- To the tagline stage: the ranked shortlist with sub-lines, for the Tagline Derivation and Challenger Sheet and the owner decision.
- To page, post, and headline stages: the chosen line and sub-line, for placement and formatting.
- To reader simulation and CTA tests: the shortlist, for deeper testing before approval.

## Reference Profile 1: Japanese in-house corporate marketers
- Readers: marketers inside Japanese companies, often in small teams, who already use AI tools and read on phones and desktops.
- Language notes: katakana loanwords often carry an everyday trade meaning that differs from the intended one, so the misread check is essential. Rhythm in beats of five and seven sounds is often pleasant, and reading aloud is the practical test.
- Reader language sources: replies and comments on posts, article comments, survey answers, and feedback forms.

## Changelog
- v1.0.2 (2026-12-29): Requires a STAC Objective Record from `stac-objective-setting` v1.0.0 before scoring: the objective in STAC form and the rubric derived from it and locked before drafting; every score cites reader evidence, and no evidence means 0. Release floor unchanged.
- v1.0.1 (2026-12-29): Added the objective anchor to the Perception Flow Model stage, target perception change, and Target CTA, with declared or inferred marking and the invalid rule for genuinely ambiguous anchors; each dimension is judged against that anchor. Added the ledger write to `output-score-ledger` and the post-QA research refresh check of `research-skills-before-iterating-output`. Release floor unchanged.
- v1.0.0 (2026-12-29): Initial release. Evidence gate with HOLD: Research Required, one promise and job, reader insight or discovery stage, wide generation across distinct angles, first cut, cold reader test with 10 simulated target readers (got it, drawn, one idea, misread check), sound and rhythm check, and shortlist with paired sub-lines.

## Skills Executed
- `pre-flight-skill-discovery`: PASS: public and internal skill repositories scanned; existing copy skills reviewed; none owns the insight, volume, sound, and misread craft for short lines.
- `meta-layer-skill-abstraction`: PASS: Layer 1, brand-agnostic, generic input slots.
- `objective-first-rule-refactoring`: PASS: each stage states the reader objective it serves; counts are working defaults.
- `decision-research-readiness-gate`: PASS: Required Evidence Inputs declared, HOLD rule set.
