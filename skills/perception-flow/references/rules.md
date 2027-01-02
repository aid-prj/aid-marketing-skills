## Working pictures in chat

For any draft, this takes precedence over every no-mark, no-sheet and completed-output rule below. Preserve each field. Mark supported estimates 推定 or Estimate with grounds in the decision notes. Mark missing evidence 未確認 or Unknown, including unknown scope and measurements. Never estimate a capability, result, permission or measurement. An unknown cell holds the affected conclusion, never the picture. Keep final print, reader tests, approval and release separate.

Run `python3 template/render_sheet.py run.json out.png --chat` in the skill directory with the original schema and current creation date. Use a fresh output path. Keep the template folder, the model's preflight scripts and the repository's `scripts/render_model_chat.py`, `scripts/render_chat_sheet.py` and optional Canvas backend together. The working layout preserves the visible labels and the original checks on structure and controls. Overflow or backend failure selects a full reading view. For a narrow screen use `--mobile` instead of `--chat`. Reopen the saved PNG, check every field and credit, display the bytes, then embed the actual image in a separate paragraph. Keep the print check pending until the strict command with no chat flags passes on verified values. An image never grants approval.


> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

**Sheet theme.** Follow the [theme rules](../../../templates/theme.md) for colors, fonts and style. Show the reason beside the sheet. Only neutral grayscale and system type may fill gaps. Do not transfer slide styling to logos. The optional top-level `theme` is rendering metadata, never an additional content field. Worked examples demonstrate the method only and supply no answers.

## Click first

[The first requirement: it clicks](click.md) comes before every rule in this file. Run it before the F4 self-check and the F9 gate. A flow that does not click is not complete and is not shown, however the other checks read.

## F1 Header block

- FW ID: perception-flow
- Framework name: Perception Flow® Model （パーセプションフロー・モデル)
- Author credit: 音部大輔 (Daisuke Otobe), Coup Marketing Company
- Skill version: 0.3.7 (2026-12-30, run-specific theme). Previous: 0.2.24 (2026-12-29; both sequence coverage alternatives require a designed-stage hit; template v1.4 unchanged). Previous: 0.2.23 (2026-12-29; 4-state rubric, calibrated per-box floors, sequence coverage, panel schema v2 with moves_when; template v1.4 unchanged). Previous: 0.2.22 (2026-12-29; do not use a fix count as the main proof; show the discovery the reader made because of the order of asking; pass bar stays at least 8 of 10; template v1.4 unchanged). Previous: 0.2.21 (2026-12-29; one box starts one transition and is not required to prove a result always happens; writing pattern for each skeptic type; shorten wording rather than drop a final 。; judging follows the locked next perception, including its hedges; pass bar stays at least 8 of 10; template v1.4 unchanged). Previous: 0.2.20 (2026-12-29; fixed reader panel and judging rubric for the read-aloud test, shared by the maker pretest and the non-maker review; template v1.4 unchanged). Previous: 0.2.19 (2026-12-29; stimulus anatomy: visible before state, in-box outcome signal, self-contained referents, cross-industry recognition, and the shareable thing itself at later stages; template v1.4 unchanged). Previous: 0.2.18 (2026-12-29; stimuli are the concrete thing the reader meets, gated by the ten-persona read-aloud test; template v1.4 unchanged). Previous: 0.2.17 (2026-12-28; carried the self-contained Design Specification block into SKILL.md with former palette and structural color roles (superseded), Sheet Legibility Gate Sheet Legibility Gate, aid_design_standards v1.2 reference, and terminal PNG image gate reference; template v1.4 unchanged). Previous: 0.2.12 (2026-12-28; named Step 9, Reality check, added after the flow is drafted and its sheet drawn and before any downstream step consumes the flow; template v1.4 unchanged). Previous: 0.2.11 (2026-12-28; heading correction in template-spec.md from v1.3 to v1.4, no other change; template v1.4 unchanged). Earlier: 0.2.10 (2026-12-27 20:23 JST; owner correction: reduced top-right 枠外 box font size to Sheet Legibility Gate A4 floor - field values 8.5 pt, sub-labels 7.0 pt - shrinking 枠外 box from 524 x 103 pt to 468 x 90.5 pt; template v1.4; all 8 枠外 fields and 59 sheet fields preserved)

- The current version is the one in the front matter of SKILL.md; the line above is the history up to 0.2.24.
- Master: perception-flow Master v1.2 (reader-order patch, 2026-12-20; local file master-v120.md in this line's work folder; on Master v1.1, rebuilt 2026-12-20, local file master-v110.md). The v1.0 Master of record stands at Doc ID not public; v1.1 and v1.2 are local at the time of this build.
- Job of this skill: take one brand, a defined target, and one marketing objective, and produce its perception-flow plan in the output specification of F3: the objective in marketing-role units, the eight state records 1 to 8, the seven stimulus records ① to ⑦, the terminal State 8 advocacy contract, and the claim trail, followed by the reader layers of F8.
- Locked sheet: `template/perception-flow-sheet.html`, template v1.5 (Perception Flow Model v5.0 verified, book pp. 166-167, 177-178), specified in `template-spec.md`. Its use is fixed in Section T.

## COMPLETION CONDITION (read this first)

This skill exists to produce one thing: the filled Perception Flow sheet, as an image. A run is complete only when that image exists as a PNG file, was drawn by the locked template, has every field filled, and has been opened and checked against the records (Section T).

The delivered sheet is a finished sheet (v0.2.7, Section T9): it states finished values and carries no 実際／設計／未確認 mark, no legend of those marks, and no 未確認, （案）, （仮説） or 未判定.

The text records of F3 are the working record. Under UX-LIB-01 Dual-Mode Output, inside multi-stage chains and text-only runtimes a clean, copy-pasteable Japanese Markdown Perception Flow summary completes the run cleanly; when explicitly requested or at final chain exit in a rendering-capable runtime, render and visually verify the locked PNG sheet.

Downstream release (v0.2.12): the sheet delivery above is unchanged, and after it the named Step 9 reality check runs. No downstream step consumes the flow until the reality check record exists.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

| Field | Type | Allowed unknowns | Dependencies | Next decision |
| --- | --- | --- | --- | --- |
| [B1] Objective/scope （枠外） | the book's frame-outside fields: brand name (ID/ver.), campaign name (period), strategy; purpose, area, target population, learning purpose; the objective in marketing-role units | missing decisive objective/scope blocks release | business goal and evidence | sets plan |
| [B1] Eight state records 1 to 8 | state name, behavior （行動 1. to 8.), perception ((a). to (h).), evidence/KPI and owner/uncertainty per state | Not assessed allowed;no invented state fact | consumer understanding | defines change endpoints |
| [B1] Seven stimulus records ① to ⑦ | from/to states, perception change (letter to letter), between-state stimulus, media/carrier, KPI ((i). to (vii).) and owner | unsupported mechanism remains conditional | adjacent state difference | sets intervention/check |
| [Local] Terminal State 8 advocacy | what,to whom,why,when/where/opportunity,actual behavior,channel,KPI evidence and owner | no blank terminal fields;unknown explicit | repeat/experience/motivation evidence | defines endpoint |
| [Local] Claim/revision trail | source/date/scope,uncertainty,reversal and dependent IDs | no unsupported current claim | all records | handoff |




