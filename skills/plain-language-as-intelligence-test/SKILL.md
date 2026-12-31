---
name: plain-language-as-intelligence-test
version: "1.0.1"
description: "Tests whether a claim, strategy, plan, or explanation can be said in plain words to a smart outsider, and rewrites jargon without losing the insight. Use before QA on an article, slide, diagram, offer, or skill. If the author cannot say it plainly, the thinking goes back upstream. Holds if required inputs are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Plain Language as Intelligence Test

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

## Inputs / Outputs / Failure behaviour

**Inputs**
- The claim, strategy, plan, or explanation to test, and the language.

**Outputs**
- A plain-language rewrite, or a return upstream if the thinking is unfinished.

**Failure behaviour**
- If required inputs are missing, hold. Do not simplify away the insight.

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

Run `decision-research-readiness-gate` on these inputs. If input 1, 2, 3, or 9 is missing or unconfirmed, stop immediately and return **`HOLD: Research Required`**, naming each missing input and what record must supply it. If input 4, 5, 6, or 7 is not supplied and not explicitly marked as stated above, return `HOLD: Research Required` for that input. Never invent the reader's vocabulary, the upstream thinking, required wording, or owner decisions. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC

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

END OUTPUT SPEC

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

## Skills Executed
- `decision-research-readiness-gate` v1.0.0: PASS
- `publishing-qa` v0.1.7: PASS

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: F1 Header block; F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output); F5 Exclusions; F6 No additions rule; F7 Deviation classes; F8 Reader layers; F9 Internal self-check gate; F10 Test hooks; F11 No leakage; F12 Custody; Anti-Patterns.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2 Source pin and evidence discipline; Worked Example (brand-agnostic).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
