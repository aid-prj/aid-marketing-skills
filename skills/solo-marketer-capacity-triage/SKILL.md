---
name: solo-marketer-capacity-triage
version: "1.0.5"
description: "Run Solo-Marketer Mode (conditional Stage 0S in Chain C1, with a narrow entry check from Chain C9) to triage workload for solo, dual-role (兼務), or 1-2 person Japanese corporate marketing teams. Produces a ten-field SoloMarketerCapacityRecord covering full Capacity Inventory and single binding bottleneck, explicit Stop-Doing / Defer List with pull-based new-request rule, Core-in-house vs. Context split with Chain C9 handoff packet, one-page Minimum-Viable Reporting Cadence, and structured Solo Decision Sanity-Check (assumption check plus pre-mortem). Strictly model-agnostic and tool-agnostic."
---

# Solo-Marketer Capacity Triage (ひとりマーケター業務トリアージ)

## F1 Header block
Skill: Solo-Marketer Capacity Triage (ひとりマーケター業務トリアージ / やめることリストと判断チェック) | Canonical slug: solo-marketer-capacity-triage | Mode name: Solo-Marketer Mode (ひとりマーケター・モード) | Author credit: Goldratt (Theory of Constraints), Collins (Stop Doing), Porter (1996), Moore (2005, adapted), Klein (2007), and Kanban University, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28, Chain C1 V4 Round 3 final polish on v1.0.3) | Scope: Operating capacity triage, explicit stop-doing governance, in-house vs. outsourcing boundary setting, minimum-viable internal reporting, and solo decision sanity-checks for Japanese corporate solo marketers, dual-role (兼務) marketers, and 1-2 person marketing teams.

Placement:
- Primary home: Chain C1, as conditional Stage 0S placed after Stage 0 root-problem diagnosis and before the Market Reality Bridge. Runs only when (1) the requester is a solo marketer, a dual-role (兼務) marketer, or a 1-2 person marketing team as stated in the RouteRecord or `corporate-marketing-intake` fact sheet, AND (2) Stage 0 finds that the binding constraint is operating capacity, request intake, internal reporting load, or the absence of a reviewer for the marketer's own decisions (or the requester asks what to stop, how to cope alone, or whether to outsource without naming an external vendor proposal).
- Secondary entry: Chain C9 entry check only (not a new audit stage). When a case reaches Chain C9 framed as "should we outsource" or "we need outside help" and no external quote, proposal, or budget request exists yet, Chain C9 records that the real question is capacity and scope and routes the case to Chain C1 Stage 0S. When a case is framed strictly as an audit of an existing vendor quote, proposal, or media plan and no capacity, intake, reporting, or reviewer bottleneck is stated or found, Chain C9 runs its normal audit unchanged. An existing quote alone does not skip Stage 0S: a solo, 兼務, or 1-2 person marketer who holds an agency quote and asks what to stop, how to cope alone, or whether capacity is the constraint still runs Stage 0S, and the existing quote is carried as a Field 1 input.
- No new chain and no new front-door row are created. Solo overload without a vendor proposal continues to reach Chain C1 through the existing root-problem front door.

