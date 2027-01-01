# Chain Router v6 Addendum: Brand-Safe Humor Gate for Chain 19 (C19 ユーモア投稿の安全ゲート追加)

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_C19_Humor_Gate_Addendum
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md), which this addendum extends and does not replace
**Type:** Additive addendum. Router v6 is not edited by this document. Every rule here is written as an insertion at a named v6 stage, so it can land beside other open router addenda without a text conflict.
**Audit decision:** EXISTING CHAIN UPGRADE PROPOSED (skill-to-chain-expansion-audit v1.0.2, merge trigger)
**Chain IDs:** no new chain, no renumbering, no new routing row

## 0. Why this upgrade

A merged skill, brand-safe-humor-and-meme-mechanics v1.0.1 (Layer 1, brand-agnostic), adds checks that Chain 19 does not have today: a Punch-Up-Only and off-limits check, a hard Never Explain the Joke gate, a Word Economy and brand voice check, and an Evidence-Backed Emoji/Symbol Gate that defaults any emoji or symbol with an unverified audience reading to zero.

Chain 19 exists to stop posts that read as AI-made or that draw cold, cynical, or angry reactions before they go out. Humor, dry-wit, meme-format, and 大喜利 posts are the post type most likely to be misread, to punch at the wrong target, or to be dragged out by an explanation after the punchline. Today C19 sends such a post through the same line edit, reader simulation, hook score, and feed skepticism stages as any other post, and none of those stages checks punch direction, a post-punchline explanation, or emoji reading risk. This upgrade adds that missing check as one conditional stage.

### 0.1 Sources inspected

