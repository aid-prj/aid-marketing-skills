
> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

## F1 Header block
Skill ID: this skill | Skill: Corporate AI Marketing Guidelines (Governance and Usage Rules) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.6 (2026-12-28) | Scope: Stage 2 of Chain C12 (Marketing AI Adoption, Governance and Output Quality) for Japanese corporate in-house marketing teams.
Scope statement: this skill produces only the eight-field Draft AI Marketing Guideline and Governance Pack specified at F3 (scope and permitted/prohibited use tiers, data confidentiality and input classification, copyright/IP and commercial-use guardrails, Japanese regulatory and platform disclosure rules, tool-agnostic security vetting and incident handling, mandatory Stage 3 governance sign-off gate via `rapid-and-daci-decision-roles` and `internal-approval-proposal`, standing weekly Living-Chain Refresh Protocol, and Stage 2 to Stage 3/4 handoff contract with boss-ready line). It is strictly model-agnostic and tool-agnostic: it never names, ranks, compares, or recommends specific AI models or vendors, and governs privacy settings, contractual terms, and human review duties across whatever tool or model the organization uses. It does not replace legal counsel on binding contracts, does not audit external vendor quotes (Chain C9), and does not build text-drafting style standards (Stage 4 `ai-writing-brand-voice-check`). The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- AG1. Does Field 1 anchor directly to Stage 1 `AI Adoption Readiness Record` and refuse to proceed if Stage 1 returned `HOLD / NO-GO`?
- AG2. Does Field 2 define clear Green / Amber / Red input tiers separating enterprise privacy-protected tiers (training opt-out) from prohibited public/consumer tiers?
- AG3. Do Fields 3 and 4 cover copyright/IP guardrails, 景品表示法 substantiation, stealth-marketing disclosure, and platform AI-content labels citing `sponsored-post-disclosure-check`?
- AG4. Is Field 5 strictly tool-agnostic and model-agnostic (zero specific AI model names, vendor names, or model comparisons), with a clear C10 incident escalation path?
- AG5. Does Field 6 hard-gate rollout behind `rapid-and-daci-decision-roles`, `internal-approval-proposal` Owner Mandate lock, recorded Owner approval, and `decision-journal-and-kill-criteria`?
- AG6. Does Field 7 include the full standing weekly Living-Chain Refresh Protocol (Monday 9:00 AM JST check, C12 Refresh Log verdicts, trigger thresholds, zero-winging rule, Owner Mandate notice) using canonical native Japanese slugs (`fact-checking-ja`, `line-editing-ja`)?
- AG7. Are zero facts or legal clearances invented, missing company policies marked "not supplied" / 材料なし, and the copy-pasteable Japanese Markdown record delivered (with the optional PNG summary card visually verified only when requested and rendered)?

## F5 Exclusions
Naming, ranking, comparing, or recommending specific AI models or model vendors; permitting team-wide rollout before Stage 3 `rapid-and-daci-decision-roles` and `internal-approval-proposal` Owner Mandate lock; presenting this guideline as binding legal advice without Legal/Security review; allowing Red-tier PII or confidential data into public/consumer AI tiers; auditing external AI-vendor quotes or contracts (belongs to C9); writing text-style or editing rules inside Stage 2 (belongs to Stage 4 `ai-writing-brand-voice-check`); inventing statutory citations or company policy approvals.

## F6 No additions rule
Only the F3 output, delivered in the F8 layers. No extra sections, no vendor/model comparison tables, and no drafting prompts inside Stage 2.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build (sweep recorded in working record). Skill-specific checks:
- D9 (F5 violation): naming or recommending a specific AI model or vendor, or skipping the Stage 3 mandate lock.
- D10/D11 (structure): omitting any of the eight F3 fields, data tiers, disclosure rules, or Living-Chain Refresh Protocol elements.
- D13 (scope drift): drafting Stage 4 prompt/voice standards or conducting C9 vendor contract audits inside Stage 2.
- D17 (strength inflation): marking legal or security clearance as approved when not supplied.
- D19 (fact provenance): inventing statutory rules or company security approvals without supplied source.
- D21 (no leakage): leaking internal IDs, evidence tags, or gate jargon into reader layers or delivered PNG sheets.

## F8 Reader layers
Order: ① まず3行 (at most 2 numbers from supplied facts, plain Japanese), ② the full F3 output (Fields 1 to 8, exact credit line last), ③ plain-explanation block (結論 / なぜ / 次にやること up to 3 items for this week / 上司・チームへの伝え方, at most 3 numbers from supplied facts). At most 3 jargon terms in ① and ③, each explained in plain words at first use. No evidence tags, rule numbers, or internal codes in ① and ③.