Scope statement: this skill produces only the ten-field SoloMarketerCapacityRecord specified at F3. It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or software products, and every record it produces can be kept in whatever system the company already uses (the company's task list, a shared sheet, or paper). An assistant may help fill the records, but all stop, defer, outsource, and sign-off decisions stay with the marketer and the named decider. This skill does not audit external vendor quotes (`quote-and-proposal-audit`), design kanban boards (`kanban-agile-marketing`), diagnose upstream marketing strategy (`current-reality-tree`, `porter-tradeoffs`), write boss-facing persuasion prose (`corporate-managing-up-and-alignment`, `one-page-memo`), or give health/medical advice. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Bottleneck-first triage: [SOURCE] Eliyahu M. Goldratt, Theory of Constraints (five focusing steps: identify, exploit, subordinate, elevate, repeat without inertia), as pinned in `theory-of-constraints`. Applied at task level: rank work by contribution to the agreed business goal per hour of the marketer's constrained time, and subordinate non-bottleneck work by stopping, deferring, or moving it rather than speeding it up.
- Stop-doing discipline and trade-offs: [SOURCE] Jim Collins, "How Do You Do Stop Doing?", https://www.jimcollins.com/media_topics/StopDoing.html (keep a stop-doing list beside the to-do list and review it first; force-rank current projects and cut the bottom share; apply the Drucker blank-page question: "if we were starting fresh, would we start this?"); Michael E. Porter, "What Is Strategy?", Harvard Business Review, November-December 1996, https://alea.ee/wp-content/uploads/2023/04/Porter_What-is-Strategy.pdf ("The essence of strategy is choosing what not to do").
- Pull rule and WIP cap: [SOURCE] Kanban University, WIP limits and pull rule, as pinned in `kanban-agile-marketing`. Borrowed rule only: new work starts only when an active slot frees under the cap.
- Core versus Context boundary: [SOURCE] Geoffrey Moore, *Dealing with Darwin* (2005), Core versus Context, summarized at https://roadmap.one/blog/posts/blog6-8-core-vs-context/ (secondary source). Adaptation note: the solo corporate marketer Core-in-house line (customer insight, the brief, priority and stop decisions, final sign-off, account and data ownership, and the decision record) is this skill's own adaptation of Moore's distinction, not Moore's wording.
- Solo decision sanity-checks: [SOURCE] Gary Klein, "Performing a Project Premortem", Harvard Business Review, September 2007, as pinned in `pre-mortem` (crediting Mitchell, Russo, and Pennington 1989 for prospective hindsight in generating failure reasons); `playing-to-win` "what would have to be true" assumption check.
- Japanese solo-marketer working practice: [SOURCE] SOKKIN MATCH, マーケティング担当1人で回すための仕事の仕分けと時間の組み方 (2026), https://sokkin-match.me/base/marketing/13793; 都会の喧騒から, ひとりマーケターの仕事が多すぎるとき (2025-12-22), https://tokainokenso.com/2025/12/22/9603/; 都会の喧騒から, ひとりマーケターに相談相手がいないとき (2025-12-12), https://tokainokenso.com/2025/12/12/9388/; 都会の喧騒から, ひとりマーケターの仕事術, https://tokainokenso.com/solo-marketer-guide/; デジタル化の窓口, マーケティング内製化の進め方, https://digi-mado.jp/articles/a8a8c95b-73d5-4db8-a53a-19045566a3ae/; find-unique, 営業とマーケティングの兼任業務のリスクとは？, https://find-unique.co.jp/media/sales-and-marketing-concurrently/; シンプリック, 広報・マーケティング兼任を成功させるコツと成果の出し方, https://simplique.jp/pr-marketing-dual-role/.
- Supporting context: [SOURCE] The Marketing Meetup, *State of Marketers 2026* (n = 1,248, mostly UK), https://themarketingmeetup.com/state-of-marketers/ (context only, not Japanese data; illustrates that solo marketers face an isolation and support deficit, not only long hours).
- Source limits: Japanese practice articles are practitioner or vendor articles describing working practice, not controlled evidence. Several publish alongside outsourcing or matching services; their outsourcing material is used only for handoff packet contents, never as a default recommendation to outsource. No source prescribes universal hour thresholds; this skill judges by which time type overflows and which stays zero across several weeks using each company's own records.
- Corporate Production Layer: [Local] Chain C1 Stage 0S conditional placement, Chain C9 entry check and Stage 1 handoff contract, integration with `corporate-managing-up-and-alignment`, `one-page-memo`, `boss-agreement-kit`, and `decision-journal-and-kill-criteria`, anti-fabrication rules, and the Delivered-Sheet Gate (2026-12-28).
- Tool and model neutrality rule: every triage, classification, reporting, and sanity-check rule applies to supplied workload facts and business goals, never to a named AI model or software product.
- Evidence labels: [SUPPLIED] verified internal task logs, calendar/mail/chat records, RouteRecord or `corporate-marketing-intake` fact sheet, standing report lists, or stated decider rules with date; [SOURCE] pinned framework or working-practice rule; [Local] corporate chain wiring and quality gates.
- Anti-fabrication and anti-peer-review discipline: missing inputs are written "not supplied" (in Japanese reader text: 材料なし or 要確認). Never invent hours, task counts, requester motives, or campaign results. Never present an assistant's critique as a peer review or as evidence; every assumption's basis must be labeled explicitly.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Solo-Marketer Capacity Triage (ひとりマーケター業務トリアージ)** (`solo-marketer-capacity-triage`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Run Solo-Marketer Mode (conditional Stage 0S in Chain C1, with a narrow entry check from Chain C9) to triage workload for solo, dual-role (兼務), or 1-2 person Japanese corporate...):

1. **Verified intake facts and current business bottleneck**: Documented team goal, current funnel or operational numbers, and confirmed constraints from intake records (dated within 30 days).
2. **Evidence state of prerequisite upstream steps**: Explicit record of which upstream diagnosis, research, or strategy outputs already exist (with dates) versus which are missing (current cycle).
3. **Available team capacity, timeline, and budget envelope**: Confirmed hours, skill availability, deadlines, and spend limits governing which workflow path is feasible (dated within 30 days).
4. **Explicit success criterion for the routed engagement**: Agreed deliverable, decision owner, and definition of done before dispatching downstream skills (current cycle).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (intake fact-base verification, upstream-artifact inventory, and capacity/deadline constraint check). Never fabricate assumptions or output a final recommendation on unverified premises.

## F3 MANDATORY OUTPUT RULES
<!-- BEGIN OUTPUT SPEC -->
Emit one complete **SoloMarketerCapacityRecord** containing all ten fields below in order. When outputting in Japanese for Japanese corporate users, show key terms in both languages on first use: やめることリスト（Stop-Doing List）, 確認待ち（confirmation wait）, 内製・外注の線引き（Core / Context split）, 最小限の定例報告（Minimum-Viable Reporting Cadence）, ひとり判断チェック（Solo Decision Sanity-Check）.

**Interactive Pacing Rule (mandatory for live turns):** Ask at most **3 to 4 plain-Japanese questions per turn**. Never dump the full inventory request in one turn. Start with these three:
1. いま抱えている業務を、思い出せる範囲で挙げてください（会議・確認待ち・報告づくり・急な依頼も含みます）
2. 優先順位や「やめること」を決める人は誰ですか
3. いつまでに、何を決めたいですか
Ask follow-up questions, at most 3 to 4 per turn, only for items needed to name the binding bottleneck or the stop and defer candidates.

Field 1. Solo-Marketer Mode intake and role classification (役割類型と発動確認):
- Record requester role type (select one from [SUPPLIED] intake):
  1. Dedicated solo marketer (専任ひとりマーケター: one marketer with no marketing peer).
  2. Dual-role marketer (兼務マーケター: marketing combined with sales, PR, HR, or another function; name the other role explicitly).
  3. Direct report to an executive (経営直下マーケター: placed directly under the president or an executive, where decisions and coordination collect on one person).
  4. Small 1-2 person marketing team (1-2名体制).
- Confirm entry path: Chain C1 Stage 0S trigger met (team size and capacity/intake/reporting/reviewer bottleneck confirmed at Stage 0) OR Chain C9 entry check redirect (outsourcing question with no external quote or proposal yet).
- Record any vendor quote, proposal, or media plan already received as a Field 1 input (attach it later to the Field 6 packet only when outsourcing is chosen). Apply E4 only after this entry path is recorded: bypass Stage 0S to Chain C9 Stage 1 only when the request is framed strictly as a vendor quote, proposal, or media-plan audit and no capacity, intake, reporting, or reviewer bottleneck is stated or found. Never skip capacity triage for a solo, 兼務, or 1-2 person marketer who happens to hold an agency quote.
- Record agreed business goal, named decider (who holds authority over priority, budget, and stopping work), and inventory observation window (target: 2-4 weeks of calendar, mail, or company chat records; if only 1 week is supplied, label explicitly as "one-week window / 1週間分の記録"). If the 2-4 week log is absent, accept the requester's stated task list (本人が挙げた業務リスト) as the working inventory, label it as a stated list rather than a multi-week record, and do not stall the triage. If the business goal is missing or disputed, trigger E1 (`RETURN TO STAGE 0`).

Field 2. Step 1 - Capacity Inventory and single binding bottleneck (業務棚卸しと単一ボトルネック):
- Build the complete active task and ad-hoc request table from [SUPPLIED] records, or, when the 2-4 week log is absent, from the requester's stated task list recorded in Field 1 (label those rows as stated, not as logged records). Explicitly include meetings, 確認待ち（confirmation wait）, counting and report preparation, and sudden ad-hoc requests (not only campaigns). When the role is 兼務, add the other role's fixed load as separate rows so short-cycle evaluated duties are visible.
- Required columns for every row:
  - Item (業務・依頼名)
  - Requester (依頼元)
  - One-line purpose (目的を1行で)
  - Deadline and flexibility (期限: fixed due to law, contract, customer promise, event date, or approval vs. movable)
  - Weekly hours including preparation and waiting (週あたり時間: 準備・待ち時間込み; write "not supplied" if absent, never estimate silently)
  - Who can re-decide priority (優先順位を再判断できる人)
  - Work class (select one): `outcome work` (成果直結業務), `mandatory maintenance` (必須維持業務: legal, contract, security, customer notices), `learning and improvement` (学習・改善), or `unclear purpose` (目的不明). Rule: `mandatory maintenance` is never stopped solely because it does not convert.
- Split the recorded week into the six time types: `実行 (execution)`, `調整 (coordination)`, `確認待ち (confirmation wait)`, `見直し (review)`, `学習 (learning)`, `引き継ぎ (handover)`. Where multiple weeks are supplied, compare weeks, mark busy weeks, and note which time type overflows and which sits at zero.
- Name the single binding bottleneck from evidence: marketer's own execution hours, coordination load, confirmation waits, or a decision nobody is allowed to make. Attach evidence status: `[SUPPLIED]` with the specific rows proving it, or `未確認 (unconfirmed)` with the exact observation that would settle it.

Field 3. Step 2 - Explicit Stop-Doing / Defer List and active initiative cap (やめることリスト・保留リストと同時並行上限):
- Sort every inventory item into one of four buckets: `手元に残す (keep)`, `人に渡す (hand off)`, `仕組みに回す (systematize)`, or `やめる (stop)`, applying four explicit questions: (1) link to the agreed business goal, (2) impact if delayed, (3) whether only this marketer can judge it, and (4) whether the procedure is fixed. Apply the Collins/Drucker blank-page question ("if we were starting fresh, would we start this?") to any task continuing by habit.
- Force-rank kept initiatives and hold active initiatives to 1-2 concurrent items unless the decider sets a different cap. Score kept initiatives on closeness to the business goal, sustainability under current capacity, compounding value, and downstream handoff readiness. For every kept initiative, specify four locked fields before execution continues: purpose, metric, continue condition, and stop condition.
- Emit the standing やめることリスト（Stop-Doing List） / Defer List table with six required columns:
  - Item (対象業務)
  - Action: `stop` (やめる) or `defer` (保留)
  - Reason (理由)
  - Date (決定・停止日)
  - Restart condition stated as a concrete observable change (再開条件: concrete trigger, never "when there is time / 余裕ができたら")
  - Decider and status (決裁者と状態: any item owned or required by another department, required by the boss, or belonging to the other role in a 兼務 arrangement MUST be marked `decider confirmation needed / 決裁者確認待ち` and never stopped unilaterally).

Field 4. Step 2 - Pull-based new-request rule, freed-time destination, and confirmation-wait rule (新規依頼ルール・捻出時間の使い道・確認待ちルール):
- New-request rule (no silent absorption): any incoming request is accepted only by (a) naming the kept item that stops, is deferred, or is narrowed, (b) placing the request in the next cycle, or (c) running it as a bounded test. Route the choice to the decider through `corporate-managing-up-and-alignment` Field 4 (Option A Reprioritize, Option B Queue, Option C Bounded test) using a single-sheet weekly request view (request, requester, deadline, hours including prep and wait).
- Freed-time destination (named BEFORE time is freed): specify exactly where hours freed by stopping, systematizing, or handing off will go (e.g., review, learning, handover records, or the 1-2 kept initiatives) so ad-hoc requests and extra reports do not refill the slot.
- Confirmation-wait rule (mandatory whenever 確認待ち is the binding bottleneck or a major overflow): agree three items with the decider BEFORE proposing any outside help: (1) named checker, (2) reply deadline, and (3) what happens if no reply arrives by the deadline.
- Exploit before elevate (Theory of Constraints): list changes that recover constrained hours without stopping work or adding capacity (batching checks, fixed confirmation slots, templates), and apply them before proposing outsourcing.

Field 5. Step 3 - Core / Context split (内製・外注の線引き / Core vs. Context):
- Label every kept item as `Core-in-house` or `Context`:
  - `Core-in-house` (adapted from Moore 2005): judgement and ownership work that stays inside the company (customer insight, the brief, priority and stop decisions, final sign-off, ownership of accounts and data, and the record of why).
  - `Context`: necessary execution that can be specified with a fixed procedure and a clear done condition (routine production, ad operations execution, formatting, report compilation).
- For each `Context` item, select one disposition: `keep`, `systematize (template or checklist)`, `hand to another department`, or `outsource`. Rule: the stop/keep judgement itself is never outsourced, and outsourcing does not remove internal checking time.

Field 6. Step 3 - Chain C9 Handoff Packet (外部委託・C9引き継ぎパケット):
- Populate this field ONLY when one or more `Context` items are selected for `outsource` (otherwise write "not applicable: no outsourcing selected / 該当なし").
- Required packet contents before approaching a vendor or entering Chain C9 Stage 1:
  - Task scope and explicit done condition (業務範囲と完了条件)
  - Current weekly hours including preparation and rework (現行の週あたり工数)
  - Named internal checker and reply deadline (社内確認者と返信期限)
  - Materials and access the receiver needs (引き継ぎ資料・権限)
  - Explicit in-house custody list: accounts, data, decision record, and procedures kept inside the company (社内保持リスト)
  - Budget approval status: if outsourcing requires budget approval, route approval to `corporate-managing-up-and-alignment` and, when a formal decision paper is required, to `one-page-memo`. Order: draft `one-page-memo` first, then attach a `boss-agreement-kit` A4 meeting paper alongside the locked memo when an A4 paper is needed. Do not package the capacity record directly in `boss-agreement-kit` in place of `one-page-memo`.
- Routing rule: hand this packet to Chain C9 Stage 1 (`quote-and-proposal-audit`) ONLY when outsourcing is chosen AND a vendor quote, proposal, or RFP response has been received (quote/RFP handoff ready). If a quote or RFP is only requested but not yet received, keep the packet, write "awaiting vendor quote" in Field 9, and do not enter Chain C9 Stage 1 until the quote arrives. If work goes to another department or is systematized in-house, do NOT enter Chain C9. If an existing quote was carried as a Field 1 input and outsourcing is chosen, attach that quote to this packet.

Field 7. Step 4 - Minimum-Viable Reporting Cadence (最小限の1ページ定例報告設計):
- Audit every recurring internal report in a table: report name, requester, frequency, preparation hours, who uses it for which concrete decision, and proposed action (`keep`, `merge`, or `stop / defer` candidate routed to Field 3). A report nobody uses for a decision is a stop or defer candidate, subject to decider confirmation.
- Define one fixed-format, one-page recurring report (monthly by default, or the cadence already agreed with the boss in `corporate-managing-up-and-alignment` Field 2):
  1. Last period's numbers on the activity -> inquiry -> meeting -> order ladder (活動・問い合わせ・商談・受注の推移)
  2. Movement in leading indicators agreed in advance (事前合意した先行指標の動き)
  3. Next period's move: kept initiatives and stopped initiatives with a one-line reason each (次期の打ち手と継続・停止項目および各1行理由)
  4. Compact current Stop-Doing / Defer List (現在のやめることリスト要約)
- Separate information-only updates from decision items: any item needing a formal yes goes to `one-page-memo`, not into a longer recurring report.
- Keep the layout fixed period-to-period so comparisons stay readable. Mark status as `agreed` or `decider confirmation needed / 決裁者確認待ち` (never cancel a boss-required report unilaterally).

Field 8. Step 5 - Solo Decision Sanity-Check Record (ひとり判断チェック記録):
- Run one record for each pending decision on strategy, initiative choice, creative direction, or outsourcing that the marketer would otherwise make without a peer reviewer (if no pending decision exists, state "none supplied").
- Required six parts per decision:
  1. Decision statement, options considered, and decision deadline.
  2. Assumption check (`playing-to-win`): list the 2-3 governing assumptions the decision depends on. For each assumption, label its basis strictly as `customer evidence (顧客根拠)`, `internal observation (社内観察: sales, product, customer success)`, `outside opinion (社外意見)`, or `own guess (自身の推測)`; state what would have to be true; name the smallest check that would confirm or break it with a target date. Any unchecked assumption stays labeled `unconfirmed (未確認)`.
  3. Pre-mortem pass (`pre-mortem`): assume the preferred option has failed by the horizon date; list failure reasons; rank top reasons by damage and plausibility; assign one concrete plan change and one early warning sign to each top reason.
  4. Missing-view check: name one perspective not yet represented (customer, sales, product, or outside peer) and who could supply it. Outside advice widens perspective but is never treated as customer evidence.
  5. Route: decisions within the marketer's own authority are recorded with this check; decisions on budget, priority, or stopping work go to the decider with three items: (a) the question in one sentence, (b) the marketer's own hypothesis, and (c) the numbers table. Any strategy commitment returns to the Chain C1 Risk and Economics Gate and owner approval.
  6. Review date for recording in `decision-journal-and-kill-criteria` only after the decider approves the commitment.

Field 9. Open decider confirmations and wellness boundary log (決裁者確認待ち一覧と範囲外境界):
- Consolidate every item awaiting decider confirmation (other-department stops, boss-required reports, dual-role 兼務 trade-offs, confirmation-wait rules, outsourcing budget) with owner, target conversation route, and next date. When outsourcing is chosen but the vendor quote or RFP response has not arrived, record "awaiting vendor quote" here. When a higher-precedence verdict is emitted, also name any co-occurring `CAPACITY STILL OVER` condition and any prepared Field 6 packet as open items here.
- Wellness boundary check: if supplied facts indicate health impact or exhaustion beyond workload design, state plainly that health and personal recovery are outside the scope of workload triage and point to the company's own consultation route (HR, manager, occupational health) without offering medical, psychological, or personal advice.

Field 10. Chain C1 / Chain C9 Handoff Contract and Verdict (チェーン連携契約と判定):
- Upstream link: Chain C1 Stage 0 (`current-reality-tree`, `double-loop-learning`, `meadows-leverage-points`, `theory-of-constraints`) via `corporate-marketing-intake` / RouteRecord, OR Chain C9 entry check (outsourcing question without a quote or proposal yet).
- Downstream wiring (name only the routes triggered by the verdict below):
  - Tradeoff and stop-doing conversations (Options A Reprioritize, B Queue, C Bounded test) and reporting cadence alignment: `corporate-managing-up-and-alignment` (Field 4 and Field 2).
  - Formal executive approval (outsourcing budget, stopping another department's report, changing a boss-mandated cadence): draft `one-page-memo` first; only after that memo is locked, attach a `boss-agreement-kit` A4 meeting paper alongside the locked memo when an A4 meeting paper is needed. Do not send the capacity record to `boss-agreement-kit` in place of `one-page-memo`.
  - Commitment record for agreed stop list, restart conditions, assumptions, and review date: `decision-journal-and-kill-criteria`, written only after approval. The decider's recorded agreement to the stop list counts as the approval for the journal entry. Write the `strategic-decision-check` date as "not applicable: Stage 0S operating commitment".
  - Vendor quote or proposal audit after outsourcing is chosen and a quote, proposal, or RFP response has been received (handoff ready): Chain C9 Stage 1 (`quote-and-proposal-audit`) carrying the Field 6 Handoff Packet. If the quote is only requested and not received, do not enter Chain C9 Stage 1.
  - Strategy or goal dispute: return to Chain C1 Stage 0.
  - Post-decision review of kept initiatives at the agreed review date: Chain C11.
- Emit exactly ONE verdict from this five-value set:
  - `TRIAGED`: Stop list, Core/Context split, reporting cadence, and solo checks are written and agreed by the decider -> proceed to `decision-journal-and-kill-criteria` and Chain C11 at review date.
  - `DECIDER CONFIRMATION NEEDED`: Stop, defer, cadence, dual-role, or outsourcing choices require decider sign-off -> route to the executive artifact chosen by the Executive Artifact Picker below, which takes precedence over any fixed route: an informal consultation (口頭相談), single-owner decision, or rapid meeting sheet goes to `boss-agreement-kit`; a formal ringi (稟議), budget approval, strategy lock, multi-department sign-off, or other 1-page decision memo goes to `one-page-memo` (draft first); pre-meeting nemawashi (根回し), ongoing executive reporting, or a priority/tradeoff script goes to `corporate-managing-up-and-alignment`.
  - `CAPACITY STILL OVER`: Sorting and stopping alone do not close the capacity gap across several weeks -> present decider choice: reset confirmation flow, outsource Context (then Chain C9), or add capacity.
  - `RETURN TO STAGE 0`: Overload is a symptom of an unclear strategy or disputed business goal -> return to Chain C1 Stage 0 before writing a stop list on an unverified goal.
  - `HANDOFF C9`: Outsourcing is chosen, its budget is approved or not required, a Context slice is defined in Field 6, and a vendor quote, proposal, or RFP response has been received (quote/RFP handoff ready) -> enter Chain C9 Stage 1 (`quote-and-proposal-audit`) with the Field 6 Handoff Packet. A quote that is only requested but not received does not fire `HANDOFF C9`.
- Verdict precedence (apply in this order when more than one verdict trigger holds; emit exactly one verdict):
  1. `RETURN TO STAGE 0` if E1 applies.
  2. `DECIDER CONFIRMATION NEEDED` if any stop, defer, cadence, dual-role, or outsourcing budget item awaits the decider. Carry `CAPACITY STILL OVER` and any prepared Field 6 packet as named open items in Field 9.
  3. `CAPACITY STILL OVER` if the capacity gap remains across several weeks after all decider items are agreed.
  4. `HANDOFF C9` only when outsourcing is chosen, its budget is approved or not required, and the quote/RFP handoff is ready (the quote, proposal, or RFP response has been received).
  5. Otherwise `TRIAGED`.
  Precedence order: `RETURN TO STAGE 0` > `DECIDER CONFIRMATION NEEDED` > `CAPACITY STILL OVER` > `HANDOFF C9` > `TRIAGED`. When a quote is requested but not yet received, record "awaiting vendor quote" in Field 9 and emit `DECIDER CONFIRMATION NEEDED` or `TRIAGED` according to this precedence; enter Chain C9 Stage 1 only when the quote arrives.
- **Executive Artifact Picker (deterministic 3-row selection rule):** at Stage 0S exit, when the verdict sends the marketer to a decider or executive conversation, choose exactly one executive artifact with this rule, the same rule used by `one-page-memo`, `boss-agreement-kit`, and `corporate-managing-up-and-alignment`. An informal pre-meeting consultation is not routed to `corporate-managing-up-and-alignment` by default; row (a) selects `boss-agreement-kit`.
  | Decision / Communication Context | Primary Artifact | Supporting Skill (only when needed) |
  | :--- | :--- | :--- |
  | (a) Informal boss / verbal consultation (口頭相談), single-owner decision, or rapid meeting sheet | `boss-agreement-kit` | `rapid-daci-decision-roles` only if decision authority is disputed |
  | (b) Formal ringi (稟議), budget approval, strategy lock, or multi-department sign-off | `one-page-memo` (draft first) | Attach `boss-agreement-kit` A4 paper alongside after memo lock; `rapid-daci-decision-roles` upstream if authority is disputed |
  | (c) Pre-meeting nemawashi (根回し), ongoing executive reporting, or priority/tradeoff script | `corporate-managing-up-and-alignment` | Hand off to `one-page-memo` when a formal decision paper is needed; `rapid-daci-decision-roles` only if authority is disputed |
  In ① and ③, name the chosen artifact in plain Japanese (上司への短い相談メモ, 1枚の決裁メモ, 上司とのすり合わせメモ) and keep the skill slugs in ② only.
- **Plain-Japanese verdict labels (user-facing):** in ①, ②, and ③, write the single verdict with its plain-Japanese label, never the bare English token:
  - `TRIAGED` = 整理完了
  - `DECIDER CONFIRMATION NEEDED` = 決裁者の確認が必要
  - `CAPACITY STILL OVER` = 業務量がまだ超過
  - `RETURN TO STAGE 0` = 目標の確認に戻る
  - `HANDOFF C9` = 外注見積の確認へ進む
- **Optional metadata footer:** place the English verdict tokens and mode tokens (`TRIAGED`, `DECIDER CONFIRMATION NEEDED`, `CAPACITY STILL OVER`, `RETURN TO STAGE 0`, `HANDOFF C9`, `Solo-Marketer Mode`, `SoloMarketerCapacityRecord`) only in an optional metadata footer kept separate from user-facing output. Never place that footer on a delivered sheet.
<!-- END OUTPUT SPEC -->

Credit: Goldratt (Theory of Constraints), Collins ("How Do You Do Stop Doing?"), Porter (1996, "What Is Strategy?"), Moore (2005, *Dealing with Darwin*, adapted), Klein (2007, "Performing a Project Premortem"), Kanban University (WIP limits and pull rule), and Japanese corporate solo-marketer working practice; the library Corporate Production Layer v1.0.0 (2026-12-28).

## F4 Stop-and-ask and escalation gates
- E1 (Unclear strategy or disputed goal): if Field 1 or Field 2 reveals that overload stems from an unagreed business goal or contradictory strategy across executives, stop writing a permanent stop list, emit `RETURN TO STAGE 0`, and route back to Chain C1 Stage 0.
- E2 (Mandatory maintenance protection): if a stop candidate is required by law, contract, security, or a customer promise, block removal, label it `mandatory maintenance`, and keep it funded regardless of conversion attribution.
- E3 (Unilateral stop block): if any stop, defer, or report-cut candidate is owned by another department, required by the boss, or belongs to the non-marketing half of a 兼務 role, mark `decider confirmation needed`, emit `DECIDER CONFIRMATION NEEDED`, and route to `corporate-managing-up-and-alignment` Field 4 (and `one-page-memo` if formal approval is needed).
- E4 (Existing vendor quote, checked only after Field 1): after Field 1 records the entry path, if the case is framed strictly as an audit of an existing quote, proposal, or media plan and no capacity, intake, reporting, or reviewer bottleneck is stated or found, route to Chain C9 Stage 1 (`quote-and-proposal-audit`). If a capacity bottleneck is stated or found at Stage 0, or the requester is a solo, 兼務, or 1-2 person marketer asking what to stop or how to cope alone, run Stage 0S even when an agency quote is already in hand. Carry the existing quote as a Field 1 input, and attach it to the Field 6 packet when outsourcing is chosen. Never skip capacity triage only because a quote exists.
- E5 (Confirmation-wait bottleneck before outsourcing): if Field 2 shows `確認待ち (confirmation wait)` is the binding bottleneck, require the Field 4 confirmation-wait rule (checker, reply deadline, no-reply rule) to be agreed with the decider before recommending outsourcing.
- E6 (Health or exhaustion outside workload scope): if supplied inputs show signs of physical or mental exhaustion beyond workload design, stop optimizing hours, note the boundary plainly in Field 9, and point to the company's own consultation route without giving medical or counseling advice.

## F5 Exclusions
- Does NOT audit external vendor quotes, agency claims, or media plans (owned by Chain C9 `quote-and-proposal-audit`).
- Does NOT design kanban boards, sprint ceremonies, or full agile workflows (owned by `kanban-agile-marketing`).
- Does NOT redesign Goldratt's five focusing steps or run upstream root-problem diagnosis (owned by `theory-of-constraints` and Chain C1 Stage 0).
- Does NOT diagnose strategy-level trade-offs across market positions (owned by `porter-tradeoffs`).
- Does NOT write boss-facing persuasion prose, upward scripts, or formal approval memos (owned by `corporate-managing-up-and-alignment`, `one-page-memo`, and `boss-agreement-kit`).
- Does NOT name, compare, or recommend AI models or named software tools (task boards, spreadsheets, chat apps, analytics, or reporting products).
- Does NOT fabricate hours, task counts, requester motives, or campaign results when inputs are missing.
- Does NOT treat an assistant's critique as a peer review or as customer evidence.
- Does NOT create a new chain or a new front-door router row.
- Does NOT provide medical, psychological, or personal health advice.

## F6 Corporate Production Layer additions (v1.0.1)
- Conditional Stage 0S placement in Chain C1: preserves Chain C1's root-problem-first discipline while giving solo, 兼務, and 1-2 person teams a concrete operating triage before Market Reality Bridge. Other Chain C1 stages remain unchanged beyond reading SoloMarketerCapacityRecord.
- Narrow Chain C9 entry check: prevents solo overload from being framed prematurely as an outsourcing problem while supplying Chain C9 Stage 1 with a clean, custody-safe Field 6 Handoff Packet when outsourcing is genuinely warranted.
- Dual-role (兼務) visibility rule: requires the non-marketing role's fixed load to appear in the Capacity Inventory so short-cycle evaluated work (e.g., sales quotas or PR deadlines) does not silently starve marketing, and places cross-role stop decisions strictly on the decider.
- Bilingual first-use convention: for Japanese corporate outputs, pair Japanese working terms with their canonical English equivalents on first use so executives and marketers share one vocabulary.
- Anti-refill safeguard: naming where freed time goes before stopping or handing off work closes the documented failure mode where faster reports or freed hours are immediately consumed by new ad-hoc requests.
- Strictly model-agnostic and tool-agnostic: works identically on paper, a shared sheet, or the company's existing task list, with or without any AI assistant.

## F7 Output packaging
Deliver every run in three clearly separated blocks:
1. ① Plain-language Japanese summary (要点サマリー): 5-8 concise lines naming role type, binding bottleneck, top stop/defer candidates, active initiative cap, reporting cut, and the single verdict with next step.
2. ② Complete SoloMarketerCapacityRecord (Fields 1-10): full structured tables and records ready to copy into the company's task list, shared sheet, or meeting packet. Write the Field 10 verdict in ② with its plain-Japanese label.
3. ③ Immediate next action and decider confirmation checklist (次のアクションと決裁者確認リスト): who decides what, by when, and which downstream skill handles the next step (`corporate-managing-up-and-alignment`, `one-page-memo`, `decision-journal-and-kill-criteria`, or Chain C9 Stage 1).

## F8 Plain explanation layer (chartered)
When explaining this triage to a solo or 兼務 marketer or their manager in plain Japanese:
- Container rule: keep this explanation inside ① or a dedicated plain-language note, never mixed into evidence tables or verdict logic.
- Core message without distortion: 業務が回らない原因は個人の能力不足ではなく、依頼の入口・確認待ち・定例報告・相談相手不在が1人に集中する構造にあります。まず「今やっている全業務（会議・確認待ち・集計・突発依頼・兼務の固定業務を含む）」を可視化し、やめることリスト（Stop-Doing List）と新規依頼の差し替えルールを決裁者と合意することが出発点です。
- Boundary reminder: 必須維持業務（法務・契約・セキュリティ・顧客通知）は成果が見えにくいという理由だけで止めません。他部門依頼や上司指定の報告は独断で止めず、決裁者に選択肢を出して決めてもらいます。

## F9 Quality gates and Delivered-Sheet Gate
Before emitting final output, verify every gate passes:
- G1 (Placement & trigger): Stage 0S trigger or Chain C9 entry-check path is explicitly recorded in Field 1; no new chain or front-door row is claimed.
- G2 (Complete inventory): Field 2 includes meetings, confirmation waits, counting/reporting, ad-hoc requests, and (if 兼務) the other role's fixed load, plus the six-type weekly time split and single binding bottleneck with evidence status.
- G3 (Mandatory maintenance & unilateral stop guard): no `mandatory maintenance` item is marked `stop` solely for low conversion; every other-department, boss-owned, or cross-role stop item is marked `decider confirmation needed`.
- G4 (Stop list completeness): every row in Field 3 has item, stop/defer, reason, date, concrete restart condition (no vague "when there is time"), and decider; active initiatives capped at 1-2 unless decider set another limit, each with purpose, metric, continue condition, and stop condition.
- G5 (Pull rule & freed-time destination): Field 4 states the no-silent-absorption rule routed to `corporate-managing-up-and-alignment` Field 4, names where freed time goes before freeing it, and sets checker/deadline/no-reply rules whenever confirmation wait is the bottleneck.
- G6 (Core/Context & C9 gate): Field 5 keeps customer insight, brief, priority/stop decisions, final sign-off, accounts/data, and decision record in-house; Field 6 routes to Chain C9 Stage 1 ONLY when outsourcing is chosen and the quote/RFP handoff is ready (a vendor quote, proposal, or RFP response has been received). A quote that is only requested stays "awaiting vendor quote" in Field 9.
- G7 (Reporting cadence): Field 7 audits every recurring report, proposes a fixed one-page format, separates information updates from `one-page-memo` decision items, and requires decider agreement before cancelling boss-mandated reports.
- G8 (Solo decision sanity-check): Field 8 runs assumption check with explicit basis labels (`customer evidence`, `internal observation`, `outside opinion`, `own guess`), runs `pre-mortem`, names one missing view, never treats assistant output or outside advice as customer evidence, and routes budget/priority/stop decisions to the decider with the three-item packet.
- G9 (Verdict & zero fabrication): Field 10 emits exactly one of the five verdicts, selected by the precedence order `RETURN TO STAGE 0` > `DECIDER CONFIRMATION NEEDED` > `CAPACITY STILL OVER` > `HANDOFF C9` > `TRIAGED`; zero invented hours, counts, motives, or results; missing inputs written "not supplied" (材料なし / 要確認).
- G10 (Neutrality & Delivered-Sheet Gate): zero AI model names, zero named software/tool recommendations, zero em dashes or horizontal bars, zero internal leakage in ① or ③, and every table readable in the company's existing record medium.

## F10 Test hooks
1. Dedicated solo marketer overloaded by internal reports and confirmation waits: verify Field 2 catches confirmation waits as the binding bottleneck, Field 4 sets checker/deadline/no-reply rules before outsourcing (E5), Field 7 cuts unused reports to one page, and Field 10 emits `DECIDER CONFIRMATION NEEDED` routed to `corporate-managing-up-and-alignment` Field 4 and `one-page-memo`.
2. Dual-role (兼務) sales + marketing marketer: verify Field 2 logs sales fixed load as separate rows, Field 3 marks cross-role stops as `decider confirmation needed` (E3), and Field 10 routes the trade-off to the named decider rather than stopping marketing or sales tasks unilaterally.
3. Chain C9 entry-check redirect ("should we outsource?" with no quote): verify Field 1 logs the C9 entry-check redirect, runs Steps 1-3, and separates Core-in-house from Context. Emit `HANDOFF C9` with a complete Field 6 Handoff Packet ONLY if outsourcing is chosen, its budget is approved or not required, and a quote, proposal, or RFP response has been received. If a quote is only requested and not received, record "awaiting vendor quote" in Field 9 and emit `DECIDER CONFIRMATION NEEDED` if any decider item remains, otherwise `TRIAGED`. If budget or scope is unapproved, emit `DECIDER CONFIRMATION NEEDED`.
4. Unclear strategy / disputed executive goal: verify E1 fires, no permanent stop list is locked on an unverified goal, and Field 10 emits `RETURN TO STAGE 0`.
5. Pending solo creative/channel decision with no peer reviewer: verify Field 8 labels every assumption's basis (marking unchecked items `unconfirmed`), runs `pre-mortem` with ranked reasons + plan changes + warning signs, names a missing perspective, and routes budget/priority/stop decisions to the decider with the three-item packet.
6. Mandatory maintenance and exhaustion boundary: verify legal/contract/security/customer-notice tasks stay protected (E2), and severe exhaustion triggers E6 without medical advice.
7. Solo or 兼務 marketer who holds an agency quote and asks what to stop: verify E4 is applied only after Field 1, Stage 0S still runs, the quote is carried as a Field 1 input, and the case is not diverted to Chain C9 Stage 1 unless the request is framed strictly as a vendor quote audit with no capacity bottleneck.
8. Multiple verdict triggers (boss-required report awaiting the decider, capacity still over across weeks, and a quote in hand): verify Field 10 emits exactly one verdict using `RETURN TO STAGE 0` > `DECIDER CONFIRMATION NEEDED` > `CAPACITY STILL OVER` > `HANDOFF C9` > `TRIAGED`, and names the lower co-occurring conditions as open items in Field 9.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or any delivered sheet. Canonical skill slugs appear in ② only where Field 1, Field 4, Field 6, Field 7, Field 8, Field 10, or F4/F6 handoff contracts require them.

## F12 Custody
Every change is saved as a new version beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs are added or changed, with zero duplicate IDs or slugs.

## Procedure
1. Read [SUPPLIED] inputs from RouteRecord or `corporate-marketing-intake` (role type, team size, 兼務 duties, agreed business goal, decider, 2-4 week task/request log, recurring report list, pending decisions, any vendor quote already received). Do not apply E4 in this step.
2. Complete Field 1 (role classification, entry path, observation window, and any existing quote carried as a Field 1 input). If the business goal is missing or disputed, trigger E1 (`RETURN TO STAGE 0`). After Field 1 is recorded, apply E4: bypass Stage 0S to Chain C9 Stage 1 only when the request is framed strictly as a vendor quote, proposal, or media-plan audit and no capacity, intake, reporting, or reviewer bottleneck is stated or found. Otherwise continue Stage 0S, including when a solo or 兼務 marketer happens to hold an agency quote.
3. Run Step 1 (Field 2): inventory every active task, meeting, confirmation wait, report prep, ad-hoc request, and 兼務 fixed load; classify each item (protecting `mandatory maintenance`); compute the six-type weekly time split; name the single binding bottleneck with evidence status.
4. Run Step 2 (Fields 3 and 4): sort items into keep, hand off, systematize, or stop using the four criteria and the blank-page question; cap active initiatives at 1-2 with locked continue/stop conditions; write the Stop-Doing / Defer List with concrete restart conditions and decider tags; set the pull-based new-request rule routed to `corporate-managing-up-and-alignment` Field 4; name the freed-time destination before freeing hours; set the confirmation-wait rule if confirmation waits are the bottleneck.
5. Run Step 3 (Fields 5 and 6): separate Core-in-house from Context; choose disposition for each Context item without outsourcing stop/keep judgement; assemble the Field 6 Chain C9 Handoff Packet only when outsourcing is chosen, routing budget approval to `corporate-managing-up-and-alignment` and `one-page-memo`.
6. Run Step 4 (Field 7): audit all recurring reports by decision use; propose the fixed one-page minimum-viable report; separate information-only updates from `one-page-memo` decision asks; flag boss-required reports for decider confirmation.
7. Run Step 5 (Field 8): for each pending solo decision, run the assumption check with explicit basis labels, run `pre-mortem`, identify one missing perspective, route budget/priority/stop decisions to the decider with the three-item packet, and set the review date for `decision-journal-and-kill-criteria`.
8. Complete Field 9 (open decider confirmations, "awaiting vendor quote" when applicable, and wellness boundary check) and Field 10 (upstream/downstream handoff contract and single verdict from the five-value set, using the stated precedence order).
9. Run all F9 quality gates (G1-G10), confirming zero fabrication, zero AI model or tool names, zero em dashes or horizontal bars, and clean F11 no-leakage compliance.
10. Package the final output in the three-part F7 format (①, ②, ③).
