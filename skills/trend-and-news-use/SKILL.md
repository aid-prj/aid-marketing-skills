---
name: trend-and-news-use
version: "0.1.1"
legacy_id: SK-S13
description: "Decide whether a trend or news item may be used in a post: real connection, facts, possible harm. Use before reacting to something in the news."
---

# Trend and News Use

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Trend and News Use** (`trend-and-news-use`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Decide whether a trend or news item may be used in a post: real connection, facts, possible harm. Use before reacting to something in the news):

1. **Verified audience content consumption and search/topic demand**: Dated analytics, search/social topic data, customer questions, or reader feedback showing what the target buyer actually seeks (dated within 90 days).
2. **Baseline owned-channel performance and conversion bridge**: Actual reach, engagement, click-through, and inquiry/lead conversion rates by format over the last 90 days.
3. **Competitor and whitespace content audit**: Dated scan of rival content formats, recurring topics, and underserved buyer questions in the target channels (dated within 60 days).
4. **Team editorial capacity and governance constraints**: Verified weekly production hours, subject-matter expert availability, and compliance/approval timelines (dated within 60 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (90-day owned-channel performance pull, buyer-question/search-demand audit, competitor whitespace scan, and editorial capacity check). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from Master section 2S)
BEGIN OUTPUT SPEC
Field 1. Item record: the trend or news item as supplied, what is claimed about the event in the words supplied, where the item was seen as supplied, and the date attached to the claim as supplied; anything not supplied is written "not supplied", and no event detail, figure, or date is invented.
Field 2. Connection test: the audience problem the item is said to meet, named as a specific pain door or a specific passed skill's lesson, with the connection stated in one line in the item's own terms, or the finding "no real connection" with the reason. A shared word, a shared season, or general topical nearness is not a connection.
Field 3. Fact check: every news fact the response would carry, each with its held source named and that source's date, or marked "unconfirmed" where no held source carries it. An unconfirmed claim is never written as fact anywhere in the output, and a fact with no date is treated as unconfirmed.
Field 4. Harm screen: whether the item's reach rests on a tragedy, a disaster, deaths, injuries, illness, or another person's misfortune, answered from supplied facts only, with the finding stated plainly. A finding of yes decides the output by itself, whatever Fields 2 and 3 found.
Field 5. Decision: one of use, refuse (naming which refusal: no real connection, or tragedy or misfortune as reach material), let go (not verified in time), or hold, with the reason tied to the named results in Fields 2, 3, and 4. A refusal names its refusal and is a complete decision, not a missing output. A let go states that the item could not be verified in time and that speed did not outrank the check. A hold names the missing input that would decide it.
Field 6. Draft, readiness, and observation record: present only where Field 5 decides use, the exact response text, ready to be approved or rejected as written, stating the connection found in Field 2 and carrying only facts that passed Field 3, each with its source and date; where Field 5 decides refuse, let go, or hold, this field records "no draft", with the reason carried from Field 5, and for a tragedy or misfortune refusal it records that no softened version was drafted or offered. The field then records whether the record is ready for the human approver or complete as a refusal, let go, or hold, one sentence on what this record does not do, including that it posts nothing and decides no strategy, and the observation note: what to write down after a human-approved response is posted by the human (replies, questions from the audience problem named in Field 2, and corrections if any arrive), recorded as observation for the learning loop, with no result promised and no number invented.
Credit line, written exactly as the last line of every output: Source: Library maintainers, Skills Map v0.3, Part C, S-13 Trend and news use.
END OUTPUT SPEC
In Field 2, a pain door is any need, task, occasion, wish or decision of this offer's own audience that is known from what they say or do; it need not be a pain. "A passed skill's lesson" applies only where the business teaches something. The test stays as strict: a shared word, a shared season or general nearness is still no real connection.

## Procedure
Master section 7 order: record the item from supplied facts only; run the connection test; run the fact check; run the harm screen; decide use, refuse, let go, or hold with the reason tied to the tests; where use, draft the exact response stating the connection and carrying only checked facts; record readiness and the observation note, credit line last.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; Added module 2026-12-23: The timely news step, for any piece of work（いま使う理由があるかを見る）; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Amendment 2026-12-23 (the timely news step); Amendment 2026-12-23 (which wording of the connection test holds); Amendment 2026-12-24 (the ideas on top, and proof in the self checks).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin.
