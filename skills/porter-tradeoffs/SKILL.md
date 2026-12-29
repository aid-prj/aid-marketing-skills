---
name: porter-tradeoffs
description: "Diagnose whether a company's stated strategy, given its activities as of a date, is a real strategy in Michael E. Porter's sense (\"What Is Strategy?\", HBR 1996), only operational effectiveness, or straddling, and say where it is weak, including which weakness to fix first and in which direction. Use when someone asks whether a company's or business unit's strategy is \"really a strategy\", whether rivals could copy it, what it trades off, how its activities fit, why a strategy is blurring, or what to fix first; also to map an activity system for a diagnosis, and for plain follow-ups on a diagnosis, such as a short memo to the CEO or a question to ask at a management meeting. It does not design a new strategy or choose between named options on their economics."
metadata:
  version: "0.6.9"
---

Part 1 of 4 - porter-tradeoffs v0.6.5 (SKILL.md, Header through Procedure Step 4)

---
name: fw-sc-005-porter-tradeoffs
description: Diagnose whether a company's stated strategy, given its activities as of a date, is a real strategy in Michael E. Porter's sense ("What Is Strategy?", HBR 1996), only operational effectiveness, or straddling, and say where it is weak, including which weakness to fix first and in which direction. Use when someone asks whether a company's or business unit's strategy is "really a strategy", whether rivals could copy it, what it trades off, how its activities fit, why a strategy is blurring, or what to fix first; also to map an activity system for a diagnosis, and for plain follow-ups on a diagnosis, such as a short memo to the CEO or a question to ask at a management meeting. It does not design a new strategy or choose between named options on their economics.
version: 0.6.8
---
# Porter trade-offs / What Is Strategy? (v0.6.5)

## Header Block (F1)
- **FW ID:** porter-tradeoffs
- **Framework name:** Porter trade-offs / What Is Strategy?
- **Author credit (exact):**
  Framework: Michael E. Porter, "What Is Strategy?", Harvard Business Review, November–December 1996. Applied by the library; not Porter's own tool.
  Japanese: フレームワーク：Michael E. Porter「What Is Strategy?」（Harvard Business Review, 1996年11–12月号）。AIDによる適用であり、Porter本人のツールではありません。
- **Skill version:** 0.6.5 (base: v0.4 package; supersedes truncated v0.5 draft)
- **Master Doc ID / Reference files:** No single Master Doc; pinned to `references/sources-and-credit.md` and `references/quote_check.md` (porter-tradeoffs v0.3) in folder an internal record.

## Job (read this first)
**Diagnosis. "Given a company's stated strategy and its activities as of a date, say whether it is a real strategy or only operational effectiveness, and where it is weak."**
The skill judges the strategy it is given. "Where it is weak" includes which weakness to fix first, why, what it is costing, what must be protected, and the choice management has to make, in the direction of repair that Porter's article gives (pp. 76–78; step 10a). That is applying the article, not designing a strategy. (the library)
- **Done here, in full:** the diagnosis; the weakness to fix first and Porter's direction of repair for it; what it costs in the case's own numbers; what must not be touched; the choice management has to make; the first check. Also every plain follow-up on the diagnosis, in the form the user asks for: a memo, a summary, a question for a meeting, a next step ("Short forms and follow-ups"). (the library)
- **Not done here:** designing a new position or writing a new strategy; choosing between named options on their economics, including a keep / stage / switch / pause recommendation; investment, acquisition or exit calls that need figures the case does not give. When asked for one of these, give the diagnosis and the fix-first direction, answer every part that the diagnosis can answer, and spend at most one plain line on what is still to be decided and which facts it needs. Never answer with only "that is the next stage's job". `references/decision-stage-note.md` holds v0.2's decision gates for that later work. (the library)
- **Never in an answer:** internal codes, skill or stage names, rule numbers, review or fix numbers, or the tags A / C / P / I / the library used in this file. Say 「次に決めること」 (what has to be decided next) and state the question itself. (the library)

Framework: Michael E. Porter, "What Is Strategy?", Harvard Business Review, November–December 1996, pp. 61–78. Credit Porter and the article in every answer. In a memo or other short form with a set length, the credit sits outside the counted lines: one short line after it, or once with the full diagnosis. This skill is a library working build that applies the article; it is not Porter's own tool and Porter has not reviewed it.
There is no fixed cap on answer length for the full diagnosis; length follows the evidence in the case. The first screen (① まず3行 + ③ plain-explanation block, followed by verdict, top weak spots, fix-first) must stand alone. A short form the user asks for has exactly the length asked.

## Source Pin and Tags on the Rules in This File (F2)
- **Primary source pinned:** Michael E. Porter, "What Is Strategy?", *Harvard Business Review* 74, no. 6 (November–December 1996): 61–78. HBR OnPoint reprint, product number 4134 (printed page = PDF page + 58 for PDF pages 3–20; pp. 61–78). PDF pages 1 (cover), 2 ("Idea in Brief / Idea at Work" by OnPoint editors), and 21 ("Exploring Further") are excluded and never cited.
- This file and `references/concepts.md` use the Framework Study Master tag set. Tags sit on each bullet or sentence; a step heading gives only the pages the step draws on.
  - **[A]** = article: stated in Porter's article (page locator given; quotes are 15 words or fewer and passed the quote gate, `references/quote_check.md`).
  - **[C]** = case: one of Porter's own examples inside the article. Used as locators only, never as evidence about the company being diagnosed.
  - **[P]** = practitioner source, named. No rule in this version rests on one.
  - **[I]** = agent inference: the library's application of an idea in the article to a case, or the library's reading of it. The page of the idea is given. Not Porter's words.
  - **[Local]** = the library's own house rule (evidence handling, thresholds, output form). Not from Porter. Never present a library or I rule as Porter's.
