# Chain Router v6.0.23: Testing Perception Flow Stimuli Before the Next Stage Uses Them

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

**Document:** Chain_Router_v6_0_23_PFM_Read_Aloud_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md)
**Scope:** Any brand. The active brand's voice and visual rules enter through the generic Brand Voice / House Style input slot.

## 1. Objective

Downstream copy and briefs start only from stimuli proven to move the target reader. Each stimulus is the actual scene, sentence, figure, or object the reader meets. Testing these before writing briefs and copy keeps the team from building a whole piece on a stimulus that leaves the reader where they started.

## 2. What changed

- Updated the pinned perception-flow version from v0.2.16 to v0.2.19 in [the research gate wiring note](Chain_Router_v6_1_Research_Gate_Wiring.md).
- Added the read-aloud entry condition to C2-TG-01 and C2-TG-03, to the C5-BS-01 contract in [the brand sheet entry wiring note](Chain_Router_v6_1_Brand_Sheet_Entry_Gate_Wiring.md), and to Router Section 7.11 for every other consumer. Chain 2 Stage 9 and Chain 5 Stage 2 also state the condition where those stages are described.
- Entry condition: `read-aloud.json` exists in the working record and matches the current sheet. Run `python3 skills/perception-flow/scripts/check_stimulus_read_aloud.py read-aloud.json sheet-data.json`; it must exit 0, meaning at least 8 of 10 target readers pass each of the seven stimuli.
- If the check fails, the next stage waits and the work returns to the [perception-flow read-aloud step](../skills/perception-flow/references/writing-stimuli.md). Discard each failing stimulus and write a new one from its transition. Do not add phrases to the old stimulus. Test the new one with ten readers.
- The foundation order remains Strategy, then Canonical Quadrant, then Brand Holotype Model, then Perception Flow Model, then the brief. No chain, stage number, or routing row is renumbered.

## 3. Affected handoffs

| Handoff | Chain | From | To |
|---|---|---|---|
| C2-TG-01 (existing, strengthened) | C2 | C2 Stage 5 brand-holotype and brand-holotype-check; C2 Stage 9 perception-flow | C2 Stage 9 `tagline` v0.1.5 |
| C2-TG-03 (existing, strengthened) | C2 | Row 9A front-door intake, reuse-freshness check, or Section 4C cascade | C2 Stage 9 `tagline` v0.1.5 Revalidation Mode |
| PF-RA-01 | C2 to C5, C6 | C2 Stage 9 perception-flow v0.3.4, directly or through C2 Stage 9 tagline | C2 Stage 9 locked `pfm-lock.md`, then C2 exit to C5 and C6 |
| PF-RA-02 | C5 | C5 Stage 3 Plan layer (perception-flow v0.3.4), run before the brief, or a saved locked Perception Flow | C5 Stage 2 Brief |
| PF-RA-03 | C5 | C5 Stage 3 Plan layer (perception-flow v0.3.4) | C5 Stage 4 Creative, including C5-CEP and C5-BS-01, C5-BS-02 |
| PF-RA-04 | C6 | Saved locked `pfm-lock.md` from perception-flow v0.3.4 | C6 Stage 2 Content architecture, Stage 4 Calendar, and Stage 5 Per article planning (including C6-CEP) |
| PF-RA-05 | C3, C4, C5, C6, C7, C8, C12, C13, C14, C15, C17 to C21 | Saved locked `pfm-lock.md` from perception-flow v0.3.4 | Stage 0 entry of C3, C4, C5, C6, C7, C8, C12, C13, C14, C15, C17, C18, C19, C20, and C21 |
| PF-RA-06 | C9, C10, C16 | Saved locked `pfm-lock.md` from perception-flow v0.3.4 | C9 audit verdict and recommendation; C10 public crisis statements and competitive responses; C16 memo or deck briefs and rewrites |
| PF-RA-07 | Any calling chain; Section 4A.1 | Saved or changed `pfm-lock.md` from perception-flow v0.3.4 (Section 4C) | `content-type-optimizer`, `monthly-marketing-calendar`, `social-execution-packet-spec`, and locked taglines and customer-facing slogans, in any calling chain |
| PF-RA-08 | Section 4D; C1, C11, and any other receiving stage | Saved locked `pfm-lock.md` from perception-flow v0.3.4 | Section 4D one-off and visual deliverables, and any other chain stage that receives or reuses a Perception Flow, including C1 and C11 |
| C5-BS-01 (existing addendum contract, strengthened) | C5 | C5 Stage 3 Plan layer (perception-flow), or the existing alternative C5 entries | Brand-sheet entry check |

**Update for Router v6.0.39 (2026-12-29):** The perception-flow pins in this handoff table now name v0.3.0, replacing v0.2.19, so each handoff uses the current Perception Flow Model.

**Update for Router v6.0.41 (2026-12-29):** The perception-flow pins in this handoff table now name v0.3.3, replacing v0.3.2.

**Update for Router v6.0.40 (2026-12-29):** The perception-flow pins in this handoff table now name v0.3.2, replacing v0.3.0.

## 4. Verification

The check was run with made-up test data:

| Case | Exit code |
|---|---|
| All seven stimuli pass with 8 of 10 readers | 0 |
| One stimulus passes with only 7 of 10 readers | 1 |
| A stimulus on the sheet differs from the tested text | 1 |
| The read-aloud record is missing | 2 |

This wiring is documented and has not yet been verified by an end-to-end dry run.

## Skills Executed

- `perception-flow` v0.2.19, aid-marketing-skills: PASS: stimulus writing rules, read-aloud test, and record checker read to define the handoff condition.
- `skill-to-chain-expansion-audit` v1.0.1, aid-marketing-skills: PASS: existing chains upgraded without renumbering, with an acceptance check and a return route for each handoff.
- `objective-first-rule-refactoring` v1.0.0, aid-marketing-skills: PASS: every added handoff starts with the reader objective.
- `plain-language-as-intelligence-test` v1.0.0, aid-marketing-skills: PASS: new text written in everyday words.
- `skill-engineering-quality-bar` v1.0.0, aid-marketing-skills: PASS: inputs, failure behaviour, versions, and references checked.
