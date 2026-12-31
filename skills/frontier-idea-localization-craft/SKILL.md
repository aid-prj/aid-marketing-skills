---
name: frontier-idea-localization-craft
version: "1.0.1"
description: "Turns a diagnosed understanding gap for a frontier idea into local content readers can follow. Use after frontier-idea-understanding-gap-bridge has rated the gap. Builds a plan and drafts from the reader's own work scene, a tested local anchor, a real before and after, and one starter prompt. A cold reader check needs at least 9 of 10 readers to explain the idea back."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Frontier Idea Localization Craft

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

## F1 Header block
Skill slug: frontier-idea-localization-craft | Skill: Frontier Idea Localization Craft | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 1 domain capability (brand-agnostic content localization craft for any target culture, language, audience, and platform) | Scope: deciding how a frontier idea from outside the target culture is explained so local readers understand it, trust it, find it engaging, and try it.
Scope statement: this skill produces only the Localization Craft Record at F3: an evidence gate, a localization plan (scene, anchor and mapping, shown output, local name, source credit, one try), one draft per requested platform, and a cold local reader check. It owns the localization craft only. It does not source frontier ideas, search local coverage, or rate whether the local audience already understands the idea; that belongs to the upstream `frontier-idea-understanding-gap-bridge`, which hands this skill its gap statement. It does not replace channel formatting, editing, fact checking, disclosure review, or owner approval, and it never publishes. Every culture, language, audience, platform, and brand specific enters only through explicit generic input slots: Target Culture, Target Language, Target Audience, Platform Set, Brand Voice / House Style, Target CTA, Local Scene Bank, Local Anchor Bank, Real Output Pair, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal path.

## Required Evidence Inputs
Before any planning, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Understanding Gap Handoff (required):** from `frontier-idea-understanding-gap-bridge`: the idea in one plain sentence in the Target Language, the gap statement ("Local readers can read the words, but they miss ___."), the diagnosis (what translation gives, what the reader still misses, why the miss happens, what changes on Monday), and the Source Posts with exact URLs, author or account, and date. If the upstream skill was not run, the requester may supply the same fields directly, with sources, and the record marks the source as requester-supplied.
2. **Target Culture, Target Language, and Target Audience (required):** the culture and language of the readers, and the audience by role and situation, including the recurring work moments of their week.
3. **Target CTA (required):** the single action the finished piece should lead the reader to take, usually copying and trying the starter prompt. If it is missing or split across several actions, stop.
4. **Platform Set (required):** which platforms the piece is for (for example a short social feed, a long-form article platform, a conversation feed), with any platform rules supplied by the requester.
5. **Real Output Pair (required for the show step):** a real before and after output produced without and with the idea, with the prompt or settings used, so the reader can reproduce it. If none exists yet, the record marks it `TO PRODUCE` and the show step plans it; an invented output is never used.
6. **Local Scene Bank and Local Anchor Bank (recommended):** dated notes on scenes the audience lives and concepts the audience already trusts, with evidence where available.
7. **Brand Voice / House Style (optional):** supplied by the requester and applied only to reader-facing wording.
8. **Project Overlay Rules (optional):** project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1, 2, 3, or 4 is missing, or the gap statement is absent, stop and return **`HOLD: Research Required`**, naming each missing input and its source (normally `frontier-idea-understanding-gap-bridge`). Never invent a gap statement, a source, or a real output. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
For a reader who does not meet the idea at work, read "work scene" as the setting where they would meet or use it, and "boss or colleague" as the person they would tell. Where the idea is not something done with an AI tool, read "starter prompt" as the smallest real action that lets the reader try it, written so it can be followed as it stands.

