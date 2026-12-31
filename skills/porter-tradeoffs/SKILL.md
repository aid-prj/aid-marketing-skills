---
name: porter-tradeoffs
version: "0.7.1"
description: "Diagnoses whether a company's stated strategy is a real strategy in Porter's sense, only operational effectiveness, or straddling, and says what to fix first. Use when someone asks whether a strategy is really a strategy, whether rivals could copy it, or what it trades off. It does not design a new strategy."
metadata:
  version: "0.7.1"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, ask once and wait unless delegated or unattended. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

Part 1 of 4 - porter-tradeoffs v0.7.1 (SKILL.md, Header through Procedure Step 4)

---
name: fw-sc-005-porter-tradeoffs
description: Diagnose whether a company's stated strategy, given its activities as of a date, is a real strategy in Michael E. Porter's sense ("What Is Strategy?", HBR 1996), only operational effectiveness, or straddling, and say where it is weak, including which weakness to fix first and in which direction. Use when someone asks whether a company's or business unit's strategy is "really a strategy", whether rivals could copy it, what it trades off, how its activities fit, why a strategy is blurring, or what to fix first; also to map an activity system for a diagnosis, and for plain follow-ups on a diagnosis, such as a short memo to the CEO or a question to ask at a management meeting. It does not design a new strategy or choose between named options on their economics.
version: 0.7.0
---
# Porter trade-offs / What Is Strategy? (v0.7.0)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Objective and Test (STAC)

- **Specific:** Diagnose whether a company's or business unit's stated strategy (given its real activities as of a date) is a genuine strategy in Michael E. Porter's sense, only operational effectiveness (OE), or straddling, identifying which weakness to fix first and in which direction.
- **Testable:** Output passes when (1) Procedure Steps 0 through 11 execute in order on the supplied dated activity record, (2) every activity is sorted strictly into OE vs. strategic positioning with explicit trade-offs and copier costs, (3) diagnosis never invents a new strategy or chooses between options on unbriefed economics, and (4) missing company activity records or dates trigger `HOLD` rather than generic commentary.
- **Achievable:** Rigorous Porter activity-system diagnostic grounded exclusively in supplied dated activities.
- **Consistent:** Preserves every existing Procedure step (Steps 0-11) and all `references/` rules verbatim.

## Primary Frameworks

1. **What Is Strategy? (Operational Effectiveness vs. Strategic Positioning, Trade-Offs, and Activity-System Fit)** - Michael E. Porter, "What Is Strategy?", *Harvard Business Review*, Vol. 74, No. 6, pp. 61-78, Nov-Dec 1996. *Governs:* Steps 1-11 verbatim: separating OE from positioning (pp. 61-64), identifying the source of position (pp. 65-68), testing trade-offs and straddling (pp. 65, 68-70), and evaluating activity-system fit (pp. 70-75).
2. **When Not to Use:** Do not use to design a brand-new strategy from scratch or pick between options on financial modeling (this skill diagnoses an existing stated strategy and activity system only).

## Framework Operational Gates (Mandatory Before Release)

1. **Porter 1996 Trade-Off & Non-Straddling Gate**: Before issuing the final diagnosis across Steps 1-11, verify every activity is classified as Operational Effectiveness (OE) vs. Strategic Positioning and test for incompatible trade-offs. PASS: >= 1 explicit trade-off (what the firm deliberately chooses NOT to do and why copying hurts rivals) is verified from dated activities, OR the strategy is explicitly diagnosed as `OE only` or `straddling` with the #1 weakness to fix first; FAIL: calling a slogan or incompatible straddling activity set a valid strategy -> FAIL and re-run Steps 2-5. Library operating threshold (not from Porter): the >= 1 explicit trade-off rule is a library minimum, not a count stated by Porter.

## Procedure
Work through the steps in order. Steps 3 to 7 can loop: a fact found in one step often changes another.

### Step 0. Frame the case
- Write the as-of date, the unit and the stated strategy (quoted or closely paraphrased, with source). (the library)
- **Sort the material into three classes** (the library). This matters most for disclosure material (有価証券報告書, 統合報告書, 中期経営計画, 決算説明資料), where nearly everything is the company's own statement:
  - **Fact**: reported figures and verifiable operating facts: segment sales and profit, store, plant or route counts, own or outsourced plants, product counts, channel mix, headcount, prices, contracts. Cite source and page. A figure the company reports is a fact; do not tag it as a claim because the company reported it.
  - **Company claim**: management's evaluations: "strong relationships", "high quality", "unique", 「強み」「きめ細かな提案力」, and the company's own comparisons with "the industry" when no source is given.
  - **Forecast**: plans, targets and expected effects.
