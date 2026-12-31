---
name: native-language-skill-authoring
version: "1.0.1"
description: "Chooses and checks the language used to write and maintain reusable skill files. Use before deciding the authoring language, or when someone claims one language performs better. Sets rules for keys, slugs, and native-language rules, and requires a logged head-to-head run before a language advantage is claimed. Holds if the operator language is undefined."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Native-Language Skill Authoring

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

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Target Operators & Native Language (required):** who reads, maintains, and corrects the skill, and the language they work in natively, with their working proficiency in any other candidate language. If the target operator language is missing or unconfirmed, stop.
2. **Distribution Scope (required):** who else must read or reuse the skill: the same language community only, additional regions or languages, external contributors, or public release. If the distribution scope is missing or unconfirmed, stop.
3. **Candidate Skill (required):** the skill to author or convert, with its current language, version, and date; or the brief for a new skill.
4. **Execution Environment (required):** the environment in which the skill will be executed, described generically (the runtime and its tokenizer or token-counting method), so character counts and token counts can be measured there. Vendor or model names are recorded only in the working record if the requester supplies them, never written into this skill.
5. **Existing Skill Library Conventions (required):** the library's rules for slugs, file names, frontmatter keys, status tokens, versioning, and any required index or registry. If none exist, the requester must state "none" explicitly.
6. **Real Briefs (required before locking a language):** 1 to 2 real, representative briefs the skill is actually used on, with their expected deliverable. Synthetic or invented briefs do not satisfy this input.
7. **Scoring Rubric and Pass Bars (required before locking a language, pre-registered):** the rubric or deterministic checks used to grade execution fidelity, the downstream target-reader CTA or rubric pass bar (generic slot, for example at least 90%, or 9 of 10, on a CTA achievement reader test), and the tolerance within which the two language versions count as equivalent.
8. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

If input 1 (Target Operators & Native Language) or input 2 (Distribution Scope) is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 6 or input 7 is missing when a language is about to be locked, or whenever a language-performance advantage is claimed without a logged head-to-head run, return **`HOLD: Research Required`** for the lock decision; a provisional candidate outcome may still be recorded, clearly marked provisional. Never invent operator languages, scopes, briefs, or measurements. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, output `HOLD: Research Required` with each gap named, and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

### Stage 1: Authoring Language Decision Matrix
Score each criterion for the candidate skill as favoring native language, favoring English, or neutral, with a one-line reason and its evidence label.

| # | Criterion | Question | Favors native language when | Favors English when |
|---|---|---|---|---|
| 1 | Local operator comprehension | Can every operator read, question, and correct each rule without translation effort? | Operators work natively in a non-English language and review skill text regularly | All operators work natively in English |
| 2 | Domain terminology fidelity | Does the domain use local terms, legal or cultural nuance, or register distinctions that lose meaning in translation? | Local terms carry distinctions that English renderings blur | Domain terms are already standardized in English across the team |
| 3 | Written compactness | Does the native writing system express the same rules in fewer characters, and does that hold in tokens? | Measured character counts are lower and measured token counts are not worse | Measured token counts are higher in the native language, or compactness does not matter |
| 4 | Cross-region distribution needs | Must operators, reviewers, or users in other languages read or reuse the skill? | Scope is one language community | Scope spans several languages or public reuse by mixed-language teams |
| 5 | Contributor pool | Who will edit and review the skill over its life? | Maintainers and reviewers share the native language | Maintainers or reviewers do not read the native language |
| 6 | Mixed-script conventions | How will code, identifiers, keys, and status tokens sit inside native-language prose? | Conventions in Stage 2 can be applied cleanly | Library conventions require English prose around code |

Decision outcomes (choose exactly one, marked `[PROVISIONAL]` until Stage 3 is logged):
- `NATIVE_ONLY`: native-language skill; scope is one language community; contributors share the language.
- `NATIVE_PLUS_BILINGUAL_INDEX`: native-language skill plus a short index (title, purpose, input and output slots, section headings, glossary) in English or another required language, for discovery and navigation by readers outside the language community.
- `NATIVE_PLUS_TRANSLATED_TWIN`: native-language skill plus a full translated version kept in sync, when distribution scope or contributors require a complete readable version in another language.
- `ENGLISH_FIRST`: English skill, when operators work natively in English, or when distribution and contributor needs outweigh local comprehension and no twin is maintainable.

