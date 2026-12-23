# SKILL: FW-DIA-005 VRIO (Barney 1995) v0.1.2

## F1 Header block
FW ID: FW-DIA-005. Framework: VRIO. Author credit: Jay B. Barney, "Looking Inside for Competitive Advantage", Academy of Management Executive 9(4), 1995, pp. 49-61. Skill version: v0.1.2. Master: FW-DIA-005 Master v1.0 (settled 2026-12-20).

## F2 Source pin and evidence discipline
Pinned source: Barney 1995 as above, held through the prior AID source record for this entry (read in full, 14 PDF pages, article page locators in the Master). Evidence labels: [A] author statements in the pinned article, [C] author cases, [I] interpretation, [P] practitioner or secondary material, [AID] local design choices. Absent evidence is written "not supplied", never filled in. Barney 1991 wording and textbook tables are HOLD and never used. The mandated plain-explanation layer is a chartered addition: it sits in its own bounded container, it is explanatory and is not the Master's framework content, nothing in it is presented as the Master's content, it never distorts the framework output, and its next steps stay inside the framework scope.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)
<!-- BEGIN OUTPUT SPEC -->
Every run produces exactly one output, in this reader order: (1) the plain conclusion box first, (2) the full framework output second, (3) the plain-explanation block third. No other order, no other sections in the reader-facing output.
(1) Plain conclusion box: at most 3 lines. Line 1: the outcome for the one resource judged, in plain words. Line 2: the weakest of the four questions, in plain words. Line 3: the one next check, in plain words. No framework initials, no evidence tags, no numbers the framework output does not state.
(3) Plain-explanation block: four headed parts only, in this order: Conclusion (plain restatement of the outcome), Why (only reasons the framework output states), Next steps this week (at most 3, each an observation, a count, or a check inside the framework scope; a decision that belongs to the owner is named as the owner's, never made by the block), How to tell the staff (one short passage the owner can say aloud). No unexplained term; the four questions are written out as events, never as initials. The block claims no more than the framework output.
(2) Full framework output, fields in this order:
F1 Header: business name; the one resource or capability judged (one only); the comparator set of rival firms; the date and horizon, or "not supplied".
F2 Exclusions surfaced: what this framework will not do for this case, named early (see the exclusions list).
F3 Value judgment: Yes, No, or Unknown, with the case evidence, and the opportunity exploited or threat neutralized, or "not supplied". A resource that is not valuable is a weakness in this framework, and an environmental change can reverse a value judgment.
F4 Rareness judgment: Yes, No, or Unknown, with the case evidence on how many rivals hold the resource. Valuable but not rare gives competitive parity, never an advantage.
F5 Imitability judgment: Yes (costly to imitate), No, or Unknown, with the imitation route named (duplication or substitution) and the source of the cost named where the case supports it: unique historical conditions, causal ambiguity (numerous small decisions, invisible assets), or socially complex resources. A patent is never treated as protection by itself; outside pharmaceuticals and specialty chemicals, Barney states patents often provide little protection because disclosure can lower imitation cost.
F6 Organization judgment: Yes, No, or Unknown, with the case evidence on reporting structure, management controls, and compensation policies. Organization resources are complementary: they never generate an advantage on their own.
F7 Outcome, exactly one, from the 1995 Table 1 logic: Value No gives competitive disadvantage. Value Yes and Rareness No gives competitive parity. Value Yes, Rareness Yes, Imitability No (easy to imitate) gives temporary competitive advantage when the firm is organized to use the resource, and unexploited potential when it is not. Value Yes, Rareness Yes, Imitability Yes (costly to imitate), Organization No gives unrealized competitive potential. All four Yes gives sustained competitive advantage. Any Unknown judgment makes the outcome provisional and names the missing evidence; no outcome is upgraded past an Unknown.
F8 Weakest question and next check: the earliest question in the order Value, Rareness, Imitability, Organization whose judgment is No or Unknown and that decides the outcome, plus one next check that is an observation, a count, or an evidence check inside the framework scope. No outcome is promised.
Final element of every output, character exact: Framework: VRIO (Barney 1995). Source: Jay B. Barney, Looking Inside for Competitive Advantage, Academy of Management Executive 9(4), 1995, pp. 49-61.
<!-- END OUTPUT SPEC -->

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never printed in an output)
- INV1 One resource only is judged, the comparator set is named, and any missing header item is written as not supplied.
- INV2 The four judgments are in the order Value, Rareness, Imitability, Organization, each Yes, No, or Unknown with case evidence, never a silent Yes.
- INV3 The outcome follows the Table 1 logic exactly, and no outcome is upgraded past a No or an Unknown.
- INV4 Imitability names the route (duplication or substitution) and, where supported, the source of cost; no patent is treated as protection by itself.
- INV5 Organization is treated as complementary only; it never generates an advantage on its own.
- INV6 The plain layers claim no more than the framework output, carry no unexplained term, and name no fact, number, or cause the framework output does not state.
- INV7 The credit line is the final element, character exact, and no self-check text, evidence tag, or rule number appears in the output.

## F5 Exclusions (named; from the Master, section 13.3)
VRIN and non-substitutability as a fourth question; SWOT; Porter's Five Forces; core competence; scoring or averaging the four answers; whole-firm advantage verdicts; investment, pricing, or marketing tactic recommendations; textbook lookup tables presented as the 1995 article.

## F6 No additions rule
The skill produces only the section 2S output. No extra sections, no hand-offs, no tactic or execution brief in front of the framework output. The only addition is the chartered plain layer inside section 2S itself.

## F7 Deviation classes
D1 to D21 from the prevention pack are checked on every build, in particular D9 (excluded imports), D10 and D11 (required fields and evidence states), D17 (no settled claim without evidence), D19 (no invented facts), D7 (credit line exact), D21 (no apparatus leakage).

## F8 Reader layers (fixed shape, Master section 16 order)
First the plain conclusion box, second the full framework output, third the plain-explanation block. The plain layers claim no more than the framework output.

## F9 Internal self-check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and the result is recorded with the build. A failed or unrun gate never reaches a judge.

## F10 Test hooks
The Master section 14 test pack runs against this skill unchanged; the pack is never copied into an output.

## F11 No leakage
Internal tags, rule numbers, other framework IDs, and builder commentary never appear in reader-facing output.

## F12 Custody
Every change is a new version saved as a new Doc beside the old; the Master Index is not edited.

## Procedure (how a run works)
1. Name the one resource or capability and the comparator set. Anything missing is not supplied, and the affected judgment will be Unknown.
2. Judge Value against the environment facts in the case: what opportunity it exploits or threat it neutralizes.
3. Judge Rareness against the named rivals only.
4. Judge Imitability: name duplication and substitution routes, then the source of any cost (unique history, causal ambiguity, social complexity). Apply the patent caution.
5. Judge Organization on reporting structure, controls, and compensation, as complementary only.
(Note: all four judgments must be completed with Yes, No, or Unknown and evidence, even if an earlier judgment is No).
6. Read the outcome from Table 1 exactly, name the weakest question, and set one in-scope next check.
7. Write the plain layers last, from the finished framework output, claiming no more than it states.
8. Run the F4 self-check and record it with the build, never in the output.

## Elements in brief (full treatment in the Master, section 3)
Value (pp. 50-51), Rareness (p. 52), Imitability (pp. 52-56, patent rule p. 55), Organization (pp. 56-60), outcomes Table 1 (p. 60).

## Conflicts register
VRIN versus VRIO: kept separate on the Master's face; this skill runs VRIO only. Later textbook tables: secondary only, never a rule source.

## Changelog
- v0.1.0, 2026-12-20: built under the prevention pack from Master v1.0.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.1) differs from the settled version it amends (v0.1.0, file skill-gemini-cure1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 2, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-DIA-005-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.2) differs from the version it reverts (v0.1.1, file skill-v0.1.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
