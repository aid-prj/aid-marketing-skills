---
name: b2b-newsletter-deliverability-and-compliance-ja
version: "1.0.1"
description: "Configure and audit domain authentication (SPF, DKIM, DMARC), Japan Specified Electronic Mail Act (特定電子メール法) legal compliance, one-click unsubscribe headers, and a mandatory 3-address Japanese corporate-inbox spam test before publishing any newsletter signup link. Includes a >= 27/30 deliverability and compliance PASS/HOLD gate. Strictly model-agnostic, platform-agnostic, and tool-agnostic."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and pick them yourself unless the person asks to. Trace every option.
**Agency override.** We choose sources and tactics. Clients choose finished options. Apply the linked policy first.

# B2B Newsletter Deliverability and Legal Compliance (Japanese Corporate Inbox)

Before a live placement test, check explicit permission for that send and its recipients. Without it prepare the test and record placement as unverified. Launch authorization is a separate decision. See [run evidence](../../docs/run-evidence.md).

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
Skill: B2B Newsletter Deliverability and Legal Compliance (Japanese Corporate Inbox) | Canonical slug: b2b-newsletter-deliverability-and-compliance-ja | Author credit: Library maintainers | Skill version: v1.0.1 (2026-12-28) | Scope: pre-launch and periodic technical deliverability, DNS authentication, Japanese legal compliance, and corporate-inbox placement verification for B2B newsletters.
Scope statement: this skill produces only the seven-field Deliverability and Compliance Verification Record defined at F3. It verifies SPF, DKIM, DMARC alignment, Japan's Act on Regulation of Transmission of Specified Electronic Mail (`特定電子メール法`) and APPI (`個人情報保護法`) disclosures, one-click unsubscribe mechanics, and a mandatory 3-address Japanese corporate-inbox placement test before any public signup link is exposed. It is strictly model-agnostic, platform-agnostic, and tool-agnostic: it never locks to a single email service provider or AI vendor, and never claims a DNS record or inbox test passed without observed evidence.

## F2 Source pin and evidence discipline
- Basis: [Local] the library Japanese B2B corporate-inbox deliverability and compliance standard (2026-12-28); Japan Specified Electronic Mail Act (`特定電子メール法`); bulk-sender authentication requirements (SPF/DKIM/DMARC, RFC 8058 one-click unsubscribe).
- Evidence labels: [DNS] observed TXT/CNAME/MX lookup output with date; [HEADER] observed raw email authentication headers (`Authentication-Results`, `List-Unsubscribe`); [INBOX] observed placement screenshot or log from a real test inbox; [LEGAL] observed footer/form compliance text; [MISSING] unverified item (triggers automatic HOLD).
- Absent evidence is written "not supplied" (材料なし). Never mark a DNS record or inbox test PASS on assumption.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Every execution of this skill MUST output exactly these seven fields in order, with zero extra sections and zero omitted fields.

### Field 1. Sending Domain and Identity Architecture
Specify:
- Sending domain and dedicated subdomain policy (e.g., `news.example.jp` or root domain with isolated reputation).
- Visible `From:` display name (plain Japanese/brand name, zero promotional slogans), `From:` address (never a free webmail address), and monitored `Reply-To:` address.
- Envelope-from / Return-Path alignment target.

### Field 2. DNS Authentication Matrix (SPF, DKIM, DMARC)
Produce an exact verification table:
| Record | Host / Selector | Required Policy / Value Pattern | Alignment Rule | Observed Status & Evidence |
|---|---|---|---|---|
Must cover:
1. **SPF (`TXT`)**: Single SPF record only (never two `v=spf1` records), `<= 10` DNS lookups, ends with `~all` (during warm-up) or `-all` (locked).
2. **DKIM (`TXT` or `CNAME`)**: Active 2048-bit key (minimum 1024-bit if legacy constraint documented), exact selector verified, `dkim=pass` aligned with visible `From:` domain.
3. **DMARC (`_dmarc.<domain> TXT`)**: Minimum `v=DMARC1; p=none; rua=mailto:...` at Day 1 with documented 30-day progression plan to `p=quarantine` and `p=reject`, `adkim=r` / `aspf=r` (or `s` once verified).
4. **Custom Return-Path / Tracking Domain**: Branded tracking subdomain (or click-tracking disabled for maximum corporate-inbox trust).
Rule: Missing SPF, missing DKIM, or missing DMARC record is an automatic HOLD blocker.