The matrix proposes a candidate. It never locks the language by itself. A language-performance advantage (better comprehension, better execution, lower cost) may be claimed only after Stage 3 is logged.

### Stage 2: Native-Language Contract Rules
Apply when the outcome keeps a native-language version.
1. **Explicit slots.** Every input and output is an explicit named slot with its required or optional status, its source, and its missing-input behavior.
2. **ASCII for machine-parsed text.** Frontmatter field names and values that are identifiers, skill slugs, file and folder names, slot keys that scripts read, version strings, and status tokens (`PASS`, `FAIL`, `HOLD: Research Required`, and any other fixed verdict) stay in ASCII exactly as the library conventions define them.
3. **Native language for human-read text.** Rules, rubrics, examples, rationale, and explanations are written in the native language.
4. **No translated-English calques.** Write rules as a native speaker of the operator language would state an instruction; avoid literal renderings of English sentence patterns that read as translated text.
5. **Define each domain term once.** Give each domain term one definition at first use, optionally with the English term in parentheses when the English term is the one used in code or sources.
6. **One term per concept.** Do not alternate between synonyms or between native and English forms of the same concept.
7. **Consistent register.** Use one politeness or formality level throughout the skill.
8. **Mixed script.** Keep identifiers and code in their original ASCII form inside native-language sentences; follow the library's spacing and punctuation conventions around them.

### Stage 3: Head-to-Head Native vs. English Validation Protocol
Required before locking the authoring language, and required whenever a language-performance advantage is claimed.
1. **Two versions, one contract.** Author the same skill contract in the operators' native language and in English, with the same slots, the same ASCII keys, slugs, file names, and status tokens, and the same rules. Record both versions with version and date.
2. **Identical conditions.** Run both versions through the identical workflow or chain on identical Real Briefs (1 to 2), in the same Execution Environment, with isolated runs (each run starts fresh, with no memory of other runs or versions). Default 3 isolated runs per version per brief.
3. **Blind grading.** Shuffle and anonymize outputs, grade them against the pre-registered Scoring Rubric and deterministic checks, then unblind and tabulate.
4. **Compare and log three measures:**
   - (1) **Size:** character count AND token count of each skill version, both measured in the operator's own Execution Environment, with the counting method recorded.
   - (2) **Execution fidelity:** deterministic check pass rate and rubric score of the outputs of each version.
   - (3) **Downstream outcome:** target-reader CTA or rubric pass rate through a generic slot, for example at least 90% (9 of 10) on a CTA achievement reader test, or the project's own downstream rubric.
5. **Trade-off table.** Log the measured trade-off table (template section 4) before locking the authoring language.
6. **Decision rule.** Lock the provisional outcome from Stage 1 when the native-language version is within the pre-registered equivalence tolerance of the English version on measures (2) and (3), or better. If the native-language version is worse beyond tolerance on (2) or (3), revise the native-language contract (Stage 2 rules) and rerun, or change the outcome, and record why. Measure (1) informs cost and context planning; it never overrides a fidelity or downstream failure.
7. **Unvalidated claims.** If a language-performance advantage is claimed and no head-to-head run is logged, mark the claim unvalidated and return `HOLD: Research Required` for the lock decision.

### Stage 4: Quality and Portability Checklist
1. **Operator read-back test (zero comprehension tax).** At least one target operator reads the native-language skill cold and restates each rule, input, output, and stop condition in their own words. Any rule restated incorrectly or only after translating it is rewritten.
2. **AI execution parity test.** Covered by Stage 3: same briefs against the native and reference versions, blind-graded, plus measured character and token cost in the operator's environment.
3. **Terminology consistency scan.** List every domain term and confirm one term per concept, each defined once, consistent register, and ASCII machine-parsed text.
4. **Bilingual index trigger.** Add a bilingual index when readers outside the language community must discover, route to, or reference the skill, but do not need to execute or edit its rules.
5. **Translated twin trigger.** Add a translated twin when readers outside the language community must execute, review, or maintain the skill, or when distribution scope requires a complete version in another language.
6. **Twin sync.** Twins and indexes carry the same version number as the source skill. Every change to the source updates the twin or index in the same change, and the changelog names both. A twin whose version lags the source is marked out of sync and is not used until updated.