- **Activity fact** (the library): one statement of how the company performs an activity: who does it, with what, how, where, how often. A result number (margin, waste rate, churn, satisfaction) is not an activity fact; nor is a contract or a customer count. Count each activity fact once, even if the material states it twice. Count activity facts by this definition for the minimum.
- **Fact key** (the library): if the user's material is numbered (F1, F2, ...), cite those numbers. If it is not numbered, cite source and page in the answer (「統合報告書2025 p. 34」), or number the facts yourself and print a short fact key at the end of the full diagnosis (F# = source, page, one line). Never print F-numbers that have no key.
- Note which of the eight input types are missing. (the library)

### Step 1. Stated strategy: position or slogan? (pp. 61–64, 75)
- Restate the stated strategy in customer terms: who, which need, which varieties, how reached. (I)
- Then check it against the activities. A position lives in activities, not in words: "the essence of strategy is in the activities" (p. 64), otherwise "a strategy is nothing more than a marketing slogan" (A, p. 64). If the stated strategy names values every rival claims ("quality", "customer first", "innovation") and no activity is different or done differently, record that as a finding for step 8. (I)
- A stated strategy made only of financial targets (sales, profit, ROE) and improvement programmes (cost reduction, productivity, DX, scale through M&A) states no position. Record "no position stated" and look for a position in the activities instead (I, from the OE argument, pp. 61–64, and p. 75: "Programs in operational effectiveness produce reassuring progress" (p. 75)). Targets are forecasts, not results (step 0).

### Step 2. Sort every activity: OE or positioning? (pp. 62–64)
For each activity fact, decide:
- **OE**: the same activity rivals perform, done better, faster or cheaper (A, p. 62). Signs: it is best practice, benchmarked, generic, bought from the same suppliers or consultants as rivals (A, pp. 63–64). A further sign: a rival could adopt it without changing anything else (I: the library's test, not Porter's).
- **Positioning**: a different activity, or a similar activity done in a different way, chosen to serve the position (A, p. 62).
- **Unclear**: the case does not say how rivals do it. Say what fact would settle it. (the library)
Named convergence signs (A, p. 63, the sidebar on Japanese companies): companies imitate and emulate one another; "All rivals offer most if not all product varieties, features, and services" (p. 63); they use all channels; they match one another's plant configurations. Record each sign only with a case fact. Never presume the pattern because the company is Japanese; the sidebar itself names exceptions (the library, from A p. 63).
Consolidation as a symptom (A, p. 64): in OE competition, companies with no better idea buy up their rivals ("had no better idea than to buy up its rivals" (p. 64)). An acquisition made for scale or cost alone, with no position it deepens, is a convergence sign, shown by facts; it is not proof on its own (I).
Efficiency gains are useful and are reported as such; they are not strategy on their own (I, from A pp. 62–64, 78). Keep two separate conclusions to the end: how good the company's OE is, and how distinct its position is (the library).

### Step 3. Source of the position (pp. 65–68)
Name the source or sources, and whether the position is broad or narrow (A, p. 67):
- **Variety-based**: a chosen subset of the industry's products or services that the company produces best with distinctive activities (A, p. 66).
- **Needs-based**: most or all the needs of one customer group, or of the same customers on a particular occasion (A, p. 66).
- **Access-based**: customers whose needs may be ordinary but who are best reached by a different configuration of activities, by geography, scale, density or anything else (A, p. 67).
Tests:
- Give at least two case facts for the source, at least one of them an **activity** fact (the library threshold).
- **Needs test**: a needs difference counts only if the best set of activities to serve it also differs (A, p. 66). If the needs are distinct but any rival's ordinary activities would serve them, there is no needs-based position. (I, applying A p. 66)
- Variety and access positions need no customer difference (A, p. 68); do not reject them for lacking one.
- Combinations are normal (A, p. 65). Say which source carries the most weight in the facts. (the library)
- If no source passes, write "no position identified" and carry it to step 8 and to question 1 of step 9. (the library)

