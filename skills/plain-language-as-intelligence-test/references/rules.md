
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill slug: plain-language-clarity-check | Skill: Plain Language as Intelligence Test | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 0 universal meta-process (project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, tool/model-agnostic) | Scope: the wording of any claim, strategy, plan, recommendation, explanation, or deliverable text, in any domain and any language, including prose, slide and diagram labels, briefs, and memos.
Core objective: dense jargon and compressed compounds hide muddled thinking. True mastery expresses sophisticated strategy in plain, everyday words that a smart reader grasps immediately, without dumbing down the insight.
Trigger: before a claim, strategy, plan, or explanation is presented, approved, or handed to a downstream skill; whenever a reviewer says a text is hard to follow, sounds impressive but says little, or sounds dumbed down; and whenever a rewrite into plain words is requested.
Scope statement: this skill produces only the Plain Language as Intelligence Test Record at F3. It tests whether the thinking behind a text is clear enough to be said plainly, and rewrites wording so a smart reader grasps it at once while the insight stays intact. It does not change the strategy, decide what the claim should be, or approve or publish the text. When the thinking itself is unfinished, it returns the passage upstream instead of polishing it. Every project, brand, domain, or language specific enters only through explicit generic input slots: Text Under Review, Deliverable Objective / Target CTA, Target Reader, Reader Working Vocabulary, Language Pack, Upstream Thinking Record, Required Text, Brand Voice & House Style, Owner for confirmation, and Project Overlay Rules.
Authoring method: every principle below was written with the objective-first rule refactoring method, which rewrites mechanical rules as Objective, Why It Matters, Guiding Principle, and Example Implementation, and keeps mechanical wording only for true hard invariants, each labeled with why it is non-negotiable. Examples are illustrations, never quotas.
Boundary with neighboring skills (point, do not restate):
- `plain-language-framework-summary` turns one finished analysis result into a fixed plain summary for a reader who does not know the field's terms, and adds nothing to that result. This skill tests and rewrites the wording of the thinking itself, and may send unfinished thinking back upstream.
- `line-editing-ja`, `line-editing-ja-to-en`, `copy-editing`, and `humanizer` edit finished drafts for grammar, naturalness, consistency, and machine-sounding phrasing. This skill runs before or alongside them and judges whether the claim can be said plainly at all; sentence-level polish stays with those skills.
- `framework-explainer-ja`, `framework-explainer-en`, and `framework-explainer-ja-to-en` teach one framework as its source defines it, with a plain gloss at first use. This skill does not teach frameworks; it tests whether an explanation of any idea is plain and still complete.
- `clear-useful-essay` audits an essay for truth, importance, newness, and spoken language. This skill focuses on the link between plain wording and clear thinking, and on keeping the insight when wording is simplified.
- The visual copy conciseness skill decides how much copy a visual needs and prefers plain words inside visual zones. This skill supplies the plain-language judgment for any text, visual or not, and does not decide visual length, layout, or aspect ratio.
- The native-language skill authoring skill decides which language a team uses to write reusable skill files. This skill judges the plainness of wording within whatever language is used.
- The first-glance taste and craft critique asks whether every word in a rendered artifact earns its pixels. This skill asks whether each word says something the reader can grasp and whether the thinking behind it is finished.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
QC gate table:

| # | Check | Type | Pass condition |
|---|---|---|---|
| 1 | Evidence gate | Deterministic | `decision-evidence-check` run; Text Under Review, Deliverable Objective / Target CTA, Target Reader, and Owner for confirmation supplied; otherwise `HOLD: Research Required` |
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
- Does not produce the fixed plain summary of a finished analysis result; that belongs to `plain-language-framework-summary`.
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
Owner: the maintainer of the shared skill library that holds this file. Maintained at skills/plain-language-clarity-check/SKILL.md. Layer 0 universal meta-process. Strictly project-agnostic, domain-agnostic, brand-agnostic, language-agnostic, and tool/model-agnostic. New version beside old, never shorter.

## Anti-Patterns
- **Jargon fog:** stacking specialist terms and compressed compounds so the text sounds expert while the claim stays unclear.
- **Polishing fog:** rewording jargon into other jargon instead of asking whether the thinking is finished.
- **Oversimplification:** making the text easy by dropping the insight, the stakes, the conditions, or the causal logic.
- **False certainty:** a plain rewrite that states a provisional claim as settled.
- **Talking down:** plain wording that becomes casual, childish, or condescending, or that changes the register.
- **Invented concreteness:** adding specifics the source does not support to make a claim sound concrete.
- **Quota thinking:** judging plainness by sentence length or term counts instead of by whether the reader grasps the claim.
