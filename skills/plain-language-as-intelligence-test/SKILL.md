---
name: plain-language-as-intelligence-test
version: "1.0.0"
description: "Layer 0 universal meta-process that tests whether a claim, strategy, plan, or explanation can be said in plain everyday words to a smart outsider, and rewrites dense jargon and compressed compounds into plain language without losing the insight, the stakes, or the causal logic. Treats wording the author cannot say plainly as a signal that the thinking is unfinished, and sends it back upstream. Guards against both jargon fog and oversimplification. Applies to any domain and any language through a Language Pack slot. Halts with HOLD: Research Required when required inputs are missing. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic."
---

# Plain Language as Intelligence Test

## F1 Header block
Skill slug: plain-language-as-intelligence-test | Skill: Plain Language as Intelligence Test | Skill version: v1.0.0 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, tool/model-agnostic) | Scope: the wording of any claim, strategy, plan, recommendation, explanation, or deliverable text, in any domain and any language, including prose, slide and diagram labels, briefs, and memos.
Core objective: dense jargon and compressed compounds hide muddled thinking. True mastery expresses sophisticated strategy in plain, everyday words that a smart reader grasps immediately, without dumbing down the insight.
Trigger: before a claim, strategy, plan, or explanation is presented, approved, or handed to a downstream skill; whenever a reviewer says a text is hard to follow, sounds impressive but says little, or sounds dumbed down; and whenever a rewrite into plain words is requested.
Scope statement: this skill produces only the Plain Language as Intelligence Test Record at F3. It tests whether the thinking behind a text is clear enough to be said plainly, and rewrites wording so a smart reader grasps it at once while the insight stays intact. It does not change the strategy, decide what the claim should be, or approve or publish the text. When the thinking itself is unfinished, it returns the passage upstream instead of polishing it. Every project, brand, domain, or language specific enters only through explicit generic input slots: Text Under Review, Deliverable Objective / Target CTA, Target Reader, Reader Working Vocabulary, Language Pack, Upstream Thinking Record, Required Text, Brand Voice & House Style, Owner for confirmation, and Project Overlay Rules.
Authoring method: every principle below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- `plain-language-translator` turns one finished analysis result into a fixed plain summary for a reader who does not know the field's terms, and adds nothing to that result. This skill tests and rewrites the wording of the thinking itself, and may send unfinished thinking back upstream.
- `line-editing-ja`, `line-editing-je`, `copy-editing`, and `humanizer` edit finished drafts for grammar, naturalness, consistency, and machine-sounding phrasing. This skill runs before or alongside them and judges whether the claim can be said plainly at all; sentence-level polish stays with those skills.
- `framework-explainer-ja`, `framework-explainer-en`, and `framework-explainer-je` teach one framework as its source defines it, with a plain gloss at first use. This skill does not teach frameworks; it tests whether an explanation of any idea is plain and still complete.
- `clear-useful-essay` audits an essay for truth, importance, newness, and spoken language. This skill focuses on the link between plain wording and clear thinking, and on keeping the insight when wording is simplified.
- The visual copy conciseness skill decides how much copy a visual needs and prefers plain words inside visual zones. This skill supplies the plain-language judgment for any text, visual or not, and does not decide visual length, layout, or aspect ratio.
- The native-language skill authoring skill decides which language a team uses to write reusable skill files. This skill judges the plainness of wording within whatever language is used.
- The first-glance taste and craft critique asks whether every word in a rendered artifact earns its pixels. This skill asks whether each word says something the reader can grasp and whether the thinking behind it is finished.

