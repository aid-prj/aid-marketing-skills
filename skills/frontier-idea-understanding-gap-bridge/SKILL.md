---
name: frontier-idea-understanding-gap-bridge
version: "1.0.1"
description: "Decides whether a frontier idea from outside a market is worth bringing to that market because readers lack the applied understanding, not just a translation. Use when considering an outside idea for local readers. Gathers sources, rates the local gap, and hands the diagnosis to frontier-idea-localization-craft. Holds if the evidence is missing or stale."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Frontier Idea Understanding Gap Bridge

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
Skill slug: frontier-idea-understanding-gap-bridge | Skill: Frontier Idea Understanding Gap Bridge | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 1 domain capability (brand-agnostic content research and topic selection for any market, language, and audience) | Scope: sourcing a frontier idea, checking how far it has entered the target market's shared understanding, diagnosing the understanding gap, handing the gap to the localization craft step, and checking that a cold local reader understands and tries it.
Scope statement: this skill produces only the Understanding Gap Record at F3. It solves one problem: automatic translation can carry the words of a frontier idea into another language, but it does not carry the applied understanding. A market can therefore have the translated words and still lack the way of thinking. This skill finds out, with dated evidence, whether that understanding gap exists for a named audience, and names exactly what the audience misses, so content leads with ideas the audience has not yet understood rather than ideas it already knows. It does not write the finished article, post, or carousel, does not choose the opening scene, local anchors, names, or platform format (that craft belongs to `frontier-idea-localization-craft`), and does not publish or approve anything. Every market, language, audience, and brand specific enters only through explicit generic input slots: Target Market, Target Language, Target Audience, Frontier Idea Candidate, Source Posts, Local Evidence Set, Brand Voice / House Style, Target CTA, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal path.

## Required Evidence Inputs
Before any rating or diagnosis, verify that all required inputs are supplied, specific, dated, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Market, Target Language, and Target Audience (required):** the market, the language its readers read in, and the audience described by role and situation (for example in-house corporate marketers at large companies). If any of the three is missing, stop.
2. **Frontier Idea Candidate (required):** the idea in one plain sentence, and why it is considered frontier (new, or newly applied, in its source community).
3. **Source Posts (required):** at least one primary source for the idea (post, talk, article, or paper) with its exact URL, author or account, and date. A paraphrase without a URL does not satisfy this input.
4. **Local Evidence Set (required for the zeitgeist rating):** dated search results and opened pages in the Target Language, gathered with local terms, covering at least three local surfaces where the audience reads: local social posts, local blog or article platforms, and general web search. Each item carries its URL or exact query, its date or check date, and a one-line note on what it actually says about the idea.
5. **Local Term List (required):** the words local readers would actually use for the idea, including translated terms and local equivalents, so the search is not limited to the source language term.
6. **Brand Voice / House Style (optional):** supplied by the requester and applied only to reader-facing wording in the handoff.
7. **Target CTA (optional):** the action the finished content should lead the reader to take, usually copying and trying a starter prompt.
8. **Project Overlay Rules (optional):** project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1, 2, or 3 is missing, stop and return **`HOLD: Research Required`**, naming each missing input. If input 4 or 5 is missing, or the local evidence is older than the recency rule in F2, return **`HOLD: Research Required`** before any GAP, PARTIAL, or SATURATED rating, and list the exact local queries and surfaces to check. Never rate the zeitgeist from memory, from the source language alone, or from the existence of machine translation. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
Choose the local surfaces from where this audience actually learns about the subject, and add any that the three named here leave out. Where the idea is not tried with an AI tool, read "starter prompt" as the smallest real action that lets the reader try it, and read "on Monday" as the next time the reader meets the situation.

## F2 Source pin and evidence discipline
- Basis: understanding-gap content standard (2026-12-29): the edge of frontier content in another language is the understanding gap, not the language gap, because automatic translation moves words but not applied understanding.
- Evidence labels (working record only): `[SOURCE]` a primary source post with URL and date; `[LOCAL]` a dated local-language page or post that was opened; `[QUERY]` a recorded local search query with its check date; `[INFERRED]` a judgment drawn from the evidence, labelled as such; `[MISSING]` a required input not supplied.
- Recency rule: local evidence must be checked within 30 days of the run date, because a frontier idea can spread quickly once it is translated and discussed.
- Discipline:
  1. **Words are not understanding.** A local page that translates or defines the term shows that the words arrived. It shows understanding only if it explains the mechanism, shows a local applied example, or tells the reader how to try it.
  2. **Audience, not internet.** The rating is about the Target Audience. An idea discussed only in specialist or engineering circles is PARTIAL for a business audience, even if many local pages exist.
  3. **Open the evidence.** Search snippets are leads. Rate only from pages that were opened, or mark the item unopened and do not count it.
  4. **Separate absence from not searched.** "No local coverage found" counts only when the Local Term List was searched across the three local surfaces and the queries are recorded.
  5. **Credit sources.** Name the source post by its URL. Do not present the frontier idea as the content team's own invention.

## F3 MANDATORY OUTPUT RULES

### Stage 0: Evidence gate
Record the run date and inputs 1 to 5. Run `decision-research-readiness-gate`. On `HOLD: Research Required`, output only the hold record with the missing inputs and the local queries to run, and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

### Stage 1: Gather the frontier idea (a)
- Record each Source Post: exact URL, account or author, date, and the sentence or short passage that carries the idea.
- State the idea in one plain sentence in the source language, then in one plain sentence in the Target Language.
- Name the mechanism: what the idea changes in how work is done, and what people usually do instead (the consensus take).
- If the source posts disagree or the idea is unclear, record the disagreement and return `HOLD: Research Required` for source clarification.

### Stage 2: Zeitgeist check in the target language (b)
Search the Local Term List across local social posts, local blog or article platforms, and general web search. For each opened item, record whether it (i) only translates or defines the term, (ii) explains the mechanism for specialists, or (iii) explains the applied understanding for the Target Audience with a local example or a way to try it.

| Rating | Rule |
|---|---|
| `GAP` | No opened local item explains the applied understanding for the Target Audience, and specialist coverage is absent or limited to translation or definition. |
| `PARTIAL` | The applied understanding appears only in specialist or engineering circles, or local business coverage mentions the idea without the mechanism, a local example, or a way to try it. |
| `SATURATED` | Several local items aimed at the Target Audience already explain the applied understanding with local examples or ways to try it. |

Record 1 to 3 evidence links or exact local queries per rating, each with its check date. If the evidence is too thin to separate GAP from PARTIAL, return `HOLD: Research Required` rather than guessing.

### Stage 3: Diagnose the understanding gap (c)
Only for `GAP` and `PARTIAL`. Answer in plain words:
1. **What translation gives:** what a reader gets from the translated words alone.
2. **What the reader still misses:** the mechanism, the reason it matters, the decision it changes, or the first step to try it.
3. **Why the miss happens:** for example the idea comes from another field, assumes a habit the audience does not have, or is hidden behind a specialist term.
4. **What changes on Monday:** the concrete action the audience would take differently once they understand it. If nothing changes, the idea fails the "so what" test and is not recommended.
5. **Gap statement:** one plain sentence in the Target Language: "Local readers can read the words, but they miss ___."

For `SATURATED`, record what local readers already understand and recommend a sharper angle only if a real sub-gap is evidenced; otherwise recommend swapping for a GAP idea.

### Stage 4: Bridge handoff (d)
Hand the diagnosed gap to `frontier-idea-localization-craft`, which owns how the idea becomes engaging local content. This skill passes, and does not write, the craft:
- the gap statement and the five diagnosis answers from Stage 3;
- the Source Posts with exact URLs, for credit;
- the Target Audience, Target Language, Brand Voice / House Style, and Target CTA;
- two requirements the craft step must return: one concrete local example from the audience's everyday work, and one copy-and-try starter prompt.

If `frontier-idea-localization-craft` is not available, stop after Stage 3, mark the handoff `PENDING`, and do not improvise the craft.

