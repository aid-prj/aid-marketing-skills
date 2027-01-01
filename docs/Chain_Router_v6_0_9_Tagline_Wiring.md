# Chain Router v6.0.9: Connecting Taglines to Brand Definition and Strategy Changes

**Controlling rule for every stage.** Apply the [agency policy](creative-decisions.md#agency-decisions-take-precedence) before any audience-facing decision or rewrite. The agency finds the examples and chooses tactics. The person picks the examples before anything creative is made, so wait at that pick. Ask once about finished alternatives. If nobody can answer continue unapproved drafts, never spend, send or publish. Start [ad production](ad-production.md) on any ad request, even without a brief.

> **Creative decisions take precedence over automatic continuation.** Apply the [creative decision procedure](creative-decisions.md) to every creative choice and rewrite in this path. Set the brand direction first, open real examples and show one linked, illustrated board. Ask once and wait, or state and use the recommendation when choice is explicitly delegated or the run is unattended. Trace the new options to the selected examples. Keep all safety and release checks.

> **Run-on rule (2026-12-29):** continue the working draft. Preserve the status of every hold, authorization and consent check. See Section 0R of [the chain router](./Marketer_Problem_Spectrum_Chain_Router_v6.md).

**Document:** Chain_Router_v6_0_9_Tagline_Wiring
**Date:** 2026-12-29 (JST)
**Applies to:** Marketer_Problem_Spectrum_Chain_Router_v6 (docs/Marketer_Problem_Spectrum_Chain_Router_v6.md)
**Scope:** Any brand. The active brand's voice and visual rules enter through the generic Brand Voice / House Style input slot.

## 1. Objective

Customers should see one promise that accurately reflects what the brand offers today. Connecting tagline creation to the completed brand definition keeps the team from starting a separate round of copy brainstorming, and rechecking the existing line after a strategy change keeps an outdated promise out of new marketing.

This update solves two needs for corporate marketers:

1. 「ブランド定義が完成したので、そこから直接タグラインを作ってほしい」 After finishing the brand definition, the team receives tagline options derived directly from it.
2. 「戦略やポジショニングが変わったが、今のタグラインはまだ使えるか。ほかにどんな選択肢があるか」 After a strategy or positioning change, the team receives a review of the current tagline and alternatives, and the owner decides.

## 2. Creating a tagline after defining the brand

For creation and Row 9A revalidation, a return to C2 Stage 5 follows [Section 0B](Marketer_Problem_Spectrum_Chain_Router_v6.md#0b-strategy-before-every-brand-sheet). Reuse the current approved strategy, complete any missing strategy decisions, then establish market, target and benefit before the brand sheet and Perception Flow Model. Resume the brief and tagline checks with the updated evidence.

Chain 2 Stage 9 now runs perception-flow, then `tagline` v0.1.5, before saving the brand records and handing them to campaign and content work. In the Brand-to-Copy Chain, this is Stage 3: brand-holotype -> perception-flow -> tagline.

| Handoff part | What is passed or decided |
|---|---|
| Inputs | The completed Brand Holotype Model sheet that passed brand-holotype-check; the completed Perception Flow with its Stimulus 1 and underlying benefit proposal; the Perception Flow's Step 9 reality check record; the exact current tagline, if one exists |
| Output | A **Tagline Derivation & Challenger Sheet** with a shortlist: the Lead Challenger (or Recommended Tagline) and distinct passing Alternative Readings. Aim for about three lines in total unless the brief asks otherwise. Never add lines to fill a quota. The owner approves one line, which is saved in `brand-voice-lock.md` for later campaign and content work |
| One idea per line | Each tagline carries one positive promise in the customer's voice, because readers glance at it and need to remember it. Supporting ideas move to the bio or sub-line |
| Missing or outdated brand sheet | Stop with `HOLD: Research Required`, name the problem, and return to Chain 2 Stage 5 to write or refresh the brand sheet. If the brand sheet is current but the Perception Flow needs work, return to perception-flow |

## 3. Rechecking an existing tagline

Front-door Row 9A handles the question about an existing tagline or customer-facing slogan that may be outdated after a strategy or positioning change. The same path applies when the reuse-freshness check marks a locked tagline or slogan `Possibly Stale`.

In the living-doc dependency cascade (Router Section 4C), locked taglines and customer-facing slogans are Tier 2 items that depend on `strategy-and-target-lock.md`, `brand-holotype-lock.md`, and `pfm-lock.md`. Their Originating Process is **`tagline` v0.1.5 Revalidation Mode**.

This mode checks that the brand sheet and Perception Flow are current, compares the old and current customer benefits, and tests the existing line alongside new candidates. It gives the owner a ranked shortlist of about three supported lines with one recommendation and never declares a winner. The owner chooses. Until the owner chooses, the tagline is on hold and is not used in new deliverables. An existing line is replaced only after independent review and owner approval.

## 4. Where the changes are

- Chain 2 Stage 9 and Router Section 7.8: the sequence and the handoff contracts.
- Router Section 2.3 Row 9A and front-door-triage v0.4.3: the entry for rechecking an existing tagline.
- Router Section 4C: the dependency cascade.
- docs/Chain_Router_v6_1_L0_Reuse_Freshness_Gate_Wiring.md: the return path for a possibly outdated locked tagline or slogan.

This wiring is documented and has not yet been verified by a dry run.

## Skills Executed

- `tagline` v0.1.4, aid-marketing-skills: PASS: required inputs, delivered output, and Revalidation Mode read to define this wiring.
- `reuse-freshness-gate` v1.0.0, aid-marketing-skills: PASS: freshness verdicts and return to the Originating Process read for the revalidation route.
- front-door-triage v0.4.3, aid-marketing-skills: PASS: Row 9A and the tagline dependency synced with the router.
