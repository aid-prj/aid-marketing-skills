
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: this skill | Skill: Funnel Measurement Trust Check (Pre-Diagnosis Tracking, Denominator & Power Audit) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.5 (2026-12-28) | Scope: mandatory pre-diagnosis measurement integrity gate for Japanese in-house corporate marketing, growth, e-commerce, and B2B demand-generation teams operating Chain C3 (and pre-experiment checks in Chain C11).
Scope statement: this skill audits whether reported funnel numbers can be trusted before any constraint diagnosis (`constraint-closest-to-sales`, `kpi-tree`), page diagnosis (`landing-page-conversion-diagnosis`), fix specification (`landing-page-section-blueprint`), or split test (`ab-testing`) runs. It checks event definitions, tracking and CRM sync integrity, attribution and traffic-mix comparability, denominator drift, and statistical sample power. It does NOT diagnose buyer psychology, rewrite landing pages, or design A/B test variants. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CI1: Are exact system-of-record names, event triggers, and numerator/denominator formulas listed for every funnel step in Field 1?
- CI2: Were all six tracking failure modes in Field 2 checked and tagged without guessing?
- CI3: Did Field 3 separate true conversion drops from channel-mix or attribution-model shifts?
- CI4: Did Field 4 reconcile web analytics conversion counts against CRM or order records and flag any >10% gap?
- CI5: Did Field 5 compute explicit sample size and test duration from verified volume rather than assuming an A/B test is viable?
- CI6: Does Field 6 issue one exact verdict, stopping diagnosis as a final judgment whenever numbers are untrusted, and, when the verdict is `UNTRUSTED` (>10% CRM mismatch, tracking break, or denominator distortion), append the bannered **Provisional Bottleneck Hypothesis Preview** (`[暫定仮説プレビュー：計測修正完了まで最終判断は保留]`) alongside the prioritized tracking-fix ticket list and re-audit date?
- CI7: Is the delivered sheet completely free of internal IDs, evidence tags, seat names, and knowledge-state caveats?

## F5 Exclusions
- Does NOT diagnose why buyers fail to convert (that belongs to `constraint-closest-to-sales` and `landing-page-conversion-diagnosis`).
- Does NOT design landing-page sections or copy fixes (that belongs to `landing-page-section-blueprint`).
- Does NOT design or analyze A/B test variants (that belongs to `ab-testing`).
- Does NOT modify tag managers, analytics properties, or CRM webhooks directly; it produces the audit record and fix specification.

## F6 No additions rule
No extra fields beyond Fields 1 to 6. No speculative buyer-psychology claims before measurement trust is established. No invented traffic or conversion figures.

## F7 Deviation classes
- Class A (Hard fail): Clearing a funnel for diagnosis when >10% unexplained analytics-to-CRM discrepancy or broken conversion tracking exists; recommending an A/B test on an underpowered step without flagging sample duration; inventing missing analytics figures.
- Class B (Structural fail): Omitting denominator drift check; failing to separate channel-mix shift from step conversion drop; skipping any of the six Field 2 failure modes.
- Class C (Formatting fail): Missing copy-pasteable Markdown summary (or unverified optional PNG card when requested); leaking internal tags or skill IDs onto the delivered sheet.

## F8 Reader layers
- **Working record (internal):** Full Fields 1 to 6 with raw export dates, discrepancy percentages, power math, and F4 self-check log.
- **Delivered sheet (client/executive-ready):** Clean 1-page Measurement Trust Summary and PNG visual card in plain business Japanese (or English when requested), free of internal IDs, evidence tags, and caveats.

## F9 Internal self-check gate
Run CI1 to CI7 before delivery. Any Class A or Class B failure halts handoff to `constraint-closest-to-sales` until resolved.

## F10 Test hooks
- Test 1 (Mix-shift illusion): Site-wide CVR fell from 2.4% to 1.6% after a new YouTube/display campaign doubled top-of-funnel sessions while search CVR held steady at 3.1%. Verify Field 3 and Field 4 catch the denominator expansion and prevent an unnecessary LP redesign.
- Test 2 (Broken CRM sync): The web analytics platform shows 180 form submits but CRM shows 92 MQLs (49% gap) after a form-domain migration. Verify Field 6 returns `UNTRUSTED - INSTRUMENTATION FIX REQUIRED BEFORE DIAGNOSIS`.
- Test 3 (Low-volume B2B step): Enterprise LP gets 300 visits/week at 2.0% CVR (6 leads/week) and team wants to A/B test a 15% relative lift. Verify Field 5 flags `UNDERPOWERED FOR A/B TEST` and prohibits a noisy split test.

## F11 No leakage
Never expose `this skill`, `[SUPPLIED]`, `[PUBLIC]`, `[Local]`, `HOLD`, `CI1-CI7`, or internal workflow jargon on any delivered sheet or visual card.

## F12 Custody
Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized when adding or renaming skills.

## Elements
- Six-mode tracking and instrumentation integrity checklist.
- Denominator-drift and cross-system (>10% variance) reconciliation gate.
- Two-proportion statistical power and A/B feasibility calculator gate.
- Three-state trust verdict (`TRUSTED`, `PROVISIONAL`, `UNTRUSTED`).

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `funnel-measurement-trust-check` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the brand palette (else neutral greys) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