| Source | Ref | What was read |
|---|---|---|
| Router v6 | aid-marketing-skills main, docs/Marketer_Problem_Spectrum_Chain_Router_v6.md | Chain 19 stages, stop rules, verification bar, deliverable, and next-chain handoff; Section 10 skill status |
| brand-safe-humor-and-meme-mechanics v1.0.0 | aid-marketing-skills main (merged with PR #45) | Required Evidence Inputs, Stages 0 to 7, QC Gate Table, Handoff Contract |
| Stage skills named below | aid-marketing-skills main | Current versions: line-editing-ja v1.1.1, fact-checking-ja v1.0.1, output-quality-reader-simulator-ja v1.0.2, x-hook-and-post-scorer-ja v1.0.1, social-feed-skepticism-simulator-ja v1.0.1, social-native-post-and-caption-writing v1.0.2, voice-system-builder v1.0.1, decision-research-readiness-gate v1.0.1, publishing-qa v0.1.8 |
| Open pull requests | aid-marketing-skills, open list on 2026-12-29 | No open pull request adds a chain ID or a routing row that this addendum touches |

## 1. User need served (JP)

- **Trigger user need (JP), quoted from the skill's stated job:** 「ユーモア・ドライウィット・ミーム・大喜利の短い投稿を、ブランドを傷つけずに出したい」
- **Source:** brand-safe-humor-and-meme-mechanics v1.0.1, Handoff Contract, Upstream Inputs, trigger line: "when a brand wants short humor, dry-wit, meme-format, or 大喜利 posts for a social feed".
- **Why it belongs in C19 and not a new chain:** the trigger need of C19 already covers catching cold or cynical reactions before publishing, and its exit artifact (AntiSlopPreflightPack) is the right exit for a humor post too. A new chain would duplicate C19 (fails I2 Non-overlapping), so the audit proposes an upgrade instead.

## 2. Upgrade record (skill-to-chain-expansion-audit Section 4)

| Field | Value |
|---|---|
| Chain ID | C19 (Anti-Slop Pre-Flight Publishing) |
| Stage | New conditional Stage 1H, inserted after Stage 1 (line edit and fact check) and before Stage 2 (reader simulation) |
| Old skill and version | None. No stage checked humor-specific risks |
| New skill and version | brand-safe-humor-and-meme-mechanics v1.0.1 |
| Why the upgrade improves the job | Adds a missing quality check for the post type with the highest misread risk, before the costlier simulation stages run |
| Contracts that change | Stage 1 to Stage 1H, and Stage 1H to Stage 2. All other C19 contracts are unchanged |
| Renumbering | None. Stage numbers 1 to 6 keep their v6 meaning |

## 3. Inserted stage

**Stage 1H, humor safety gate (conditional: the draft is a humor, dry-wit, meme-format, or 大喜利 post for X, Threads, or another short social feed).** brand-safe-humor-and-meme-mechanics runs its Stage 0 evidence gate and its checking Stages 3 to 7 on the edited draft: Punch-Up-Only and off-limits check, Never Explain the Joke gate (including any self-reply), Word Economy and brand voice check, Evidence-Backed Emoji/Symbol Gate, and receipt and slot cap check. Skipped for every non-humor post, Note article, and page.

- When the draft has not been written yet, the author may use the skill's Stage 1 and Stage 2 to draft candidates first, inside the owning chain (C5 or C6), and then enter C19 with the chosen draft. C19 itself still never drafts from nothing.
- The skill's Brand Voice & House Style input is a generic slot. It is filled by the brand's own voice rules (for example from voice-system-builder). Carry the audience, voice and permitted targets from the accepted brief and dated evidence. Use the same audience in the reader and feed simulations. Test the actual references and language against the off-limits list, and omit symbols with unverified readings.

## 4. Handoff contracts

| Pair | Upstream output fields | Downstream required inputs | Acceptance check | Reject route | Owner gate |
|---|---|---|---|---|---|
| Stage 1 to Stage 1H | Edited draft, fact-check ledger, target channel, intended reader | Draft text, Brand Voice & House Style, Target Audience Cohort, Platform, Punch Targets; Cohort Emoji and Symbol Evidence when an emoji or symbol is proposed and the brand does not ban them; optional Off-Limits List, Meme Format Library, Receipt Store, Slot Cap | Draft is a humor, dry-wit, meme-format, or 大喜利 post; required slots present and dated | Missing Brand Voice & House Style, Target Audience Cohort, or required emoji evidence: `HOLD: Research Required` with each gap named, and the chain stops | None |
| Stage 1H to Stage 2 | Brand-Safe Humor Draft Packet: chosen draft, QC Gate Table, Emoji/Symbol Decision Log | Cleared draft plus the packet as the humor record | Every QC gate PASS; zero sentences after the punchline; emoji count within the evidence-backed limit (zero when uncertain) | Any gate FAIL: return to the author with the failed gate named; Punch-Up-Only or off-limits FAIL returns to the angle, not to a word fix | None |

## 5. Stop and Hold rules added

- **Missing inputs:** `HOLD: Research Required` from the skill's Stage 0 stops C19 until the named inputs arrive.
- **Loop limit:** at most 2 fix passes at Stage 1H, matching the v6 C19 rule for simulation stages; then hold and escalate to the owner.
- **Owner approval:** unchanged. Stage 6 keeps owner approval before publishing, and the chain never publishes.

## 6. Changes to the C19 record in v6 (read with this addendum)

- **Skill versions:** add brand-safe-humor-and-meme-mechanics v1.0.0.
- **Verification bar:** add "Stage 1H, when run: every QC gate PASS, zero post-punchline sentences, zero unverified emoji or symbols".
- **Expected deliverable:** AntiSlopPreflightPack adds the Brand-Safe Humor Draft Packet when Stage 1H runs.
- **Next-chain handoff:** unchanged.
- **Social execution output suite:** social-native-post-and-caption-writing may receive a humor draft that passed Stage 1H for placement in the wider post plan. No suite stage changes.

## 7. Inclusion check for the upgrade

| Check | Result | Note |
|---|---|---|
| I1 Real job-to-be-done | PASS | Quoted from the skill's stated job, source named in Section 1 |
| I2 Non-overlapping | PASS as upgrade | Same trigger need and exit as C19, so upgrade, not a new chain |
| I3 Complete skill path | PASS | Every named skill is on main with a version |
| I4 Handoff contracts | PASS | Section 4 covers both new pairs |
| I5 Zero bloat | PASS | Conditional stage, runs only for humor posts; no duplicate gate (no existing C19 stage checks punch direction, post-punchline text, or emoji reading) |
| I6 Stop and Hold gates | PASS | Section 5 |
| I7 Ends with handoff | PASS | C19 exit and next-chain handoff unchanged |
| I8 Model and tool neutral | PASS | No stage depends on a specific AI model or vendor tool |
| I9 Router fit | PASS | No routing row changes; Rows 10G and E16 still select C19 |

## 8. Verification status

Unverified. A C19 dry run with one humor draft (Stage 1H run) and one non-humor draft (Stage 1H skipped) should follow the merge, under the router Chain Verification Protocol.

## Skills Executed

- `skill-to-chain-expansion-audit` v1.0.1, aid-marketing-skills: PASS: merge-trigger audit of PR #45; decision EXISTING CHAIN UPGRADE PROPOSED; nine inclusion checks scored in Section 7.
- `decision-research-readiness-gate` v1.0.1, aid-marketing-skills: GO: audit evidence E1 (router v6 on main), E2 (skill inventory on main), E3 (PR #45 change set), and E7 (open pull request list) read from current repository state on 2026-12-29.
- Mechanical checks: aid_doc_check.py with the public repository boundary rule, and aid_release_gate.py as a doc deliverable, both run on this file before the pull request.
