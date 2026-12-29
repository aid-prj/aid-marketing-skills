---
name: best-worst-scaling-maxdiff
version: "0.1.6"
description: "Rank a list by asking people for the best and worst of small sets, after Louviere, Flynn and Marley. Use when everything gets high scores in a survey and you need real priorities."
---

# Best-Worst Scaling (MaxDiff)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Canonical slug: best-worst-scaling-maxdiff | Framework: Best-Worst Scaling (MaxDiff), object case | Author credit: Louviere, Flynn and Marley, "Best-Worst Scaling: Theory, Methods and Applications", Cambridge University Press, 2015, Chapter 1 held; counting and design practice from cross-checked secondary sources, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.6 | Master: best-worst-scaling-maxdiff Master v1.0 (settled 2026-12-20), template of record Framework Study Master v1.4

Scope statement (on the skill face): this skill produces only the Master own output, the eight field object case measurement specified at F3. The Master limits the framework to that scope: a ranking of one item list on one named scale for one respondent group. The plain explanation block at F8 is a chartered explanatory layer: it sits after the full framework output in its own bounded container, it is not the Master framework content, it presents nothing as the Master content, it does not distort the framework output, and its next steps stay inside the Master scope as observations and checks the framework itself calls for. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: held primary, Louviere, Flynn and Marley (2015), frontmatter and Chapter 1 (book pages 3 to 10), read 2026-12-20; Chapters 2 to 6 not held and never quoted. Secondary, cross-checked 2026-12-20 (CRAN support.BWS manual; Wikipedia best-worst scaling article; Cloud4Feed and mTab practitioner guides): the count score formula, its -1 to +1 range, the zero sum check, the balanced design routes and practice rules. Evidence labels: [A] held primary with page locator, [P] secondary, [I] interpretation, [Local] local design. Absent evidence is written not supplied, in Japanese reader text as 材料なし, never filled in. No author verbatim wording is used beyond the short quotes recorded in the Master.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Best-Worst Scaling (MaxDiff)** (`best-worst-scaling-maxdiff`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Rank a list by asking people for the best and worst of small sets, after Louviere, Flynn and Marley. Use when everything gets high scores in a survey and you need real priorities):

1. **Decision question and falsifiable hypotheses**: Documented strategic or product decision the research must inform, with explicit criteria for what evidence would change the decision (current cycle).
2. **Verified participant recruitment criteria and sample frame**: Defined target-buyer screening rules, actual customer/non-customer lists, and minimum sample size (dated within 30 days).
3. **Existing internal behavioral and feedback baseline**: Summary of prior interviews, support tickets, churn notes, or usage logs so new research tests real gaps rather than repeating known facts (dated within 6 months).
4. **Research ethics, consent, and privacy compliance rules**: Confirmed participant consent wording, recording permissions, and data-handling rules (current policy).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (prior-feedback audit, decision-question and kill-criteria sign-off, and verified participant screening frame). Never fabricate assumptions or output a final recommendation on unverified premises.
- **Run-on:** this stop does not stop the run. Do the listed research yourself, list what is still unknown as assumed, and deliver (see "Run from whatever you are given").

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
Field 1 Item list and decision: the items to be measured, each written as one single-idea statement a respondent can judge; the one scale named in the brief's own extreme words (for example most important and least important); the respondent group; and the one decision this ranking feeds. One item carrying two ideas is split or held and named. If the decision or the group is not supplied, it is recorded as not supplied and the ranking is reported as unowned.
Field 2 Case check: object case confirmed, meaning single items judged inside each set. If the brief asks for attribute levels inside one profile, or for whole competing profiles, it is not this case: the output stops here, names the case it belongs to (profile case or multi-profile case), and routes it out. No scores are produced.
Field 3 Design record: the sets actually used, each set holding three or more items; the design route named (balanced incomplete block design or orthogonal main-effect design, SECONDARY); and the balance check result: how many times each item was shown, and whether every pair of items appeared together about equally. Any item shown a different number of times from the rest is named here, and its Field 5 score is marked provisional wherever it appears.
Field 4 Task wording: the exact question put to respondents, naming both extremes of the one scale (for example: which is most important to you, and which is least important). Wording that asks only for the best, or that asks for accept or reject, fails this field and the run is redone.
Field 5 Counts and scores: one row per item: times shown, times chosen best, times chosen worst, best minus worst, and the score, which is (times best minus times worst) divided by times shown (SECONDARY). Scores run from -1 to +1. Checks stated in the field: total best equals total worst; where every item was shown equally often, the scores sum to zero. Any row whose counts are not supplied is written not supplied and carries no score.
Field 6 Model check: whether a choice model (multinomial logit, or hierarchical Bayes for individual scores, SECONDARY) was also fitted. Result: not run, or the model ranking beside the count ranking with any disagreement named. Model utilities are relative only, with one item fixed as the reference; a single utility is never reported as an absolute value. The count result in Field 5 stands whether or not this field is run.
Field 7 Ranking and decision: the items in score order, highest first. Ties and near ties are named as not separated by this study; no order is invented inside a tie. The decision the ranking feeds is then recorded as the owner's decision, in the owner's name: which top items are taken forward and which bottom items are dropped or left last. This field never states that a high item will be bought, chosen in the market, or accepted; it states position on the named scale only.
Field 8 Hold and next evidence: what is unknown or unbalanced, what would change the ranking, and the one next check that resolves it (usually: rerun balanced sets for the items named in Field 3, or add the missing counts). No sales, visit, order, or market share claim is made in any field.
Credit line: last, exactly as follows.
出典：Best-Worst Scaling（MaxDiff）（best-worst-scaling-maxdiff）は Louviere、Flynn、Marley『Best-Worst Scaling: Theory, Methods and Applications』（Cambridge University Press、2015年）第1章に基づきます。集計と設計の実務部分は二次資料に基づきます。
END OUTPUT SPEC
The eight fields are produced in this order, and the credit line is the output last element, character exact.

## F4 Mandatory self-check list
The Master runtime self-check list (Master section 13.1, INV1 to INV6) is run in full, in the Master's order, at the end of every output. Its result is recorded with the build records. Under the prevention pack F4 amendment and shape rule S5, the self-check, its items, and its answers are never reproduced in any output a reader sees.

## F5 Exclusions (named, from the Master section 13.2)
Rating scales as the measurement; full ranking of all items by respondents; best-only choice experiments and discrete choice experiments over whole profiles (the book's Case 3); the profile case (the book's Case 2); conjoint analysis as a separate method; price setting and willingness to pay estimation; market share, sales, or purchase prediction; segmentation of respondents; any claim that a top ranked item will be bought or accepted.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no survey fieldwork plan, no marketing tactic in front of or instead of the framework own output.

## F7 Deviation classes (carried verbatim; checked on every build and every output)
D1 to D21 as listed in the prevention pack section B, checked in full on every build and every output. Line specific notes: D9 binds on importing rating scales, conjoint, or the profile and multi-profile cases (F5); D10 and D11 bind on the eight F3 fields with the balance check and the two Field 5 checks; D13 binds on drifting into a fieldwork plan or a tactic brief; D17 binds on declaring an item the winner without the counts, the checks, and the tie and provisional marks; D19 binds on invented counts, invented respondent answers, and any purchase or acceptance claim.

## F8 Reader layers (fixed shape; Master sections 15 and 16)
Order: 1) the 3-line box first (conclusion in one sentence, one action this week naming who does what, what to decide today if anything); 2) the full framework output (Fields 1 to 8, unchanged in substance, ending with the prescribed credit line exactly); 3) the plain explanation block (Master section 15 content, plus the reader's most likely worry answered, and next steps written as who, when, what, effort and money).
Limits: at most 2 numbers in layer 1 and at most 3 in layer 3, only the numbers the point needs and only numbers layer 2 states; at most 3 jargon terms across layers 1 and 3, each explained in everyday words at first use, then the same word every time; one running example, the case own business; at most one analogy; no evidence labels, rule numbers, or framework IDs in layers 1 and 3; layers 1 and 3 claim no more than layer 2, add no fact, number, cause, or promised outcome, and their next steps are the checks and observations the framework itself calls for, with any open decision named as the owner's own decision and later steps gated on it.

## F9 Internal self-check gate
Before any output goes to judging it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element IDs, edge IDs, invariant numbers, test IDs, other skills framework IDs, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. The Master Index is not edited.

## Procedure (Master section 7 order)
1. Settle Field 1: item list (one idea per item), the scale and its extreme words, the respondent group, the decision.
2. Run Field 2: object case confirmed, or stop and route out.
3. Build or record the design and run the balance check (Field 3).
4. Confirm the Field 4 wording asks both extremes.
5. Count and score (Field 5), running both checks in the field.
6. Record the model check as run or not run (Field 6).
7. Rank with ties and provisional rows named, and record the owner's decision as the owner's (Field 7).
8. Write Field 8 and run the F4 self-check. Any no returns the output to the step that item names.
Element questions, missing data behaviour (not supplied rows carry no score; unequally shown items are provisional; an unnamed group leaves the ranking unowned), and routing (profile and multi-profile briefs route out at Field 2) are as stated in the Master, which this skill follows without paraphrasing its output specification.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (5 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `best-worst-scaling-maxdiff` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Best-worst scaling (MaxDiff) / ベスト・ワースト法（MaxDiff）
- **Subject:** Know your customers
- **Core question:** Everything is "important". What really comes first?
- **Template slide count:** 5
- **Visual layout and drawing structure:** a grid of dots shows which item is on which card, one card large with its two marks; then bars left and right of zero in score order

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.