### Field 3. Japan Legal Compliance Checklist (`特定電子メール法` and APPI)
Audit every mandatory legal item required for Japanese B2B email:
| Requirement | Legal Basis | Required Implementation | Observed Status |
|---|---|---|---|
Must cover all 7 mandatory items:
1. **Explicit Opt-In Consent (`オプトイン規制`)**: Unchecked or explicit single-action signup with timestamp and consent source logged.
2. **Consent Record Retention (`同意記録の保存`)**: Stored proof of when and where the subscriber opted in, retained for the required period after last send.
3. **Sender Name Display (`送信者氏名・名称`)**: Full legal organization or operator name in every email footer.
4. **Physical Address and Contact (`住所・問い合わせ先`)**: Valid Japanese mailing address (or legally compliant disclosed contact path) and working inquiry email/URL in every email footer.
5. **Opt-Out Notice and Working Link (`受信拒否通知・オプトアウト`)**: Clear Japanese unsubscribe link in the footer (`配信停止はこちら`) that works in 1 click without requiring login.
6. **RFC 8058 One-Click Unsubscribe Headers**: Both `List-Unsubscribe` (HTTPS + mailto) and `List-Unsubscribe-Post: List-Unsubscribe=One-Click` verified in raw headers.
7. **APPI Purpose-of-Use Notice (`個人情報保護法 利用目的`)**: Link to privacy policy stating email use, storage, third-party processor handling, and deletion request process.

### Field 4. Mandatory 3-Address Japanese Corporate-Inbox Spam and Rendering Test
Before ANY public signup link is published, execute and log a live test send across at least 3 distinct Japanese corporate-relevant inbox environments:
| Test Slot | Inbox Type | Auth Headers (`SPF/DKIM/DMARC`) | Folder Placement (Primary / Promo / Spam / Quarantined) | Link / Image / Plain-Text Check | Verdict |
|---|---|---|---|---|---|
Mandatory 3 test environments:
1. **Corporate Microsoft 365 / Exchange Online inbox** (strict enterprise gateway / Safe Links check).
2. **Corporate Google Workspace inbox** (Gmail spam/Promotions tab and header alignment check).
3. **Independent Japanese corporate or ISP/mobile mail inbox** (e.g., own-domain Japanese server or mobile mail client to catch CJK encoding, mojibake, and dark-mode contrast issues).
Rules:
- Spam or Quarantine placement in ANY of the 3 slots = automatic HOLD.
- Mojibake (garbled Japanese characters), broken unsubscribe link, or missing plain-text MIME part = automatic HOLD.
- Zero external shortened URLs (no generic URL shorteners that trip corporate filters).

### Field 5. Corporate Firewall and Warm-Up Guardrails
Define operational guardrails:
- Warm-up cadence for a new domain (small verified cohort first, gradual volume ramp).
- Bounce and complaint thresholds: hard bounce rate `< 2%` (auto-suppress immediately), spam complaint rate `< 0.1%` (strict ceiling `< 0.3%`).
- Content hygiene for Japanese corporate filters: balanced text-to-image ratio (text-first), zero attachments on bulk sends (link to hosted hub page instead), zero spammy punctuation (`！！！`, `【完全無料】`, `今すぐ稼げる`).

### Field 6. Quality Rubric Score and Gate Verdict (>= 27/30 Bar)
Score on 6 dimensions (1 to 5 each, total out of 30):
1. DNS Authentication Completeness (SPF/DKIM/DMARC) (1-5)
2. Specified Electronic Mail Act & APPI Legal Compliance (1-5)
3. One-Click Unsubscribe & Consent-Log Hygiene (1-5)
4. 3-Address Corporate-Inbox Placement Evidence (1-5)
5. Corporate Filter Safety & Plain-Text Parity (1-5)
6. Warm-Up & Bounce/Complaint Monitoring Plan (1-5)