### Step 4. Unique activities (pp. 64–65, 68)
List the activities that are different, or similar but done differently, and say for each what in the position it serves. This is the "tailored set" (A, p. 68). Name the rival practice it differs from where the case gives one (the library).
Part 2 of 4 - porter-tradeoffs v0.7.1 (SKILL.md, Procedure Steps 5 through 11 including Step 10a)

### Step 5. Trade-offs and what they cost a copier (pp. 65, 68–70, 74–75, 77)
For each candidate trade-off, fill one row:
| What the company does not do or gives up | Why it is incompatible (reputation / the activities themselves / coordination and control) | What a named rival would have to give up to copy it | Material? | Fact(s) |
|---|---|---|---|---|
- **What is given up**: features, channels, volume or efficiencies (A, p. 68); customers or needs (A, p. 75; p. 77); varieties, features or services (A, p. 77). Flexibility may also be given up (I: the library's addition; Porter does not list it). "The essence of strategy is choosing what not to do." (A, p. 70)
- **Why incompatible**: one of Porter's three reasons (A, pp. 68–69): image or reputation; the activities themselves (product configuration, equipment, employee behaviour, skills, management systems; an activity over- or under-designed for its use); limits on coordination and control.
- **Copier test** (I, applying A pp. 68–69): what would a named rival lose or put at risk by copying: customers it serves now, revenue, reputation, the efficiency of its own activities, a channel? If the rival could copy it and lose nothing, it is **not** a trade-off: record it as a feature or an OE gain.
- **Material loss** (the library): the rival's loss is material when it touches customers it serves now, a channel it uses, or the economics of its own activities, and a case fact shows the rival does things the way that would be lost. A loss that rests only on inference is recorded as "unconfirmed" and does not count toward the verdict.
- **Entrants** (A, pp. 65, 74; rule I): new entrants "do not confront the trade-offs facing established rivals" (p. 74), yet they "still face formidable barriers to imitation" (p. 74): fit. Where the likely imitator is an entrant with no position to lose, write "entrant: nothing to give up" in the copier column and judge the protection by fit (step 6), not by the trade-off.
- **Separate three things that look like trade-offs** (I, from A p. 69): a true incompatibility; a conflict that better execution would remove (Porter's false trade-offs arise from redundant or wasted effort, poor control or weak coordination, A p. 69); and a plain budget or resource limit. Only the first counts.
- **Frontier check** (A, p. 69): if the company or industry is far behind best practice, cost and quality may both improve at once; that is OE, not evidence against a trade-off elsewhere.
- Do not invent a conflict or a sacrifice the facts do not show. Write 不明 / unknown instead. (the library)

### Steps 6 to 11

Steps 6 to 11 are in [references/rules.md](references/rules.md), under "Steps 6 to 11 (continued from SKILL.md)". Read them before step 6, and follow them in order.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: Steps 6 to 11 (continued from SKILL.md); Header Block (F1); Job (read this first); Required Evidence Inputs; MANDATORY OUTPUT RULES (F3 - verbatim from Master references); Exclusions, Named (F5); No Additions Rule (F6); Deviation Classes (F7, D1–D21); Load before the first answer; Where it sits in the chain (internal; never name these in an answer); Inputs; Short forms and follow-ups (the library); Output format (the library - ordered per F8); Plain-explanation output rule (the library) (the library, updated in v0.6.0 per F8); Evidence and inference labels (the library); When the inputs are thin (the library); Failure modes to avoid; Self-checks (run internally before sending; never print them; any "no" = fix first); Package record & custody (F12); Reference Files Attached / Carried in Full (porter-tradeoffs v0.6.0); Gate 1 / F9 Custody Check Summary (v0.6.0); Solo-Owner Minimum Intake（最小入力・個人事業主向け）; Unverified & Honesty Gate（未確認データの扱い）; Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: 0.6.5); Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）; Delivered-Sheet Gate (2026-12-27 Standing Override).
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: Source Pin and Tags on the Rules in This File (F2).
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Version note (2026-12-27); Version note (2026-12-28).

## Changelog

### v0.7.0 (2026-12-29)
- Operationalized Porter 1996 Trade-Off & Non-Straddling Gate (>= 1 verified trade-off or explicit OE/straddling diagnosis) with dedicated eval; removed decorative Porter 1985 citation.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Porter 1996; Porter 1985), and `evals/porter-tradeoffs/cases.yaml` + `assertions.json`.
- Preserved all existing Procedure steps (Steps 0-11) and `references/` files verbatim. Retired rules: none.
