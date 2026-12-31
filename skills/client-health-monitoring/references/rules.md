
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
FW ID: client-health-monitoring | Framework: Client health monitoring | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v0.2.4 (2026-12-28; Mode 2 Corporate Account Health Portfolio View, portfolio scope wording aligned) | Master: client-health-monitoring Master v1.0 (2026-12-20), local a working file | Template: Framework Study Master v1.4.
Scope statement: in Mode 1, this skill produces only the Master's six-field watch output at F3, for one existing client in one watch window, on that client's own records only, plus the plain block at F8. In Mode 2 (Corporate Account Health Portfolio View, corporate multi-account runs), it produces the portfolio record from the Owner's own corporate account portfolio records, with each account still watched on that account's own records; external third-party or unowned client data is never used. It watches the standing of existing client relationships from the records that exist (delivery state, response state, payment state, agreed measures) and raises a named concern with its evidence, or records that the evidence is too thin to judge. Boundaries: renewals-and-expansion Renewals and expansion (not yet built) will own renewals and expansion; this skill takes no renewal or expansion step and makes no prediction about either. WF-07 Reporting (passed) owns periodic reporting against pre-launch observables; this skill is the between-reports watch and hands its watch record to that reporting as an input. A concern is raised only on recorded signals with their dates and windows, never on a feeling or a single missed signal read as decline. Silence from a client is a fact to record, not a story to invent; any contact that follows a concern follows follow-up-rules's follow-up rules and time-contract's time contract, and this skill writes no such contact. No monitoring output contacts the client by itself; it hands the concern and its evidence to the owner. Health is reported per client from that client's own records only, never benchmarked against another client's figures; cross-client-rule's cross-client rule binds. The plain block at F8 is a chartered explanatory layer: separate container, not the Master's content, nothing presented as the Master's, no distortion, next steps inside the Master's scope as observation, checking, and evidence-gathering steps; it may name a decision only the owner can make, as the owner's, with later steps gated on it, and never decides in the framework's place. Band B caveat: the basis Map is a planning draft flagging its entrants UNVERIFIED; this skill rests on the Map entry plus the lane charter, no external hold was verified, and no health score formula, churn probability, or benchmark figure appears anywhere in this skill.
Current skill names: `renewals-and-expansion` is now in this repository and owns renewals and expansion. The follow-up rules and the time contract are held in `follow-up-without-nagging`, and WF-07 is `workflow-reporting`. The cross-client rule has no file of its own: it is the rule stated here, that each client is judged only on that client's own records.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- HM1. Does Field 1 name the client as supplied, the watch window with its dates, every record supplied with the place it sits in, the agreed measures as recorded or none recorded, and this client's earlier window where one is supplied, with nothing carried in that the list does not record?
- HM2. Does Field 2 check all four record families for presence, check both windows where a change is claimed, count whether at least two dated recorded signals point the same way or the run rests on one signal only, name any contradicting record, and state the sufficiency result plainly, with no feeling or single missed signal counted as a recorded signal?
- HM3. Does Field 3 inventory the signals family by family in the Master's order, each with its date or window and its record, record any silence as a fact with no reason stated or implied, and contain no signal, average, or figure from another client or from outside the supplied records?
- HM4. Does Field 4 give exactly one assessment from NO CONCERN RECORDED, CONCERN RAISED, TOO THIN TO JUDGE, or STOP matching Fields 2 and 3, state a raised concern as exactly what its signals show, and contain no health score, colour grade, probability, prediction, or comparison with another client?
- HM5. Does Field 5 hand the assessment and its evidence to the owner, state that this run writes no message to the client, takes no renewal or expansion step, and writes no periodic report, name following contact as follow-up-rules and time-contract work where it applies, and name any decision that only the owner can make as the owner's?
- HM6. Does Field 6 give exactly one decision from NO CONCERN RECORDED, CONCERN RAISED, TOO THIN TO JUDGE, STOP, or REFUSE matching Fields 1 to 5, name every missing record and next evidence step for a TOO THIN or STOP outcome, and name every refused instruction with the honest form recorded for a REFUSE?
- HM7. Is there no health score formula, no churn probability, no benchmark figure, no invented reason for a client's silence, no client contact, no renewal or expansion step, no periodic report, and no personal name or internal index apparatus anywhere in the output?

## F5 Exclusions
A health score, colour grade, or any computed standing number; a churn probability or any prediction that a client will leave, stay, renew, or expand; a benchmark figure, an average across clients, or any other client's records or figures (Mode 1; Mode 2 may use the Owner's own corporate account portfolio records, arranged by cohort or segment, but never external third-party or unowned client data); a verdict from one signal, from one family alone with nothing to check it against, or from a feeling or staff impression; a reason invented for a client's silence; any message to the client, or any client contact, written or made by this run; a renewal or expansion step (renewals-and-expansion will own them); a periodic report (WF-07 owns it); a follow-up drafted here (follow-up-rules owns the one follow-up, time-contract owns its time contract); sending, publishing, posting, or scheduling anything; any rule resting on an entrant text named in the Map entry (not held).

## F6 No additions rule
Only the F3 output in F8 layers for Mode 1 single-account runs. No extra sections or tactic briefs. A no-concern record, a raised concern, a thin-evidence record, a stop, and a refusal are complete outputs. For corporate multi-account runs, the Corporate Account Health Portfolio View (Mode 2, v0.2.0, 2026-12-28) appended after the Procedure is chartered here: it adds the portfolio record of Portfolio Fields 1 to 5, built only from Mode 1 assessments and supplied records, and changes nothing in the Mode 1 output.