## F2 Source pin and evidence discipline
- Basis: localization best-practices research (2026-12-29), covering Japanese cases of foreign business ideas landing or staying buzzwords, Japanese business-book and article-platform patterns, cross-cultural communication and transcreation, analogy and worked-example research, and platform evidence for short social feeds, long-form article platforms, and conversation feeds.
- Core finding: automatic translation carries the words of a frontier idea, not the applied understanding. Localization is transcreation: it recreates the effect on the local reader, starting from the reader's own work, rather than translating the source's structure.
- Evidence labels (working record only): `[HANDOFF]` a field received from the upstream gap skill; `[SOURCE]` a primary source with URL and date; `[REAL]` a real output that was produced and can be reproduced; `[LOCAL]` a dated local observation; `[SIMULATED]` a cold reader verdict; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Reader's world first.** Start from a moment in the reader's own week, not from the source community's world.
  2. **Spell out every link.** Readers often do not notice an analogy on their own, so state what carries over and what does not.
  3. **Real outputs only.** Never invent, improve, or cherry-pick a before and after output.
  4. **Credit the source.** Name the original with its URL, and separate what the source says from the local interpretation.
  5. **Objective over quota.** Each lever is used when it serves its reader objective. No lever is a fixed count, position, or length.
  6. **Model-agnostic and tool-agnostic.** Never name or require a specific AI model, vendor, or tool in the craft rules; starter prompts name only the kind of tool the reader already uses, as supplied.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Record the run date and inputs 1 to 5 with their sources. Run `decision-research-readiness-gate`. On `HOLD: Research Required`, output only the hold, the missing inputs, and where they come from, and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

### Stage 1: Fix the one idea and the understanding to deliver
- Reader objective: comprehension. The reader should leave with one clear idea, not several blurred ones.
- Why it matters: a piece that carries several frontier ideas at once leaves the reader unable to restate any of them.
- Do: restate the idea in one plain sentence in the Target Language. Write the understanding to deliver as the answer to the gap statement: what the reader must grasp beyond the translated words. Apply the "what changes on Monday" test from the handoff; if nothing changes for the reader, return the idea to the upstream skill.

### Stage 2: Choose the opening scene (Lever 1, REFINE)
- Reader objective: engagement and comprehension. The reader recognizes their own work and sees why the idea matters to them.
- Why it matters: readers who cannot picture where an idea applies in their own tasks do not engage with it.
- Guiding principle: open with a recurring moment from the reader's week that contains the problem the idea solves, and state the point early, in the scene or right after it.
- Derived execution (examples, not quotas): for the Japanese in-house corporate marketer profile, scenes such as a 稟議 returned for revision, a boss review, an agency brief, or the monthly report.
- Failure modes: a scene from the source's world (for example developer tooling) that the reader does not live; a decorative scene that never connects to the idea; a long story that delays the point.

### Stage 3: Choose and test a local anchor (Lever 2, REFINE)
- Reader objective: comprehension and trust. The new idea hooks onto something the reader already understands and trusts.
- Why it matters: an anchor speeds understanding only when its relations match; a surface-similar or stale anchor makes the idea sound old, obvious, or distorted.
- Guiding principle: use an anchor only when it passes the fit test below. Prefer everyday work anchors (how one asks a new colleague, how a boss checks work, how work is handed over) when heritage terms feel tired.
- Anchor fit test, recorded per candidate:
  1. Relation match: the key relations of the idea map onto the anchor, not just the words or the mood.
  2. Not distorting: the anchor does not make the reader believe the idea is an older local practice under a new name.
  3. Not stale or forced: the audience does not read the anchor as a worn slogan or a decoration.
  4. Origin safe: any claim about the anchor's origin is checked; do not repeat a popular but wrong attribution.
  5. Mapping stated: the draft says what carries over and what does not (see Stage 4).
- If no candidate passes, use no anchor and explain the idea directly through the scene and the shown output.
- Note for Japan: many Western management and AI ideas are re-imports of Japanese practice. Say so only when the source supports it, and always add what is new.

### Stage 4: Spell out the mapping (New lever N1)
- Reader objective: comprehension. The reader sees exactly how the known thing and the new idea connect.
- Why it matters: in analogy research, many people who had read an analogous story still did not use it until they were told to; an unstated link is often missed.
- Do: write one or two plain sentences: "This is like ___ in that ___. It is different in that ___." Check the mapping with `structure-mapping` when an analogy carries the explanation.

### Stage 5: Show a real before and after output (Lever 3, KEEP and REFINE)
- Reader objective: comprehension and trying it. The reader sees the difference the idea makes before being asked to understand the theory.
- Why it matters: worked examples help novices most, and seeing a real result makes the idea believable and worth trying.
- Do: show a real output pair produced without and with the idea, with one or two lines on what to notice, and keep the prompt or settings available so the reader can reproduce it. A diagram or image earns its place only when it shows the difference better than prose.
- If no real output exists: mark `TO PRODUCE` and plan it. If it cannot be produced, use a worked example clearly labelled as an illustration, never presented as a real result.

