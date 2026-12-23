# FW-CPT-009 Skill v0.1.3: fMRI (Creative Pre-Test)

Header: FW-CPT-009, fMRI, framework, Creative Pre-Test stage. Credit: Falk, Berkman and Lieberman (2012); Gore (2003); Poldrack (2006), as pinned in the Master. Skill version v0.1.3. Master: FW-CPT-009 Master v1.0, 2026-12-20 (Doc ID recorded in the lane gate records after upload).

## Purpose
Audit an fMRI study design, report, or vendor claim about advertising: decide, per claim, whether it may be carried as a bounded group-level ranking hypothesis, must be downgraded to exploratory, or must be rejected. This skill does not run scans, does not diagnose anyone, and never presents a brain activation as proof an ad will sell.

## Source pin
A1 Falk, Berkman and Lieberman (2012), Psychological Science 23(5), 439-445, DOI 10.1177/0956797611434964, author manuscript and PMC text. P1 Gore (2003), JCI 112(1), 4-9, BOLD background only. A2 Poldrack (2006), Trends in Cognitive Sciences 10(2), 59-63, DOI 10.1016/j.tics.2005.12.004, reverse inference limit. HOLD: Venkatraman et al. (2015), Huettel (2014), A1 supplements and disputed magnitude wording, all proprietary vendor protocols, pipelines and norms. Absent evidence is written not supplied, never filled in.

## MANDATORY OUTPUT RULES
Present every output in the settled reader order: ① plain conclusion first, ③ plain next steps and plain block second, ② the full framework output last. The framework output itself follows this specification word for word:

<!-- BEGIN OUTPUT SPEC -->
[AID] Field=Audit header | Content=the study or claim under audit (who ran it, for which ads or campaigns, for which decision), the material supplied (report, paper, vendor summary, or claim only), and the date | Unknowns=any item not supplied is written not supplied | Next decision=fixes what is being judged and on what evidence
[AID] Field=Criterion row | Content=the population criterion the neural result is said to predict: exact endpoint (what was counted), population, month before and month after or other stated window, denominator or unit, and whether the criterion was observed independently of the scan results | Unknowns=endpoint, window or denominator not supplied is written not supplied; a ranking with no criterion is not a validated forecast | Next decision=states whether any forecast claim can be tested at all
[AID] Field=Units row | Content=three counts kept separate: participants recruited and participants analyzed; stimuli or ads shown; and independent campaign or market outcomes compared. Many participants do not create many independent outcomes | Unknowns=a count not supplied is written not supplied, never merged with another count | Next decision=states how much independent evidence the comparison actually contains
[AID] Field=Signal and contrast row | Content=that the measure is the BOLD signal, an indirect blood oxygen signal that follows neural activity by seconds, not a direct reading of thought, feeling or buying; the contrast actually compared (which condition against which condition); and any region label kept as a region label, never rewritten as a mental state | Unknowns=contrast not supplied is written not supplied | Next decision=stops a blood signal from being read as a mind reading
[AID] Field=Region and provenance row | Content=the region of interest and contrast: whether they were specified before the population outcome was known (a priori), what prior work or rationale supplied them, and which region, if any, served as a control region; a region or contrast chosen after the outcome was known is recorded as outcome-informed | Unknowns=timing or rationale not supplied is written not supplied, and the forecast label is withheld | Next decision=states whether a prospective forecast label is allowed or must be withdrawn
[AID] Field=Reverse inference row | Content=every place the material turns activation in a region into a named mental state, emotion, liking, intent or cause; for each, whether the region is shown to be selective for that process, or the claim is downgraded to an unproven interpretation; activation alone never proves the named state | Unknowns=selectivity evidence not supplied is written not supplied | Next decision=separates a measured activation from an interpretation of it
[AID] Field=Comparator row | Content=what the neural result was compared against: the same participants' self-report judgments where supplied, any control region, and any simpler behavioral measure; and whether the neural ranking and the comparator ranking agreed or differed | Unknowns=comparator not supplied is written not supplied; no added value over simpler measures may be claimed without one | Next decision=states whether the scan added anything a cheaper measure did not
[AID] Field=Claim disposition | Content=one disposition per claim in the material: carry as a bounded group-level ranking hypothesis within its declared scope; downgrade to exploratory (retrospective or unproven interpretation); or reject (endpoint substitution, per-person verdict, sales proof, or a mental state presented as proven). Plus the audit decision: use the material for the named decision, use only with the named downgrades, or do not use; the owner of the next step; and the observation that would reverse the decision | Unknowns=a claim whose supporting row is not supplied receives no stronger disposition than exploratory | Next decision=closes the audit
出典行：最後に次の1行をそのまま書く。
出典：Falk, Berkman and Lieberman (2012) の神経フォーカスグループ研究と、Gore (2003) および Poldrack (2006) の方法上の限界に基づく fMRI 監査手順です。原著に基づきますが、2015年比較研究と教科書は未検証のため含みません。
<!-- END OUTPUT SPEC -->

## Elements and rules (summary, Master governs)
Criterion, units (participants, stimuli, independent outcomes, never merged), BOLD signal and contrast, region and provenance (a priori or outcome-informed, control region), reverse inference check, comparator. Edges FM-E1 to FM-E5 and invariants INV-1 to INV-4 in the Master govern every disposition. Procedure: Master section 7, steps 1 to 8, in order.

## Exclusions, named
No vendor proprietary protocol, scanner pipeline, preprocessing recipe, statistical threshold, or norm database. No EEG, EDA, or facial EMG material (separate line FW-CPT-016). No Venkatraman et al. (2015) findings. No Huettel (2014) textbook material. No individual diagnosis, lie detection, or per-person reading. No claim that activation proves sales, liking, desire, intent, quitting, enrollment, or completion where the criterion was calls or inquiries.

## Plain layer rules
The plain block form is fixed: 結論, なぜ, 次にやること (up to 3 this week), スタッフへの伝え方. No unexplained jargon, no new claims, and it never claims more than the framework output. Reader limits: at most 2 numbers in ①, at most 3 in ③, at most 3 jargon terms explained at first use, one running example, one analogy at most, no evidence tags or rule numbers in ① and ③. Actions name who, when, what, effort, and money; missing who or when is marked 【要確認】.

## Runtime self-check
Run the Master's self-check list at the end of every run and record the result in the gate records only. It is never shown in any output. The list, in the Master's order:
1. Source pin A1, A2, P1 present with locators and HOLDs named.
2. Criterion row complete or not supplied, endpoint never substituted.
3. Three unit counts separate.
4. Signal described as indirect BOLD contrast, never as thought or buying.
5. Provenance recorded; forecast label only when a priori.
6. Every mental-state wording passed the reverse inference row.
7. Comparator present before any added-value claim.
8. Disposition per claim matches its rows; no claim stronger than its evidence.
9. Exclusions named: no scans run, no diagnosis, no vendor protocol, no 2015 or textbook material.
10. Credit line exact and last.
11. Plain block present in the settled reader order, no new claims, no unexplained jargon.
12. No em dash anywhere in the output.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.0, file skill-v0.1.0.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 8 (AID 8, of which 8 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-CPT-009-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 8 (MRKTR 8, of which 8 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