## Required Evidence Inputs
Before any decision output, verify that all required inputs are supplied, specific, and confirmed (gated by `decision-research-readiness-gate`):
1. **Text Under Review (required):** the full text, with its source, version or date, and the deliverable it belongs to. If missing, stop.
2. **Deliverable Objective / Target CTA (required):** the outcome the deliverable must produce for its reader or downstream system, and the action the reader should take next (Target CTA), with any upstream strategy or framework it serves. For a text with no reader action, state the intended system outcome and record Target CTA as not applicable.
3. **Target Reader (required):** who reads the text, their role and situation, and what they already know. If missing, stop, because plainness is judged from the reader's side.
4. **Reader Working Vocabulary (required, may be "none beyond everyday words"):** the specialist terms the Target Reader uses in their own daily work, supplied or confirmed by the requester. If not supplied, treat only everyday words as the reader's vocabulary and record that assumption.
5. **Language Pack (required):** the language of the text, its register convention, and its patterns of dense wording (for example compressed compounds, nominalizations, buzzwords). If no pack exists for the language, the requester supplies one or confirms an empty pack explicitly; an unconfirmed pack holds the language-specific checks.
6. **Upstream Thinking Record (required, may be "none available"):** the strategy, analysis, brief, or decision record the text is based on, used to check that a plain rewrite keeps the insight and to judge whether unclear wording reflects unfinished thinking. If none exists, the requester states "none available" explicitly.
7. **Required Text (required, may be "none"):** legally or contractually required wording, defined technical terms fixed by a standard, verbatim quotations, and names that must stay exact.
8. **Brand Voice & House Style (optional):** the register, tone, and terminology rules supplied by the requester, used only as input and never written into this skill.
9. **Owner for confirmation (required):** the role authorized to confirm the Target Reader and vocabulary, accept an upstream return, and approve the rewritten text.
10. **Project Overlay Rules (optional):** any project-specific configuration supplied by the requester, used only as input and never written into this skill.

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 9 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4, 5, 6, or 7 is not supplied and not explicitly marked as stated above, return `HOLD: Research Required` for that input. Never invent the reader's vocabulary, the upstream thinking, required wording, or owner decisions.

## F2 Source pin and evidence discipline
- Basis: plain language as intelligence test standard (2026-12-29): a claim that cannot be said in everyday words to a smart outsider is treated as unfinished thinking, and a plain rewrite is accepted only when it keeps the insight, the stakes, and the causal logic of the original.
- Evidence labels (working record only): `[SUPPLIED]` a dated document or record the requester provides; `[OWNER CONFIRMED]` a recorded decision by the Owner for confirmation; `[READER TEST]` a result from a recorded read by a person or fresh agent matching the Target Reader; `[PROVISIONAL]` a judgment not yet checked by a reader test; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Plain is judged by the reader.** A word is plain when the Target Reader understands it on first reading without decoding. A word that is plain for one reader may be jargon for another.
  2. **Plainness is a test of thinking, not only of style.** Wording that cannot be restated plainly points to a gap in the thinking, and that gap is named rather than covered.
  3. **Insight is preserved.** A rewrite keeps the claim, its conditions, its causal links, its stakes, and its certainty. Simpler words never mean a weaker or different claim.
  4. **Language-agnostic principles, language-specific packs.** The principles apply to every language. Language-specific patterns live in the Language Pack input, and the example blocks below only illustrate them.
  5. **No quotas.** This skill sets no limit on sentence length, word length, syllable count, or number of terms. Every decision is judged by whether the reader grasps the claim and the insight survives.
  6. **Model-agnostic and tool-agnostic.** Any execution environment and any reader-test method the requester chooses may be used.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->

### Stage 0: Evidence gate
Run `decision-research-readiness-gate` on the Required Evidence Inputs. On a missing or unconfirmed required input, output `HOLD: Research Required` with each gap named, as specified in Required Evidence Inputs.

### Stage 1: Claim map
1. Split the Text Under Review into passages that each carry one claim, step, or recommendation. Give each passage a local row number.
2. For each passage, write the core claim in one sentence as the author appears to intend it, and mark the insight, the causal links, the stakes, and the certainty it carries.
3. Mark every Required Text passage so it is not rewritten.

### Stage 2: Apply the five principles
Each principle states Objective, Why It Matters, Guiding Principle, and Example Implementation.

