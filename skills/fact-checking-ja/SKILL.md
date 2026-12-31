---
name: fact-checking-ja
legacy_id: SK-W14-JA
version: "1.0.1"
description: "Fact-check native Japanese articles, social posts, and marketing materials: primary-source verification, numeric denominators and time periods, verbatim Japanese quotes inside 「」 and 『』, Japan statutory/regulatory flags (景品表示法, ステマ規制), and VERIFIED / UNVERIFIED / REMOVED ledger. Distinct from fact-checking-je (English from Japanese) and fact-checking-en (native English). Use before publishing Japanese articles, posts or marketing materials."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# Fact-Checking and Citations (Native Japanese)

For a [preflight rebuild](../../docs/preflight-rebuild.md), keep evidence about comparable work separate from evidence for the offer. Before judgment, check each comparison against the actual piece and its observable response, source, date, intended audience and placement. Record what the signal measures. Do not transfer wording, claims or a presumed cause of success.

Trace each unsupported claim to its intended reader benefit and a specific supported replacement. If none is available, give the drafting assistant the exact gap and another verified angle where possible. Recheck the full text of each alternative, including implications, visuals and any action. Verify current availability and the actual destination separately before including a prompt. Keep citations and audit fields in the working record.

Before returning any option, isolate each title and line. Bind every quantity, unit, scope, format and implied outcome to an earlier observation. Replace any unsupported detail in the text itself, then rescore. A nearby caveat cannot repair a false claim.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## Inputs / Outputs / Failure behaviour

**Inputs**
- The Japanese article, post, or marketing material, and the sources available.

**Outputs**
- A ledger with VERIFIED, UNVERIFIED, or REMOVED for each claim, and regulatory flags where relevant.

**Failure behaviour**
- A claim with no source is not marked verified. English material goes to the matching English fact-checking skill.

## F1 Header block
Skill ID: SK-W14-JA | Skill: Fact-Checking and Citations for Native Japanese Content | Author credit: Library maintainers only, in the exact credit line at F3 | Skill version: v1.0.1 (2026-12-28) | Scope: claim-by-claim factual, numeric, quotation, and Japan regulatory awareness verification for Japanese articles, short-form social posts, and marketing materials.
Scope statement: this skill produces only the six-field Japanese fact-checking output at F3. It verifies Japanese drafts for Japanese readers and is explicitly distinct from fact-checking-je (which checks English text written from Japanese for translation drift) and fact-checking-en (which checks native English drafts). This skill never invents a missing source, never guesses an unheld quotation, and never provides formal legal advice; regulatory flags route to legal or compliance review as explicit holds.

## F2 Source pin and evidence discipline
- Basis: [Local] the library verification standard (2026-12-28), aligned with Japan Consumer Affairs Agency (消費者庁) public guidance categories on 景品表示法 (Act against Unjustifiable Premiums and Misleading Representations) including 優良誤認, 有利誤認, and ステマ規制 (effective October 2023), plus general Japanese quotation doctrine (著作権法第32条, 引用要件).
- Evidence labels: [PRIMARY] verified primary source (official statistic, statutory text, primary research paper, official company announcement, verbatim held record); [SECONDARY] secondary report or summary (never sufficient alone for a high-stakes quantitative or legal claim); [SUPPLIED] verified internal record provided by the writer; [UNHELD] source cited in draft but not supplied or inspected in this check.
- Absent evidence is written "not supplied" (材料なし) and triggers UNVERIFIED, never assumed true.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Field 1. Verification Scope and Source Inventory: the exact Japanese draft under review (surface, title or identifier, character count); every primary source and supplied record held and inspected in this check (listed with title, publisher/author, publication or access date, and URL or locator); and every cited source that was NOT held or could not be accessed (marked [UNHELD]). If no draft is supplied, hold in this field.

Field 2. Claim-by-Claim Verification Table (VERIFIED / UNVERIFIED / REMOVED):
Every factual claim, named entity, date, comparison, and quantitative statement extracted from the draft in order, presented as a structured table with these columns:
- Claim ID and exact Japanese quote from draft
- Claim Type (Fact / Number / Entity-Name / Date / Comparison / Causality)
- Primary Source Checked (exact title, locator, date, or "none held")
- Status: exactly one of VERIFIED, UNVERIFIED, or REMOVED
- Required Action (keep as-is, add inline citation/qualifier, restore exact source wording, mark unverified, or remove before release).
Rule: a secondary summary does not upgrade a numeric or statutory claim to VERIFIED without checking the primary source; any claim stated with higher certainty than its source supports (for example, turning correlation into causation) is flagged UNVERIFIED until narrowed to match the source.

Field 3. Numeric Denominator, Unit, and Time-Period Audit:
For every number, percentage, currency figure, ranking, or before-and-after comparison in the draft:
- Exact number and unit as written vs. as stated in the primary source.
- Denominator, sample size (n=), and exclusions (confirming no bare percentage or cherry-picked baseline appears without its denominator).
- Time period and measurement window (confirming dates and currencies match the source).
- Any fictional or illustrative example number checked to verify it is explicitly labelled as illustrative (架空の例 / 例として) in body text and any figure caption.

Field 4. Japanese Verbatim Quotation Check (「」 and 『』):
- Every direct quotation inside 「」 checked character-for-character against its held primary source, confirming zero silent paraphrase, zero altered punctuation that changes meaning, and exact attribution (speaker or author, work title in 『』 where applicable, date or page/URL locator).
- Every work title inside 『』 checked for exact official title and author spelling.
- Any direct quotation whose primary source is not held is marked UNVERIFIED (never rubber-stamped) and must either be verified against the primary source, converted out of verbatim 「」 quotes if appropriate and sourced, or removed.

