# SKILL: FW-DIA-011 TOWS Matrix v0.1.0

## F1 Header block
- Framework ID: FW-DIA-011
- Framework name: TOWS Matrix
- Author credit: 出典：The TOWS Matrix（Heinz Weihrich、1982年）の方法に基づく。
- Skill version: v0.1.3
- Master: FW-DIA-011 Master v1.0, settled 2026-12-20 (local master.md in the lane folder; Drive Doc ID owed, recorded by the coordinator's batch upload worker)

## F2 Source pin and evidence discipline
- Source pin: Heinz Weihrich, "The TOWS Matrix: A Tool for Situational Analysis", Long Range Planning, Vol. 15, No. 2, pp. 54 to 66, 1982. Held primary scan verified in the lane's source-gate.md (SHA-256 041371893f1e6a1e355d6fe79513181ea24d86cc3cd446d3c3ba8af9dcf1fd60).
- Evidence labels: [A] the pinned article; [C] the author's documented cases (Volkswagen, Figure 5, pp. 63 to 64; Winnebago, Figure 6, p. 65); [I] interpretation; [P] practitioner material; [AID] local design choices. Locators ride with the rules in the Master.
- Absent evidence is written 未確認 or "not supplied", never filled in. Figure 5's WT cell prints "OS" where the continuation uses SO; the discrepancy is preserved, never silently corrected, and is not used as a framework term.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 16)
MANDATORY OUTPUT RULES, FW-DIA-011 TOWS Matrix. Every run produces exactly these parts, in this order, for one enterprise at one stated time point:
① まず3行: (1) the conclusion in one sentence, naming the leading family in plain words; (2) one action this week, naming who does what; (3) what the reader must decide today, if anything, or "decide nothing today" stated plainly.
② Framework output, with exactly these fields, in this order:
③ Plain explanation block, with exactly these parts: 結論 (the same conclusion as ①, in plain words); なぜ (the reasons, only from the factors in ②); 次にやること (at most 3 steps for this week, each naming who, when, and what, all inside the framework's scope); スタッフへの伝え方 (2 to 3 sentences the reader can say as is); よくある心配と答え (the reader's most likely worry, in their words, answered from ② only).
1. 企業と時点: the enterprise, its assumed purpose as supplied, and the time point this matrix describes.
2. 機会（外）: the external opportunities, numbered O1, O2, and so on, each tied to a supplied fact or marked 未確認.
3. 脅威（外）: the external threats, numbered T1, T2, and so on, same evidence rule.
4. 強み（自社）: the internal strengths, numbered S1, S2, and so on, same evidence rule.
5. 弱み（自社）: the internal weaknesses, numbered W1, W2, and so on, each stated as the missing capability, same evidence rule.
6. 組み合わせ表: the four cells SO, WO, ST, WT. Each cell holds at least one strategy candidate naming its factors by number (for example O1とS2), or is marked empty with the reason.
7. 評価と選択: the leading family, the reason for choosing it, the risks considered, and which candidates were not chosen and why. The choice is never made by counting matches.
8. 時点と見直し: what is expected to change, and when this matrix is redrawn.
9. やらないこと: the exclusions from the Master's exclusion list that this run applies, stated as guidance for this case.
10. 未確認と不足: every input that was not supplied, named plainly.
Credit line, printed exactly, as the last line of every framework output: 出典：The TOWS Matrix（Heinz Weihrich、1982年）の方法に基づく。

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output; the result is recorded with the build and never printed in an output)
- INV1 外と内が混ざっていないか。機会と脅威は外のこと、強みと弱みは自社のこととして分けて書かれているか。
- INV2 4つのリスト（機会、脅威、強み、弱み）がすべてあり、各項目が渡された事実に基づくか、なければ「未確認」と書かれているか。
- INV3 戦略の候補がすべて、どの項目とどの項目の組み合わせかを番号で示しているか。
- INV4 4つの家族（SO、WO、ST、WT）をすべて検討し、候補のない家族にはその理由が書かれているか。
- INV5 候補の優劣を、組み合わせの数を数えて決めていないか。
- INV6 評価と選択が、リスト作りとは別に書かれ、選んだ理由と気を付けた危険が示されているか。
- INV7 時点が書かれ、次に見直す時期と、変わりそうな項目が示されているか。

## F5 Exclusions (named; from the Master, section 13.2)
- SWOT listing without matching (the four lists presented as the finished analysis).
- SO only advice (strengths on opportunities as the whole method).
- Counting matches, pluses, or factor totals to rank or choose strategies.
- Invented market facts, competitor figures, or customer claims presented as factors.
- Budgets, owners, schedules, or implementation plans presented as the matrix's own output (they belong to later planning steps).
- Later authors' TOWS variants, renamed cells, or added axes presented as Weihrich's method.
- Any promise that a chosen combination will succeed.

## F6 No additions rule
The skill produces only the output in F3, wrapped in the reader layers of F8. No extra sections, no hand-off briefs, no budget or implementation plan. The plain explanation block is a chartered layer: it sits in its own bounded container in the F3 order, the skill states here on its face that the block is explanatory and is not the Master's framework content, nothing in it is presented as the Master's content, it does not distort the framework output, and its next steps stay inside the framework's scope (checking factors, gathering missing facts, redrawing the matrix at the next time point), never selections or implementation plans outside that scope. Where a plain step names a decision, it names it as the reader's own decision, with later steps gated on it.

## F7 Deviation classes (carried verbatim; checked on every build and every output)
- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

## F8 Reader layers (fixed shape; Master sections 15 and 16)
Order in every output: ① まず3行 box first; ② the full framework output of F3, unchanged in substance; ③ the plain explanation block (結論, なぜ, 次にやること, スタッフへの伝え方, よくある心配と答え). Limits: at most 2 numbers in ① and at most 3 in ③; at most 3 jargon terms across ① and ③, each explained in plain words in the same sentence at first use, then the same word every time; one running example, the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels or other frameworks in ① and ③; ① and ③ never claim more than ② and keep provisional points provisional; no added fact, number, cause, or promise in ① and ③.

## F9 Internal self-check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, and the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge.

## F10 Test hooks
The Master's section 14 test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, rule numbers, other skills' framework IDs, and builder commentary never appear in reader-facing output. The runtime self-check is run on every output and recorded with the build records only; it is never printed in an output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (from the Master, section 7)
1. State the enterprise, its assumed purpose, and the time point.
2. List external opportunities and threats from supplied facts only; absent evidence is written not supplied.
3. List internal strengths and weaknesses from supplied facts only; state each weakness as the missing capability.
4. Fill the four cells. Each candidate names its factors by number. A cell with no supported candidate is marked empty with the reason.
5. Evaluate and choose: name the leading family, the reason, and the risks considered. Never rank by counting matches.
6. State the time dimension: what is expected to change, and when this matrix is redrawn.
7. Apply the exclusions and record the unknowns.
Missing input branch: if one whole list has no supplied facts, complete the other three lists, mark the affected cells as resting on not supplied evidence, and record the choice as open rather than inventing factors.

## Elements in brief (from the Master, section 3)
T and O are external; S and W are internal. A weakness is the absence of a strength, stated as the missing capability. Families: SO maxi-maxi, WO mini-maxi, ST maxi-mini, WT mini-mini.

## Changelog
- v0.1.0, 2026-12-20: built under the prevention pack (sections F and G, F4 amendment honoured: the self-check runs and is recorded in gate records only, never printed in outputs).

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-DIA-011-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 1 (AID 1, of which 1 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-DIA-011-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 1 (MRKTR 1, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
