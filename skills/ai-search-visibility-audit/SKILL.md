---
name: ai-search-visibility-audit
version: "1.0.1"
description: "Layer 1 brand-agnostic audit of how AI search engines retrieve and cite a brand's owned and off-site pages. Separates retrieved (found) pages from cited (linked) pages per engine, logs unpersonalized fresh-chat check conditions (date, location, personalization/memory state), and matches audited pages to reader intent (explanation vs. action). Returns HOLD: Research Required when target queries or engine scope are missing."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# AI Search Visibility Audit (Retrieved vs. Cited and Unpersonalized Check)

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

## F1 Header block
Skill slug: ai-search-visibility-audit | Skill: AI Search Visibility Audit | Skill version: v1.0.1 (2026-12-29) | Layer: Layer 1 brand-agnostic domain capability (brand-agnostic, model-agnostic, tool-agnostic) | Scope: auditing how AI search engines retrieve and cite a brand's owned and off-site pages for target buyer queries, and inspecting agency or vendor AI visibility reports before acting on them.

Core objective: a marketing team measures AI search visibility honestly by separating pages an engine merely retrieved from pages it actually cited, running checks under clean unpersonalized conditions so conclusions do not rest on logged-in chat history or inflated agency metrics.

### Boundaries with neighboring skills
| Skill | What it does | Boundary with this skill |
|---|---|---|
| `geo-writing-for-ai-answers` | Shapes an individual page so AI answers can quote it (definition, direct answer, claim ledger, measured moves) | That skill explicitly excludes citation measurement. This skill runs the visibility audit and hands priority rewrite targets to `geo-writing-for-ai-answers`. |
| `content-type-optimizer` | Decides format survival and content architecture across channels | Receives the audit's owned vs. off-site citation gap to decide which answers must live on owned pages. |
| `stac-objective-setting` | Defines and locks the STAC objective record before work begins | Supplies the locked objective record that anchors the audit scope and pass criteria. |
| `dispatch-quality-gate` | Checks the run manifest before dispatch and before showing or releasing deliverables | Verifies this audit's inputs and outputs when run inside a delegated workflow. |

## STAC objective
Before running an audit or interpreting an external AI visibility report, confirm or write a STAC Objective Record using `stac-objective-setting` (Specific, Testable, Achievable, Consistent), naming the target buyer queries, the decision the audit informs (such as which pages to rewrite or whether to renew a visibility retainer), and the pass criteria.

## Required Evidence Inputs
Before producing an AI Search Visibility Audit Record, confirm every required input is supplied and dated:
1. **Target buyer query set (required):** the exact buyer questions to check, grouped by reader intent (explanation/how-to vs. action/application/selection).
2. **Engine scope (required):** the specific AI search engines or answer surfaces being checked.
3. **Brand and competitor entity list (required):** the exact brand name(s), owned domain(s), off-site profile pages, and named comparison competitors, grounded in the Brand Holotype Model sheet (`brand-holotype`) when available.
4. **Check environment log (required for live checks, or requested from the vendor when auditing an external report):** check date, geographic location/region, account/personalization state, memory state, and whether each query ran in a fresh unpersonalized or temporary session.

If input 1, 2, or 3 is missing, stop and return `HOLD: Research Required`, naming each missing input. Do not invent query sets, guess engine counts, or treat a logged-in personalized chat as a clean baseline. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)

## F2 Source pin and evidence discipline
- Basis: practitioner evidence on AI search reporting discrepancies (pages retrieved in answer generation versus pages linked/cited to the user) and platform search documentation on ranking factors (relevance, recency, intent) and query personalization (memory, prior turns, custom instructions, location).
- Evidence labels (working record only): `[MEASURED]` observed in a logged fresh check; `[VENDOR_CLAIM]` reported by a third-party tool or agency without raw check logs; `[NOT_SHOWN]` metric not exposed by the engine.
- Never extrapolate one engine's retrieval-to-citation ratio to another engine, and never claim authority or any unpublished ranking weight as fact.

## F3 MANDATORY OUTPUT RULES

### Rule 1: Separate retrieved pages from cited pages
- **Objective:** Prevent teams from confusing behind-the-scenes retrieval with clickable reader citations.
- **Requirement:** For every engine and query group, report **Retrieved (found)** and **Cited (linked)** in separate columns. Where an engine does not expose retrieval counts, write `not shown` rather than copying the citation count or estimating it.
- Flag any agency or vendor report that merges retrieval and citation into a single "AI visibility" or "mention" score as incomplete until split.

### Rule 2: Standardize and log unpersonalized check conditions
- **Objective:** Prevent chat history, memory, custom instructions, or account context from biasing brand-visibility checks.
- **Requirement:** Run each live query in a fresh, unpersonalized or temporary session with memory disabled where the engine supports it. Log for every check run: date (YYYY-MM-DD), geographic location/region, session mode (fresh/temporary vs. standard), personalization/memory state, and whether connected apps or custom instructions were active.
- Any check run with memory or personalization active must be labelled `PERSONALIZED - NOT BASELINE` and cannot be used to claim trend changes.

### Rule 3: Audit owned vs. off-site citation split and reader intent
Sort every off-site citation by who controls the page: the brand itself, a seller or partner, a customer, an independent publisher, or a competitor. The next step depends on that. Where a query fits neither explanation nor action, or holds both, name the intent in the buyer's own words and judge the page against it.
- **Objective:** Focus rewrites on pages that match what the buyer is trying to do and keep core answers on owned properties.
- **Requirement:**
  1. Separate citations going to **owned website pages** from citations going to **off-site social/profile pages**. When off-site pages are retrieved frequently but rarely cited, recommend publishing the full, structured answer on an owned page too.
  2. Classify each target query's primary **reader intent** (explanation/guide vs. action/tool/form) and record whether the brand's target page matches that intent and is up to date (recency). Hand pages needing structural rewrites to `geo-writing-for-ai-answers`.

### Mandatory Structured Output Contract: AI Search Visibility Audit Record
1. **Audit Scope and STAC Anchor:** target query count, engine scope, brand/owned domains, and locked STAC Objective Record reference.
2. **Check Environment Log:** date, location/region, session mode, memory/personalization state per engine (or `NOT SUPPLIED` if auditing an external report lacking logs).
3. **Engine Visibility Table:** columns = `Query / Intent` | `Engine` | `Retrieved (found)` | `Cited (linked)` | `Owned vs. Off-Site Split` | `Evidence Label`.
4. **Intent and Recency Gap List:** pages whose format mismatches reader intent (explanation vs. action) or whose content is stale, with handoff to `geo-writing-for-ai-answers`.
5. **External Report Verification Verdict (when auditing a vendor/agency report):** `VERIFIED`, `INCOMPLETE (SPLIT OR LOGS MISSING)`, or `HOLD: Research Required`.

## F4 Mandatory self-check
1. Are Retrieved (found) and Cited (linked) reported in separate columns, with `not shown` used whenever an engine hides retrieval counts?
2. Are date, location/region, session mode, and memory/personalization state logged for every check?
3. Is every personalized check labelled `PERSONALIZED - NOT BASELINE`?
4. Are owned pages separated from off-site pages, and is reader intent (explanation vs. action) checked per query?
5. Are zero vendor/creator/agency names, zero em dashes (U+2014) or horizontal bars (U+2015), and full "Brand Holotype Model" spelling enforced?

## F5 Exclusions
- Does not rewrite page copy (hands off to `geo-writing-for-ai-answers`).
- Does not promise or guarantee AI search citations or traffic gains.
- Does not fabricate ranking weights or cite unpublished platform algorithms as fact.

## Procedure
1. Confirm Required Evidence Inputs; return `HOLD: Research Required` if target queries, engine scope, or entity list are missing.
2. Confirm or create the STAC Objective Record (`stac-objective-setting`).
3. Log check conditions (date, location, fresh/unpersonalized session, memory state) before running or evaluating checks.
4. Record Retrieved vs. Cited counts in separate columns per engine, using `not shown` where unavailable.
5. Separate owned vs. off-site citations, check intent match (explanation vs. action) and recency, and emit the AI Search Visibility Audit Record.

## Behaviour evals
See [evals/evals.md](evals/evals.md).

## Changelog
- v1.0.0 (2026-12-29): Initial release of Layer 1 AI Search Visibility Audit separating retrieved vs. cited pages, logging unpersonalized fresh-chat check conditions, and checking owned vs. off-site split and reader intent.