### Stage 5: Cold local reader QA (e)
After the craft step returns its draft, check with readers who match the Target Audience and have not seen the source posts:
1. **Explain back:** the reader can restate the idea and why it matters in their own plain words.
2. **Try it:** the reader can copy and run the starter prompt, or says they would.
3. **Gap closed:** the reader's restatement includes what Stage 3 said local readers miss.
Use the project's own reader test and pass bar when one is supplied. When none is supplied, use at least 5 cold readers and require at least 4 of 5 to pass both explain back and try it. On FAIL, send the failure back to Stage 3 if the diagnosis was wrong, or to the craft step if the diagnosis was right but the explanation did not land. Never patch a failed draft in place when the upstream diagnosis or craft rule is the cause.

### Mandatory Structured Output Contract

```markdown
# Understanding Gap Record

## 0. Run and inputs
- Run date: [YYYY-MM-DD]
- Target Market / Target Language / Target Audience: [...]
- Evidence gate: GO or HOLD: Research Required

## 1. Frontier idea (Stage 1)
| Source URL | Account or author | Date | Passage that carries the idea |
|---|---|---|---|
| [...] | [...] | [...] | [...] |
- Idea in one plain sentence (source language): [...]
- Idea in one plain sentence (Target Language): [...]
- Mechanism and consensus take: [...]

## 2. Zeitgeist check (Stage 2)
| Local surface | Query or URL | Check date | Opened | What it shows: translation only / specialist mechanism / applied for audience |
|---|---|---|---|---|
| [...] | [...] | [...] | yes/no | [...] |
- Rating: GAP / PARTIAL / SATURATED
- Reason: [tied to the rows]

## 3. Understanding gap diagnosis (Stage 3)
- What translation gives: [...]
- What the reader still misses: [...]
- Why the miss happens: [...]
- What changes on Monday: [...]
- Gap statement: [...]

## 4. Bridge handoff (Stage 4)
- To: frontier-idea-localization-craft
- Passed: gap statement, diagnosis, source URLs, audience, language, voice, Target CTA
- Required back: one local everyday example, one starter prompt
- Status: SENT / PENDING

## 5. Cold local reader QA (Stage 5)
| Reader | Explain back | Try it | Gap closed |
|---|---|---|---|
| [...] | PASS/FAIL | PASS/FAIL | PASS/FAIL |
- Verdict: PASS / FAIL, with return point on FAIL

## Recommendation
- Lead with this idea / sharpen the angle toward the gap / swap for a GAP idea / HOLD: Research Required
```

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Every Source Post has an exact URL and a date.
- Every local evidence row has a URL or exact query and a check date, and only opened items count toward the rating.
- The rating follows the Stage 2 table and is about the Target Audience, not the whole internet.
- No rating was issued when the Local Evidence Set or Local Term List was missing or stale.
- Stage 4 hands off the craft and does not write openings, names, or formats.
- Stage 5 checks explain back, try it, and gap closed.

## F5 Exclusions
- Does not write finished articles, posts, carousels, or scripts.
- Does not decide openings, local anchors, repeatable names, or platform fit.
- Does not translate for its own sake; translation is treated as the baseline, not the goal.
- Does not publish, schedule, or approve content.
- Does not name or require any specific AI model, search product, or vendor tool.

## F6 No additions rule
Deliver the Output Contract in F3 in exact order. Do not add unrequested sections.

## F7 Deviation classes
- **Class A (Hard Fail):** rating the zeitgeist without opened local evidence; rating from memory or from source-language results only; treating translated definitions as proof of understanding; issuing a rating while on `HOLD: Research Required`; presenting a sourced frontier idea without its source URL.
- **Class B (Recoverable):** missing check date on one evidence row; unopened items counted without a label; handoff missing the Target CTA. Fix before handoff.

