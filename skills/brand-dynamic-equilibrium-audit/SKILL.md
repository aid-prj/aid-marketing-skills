---
name: brand-dynamic-equilibrium-audit
version: "1.0.1"
description: "Audit whether a brand maintains Dynamic Equilibrium by preserving Target and Benefit DNA while actively renewing 4P, screening for the three causes of premature brand decline and name-only renewal traps. Use during annual brand reviews, leadership handovers, or before a brand renewal. For evaluating a new-category brand extension, see brand-extension-fit."
---

# Brand Dynamic Equilibrium Audit

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

Layer: Layer 1 brand-agnostic domain capability. Brand DNA records, 4P history, and equity metrics enter through generic input slots.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective

Prevent brands from dying prematurely: either from leaving 4P stagnant until it becomes obsolete, or from resetting brand DNA every time a brand manager rotates. This audit checks whether a brand sustains Dynamic Equilibrium so brand memory compounds into multi-year profit rather than cancelling itself out.

Source basis: Daisuke Otobe, 『ブランディングの文法』 (Sendenkaigi, 2026), Chapter 2-2, pp. 80-85 (Structure and Mechanism of profit, memory compounding, name-only reuse ban, Brand ROI alignment) and Chapter 2-5, pp. 118-124 (Dynamic Equilibrium and the three causes of premature brand lifecycle decline).

## Required Evidence Inputs

| Input Slot | Required | What Counts as Sufficient Evidence |
| --- | --- | --- |
| Locked Brand DNA | Yes | Current Brand Holotype Model (specifically Target Consumers, Benefit, and Equity) or documented baseline brand definition. |
| 3-Year 4P and Campaign History | Yes | Dated record of Product, Price, Place, and Promotion changes (or lack of changes) over the past 2-3 years, plus any proposed renewal brief. |
| Brand Equity & Business Trend | Yes | Multi-year trend in awareness/association/repeat/margin or unit price, plus agreed finance definition of Brand ROI if ROI is being debated. |

### Failure Behaviour
Set the look-back period by how often this category renews its product, price, channels and communication; three years is the usual case. For a brand younger than that, audit from its launch. State the period used. For a service or an organisation, read the 4P as what people receive, what they give up for it, where they get it and how they hear of it.

If Locked Brand DNA or the 4P history is missing, stop and output `HOLD: Research Required` naming the missing records. Never score Dynamic Equilibrium from a single ad or an undated summary.

## Core Rules

1. **Separate Product Lifecycle from Brand Lifecycle (pp. 118-119).**
   - Objective: keep the brand alive across multiple product generations.
   - Physical products and technologies inevitably decline; a brand (Meaning/Benefit) has no fixed biological lifespan if managed in Dynamic Equilibrium.

2. **Verify Dynamic Equilibrium: constant DNA, actively renewed 4P (pp. 119-121).**
   - Objective: preserve memory compounding while adapting to changing consumer environments, channels, and cultures.
   - **Must stay constant:** core Target and Benefit DNA.
   - **Must actively renew:** 4P execution (product formulation/format, pricing structure, distribution channels, communication expression).

3. **Screen for all three causes of premature brand decline (pp. 121-123).**
   - Objective: catch the exact failure mode before approving an annual plan or renewal.
   - **Cause 1 - Outdated 4P (Stagnation):** DNA is intact, but Product, Price, Place, or Promotion has not evolved with modern usage or channels.
   - **Cause 2 - Careless DNA Stretch or Dilution:** Target or Benefit was stretched arbitrarily to chase short-term volume, blurring what the brand means.
   - **Cause 3 - 4P-First Reverse Flow:** trendy 4P tactics (new channels, viral formats, gimmicky SKUs) were launched without deriving from Target and Benefit, breaking Brand Syntax Model order.

4. **Enforce the hard ban on Name-Only Reuse (pp. 81-84).**
   - Objective: protect memory compounding (the long-tail accumulation of consistent benefit communication across years, p. 83) and avoid self-cancelling spend.
   - Backstop: if a renewal proposal keeps an existing brand name solely for its awareness while replacing its core Meaning/Benefit, flag `FAIL: NAME_ONLY_REUSE_TRAP`. Erasing entrenched old meaning while building a conflicting new meaning costs more than launching a new brand name (p. 84).