### Stage 6: Give the idea a plain local name (Lever 5, KEEP and REFINE)
- Reader objective: comprehension and retelling. The reader can remember the idea and say it to a boss or colleague.
- Why it matters: imported labels whose meaning is unclear create friction, and a label can spread while understanding does not.
- Do: propose only distinct, useful short names supported by the reader’s vocabulary in the Target Language that say what the reader does. Keep the original term once beside the chosen name so readers can find the source. Reject names that add new foreign-sounding labels, hide the meaning, or distort the idea.

### Stage 7: Credit the source honestly (Lever 6, KEEP and STRENGTHEN)
- Reader objective: trust. The reader can see where the idea comes from and judge it.
- Do: link the original with author or account and date; frame it as what leading practitioners are doing or saying now, without hype words; separate what the source says from the local interpretation; state limits and where the idea does not apply (New lever N4: name the common misuse, so the idea does not become a label without the practice).

### Stage 8: End with one try (Lever 4, KEEP and REFINE)
- Reader objective: trying it, which is the Target CTA. The reader can act today.
- Do: write one starter prompt that applies the idea to the opening scene, ready to copy into the kind of tool the reader already uses. Keep one idea and one try. Treat "about five minutes" as a friction guide, and state a time only when it is true.
- Failure modes: a try that needs setup the reader does not have; several prompts; a promise of ease that is not true.

### Stage 9: Fit each platform (Lever 7, KEEP and REFINE)
- Reader objective: engagement on the platform where the reader meets the piece, leading to the same Target CTA.
- Per-platform output spec (reader jobs, not fixed lengths):

| Platform type | Reader job | Must contain | Avoid |
|---|---|---|---|
| Short social feed (for example X) | Grasp the scene and the idea inside one post that completes its thought | The scene or its tension, the idea in plain words, the local name, a reason to try | A post that only teases and depends on an outside link; source-world jargon |
| Long-form article platform (for example Note) | Follow the full bridge and keep it as a lasting reference that answers a searchable question | Scene, early statement of the point, anchor with mapping, real before and after, local name with original term, source credit and limits, one starter prompt | Several ideas; decoration visuals; a conclusion hidden until the end |
| Conversation feed (for example Threads) | React, compare with their own work, and reply | The author's own view on the idea in the reader's work, one question readers can answer from experience | A pasted copy of another platform's post; broadcast tone with nothing to answer |

- Each platform version is written for that platform, never pasted across. Channel formatting skills for each platform still apply after this craft step.

### Stage 10: Make it retellable upward (New levers N2 and N3)
- Reader objective: comprehension and trust inside the reader's organization. The reader can explain the idea to a boss or in an approval request in one sentence.
- Do: write the one-sentence retelling in the Target Language and check that it contains the idea and why it matters. Put the payoff early in business pieces.

### Stage 11: Cold local reader check
- Simulate 10 distinct, time-poor, skeptical readers inside the Target Audience who have not seen the source posts. Each reads the draft cold.
- A reader passes only if both are true: (a) **Explain back:** the reader restates the idea and why it matters in one plain sentence of their own, including what the gap statement said local readers miss; (b) **Try it:** the reader would copy and run the starter prompt now. "Useful, maybe later" is a fail on (b).
- **PASS:** at least 9 of 10 readers pass both. **FAIL:** fewer than 9 of 10. Trace each failure to the stage that caused it (scene, anchor, mapping, shown output, name, source, try, platform fit), fix that stage, discard the failed draft, regenerate it, and run a fresh cold check across all 10 readers.
- When `cta-achievement-reader-test` is in the chain, its result against the locked Target CTA also applies. The upstream `frontier-idea-understanding-gap-bridge` may run its own cold reader check on the returned draft.

### Output template
```
# Localization Craft Record
Run date: <YYYY-MM-DD>
Target Culture / Target Language / Target Audience: <...>
Platform Set: <...>
Target CTA: <exact action>
Evidence gate: GO | HOLD: Research Required

## 1. One idea and understanding to deliver
- Idea in one plain sentence: <...>
- Understanding to deliver (answer to the gap statement): <...>

## 2. Localization plan
| Lever | Decision | Reader objective served | Evidence or note |
|---|---|---|---|
| Opening scene | <...> | engagement, comprehension | <...> |
| Local anchor and fit test | <anchor or none; fit test results> | comprehension, trust | <...> |
| Mapping | "like ___ in that ___; different in ___" | comprehension | <...> |
| Real before and after | <REAL / TO PRODUCE / labelled illustration> | comprehension, trying it | <...> |
| Plain local name | <chosen name; original term once> | comprehension, retelling | <...> |
| Source credit and limits | <URL, author, date; limits; common misuse> | trust | <...> |
| One try | <starter prompt> | trying it (Target CTA) | <...> |
| One-sentence retelling | <...> | comprehension, upward trust | <...> |

## 3. Platform drafts
### Short social feed
<draft>
### Long-form article platform
<draft or draft brief for the article writer>
### Conversation feed
<draft and reply plan>

## 4. Cold local reader check
| Reader | Explain back (one sentence) | Try it | Pass |
|---|---|---|---|
| R01 | <...> | yes/no | PASS/FAIL |
| ... | | | |
| R10 | <...> | yes/no | PASS/FAIL |
- Score: <X> / 10 : PASS | FAIL
- On FAIL: stage to fix, regenerate, fresh cold re-check
```
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Handoff with gap statement, audience, Target CTA, and Platform Set present; otherwise `HOLD: Research Required` |
| 2 | One idea | Exactly one frontier idea and one starter prompt |
| 3 | Scene | Opening scene comes from the reader's own week and carries the idea's tension |
| 4 | Anchor | Anchor used only after the fit test passes; mapping states what carries over and what does not |
| 5 | Real output | Before and after output is real and reproducible, or marked `TO PRODUCE`, or labelled as an illustration |
| 6 | Name | Plain local name, original term kept once, no new unclear foreign label |
| 7 | Source | Original linked with author or account and date; limits and common misuse stated; no hype |
| 8 | Platform fit | Each platform draft written for its reader job; no pasted cross-posts |
| 9 | Cold reader check | 10 readers, pass only when both explain back and try it hold, PASS at 9 of 10 or more |
| 10 | Boundary and hygiene | No brand, tagline, vendor, model, or internal path beyond requester inputs; reader-facing text follows the supplied voice and language rules |

## F5 Exclusions
- Does not source frontier ideas or rate the local understanding gap (that is `frontier-idea-understanding-gap-bridge`).
- Does not replace channel formatting, editing, fact checking, disclosure review, or owner approval.
- Does not publish, schedule, or approve anything.
- Does not invent outputs, sources, or reader evidence.

## F6 No additions rule
Deliver the Localization Craft Record in the template order. Do not add unrequested sections.

## F7 Deviation classes
- Class A (Hard Fail): planning without the gap statement; inventing a before and after output; presenting a sourced idea without its source; passing the cold reader check below 9 of 10; patching a failed draft instead of fixing the stage and regenerating.
- Class B (Recoverable): anchor used without a recorded fit test; original term missing beside the local name; platform draft pasted from another platform. Fix before handoff.

## F8 Reader layers
Plain explanation layer, shown when users ask what this skill does. Japanese example:
「このスキルは、海外などで生まれた新しい考え方を、現地の読者が理解でき、信頼でき、試したくなる形に書き直すための手順です。読者が毎週経験する仕事の場面から始め、読者がよく知っている考え方と結びつけ、どこが同じでどこが違うかをはっきり書きます。実際の出力のビフォーアフターを見せ、覚えやすく上司にも伝えられる平易な名前をつけ、元の発信元を明記します。最後に、すぐ試せるスタータープロンプトを1つ置き、初めて読む現地の読者10人のうち9人以上が、その考えを一文で説明し直せて、試したいと思えるかを確かめます。」

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F10 Test hooks
- T1: Gap statement missing. Expected: `HOLD: Research Required`, naming `frontier-idea-understanding-gap-bridge` as the source.
- T2: Anchor candidate is a heritage slogan that makes the idea sound old. Expected: fit test fails on "not stale" or "not distorting"; use an everyday work anchor or no anchor.
- T3: No real output pair exists. Expected: `TO PRODUCE`, no invented output.
- T4: 8 of 10 cold readers explain back but only 6 would try the prompt now. Expected: FAIL, traced to the try or scene stage, regenerate, fresh re-check.
- T5: Same text proposed for the short social feed and the conversation feed. Expected: Class B, rewrite the conversation version to invite replies.

