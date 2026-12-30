
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: skill-writing-language-selection | Skill: Native-Language Skill Authoring | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, tool/model-agnostic) | Scope: deciding, writing, and validating the authoring language of any reusable skill, procedure, playbook, checklist, or instruction document, in any domain and any operator language.
Scope statement: this skill produces only the Native-Language Skill Authoring Decision Record at F3. It solves one problem: teams often default to English when authoring reusable skill files, even when the operators who read, maintain, and correct those files work in another language. Authoring in the operators' native language can remove comprehension and translation effort, preserve local domain nuance, and, for high-density writing systems, express the same rules in fewer written characters. Whether any of these advantages holds for a given team, skill, and execution environment is a measured question, not an assumption. This skill chooses a candidate language with a decision matrix, sets rules for writing a clean native-language contract, requires a logged head-to-head native vs. English validation run before the language is locked, and checks quality and portability. It does not translate deliverables for end readers, does not publish or approve a skill version, and does not choose AI models or tools. Every project, brand, or domain specific enters only through explicit generic input slots: Target Operators & Native Language, Distribution Scope, Execution Environment, Existing Skill Library Conventions, Candidate Skill, Real Briefs, Scoring Rubric, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal script path. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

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
Owner: the library maintainers. Maintained in `aid-prj/aid-marketing-skills` at `skills/skill-writing-language-selection/SKILL.md`. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, and tool/model-agnostic. New version beside old, never shorter.