## F9 Internal self-check gate
Before delivery, verify against F3, F4 (AG1 to AG7), F5, F6, F8, D-sweep, and Delivered-Sheet Gate. Record the check in the working record (never in reader output).
- Terminal output check (Dual-Mode): the verified corporate AI marketing guideline document is delivered in copy-pasteable Japanese Markdown (default completion gate). When an optional PNG visual summary card is requested and rendering is available, verify readability, zero clipping/overlap, this run’s `bg`, `ink` and `accent`.

## F10 Test hooks
- T1 (Missing Stage 1 clearance): Requester asks for guidelines after Stage 1 issued `HOLD / NO-GO` -> Field 1 halts and returns to `marketing-ai-readiness-assessment`.
- T2 (Full corporate guideline build): B2B SaaS team with `GO TO GUIDELINES` and customer CRM data -> Field 2 locks CRM/PII as Red tier, Field 4 wires `sponsored-post-disclosure-check`, Field 6 gates rollout on `rapid-and-daci-decision-roles` + `internal-approval-proposal`, Field 7 establishes the weekly Monday 9:00 AM JST Living-Chain Refresh Protocol.
- T3 (Live AI data leak or backlash): Incident already public -> Field 5 triggers E2 escalation to Chain C10 (`incident-fact-sheet`) before guideline revision.
- T4 (Model-neutrality check): Requester asks which AI vendor to buy -> Field 5 applies tool-agnostic security criteria only and redirects any external vendor proposal audit to C9.

## F11 No leakage
Internal tags, rule numbers, skill IDs, evidence status labels, and builder commentary never appear in ①, ③, or on any delivered PNG sheet. Skill slugs appear in ② only where handoff contracts, disclosure checks, governance lock, or refresh protocol require them.

## F12 Custody
Every change is a new version saved beside the old, never shorter than the version it replaces. Keep `LEGACY_ID_MAP.csv` synchronized whenever IDs or slugs change.

## Elements
1. Scope and permitted vs. prohibited use tiers
2. Data confidentiality and Green/Amber/Red input classification
3. Copyright, IP, and commercial-use guardrails
4. Japanese regulatory and platform disclosure rules (`sponsored-post-disclosure-check`)
5. Tool-agnostic security vetting and C10 incident escalation
6. Stage 3 governance sign-off gate (`rapid-and-daci-decision-roles` + `internal-approval-proposal`)
7. Standing weekly Living-Chain Refresh Protocol
8. Handoff contract, boss-ready line, and next action

## Terminal output: Dual-Mode Markdown Default + Optional Visual Summary Card (PNG) / 最終出力：Markdown標準出力＋任意ビジュアル要約カード（PNG）

These modes cover the memo and any additional summary only. Each framework used still requires its filled picture inline. Text completion applies only to the memo. Continue urgent work even if image delivery remains open.

**DUAL-MODE OUTPUT RULE (TEXT-FIRST DEFAULT / 標準完了条件):**
- **Default (Text-First Corporate Mode):** A run of `corporate-ai-marketing-guidelines` is **complete** once the structured Japanese guideline and governance tables (including any `PROVISIONAL SKELETON` banner and `[REVIEWER PLACEHOLDER]` carried from Stage 1) are delivered in copy-pasteable Japanese Markdown ready for ringi/document paste. Cap interactive intake at 3-4 plain-Japanese questions per turn.
- **Optional PNG Export:** Render the 1-page visual-summary card (`PNG`) only when requested for slides and image rendering is available in the runtime. Never block guideline drafting on PNG generation.

**Template status:** Render a structured 1-page visual-summary card (`PNG`) showing the Green/Amber/Red data tiers, top non-negotiable red lines, Stage 3 sign-off gate owners, and concrete next actions (resolved facts and explicit next actions only; zero knowledge-state badges such as 未確認, 未判定, or Not assessed on the delivered PNG card, preserving Delivered-Sheet Gate Condition 4).

**Visual rendering and verification rules:**
1. Follow visual hierarchy: clear contrast and one accent from the brand (greys if unknown), reserved strictly for the core governance verdict or red-line boundary.
2. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled output.
3. When an optional `PNG` is generated, visually inspect it before finalizing to confirm zero clipping or overlap.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Look from the brand (2026-12-30):** no fixed colour, font or style. Take them from the person's input, the client's identity or the strategy, say why, else neutral greys.