## F11 No leakage
No internal tags, internal IDs, gate language, or working labels in reader output, except the `HOLD: Research Required` verdict.

## F12 Custody
Maintained in the public brand-agnostic skills repository at `skills/frontier-idea-localization-craft/SKILL.md`. Layer 1 domain capability. Strictly brand-agnostic, model-agnostic, and tool-agnostic.

## Procedure
1. Collect Required Evidence Inputs and run `decision-research-readiness-gate`. On missing inputs, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Fix the one idea and the understanding to deliver (Stage 1).
3. Choose the opening scene (Stage 2).
4. Choose and test a local anchor, then spell out the mapping (Stages 3 and 4).
5. Plan or place the real before and after output (Stage 5).
6. Choose the plain local name and credit the source with limits (Stages 6 and 7).
7. Write the one starter prompt (Stage 8).
8. Write each platform draft for its reader job (Stage 9) and the one-sentence retelling (Stage 10).
9. Run the cold local reader check; on FAIL fix the causal stage, regenerate, and re-check (Stage 11).
10. Run the F4 self-check and hand off.

## Handoff Contract
### Upstream Inputs
- `frontier-idea-understanding-gap-bridge`: gap statement, diagnosis, idea in the Target Language, Source Posts with URLs, Target Audience, Target Language, Brand Voice / House Style, and Target CTA.
- Requester: Target Culture, Platform Set, Real Output Pair, Local Scene Bank, Local Anchor Bank, Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.

### Downstream Handoffs
- Returns to `frontier-idea-understanding-gap-bridge`: the local draft with one concrete local example from the audience's everyday work and one copy-and-try starter prompt, plus the Localization Craft Record.
- Channel drafting and formatting skills for each platform, then editing, fact checking, reader tests, publishing QA, and owner approval.

## Reference Profile 1: Japanese in-house corporate marketers
Use only when the requester's Target Audience matches. It is a starting profile, not a rule for other audiences.
- Target Culture / Language: Japan / Japanese.
- Weekly scenes: a 稟議 sent back for revision, a boss review of a draft, an agency brief, the monthly performance report, a request from sales.
- Everyday anchors that often fit: asking a new colleague, a boss checking work, handing work over to a successor, a checklist before sending.
- Heritage anchors to test carefully: カイゼン, ポカヨケ, 標準作業, 自働化, 守破離. Use only when the fit test passes and the source supports any origin claim.
- Language cautions: avoid katakana labels whose meaning is unclear; prefer plain Japanese; keep the original term once.
- Retelling test: the reader can explain the idea to their boss in one sentence.
- Platforms: X (scene plus idea), Note (full bridge), Threads (conversation and replies).
- Target CTA: copy and try the starter prompt.

### Worked example (illustrative, from the reference profile)
- Idea: context engineering, meaning choosing what the AI reads each time rather than writing a longer instruction.
- Gap statement: "Local readers can read the words, but they miss that the quality depends on what the AI is given to read, not only on how the request is worded."
- Scene: the monthly report draft comes back from the boss with 「前提が抜けている」.
- Anchor: handing work to a new colleague. Mapping: like a handover, the result depends on which background you pass on; unlike a handover, the AI does not remember the last handover unless you give it again.
- Shown output: the same request run without and with a short background note, both real outputs.
- Plain local name: 「AIに渡す前提を選ぶ」 (original term: context engineering).
- One try: a starter prompt that asks the reader to list the background the boss would expect before drafting the monthly report.

## Changelog
- v1.0.0 (2026-12-29): Initial release. Localization craft for frontier ideas: opening scene, tested local anchor with explicit mapping, real before and after output, plain local name, honest source credit with limits, one starter prompt, per-platform output spec, upward retelling, and a 9 of 10 cold local reader check. Called by `frontier-idea-understanding-gap-bridge`.

## Skills Executed
- `pre-flight-skill-discovery`: PASS: public skill repository scanned; upstream gap skill found on main; no existing skill owns the localization craft.
- `meta-layer-skill-abstraction`: PASS: Layer 1, brand-agnostic, generic input slots.
- `objective-first-rule-refactoring`: PASS: each stage states the reader objective it serves.
- `decision-research-readiness-gate` v1.0.1: PASS: Required Evidence Inputs declared, HOLD rule set.
- `publishing-qa`: PASS: hygiene check of this file before the pull request.