Field 5. Japan Statutory and Regulatory Claim Flags (Awareness Hold, Not Legal Advice):
Screen the draft for claims that carry heightened legal or compliance risk in Japan and flag each occurrence with its exact line and required pre-release hold:
- 景品表示法 (優良誤認 / 有利誤認): unsubstantiated superlatives (日本一, No.1, 業界初, 最大, 唯一, 確実, 絶対に) without documented objective survey methodology, scope, and date; misleading price, discount, or "free" claims; exaggerated performance or ROI promises.
- ステマ規制 (Stealth Marketing Rules under 景品表示法): third-party product/service endorsements, affiliate links, sponsored posts, or employee/partner promotions lacking clear, prominent disclosure (PR / 広告 / プロモーション) where required.
- Sector-specific flags where applicable: 薬機法 (health, medical, cosmetic efficacy claims), 著作権・引用要件 (excessive quotation volume or missing primary attribution), and personal/client confidentiality (unauthorized real client names or personal data).
Every triggered flag records: rule category, exact line in draft, why it triggers, and required action (supply objective substantiation, add required disclosure, soften/remove claim, or route to legal review). If none trigger, state "No statutory or regulatory flags triggered in this draft."

Field 6. Final Cuts/Restorations Log and Release Decision:
- Summary counts: total claims checked, VERIFIED count, UNVERIFIED count, REMOVED count, regulatory flags count.
- Exact list of all REMOVED lines (quoting exact wording cut) and all restored numbers/names/quotes.
- One clear decision: RELEASE (zero UNVERIFIED claims and zero unresolved regulatory flags), RELEASE AFTER CORRECTIONS (specific cuts, citations, or restorations listed in Fields 2 to 5 must be applied first), or HOLD (unverified core claims or unresolved regulatory/legal holds block release).
- One explicit sentence stating what this check did NOT verify (for example, unheld paywalled sources or formal legal sign-off).

Credit line, written exactly as the last line of the Field 1 to Field 6 output: 出典：ライブラリ管理者「fact-checking-ja Fact-Checking and Citations (Native Japanese)」v1.0.1、2026-12-28。ライブラリ内製であり、外部の著者の理論ではない。
END OUTPUT SPEC
[Local] Before Field 5 may state that no flag was triggered, identify what is being sold, who may sell it and who it is aimed at, look up on official pages which laws, ministry guidelines and industry codes govern advertising for that offer, and screen the draft against those as well. List the rules checked with the date read. The categories in Field 5 are the common ones, not the full set.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- FC1. Does Field 1 inventory the draft and separate held primary sources from unheld sources?
- FC2. Does Field 2 assign every claim exactly one status from VERIFIED, UNVERIFIED, or REMOVED, with primary-source locators?
- FC3. Does Field 3 audit denominators, units, exclusions, time periods, and illustrative-example labels for every number?
- FC4. Does Field 4 verify every 「」 verbatim quote character-for-character and every 『』 title against held primary sources, marking unheld quotes UNVERIFIED?
- FC5. Does Field 5 screen for Japan 景品表示法 (優良誤認, 有利誤認, No.1/superlatives), ステマ規制 disclosure, and sector/confidentiality flags without claiming to provide legal advice?
- FC6. Does Field 6 report exact counts, exact removed/restored text, one clear release decision, and one sentence on what was not verified, with the credit line exact and last?

## F5 Exclusions
Fact-checking English drafts written from Japanese (use fact-checking-je); fact-checking native English drafts (use fact-checking-en); treating a secondary blog or AI summary as a verified primary source; guessing or fabricating a URL, statistic, denominator, or quotation; leaving an unverified claim silently unmarked in a released draft; issuing formal legal advice or waiving legal review on 景品表示法 or 薬機法 holds; line-editing style or tone (use line-editing-ja); publishing, posting, or scheduling anything.

## F6 No additions rule
Only the F3 output in F8 layers. No extra marketing advice or unsolicited rewrites beyond required factual restorations and cuts.

## F7 Deviation classes
D1 to D21 carried from the prevention pack and checked on every build. Line-specific: D9 binds on F5; D10 and D11 on the six fields; D17 on any release decision issued while UNVERIFIED claims or unresolved regulatory flags remain; D19 on every number, name, date, and 「」 quotation.

## F8 Reader layers
Order: layer 1 (three plain Japanese lines: conclusion, this week's action, today's decision, at most 2 numbers), layer 2 (Fields 1 to 6 in order, credit line exact and last), layer 3 (plain block: 結論 / なぜ / 次にやること up to 3 steps / チームへの伝え方). At most 3 jargon terms in layers 1 and 3, explained at first use.

## F9 Internal self-check gate
Check F3, F4, F5, F6, F8, and the D sweep before delivery; record with build; a failed gate never clears a draft for release.

## F10 Test hooks
Verify against a worked Japanese draft containing a sourced statistic, a bare percentage missing its denominator, an unheld 「」 quotation, and an unsubstantiated 「業界No.1」 claim, confirming exact VERIFIED / UNVERIFIED / REMOVED statuses and a HOLD or RELEASE AFTER CORRECTIONS verdict.

## F11 No leakage
No internal queue IDs, gate chatter, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter.

## Procedure
Inventory the draft and held primary sources (Field 1); extract and verify every claim into the VERIFIED / UNVERIFIED / REMOVED table (Field 2); audit every number's denominator, unit, time period, and illustrative label (Field 3); verify every 「」 verbatim quote and 『』 title (Field 4); run the Japan statutory and regulatory awareness screen (Field 5); log exact cuts/restorations and issue the release decision (Field 6); run the F4 self-check.
