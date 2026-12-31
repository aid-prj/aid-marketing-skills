## F2 Source pin and evidence discipline
- Basis: CTA achievement reader test standard (2026-12-29), paired with the upstream producer `deliverable-objective-and-cta-definition` v1.0.0, gated by `decision-research-readiness-gate`, grounded in the Target Reader of `brand-holotype`, complementary to `output-quality-reader-simulator-ja`, and handed to `publishing-qa`.
- Evidence labels (working record only): `[SUPPLIED]` a dated record the requester provides; `[LOCKED]` a field fixed by the upstream locked brief; `[SIMULATED]` a persona verdict produced by this test; `[MISSING]` a required input not supplied.
- Discipline:
  1. **Action beats approval.** A reader who finds the piece useful, clear, or pleasant but does not execute the Target CTA is `NOT_ACHIEVED`.
  2. **"Maybe later" is failure.** Saving for later, bookmarking, "might try it next week", or "would consider it" always counts as `NOT_ACHIEVED`.
     This rule applies to the locked step the reader can take at the moment of contact. Where the final act can only happen later or in another place, postponing that final act is not the failure; not taking the locked step is.
  3. **Cold reading only.** Each persona reads the full deliverable exactly as a real reader would see it, with zero author-supplied explanation, context, or intent notes.
  4. **Skeptical by default.** Personas are time-poor and skeptical. Polite, agreeable, or sycophantic personas and rubber-stamp passes are prohibited.
  5. **Root cause over surface edits.** A FAIL is traced to the upstream process or skill gap that produced the friction, never closed with surface copy tweaks alone.
  6. **Model-agnostic and tool-agnostic.** The test never names or requires a specific AI model, vendor, or tool.

## Worked Example (brand-agnostic)
Input: the generic B2B SaaS scheduling company from the `deliverable-objective-and-cta-definition` worked example. Target Reader: operations manager at a mid-size services firm, burned by two broken spreadsheets, distrusts vendor demos. Deliverable: blog article. Locked Target CTA: download the one-page weekly shift coordination template.

Personas (abridged): P01 senior operations director, desk deep read, high skepticism; P02 operations manager, mobile skim between meetings, 1 minute; P03 coordinator promoted last quarter, moderate skepticism; P04 multi-site manager, prior failed spreadsheet rollout; P05 budget holder who forwards articles to the team; and P06 to P10 varying urgency, skepticism, and context inside the same Target Reader.

Illustrative result: 7 / 10 (70%) : FAIL.
- P02 `NOT_ACHIEVED`: drop-off at "Our platform unifies workforce orchestration across distributed teams." Reason: jargon with no link to this week's schedule.
- P04 `NOT_ACHIEVED`: drop-off at "Book a demo to see it in action." Reason: a second CTA asks for a sales call the reader distrusts.
- P07 `NOT_ACHIEVED`: "Looks useful, I'll save it for later." Reason: maybe later counts as `NOT_ACHIEVED`.

Root-Cause Friction Map (abridged):
| Cluster | Failure category | Personas | Upstream process or skill gap | Required upstream revision |
|---|---|---|---|---|
| Jargon opening | cognitive load or jargon | P02 | `article-outline-ja` opening and `line-editing-ja` clarity | Open on the reader's weekly scheduling pain in plain words |
| Second CTA | objective or CTA drift from the locked brief | P04 | `deliverable-objective-and-cta-definition` anti-goals not enforced in drafting | Remove the demo CTA; keep only the template download |
| No reason to act now | missing next-step friction removal | P07 | `perception-flow` reader state progression | Show the template in use on next week's schedule before the CTA |

Directive: `STOP: FAIL: CTA Achievement Below 90%`. Return to the named upstream skills, revise, then run a fresh cold re-test across all 10 personas until at least 9 / 10 (90% or more) `ACHIEVED`.
