
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: this skill | Skill: Positioning Conflict Resolution (Multi-Framework Positioning Tie-Break Protocol) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.2 (2026-12-28) | Scope: reusable positioning reconciliation gate for Japanese in-house corporate marketing and brand teams (B2B, B2C, SaaS, multi-product, and corporate brand rebuilds) operating Chain C2.
Scope statement: this skill takes the completed outputs of `obviously-awesome-positioning`, `ries-trout-positioning`, and `differentiate-or-die` (plus buyer and competitive evidence from `jobs-to-be-done-demand`, `jobs-based-competition`, and `kantar-meaningful-different-salient`), classifies every divergence as either a complementary layer split or a genuine strategic collision, resolves collisions using a fixed four-tier evidence-weighted tie-break hierarchy, and produces one reconciled positioning contract that feeds directly into `brand-holotype` (Brand Holotype Model). It does not invent new positioning doctrines, does not author the eight elements of the Brand Holotype Model itself, and never blends incompatible claims into a diluted compromise. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- CI1: Are all supplied upstream positioning outputs (`obviously-awesome-positioning`, `ries-trout-positioning`, `differentiate-or-die`) recorded verbatim in Field 1 without distortion?
- CI2: Is every divergence in Field 2 classified strictly as `ALIGNED`, `COMPLEMENTARY LAYER`, or `GENUINE COLLISION`?
- CI3: Did every `GENUINE COLLISION` pass through Tiers 1 to 4 in strict order, with zero blended compromises?
- CI4: Does Field 4 explicitly name what is sacrificed, and is every proof point grounded in supplied or public evidence?
- CI5: Is `Brand Holotype Model` written in full everywhere (never abbreviated), and does Field 5 hand off cleanly to `brand-holotype` without authoring the eight Brand Holotype Model elements prematurely?
- CI6: Does Field 6 issue one exact verdict matching the evidence state?
- CI7: Is the delivered sheet completely free of internal IDs, evidence tags, seat names, and knowledge-state caveats?

## F5 Exclusions
- Does NOT run `obviously-awesome-positioning`, `ries-trout-positioning`, or `differentiate-or-die` from scratch.
- Does NOT author the eight elements of the Brand Holotype Model (that belongs to `brand-holotype`).
- Does NOT check a drafted Brand Holotype Model (that belongs to `brand-holotype-check`).
- Does NOT invent taglines, ad copy, or creative concepts.
- Never resolves a positioning conflict by averaging or combining two mutually exclusive claims into one vague umbrella statement.

## F6 No additions rule
No extra fields beyond Fields 1 to 6. No invented scoring rubrics or arbitrary point weights outside the four-tier hierarchy in Field 3. No unrequested creative copy or channel plans.

## F7 Deviation classes
- Class A (Hard fail): Blending two conflicting positioning claims into a compromise; letting internal preference override Tier 1 buyer evidence; authoring Brand Holotype Model elements inside this skill; abbreviating Brand Holotype Model.
- Class B (Structural fail): Skipping a tier in Field 3; omitting explicit sacrifices in Field 4; proceeding to `brand-holotype` when Tier 1 buyer evidence is absent.
- Class C (Formatting fail): Missing copy-pasteable Markdown summary (or unverified optional PNG card when requested); leaking internal tags or skill IDs onto the delivered sheet.

## F8 Reader layers
- **Working record (internal):** Full Fields 1 to 6 with source tags, collision trace, and F4 self-check log.
- **Delivered sheet (client/executive-ready):** Clean 1-page Positioning Reconciliation Summary and PNG visual card in plain business Japanese (or English when requested), free of internal IDs, evidence tags, and caveats.

## F9 Internal self-check gate
Run CI1 to CI7 before delivery. Any Class A or Class B failure triggers an immediate rewrite before handoff to `brand-holotype`.

## F10 Test hooks
- Test 1 (Category collision): `obviously-awesome-positioning` recommends big-fish-small-pond in an existing B2B SaaS category while `differentiate-or-die` proposes a new category term. Verify Tier 1 buyer evidence and Tier 3 rule (2) settle the collision without blending, or escalate to Tier 4 if tied.
- Test 2 (Complementary split): `obviously-awesome-positioning` sets the market category, `ries-trout-positioning` sets the mental route against the incumbent, and `differentiate-or-die` names the proof-backed differentiating idea. Verify Field 2 marks them `COMPLEMENTARY LAYER` and synthesizes them cleanly into Field 4 and Field 5.
- Test 3 (Missing buyer evidence): All three positioning drafts come from internal workshops with zero buyer interviews or win/loss data. Verify Field 6 returns `HOLD - BUYER EVIDENCE REQUIRED`.

## F11 No leakage
Never expose `this skill`, `[SUPPLIED]`, `[PUBLIC]`, `[Local]`, `HOLD`, `CI1-CI7`, or internal workflow jargon on any delivered sheet or visual card.

## F12 Custody
Every update is saved as a new semantic version with a changelog entry and is never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized when adding or renaming skills.

## Elements
- Five fixed comparison dimensions across the three positioning frameworks.
- Four-tier evidence-weighted tie-break hierarchy (Buyer-Evidence Disqualification, Role-Authority Partition, Strategic Defensibility Tie-Break, Owner Trade-Off Escalation).
- Six-line Reconciled Positioning Contract with mandatory Explicit Sacrifices.
- Direct handoff mapping into `brand-holotype` (Brand Holotype Model).

## Terminal output: Dual-Mode Output (Markdown default + optional PNG visual card) / 最終出力：デュアルモード出力（Markdown標準＋任意PNGカード）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (完了条件・デュアルモード出力ルール / UX-LIB-01):**
A run of `positioning-conflict-resolution` operates in **Dual-Mode Output**:
1. **Default Mode (Multi-Stage Chains & Text-Only Runtimes):** Deliver a clean, copy-pasteable Japanese Markdown executive memo and structured table ready for corporate ringi (稟議), chat/email alignment, or slide drafting. A text-only runtime completes cleanly in Default Mode and never aborts for lack of image rendering.
2. **Optional Visual Card Mode (PNG):** When explicitly requested by the user or at final chain exit in a runtime that supports image rendering, render a 1-page visual-summary card (`PNG`) matching the brand palette (else neutral greys) and visually inspect it for legibility, zero clipping, and zero overlap before delivery.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