| Example | Objective/scope | Eight state records 1 to 8 | Seven stimulus records ① to ⑦ | Terminal State 8 advocacy | Claim/revision trail |
| --- | --- | --- | --- | --- | --- |
| [Local] Blank template | author does not say: supply,Not assessed or hold | author does not say: supply,Not assessed or hold | author does not say: supply,Not assessed or hold | author does not say: supply,Not assessed or hold | author does not say: supply,Not assessed or hold |




| Example | Value |
| --- | --- |
| [Local] Author worked output in full | The book's chapter 1 carries the author's own worked history (the Ariel recovery; the Fabreeze launch, with 図表1-1, the early form's sixteen perceptions (a) to (p) and fifteen stimuli ① to ⑮), read in full (B1, chapter 1; read record kindle-read-2026-12-20.md). It is not in this section's record form, and no standard-form output is invented from it. This standardized output remains a project record discipline built on the book's form; source gaps and absent cells are explicit. |
| [Local] Constructed minimal valid | Constructed Alder refill plan:target uses a competitor and has no reason to change. Objective and current evidence are explicit;purchase/trial/satisfaction/advocacy expectations and all untested fields remain conditional. Investigate the actual benefit/recognition delta before choosing a delivery channel;do not invent conversion. |
| [Local] Constructed full valid | Constructed same teaching design:pin objective,target,period and learning purpose;map states 1 to 8 behavior and supported/desired perceptions separately. Specify stimulus ① to ⑦ deltas with a concrete message/experience,delivery rationale and measured check. Design purchase,trial and satisfaction anchors before filling the middle;keep actual use performance and expectations consistent. Terminal State 8 must define recommendation content,recipient,motive,occasion/channel,evidence/KPI,owner and uncertainty. No stimulus ⑧ or after-terminal stimulus;recipient effects require a separate journey/version. |
| [Local] Constructed polished-invalid | Constructed:eight stage names plus an ad-platform column prove change;all exposure metrics are labeled perceptions;append a stimulus ⑧ after 発信 with no recipient/motive/behavior/KPI evidence.; failure: Chosen-media-first reasoning,missing stimulus/change definitions,proxy measurement and undefined terminal endpoint violate E1 to E16 and the standard-form contract. |




| Item | Value |
| --- | --- |
| [Local] Decision trail | Compact output links each claim to source/locator/date/scope/uncertainty;keep reasoning and rejected alternatives separate. Candidate ideas identify what would have to be true. Not assessed fields receive no score. |




| State row | State name | Behavior required （行動） | Perception required （パーセプション） | Next stimulus | Between-state stimulus purpose | Evidence/KPI contract | Owner | Missing/conflict | Attribution |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 現状/current situation | actual current alternative/use/workaround | current interpretation,needs/barriers | ① | recognize relevant problem/opportunity | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 2 | 課題認知/problem recognition | recognize the issue the consumer wants solved （課題の認知）;not brand awareness | the issue is recognized as one's own and as solvable;not mere exposure or brand awareness | ② | recognize personally relevant improvement | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 3 | 興味/interest | search for and investigate the solution | benefit,relevance,doubts,confirmation and purchase justification | ③ | resolve specific choice/cost/risk doubt;the purchase trigger is prepared in this stage | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 4 | 購入/purchase | actual transaction/commitment as explicitly defined,not intention;the purchase follows the trigger prepared at the 興味 stage | why choice justified and what to expect | ④ | enable a real first trial contact with the product or service | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 5 | 第一印象/first impression | actual first contact with and trial of the product or service | what the trial shows against the expectation the earlier stages set | ⑤ | recognize real benefit versus expectation | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 6 | 使用体験/usage experience | actual experience/satisfaction response | the trial and use experience exceeds the expectation set by the strongest stimulus (B1,§2-2 state descriptions) | ⑥ | recognize relevant continued-use/repeat value | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 7 | 愛着/attachment | actual repeat under stated voluntary/constraint context;repeat only on felt satisfaction in the brand experience (B1,§2-2) | continued value and actual choice interpretation;not proof of advocacy | ⑦ | recognize truthful reason and opportunity to recommend | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form （図表2-6・§2-2);the record discipline is this project's |
| 8 | 発信/terminal advocacy | actual voluntary recommendation and dissemination by a highly satisfied user under the project's endpoint definition | specific recommendation meaning/reason;negative or absent speech not relabeled success | not applicable: terminal,no ⑧ | not applicable: no after-terminal stimulus | actual state evidence;construct,metric,unit/denominator,sample/window,method/source,target if justified;delivery versus recognition/action separate;actual values Not assessed until supplied | required responsible role/person;assign or mark Not assessed | ask/branch,no invented state success | Book standard form (terminal state 発信）;the endpoint completeness contract is this project's rule |




| Stimulus | From | To | Perception change | Stimulus | Media/carrier | KPI/check | Owner | Boundary |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ① | State 1 現状 (perception (a)) | State 2 課題認知 (perception (b)) | recognize relevant problem/opportunity | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (i) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ② | State 2 課題認知 (perception (b)) | State 3 興味 (perception (c)) | recognize personally relevant improvement | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (ii) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ③ | State 3 興味 (perception (c)) | State 4 購入 (perception (d)) | resolve specific choice/cost/risk doubt | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (iii) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ④ | State 4 購入 (perception (d)) | State 5 第一印象 (perception (e)) | form the first-trial impression of the product or service | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (iv) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ⑤ | State 5 第一印象 (perception (e)) | State 6 使用体験 (perception (f)) | recognize real benefit versus expectation | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (v) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ⑥ | State 6 使用体験 (perception (f)) | State 7 愛着 (perception (g)) | recognize relevant continued-use/repeat value | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (vi) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied |
| ⑦ | State 7 愛着 (perception (g)) | State 8 発信 (perception (h)) | recognize truthful reason and opportunity to recommend | specific truthful message/experience required for delta;actual design/evidence Not assessed | choose after stimulus requirements using verified target/context access;unknown explicit | KPI numeral (vii) in the figure;construct,metric,unit/denominator,sample/window,method/source,target if justified and measurement owner;no exposure-as-cognition shortcut | responsible delivery/measurement role to assign;Not assessed if unverified | adjacent states only;multiple components may form one scoped bundle;no new state implied;last stimulus in the standard form |




| Terminal contract ID | Behavior | Content | Recipient | Motive | Opportunity/trigger | Context/time | Channel | KPI | Evidence | Owner | Reversal | Outgoing transition/stimulus | Recipient effect | Attribution |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Local] State 8-END | actual recommendation/dissemination （発信）;define voluntary advocacy;retain negative/absent observed speech | what truthful benefit/experience communicated;observed or desired distinction | to whom/relevant audience;unknown explicit | why actor communicates;actual evidence or labeled hypothesis | what/when makes recommendation possible;not invented event | occasion,window,place/social situation/eligibility | advocate-to-recipient expression channel;not a new after-terminal stimulus | actual advocacy construct/metric,unit/denominator,sample/window,method/source,target if justified;repeat/delivery alone insufficient | claim/source/locator/date/scope/confidence;unknowns Not assessed | responsible endpoint evidence/revision role;assign or Not assessed | observation invalidating claimed advocacy,motive or opportunity | not applicable: terminal,no ⑧,no after-terminal stimulus | separate recipient journey/version if required;not automatically appended. The book records that 発信 (posts and word of mouth by highly satisfied users) becomes other consumers' stimuli (B1,§2-2);those effects are scoped in the recipients' own flow,not appended here | the library endpoint completeness rule applied to the book's terminal state 発信；not claimed verbatim Otobe template |

## F4 Mandatory self-check list (verbatim from the Master, section 13.1; run at the end of every output)

The contrastive worked pair and the five checks below are the Master's runtime self-check, carried in full, in the Master's order (Master v1.1: the worked pair and checks B1 and B2 rebuilt onto the book's standard form). The five checks are run at the end of every output; the result is recorded with the build (F9), never printed inside a reader-facing output.

| Example | Input | Correct application | Plausible incorrect application | Exact broken rule/edge and changed outcome | Exposure boundary |
| --- | --- | --- | --- | --- | --- |
| [Local] Constructed comparable input | Constructed museum membership plan adopts eight states ending in a member's recommendation;only target/objective and current evidence are known. | Define 8 state and 7 adjacent stimulus contracts conditionally;terminal recommendation includes content,recipient,motive,occasion/channel,KPI,evidence/owner;outgoing terminal stimulus explicitly N/A. | Add a stimulus ⑧ after 発信 and invent a recipient reaction as a ninth state. | E11/E12/standard form:bad plan changes scope and leaves endpoint contract unsupported;repair to 7 stimuli and keep recipient journey separate. | Teaching/runtime pair only;never use pair or variants as unseen dev smoke/fidelity or scored items. Copy this pair and five checks into eventual compact SKILL.md. |

| Check | Inspect | Yes earns | No/unknown action | Basis | Evidence status |
| --- | --- | --- | --- | --- | --- |
| [Local] B1 | Attribution/version | book standard form distinct from variant counts and from S1's 2020 labels | repair false author attribution | Part0,E13 | Safeguard only,not independent fidelity/performance proof. |
| [Local] B2 | Topology | states 1 to 8 and stimuli ① to ⑦ only,adjacent mappings,no ⑧ | repair or separately scope/version changed graph | E11 | Safeguard only,not independent fidelity/performance proof. |
| [Local] B3 | Delta/stimulus/carrier | recognition change,experience/message and delivery distinct | ask/rewrite before release | E2,E4,E5 | Safeguard only,not independent fidelity/performance proof. |
| [Local] B4 | Terminal advocacy | all endpoint fields defined or Not assessed;outgoing stimulus N/A | hold incomplete endpoint;never add stimulus | E10,E12 | Safeguard only,not independent fidelity/performance proof. |
| [Local] B5 | Evidence/metrics | source/scope and construct-valid checks,no inferred ROI or unassessed score | withdraw unsupported claim/add evidence need | E6,INV7 | Safeguard only,not independent fidelity/performance proof. |

## F5 Exclusions (named)

- MT-017 (Extended Perception Flow): a different framework. Its material is never imported into this line, in any form.
- Consumer Decision Journey as the output frame: routed away in the Master (section 1); used only where the job is category-level consideration dynamics, which is not this skill's job.
- A descriptive customer-journey map as the output form: this skill designs a future recognition pathway; it does not deliver a diary of observed past touchpoints.
- AIDMA and AISAS stage sets as the topology: the display topology is the book's standard form of F3, and the author's recorded variants are acknowledged, never replaced by another model's stages.
- The unread parts of the 2021 book 『The Art of Marketing マーケティングの技法』 (chapter 2 outside §2-2, chapters 3 to 6, the columns, the closing pages): HOLD. No claim, quote, or locator from an unread part may appear; the read parts are bounded by the Master section 0 B1 paragraph.
- The MarkeZine 39797 continuation: not retrieved. Nothing rests on it.
- ROI, conversion, or efficacy claims drawn from source illustrations or from the Unipos report: the illustrations are not controlled effects and the ratios are unverified (Master sections 5 and 13.2).
- A ninth state, a stimulus ⑧, or any stimulus after the terminal state: forbidden by the F3 specification.
- The book's standard form presented as a universal prescription for every project, or S1's 2020 labels or a variant count presented as the standard form: forbidden (Master section 0; self-check B1).

## F6 No additions rule

The skill produces only the outputs in F3. No extra sections, no hand-offs, no tactic or execution brief in front of the framework's own output, no media plan beyond the carrier fields the specification itself carries.

The sheet of Section T is not an addition. It is F3 in its designed form: the same fields, on the standard form. It holds no field that F3 does not hold.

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

## F8 Reader layers (fixed shape; Master template section 16)

Every output is delivered in three layers, in this order for a non-marketer reader:
① まず3行 box first: the conclusion in one sentence; one action this week (who does what); what to decide today, if anything.
② The full framework output: exactly the F3 specification, unchanged in substance, headed as the part for those who want to check and for experts.
③ Plain-explanation block: built from the Master's section 15 (15a-15g in the candidate's lettering: one-sentence summary, the question it answers, the analogy and where it stops, plain-word substitutions, common misunderstandings, the small-shop example, how to explain it to staff or a boss), plus よくある心配と答え (the reader's most likely worry, in their words, answered), and 次にやること written as who, when, what, effort and money.
Limits that bind ① and ③: numbers at most 2 in ① and at most 3 in ③, only those the point needs; at most 3 jargon terms, each explained in everyday words at first use and then the same word every time; one running example from the reader's own business; one analogy at most; no evidence tags, rule numbers, version labels, other frameworks, or hand-off fields; ① and ③ never claim more than ②; the reader's own numbers are never questioned in ① or ③. Actions follow 16d: who, when, what, effort and money; the first action uses only what the reader already has; what is not in the evidence is marked.

How layer ② is delivered (v0.2.6): layer ② is the filled sheet image of Section T. The F3 records behind it stay in the working record, whole and unshortened, and are handed over when someone asks to check them. The order ① ② ③ does not change.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6 and F8, and against the read-aloud test with `scripts/check_stimulus_read_aloud.py`, item by item, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate's record lives with the build record, never inside the reader-facing output.
- Dual-mode terminal output gate (UX-LIB-01): default output inside multi-stage chains and text-only runtimes is a clean, copy-pasteable Japanese Markdown memo/table ready for corporate ringi or slides; an optional PNG visual summary card is rendered and visually verified (readable text, zero clipping/overlap, clear contrast, brand colours or neutral greys) when explicitly requested by the user or at final chain exit in a rendering-capable runtime. Never abort a text-only run because PNG rendering is unavailable.
- Locked sheet gate (v0.2.6): the PNG was drawn by the locked template of Section T, unchanged, and passed all checks of T5 (seven, and the eighth added in v0.2.7). A picture of the same content drawn any other way fails this gate.

## F10 Test hooks

The Master's section 14 test pack runs against this skill unchanged. The pack itself is not copied into this skill. The pack's planted errors (Master 14.3) are the reviewer's material, never the builder's.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, evidence labels, and builder commentary never appear in reader-facing output, except where the F3 specification itself prescribes a field inside ② (the state and stimulus tables carry their attribution column by design).

## F12 Custody

Every change is a new version saved as a new Doc beside the old; a new version is never shorter than the version it replaces. Custody floor for this skill: 9,506 bytes, the candidate runtime v0.1-dev extract (Master Part 13 with 13.1) that this first compiled version replaces as the runtime of record. The Master Index is not edited.

## Section T. The locked sheet (added in v0.2.6)

### T1. What it is

The book's standard form （標準型， 図表2-6) as one landscape page: the 枠外 block at the top right, over the eight states 1 現状 to 8 発信, with the seven stimuli ① to ⑦ set between them, and the terminal State 8 contract in a band along the bottom. Layout, field names, order, colours, type sizes and the credit line are fixed inside the template file. A run fills the fields and decides nothing else about the page.

### T2. The files

| File | What it is |
| --- | --- |
| `template/perception-flow-sheet.html` | the locked template. It draws the sheet itself and needs nothing from the internet |
| `template/render_sheet.py` | puts the run's data in, draws the sheet, saves the PNG |
| `template/sheet-data.example.json` | a blank data shape. Fill it from this run and add the optional top-level `theme` |
| `template/blank_ja.png`, `template/blank_en.png` | the empty sheet, for someone who wants to fill it by hand |
| `template/example_ja.png` | the example, drawn |
| `template-spec.md` | every measure, field and rule of the page |

### T3. How to fill it

The three PNG files named in T2 are not in this repository. For an empty sheet, open the template with no data; for the drawn example, run `render_sheet.py` on `sheet-data.example.json`.

1. Finish the F3 records first, through step 7 of the Procedure. The sheet is filled from them and never the other way round.
2. Write the data file in the shape of T4. Every field is filled.
3. Draw it: `python3 template/render_sheet.py run.json PerceptionFlow_<brand>_<YYYY-MM-DD>.png`. Without Python: put the data in place of `null` in the template's data block, open the file in a browser, press the save button.
4. If the template answers with a list of faults, mend the data and draw again. It saves no picture while one fault stands. Never touch the template to make a fault go away.
5. Open the PNG and run the checks of T5 (seven, and the eighth added in v0.2.7).

### T4. The fields

```json
{"lang":"ja","date":"YYYY-MM-DD",
 "frame":{"brand":"","campaign":"","strategy":"","area":"","purpose":"","objective":"","target":"","learning":""},
 "states":[{"behavior":"","perception":""}],
 "stimuli":[{"stimulus":"","kpi":"","base":"","window":"","media":""}],
 "end":{"content":"","recipient":"","motive":"","occasion":"","behavior":"","channel":"","kpi":"","evidence":"","owner":""}}
```

`states` holds exactly 8 entries, `stimuli` exactly 7. The lengths are for Japanese, in full-width characters, and are a guide: the template measures the real width and has the last word.

| Field | What goes in | About |
| --- | --- | --- |
| `lang` | `ja` or `en`. It sets the printed names on the page; the language of the page is the reader's | |
| `frame.brand` | brand name （ID／版) | 28 |
| `frame.campaign` | campaign name （period) | 28 |
| `frame.strategy` | the strategy the plan rests on | 28 |
| `frame.area` | area | 28 |
| `frame.purpose` | who changes, from what to what | 52 |
| `frame.objective` | the objective in marketing-role units: people, counts, usage. Never a revenue figure alone | 52 |
| `frame.target` | target population, by its situation | 52 |
| `frame.learning` | learning purpose: what the plan wants to find out | 52 |
| `states[].behavior` | 行動 1. to 8., what the person does | 29 |
| `states[].perception` | パーセプション (a). to (h)., what the person thinks, in words the person would say. Not the seller's explanation, not a stage name, nothing the person cannot know yet | 46 |
| `states[].mark` | Removed from the sheet data in v0.2.7 (Section T9). The template refuses a `mark` field. In v0.2.6 this field held `実際` measured or observed, `設計` what the plan wants to happen, or `未確認` not known, with state 1 never `設計` (in English `Actual`, `Design`, `Not assessed`). That distinction stays in the F3 working record only |
| `stimuli[].stimulus` | ① to ⑦, a present-tense statement about the person's work that the person can check as true or false (supported by a line, sourced figure or artifact where useful), in the person's own words, tested as in [references/writing-stimuli.md](../references/writing-stimuli.md). A description of a kind of stimulus or a channel name alone is refused | 42 |
| `stimuli[].kpi` | (i). to (vii)., what is counted, with its unit | 26 |
| `stimuli[].base`, `stimuli[].window` | 分母 （out of whom) and 期間 （over what period) | 12 each |
| `stimuli[].media` | media／carrier, chosen after the stimulus | 18 |
| `end.*` | Removed from the delivered sheet in v0.2.9 / template v1.3 (AQ2; 59 fields on sheet). The eight State 8 advocacy contract items stay required in the F3 working record only. | Working record only |

Rules for the words:

- "The person's work" in the `stimuli[].stimulus` line means the moment of work or life in which this offer matters to the target.

- The sheet says the same as the records, in fewer words. No new claim, no new number, no softened doubt. A condition that the records hold (not built yet, a guess, no measurement) is said on the sheet too, in short. [v0.2.7: for the delivered sheet, Section T9 overrides only the last sentence of this line, where a condition would be said as a mark. The rest of this line stands.]
- Unknown is written `未確認` (`Not assessed` in English), in the field where it belongs. An empty field is refused, a guess in its place is a failed run. [v0.2.7: for the delivered sheet, Section T9 overrides this line. It still governs the working record.]
- `frame.brand`, `frame.purpose`, `frame.objective` and `frame.target` decide the plan. If one of them is unknown there is no sheet: hold the run and ask (F3, first row).
- A KPI on the sheet names what is counted, out of whom and over what period. How it is measured, the source, the owner and any target stay in the F3 record, which keeps the full KPI cell pattern.
- Too long means: say it shorter. The template never shrinks the type and never cuts a word by itself.

### T5. The eight checks, on the PNG itself

1. The file exists, opens, and is 3508 x 2480 pixels.
2. The 枠外 block stands at the top right with all eight fields filled.
3. Eight states and seven stimuli are there, each stimulus between its two states, and none after 発信.
4. Updated in v0.2.9 (AQ2): no 発信の中身 band, no band footnote, and no top-left colour key stand on the delivered sheet; all 59 remaining places are filled (the eight State 8 advocacy items stay in the F3 working record).
5. Every field says what its record says. Read them one by one against the records.
6. Nothing is cut, laid over something else or unreadable, and the colors and font match this run’s theme, with emphasis reserved for stimuli.
7. The credit line at the foot is whole.
8. Added in v0.2.7: no 実際／設計／未確認 label, no legend of those marks, and no 未確認, （案）, （仮説） or 未判定 anywhere on the sheet (Section T9).

One no means: mend the data, draw again, check again. The result is recorded with the build and never shown to the reader.

### T6. When it cannot be drawn

If the template file cannot be rendered in a text-only runtime, deliver the checked copy-pasteable Japanese Markdown Perception Flow summary cleanly in Default Mode (UX-LIB-01) and note that PNG rendering was skipped; if a deciding field is missing, record the assumption in the Assumption Ledger and flag it for Owner confirmation.

### T7. What is the book's and what is not

The eight states, the seven stimuli between them, the frame-outside fields and the numbering 1. to 8., (a). to (h)., ① to ⑦ and (i). to (vii). are the standard form's. The band 発信の中身, the marks 実際／設計／未確認, the colours, the measures and the short prompts on the empty sheet are this project's, and the sheet itself says so for the band. Never present them as the author's. [v0.2.7: the marks 実際／設計／未確認 named here are no longer on the sheet (Section T9).] [v0.2.9 (AQ2): the band 発信の中身, its footnote, and the top-left colour key are removed from the delivered sheet; the eight State 8 advocacy items stay in the F3 working record.]

### T8. Changing the template

A run never changes it. A change is a new template version with a new skill version. Template v1.5 (skill v0.3.0, verified against Perception Flow Model v5.0, book pp. 166-167, 177-178) has the SHA-256 `5e0d34da37ea621f76c341ceb71f103cafa90a6b42c1f261a138f46b6f5f97a2`. Template v1.4 (skill v0.2.10) had the SHA-256 `0d02b251d5f4d062a785b025bc469c54042fdc5f3d6bad9798bf60c394e122e3`. Template v1.2 (skill v0.2.8) had the SHA-256 `af914b4d922a3136222598614ae41341ab04fa84e24ebde2d17ff7d915ef8a9e` and is kept unchanged in its own archive. Template v1.1 (skill v0.2.7) had the SHA-256 `d8dbb84752c4e7e3b2cecb08eadf2b8de6c7fd22fe064d7f939942dd4c53da79` and is kept unchanged in its own archive. Template v1.0 (skill v0.2.6) had the SHA-256 `0c32a261b5cdd149b32b53bd90dfe5dbefe18aa3f8c74ae3b3c3387c4e7b715f` and is kept unchanged in its own archive. If the file does not match, use the right file before drawing anything.

Current template (runtime theme, 2026-12-30): v1.8 (skill v0.3.7), SHA-256 `5251b79190f26549223be2bc1ef9e5a69cdae787c3bf5f0ff25f11e6301f062f`. It supersedes the v1.5 file as the locked sheet; words, fields and layout order are unchanged (`template-spec.md` Section 8).

### T9. The delivered sheet carries finished values only (added in v0.2.7, 27 December 2026)

The owner's ruling of 27 December 2026: no disclaimers on the Perception Flow sheet. A delivered sheet states finished values, never the state of the maker's knowledge. This section governs the delivered sheet: the PNG drawn by the locked template, and every delivered copy of it. It is a marks fix at the template and output layer only. The locked layout, the colours, the credit lines and the framework content are unchanged.

1. No mark system on the delivered sheet. No 実際／設計／未確認 label in the perception cells, and no legend explaining those marks at the top left. In v0.2.9 / template v1.3 (AQ2), the colour key at the top left, the 発信の中身 band, and its footnote are also removed from the delivered sheet.
2. No 未確認, 設計 or 実際 label, （案）, （仮説） or 未判定 anywhere on the delivered sheet, in any cell, header or footnote. Not assessed is not written on the sheet either.
3. Where a run does not know a value, the sheet is not stamped with that fact. The run either establishes the value from the work itself, or the field carries the plan's actual working value: a period is a period, an owner is an owner, written with no mark after it. If a value genuinely cannot be set, the run stops, draws no sheet, and reports the gap in its working record. It does not ship a sheet marked 未確認.
3a. Working-value guard (added in v0.2.8, 2026-12-27): where a delivered sheet uses a plan's working value, the internal working record still records explicitly that the value is not established.
4. The marks may live in the run's internal working record, where the F3 records, the Procedure and the record patterns keep actual and design apart and say what is not known. They never reach the delivered sheet.
5. The sheet data carries no `mark` field. Template v1.4 (from v1.1/v1.2/v1.3) refuses a `mark` field and refuses an `end` block and refuses any value that carries one of these marks, and saves no picture while one stands.
6. Check 8 of T5 is run on the PNG itself: look over every cell, the head and the foot for any of these marks.

Rule 5 record, lines that conflict with this section and are left as written, scoped to the working record:
- T4, the line "Unknown is written `未確認`": overridden for the delivered sheet by this section.
- T4, the line "The sheet says the same as the records": overridden for the delivered sheet only where a condition would be said on the sheet as a mark.
- T7, which names the marks 実際／設計／未確認 among this project's choices: those marks are no longer on the sheet.
- F3 (Not assessed allowed), Procedure step 3 (a state with no evidence is Not assessed), the Runtime record patterns (marked explicitly unknown), the Solo-Owner Minimum Intake and the Unverified & Honesty Gate (「未確認」と明記), and rendering rule 3 of the terminal section (mark unconfirmed points clearly): these govern the working record. From v0.2.7 none of them puts a mark on the delivered sheet.

## Runtime record patterns (enforcement templates)

These three patterns bind the prose records the Procedure produces. They state, as release-blocking field requirements, what F3's specification already contracts; a record that misses a required field, or leaves a component blank instead of explicitly unknown, is a failed record and the output is not released (F9 gate).

1. State-record pattern (every state 1 to 8, no exceptions): each record carries, in order, its 行動 number (1. to 8.) and パーセプション letter ((a) to (h)), 行動 (behavior), 認識 (perception, actual versus design-target marked), 証拠/KPI (evidence/KPI), 担当 (owner), and 不明・不確実性 where any exists. The 証拠/KPI field is required on every state record, the 興味 record included (the v0.1.0 defect site, under its old ID S2): where the state has a check, name it; where no check exists yet, write 証拠/KPI＝Not assessed explicitly, with what will indirectly show movement if that is the design. State 8's evidence sits in the terminal record's 証拠 field, which is likewise required and never blank.
2. Stimulus KPI cell pattern (every stimulus ① to ⑦): the KPI/check cell names its figure numeral ((i) to (vii)), construct, metric and unit, and then each of 分母 (denominator), 窓 (sample/window) and 測り方・出どころ (method/source), plus a target only if justified. Every component is either stated from the case or the plan's own design, or marked explicitly unknown (Not assessed / 未確認） in the cell itself; a cell naming only construct, metric and unit fails. Where the whole KPI is Not assessed, the cell says so including its components: KPI＝Not assessed（分母・窓・測り方も含め未定）. The measurement owner is the record's 担当.
3. Closing trail pattern (every output): the claim/revision trail closes with, in order, the source statement, the run date, the per-claim scope with dependent IDs (each claim group named with the records it rests on: the case sheet, the state and stimulus records by ID, the terminal record), the uncertainty handling, and the reversal observation. A trail without a date, or with only a collective source statement and no per-claim scope, fails.

## Elements (summary; the Master's section 3 is the record)

EL1 objectives and scope （目的）; EL2 behavior/action （行動）; EL3 perception/recognition （認識／パーセプション）; EL4 perceptual stimulus （知覚刺激）; EL5 media/carrier （メディア／媒体）; EL6 KPI/checks (KPI). The book's standard-form display （図表2-6): the 枠外 frame (brand, campaign, strategy; purpose, area, target population, learning purpose) over eight states, 1 現状， 2 課題認知， 3 興味， 4 購入， 5 第一印象， 6 使用体験， 7 愛着， 8 発信 (terminal advocacy, with feedback loop h -> ①-⑦へ, book pp. 166-167, 177-178), with stimuli ① to ⑦ between adjacent states only.

## Step 9. Reality check (named step, added in v0.2.12, 2026-12-28)

**Where it sits.** After the flow is drafted and its locked sheet is drawn (Procedure steps 1 to 8), and before any downstream step consumes the flow. Downstream steps include Stage 3 of the Brand-to-Copy Chain (`tagline`, this skill), which reads stimulus ① and the benefit proposal, and any plan, content or copy step that takes the state or stimulus records. No downstream step consumes a Perception Flow whose reality check record is missing.

**Why it is here.** Owner's standing conditional, 2026-12-28: "if it works and we get a better result, put it into the skill and chain." The first run (the library Perception Flow reality check, 2026-12-28) worked: 17 claims were extracted verbatim from the library's own Perception Flow run, and the check independently reproduced the flow's own weakest seam. Observed behaviour covered the front end (State 1 friction, State 3 doubts) and stopped at the flow's middle (the three-way comparison, the dry run, judging output against the deliverable it replaces), which stayed assumption throughout. The non-maker check of that run counted 2 claims fully confirmed, 4 partly confirmed, 11 with no signal found and 0 contradicted, and recommended folding the check in with the six changes below. Changes 1 to 3 are conditions: without them the check does not enter the skill, because a gate whose counts flatter is worse than no gate.

**What the step produces.** A reality check record, kept with the run's working record. It is never the deliverable, it never changes the locked sheet, and none of its verdicts or marks appears on the delivered sheet (Section T9).

### 9.1 Inputs

1. The run record: the F3 working records (eight state records, seven stimulus records, the terminal State 8 contract, the reader layers ① and ③).
2. The aligned sheet: the run's filled sheet image. When it is held, it is included among the checked artifacts, and any cell whose wording differs from the run record is checked in the sheet's wording. When it is not held, the record states that gap on its face ("aligned sheet NOT HELD; checked from the run record only") instead of silently working from the run record.
3. The Rakko keyword ledger of record. Search figures are reused from the ledger, never re-measured. The record names the ledger it used, with its title, ID and date. If no ledger of record is held, the record says so and gives no search figure.
4. Live public surfaces where first-person behaviour would leave a trace (for example X, note, Q&A sites, Threads), searched in the language of the target.

### 9.2 Extract the claims

List every distinct behavioral statement in the flow, quoted verbatim, with its flow step (state, stimulus, or reader layer). One row per distinct statement; where a later stimulus repeats the same behaviour as a state record, list the repetition inside the same row. Mark each claim as an actual-state claim or a design-target claim, as the run record marks it. A design-target claim is checked for whether the behaviour it assumes is observed anywhere, not for whether the target has been reached.

### 9.3 Split claims into parts

Before searching, split each claim into its parts wherever the claim joins separable behaviours or perceptions (for example a surrounding-work part and a contract-renewal part). Each part gets its own verdict. A claim with a confirmed part and an unconfirmed part is recorded as two verdicts, never flattened into one EXISTS.

### 9.4 Search and record

For each part, record where the signal would live, what was found with URLs and dates, and the verdict. Vendor and promotional posts are not evidence of customer behaviour; practitioner posts that sell their own builds are proxies at most and are labelled as proxies.

### 9.5 Verdicts

Each part gets exactly one verdict:

| Verdict | When it applies |
| --- | --- |
| `EXISTS` | First-person or otherwise direct signals show the behaviour or perception. If the verdict rests on one source, mark it `single-source` in the table and count it as single-source in the summary. |
| `WEAKENED BY SECONDARY EVIDENCE` | First-person signals support the part, but secondary evidence (surveys, reports, aggregate figures) weakens it. It sits between `EXISTS` and `NO SIGNAL FOUND` and is counted separately. It is not `CONTRADICTED`. |
| `NO SIGNAL FOUND` | No trace was found on the named surfaces. This means no trace was found, not that the behaviour does not happen. |
| `CONTRADICTED` | Found evidence points the other way on the part itself. |
| `UNTESTABLE AT THIS STAGE` | The behaviour cannot exist yet, for example pre-launch product behaviour such as recommending a product that has not launched. Record the reason. It is marked, not hunted, and excluded from the `NO SIGNAL FOUND` count. |

### 9.6 Stimulus ① copy check against the ledger's short forms

Crafted situation phrases measure near zero in the ledger (in the ledger of record, 2 of 505 crafted need phrases returned any volume). As part of this step, the wording of stimulus ① and of any copy read off it is checked against the ledger's short forms: look up the short keyword forms of the situation stimulus ① names, record their volumes from the ledger, and record whether the stimulus ① wording matches a short form that carries volume or a crafted phrase that measures near zero. The finding is written in the reality check record for the downstream copy step. It does not rewrite the sheet.

### 9.7 Summary, counted in parts

The summary counts parts, not claims. It states:

- parts checked;
- `EXISTS`, with the number of those marked `single-source` stated beside it;
- `WEAKENED BY SECONDARY EVIDENCE`;
- `NO SIGNAL FOUND`, not counting untestable parts;
- `CONTRADICTED`;
- `UNTESTABLE AT THIS STAGE`, with reasons;
- the aligned sheet status (held and checked, or NOT HELD with the gap stated);
- the ledger named;
- the stimulus ① short-form finding;
- the weakest seam: the stretch of the flow that stands on assumption.

### 9.8 Record pattern

| # | Claim (quoted from the flow) | Part | Flow step | Where the signal would live | What was found, with URLs | Verdict |
| --- | --- | --- | --- | --- | --- | --- |

One row per part. The verdict cell carries `single-source` where it applies, and the reason where the verdict is `UNTESTABLE AT THIS STAGE`.

### 9.9 Gate

The step is complete when the reality check record exists, every part has one verdict, the summary counts parts, and the input status (aligned sheet, ledger) is stated. The check does not block the sheet delivery, and it does not by itself change the flow. It does block downstream use: a downstream step that finds no reality check record for the flow it is about to consume stops and sends the flow back to this step. Where the record shows a weakest seam, the downstream step reads it before using the flow.

## Canonical Living-Doc Exit Save and Delta-Update Contract

- **Exit save (`pfm-lock.md`):** Save the locked Perception Flow Model sheet to `pfm-lock.md` in the user's persistent workspace, project knowledge, project files, shared drive, or agent memory.
- **Load -> Detect Delta -> Versioned Update:** Before writing, load the existing `pfm-lock.md` when present. When new relevant input arrives, detect the delta against the loaded `pfm-lock.md`, write or propose a dated versioned update stating what changed, why, and the effective date, and preserve prior decision history rather than silently overwriting.

Upstream-change cascade rule: when `pfm-lock.md` changes, show the user the existing dependent canonical outputs (`content-type-optimizer`, `monthly-marketing-calendar`, and `social-execution-packet-spec`), redo what [the decision register](../../../docs/decision-register.md) lists as out of date, top down, and mark every one not yet redone `STALE (upstream pfm-lock.md changed YYYY-MM-DD)`.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 個人事業主や小規模店舗から「SNSや広告を出しても来店につながらない」といった口頭相談を受けた場合、8段階の設計に入る前に次の4点だけを短い1往復で集める。欠けている項目は「未確認（not supplied）」と明記して進める：
1. 対象商品・サービスと今回の目的（増やしたい行動を1つ：初回予約、リピート来店など）。
2. いま狙う相手（具体的な生活場面と今の状態）。
3. 現状で一番途切れていると感じる場面（知られていない、興味はあるが来ない、1回きりで終わる等）。
4. 手元にある事実（来店数、レビュー、常連の声など。調査がなければ「未確認」と明記）。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 個人オーナーが8段階すべての意識調査や確認指標データを持っていることは稀である。未測定のパーセプションや確認指標の数値を推測で作らず「未確認（not supplied）」と明記し、刺激①〜⑦の設計は仮説として提示したうえで、今週中に常連・新規3〜5人へ聞ける短い確認質問で締める。

---

## Amendment 2026-12-26 (Batch 1B solo-owner usability & fault fix: v0.2.4)
Bumped title and header to v0.2.4, removed dead cross-reference to a missing method ID not present in the Drive library, replaced untranslated 確認指標 acronyms on Japanese lines with plain Japanese (確認指標), and added a 4-question Solo-Owner Minimum Intake plus an Unverified & Honesty Gate. All Master F3 rules, exclusions, and earlier amendment notes are preserved untouched.

---

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `perception-flow` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the brand palette (else neutral greys) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Design Specification (Self-Contained; Certification Gate)

This self-contained design specification governs every visual deliverable (framework sheet, HTML plan, visual-summary card, or slide PNG) produced by this skill so that the run's design confirmation point can be certified from the pack alone without external lookup.

- **Palette (from the brand, 2026-12-30):**
  - Ground / background: `bg`
  - Foreground / primary text, borders, and data marks: `ink`
  - Accent: the brand's (reserved strictly for the core answer or key finding; at most 1 semantic region per figure)
  - Structural roles (framework sheets only): `rule` (rules and frames, never text), `soft_fill`, `secondary_label` (small labels), `accent_tint` (fill with the accent’s meaning, never text)
- **Sheet Legibility Gate (replaces the 390px mobile viewport test for framework sheets):**
  - Inspect rendered framework sheets at 100% A4 print scale or full-width desktop (never under a 390px phone test).
  - Minimum type sizes: **A4** `8.5pt` fields, `8pt` KPI, `7pt` sub-labels, `6.5pt` footer; **16:9** `13pt` body, `11pt` labels/hints, `10pt` credit.
  - Zero clipping, zero text overflow, zero overlapping elements.
- **Typography and Design Standards:**
  - Governed by `aid_design_standards` (`v1.2`, Drive ID `not public`). Japanese outputs require Japanese-capable `font` rendering.
- **Terminal Image Gate:**
  - Governed by the Completion Condition and Dual-Mode Terminal Output rule above, using the locked sheet `template/perception-flow-sheet.html` (template v1.5, SHA-256 `5e0d34da37ea621f76c341ceb71f103cafa90a6b42c1f261a138f46b6f5f97a2`).
  - Current locked sheet: template v1.8, SHA-256 `5251b79190f26549223be2bc1ef9e5a69cdae787c3bf5f0ff25f11e6301f062f` (design only; supersedes the v1.5 file named above).


## Perception Flow Model v5.0 Rules (v0.3.0; book pp. 166-298)

Apply the [five build steps](build.md) to the working record. Assemble the finished sheet in state order only after drafting all eight perceptions and then their observable actions. Keep the third-party walkthrough and the sales/profit owner's dated decision separate. The combined field `third_party_or_executive_review` does not establish both. Record missing checks and continue with a draft. Do not mark an unperformed check as passed.

Full bibliographic entry and page map live in [sources.md](sources.md).

### 1. Canonical v5.0 eight-state split (book pp. 166-167, 177-178)
- **Objective:** Keep every stage name aligned to the exact consumer perception work that stage performs, especially post-purchase experience and habit formation.
- The canonical v5.0 standard form has eight states: **1 現状 (Current state) -> 2 課題認知 (Problem recognition) -> 3 興味 (Interest) -> 4 購入 (Purchase) -> 5 第一印象 (First impression) -> 6 使用体験 (Usage experience) -> 7 愛着 (Attachment) -> 8 発信 (Advocacy)**, with seven stimuli (`①` to `⑦`) and the advocacy feedback loop (`h -> ①-⑦へ`).
- Compared with the 2021 edition, `認知 -> 課題認知`, `試用 -> 第一印象`, `満足 -> 使用体験`, and `再購入 -> 愛着`. Do not use the superseded 2021 labels in a v5.0 record unless explicitly documented as a legacy variant. The default check, `--show`, and the dispatch quality gate reject those labels with `LEGACY_LABELS_UNDECLARED`. To keep an older record, set `"legacy_variant": true` in the record or its sheet; that declaration covers the paired record and sheet. An older version number alone is not a declaration.

### 2. Elevator Model and target exclusion (book pp. 172-174)
- **Objective:** Protect brand meaning and marketing return on investment by designing backward from Attachment (【愛着】) rather than maximizing raw upper-stage inflow.
- Every v5.0 flow must record `target_exclusion`: an explicit statement of **who to avoid acquiring** at upper stages because they are likely to be dissatisfied after purchase and damage brand meaning through negative experience or word of mouth.
- For detailed design of States 5 to 7 using the three mechanisms of emotional satisfaction (between-people framing, slight-exceed expectation calibration, and input-output gap), see `satisfaction-and-expectation-design` (book pp. 235-240).

### 3. Two-pass build order: Step 2 anchors then Step 3 bridges (book pp. 251-269)
- **Objective:** Anchor the flow in real consumer research before bridging intermediate states logically, preventing marketer-convenient fiction.
- **Step 2 (Core anchor states FIRST, from consumer research on loyal users and targets):** draft **現状 -> 興味 -> 購入 -> 愛着** first (book pp. 251-260).
- **Step 3 (Logical bridge states SECOND):** fill **使用体験 -> 発信 -> 第一印象 -> 課題認知** logically to connect the anchors (book pp. 261-269).

### 4. Step 4 five-item stimulus diagnostic checklist (book p. 280)
- **Objective:** Catch tactic-first stimuli, duplicated clutter, wishful stories, unsupported shifts, and mismatched media before committing creative or media budget.
- Before locking stimuli `①` to `⑦`, verify all five items explicitly:
  1. `no_tactic_first`: avoided tactic-first (施策ありき) stimuli;
  2. `no_crammed_duplicates`: avoided cramming every possible plan into duplicates or waste;
  3. `no_wishful_story`: avoided marketer-convenient wishful stories;
  4. `consumer_evidence_basis`: every stimulus-to-perception shift is justified with consumer evidence;
  5. `optimal_media_match`: optimal media is chosen to connect each stimulus and target.

### 5. Read-aloud flow verification order (book pp. 283-284)
- **Objective:** Confirm that perception, observable behavior, and stimulus connect seamlessly from start to advocacy before setting KPIs.
- Read the completed flow aloud in the exact alternating order: `a -> 1 -> ① -> b -> 2 -> ② -> c -> 3 -> ③ -> d -> 4 -> ④ -> e -> 5 -> ⑤ -> f -> 6 -> ⑥ -> g -> 7 -> ⑦ -> h -> 8` (book pp. 283-284). Any awkward jump or missing causal link returns to drafting.

### 6. Three KPI types, objective roll-up, and "plane check" (book pp. 284-288)
- **Objective:** Ensure KPIs can pinpoint *which* stage failed, detect competitor counter-moves early, and logically prove the project objective is met.
- Tag every stage KPI (`(i)` to `(vii)`) with one of three canonical types (book p. 284):
  1. `perception_behavior_shift`: degree of consumer perception or behavior shift (most important; observable behavior may serve as a timely proxy when perception surveys lag);
  2. `stimulus_quality`: completion quality of the stimulus itself (creative or product performance);
  3. `stimulus_volume_reach`: delivery volume, frequency, or reach of the stimulus (media weight, distribution / 配荷率).
- **Objective roll-up (book p. 284):** Confirm logically that meeting all seven stage KPIs implies meeting the top-right project objective.
- **"Do not build a plane that does not fly" check (book pp. 287-288):** Review the completed sheet critically from the top of the frame assuming something is wrong. Confirm: (a) if the plan fails, the KPIs can diagnose *which* stage failed; (b) the KPIs can spot further upside opportunities; (c) the KPIs can detect competitor counter-moves early (see `competitive-perception-flow-wargame`, book pp. 223-228); and (d) third-party review and formal executive approval are recorded. For pre-launch, in-flight, and post-launch verification, see `perception-flow-three-stage-verification` (book pp. 307-321).

### 7. Media selection: 50-touchpoint catalog and "symphony, not unison" (book pp. 297-298)
- **Objective:** Select the best touchpoint for each stage's specific perception shift across the full `paid` / `owned` / `earned` / `その他` grid rather than defaulting to ad channels or repeating one uniform message everywhere.
- Consider the full breadth of consumer touchpoints across four categories (book p. 298, chart 6-3, 50-touchpoint catalog):
  - **Paid:** broadcast, print, out-of-home, digital ads, search, retail media, sponsorships, sampling.
  - **Owned:** product sensory experience (sight, sound, smell, taste, touch), packaging, cap/lid inserts, usage instructions, store displays, retail receipts, owned websites, apps, email, customer service, brand communities.
  - **Earned:** press coverage, social posts, everyday word of mouth, peer reviews, **AI advice (`AIのアドバイス`)** and recommendation engines.
  - **Other:** third-party ecosystems, partner channels, events, everyday household routines.
- **Symphony, not unison (book pp. 297-298):** Treat marketing activities like an orchestra. Each touchpoint plays the distinct melody required for its own transition rather than repeating the exact same message across every channel.

## Recorded panel overrides and reader kinds (v0.3.2)
- **Objective:** A one-point variation in a simulated panel does not by itself stop a lock that an independent reviewer and a reader read support. A main-panel miss of 1 point or less may be overridden with a `panel_overrides` entry as defined in [writing-stimuli.md](writing-stimuli.md#recorded-panel-overrides-and-reader-kinds-v032), keeping the original scores.
- **Objective:** Public readers are protected by a human read. Internal work may use a declared fresh-context AI reader proxy; Tier A public work requires a human reader.
