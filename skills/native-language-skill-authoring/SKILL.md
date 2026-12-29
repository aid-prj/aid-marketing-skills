---
name: native-language-skill-authoring
version: "1.0.0"
description: "Layer 0 universal meta-process for choosing and validating the language in which a team authors, maintains, and executes reusable skill files. Runs an authoring language decision matrix (operator comprehension, domain terminology fidelity, written compactness, cross-region distribution, contributor pool, mixed-script conventions), sets native-language contract rules (ASCII keys, slugs, file names, and status tokens; rules, rubrics, and examples in the native language), requires a logged head-to-head native vs. English validation run before any language-performance advantage is claimed, and applies a quality and portability checklist with triggers for a bilingual index or translated twin. Halts with HOLD: Research Required when the target operator language or distribution scope is undefined, or when a language advantage is claimed without a head-to-head run. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic."
---

# Native-Language Skill Authoring

## F1 Header block
Skill slug: native-language-skill-authoring | Skill: Native-Language Skill Authoring | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: deciding, writing, and validating the authoring language of any reusable skill, procedure, playbook, checklist, or instruction document, in any domain and any operator language.
Scope statement: this skill produces only the Native-Language Skill Authoring Decision Record at F3. It solves one problem: teams often default to English when authoring reusable skill files, even when the operators who read, maintain, and correct those files work in another language. Authoring in the operators' native language can remove comprehension and translation effort, preserve local domain nuance, and, for high-density writing systems, express the same rules in fewer written characters. Whether any of these advantages holds for a given team, skill, and execution environment is a measured question, not an assumption. This skill chooses a candidate language with a decision matrix, sets rules for writing a clean native-language contract, requires a logged head-to-head native vs. English validation run before the language is locked, and checks quality and portability. It does not translate deliverables for end readers, does not publish or approve a skill version, and does not choose AI models or tools. Every project, brand, or domain specific enters only through explicit generic input slots: Target Operators & Native Language, Distribution Scope, Execution Environment, Existing Skill Library Conventions, Candidate Skill, Real Briefs, Scoring Rubric, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal script path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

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

If input 1 (Target Operators & Native Language) or input 2 (Distribution Scope) is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 6 or input 7 is missing when a language is about to be locked, or whenever a language-performance advantage is claimed without a logged head-to-head run, return **`HOLD: Research Required`** for the lock decision; a provisional candidate outcome may still be recorded, clearly marked provisional. Never invent operator languages, scopes, briefs, or measurements.

## F2 Source pin and evidence discipline
- Basis: native-language skill authoring standard (2026-12-29): the authoring language of a skill is chosen for the operators who maintain it and the scope it must serve, and any claimed performance advantage of one language over another is accepted only after a logged head-to-head run in the operator's own execution environment.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[MEASURED]` a result from a recorded run; `[CITED]` a published source listed in Sources; `[PROVISIONAL]` a candidate decision not yet validated; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Operator comprehension first.** A skill is maintained by people. If operators cannot read, question, and correct a rule in the language it is written in without translation effort, defects survive longer.
  2. **Written density is not spoken density.** Claims about compactness must name the unit. Information per written character, per model token, and per spoken syllable are different measures and can point in different directions. Never support a written-compactness claim with a spoken-syllable figure, and never claim that any language is highest per spoken syllable.
  3. **Characters are not tokens.** Model tokenization cost per character differs by language and by tokenizer. Fewer characters does not imply fewer tokens, lower cost, or a larger effective context. Measure both in the operator's own environment.
  4. **Corpus dependence.** Published written-density ratios vary by corpus, genre, and measure. Cite them as approximate and corpus-dependent, never as a fixed property of a language.
  5. **No advantage without a head-to-head run.** A statement that the native-language version or the English version performs better, costs less, or is understood better is accepted only with a logged head-to-head run on identical real briefs. Otherwise the claim is marked unvalidated and the lock decision returns `HOLD: Research Required`.
  6. **Machine-parsed text stays stable.** Keys, slugs, file names, and status tokens are parsed by scripts and registries; they stay ASCII regardless of the authoring language.
  7. **Model-agnostic and tool-agnostic.** Any execution environment, tokenizer, and grader the requester chooses may be used; the record never names or requires a specific AI model, vendor, or tool.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, output `HOLD: Research Required` with each gap named, and stop.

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
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
| # | Check | Pass condition |
|---|---|---|
| 1 | Evidence gate | Target Operators & Native Language and Distribution Scope supplied and confirmed; otherwise `HOLD: Research Required` with each gap named |
| 2 | Decision matrix | All six criteria scored with a reason and evidence label |
| 3 | Outcome | Exactly one of `NATIVE_ONLY`, `NATIVE_PLUS_BILINGUAL_INDEX`, `NATIVE_PLUS_TRANSLATED_TWIN`, `ENGLISH_FIRST` chosen |
| 4 | Contract rules | ASCII machine-parsed text, native-language human-read text, explicit slots, no calques, one term per concept, consistent register checked |
| 5 | Head-to-head versions | Same contract in native language and English, same slots and ASCII keys and status tokens |
| 6 | Head-to-head conditions | Identical workflow, identical real briefs, same environment, isolated runs, blind grading recorded |
| 7 | Trade-off table | Character count AND token count measured in the operator's environment, execution fidelity, and downstream CTA or rubric pass rate logged before locking |
| 8 | Unvalidated claims | Any language-performance advantage claimed without a logged head-to-head run returns `HOLD: Research Required` for the lock |
| 9 | Density discipline | Written-character, token, and spoken-syllable measures kept separate; no claim that any language is highest per spoken syllable; density ratios stated as approximate and corpus-dependent |
| 10 | Portability | Operator read-back test, terminology consistency scan, and bilingual index or translated twin triggers and sync rule applied |
| 11 | Boundary and hygiene | Zero brand names not supplied by the requester, zero vendor or model names, zero internal script paths, Brand Holotype Model written in full if mentioned, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not translate deliverables for end readers; it decides and validates the authoring language of skill files.
- Does not publish, version, or approve a skill; it proposes a decision and authored text for the maintainer and owner.
- Does not choose or recommend AI models, vendors, tokenizers, or tools.
- Does not lock an authoring language on the decision matrix alone when a language-performance advantage is claimed.
- Does not invent operator languages, scopes, briefs, or measurements.