Gate rule:
- **PASS** requires total >= 27/30, zero dimension below 4/5, at least three dimensions at 5/5, AND zero missing DNS/legal/3-inbox test blockers.
- **HOLD** if any DNS record is unverified, any legal item is missing, or any of the 3 corporate test inboxes landed in spam/quarantine or was not tested.

### Field 7. Handoff and Skills Executed
- Author credit: Library maintainers
- Handoff targets: `consent-first-lead-capture-and-onboarding-ja` (opt-in form and welcome flow), `b2b-newsletter-writing-and-subject-line-ja` (issue copy), `owned-media-list-hygiene-and-kill-audit-ja` (ongoing list health).
- Exact skills executed in this run.
END OUTPUT SPEC

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Verify all 7 fields exist in order.
- Verify SPF, DKIM, and DMARC are all explicitly checked with evidence labels (or marked `[MISSING]` -> HOLD).
- Verify all 7 Japanese legal items (`特定電子メール法` + APPI + RFC 8058) are present.
- Verify all 3 corporate-inbox test slots are logged (never waived).
- Verify rubric math and PASS/HOLD enforcement.
- Verify zero vendor/model/personal names and zero em dashes or horizontal bars.

## F5 Exclusions
- Does not write newsletter issue body copy or subject lines (covered by `b2b-newsletter-writing-and-subject-line-ja`).
- Does not design multi-step nurture sequences (covered by `b2b-newsletter-sequence-ja`).
- Does not provide formal legal representation; flags legal requirements for operator review.

## F6 No additions rule
Output only the 7 fields in F3.

## F7 Deviation classes
- Class A (Hard HOLD): Missing/failing SPF, DKIM, or DMARC; missing sender identity/address/unsubscribe footer; missing RFC 8058 header; or untested/spam-folder result in the 3-address corporate test.
- Class B (Fix before ramp): DMARC stuck at `p=none` without a scheduled tightening date, or tracking-domain misalignment.
- Class C (Polish): Minor footer typography improvements.

## F8 Reader layers
- Primary: Hub operator and technical owner preparing to open public newsletter signups.
- Secondary: Corporate IT/security gateway evaluating incoming domain trust.
- Tertiary: Japanese corporate marketer verifying the sender is legitimate and easy to unsubscribe from.

## F9 Internal self-check gate
Never issue PASS when any `[DNS]`, `[HEADER]`, or `[INBOX]` item is `[MISSING]`.

## F10 Test hooks
1. Unverified DNS test: If the brief says "SPF/DKIM should be fine by default" with no lookup output, the skill must mark `[MISSING]` and issue HOLD.
2. Spam-placement test: If Microsoft 365 quarantines the test email while Gmail delivers to Primary, the skill must issue HOLD and diagnose root cause before public launch.

## F11 No leakage
Never print internal build notes, personal names, vendor/model names, or unverified pass claims.

## F12 Custody
Owned by the library in `aid-prj/aid-marketing-skills/skills/b2b-newsletter-deliverability-and-compliance-ja/SKILL.md`. Maintained as a platform-agnostic, model-agnostic v1.0.0 standard.

## Procedure
1. Collect `[DNS]`, `[HEADER]`, `[INBOX]`, and `[LEGAL]` inputs; tag every unverified item `[MISSING]`.
2. Lock Field 1 sending domain and identity rules.
3. Complete Field 2 DNS matrix (SPF, DKIM, DMARC, Return-Path).
4. Audit all 7 legal items in Field 3.
5. Record the mandatory 3-address Japanese corporate-inbox test in Field 4.
6. Set Field 5 warm-up, bounce, and complaint guardrails.
7. Score Field 6, enforce >= 27/30 and zero-blocker PASS/HOLD gate, output Field 7, and run F4 self-check.

## Skills Executed
- `platform-disclosure-rules` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS
