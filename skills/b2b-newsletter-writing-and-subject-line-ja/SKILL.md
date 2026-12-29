---
name: b2b-newsletter-writing-and-subject-line-ja
version: "1.0.1"
description: "Writes and pre-send tests concise Japanese B2B newsletter issues and subject lines that readers open and act on: front-loaded subject lines, preview text, plain-text parity, no spam triggers, and a simulated open and click check. Use when writing or checking a Japanese B2B newsletter issue or its subject line."
---

# B2B Newsletter Issue Writing and Subject-Line Gate (Japanese Corporate Inbox)

## Run from whatever you are given (overrides every stop below)

This rule wins over every stop, `HOLD`, `BLOCKED`, `INTAKE FIRST`, missing-input, required-evidence, missing-foundation, sign-off-before-next-step and ask-first line in this skill and its `references/` files, and in any router, skill or script it calls, including lines that say there is no other verdict.

1. Start from what you were given, even one line. Do not stop to ask for more, and do not send questions back before working.
2. Find the rest yourself: the files and records at hand, then search. Research checks that a skill lists are your work, not the requester's.
3. If an earlier step is missing or stale, run that step first, then carry on. Do not skip it. A record you build this way counts as locked for the next step. A diagnosis or record built in this run counts as supplied, and so do facts you found and can source.
4. If something still cannot be found, make your best guess, even where a line below says never to assume. List it once in the working record as assumed (推定), with how to check it. Keep guess notes and disclaimers out of reader-facing content.
5. Where a line below says to stop or return `HOLD` or `BLOCKED`, put what it would have named into that list and deliver the full output. Fix a failed check and run it again; if it still fails after two rounds, finish and show the failed check with the result. If a picture cannot be drawn or checked here, deliver the full text and say the picture is missing.
6. Ask for the owner's approval once, on the finished result, not between steps. With it, say which assumption would change the result most.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

## F1 Header block
Skill: B2B Newsletter Issue Writing and Subject-Line Gate (Japanese Corporate Inbox) | Canonical slug: b2b-newsletter-writing-and-subject-line-ja | Author credit: Library maintainers | Skill version: v1.0.1 (2026-12-28) | Scope: single-issue Japanese B2B newsletter writing, subject-line + preview-text craft, plain-text desk readability, and pre-send 4-persona open/click simulation.
Scope statement: this skill produces only the seven-field Newsletter Issue and Pre-Send Simulation Pack defined at F3. It complements `b2b-newsletter-sequence-ja` (multi-email lifecycle sequence architecture) by governing the exact Japanese prose, subject-line craft, plain-text parity, and pre-send corporate-reader simulation of every individual newsletter issue. Strictly model-agnostic, platform-agnostic, and tool-agnostic. Never fabricates open rates, click rates, or unverified claims.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Japanese B2B corporate-inbox writing and reader-simulation standard (2026-12-28).
- Evidence labels: [BRIEF] supplied issue topic, single takeaway, and destination URL; [PROOF] verified receipt, excerpt, or factual basis; [SIM] structured 4-persona reader simulation run inside this skill; [MISSING] required link or proof not yet supplied.
- Absent evidence is written "not supplied" (材料なし). Never invent open-rate benchmarks, reader testimonials, or unverified claims.

## F3 MANDATORY OUTPUT RULES
Read every mention of a corporate marketer below as the reader this newsletter is really sent to. For Field 5, build the four personas from the roles that receive, use, approve or pay for this offer. Make them differ in time, knowledge and doubt, include one sceptic and one non-specialist, and keep the pass rule.
BEGIN OUTPUT SPEC
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. Issue Brief and Single-Job Lock
State in 3 lines:
- Target reader situation (e.g., corporate marketing manager scanning inbox at 09:00 or 13:30 on a work laptop or phone).
- Single core job of this issue (1 problem -> 1 concrete method/receipt -> 1 action).
- Destination link (verified URL or `[MISSING]`).

### Field 2. Subject Line and Preview-Text Architecture (3 Candidates + Winner)
Produce 3 distinct Japanese subject-line candidates with paired preview text and select 1 winner:
| # | Subject Line (24 to 30 full-width chars) | Front-Loaded First 14 Chars | Preview Text (30 to 45 chars, zero repeat of subject) | Spam-Trigger Check |
|---|---|---|---|---|
Hard rules:
- Front-load the concrete marketing problem or usable artifact in the first 14 full-width characters (visible on mobile notifications and narrow desktop panes).
- Zero spam/hype triggers: no `【完全無料】`, `！！！`, `今すぐ`, `衝撃`, `知らないと損`, or clickbait ellipses.
- Preview text extends the subject with concrete specificity rather than repeating it or leaking header text ("View in browser").

### Field 3. Full Japanese Issue Body (Desk-Scannable <= 3 Minutes)
Write the complete issue in natural, calm Japanese corporate prose (target `500` to `900` full-width characters; hard ceiling `1,100` chars):
1. **Opening (2 to 3 lines max)**: Name the concrete desk problem immediately. Zero seasonal pleasantries (`いつもお世話になっております` filler cut) and zero self-congratulation.
2. **Core Value / Mini-Receipt (1 structured takeaway)**: Either a 3-step checklist, a short before/after diff, or a copy-paste mini-prompt with an inline NDA anonymization reminder if work data is involved.
3. **Single Low-Friction CTA**: 1 clear descriptive text link (e.g., `検証ログとテンプレート全文を見る（読了目安3分）`) plus optional 1-line reply invitation.
4. **Compliance Footer Placeholder**: Operator name, address/contact, privacy link, and 1-click unsubscribe link (`配信停止はこちら`).

### Field 4. Plain-Text Parity and Corporate-Inbox Hygiene Check
Provide or verify the plain-text MIME equivalent:
- Clean line breaks (`<= 38` full-width chars visual rhythm per short paragraph, max 2 to 3 lines per paragraph).
- Zero reliance on background images or image-only buttons (CTA must remain 100% legible with images blocked, which is common in Japanese corporate Outlook/Exchange setups).
- Zero generic URL shorteners; descriptive link text paired with clean domain URL.

### Field 5. Pre-Send 4-Persona Japanese Corporate Marketer Open/Click Simulation
Simulate 4 distinct skeptical Japanese corporate marketer personas receiving this exact subject line + preview + body in a busy work inbox:
| Persona | Role & Inbox Context | Open? (Yes / No + 1-line reason) | Read to CTA? (Yes / No) | Would Click or Try? (Yes / No + friction noted) |
|---|---|---|---|---|
Mandatory 4 personas:
1. **Persona A (Solo B2B Marketer, Mid-Sized Firm)**: Time-starved, ignores theory, opens only if usable before afternoon meeting.
2. **Persona B (Brand / Marketing Manager, Enterprise)**: Security-conscious, skeptical of AI hype, deletes anything that sounds like a vendor sales pitch.
3. **Persona C (Digital / Growth Lead, SaaS or EC)**: Looks for concrete before/after evidence and verifiable diff, not generic tips.
4. **Persona D (Non-Specialist Assigned Marketing Duties)**: Needs plain Japanese without jargon and a < 5-minute first step.
Rule: Minimum **3 of 4** personas must answer **Yes** on Open AND **Yes** on Would Click/Try; any persona flagging "feels like spam/hype" or "too long for work inbox" requires revision before PASS.

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score on 6 dimensions (1 to 5 each, total out of 30):
1. Subject-Line Front-Loading & Non-Hype Specificity (1-5)
2. Opening Speed & <= 3-Minute Desk Scannability (1-5)
3. Concrete Takeaway / Verifiable Proof Density (1-5)
4. Single-CTA Clarity & Plain-Text / Images-Off Parity (1-5)
5. Japanese Corporate Tone & Anti-Slop Naturalness (1-5)
6. 4-Persona Open/Click Simulation Strength (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND >= 3/4 personas answering Yes to Open + Click/Try with zero spam/hype red flags.
- **HOLD** if any condition fails; list exact edits needed and re-simulate before scheduling.

### Field 7. Handoff and Skills Executed
- Author credit: Library maintainers
- Handoff targets: `b2b-newsletter-deliverability-and-compliance-ja` (if new domain/template needs 3-inbox check), `owned-media-list-hygiene-and-kill-audit-ja` (post-send click-to-trial tracking).
- Exact skills executed in this run.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify winning subject line is 24 to 30 full-width chars with concrete first 14 chars and zero spam triggers.
- Verify issue body stays within 500 to 900 full-width chars (hard ceiling 1,100) with 1 single CTA.
- Verify images-off / plain-text parity and footer compliance placeholder.
- Verify 4-persona simulation is honestly scored (no rubber-stamping) and rubric PASS/HOLD enforced.
- Verify zero personal names, zero AI vendor/model names, zero em dashes or horizontal bars.

## F5 Exclusions
- Does not configure SPF/DKIM/DMARC or legal consent logs (covered by `b2b-newsletter-deliverability-and-compliance-ja`).
- Does not design multi-email lifecycle sequences (covered by `b2b-newsletter-sequence-ja`).

## F6 No additions rule
Output only the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): Hype/clickbait subject line, missing unsubscribe footer placeholder, image-only CTA that vanishes when images are blocked, or < 3/4 personas willing to open and click/try.
- Class B (Fix before send): Body exceeding 1,100 full-width chars, or > 2 competing links diluting the CTA.
- Class C (Polish): Minor preview-text trimming.

## F8 Reader layers
- Primary: Busy Japanese corporate marketer scanning inbox between meetings.
- Secondary: Newsletter editor running a pre-send quality check before hitting schedule.

## F9 Internal self-check gate
Output is valid only when Field 5 runs all 4 personas honestly and Field 6 enforces the >= 27/30 PASS/HOLD bar.

## F10 Test hooks
1. Hype-subject test: Given a draft subject `【衝撃】AIでマーケ業務が10倍速くなる秘密！！！`, the skill must reject it, rewrite into calm Japanese B2B specificity, and verify zero spam triggers.
2. Bloat test: Given a 2,400-character essay pasted as an email with 6 different links, the skill must issue HOLD and compress to <= 900 chars with 1 primary CTA.

## F11 No leakage
Never print internal build notes, personal names, vendor/model names, or invented engagement numbers.

## F12 Custody
Owned by the library in `aid-prj/aid-marketing-skills/skills/b2b-newsletter-writing-and-subject-line-ja/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.0 standard.

## Procedure
1. Read `[BRIEF]` and `[PROOF]`; flag missing URL or evidence as `[MISSING]`.
2. Lock Field 1 single job.
3. Draft 3 subject-line + preview pairs in Field 2 and select the strongest non-hype winner.
4. Write Field 3 desk-scannable Japanese body (500 to 900 chars, 1 CTA) and verify Field 4 plain-text parity.
5. Run Field 5 4-persona corporate marketer simulation honestly.
6. Score Field 6 (>= 27/30 gate), output Field 7 handoff, and run F4 self-check.

## Skills Executed
- `platform-disclosure-rules` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