- Absent evidence is written `"not supplied"` (or `資料にない` / `不明` / `要確認`), never filled in.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Porter trade-offs / What Is Strategy? (v0.6.5)** (`porter-tradeoffs`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Diagnose whether a company's stated strategy, given its activities as of a date, is a real strategy in Michael E. Porter's sense (\"What Is Strategy?\", HBR 1996), only...):

1. **Named competitor set and current market-move records**: Dated review of direct and indirect rivals' public offers, pricing, distribution, financial/filing disclosures, and recent launches (dated within 90 days).
2. **Verified industry demand and structural trend data**: Primary trade statistics, government/association reports, or credible market-research series with source and publication date (dated within 12 months).
3. **Internal company capability and performance baseline**: Verified revenue mix, win-loss rates against named rivals, cost structure, and resource constraints (last 4 quarters).
4. **Channel, supplier, and regulatory context facts**: Documented distributor/platform terms, supplier dependencies, and active legal or regulatory changes affecting the category (dated within 6 months).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (dated competitor offer/pricing audit, primary industry-data verification, and internal win-loss/capability review). Never fabricate assumptions or output a final recommendation on unverified premises.

## MANDATORY OUTPUT RULES (F3 - verbatim from Master references)
### Exact Credit Line (use wherever this skill's output is shown)
Framework: Michael E. Porter, "What Is Strategy?", Harvard Business Review, November–December 1996. Applied by the library; not Porter's own tool.
Japanese: フレームワーク：Michael E. Porter「What Is Strategy?」（Harvard Business Review, 1996年11–12月号）。AIDによる適用であり、Porter本人のツールではありません。

In a memo or other short form with a set length, the credit sits outside the counted lines: one short line after it (for example 「枠組み：Michael E. Porter「What Is Strategy?」（HBR, 1996年）。AIDによる適用。」), or once with the full diagnosis in the same conversation.

### FOUND-Quote Rule (verbatim from `references/sources-and-credit.md` and `references/quote_check.md`)
Quotes in this skill and in its answers: 15 words or fewer, each with a page locator, and only those marked FOUND in quote_check.md.
Rule: only FOUND quotes of 15 words or fewer, with a printed page, may be used in the skill or its answers.
- Quotes cut with `'...'` are checked part by part and marked `ELIDED` (not verbatim, not usable).
- Page locators must be printed HBR pages (`pp. 61–78`, where printed page = PDF page + 58 for PDF pp. 3–20), never PDF page numbers.
- Quotes in answers are optional and belong in the full diagnosis only, never in a memo or other short form. Never more than a few per answer, never a long passage, never from memory.

### Reader Layers Rule (F8 - fixes D5, D6)
Every output of this skill places the まず3行 box first, then the full framework output, then the plain-explanation block, never instead of the framework output:
1. **① まず3行 (first, 3 lines):** plain-language conclusion, single biggest reason grounded in case facts, and one concrete step for today.
2. **② Full framework output (second):** complete Porter diagnosis, unchanged in substance (First screen → Evidence tables → Numbers → Weak spots & core → 次に決めること → Fact key → Exact credit line).
3. **③ わかりやすい説明ブロック（the library） (third, after ②):** 結論 (one sentence), なぜ (2 to 3 sentences in everyday words), 次にやること (up to 3 concrete actions for this week), スタッフ／上司への伝え方 (2 to 3 sentences the reader can say as is).
Limits on ① and ③: at most 3 jargon terms each explained in plain words at first use; zero evidence tags (`[事実 F#]` etc.), zero rule numbers, zero internal codes; ① and ③ never claim more than ② (no new claims, no invented facts, no softening of the result).

### Full Output Format Order (F3 / F8)
1. **① まず3行**
2. **② Full framework output:**
3. **③ わかりやすい説明ブロック（the library）**
   - First screen (standalone): Verdict line (exact label, confidence, one sentence on why, as-of date, `(暫定 / provisional)` if thin) → Where it is weak, top three (ranked, with facts and numbers) → Fix first (1–2 sentences from step 10a)
   - Evidence: Position → OE vs positioning table + two conclusions → Trade-offs table (with copier & Material? columns) → Fit map table + contradictions + generic vs strategy-specific → Straddling, blur and continuity → Numbers & missing figures → The rest of the weak spots and core of uniqueness → 次に決めること → Fact key (when F-numbers assigned by the answer) → Exact credit line verbatim.

## Exclusions, Named (F5)
The following are explicitly excluded and may not be imported into this skill or its outputs:
- Porter, *Competitive Advantage* (1985), named in footnote 1 (p. 78) - not in hand for this build.
- HBR OnPoint editorial pages: PDF page 1 (cover), PDF page 2 ("Idea in Brief / Idea at Work"), PDF page 21 ("Exploring Further") - not part of the 1996 article.
- Any quote marked `ELIDED`, `NOT FOUND`, over 15 words, or without a printed HBR page locator in `references/quote_check.md`.
- Research answer S1 claims outside the article ("production possibility frontier" inspiration, Lotus Notes obsolescence, post-1996 printing consolidation predictions).
- Research answer S4's contradicted reading of fit as a "double-edged sword / fragility" (Porter p. 74 presents it as a barrier to imitation).
- Research answer S5's fabricated summary table.
- v0.2 decision gates (`keep / stage / switch / pause`, incremental economics) - kept whole in `references/decision-stage-note.md`; not part of this diagnosis.
- Designing a new strategy or choosing between named options on their economics.

## No Additions Rule (F6)
This skill produces only the outputs prescribed in F3 and F8. No extra sections, no unrequested hand-offs to internal stages, and no tactic or execution brief placed in front of the framework's own output.

## Deviation Classes (F7, D1–D21)

- D1. Framework sentence not one clean sentence in one language (hybrid template, broken syntax).
- D2. Positioning target component misplaced / not identifiable as the first of the three parts.
- D3. Positioning category too generic to function as a frame of reference.
- D4. Point of difference framed as a temporary convenience (capacity, season, schedule) instead of a personally meaningful experience.
- D5. Plain block / 3-line summary not placed first; technical body leads.
- D6. Unexplained jargon left in the output.
- D7. Credit line wording/format deviates from the prescribed exact credit line.
- D8. Citations without the required short FOUND quotes; invented labels not in the source.
- D9. Importing excluded frameworks or taxonomies the Master explicitly keeps out.
- D10. Custom grid/fields instead of the Master's required dimensions and exact output fields; per-dimension evidence states missing.
- D11. Skipping the Master's output specification: required audits, per-field evidence trail, horizon/UNRESOLVED hold missing.
- D12. Non-prescribed sections or hand-offs added.
- D13. Output drifts into a tactic/execution brief, displacing the framework's own output.
- D14. Compact-field expansion (a short-sentence field expanded into multiple lines/concepts).
- D15. Runtime self-check section omitted in one case; format uneven across cases.
- D16. Inventing an extra checklist item not in the Master.
- D17. Declaring a job/claim settled or "most important" without per-dimension evidence, claim trail, rival explanations, uncertainty marking.
- D18. Actor/job or field boundaries blurred.
- D19. Invented or unmarked facts (not tied to brief facts, not marked provisional / 要確認).
- D20. Uneven craftsmanship across the 3 cases (one output weaker or hedged).
- D21. Internal tags, rule numbers, or builder labels leaking into reader-facing output.

## Load before the first answer
1. `references/concepts.md`: every concept in the library's own words with page locators. Needed before the first answer; the steps below assume it.
2. `references/quote_check.md`: the only source of Porter quotes this skill may use in an answer (FOUND lines, 15 words or fewer, with page). Never quote from memory.
Read when needed:
- `references/worked-example.md`: two fictional cases run end to end (a straddle, and a multi-segment company whose plan is targets and programmes), a five-line CEO memo and a meeting-question follow-up, a wrong version and why it fails. They are examples, not templates.
- `references/decision-stage-note.md`: v0.2's decision gates (keep / stage / switch / pause, incremental economics). Not part of this diagnosis; for later decision work only.
- `references/history/`: the v0.1 and v0.2 runtimes, kept whole.
- `references/sources-and-credit.md`, `references/changelog.md` (including where every earlier rule went).
If a file cannot be loaded, say which one and continue only with what was read. Do not rebuild a missing file from memory.

## Where it sits in the chain (internal; never name these in an answer)
- Upstream: Five Forces (porter-tradeoffs) and Five Forces as Strategy (porter-tradeoffs) describe the industry. This skill can use their output as context but does not need it.
- This skill: is the company's current strategy a real one, where is it weak, and what should be fixed first?
- Downstream: the FICC Strategy Quadrant (porter-tradeoffs) builds or rebuilds strategy using this diagnosis. Brand Holotype Model (porter-tradeoffs) comes after strategy.

## Inputs
**What the skill needs** (the library):
1. **The stated strategy**, in the company's own words, with its date and source (annual report, results statement, interview, plan).
2. **The as-of date** of the diagnosis. Reason only with facts known at that date. Do not use later events, even if you know them.
3. **The unit**: which business or business unit. Porter's tests apply per unit; a unit trying to hold different positions for different products or customers is itself a finding (A, p. 77). Porter's article is about one business competing in one industry (I). If the stated strategy is a group-level plan, diagnose the largest segment by profit, plus any segment the plan names as its growth driver, and say in one line that the group portfolio is outside this article (the library).
4. **Who it serves and does not serve**: customer groups, occasions, regions, sizes; what it offers and does not offer (product or service varieties, price points).
5. **Activities**, as many as the case gives, by area: product design and range, sourcing, production, logistics and inventory, channel and access, sales, marketing and communication, service, pricing, people and pay, systems, organisation.
6. **Rivals**: who they are and how they perform the same activities; their prices, costs or margins if given.
7. **Numbers**: margins, growth, share, prices, costs, productivity, over time and against rivals where given; segment figures where the company reports segments.
8. **Changes over time**: additions to the range, new customer groups, new units or brands, acquisitions, copied practices; and the previous one or two plans, where given, for the continuity check (step 7).
**Minimum to run a full diagnosis** (the library): the stated strategy, at least six activity facts (as defined in step 0) and at least one rival fact. Below that, use "When the inputs are thin".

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
Part 2 of 4 - porter-tradeoffs v0.6.5 (SKILL.md, Procedure Steps 5 through 11 including Step 10a)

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

### Step 6. Activity-system fit map (pp. 70–74)
Build the map from the case's own facts:
1. **Themes**: 2 to 6 higher-order themes that the activities serve (A, pp. 71–73), stated as the case shows them (for example a cost theme, a notion of service, a conception of value).
2. **Activities**: under each theme, the activity facts that carry it. (the library)
3. **Links**: each link between two activities, or between an activity and a theme, gets one fit type and its fact:
   - **1st order, consistency**: the activity is consistent with the position (varieties, needs, access) (A, p. 71).
   - **2nd order, reinforcing**: one activity makes another more valuable or cheaper (A, pp. 70–71).
   - **3rd order, optimisation of effort**: coordination removes redundancy or wasted effort, or a choice in one activity removes the need for another (A, pp. 72–73).
   The types are "not mutually exclusive" (A, p. 71). That they are not steps to pass in order is the library's reading (I).
4. **Contradictions**: any activity that works against the position (for example a channel, price promotion or service level inconsistent with it). These are weak spots. A **material contradiction** is one that touches an activity carrying a theme (the library).
5. **Generic or strategy-specific**: does the fit raise this position's uniqueness and deepen its trade-offs, or would it help any company? (A, p. 71)
Map rules (the library):
- Every link cites a case fact. **A link with no fact is dropped, not labelled.**
- Do not count links as evidence. Fit is judged by what the linked activities do for cost or value, not by how many lines the map has.
- Use Porter's map questions (A, p. 72): is each activity consistent with the position; how could reinforcement be stronger; could a change in one activity remove the need for another? In a diagnosis, use them to find gaps; the direction of repair for a gap goes in step 10a.
- Show the map as a table (theme / activity / linked to / fit type / fact). A drawn diagram is optional.
- The matching-probability idea (A, pp. 73–74) may be used only as an illustration of why a whole system is hard to copy. Never assign made-up probabilities to the case.

### Step 7. Straddling, blur and continuity (pp. 68–69, 74–77)
Straddling is the main weakness to look for (the library). Look for it inside the company:
- **Grafting**: the company seeks another position's benefits while keeping its own, by adding features, services or technologies onto existing activities (A, p. 68). Often a new unit, brand or tier that shares activities with the core (I).
- **Shared activities pulled two ways**: name each shared activity (channel, sales force, plant, fleet, systems, loyalty scheme, pricing, staff) and the compromise it forces on one or both positions (A, pp. 68–69).
- **Growth broadening**: longer lines, new features, imitated services, matched processes, acquisitions with different positions (A, pp. 75–76). For each, does it deepen the position or broaden and compromise it (A, p. 77)?
- **One unit, several positions**: if one unit serves different positions with shared activities, "avoiding compromise is nearly impossible" (A, p. 77).
- **Customer focus read as serving every need** (A, p. 75), hedged or "me-too" configurations and inconsistencies across functions (A, p. 75).
- **A note on the verdict name** (I): Porter uses "straddling" for an incumbent imitating a rival's position while keeping its own (A, p. 68). This skill also files a company's own growth-led broadening that compromises shared activities (A, pp. 75–77) under the same verdict. That grouping is the library's; do not present the verdict name as Porter's typology.
**Continuity** (A, p. 74; rule I): positions need "a horizon of a decade or more, not of a single planning cycle" (p. 74), and frequent shifts force whole systems to be reconfigured (A, pp. 74–75). Compare the current stated strategy with the previous one or two plans where the case gives them. A position that changes each plan cycle, or a run of plans with no position that carries over, is a weak spot (step 10).
**Also look outward** (I; this is the test, step 10 point 8 points here): could a rival straddle or reposition into this company's position without compromise? If yes, the position's trade-offs are weak (step 5). Where the likely imitator is an entrant, judge by fit (step 5, entrants).
Separate repositioning (a whole move to another position, A p. 68) from straddling. A clean move is not straddling; record it as a change of position and check its new trade-offs (I).

### Step 8. Numbers (the library)
- Use every figure the case gives. Compute and show the arithmetic: margins, margin gaps against rivals, growth, unit price or cost against rivals, shares, changes over time.
- **Core without the new move**: when a new unit, brand or segment is reported separately (its sales, profit or loss are given), compute the core's result without it and show the arithmetic. Compare the core's result with rivals'.
- **A number on each top weak spot**: where the case allows, size each of the top weak spots in the case's own numbers (a loss, a rate that moved, a share of profit, a share of towns, stores or customers affected).
- Ask what the numbers say about the verdict: a sustained margin or price gap over rivals that the tailored activities explain supports a real strategy; margins falling toward rivals', or results that rest on cost cutting alone, point to OE; falling returns while sales broaden point to blur (the growth-trap pattern, A pp. 75–76).
- Porter's article gives no numeric threshold or scoring step (concepts.md section 13). Do not invent one, and do not fill gaps with made-up amounts.
- Where figures are missing, name the ones that would decide the verdict (for example the price or cost gap to the named rival, the margin trend, the share of sales from the core varieties, segment results by product group or customer).

### Step 9. Verdict (pp. 63–78)
The three-way verdict is the library's frame for applying the article (I); its thresholds are the library's. Answer three questions **in order**; the first question that decides gives the verdict. Every test below is evidence for a question: state which passed and which failed, with facts.
**Q1. Is there a position?** Step 3 passes now, or passed before a dated change (a fact shows the position and its activities before the change). **No → operational effectiveness only.**
Evidence that points to "no" (the OE-only signs):
1. The activities that explain the company's results are the same activities as rivals', done better (step 2).
2. The stated strategy lives in customer words, or in targets and programmes only, with no different activities behind it (step 1).
3. Signs of convergence: matching rivals' varieties, features, services, channels, plant configurations and practices; consolidation for scale (A, pp. 63–64; step 2).
4. Fit is absent or generic only (step 6).
**Q2. Is the company matching another position while keeping its own, with at least one activity that carries the core position shared with the new move and compromised, shown by a fact?** (step 7) **Yes → straddling.** Growth broadening that blurs the core counts here when it shares the core's activities (I, the note in step 7). Name the core that is being compromised.
**Q3. Does at least one trade-off pass the copier test with a material loss to a named rival (step 5), and is there strategy-specific fit (step 6)?** **Yes → real strategy. No → operational effectiveness only** (a position is claimed, but rivals could copy it without giving anything up).
Where the likely imitator is an entrant, the trade-off part of Q3 is judged by fit (step 5, entrants).
**Strength inside "real strategy"** (the library). Grade it with the five tests:
1. A position from at least one source passes step 3 (two facts, at least one an activity).
2. At least one trade-off passes the copier test in step 5 with a material loss to a named rival, shown by a fact (the library threshold). Two or more raise the grade and the confidence.
3. Fit: first-order consistency for every activity that carries a theme, with no material contradiction (step 6), and at least one second- or third-order link backed by a fact (A, p. 74: higher-order fit is what lasts).
4. The results the case shows rest at least partly on the tailored activities, not only on practices any well-run rival could adopt (the library; step 2, step 8).
5. No straddle touches the activities that carry the position (step 7).
**Strong**: all five tests hold and two or more material trade-offs pass. **Weakly protected**: real strategy, but any test fails or only one material trade-off passes; each failed test is a weak spot in step 10.
Definitions (the library): a **material contradiction** touches an activity that carries a theme; a **material loss** is defined in step 5; "**passed before a dated change**" needs a fact dated before the change that shows the position in activities.
Tie rules (the library):
- A real core plus a straddle that shares the core's activities: **straddling** (Q2). Name the core that is being compromised.
- A real core plus a separate move that shares nothing material with the core: **real strategy**, with the move as a weak spot to watch.
- Signs of both OE-only and straddling: follow Q1. If the company has no position of its own, now or before a dated change, the verdict is **OE only**, even if it is copying a rival's position. If it has one, Q2 decides.
- If inputs are below the minimum, give the verdict the facts point to and mark it **provisional**, with the facts that would confirm or overturn it.
**Confidence** (the library): ask whether the verdict (and the strength grade) would survive the removal of any single fact.
- **High**: it survives the removal of any single fact.
- **Medium**: removing one fact would change it, and that fact is a reported figure or a verifiable operating fact.
- **Low**: removing one fact would change it and that fact is a company claim or a forecast; or the verdict is provisional.
Say in half a line which fact the verdict hangs on when confidence is not high.
A real strategy is not a judgement that it will keep working, and a weak one is not a forecast that it will fail. A structural change in the industry can make a sound position obsolete (A, p. 78); flag it as a risk, not as a verdict (I).

### Step 10. Where it is weak (pp. 63–78)
List the weak spots, each with its fact and, where the case allows, its number (step 8).
**Ranking rule** (the library). Rank by, in order:
1. Already damaging an activity that carries the position, shown by a fact.
2. Size, in the case's own numbers.
3. How fast it compounds, or how hard it is to reverse.
If two weak spots tie on all three, say so. The top-ranked weak spot is the one to fix first (step 10a).
Check at least these (A where noted):
1. Trade-offs that fail or barely pass the copier test (copyable claims).
2. Activities that contradict the position, or that serve no theme.
3. Straddles and shared activities under strain.
4. Growth moves that broaden rather than deepen.
5. Fit that is only first-order or generic (easier to copy, A p. 74).
6. Dependence on one activity or one strength rather than a system (A, p. 73).
7. OE gaps that leave even a good position exposed (A, p. 78).
8. Imitation exposure: a rival or entrant that could straddle or reposition into the space without compromise (the test is in step 7, "Also look outward", and step 5, entrants).
9. Structural change in the industry that could undercut the position (A, p. 78).
10. A stated strategy that does not say what the company will not do (A, p. 77), when the facts show this matters for day-to-day choices.
11. Continuity: a position that changes each plan cycle, or plans with no position that carries over (A, p. 74; step 7).
12. Convergence: the named signs from step 2 (imitating rivals, offering every variety, every channel, matching plants; consolidation for scale), each with its fact (A, pp. 63–64).
Say also what is strong and should not be lost: Porter's "core of uniqueness" (A, p. 76), as far as the facts show it. Porter's questions help find it: which varieties are the most distinctive and the most profitable, which customers the most satisfied, which customers, channels or occasions the most profitable, which activities the most different and effective (A, p. 76).

### Step 10a. Fix first (pp. 71–78)
The direction of repair is Porter's (A, with the page in each row); the form below is the library's. Take the top-ranked weak spot from step 10 and find its row:
| Weakness type | Porter's direction of repair | The choice the company must make | Page |
|---|---|---|---|
| Straddle: a new move shares core activities and compromises them | Separate the move's activities from the core (its own unit, own brand, tailored activities: "creating stand-alone units, each with its own brand name and tailored activities" (p. 77)), or stop the move | Separate, or stop; and which shared activities to take off first | pp. 76–77 |
| Growth broadening that blurs the core (longer lines, new customer groups, matched services) | Deepen rather than broaden: "concentrate on deepening a strategic position rather than broadening and compromising it" (p. 77); varieties and customers at the periphery can be sold or allowed to fade (p. 76) | Which additions to drop or let fade; where to deepen | pp. 76–77 |
| No trade-off stated; the strategy does not say what the company will not do | Decide and state what the company will not do: "deciding not to serve other customers or needs" (p. 77), and not offering certain features or services | Which customers, needs, varieties or services to stop serving | p. 77 |
| OE only, with a likely core in the company's mix or history | Find the core of uniqueness in the most distinctive and profitable varieties, customers, channels and activities, then "refocus on the unique core and realign the company's activities with it" (p. 76) | Which core to refocus on, once segment or product figures show it | p. 76 |
| OE only, and the historical position is no longer viable | "start over, just as a new entrant would" (p. 76): a new position must rest on new trade-offs and a new system of activities (p. 78) | Name what has to be found; designing the new position is later work | pp. 76, 78 |
| Activity that contradicts the position (material contradiction) | Realign the activity to the position (first-order consistency) | Change the activity, or accept the cost to the position | pp. 71–72, 76 |
| Fit only first-order or generic | Strengthen how activities reinforce one another; ask whether a change in one activity removes another (map questions) | Which links to strengthen first | p. 72 |
| OE gap under a sound position | Operational catch-up; no strategy change: "The operational agenda involves continual improvement everywhere there are no trade-offs." (p. 78) | Which activity to bring up to best practice | p. 78 |
| Structural change in the industry | Flag it; a new position must rest on new trade-offs and a new system of complementary activities | Whether the change undercuts the position (a check, not a call) | p. 78 |
Form (the library):
- Name **one** weakness to fix first, **why** (its fact), **what it is costing** (its number, or "not priced: needs X"), **what must not be touched** (the core of uniqueness and the trade-offs that carry it), **the choice management has to make** in plain words, with the options Porter's direction leaves open (for example "separate or stop"), and **the first check** (the fact that would confirm or change the call).
- Do not pick between options whose economics the case does not give; say which fact decides it. Do not design the new position. Do not invent figures.

### Step 11. What this means for the next decision (pp. 76–78)
End the full diagnosis with what it means for the reader's next decision (the library):
- What must be protected (the core of uniqueness and the trade-offs that carry it).
- The choice management has to make (from step 10a), in plain words.
- The open question the diagnosis raises (for example: whether to deepen the core position or accept the straddle's costs; whether the move can run without the shared activities; whether a new position exists with its own trade-offs).
- What is not settled by the facts and must be checked first.
No new strategy design, no option ranking on economics and no investment advice here. No internal codes or stage names: write 「次に決めること」 and state the question.
Part 3 of 4 - porter-tradeoffs v0.6.5 (SKILL.md, Short forms through Package Record & Custody)

## Short forms and follow-ups (the library)
When the user asks for a memo, a summary, a slide line, an email, a question to ask at a meeting, or a next step, with or after a diagnosis:
- Answer in the form asked, in full, from the diagnosis already done. If no diagnosis has been done yet, run it silently first and answer from it.
- Never answer a follow-up with "that is the next stage's job", a disclaimer or a hand-off alone.
- If part of the ask needs a new strategy or figures that are not in the case, answer every other part in full and spend at most one line on what that part needs.
- The full diagnosis is the backing. Offer it in one short line after the short form, or point to it if it was already given; it does not count toward the length asked.

### Memo for a decision-maker (the library)
- **Exactly the length asked.** Five lines means five lines: five sentences or bullets, no heading, no greeting, no sign-off inside the count.
- **Line content, as a default, not a template:** (1) what the strategy is, in plain words, and the verdict in plain words; (2) the one thing to fix first; (3) the fact and number that show it; (4) what must not be touched; (5) the choice and the first check. Shorter or longer memos keep this order and merge or split lines.
- **No framework vocabulary** where a plain phrase exists: no ストラドル, 両立狙い, 業務効果, 適合, 一次・二次・三次, アクセスベース, ニーズベース, 種類ベース, トレードオフ, 活動システム, ポジショニング. Say 「同じ工場と配達員で二つの客層を追っている」, not 「ストラドル」.
- **No evidence tags** (`[事実 F#]` and the like), **no confidence label, no 「暫定」.** If the verdict is uncertain, spend at most half a line on the one fact that would change it.
- **Every line carries a fact or a number from the case.**
- **No Porter quotes, no internal codes, no stage names** inside the memo.
- **Credit outside the counted lines:** one short line after the memo (「枠組み：Michael E. Porter「What Is Strategy?」（HBR, 1996年）。AIDによる適用。」), or already given with the full diagnosis in the same conversation.
- Write in the user's language and register (です・ます for a CEO memo in Japanese unless the user's own style says otherwise).

### Question for a meeting (the library)
- One to three questions, each one sentence, each tied to a fact or number from the case, each asking for the fact that decides the fix-first choice or would change the verdict.
- No framework vocabulary, no tags. Credit outside the questions, as for the memo.

## Output format (the library - ordered per F8)
Lead with the まず3行 box (①), then the full framework output (②) with what the reader acts on ahead of the evidence tables, then the plain-explanation block (③). Headings are optional; use them when the answer is long. Write in the user's language (Japanese if the request is in Japanese; then use the Japanese terms below).

**Plain-explanation layers (① first, ③ after ②):**
- **① まず3行:** 結論 (1 sentence) / 理由 (1 sentence) / 今日やること (1 sentence). Plain words, zero jargon, zero tags.
- **③ わかりやすい説明ブロック（the library）:** 結論 (1 sentence) / なぜ (2 to 3 sentences in everyday words) / 次にやること (up to 3 concrete actions for this week) / スタッフ・上司への伝え方 (2 to 3 sentences the reader can say as is). At most 3 jargon terms, each explained in plain words at first use. Zero evidence tags, zero rule numbers, zero internal codes. Never claim more than ②.

**Full framework output (②, after ①, before ③):**
**First screen (must stand alone):**
1. **Verdict line**: one of 実質的な戦略 / real strategy (with its grade: 守りが強い / strong, 守りが弱い / weakly protected), 業務効果のみ（同じことをより上手にやっているだけ）/ operational effectiveness only, 二つの立ち位置の掛け持ち（両立狙い・ストラドル）/ straddling; confidence; one sentence on why; as-of date. Add `(暫定 / provisional)` when inputs are thin.
2. **Where it is weak, top three**: ranked by the step 10 rule, each with its fact and number.
3. **Fix first**: one or two sentences from step 10a: what, why, what it costs, what not to touch, the choice.
**Evidence (follows the first screen):**
4. **Position**: source(s), broad or narrow, with facts.
5. **OE vs positioning**: the sorted activities (table) and the two separate conclusions (OE quality; distinctness).
6. **Trade-offs**: the step 5 table, including the copier and "material?" columns; features recorded as features.
7. **Fit map**: the step 6 table, contradictions, generic vs strategy-specific.
8. **Straddling, blur and continuity**: findings or "none found", with facts.
9. **Numbers**: the arithmetic and what it shows (including the core without the new move, where reported); the missing figures that matter.
10. **The rest of the weak spots and what to keep**: ranked, with facts; the core of uniqueness.
11. **次に決めること / What this means for the next decision**: protect / the choice / open question / to check (step 11). No internal codes or stage names.
12. **Fact key**, when F-numbers were assigned by the answer (step 0).
13. **Credit line (exact verbatim from F3)**:
    Framework: Michael E. Porter, "What Is Strategy?", Harvard Business Review, November–December 1996. Applied by the library; not Porter's own tool.
    Japanese: フレームワーク：Michael E. Porter「What Is Strategy?」（Harvard Business Review, 1996年11–12月号）。AIDによる適用であり、Porter本人のツールではありません。

In the full diagnosis, gloss each framework term in plain Japanese at first use, with the term in brackets, not the other way round. Japanese terms (plain gloss first): 同じ活動をより上手にやること（業務効果、operational effectiveness）; 他社と違う活動を選ぶこと（戦略的ポジショニング）; 扱う商品・サービスの種類を絞った立ち位置（種類ベース、variety-based）; 特定の客層の必要をまとめて満たす立ち位置（ニーズベース、needs-based）; 届け方の違う客を相手にする立ち位置（アクセスベース、access-based）; 何かを取ると何かを諦めざるを得ない関係（トレードオフ）; 真似したら競合が失うもの（模倣者が失うもの、copier test）; 二つの立ち位置の掛け持ち（両立狙い・ストラドル）; 活動同士のかみ合い（適合、fit）：戦略との一貫性（一次）・互いの強め合い（二次）・ムダの排除（三次）; 活動のつながりの図（活動システム・マップ）; 他社にない中核（独自性の核）.

**Quotes in answers** (the library): optional, in the full diagnosis only. Use only FOUND quotes from `references/quote_check.md`, 15 words or fewer, with "(Porter 1996, p. NN)". Never more than a few per answer, never a long passage, never from memory, never in a memo or other short form.

## Plain-explanation output rule (the library) (the library, updated in v0.6.0 per F8)
Every output of this skill **starts** with ① まず3行, then gives the full framework output (②), and places ③ わかりやすい説明ブロック（the library） **AFTER** the full framework output, never instead of it:
- **結論** (one sentence): what to do.
- **なぜ** (2 to 3 sentences): the real cause, in everyday words.
- **次にやること** (up to 3 concrete actions, this week).
- **スタッフへの伝え方** (2 to 3 sentences the reader can say as is).
No unexplained jargon (at most 3 jargon terms, each explained once in plain words at first use). Zero evidence tags, zero rule numbers, zero internal codes. The block must say the same thing as the framework output: no new claims, no invented facts, no softening of the result.

## Evidence and inference labels (the library)
In the full diagnosis (②), one claim rule for the whole answer, not a label on every figure. In ①, ③, a memo, or other short form, no labels at all.
- **`[事実 F#]` / `[fact F#]`** or **`[事実 source p.]`**: a reported figure or verifiable operating fact (step 0). Cite the fact number with a key, or source and page.
- **`[会社の主張]` / `[company claim]`**: management's evaluation; not shown by other facts.
- **`[会社予想]` / `[forecast]`**: a plan, target or expected effect.
- **`[推論]` / `[inference]`**: the answer's own reasoning from facts. Say which facts.
- **`[不明]` / `[unknown]`**: not in the case (or `要確認`). Say what would settle it.
Every position, trade-off, fit link, straddle and weak spot cites at least one fact. If none exists, drop the label and say the point is unknown. Do not turn company forecasts or survey claims into results. Do not invent figures, customer psychology, causes or thresholds.

## When the inputs are thin (the library)
- Run every step anyway, with what is there. Mark the verdict provisional `(暫定)` and lower the confidence.
- **Live user**: before settling for "provisional", ask once for the missing facts that matter most (usually how the named rival performs the key activities), or offer outside research. If the user allows outside research, mark every outside fact with its source and date, and keep to facts dated on or before the as-of date.
- **Sealed case packet** (a test, or a user who says to work only from the material): do not fill gaps with general knowledge about the company or its industry; work from the case.
- End with a short list of the facts that would most change the verdict, most decisive first (usually: how the named rival performs the key activities; the margin or price gap; whether shared activities exist between units; segment results by product group or customer).
- If the request asks for something outside the job (for example "write us a strategy" or "should we buy this company"), run the diagnosis if facts allow, give the fix-first direction and the choice management must make, answer every part the diagnosis can answer, and say in one plain line what is still to be decided and which facts it needs. Do not refuse, and do not name an internal stage.

## Failure modes to avoid
- Placing the plain-explanation block after the framework output or omitting it (D5).
- Leaving unexplained jargon in ①, ③, or ② (D6).
- Deviating from the exact credit line wording (D7) or using non-FOUND / elided / >15-word quotes or PDF page numbers (D8).
- Calling best practice a strategy.
- Listing trade-offs that cost nothing to copy.
- Drawing an activity map with no fit between activities, or fit labels with no facts.
- Designing a new strategy, or choosing between named options on their economics, instead of judging the one given. (Naming the weakness to fix first, in Porter's direction, with the choice it leaves, is required, not a failure.)
- Declining, disclaiming or handing off a plain follow-up such as a short memo or a meeting question.
- Naming internal codes, skill or stage names, or rule tags in an answer (D21).
- Framework terms, evidence tags, confidence labels or 「暫定」 inside a memo or other short form; a credit line that eats one of the counted lines.
- Burying the weak spots and the fix-first line under the evidence tables.
- Using Porter's 1996 examples (or later knowledge of the company) as evidence about the case.
- Treating a company's forecast or slogan as a result; treating a reported figure as a mere company claim.
- Presenting invented or unmarked facts without marking them provisional / 要確認 (D19).

## Self-checks (run internally before sending; never print them; any "no" = fix first)
Diagnosis checks (a–f):
1. (a) Is the position named as variety-, needs- or access-based (or a combination), broad or narrow, with at least two facts, one of them an activity, and does a needs claim pass the "activities also differ" test?
2. (b) Does each trade-off say what is given up, why it is incompatible (one of the three reasons), what a named rival would have to give up to copy it, and whether that loss is material, with a fact? Are copyable "trade-offs" called features or OE? Is an entrant judged by fit?
3. (c) Does the fit map name fit types (first, second, third order) on links that each cite a fact, with factless links dropped?
4. (d) Is there a clear line, for this case, between what is OE and what is strategy, with OE quality and distinctness kept as two conclusions?
5. (e) Are the weak spots named and ranked by the stated rule (damage shown by a fact, size, speed or reversibility), with facts and numbers, including straddling (inside, and by rivals or entrants), continuity and convergence where present?
6. (f) Does the answer say what to fix first, in Porter's direction with its page, what it costs, what must be protected, and the choice management has to make, without designing a new strategy or choosing between options on economics?
Job and evidence:
7. Is the verdict exactly one of the three, reached by Q1 → Q2 → Q3 in order, with the tests it passed and failed, the strength grade if real strategy, and marked provisional if inputs were thin?
8. Is every figure in the case used where it bears on the verdict, with arithmetic shown (including the core without a separately reported new move), and no invented number, threshold or probability?
9. Does every position, trade-off, fit, straddle and weakness claim cite a case fact, with a key or source and page for every F-number?
10. Is everything reasoned as of the given date, with no later events used?
11. Are all Porter quotes FOUND lines from `references/quote_check.md`, 15 words or fewer, with printed HBR page; and are the library and I rules not presented as Porter's?
12. Is the exact credit line present verbatim (outside the counted lines in a short form)?
13. Are ① まず3行 and ③ わかりやすい説明ブロック placed FIRST (before ②), and does the first screen of ② (verdict, top three weak spots, fix-first) stand alone ahead of the tables?
14. Are internal codes, skill or stage names, rule numbers and tags absent from the answer?
15. Is the material sorted into fact / company claim / forecast, with activity facts counted by the step 0 definition, and is confidence set by the single-fact removal test?
16. For a group-level plan, is the unit the largest segment by profit (and any named growth driver), with the group portfolio said to be outside the article?
Memo and short-form checks (when the user asked for one):
M1. Is it exactly the length asked, with the credit and any offer of the full diagnosis outside the count?
M2. Does it say, in order, what the strategy is and the verdict in plain words, the one thing to fix first, the fact and number that show it, what must not be touched, and the choice and first check?
M3. Is it free of framework vocabulary where a plain phrase exists (no ストラドル, 業務効果, 適合, トレードオフ and the like)?
M4. Is it free of evidence tags, confidence labels, 「暫定」, quotes, internal codes and stage names?
M5. Does every line carry a fact or a number from the case, and is every number the same as in the diagnosis?
M6. Does it answer the ask in full, with no disclaimer and no hand-off, and at most half a line on the fact that would change the verdict?
M7. For a meeting question: is each question one sentence, tied to a case fact, and aimed at the fact that decides the fix-first choice?
Plain-explanation check (the library):
A reviewer who has not seen the framework output reads only the plain-explanation block, as a small shop owner with no marketing background, and answers: (1) Can I restate it in my own words? (2) Do I know what to do this week? (3) Does it match the full framework output? All three must pass. If one fails, fix the skill and the template, not just that output.

## Package record & custody (F12)
- Version 0.6.1, 2026-12-19: D1-D21 list inserted verbatim by the library (mechanical completion of the Fidelity cure, 2026-12-19); no other content changed.
- Version 0.6.0, 2026-12-19: Full unabridged rebuild superseding the truncated v0.5 draft. Restores every section of v0.4 whole and unabridged (nothing deleted, shortened, or condensed), embeds the Master's exact credit line and FOUND-quote rules verbatim from `references/sources-and-credit.md` and `references/quote_check.md`, moves ① まず3行 and ③ わかりやすい説明ブロック（the library） BEFORE ② full framework output (fixes D5), enforces plain-first glossing and the 3-jargon cap on ①/③ (fixes D6), adds explicit F1–F12 header/source-pin/exclusions/no-additions/custody structure and full D1–D21 sweep checklist, and marks all absent facts `資料にない` / `不明` / `要確認` (fixes D19). Base v0.4 remains unchanged in its own folder. Correction (recorded in v0.6.1): this entry's statement that v0.6.0 adds the full D1–D21 sweep checklist was incorrect; the list was not carried in v0.6.0. It is inserted verbatim in v0.6.1, in the Deviation Classes (F7) section.
- Version 0.4, 2026-12-19: the library plain-explanation layer added.
- Version 0.3.1, 2026-12-18, by the library team (the library project), applying the 13 fixes of the Fable G2/G3 review of v0.3.0.
- Version 0.3.0, built 2026-12-18 by the library team (the library project, build thread), from rebuild brief v1.0, the full 1996 article (licensed internal copy), secondary research answers S1–S5, and process audit fixes 1–11.
- Quote gate G1: run by script against the extracted article text; v0.3.0 and v0.3.1 results in `references/quote_check.md`. Every quote in this package is FOUND, 15 words or fewer, on the printed page given.
- Source gate G2 and build trace G3 (Fable): run on v0.3.0; fixes applied in v0.3.1; re-review of v0.3.1 not yet run. Diagnosis test: NOT RUN. Leak check G4: NOT RUN. Publishing stays held.
Part 4 of 4 - porter-tradeoffs v0.6.5 (Reference Files Manifest & Custody Record)

## Reference Files Attached / Carried in Full (porter-tradeoffs v0.6.0)

Per the rebuild brief (`the library fidelity brief line2 porter-tradeoffs 2026-12-19`, F12 custody rule: never shorten, delete, or condense a replacement version), the following reference files from the v0.4 base package are carried unchanged alongside `SKILL.md` v0.6.0:

### 1. `references/sources-and-credit.md` (pinned Master reference)
- Exact credit line (English & Japanese) embedded verbatim in `SKILL.md` v0.6.0 F1/F3/Output Format item 13:
  - `Framework: Michael E. Porter, "What Is Strategy?", Harvard Business Review, November–December 1996. Applied by the library; not Porter's own tool.`
  - `Japanese: フレームワーク：Michael E. Porter「What Is Strategy?」（Harvard Business Review, 1996年11–12月号）。AIDによる適用であり、Porter本人のツールではありません。`
- Primary source: Michael E. Porter, "What Is Strategy?", *Harvard Business Review* 74, no. 6 (November–December 1996): 61–78 (HBR OnPoint reprint, product number 4134; PDF pages 3–20 = printed HBR pp. 61–78; PDF pp. 1, 2, 21 excluded).
- Licence and use: internal study only; quotes 15 words or fewer, each with a printed page locator, and only those marked `FOUND` in `quote_check.md`.

### 2. `references/quote_check.md` (pinned Master reference)
- Tally (v0.3.1 runtime check): 136 quotes checked (`SKILL.md` 19, `concepts.md` 94, `changelog.md` 23) - all `FOUND`, on the printed page given, 15 words or fewer. Not found / wrong page / too long: 0.
- Research answers S1–S5: 275 strings checked (271 `FOUND`, 4 `ELIDED` not usable, 0 `NOT FOUND`).
- Usable rule: only `FOUND` quotes of 15 words or fewer, with a printed HBR page locator (`pp. 61–78`), may be used in the skill or its answers.

### 3. `references/concepts.md`
- Carried whole and unchanged from v0.4 (sections 1–13: OE & productivity frontier; unique activities; three sources of strategic position; imitation/repositioning/straddling; trade-offs; fit & activity-system maps; fit & sustainability; three-part answer; why companies fail to choose; growth trap & profitable growth; leadership; two agendas & structural change; what the article does not give).
- Uses the exact Master tag set (`[A]`, `[C]`, `[P]` none used, `[I]`, `[Local]`). All 94 quotes in `concepts.md` are `FOUND`, 15 words or fewer, with printed HBR page locators.

### 4. `references/worked-example.md`
- Carried whole and unchanged from v0.4:
  - Case 1 (やまびこ食卓株式会社, fictional): v0.3.0 run with correction notes, v0.3.1 full diagnosis, 5-line CEO memo follow-up (section 6a), meeting questions follow-up (section 6b), self-check results.
  - Case 2 (みなと川工業株式会社, fictional): multi-segment company whose plan is targets and programmes, provisional OE-only diagnosis.
  - Marked explicitly as examples, not templates.

### 5. `references/decision-stage-note.md`
- Carried whole and unchanged from v0.4: v0.2's incremental economics and `keep / stage / switch / pause` gates (steps 4–7 and decision parts of step 8).
- Tagged `[Local]`. Explicitly NOT loaded during the porter-tradeoffs diagnosis and never presented as Porter's method.

### 6. `references/changelog.md` & `references/history/`
- `changelog.md`: v0.1 → v0.2 → v0.3.0 → v0.3.1 → v0.4 → v0.6.0 full record, including the verbatim `v0.3 → v0.3.1` replaced-text diff and provenance table.
- `history/v0.1-runtime.md` and `history/v0.2-runtime.md`: kept whole and unchanged as historical records.

### 7. `scripts/quote_check.py`
- Carried unchanged from v0.4 for local G1 quote-gate verification (`research`, `skill`, and `skillmd` modes).

---

## Gate 1 / F9 Custody Check Summary (v0.6.0)
- **F1 (Header block):** Present with FW ID (`porter-tradeoffs`), framework name, exact author credit, version (`0.6.0`), and Master reference pin.
- **F2 (Source pin & tags):** Master tag set (`[A]`, `[C]`, `[P]`, `[I]`, `[Local]`), printed HBR page mapping (`PDF + 58`), absent evidence marked `not supplied` / `資料にない` / `不明` / `要確認`.
- **F3 (Mandatory output rules verbatim):** Exact English and Japanese credit lines and `FOUND`-quote rule copied verbatim from `references/sources-and-credit.md` and `references/quote_check.md`.
- **F4 (Self-check list complete):** All 16 diagnosis/job/evidence checks + M1–M7 memo checks + plain-explanation check reproduced in full.
- **F5 (Exclusions named):** *Competitive Advantage* (1985), OnPoint editorial PDF pp. 1/2/21, `ELIDED`/`NOT FOUND`/>15-word quotes, rejected S1/S4/S5 claims, v0.2 decision gates, and new-strategy design explicitly listed.
- **F6 (No additions rule):** Present.
- **F7 (Deviation classes D1–D21):** Carried verbatim in `SKILL.md` v0.6.1 (Deviation Classes (F7) section). Correction: this summary originally stated the list was carried in v0.6.0; it was not, and that statement is corrected here; sweep addressed D5 (plain block first), D6 (plain-first glossing, max 3 jargon terms in ①/③), D7/D8 (exact credit line and FOUND-quote rule), D11 (complete Master output spec and missing-evidence holds), D19 (no invented facts; absent facts marked `要確認`), and D21 (no internal codes/tags in reader-facing output).
- **F8 (Reader layers, fixed shape):** ① まず3行 → ② Full framework output → ③ わかりやすい説明ブロック（the library）.
- **F9 (Internal self-check gate):** Run internally before sending; never printed in reader-facing output.
- **F10 (Test hooks, no test content):** Cold test cases C12, C14, C15 are NOT copied into the skill.
- **F11 (No leakage):** Internal tags, rule numbers, and FW codes barred from reader-facing output.
- **F12 (Custody):** Version 0.6.0 supersedes the truncated v0.5 draft; v0.4 base package remains unchanged beside it; Master Index not edited.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the settled catalogue form of the 2026-12-20 reader order patch (this line is one of the Master-silent lines: the Master carries no reader order statement of its own, and the skill's F8 is the operative statement). No other content is changed.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## Solo-Owner Minimum Intake（最小入力・個人事業主向け）
[Local] 小規模事業者が「うちのやり方は戦略になっているか見てほしい」と相談した場合、本体の手順に入る前に次の4点だけを短い1往復で確認する（入力の確認）。欠けている項目は「未確認（not supplied）」として進め、推測で埋めない：
1. お店の名前と、何を誰に売っているか。
2. お店が自分で言っている方針（例：「近所で一番安い」「注文を受けてから作る」）。
3. 比べられる近所のお店や代わりの選択肢と、そのお店との違い。
4. 日々の仕事のやり方で、他と違うと思うもの（仕入れ、作り方、売り場、接客など）を3つ以上。

## Unverified & Honesty Gate（未確認データの扱い）
[Local] 活動の事実が6つ未満、または比べる相手の事実がない場合、判定を言い切ってはならない。その場合は判定を「暫定」とし、判定を最も変えうる足りない事実を先に挙げる。 手元にない数字・回答・記録は「未確認」または「not supplied」と書き、推測値を実測のように見せない。未確認の項目がある場合は、それを確かめる今週の小さな確認手順（誰に・何を・いつまで）を1つ添える。

## Amendment 2026-12-26 (Batch 3 solo-owner usability & fault fix: 0.6.5)
Bumped from 0.6.4 to 0.6.5. Aligned the title version and the four part banners (they read v0.6.0) with the frontmatter and header version 0.6.4, then bumped all three to 0.6.5. Older version numbers inside the custody record and history are left as history. Added a 4-question Solo-Owner Minimum Intake and an Unverified & Honesty Gate in solo-owner words, consistent with the existing thin-inputs rule. All Master output rules, exclusions, credit lines, and earlier amendment notes are preserved.
---

## Version note (2026-12-27)
- v0.6.6 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `porter-tradeoffs` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

**Designed template specification (249-framework slide library):**
- **Framework:** Trade-offs and activity fit / トレードオフと活動のつながり
- **Subject:** Strategy
- **Core question:** Is our strategy hard to copy, or are we just good?
- **Template slide count:** 3
- **Visual layout and drawing structure:** a map of what the company stands for (three circles) and what it does (six boxes), joined by lines; one thing that clashes hangs on a broken line with a cross; at the right what we don't do and what a copier would lose

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Version note (2026-12-28)
- v0.6.8 (2026-12-28): Standardized framework name to Brand Holotype Model in full per owner naming rule.
