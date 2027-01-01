# Router v6 Addendum: Chains 13 to 15 Skill Upgrade (v1.1.0) and Handoff Contract Sync

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

Date: 2026-12-29
Applies to: `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md`, Section 7.5 (stage-level contracts for Chains 13 to 15), Section 9 (verification matrix rows C13 to C15), and Section 10 (skill status rows for C13 to C15).
Trigger: PR #33 merged to `main`, which upgraded all 20 skills in Chains 13 to 15 from v1.0.0 to v1.1.0.

This addendum does not add a new chain and does not change routing rows 10A, 10B, or 10C. It records what the v1.1.0 skills now guarantee at each stage handoff, so the router's contracts match the skills on `main`. It does not edit the v6 router file and does not touch the open router PRs (#34, #35, #40, #60, #61).

## 1. User needs this strengthens

| Row | Chain | User need (in the marketer's words) | What v1.1.0 changes for that need |
|---|---|---|---|
| 10A | C13 Internal Brand, Purpose Alignment and Organizational Penetration | 「理念やパーパスを作ったのに社内に浸透しない。部署ごとに言っていることが違う」 | A usable first draft on the first turn instead of a questionnaire; a one-screen summary the owner can take into an internal approval meeting; friction anchors for sales-versus-brand KPI conflict and late objections from senior managers |
| 10B | C14 Marketing Organization, Brand Management System and Leader Advisory | 「マーケ組織をどう設計すればいいか、ブランド担当の役割や引き継ぎが決まっていない」 | Same first-turn draft and one-screen decision summary; investment framed in 3 buckets; a 90-day scope limit against organization bloat; a decision history log that survives job rotation |
| 10C | C15 Marketing Capability Building and Training Program Design | 「マーケ人材を育てたいが、研修が座学で終わって現場で使われない」 | Lecture-to-exercise ratio and pre-work cap kept; objective scorecards for proposal practice; a short sprint with a stop line for a solo marketer's SNS PR pilot; subsidy items flagged for official confirmation |

## 2. Contract changes that now apply to every C13 to C15 stage

These four changes come from the skills themselves (v1.1.0). They apply to every row C13-01 to C13-08, C14-01 to C14-07, and C15-01 to C15-06 in Section 7.5. The existing acceptance checks and reject routes stay as written.

### 2.1 First-turn working draft (no blank intake wall)

- **Objective:** a busy marketer who already gave real context should get something usable at once, not a list of questions first.
- **Contract:** when the RouteRecord or the user's message already carries enough context, Stage 1 of each chain returns a working draft on the first turn after the opening problem check. Skip that check if answered, continuing or urgent. Use targeted follow-up questions as research tasks and keep drafting. The intake fact sheet is used only when context is thin.
- **Effect on rows C13-01, C14-01, C15-01:** "intake fact sheet when thin" now means the fact sheet is skipped when context is sufficient. The draft carries its open assumptions forward (see 2.3).

### 2.2 Two-layer output

- **Objective:** the decision maker reads one screen; the practitioner keeps the working detail.
- **Contract:** each stage output has (a) a one-screen plain-Japanese summary with the supported options and their trade-offs, a yes or no decision for review, a short pre-alignment note for stakeholders, likely objections with responses, and a named owner for the applicable period; and (b) the working worksheet. The full record is produced on request.
- Apply the [run evidence procedure](run-evidence.md) to the summary. Compare the supported alternatives and real responsibilities. Use the example period and number only when the current decision warrants them. Keep an unknown assignment or deadline open.
- **Effect on exit rows C13-08, C14-07, C15-06:** the exit pack includes the one-screen summary of the final stage, so the owner approval step reads the summary first.

### 2.3 Two-tier evidence gate

- **Objective:** let work start on honest estimates, but never let an estimate pass as approved fact.
- **Contract:**
  - **Working draft tier:** missing evidence is allowed. Every estimate is marked `【仮値・本人感覚】` and listed in an Assumption Ledger. Distinguish the person’s own estimates from the runner’s 推定 by recording the source, basis and verification step. Neither grants approval.
  - **Formal approval tier:** if any required evidence input is missing or stale, the stage returns `HOLD: Research Required` and does not pass to owner approval.
- **Effect:** the owner approval and exit rows (C13-08, C14-07, C15-06) gain one more acceptance check: no open `【仮値・本人感覚】` item on a decision-critical field. A `HOLD: Research Required` result routes back to the stage that owns the missing evidence, not forward.

### 2.4 Five-field handoff contract block

- **Objective:** the next stage, whether run by a person or by any AI assistant, can pick up the work without re-reading the whole conversation.
- **Contract:** every stage output ends with this block:

| Field | Content |
|---|---|
| 判定トークン (verdict token) | The stage verdict, for example 合格 / 要修正 / 保留, or `HOLD: Research Required` |
| Confirmed facts | Each fact with its source and date |
| Open assumptions | Items still marked `【仮値・本人感覚】`, with who can confirm them |
| Next stage | The next stage per Section 7.5, or the skip rule that applies (including reuse of the shared C14/C15 Stage 1 maturity record) |
| Loop cap | Maximum of 2 revision passes; at the cap, escalate to the human owner |

- **Effect:** the reject routes in Section 7.5 that say "back to Stage N" now carry a hard limit of 2 passes before owner escalation, matching C13-04 and C15-03, which already had it.

## 3. Shared Stage 1 reuse (C14 and C15)

Rows C14-02 and C15-01 already share `marketing-capability-maturity-assessment`. With v1.1.0, the handoff block's Next stage field states the reuse directly: if the main need is capability building or training, the maturity assessment reuses its maturity record as-is and hands it to C15 Stage 2 `capability-curriculum-design` (E13), which confirms reuse of the existing record. This closes the "shared Stage 1 note open in skills" item on the C15 row of Section 9.

## 4. Status updates to Sections 9 and 10

| Chain | Section 9 column "V2/V3 status" | Section 9 column "V4 status" | Section 10 status |
|---|---|---|---|
| C13 | Polish items closed in skills v1.1.0 (PR #33) | Round 1 baseline (v1.0.0): 25.5 / 30. Round 2 prior result (v1.1.0 at `d44a41c9`): 28 / 30 | 7 skills at v1.1.0, on `main` |
| C14 | Polish items closed in skills v1.1.0 (PR #33) | Round 1 baseline (v1.0.0): 26.0 / 30. Round 2 prior result (v1.1.0 at `d44a41c9`): 29 / 30 | 6 skills at v1.1.0, on `main` |
| C15 | Shared Stage 1 note closed (Section 3 above); polish items closed in skills v1.1.0 (PR #33) | Round 1 baseline (v1.0.0): 24.5 / 30. Round 2 prior result (v1.1.0 at `d44a41c9`): 28 / 30 | 6 skills at v1.1.0 and `practice-exercise-and-feedback-kit` at v1.1.2, on `main` |

The skill version references in Section 10 rows for C13, C14, and C15 ("all v1.0.0", "branch only") are superseded by this table. The table above records only the Round 1 and Round 2 scores; the Round 3b retest is recorded below: the v4 bar (at least 27 / 30, no dimension below 4 / 5, at least 3 dimensions at 5 / 5, primary action 試す) must be confirmed by a fresh V1 to V4 verification run on the v1.1.0 skills before these chains are marked PASS at that bar.

### Round 3b retest

| Chain | Round 1 (v1.0.0, `292378b7`) | Round 2 (v1.1.0, `d44a41c9`) | Round 3 (`main` `d129f2f4`) | Round 3b (`main` `84d0d72`) | Round 3b D1-D6 | Round 3b floor | Round 3b verdict |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| C13 | 25.5 / 30 | 28 / 30 | 27 / 30 FAIL (floor 3/5) | 28 / 30 | 5, 4, 5, 5, 5, 4 | 4/5 | PASS |
| C14 | 26.0 / 30 | 29 / 30 | 29 / 30 PASS | 29 / 30 | 5, 4, 5, 5, 5, 5 | 4/5 | PASS |
| C15 | 24.5 / 30 | 28 / 30 | 28 / 30 PASS | 28 / 30 | 5, 4, 5, 5, 5, 4 | 4/5 | PASS |
| Mean | 25.33 / 30 | 28.33 / 30 | 28.00 / 30 | 28.33 / 30 | n/a | 4/5 | 3/3 PASS |

## 5. Next step

Run the chain verification protocol (Section 6) on C13, C14, and C15 against the v1.1.0 skills on `main`, and record the result as a follow-up to this addendum. Fold this addendum into the next full router version.

## 6. Skills Applied

| Skill | How it was applied | Result |
|---|---|---|
| `objective-first-rule-refactoring` | Each contract change in Section 2 states its objective before the rule, so a stage runner can judge edge cases from the outcome instead of the mechanic | PASS |
| `plain-language-as-intelligence-test` | User needs in Section 1 are written in the marketer's own words; contract fields are explained in plain terms | PASS |