#### Principle 1. Explain-It-Plainly Test
- **Objective:** confirm that the thinking behind each core claim is clear enough to be said in everyday words to a smart outsider.
- **Why It Matters:** dense jargon and compressed compounds can make an unfinished idea sound finished. A reader who cannot restate the claim cannot act on it, and the gap reaches the Target CTA.
- **Guiding Principle:** for each core claim, try to say it in everyday words to a smart person outside the field, as if explaining it aloud. If the claim can be said plainly, record the plain statement. If it cannot, treat the thinking as unfinished: name what is unclear (the claim itself, the cause, the condition, or the consequence), and return the passage upstream to the owner of the thinking instead of polishing the wording. A plain restatement that the author cannot confirm is a question to the Owner for confirmation, not a rewrite.
- **Example Implementation:** "Drive cross-functional synergy enablement across the value chain" cannot be restated until someone says which teams should do what together, and why. The passage is returned upstream with that question.

#### Principle 2. No Dumbing Down
- **Objective:** the plain version keeps the full insight, the stakes, and the causal logic of the original.
- **Why It Matters:** simplifying can quietly remove the reason something matters, the condition under which it holds, or the link between cause and effect. The result is easy to read and says less than the original, which misleads the reader and weakens the decision.
- **Guiding Principle:** after each rewrite, compare it with the original claim and the Upstream Thinking Record. Check that the insight, the stakes, the causal links, the conditions, and the certainty are all still present. If any is lost, restore it in plain words. If the original carried uncertainty, the plain version carries the same uncertainty.
- **Example Implementation:** "Prioritize retention over acquisition because repeat buyers drive most margin" rewritten as "Focus on existing customers" loses the reason and the stakes. "Keep existing customers first, because repeat buyers bring in most of the profit" keeps them.

#### Principle 3. Jargon Only When It Is the Reader's Own Working Vocabulary
- **Objective:** specialist terms appear only where they help the Target Reader understand faster and more precisely.
- **Why It Matters:** a term the reader uses daily can be the shortest precise way to say something. The same term used for a reader who does not share it forces decoding, and a term used to sound expert hides whether the claim is clear.
- **Guiding Principle:** keep a specialist term only when it is in the Reader Working Vocabulary and it adds precision that a plain phrase would lose. Define it once, in plain words, at first use when any intended reader may not share it. Otherwise replace it with a plain phrase. Terms used only to impress are replaced.
- **Example Implementation:** for readers who work with pricing daily, "price elasticity" may stay and is defined once. For a general business reader, "how much demand changes when the price changes" is clearer.

#### Principle 4. Unpack Compressed Compounds
- **Objective:** the reader understands each phrase without unpacking stacked nouns or compressed modifiers.
- **Why It Matters:** a chain of nouns saves words for the writer but hides who does what to what, and in which order. The reader must reconstruct the relationships, and the reconstruction may be wrong.
- **Guiding Principle:** rewrite compressed compounds as verb-driven plain phrases that name the actor, the action, and the object where the claim depends on them. Keep a compound only when it is a fixed name or a term the reader uses daily.
- **Example Implementation:** "customer onboarding process optimization initiative" becomes "a plan to make it easier for new customers to get started".

#### Principle 5. Concrete Over Abstract
- **Objective:** the reader can picture what the claim means in practice.
- **Why It Matters:** abstract wording can be true and still leave the reader unsure what to do, because it names a category instead of the thing, action, or result.
- **Guiding Principle:** where an abstract noun stands for a concrete action, object, person, or result that the source supports, name that concrete thing. Do not invent specifics that the source does not support; if the concrete meaning is unknown, record it as a question upstream.
- **Example Implementation:** "Improve stakeholder alignment" becomes "Agree with the sales and product leads on one launch date", only when the source names those stakeholders and that decision.

#### Language Pack slot
The requester supplies the Language Pack for the language of the text. The blocks below are examples of packs, not rules for every language.