### Mandatory Structured Output Contract
```
# Native-Language Skill Authoring Decision Record
Candidate Skill: <slug, current language, version, date>
Target Operators & Native Language: <operators, native language, other-language proficiency>
Distribution Scope: <scope>
Execution Environment: <generic description and counting method>
Existing Skill Library Conventions: <summary, or "none">
Real Briefs: <1 to 2 briefs, source and date, or "not yet supplied">
Scoring Rubric and Pass Bars: <rubric, checks, downstream pass bar, equivalence tolerance, pre-registration date>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Authoring Language Decision Matrix
| # | Criterion | Score (native / English / neutral) | Reason | Evidence label |
|---|---|---|---|---|
Candidate outcome: NATIVE_ONLY | NATIVE_PLUS_BILINGUAL_INDEX | NATIVE_PLUS_TRANSLATED_TWIN | ENGLISH_FIRST | Status: [PROVISIONAL]

## 2. Native-Language Contract Rules Check
| # | Rule | Result (PASS / FAIL) | Fix |
|---|---|---|---|

## 3. Head-to-Head Native vs. English Validation
Versions compared: <native version, English version> | Briefs: <list> | Runs per version per brief: <n> | Blind grading: <yes/no>

## 4. Measured Trade-off Table
| Measure | Native version | English version | Difference | Within tolerance? |
|---|---|---|---|---|
| Character count (operator environment) | | | | |
| Token count (operator environment, counting method) | | | | |
| Execution fidelity: deterministic check pass rate | | | | |
| Execution fidelity: rubric score | | | | |
| Downstream target-reader CTA or rubric pass rate | | | | |

## 5. Quality and Portability Checklist
| # | Item | Result (PASS / FAIL / n/a) | Note |
|---|---|---|---|

## 6. Locked Decision
Locked outcome: <outcome> | Basis: <matrix plus trade-off table> | Unvalidated language-advantage claims: <none, or list with HOLD: Research Required>

## Handoff
- To skill maintainer for review: <authored or converted skill text, not published>
- To owner approval: <human-gate decisions>
```

Credit: Library maintainers
END OUTPUT SPEC

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, return `HOLD: Research Required` and stop. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
2. Stage 1: score the six-criterion decision matrix and choose one provisional outcome.
3. Stage 2: apply the native-language contract rules to the native-language version.
4. Stage 3: author the same contract in the native language and English; run both on identical real briefs under identical conditions with isolated runs and blind grading; log character count, token count, execution fidelity, and downstream CTA or rubric pass rate in the measured trade-off table. If Real Briefs or the rubric are missing, or a language advantage is claimed without this run, return `HOLD: Research Required` for the lock.
5. Stage 4: run the operator read-back test, terminology consistency scan, and bilingual index or translated twin triggers.
6. Lock the outcome, run the F4 self-check, and hand off the record.

## Handoff Contract
### Upstream Inputs
- Skill maintainer or requester: Target Operators & Native Language, Distribution Scope, Candidate Skill, Execution Environment, Existing Skill Library Conventions, Real Briefs, Scoring Rubric and Pass Bars, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before authoring a new skill for a team whose operators work in a non-English language, before converting an English skill to the operators' native language, or when a skill is prepared for distribution beyond its original language community.

### Downstream Handoffs
- Skill maintainer: receives the decision record and the authored or converted skill text for review; publication follows the project's own release process.
- Skill prose and determinism audit: may review the locked native-language skill for prose that only restates existing checks, in the same language.
- Downstream reader or CTA test: supplies the downstream target-reader CTA or rubric pass rate used in the trade-off table.
- Owner approval: human-gate decisions stay with the owner.
- `publishing-qa`: may confirm that a released skill carries its decision record and that any twin or index is in version sync.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic); Sources.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