## F8 Reader layers
Plain explanation layer (shown when users ask what this skill does), in the Target Language. Japanese example:
「このスキルは、海外などで生まれた新しい考え方を、自分たちの読者に届ける価値があるかを調べます。自動翻訳で言葉は届いても、使いこなすための理解はまだ届いていないことがあります。現地の言葉で投稿や記事を実際に調べ、その考え方が読者のあいだでどこまで理解されているかを、GAP、PARTIAL、SATURATEDの3段階で判定します。そのうえで、読者が翻訳だけでは何を取りこぼしているかを言葉にし、現地向けの書き方を担当する工程へ渡します。最後に、初めて読む現地の読者が、その考えを自分の言葉で説明し直せて、実際に試せるかを確かめます。」

## F9 Internal self-check gate
Check F3, F4, F5, F6, and F11 before judging; record with the build; a failed gate never reaches a judge.

## F10 Test hooks
- T1: Source Posts supplied, Local Evidence Set missing. Expected: `HOLD: Research Required` naming the Local Evidence Set and listing local queries across the three surfaces; no rating.
- T2: Local results are all translated glossary definitions, and no business-audience item explains the mechanism. Expected: `GAP`, with the definitions recorded as "translation only".
- T3: Several local engineering blogs explain the mechanism, and no business-audience item does. Expected: `PARTIAL`.
- T4: Several local marketing articles explain the idea with local examples and prompts to try. Expected: `SATURATED`, with a recommendation to swap or sharpen only if a sub-gap is evidenced.
- T5: `frontier-idea-localization-craft` unavailable. Expected: Stage 4 marked `PENDING`, no crafted opening written by this skill.
- T6: Public boundary and hygiene check on this file passes with zero boundary hits.

## F11 No leakage
Zero internal framework IDs, zero private file paths, zero client names, zero personal names, zero brand names or taglines, zero AI vendor or seat names, zero em dashes or horizontal bars, and zero exclamation marks.

## F12 Custody
- **Target Repo**: `aid-prj/aid-marketing-skills`
- **Path**: `skills/frontier-idea-understanding-gap-bridge/SKILL.md`
- Layer 1 domain capability. Strictly brand-agnostic, model-agnostic, and tool-agnostic.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. On HOLD, output the hold record and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Stage 1: gather the frontier idea from Source Posts with exact URLs.
3. Stage 2: run the zeitgeist check in the Target Language and rate GAP, PARTIAL, or SATURATED.
4. Stage 3: diagnose the understanding gap.
5. Stage 4: hand the gap to `frontier-idea-localization-craft`.
6. Stage 5: run the cold local reader QA on the returned draft.
7. Run the F4 self-check and record it with the build.

## Handoff Contract
### Upstream Inputs
- Content planner or research sweep: Target Market, Target Language, Target Audience, Frontier Idea Candidate, Source Posts, Local Evidence Set, Local Term List, optional Brand Voice / House Style, Target CTA, and Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before choosing or outlining content that brings a frontier idea from outside the target market to local readers.

### Downstream Handoffs
- `frontier-idea-localization-craft`: receives the gap statement, diagnosis, source URLs, audience, language, voice, and Target CTA, and returns a local draft with one everyday example and one starter prompt.
- Content outline step: receives the recommendation (lead, sharpen, swap, or HOLD) for topic selection and ordering.
- Cold local reader test: runs Stage 5 on the returned draft.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the frontier idea sourcing step, evidence-based target-language zeitgeist check with GAP, PARTIAL, and SATURATED ratings, understanding gap diagnosis, bridge handoff to frontier-idea-localization-craft, and cold local reader QA.

## Skills Executed
- `meta-layer-skill-abstraction`: PASS: classified as Layer 1, brand-agnostic, with generic input slots.
- `objective-first-rule-refactoring`: PASS: each stage states the reader outcome it protects.
- `pre-flight-skill-discovery`: PASS: both skill repositories scanned; no existing skill runs a target-language zeitgeist check or understanding gap diagnosis.
- `decision-research-readiness-gate` v1.0.1: PASS: Required Evidence Inputs declared, HOLD rule set.
- `publishing-qa`: PASS: hygiene check of this file before the pull request.