**Example block: Japanese.**
- Dense kanji compounds and chained Sino-Japanese nouns (漢語の連結), such as 「業務効率化推進体制構築」, are unpacked into plain native words and verbs (和語 and 動詞), such as 「仕事を早く終わらせるための体制をつくる」.
- Katakana buzzwords, such as 「アジェンダ」「コミット」「シナジー」, are replaced with plain words the reader uses, such as 「話し合うこと」「やり切ると約束する」「合わせるとより良くなること」, unless the term is the reader's own working vocabulary and adds precision.
- Keep the register neutral and consistent with the supplied Brand Voice & House Style. Plain wording does not change the register, and it does not make the text casual or condescending.

**Example block: English.**
- Nominalizations, such as "the implementation of the prioritization of initiatives", are unpacked into verbs, such as "deciding which projects to do first, and then doing them".
- Buzzwords, such as "leverage", "operationalize", and "drive alignment", are replaced with the plain action they stand for, such as "use", "put into daily use", and "get people to agree".

#### Hard invariants (labeled with why)
- **HI1. Required Text stays exact.** Legally or contractually required wording, verbatim quotations, and names fixed by a standard are never reworded. Why non-negotiable: legal, compliance, and accuracy requirement; changing them can mislead readers or breach the law or a license.
- **HI2. No change of meaning.** A plain rewrite never changes a fact, number, condition, claim, or level of certainty. Why non-negotiable: accuracy boundary; a plainer text that says something different misleads the reader and every downstream use.
- **HI3. No invented specifics.** A concrete rewrite uses only specifics supported by the Text Under Review or the Upstream Thinking Record. Why non-negotiable: accuracy boundary; invented details present guesses as facts.

### Stage 3: Reader check
Where a reader test is possible, give the rewritten text to a person or fresh agent matching the Target Reader, without the original, and record whether they can restate the core claim, the reason, and the stakes in their own words. If no reader test is possible, mark the result `[PROVISIONAL]`.

### Mandatory Structured Output Contract
```
# Plain Language as Intelligence Test Record
Text Under Review: <name, deliverable, version, date>
Deliverable Objective / Target CTA: <outcome and target action>
Target Reader: <role, situation, prior knowledge>
Reader Working Vocabulary: <terms, or none beyond everyday words>
Language Pack: <language, register, pack source, confirmed yes/no>
Evidence gate: decision-research-readiness-gate = GO | HOLD: Research Required

## 1. Before/After Rewrite Table
| # | Before | Core claim (plain) | Principle applied (P1 to P5 / HI) | After | Insight preserved? (yes / no, what) | Thinking status (clear / unfinished, returned upstream) |
|---|---|---|---|---|---|---|

## 2. Upstream Returns
| # | Passage | What is unclear (claim / cause / condition / consequence) | Question for the owner of the thinking |
|---|---|---|---|

## 3. Terms Kept
| Term | In Reader Working Vocabulary? | Precision added | Defined once at first use? |
|---|---|---|---|

## 4. Reader Check
Reader test: <who, method, date, or not run> | Restated claim, reason, stakes: yes/no | Status: [READER TEST] / [PROVISIONAL]

## 5. QC Gate
| # | Check | Result (PASS / FAIL / HOLD) | Note |
|---|---|---|---|

## Handoff
- To Owner for confirmation: <rewritten text and open questions>
- To upstream owner of the thinking: <returned passages and questions>
- To line editing or downstream skill: <rewritten text and record>
```