## F6 No additions rule
Only the Native-Language Skill Authoring Decision Record at F3, in its section order. No published skill as final, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a decision while Target Operators & Native Language or Distribution Scope is missing or unconfirmed (must return `HOLD: Research Required`).
- D2: Locking an authoring language, or accepting a language-performance advantage claim, without a logged head-to-head run and measured trade-off table.
- D3: Comparing versions on different briefs, different workflows, different environments, non-isolated runs, or non-blind grading.
- D4: Reporting character counts without token counts, or assuming fewer characters means fewer tokens.
- D5: Using a spoken-syllable figure to support a written-compactness claim, or claiming a language is highest per spoken syllable.
- D6: Translating machine-parsed keys, slugs, file names, or status tokens out of ASCII.
- D7: Letting a translated twin or bilingual index drift out of version sync with the source skill.
- D8: Embedding a brand name, tagline, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Native-Language Skill Authoring Decision Record with its six sections and handoff block, ending with `Credit: Library maintainers`, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the skill maintainer. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named.

## F10 Test hooks
- T1: Target operator language missing: returns `HOLD: Research Required` and produces no outcome.
- T2: Distribution scope missing: returns `HOLD: Research Required` naming Distribution Scope.
- T3: Matrix favors `NATIVE_ONLY`, and the requester states the native version "uses fewer tokens", with no head-to-head run: the claim is marked unvalidated and the lock returns `HOLD: Research Required`.
- T4: Head-to-head run shows fewer native-language characters but more tokens, with fidelity within tolerance: the record logs both counts, locks the outcome on fidelity and downstream measures, and notes the token cost.
- T5: A native-language draft translates a status token into the native language: Stage 2 check fails and the token is restored to ASCII.
- T6: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names, the outcome tokens, and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/native-language-skill-authoring/SKILL.md`. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. If Target Operators & Native Language or Distribution Scope is missing or unconfirmed, return `HOLD: Research Required` and stop.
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

## Worked Example (brand-agnostic)
Input: a Japanese-operator customer support team wants to convert a generic English "support reply drafting" skill, v0.3.0, to Japanese. Target Operators & Native Language: six support leads, native Japanese, working English reading proficiency. Distribution Scope: the support team only, plus one regional reviewer who reads English. Candidate Skill: the English v0.3.0 skill. Execution Environment: the team's current runtime, token count measured with that runtime's own token counter. Existing Skill Library Conventions: ASCII slugs, ASCII frontmatter keys, ASCII status tokens. Real Briefs: two real support tickets from last month. Scoring Rubric and Pass Bars: required fields, tone fit, and resolution clarity; downstream pass bar at least 90% on a reader test; equivalence tolerance of 5 percentage points. Pre-registered before runs.

Illustrative result (abridged, numbers invented for illustration only):
- Stage 1: comprehension favors native; terminology fidelity favors native (local politeness levels); compactness favors native on characters, unknown on tokens; distribution neutral (one reviewer needs navigation only); contributors favor native; mixed script neutral. Candidate outcome: `NATIVE_PLUS_BILINGUAL_INDEX`, `[PROVISIONAL]`.
- Stage 2: status tokens `PASS`, `FAIL`, and `HOLD: Research Required` kept ASCII; one Japanese term fixed for "resolution"; register unified.
- Stage 3: character count lower in Japanese; token count measured in the team's environment and slightly higher in Japanese; deterministic check pass rate equal; downstream reader pass rate 9 of 10 for both. Within tolerance, so the provisional outcome is locked. The record states that fewer characters did not mean fewer tokens.
- Stage 4: read-back test found one rule restated only after translating it; rewritten. English bilingual index added for the regional reviewer, same version number.

## Sources
- Liao, H.-T., Fu, K.-w., and Hale, S. A. (2015). How much is said in a microblog? A multilingual inquiry based on Weibo and Twitter. arXiv:1506.00572. Using parallel UDHR and TED talk corpora, the authors report that 140 English characters of content correspond to about 55.71 Japanese characters (UDHR) and about 56.70 Japanese characters (TED), that is, approximately 2.5 English characters per Japanese character; the ratio differs by corpus. This is a written-character measure.
- Hale, S. A. (2017). Twitter trials 280 characters, but its success in Japan is more than a character difference. Oxford Internet Institute blog, 1 October 2017. Summarizes the TED-based result as one Japanese character approximating 2.5 English characters.
- Neubig, G., and Duh, K. (2013). How much is said in a tweet? A multilingual, information-theoretic perspective. AAAI Publications. Finds that languages with large character sets, such as Chinese and Japanese, carry more information per character in tweets.
- Coupé, C., Oh, Y. M., Dediu, D., and Pellegrino, F. (2019). Different languages, similar encoding efficiency: Comparable information rates across the human communicative niche. Science Advances 5(9): eaaw2594. Information per spoken syllable varies across 17 languages (about 4.8 to 8.0 bits per syllable) and is offset by speech rate, so information rates converge near 39 bits per second. Spoken-syllable density is a different measure from written-character density.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 authoring language decision matrix, native-language contract rules, head-to-head native vs. English validation protocol with a measured trade-off table, and quality and portability checklist.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