5. **Connect brand health to profit Structure and Mechanism, and align Brand ROI definitions (pp. 80-85).**
   - Objective: defend multi-year brand consistency in CFO-ready terms.
   - Verify whether added meaning still supports price minus cost margin (Structure, pp. 80-81) and whether consistent benefit messaging is compounding year-over-year memory rather than resetting every fiscal year (Mechanism, pp. 81-83).
   - If Brand ROI is disputed, require explicit alignment with finance on both numerator (sales vs profit, single-period vs multi-year carryover) and denominator (media only vs full 4P/store/packaging cost; pp. 84-85).

## Procedure

1. **Validate inputs.** Issue `HOLD: Research Required` if DNA or multi-year 4P history is missing.
2. **Audit DNA Continuity (Target & Benefit):** compare current and proposed Target/Benefit against the 3-year baseline. Check for Cause 2 (Careless DNA Stretch) and `NAME_ONLY_REUSE_TRAP`.
3. **Audit 4P Renewal Cadence:** inspect Product, Price, Place, and Promotion changes over 3 years. Check for Cause 1 (Outdated 4P) and Cause 3 (4P-First Reverse Flow).
4. **Check Profit Structure & Memory Compounding:** evaluate whether communication consistency supports multi-year memory accumulation and margin defense, and note any unresolved Brand ROI numerator/denominator mismatch.
5. **Issue Scorecard Verdict:** assign `PASS` (Dynamic Equilibrium intact), `WARN` (partial drift requiring targeted 4P refresh or DNA tightening), or `FAIL` (active decline cause or name-only reuse trap) with concrete next actions.

## Output Template

```markdown
# Brand Dynamic Equilibrium Audit Scorecard
- **Overall Verdict:** PASS | WARN | FAIL
- **DNA Continuity (Target & Benefit):** [Intact | Stretched | Replaced]
- **4P Renewal Health:** [Active & Aligned | Stagnant | Reverse-Flow]
- **Three Premature-Decline Causes Screen:**
  1. Outdated 4P: CLEAR | WARN | FAIL ([evidence])
  2. Careless DNA Stretch: CLEAR | WARN | FAIL ([evidence])
  3. 4P-First Reverse Flow: CLEAR | WARN | FAIL ([evidence])
- **Name-Only Reuse Trap Check:** CLEAR | FAIL: NAME_ONLY_REUSE_TRAP
- **Memory Compounding & Brand ROI Alignment:** [Assessment + finance numerator/denominator note]
- **Recommended Actions (max 3):**
  1. [DNA protection action]
  2. [4P renewal action]
  3. [Governance / handoff action -> `brand-holotype` or `brand-management-role-and-process-design`]
```

## Worked Example (Generic)

- **Input:** 18-year-old herbal bath-salt brand ("Mori Soak") whose locked DNA is "helping busy caregivers unwind in 15 minutes before sleep." Over 3 years, packaging and drugstore displays never changed, while a new manager proposes keeping the name "Mori Soak" to launch an energizing morning sports-recovery line for marathon runners.
- **Audit Result:** `FAIL`. Cause 1 (Outdated 4P: stagnant retail/packaging) = WARN; Cause 2 (Careless DNA Stretch) = FAIL; `NAME_ONLY_REUSE_TRAP` = FAIL (keeping name awareness while reversing meaning from sleep unwinding to morning athletic energy).
- **Action:** Reject name reuse for the morning sports concept (launch under a separate brand if pursued); keep Mori Soak's sleep-unwinding DNA intact and renew 4P via modern refill pouches, e-commerce gifting sets, and evening ritual retail displays.

## Cross-References

- [Page-cite verification](references/sources.md): records the printed pages checked for this skill.
- `brand-holotype`: holds the locked DNA audited by this skill.
- `brand-management-role-and-process-design`: embeds this audit into annual brand planning and manager handovers.
- `brand-extension-fit`: evaluates whether a specific proposed new-category extension fits existing brand equity.
- `brand-syntax-model`: restores Concept-to-4P order when Cause 3 (4P-First Reverse Flow) is detected.

## Layer 2 Overlay Note

A project overlay supplies only the brand's locked Brand Holotype Model, internal 3-year campaign archive, and finance-approved ROI definitions through the input slots.