<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-research-readiness-gate` run; Text Under Review, Deliverable Objective / Target CTA, Target Reader, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
| 2 | Coverage | Deterministic | Every passage in the Text Under Review has a row in the Before/After Rewrite Table |
| 3 | Explain-it-plainly test | Judgment | Every core claim has a plain statement, or is returned upstream with the unclear part named |
| 4 | Insight preserved | Judgment | Every rewritten row records "Insight preserved?" as yes; any no is fixed by restoring the lost insight, stakes, causal link, condition, or certainty in plain words |
| 5 | Jargon justified | Judgment | Every kept specialist term is in the Reader Working Vocabulary, adds precision, and is defined once where any intended reader may not share it |
| 6 | Compounds unpacked | Judgment plus Language Pack | Compressed compounds that hide actor, action, or object are rewritten as verb-driven plain phrases, unless they are fixed names or reader vocabulary |
| 7 | Concrete wording | Judgment | Abstract nouns that stand for a supported concrete action, object, person, or result are made concrete; no specifics are invented (HI3) |
| 8 | Both failure modes checked | Judgment | No jargon fog remains, and no rewrite is oversimplified |
| 9 | Hard invariants | Deterministic plus judgment | Required Text unchanged (HI1), no fact, number, condition, claim, or certainty changed (HI2), no invented specifics (HI3) |
| 10 | Register | Judgment | The rewrite keeps the register set by the Language Pack and the supplied Brand Voice & House Style |
| 11 | No quotas | Deterministic | No fixed limit on sentence length, word length, or number of terms is imposed by this record |
| 12 | Boundary and hygiene | Deterministic | Zero brand or project names, zero vendor or model names, zero personal names, zero internal paths or internal IDs, zero em dashes (U+2014) or horizontal bars (U+2015) |

## F5 Exclusions
- Does not change the strategy or decide what the claim should be; unfinished thinking is returned upstream.
- Does not approve, publish, or adopt the rewritten text.
- Does not replace sentence-level line editing, grammar correction, or translation.
- Does not produce the fixed plain summary of a finished analysis result; that belongs to `plain-language-translator`.
- Does not set visual length, layout, or aspect ratio.
- Does not invent the reader's vocabulary, specifics, or owner decisions.
- Does not choose or recommend AI models, vendors, or tools.

## F6 No additions rule
Only the Plain Language as Intelligence Test Record at F3, in its section order. No approved final text, no tool recommendations, and no extra commentary sections.

## F7 Deviation classes
- D1: Producing a record while the Text Under Review, Deliverable Objective / Target CTA, Target Reader, or Owner for confirmation is missing (must return `HOLD: Research Required`).
- D2: Polishing jargon that hides unfinished thinking instead of returning the passage upstream.
- D3: Rewriting in plain words while losing the insight, the stakes, the causal logic, a condition, or the certainty.
- D4: Keeping jargon that is not the reader's working vocabulary or adds no precision, or leaving a kept term undefined for readers who may not share it.
- D5: Leaving compressed compounds that the reader must unpack.
- D6: Making wording concrete with specifics the source does not support.
- D7: Changing Required Text, or changing the register set by the Language Pack or Brand Voice & House Style.
- D8: Imposing a numeric quota on length or term count.
- D9: Embedding a brand name, project name, personal name, vendor or model name, internal path, internal ID, em dash, or horizontal bar.

## F8 Reader layers
Order: (1) 3-line plain summary (at most 2 numbers), (2) the Plain Language as Intelligence Test Record with its five sections and handoff block, (3) plain action block: conclusion / why / next steps (up to 3) / how to brief the Owner for confirmation. At most 3 specialist terms in (1) and (3), explained at first use.

## F9 Internal self-check gate
Run the F4 table before delivery. Any failed check stops delivery until fixed. A `HOLD: Research Required` output is complete only when every missing input and its source are named. A record with upstream returns may be delivered with those returns clearly stated.

## F10 Test hooks
- T1: Text Under Review missing: returns `HOLD: Research Required` and produces no rewrite.
- T2: Target Reader missing: returns `HOLD: Research Required` naming that input.
- T3: A strategy line reads "Operationalize holistic synergy across touchpoints" and no source says what it means: the passage is returned upstream with a question, not polished.
- T4: A plain rewrite drops the reason a recommendation matters: "Insight preserved?" is no, and the reason is restored in plain words.
- T5: A term is in the Reader Working Vocabulary and adds precision: it is kept and defined once at first use.
- T6: A Japanese passage chains dense kanji compounds: it is unpacked into plain words and verbs, keeping the neutral register.
- T7: A rewrite adds a customer segment the source does not name: HI3 fails.
- T8: Public boundary and hygiene check on this file passes with zero boundary hits. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, builder commentary, or working labels in reader output, except the record field names and the `HOLD: Research Required` verdict.

## F12 Custody
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/plain-language-as-intelligence-test/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Procedure
1. Collect the Required Evidence Inputs and run `decision-research-readiness-gate`. Stop on any missing input required to start.
2. Stage 1: map passages to core claims and mark Required Text.
3. Stage 2: apply Principles 1 to 5 with the Language Pack, and check the hard invariants.
4. Stage 3: run the reader check, or mark the result provisional.
5. Run the F4 self-check and hand off the record.

## Handoff Contract
### Upstream Inputs
- Requester or author: Text Under Review, Deliverable Objective / Target CTA, Target Reader, Reader Working Vocabulary, Language Pack, Upstream Thinking Record, Required Text, optional Brand Voice & House Style, Owner for confirmation, optional Project Overlay Rules.
- `decision-research-readiness-gate`: GO or `HOLD: Research Required`.
- Trigger: before a claim, strategy, plan, or explanation is presented, approved, or handed downstream, or when a reviewer flags wording as hard to follow, empty, or dumbed down.

### Downstream Handoffs
- Owner for confirmation: receives the rewritten text, upstream returns, and open questions.
- Upstream owner of the thinking: receives passages whose thinking is unfinished, with the unclear part named.
- Line editing skills such as `line-editing-ja`, `line-editing-je`, and `copy-editing`: receive the rewritten text for sentence-level polish.
- Visual copy conciseness skill: may use the plain wording from this record for labels inside visuals.
- `publishing-qa`: may confirm that a released text carries its record.

## Anti-Patterns
- **Jargon fog:** stacking specialist terms and compressed compounds so the text sounds expert while the claim stays unclear.
- **Polishing fog:** rewording jargon into other jargon instead of asking whether the thinking is finished.
- **Oversimplification:** making the text easy by dropping the insight, the stakes, the conditions, or the causal logic.
- **False certainty:** a plain rewrite that states a provisional claim as settled.
- **Talking down:** plain wording that becomes casual, childish, or condescending, or that changes the register.
- **Invented concreteness:** adding specifics the source does not support to make a claim sound concrete.
- **Quota thinking:** judging plainness by sentence length or term counts instead of by whether the reader grasps the claim.

## Worked Example (brand-agnostic)
Illustrative example only. Text Under Review: a planning memo for a quarterly marketing plan. Deliverable Objective: the leadership team understands and approves the plan. Target CTA: leaders approve the plan or name changes. Target Reader: department leaders outside marketing. Reader Working Vocabulary: none beyond everyday words. Language Pack: English. Upstream Thinking Record: the planning notes, which say that new customers from paid ads rarely buy again, while customers who came through referrals buy again often.

| # | Before | Core claim (plain) | Principle applied | After | Insight preserved? | Thinking status |
|---|---|---|---|---|---|---|
| 1 | Leverage referral-driven acquisition channels to optimize customer lifetime value realization. | Bring in more customers through referrals, because they keep buying. | P1, P4, P5 | Bring in more customers through referrals, because they keep buying, unlike customers from paid ads. | yes: reason and contrast kept | clear |
| 2 | Drive holistic cross-functional alignment enablement for go-to-market readiness. | unclear | P1 | not rewritten | not applicable | unfinished, returned upstream |
| 3 | Prioritize retention over acquisition because repeat buyers drive most margin. | Keep existing customers first, because repeat buyers bring in most of the profit. | P2, P3 | Keep existing customers first, because repeat buyers bring in most of the profit. | yes | clear |

Upstream return for row 2: what is unclear is the action and the actors. Question for the owner of the thinking: which teams need to agree on what before launch, and what happens if they do not?

Reader check: a fresh reader matching the Target Reader restates rows 1 and 3 with the reason and the contrast, so the result is recorded as `[READER TEST]`. Row 2 stays open until the owner of the thinking answers.

## Changelog
- v1.0.0 (2026-12-29): Initial release of the Layer 0 plain language as intelligence test, with five objective-first principles, a Language Pack slot with Japanese and English example blocks, and a before/after rewrite record.

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS
