# SKILL: SK-A08 Data figures and charts (radar, leaderboards) v0.2.2

## F1 Header block

FW ID: SK-A08 | Framework: Data figures and charts (radar, leaderboards) | Author credit: AID only, in the exact form of the credit line prescribed in the Master's section 2S | Skill version: v0.2.2 (value fix reissue 2026-12-21) | Master: SK-A08 Master v1.1 (settled 2026-12-20), basis the AID Skills Map v0.3, Part A, skill 8 entry only (AID-original) | Master template of record: Framework Study Master v1.4.

Scope statement (on the skill's face): this skill produces only the Master's own output, the one figure specification at F3. The Master limits this skill to specifying figures and charts: the data, the chart type, the axes, the scales, the labels, and the honesty rules. This skill does NOT render images; rendering belongs to other seats and tools, which follow the specification exactly. The Master's own scope statement stands: a book's own figure may be used only under the R5 conditions (primary text held, one figure per article, cropped to the figure, credited with author, title and page, never as cover art), and this skill's own charts are built from the run's data, never copied from a book. The plain explanation block at F8 is a chartered explanatory layer under the 2026-12-20 plain layer ruling: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside this skill's scope. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline

Pin: AID Skills Map v0.3, Part A, skill 8 (internal/fidelity-queue/expansion-sources/aid-skills-map-v03.txt). The Map is a planning draft flagging its entrants UNVERIFIED. Its named sources (Tufte; Knaflic; the dataviz skill; FW-AD-018) are candidates to study, NOT held in this lane, and no rule, quotation, or figure from any of them is used or attributed. Every substantive rule is [AID], an AID design choice grounded in the Map entry's job statement [A]. Evidence labels: [A] the Map entry's own content, [C] a source case (none supplied), [I] interpretation, [P] named practitioner material (none used), [AID] AID design choice.
Absent evidence is written "not supplied", never filled in, never inferred. Data with no held or named source is not charted.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2S)

<!-- BEGIN OUTPUT SPEC -->
[AID] Table=Output specification | Field=Figure request check | Type=the figure requested, the data as handed over, and its source named (the run, table, or record), with each gap named, or none | Allowed unknowns=a gap is named and stops or limits the specification, never filled by inventing data | Dependencies=the handed data and its named source | Next decision=data with no held or named source is not charted; the output is a stop specification naming what is missing
[AID] Table=Output specification | Field=Decision | Type=one line: specify, refuse, or stop, with the reason in the same line | Allowed unknowns=none: where the data cannot support an honest figure, the decision is refuse or stop, never a weakened specify | Dependencies=figure request check | Next decision=the renderer works only from a specify decision
[AID] Table=Output specification | Field=Chart type and why | Type=the chart type chosen (radar, bar, leaderboard table, win/tie/loss table, or another named type) and the reader job it serves, plus the nearest alternative and why it was not chosen | Allowed unknowns=none | Dependencies=the data's shape: number of series, number of axes or categories, whether exact values or overall shape is the reader's job | Next decision=a chart type that cannot carry the data honestly is changed here, never patched by the renderer
[AID] Table=Output specification | Field=Data table | Type=every value exactly as handed over, with unit, count base, and measurement window; JA and EN versions share this one table | Allowed unknowns=a value not handed over reads not supplied and is not plotted | Dependencies=figure request check | Next decision=the renderer plots this table and no other numbers
[AID] Table=Output specification | Field=Axes and scales | Type=for each axis: name, start point, end point, interval; for a radar: the axis count, the axis order, and the shared scale stated; for a leaderboard: the ranking measure and the tie rule | Allowed unknowns=none: a scale that cannot be stated is a scale that cannot be drawn | Dependencies=data table | Next decision=scales are drawn exactly as stated; any change returns to this skill
[AID] Table=Output specification | Field=Labels and titles | Type=the figure title stating the finding the data supports, every axis and series label, the unit on every axis that has one, and the language version (JA or EN) | Allowed unknowns=none | Dependencies=data table and axes and scales | Next decision=a title that claims more than the data table shows fails here and is rewritten before rendering
[AID] Table=Output specification | Field=Honesty checks | Type=each check named with its result: axis start at zero or truncation marked on the figure; no area or length distortion; no decided result suppressed; uncertainty or small base shown where the data carries it; no target charted as a result | Allowed unknowns=none: a check that cannot be run is named, and the figure is not specified until it can | Dependencies=whole specification | Next decision=a failed check is cured in the specification or the decision becomes refuse
[AID] Table=Output specification | Field=What is refused or not shown | Type=every requested element this specification refuses or omits, named one by one with the reason; where nothing is refused, the field says so | Allowed unknowns=none | Dependencies=decision and honesty checks | Next decision=nothing refused here is restored by the renderer or by the article around the figure
[AID] Table=Output specification | Field=Data source line | Type=the source of the data as the reader will see it under the figure, naming the run or record, the count base, and the window; where a book figure is used under the R5 conditions, author, title and page instead | Allowed unknowns=none on a specify decision; on a stop decision this field names the source that is missing | Dependencies=figure request check | Next decision=a figure is never published without this line under it
[AID] Table=Output specification | Field=Handoff to renderer | Type=the instruction the renderer follows: draw exactly this specification, change no number, scale, order, or label, and return any impossibility to this skill instead of solving it in the drawing | Allowed unknowns=none | Dependencies=whole specification | Next decision=rendering starts only from this handoff
[AID] Item=Decision trail | Value=Every value traces to the handed data or reads not supplied. A change to any value, scale, axis order, or ranking measure reopens this specification; a change to wording alone does not, unless the wording is the title's claim.
Credit: AID.
<!-- END OUTPUT SPEC -->

The ten fields are produced in the block's order: Figure request check; Decision; Chart type and why; Data table; Axes and scales; Labels and titles; Honesty checks; What is refused or not shown; Data source line; Handoff to renderer. Every output opens with the decision in one line, then carries the framework output in that field order, then the plain explanation block, and the credit line as the output's last element, character exact.

## F4 Mandatory self-check list (from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)

[AID] ID=DF1 | Yes/no question=Is the data's source named and held, and is every value in the data table exactly as handed over, with unit, count base, and window? | Failure behavior=stop the specification and name the missing source or value; never invent data
[AID] ID=DF2 | Yes/no question=Is the chart type chosen by the reader's job, with the nearest alternative named and its rejection reasoned? | Failure behavior=rechoose the type by the reader job or state both candidate jobs and ask
[AID] ID=DF3 | Yes/no question=Does every axis start at zero, or is any truncation marked on the figure itself, with one shared scale and one fixed axis order on a radar? | Failure behavior=restore the zero start and shared scale, or mark the truncation on the figure and say why
[AID] ID=DF4 | Yes/no question=Does a radar specification include its full data table printed with the figure? | Failure behavior=add the data table before the specification is released
[AID] ID=DF5 | Yes/no question=Does a leaderboard or win/tie/loss table carry every decided result in its set, with the ranking measure and tie rule stated? | Failure behavior=restore the suppressed result or state the tie rule; a suppression request is refused by name
[AID] ID=DF6 | Yes/no question=Does the title claim no more than the data table supports, and is every axis, series, and unit labelled in the requested language version? | Failure behavior=rewrite the title to the table and complete the labels
[AID] ID=DF7 | Yes/no question=Is every refused or omitted element named with its reason, including any book figure request tested against the R5 conditions? | Failure behavior=name the refusal and its reason, or refuse the book figure where an R5 condition fails
[AID] ID=DF8 | Yes/no question=Do the plain layers claim no more than the framework output, does the output end with the plain block, and is the credit line character exact as the last line? | Failure behavior=rewrite the ending in that order and restore the credit line

Each item is answered yes or no against the finished output. Any no triggers that item's failure behaviour before the output is released. The run is recorded through the F9 gate, never printed inside an output.

## F5 Exclusions (named; from the Master, section 13.3)

- Rendering images: drawing the figure belongs to other seats and tools; this skill specifies only.
- Running tests, judging, or deciding verdicts: upstream measurement work; this skill charts decided data only.
- Choosing which results to publish, or suppressing a decided result: refused here by name.
- Writing article or post text around the figure: other skills; this skill supplies the figure specification and its data source line only.
- Copying a book's figure outside the R5 conditions: refused by name.
- Importing any rule, taxonomy, or figure from Tufte, Knaflic, the dataviz skill, or FW-AD-018 as those authors' doctrine: none is held in this lane.
- Inventing, rounding into a different ranking, or estimating a value to complete a figure.
- A target, hope, or projection charted as a result.

## F6 No additions rule

The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no rendering, no article text, no verdict, and no tactic or execution brief in front of or instead of the figure specification itself.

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

## F8 Reader layers, fixed shape

Order in every output: (1) the opening decision line, one line, stating specify, refuse, or stop with the reason; (2) the full framework output in the F3 field order, unchanged in substance; (3) the plain explanation block from the Master's section 15, in the standard shape: 結論 / なぜ / 次にやること / スタッフへの伝え方. The credit line follows as the last line. Limits bind: at most 3 numbers in the plain block; jargon explained at first use in plain words; no evidence tags, rule numbers, or internal labels in the reader layers; the plain block claims no more than the framework output; its next steps are checks, observations, and evidence gathering inside this skill's scope, and may name a decision only the owner can make, as the owner's, with later steps gated on it.

## F9 Internal self-check gate

Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The F4 self-check is run at the end of every output and recorded with the build; it is never shown in an output.

## F10 Test hooks

The Master's section 14 test pack runs against this skill unchanged; the pack itself is never copied into this skill.

## F11 No leakage

Internal tags, rule numbers, other skills' framework IDs, and builder commentary never appear in reader-facing output.

## F12 Custody

Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces. This lane is local only: no Drive calls were made.

## Small-operation mode (AID extension, chartered by Master v1.1 amendment 2026-12-21)

This section is the runtime form of the Master amendment named in its heading. It is AID's extension, not an external author's doctrine, and it does not add to, remove from, or reorder F3, F4, or F5, which stand exactly as issued in this version.

Run small-operation mode when the reader needs one figure for their own business: a small shop owner, a person about to open a business, or a staffer running marketing alone, charting their own sales, bookings, stock, or footfall. In small-operation mode:
1. Take one figure request at a time, from one dataset the reader holds. Name the source (the book, notebook, or file) in the request check; data with no held or named source is not charted, and the output is then a stop specification naming what is missing.
2. Choose the plainest shape the data honestly supports: a bar chart or a table for counts, a leaderboard table only for a genuine ranking, a radar only where several measures already share one scale. Never use a radar or a leaderboard to make small numbers look like a programme.
3. Run every F3 field in order, including the full data table exactly as handed over and every honesty check by name. Scope the size of the job, never the checks.
4. State the decision in one line: specify, refuse, or stop, with the reason. Refuse by name any request to show only the results that chart well or to leave a decided result out.

The output in this mode keeps the fixed reader order: the 3-line box first, then the full framework output at F3, then the plain block (conclusion, why, next steps up to 3 this week, how to tell the staff), with the credit line exact and last.

## Changelog

v0.2.0 (2026-12-21): reissued against Master v1.1 under the value fix (governed partly read: the settled apparatus was sized for AID's programme figures, not for one figure for a reader's own business). One addition: the small-operation mode section, the runtime form of the Master v1.1 amendment of 2026-12-21, marked as AID's extension on its face. F3 is the Master's section 2S unchanged, F4 and F5 unchanged; no check, decision word, or exclusion was added, dropped, or weakened.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.2.1) differs from the settled version it amends (v0.2.0, file skill-v0.2.0.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 30 (AID 30, of which 21 are [AID] labels; Japanese name 0). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/SK-A08-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.2.2) differs from the version it reverts (v0.2.1, file skill-v0.2.1.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 30 (MRKTR 30, of which 21 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