## F7 Deviation classes
D1 to D21 carried verbatim from the prevention pack and checked on every build (list in gate-record.md sweep). Line-specific: D9 binds on F5, D10 and D11 on the six fields, D17 on any assessment stated without its Field 2 sufficiency result and Field 3 signals behind it, D19 on every signal (must be recorded in Field 1 with a date or window, never remembered, averaged, or invented), D20 on uniform care across cases, including the refusal case, where the disciplined output is the one that gives no verdict and shows the thin record instead.

## F8 Reader layers
Order: first three lines, then the full output (Fields 1 to 6), then the plain block at the end, then the credit line last. First three lines in plain words, at most 2 numbers. Plain block in its standard shape: 結論 / なぜ / 次にやること (up to 3, this week, in scope) / スタッフへの伝え方. At most 3 jargon terms in the reader layers, explained at first use; a signal is explained as one dated fact in a record.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, D sweep, and S1 to S5 before judging; record with build; a failed gate never reaches a judge.

## F10 Test hooks
Master section 14 pack runs unchanged; never copied into outputs.

## F11 No leakage
No tags, IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Master Index not edited.

## Corporate Account Health Portfolio View (v0.2.0, 2026-12-28)

This production upgrade adds a second, corporate mode to `client-health-monitoring` for Chain 7 Step 2 (Who is leaving), closing the corporate account health portfolio view gap. Mode 1, the single-account watch of F3 Fields 1 to 6, keeps full custody: its fields, self-check, exclusions, credit line, and procedure are unchanged and still govern every single-account run. Mode 2 runs only when the request covers more than one account (a corporate B2B, SaaS, or distributor account base) and asks which accounts or segments are leaving or at risk across the portfolio.

### Mode selection
- **Mode 1, Single-Account Watch:** one existing client, one watch window, F3 Fields 1 to 6 exactly as written above.
- **Mode 2, Corporate Account Health Portfolio View (Batch Triage Default):** two or more accounts in one watch window.
  - **Intake research (会話ペース):** use available evidence without further intake questions.
  - **Mode 2 Batch Triage Intake (一覧バッチ入力):** Do NOT stall the run by forcing separate 6-field Mode 1 loops across 30+ accounts when records live in separate Finance/CS/Sales spreadsheets. Accept a **Top-10 At-Risk Account Summary Table (要注意上位10社サマリー表)** or cohort-level extract directly. Any missing record family (e.g., finance payment status or CS ticket log) is flagged `要確認 (Not Supplied)` on that account's row so the portfolio grid and Tier 1-3 classification can proceed immediately, while full per-account Mode 1 deep watches run only on flagged Tier 1 accounts.

### Mode 2 output: portfolio record (corporate runs only)
Portfolio Field 1. Portfolio scope: the account base covered, the watch window with its start and end dates as supplied, the cohort or segment definition used (for example contract tier, industry, acquisition cohort, region, or renewal month), as supplied by the owner, and the records supplied per account, or recorded as not supplied. An account with no supplied records is listed as not supplied and is not tiered.

Portfolio Field 2. Cohort and segment health grid: one row per cohort or segment, with columns `Cohort / Segment | Accounts in segment | NO CONCERN RECORDED | CONCERN RAISED | TOO THIN TO JUDGE | STOP | Renewal or downgrade events recorded in window`. Every count is a count of Mode 1 assessments or of recorded events from the supplied records. No health score, colour grade, probability, or benchmark figure is computed, and no account is ranked against another account.

Portfolio Field 3. Churn-risk tiering by recorded signals: each account carries the tier that follows from its own Mode 1 assessment: **Tier 1 Raised Concern** (Mode 1 CONCERN RAISED, with its dated signals named), **Tier 2 Watch Incomplete** (Mode 1 TOO THIN TO JUDGE or STOP, with the missing records named), or **Tier 3 No Concern Recorded** (Mode 1 NO CONCERN RECORDED). Tiers describe recorded standing only; they are not predictions that an account will leave, stay, renew, or expand.

Portfolio Field 4. Handoff to `churn-cause-diagnosis` (Chain 7 Step 2 to Step 3): the grid, the Tier 1 accounts and segments with their dated signals, and the Tier 2 accounts with their missing records, handed to `churn-cause-diagnosis` as the portfolio input for cause diagnosis. The portfolio view does not diagnose causes; price causes found downstream route to Chain 8 and fit or symptom causes to Chain 1, as `churn-cause-diagnosis` decides.

Portfolio Field 5. Handoff to the owner: the portfolio record handed to the owner named as supplied or not supplied. This run writes no message to any account, makes no contact, takes no renewal or expansion step, and writes no periodic report. Any decision only the owner can make is named as the owner's.

Credit line: the Mode 2 portfolio record ends with the same exact F3 credit line as Mode 1.

### Mode 2 boundaries
- Mode 2 counts and groups Mode 1 results; it does not loosen any Mode 1 rule for an individual account.
- Cross-account figures appear only as counts of accounts and recorded events per cohort or segment. Averages of one account's measures across other accounts, and any comparison used to grade one account against another, stay excluded.
- Absent evidence is written "not supplied". No figure is invented to fill a grid cell.
