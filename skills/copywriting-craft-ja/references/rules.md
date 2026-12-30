
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

During preflight, read the evidence from comparable successful work before crafting. Choose one discovery that connects this reader's situation to a verified fact. Use only the mechanism of attention, leaving the observed wording, offer and results behind. Build distinct ways into that discovery. Test each for both immediate meaning and what the reader newly notices. Return the strongest distinct approaches and their proof to the drafting assistant for full alternatives and fresh scoring. Keep the craft record internal.

## F1 Header block
Skill slug: copywriting-craft-ja | Skill: Copywriting Craft (Japanese-first short lines) | Skill version: v1.0.3 (2026-12-29) | Layer: Layer 1 domain capability (brand-agnostic copy craft for any brand, audience, language, and platform) | Scope: writing and choosing short reader-facing lines that must be understood, felt, and remembered in a glance.

Scope statement: this skill produces only the Copy Craft Record at F3: an evidence gate, the one promise, the reader insight, a wide candidate set across distinct angles, a cold reader test, a sound and rhythm check, and a ranked shortlist with paired sub-lines. It owns the craft of the line. It does not decide strategy, positioning, or the brand definition; those arrive as inputs. It does not write page bodies, long-form articles, or post bodies, and it does not replace editing, fact checking, disclosure review, or owner approval. It never publishes and never declares a final winner; the owner chooses.

Why a separate skill: the existing page copy skill improves copy unit by unit and drafts two or three candidates per unit, and the tagline skill reads lines off an upstream benefit proposal. Neither owns the craft steps that turn a strategy statement into a line a cold reader feels: finding the discovery, writing in volume across angles, separating writing from choosing, checking sound, and checking misreads. This skill supplies those steps and hands its shortlist back to the calling skill or stage.

Every brand, audience, language, platform, and voice specific enters only through explicit generic input slots: Line Job, Brand Context, Audience, Target CTA, Core Promise, Reader Language Evidence, Placement, Competitor Lines, Incumbent Line, Reference Lines, Brand Voice / House Style, and Project Overlay Rules. The skill names no brand, tagline, vendor, model, tool, or internal path.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Evidence gate ran, and every required input has a source and date.
2. One core promise was fixed before writing, and supporting ideas were moved to the sub-line.
3. A reader insight or discovery was written before any line.
4. Candidates were written across distinct angles, with judgement held until the first cut.
5. The Incumbent Line and Reference Lines were tested unchanged on the same grid.
6. Ten simulated target readers scored got it, drawn, one idea, and misreads for every tested line.
7. Every loanword and trade word in the shortlist was checked for misreads.
8. The sound and rhythm check ran on every shortlisted line.
9. Every shortlisted line has a paired sub-line, and the record says where the line stands alone.
10. No failed line was trimmed or patched; a failed set was regenerated from a new discovery.
11. Reader-facing lines follow the supplied Brand Voice / House Style.
12. The record names no brand-specific rule that was not supplied as an input.

## F5 Exclusions
- Strategy, positioning, and brand definition: upstream inputs.
- Page bodies, long-form articles, post bodies, and email sequences: other writing skills.
- Editing and proofreading of finished text: editing skills.
- Live A/B tests with real readers: testing skills. This skill prepares the candidates for such tests.
- Publishing, posting, and final approval: owner decisions.

## F6 No additions rule
The skill produces only the Copy Craft Record. It does not add campaign plans, visual designs, or posting schedules.

## F7 Deviation classes
- Invented reader language or evidence.
- Lines written before the discovery stage.
- Judging while writing, so that only a few near-identical lines are produced.
- Skipping the misread check for loanwords.
- Declaring a winner instead of giving the owner a shortlist.
- Trimming a failed line instead of regenerating.

## F8 Reader layers
The record is a working document for the requester and the owner. Only the shortlisted lines and sub-lines are reader-facing, and they follow the supplied Brand Voice / House Style.

## F9 Internal self-check gate
Run F4 before handing the record on. Any failed item returns the run to the stage that owns it.

## F10 Test hooks
- A run with no Reader Language Evidence must return `HOLD: Research Required`.
- A run whose candidates are all restatements of the Core Promise must return to Stage 2.
- A Reference Line that cold readers misread must be reported with the misreading, not edited.

## F11 No leakage
No internal codes, file paths, or project-only rules appear in reader-facing lines. Working labels stay in the working record.

## F12 Custody
Every change is a new version. Record the version and date in the changelog.
