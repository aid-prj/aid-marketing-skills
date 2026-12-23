# MT-001 Skill v1.3: Evidence / inference / hypothesis rules (AID)

Header block: FW ID MT-001. Framework name: Evidence / inference / hypothesis rules. Author credit, exact form: Method: Evidence, inference and hypothesis rules, from the Research Protocol in the installed Marketer (references/originals/kikaku/02_Research_Protocol.md), Methods Index TT-01. Skill version v1.3. Master: MT-001 Master v1.1, settled 2026-12-20 (Master Doc ID recorded in the lane record after upload; the local Master is master.md in the MT-001 work folder).

## Source pin
Pinned source: references/originals/kikaku/02_Research_Protocol.md in the installed Marketer, Evidence discipline section, plus Methods Index row TT-01 (spreadsheet [internal record]). Evidence labels used in the framework output only: Observed, Inference, Hypothesis, Unknown. Absent evidence is written as Unknown or as not supplied, never filled in.

## What this skill does
Given a proposed plan and the facts its proposer supplies, it sorts every material claim into Observed, Inference, Hypothesis, or Unknown, tests the ACTION to MECHANISM to RESULT chain arrow by arrow, names the weak links in order, turns them into evidence questions, and sets a recommendation status that matches the support held.

## Rules
1. An Observed claim names its source type. A claim whose support cannot be named is not Observed.
2. An Inference names the evidence it is reasoned from. If no evidence can be named, the claim is a Hypothesis.
3. A Hypothesis or an Unknown never carries a spending or commitment decision on its own.
4. A maker's own claim supports only what the maker says. One person's words support only that person. Neither supports how customers in general behave.
5. Questions come from weak links only, one per weak link, in order, and only where the answer could change the recommendation.
6. Research or checking that can settle a question from records or sources already available comes before asking anyone.
7. No outcome is promised. No number, quotation, customer voice, result, or competitor fact is invented.

MANDATORY OUTPUT RULES (verbatim from the Master, section 16)
Every run produces exactly these parts, in this order, and no other parts.
Part 1, the 3-line box (reader layer): three lines only. Line 1, the decision or conclusion for this case, in plain words, at the same certainty as Part 2. Line 2, one action this week, naming who does what. Line 3, what the reader decides today, or the words: today, nothing new is decided.
Part 2, the framework output: exactly these fields, in this order.
Field 1, Decision in question: one sentence naming the decision this run informs.
Field 2, Chain: the proposed ACTION, then MECHANISM, then RESULT, written as three separate lines. Under each arrow, one line: what must be true for this arrow to hold.
Field 3, Claim ledger: every material claim in the case and in the proposed plan, one row per claim, with four entries per row: the claim; its class, exactly one of Observed, Inference, Hypothesis, or Unknown; the basis, and for an Observed claim the source type; and what evidence would change or settle the claim. A claim with no basis is Unknown, never Observed.
Field 4, Weak links: the arrows and claims whose uncertainty would most change the recommendation, in order, each with the reason it is weak.
Field 5, Evidence to get next: one question per weak link, in weak-link order. A question is listed only when its answer could change the recommendation. For each question, state whether it can be settled from records or sources the reader already has, or must be asked, and of whom.
Field 6, Recommendation status: exactly one of Proceed, Proceed only if, or Hold, followed by the ledger rows it rests on and the evidence that would change it. No outcome is promised.
Field 7, What this method says not to do here: the exclusions from the Master's section 5 that apply to this case, named as guidance for this case.
Credit line, printed once at the end of Part 2, exactly: Method: Evidence, inference and hypothesis rules, from the Research Protocol in the installed Marketer (references/originals/kikaku/02_Research_Protocol.md), Methods Index TT-01.
Part 3, the plain-explanation block (reader layer): five headed parts in this order, with these Japanese headings: 結論. なぜ. 次にやること, at most 3 steps, each an observation, a check, or an evidence-gathering step this method itself calls for, naming who, when, and what. スタッフへの伝え方. よくある心配と答え, the reader's most likely worry in the reader's words, and the answer. This block is explanatory only. It is not the framework's own content, and it claims nothing Part 2 does not state.

## Exclusions, named
The following are kept out of every run, with the Master's reason:
1. Recency rules and sensitivity ranges (a separate index method, TT-03): this method classifies support; it sets no freshness window and no numeric range.
2. Probability or Bayesian updating (TT-03 material): the source for this method gives classes, not probabilities; no percentage confidence is attached to a claim.
3. The one-page memo form and its delivery rules (a separate index method, TT-25): this skill's output form is the specification above, only.
4. Vendor case studies as causal proof: the source allows them only as directional material, never as proof that a plan will work here.
5. Any tactic, advertisement draft, posting plan, or execution brief: this skill tests a plan's support and orders the checking; it does not produce the plan's execution material.
6. Frameworks and taxonomies other than the four classes and the three-part chain above: none is imported.

## No additions rule
The skill produces only the output in the MANDATORY OUTPUT RULES above. No extra sections, no handoffs inside the output, no tactic or execution brief in front of or behind the framework output. The plain-explanation block (Part 3) is a chartered layer: it sits in its own bounded part after the framework output, last in the reader order set by the Master, it is labelled explanatory, nothing in it is presented as the framework's own content, it does not distort or replace the framework output, and its next steps are only the observations, checks, and evidence-gathering steps this method itself calls for.

Runtime self-check (run at the end of every run; the result is recorded with the build records and is never printed in an output):
1. Every material claim carries exactly one class: Observed, Inference, Hypothesis, or Unknown.
2. Every Observed claim names its source type.
3. No Hypothesis or Unknown is stated anywhere as a settled fact.
4. Each arrow of the chain states what must be true for it to hold.
5. Weak links are named, in order, and every evidence question comes from a weak link.
6. The recommendation status names the evidence that would change it.
7. No number, quotation, customer voice, result, or competitor fact appears that the case did not supply.
8. No excluded move from section 5 of the Master appears in the run.

## Internal gate before judging
Before any output goes to judging, it is checked against the output specification, the self-check list, the exclusions, the no additions rule, and the reader-layer rules, and the result is recorded with the build. A failed or unrun gate never reaches a judge.

Fix note, 2026-12-21 (governing reader order pass): this version follows MT-001 Master v1.1. Its reader order statements are aligned to the governing reader order (box first, full framework output second, plain block last); the previous version stated the superseded sequence (box, plain block, framework output), as did the previous Master. Only reader order statements, version strings, and this note differ from the previous version. The previous version is preserved beside this file, unedited.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v1.2) differs from the settled version it amends (v1.1, file skill-v1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 0, of which 0 are [AID] labels; Japanese name 1). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/MT-001-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v1.3) differs from the version it reverts (v1.2, file skill-v1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 0 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
