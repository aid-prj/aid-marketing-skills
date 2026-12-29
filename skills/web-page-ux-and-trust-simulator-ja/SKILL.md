---
name: web-page-ux-and-trust-simulator-ja
version: "1.1.1"
description: "Pre-launch 4-persona Japanese corporate marketer web-page UX, trust, and trial-intent simulator. Stress-tests any B2B owned hub, landing page, or resource library on desktop and mobile against a 6-dimension 30-point rubric (>= 27/30 passing bar, zero dimension below 4/5, at least three 5/5). Primary pass/fail bar: would a skeptical Japanese corporate marketer trust this hub and actually try a skill? Use before launching a Japanese owned hub, landing page or resource library."
---

# Web Page UX and Trust Simulator (Japanese Corporate Marketer 4-Persona Gate)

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

## Objective and Test (STAC)

- **Specific:** Stress-test any Japanese B2B owned hub, landing page, or public resource library on desktop and mobile through 4 skeptical Japanese corporate marketer personas and a 6-dimension 30-point rubric (>= 27/30 passing bar, zero dimension below 4/5, at least three 5/5) under the seven-field F3 report.
- **Testable:** Output passes when (1) all seven F3 fields are present with desktop/mobile evidence cited for every score, (2) the hard bar (>= 27/30, min 4/5, >= three 5/5) and primary trial-intent question ("would a skeptical Japanese corporate marketer trust this hub and try a skill?") govern the verdict, (3) zero fabricated telemetry is claimed, and (4) missing page artifacts (no screenshots, live HTML/copy, or wireframe) trigger `HOLD`.
- **Achievable:** Model-agnostic, tool-agnostic pre-launch UX and editorial trust gate.
- **Consistent:** Preserves every existing F1-F12 rule, 4-persona walkthrough, and 30-point rubric verbatim.

## Primary Frameworks

1. **Don't Make Me Think (Self-Evident Navigation & Trunk Test)** - Steve Krug, *Don't Make Me Think, Revisited: A Common Sense Approach to Web Usability* (3rd ed.), New Riders, 2014. *Governs:* the 5-second first-impression trust check and friction/navigation walkthrough.
2. **10 Usability Heuristics for User Interface Design** - Jakob Nielsen, "10 Usability Heuristics for User Interface Design", *Nielsen Norman Group*, 1994 (updated 2020). *Governs:* diagnosing clarity, consistency, error prevention, and recognition-over-recall across desktop and mobile.
3. **Persuasion Knowledge Model** - Marian Friestad and Peter Wright, "The Persuasion Knowledge Model: How People Cope with Persuasion Attempts", *Journal of Consumer Research*, Vol. 21, No. 1, pp. 1-31, 1994. *Governs:* modeling how skeptical Japanese corporate marketers detect salesy manipulation versus genuine utility.
4. **When Not to Use:** Do not use as a substitute for post-launch live analytics, and never score a page without inspectable screenshots, HTML/copy, or wireframes (issue `HOLD`).

## Framework Operational Gates (Mandatory Before Release)

1. **Krug 5-Second Trunk Test Gate**: Test the above-the-fold desktop and mobile views in 5 seconds for site identity, page purpose, and primary action. PASS: all 3 Trunk Test questions answered above the fold without scrolling; FAIL: vague hype headline or hidden purpose/operator identity -> deduct to <= 3/5 on First-Impression Trust. Library operating threshold (not from Krug): the 5-second timer and <= 3/5 deduction are library test settings, not figures stated by Krug.
2. **Nielsen 10 Usability Heuristics Gate**: Check visibility of system status, match to real-world Japanese corporate language, consistency, and error prevention across desktop and mobile. PASS: 0 heuristic severity-3+ blockers (no premature email gates before showing value, no broken mobile legibility < 14px); FAIL: >= 1 severity-3+ heuristic blocker -> page CANNOT pass >= 27/30. Library operating threshold (not from Nielsen): the < 14px legibility floor and 27/30 pass floor are library limits, not figures stated by Nielsen.
3. **Friestad & Wright Persuasion Knowledge Model (PKM) Trust Gate**: Test all 4 skeptical personas for perceived manipulation cues (fake urgency, unbacked superlatives, hidden operator). PASS: 0 high-skepticism PKM manipulation triggers across all 4 personas; FAIL: >= 1 manipulation trigger -> flag in Friction Ledger and fail trust dimension. Library operating threshold (not from Friestad & Wright): the >= 1 manipulation-trigger rule is a library rule, not a count stated by Friestad & Wright.

## F1 Header block
Skill slug: web-page-ux-and-trust-simulator-ja | Skill: Web Page UX and Trust Simulator (Japanese Corporate Marketer 4-Persona Gate) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.1.1 (2026-12-28) | Scope: pre-launch adversarial UX, Japanese editorial trust, reading ergonomics, and trial-intent simulation for B2B owned hubs, landing pages, and public skill/receipt libraries targeting Japanese corporate marketers.
Scope statement: this skill produces only the seven-field Japanese Web Page UX and Trust Simulation Report at F3 (page intake and desktop/mobile evidence lock, 5-second first-impression trust check, 4-persona skeptical Japanese corporate marketer walkthrough, 6-dimension 30-point rubric score, friction and red-flag ledger, prioritized root-cause fixes, and pass/fail disposition). It is strictly model-agnostic and tool-agnostic: it evaluates rendered screenshots, live HTML/copy, or wireframes from any web platform or CMS without naming or requiring any vendor tool or AI model. It does not replace real user analytics after launch and does not fabricate test telemetry. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `six-reader-decisions-check` (live the library skill): structured reader decision-point verification (attention, comprehension, trust, relevance, friction, action).
  2. `landing-page-conversion-diagnosis` and `landing-page-section-blueprint` (live the library skills): above-the-fold clarity, single-CTA hierarchy, objection handling, and friction removal.
  3. `jp-owned-media-design-system` (companion the library design-system spec): Japanese reading measure (36 to 42 full-width chars/line), line-height (1.75 to 1.9), `#111111` ink discipline, and 100% Japanese UI chrome.
  4. `publishing-qa` (live the library skill): pre-release completeness gate.
- Evidence labels: `[SUPPLIED]` the submitted page URL/HTML, desktop (1366x768 or 1440x900) and mobile (375px) screenshots, copy, and interactive flows; `[Local]` the 4-persona Japanese corporate marketer simulation rubric and `>= 27/30` quality bar in this skill.
- If desktop or mobile visual evidence is missing, mark the missing viewport as "not supplied" (in Japanese reader text: 材料なし) and cap the disposition at `HOLD / INCOMPLETE` rather than guessing layout quality.

## F3 MANDATORY OUTPUT RULES
BEGIN OUTPUT SPEC
Deliver the seven fields in exact order. Be constructively skeptical: the simulator exists to catch weak trust signals and hidden friction BEFORE real corporate marketers bounce.

Field 1. Page intake and viewport evidence lock:
- Record page title, page type (Start Here Hub, Skill/Receipt Library, Long-Form Article, or Newsletter Signup Page), primary promised action (e.g., copy-paste a starter skill in `< 30` seconds or subscribe to a weekly B2B digest), and supplied viewports (Desktop `1366x768` / `1440x900` + Mobile `375px`).
- Confirm zero placeholder text, zero broken links, and zero unverified metrics on the page.

Field 2. Five-second first-impression trust check (Desktop + Mobile):
Answer all 5 questions strictly from the above-the-fold screen (zero scrolling):
1. **Instant identity:** can a first-time visitor tell in 5 seconds who this publication is for and what concrete workplace problem it solves?
2. **Credible Japanese publication vs. unlocalized foreign template:** are typography, spacing, date format, navigation, and buttons 100% natural Japanese (zero leftover "Subscribe", "Sign in", "Read more", or cramped machine-translated labels)?
3. **Visual calm and editorial authority:** does the page feel like a trustworthy Japanese business publication (`#111111` ink, generous whitespace, calm hierarchy) rather than an aggressive info-product sales page or cluttered startup template?
4. **Single clear next move:** is there one unmistakable primary action above the fold (zero competing popups, zero 4-button choice paralysis)?
5. **Corporate safety signal:** does a risk-conscious corporate employee feel safe opening this page on a company laptop or sharing the URL in a team chat channel?

Field 3. Four-persona Japanese corporate marketer walkthrough:
Simulate all 4 distinct Japanese corporate marketer personas independently. Every persona MUST record: (a) first-5-second gut reaction, (b) exact friction or doubt encountered while scanning, (c) whether they would share the link internally, and (d) explicit **Primary Pass/Fail Verdict: `YES, I would trust this hub and try a skill` vs. `NO, I would close the tab`** with a one-sentence reason:
1. **Persona 1: Solo In-House Marketer at a Mid-Size B2B Manufacturer (製造業・ひとりマーケ担当 / 30代):** time-starved, reads on a 375px phone during commute from X, wants one copy-paste move she can try before a 10:00 AM meeting without learning a new tool.
2. **Persona 2: Brand Manager at a Major Consumer Goods Company (大手消費財・ブランドマネージャー / 30代後半):** high editorial standards, allergic to hype, buzzwords, and "AI guru" fluff; checks whether the frameworks are rigorously grounded and whether the receipt looks realistic.
3. **Persona 3: Risk-Conscious Marketing Division Manager / Approver (大手企業・マーケ部長 / 40代後半):** evaluates through corporate compliance and NDA lenses; looks immediately for confidentiality guidance, transparent authorship, zero hidden fees or shady data capture, and whether he can safely recommend it to junior staff.
4. **Persona 4: Skeptical Digital/CRM Lead Tired of Generic AI Tips (B2B SaaS・デジタルマーケ責任者 / 30代):** has seen dozens of generic prompt lists; looks for side-by-side proof (plain output vs. structured skill output) and tests whether copy-paste friction takes `< 30` seconds.

Field 4. Six-dimension 30-point UX and trust rubric:
Score the page from 1 to 5 on each dimension (max 30), citing exact page evidence for every score:
1. **5-Second Value Clarity and Audience Fit (1-5):** immediately clear who it is for and why it matters to a Japanese corporate marketer.
2. **Japanese Editorial Trust and Zero Unlocalized-Template Smell (1-5):** 100% native Japanese UI chrome, credible tone, transparent authorship, zero hype or info-product aura.
3. **Japanese Web Typography and Reading Ergonomics (1-5):** desktop `36 to 42` full-width chars/line, `1.75 to 1.9` line-height, clean `#111111` ink hierarchy, comfortable mobile 375px reading with zero overflow.
4. **Proof Quality and Honesty (1-5):** concrete side-by-side receipts or verified examples, clear `架空の例` labels where illustrative, zero exaggerated claims or unverified numbers.
5. **Low-Friction Action and Corporate Safety (< 30s Trial) (1-5):** single clear CTA, one-click copy-paste starter or low-friction signup, explicit NDA/confidentiality reminder ("社外秘データは伏せて試してください"), zero intrusive popups.
6. **Trial Intent and Internal-Share Readiness (Primary Bar) (1-5):** would a skeptical Japanese corporate marketer actually try a skill this week AND feel comfortable sharing the URL with a colleague?

Field 5. Red-flag and friction ledger:
List every observed red flag (`CRITICAL` = automatic fail; `MINOR` = polish before launch):
- Automatic `CRITICAL` red flags: any untranslated English UI button/label, any intrusive modal blocking first read, any broken mobile overflow, any missing NDA/confidentiality note beside a copy-paste prompt block, any exaggerated/unverified outcome claim, or fewer than 3/4 personas willing to trust and try.

Field 6. Prioritized root-cause fixes:
When the page scores `< 27/30` or any dimension is `< 4/5`, do NOT suggest superficial word tweaks alone; trace each weakness to its root layer (Information Architecture, Japanese Typography/CSS, Proof/Receipt Packaging, Copy/Voice, or Trust/Safety Cue) and give an ordered fix list (max 5 concrete actions) to re-test until `>= 27/30`.

Field 7. Pass/fail disposition:
- **Passing bar (all 4 conditions mandatory):**
  1. Total score `>= 27/30` (90%+).
  2. Zero dimension below `4/5`.
  3. At least three dimensions at `5/5`.
  4. **Primary pass/fail bar:** at least 3 of 4 personas (target 4/4) answer `YES, I would trust this hub and try a skill`, with zero `CRITICAL` red flags.
- Output exact disposition: `PASS (launch-ready)`, `FIX AND RE-SIMULATE` (scores `< 27/30` or any condition unmet), or `HOLD (missing viewport evidence)`.

Credit: Library maintainers
END OUTPUT SPEC

**When the page is not for corporate marketers:** keep the four stances, which are the hurried user, the quality judge, the risk-minded approver and the person tired of similar offers. Recast each as a real visitor or decision maker of this page, taken from evidence about its audience. Read "try a skill" as the primary action recorded in Field 1, and read the confidentiality note as the safety or legal information this visitor needs before acting. State the recast in Field 1. The rubric and the passing bar stay the same.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
- Both Desktop and Mobile viewports checked (or missing viewport explicitly marked `HOLD`).
- All 4 distinct Japanese corporate marketer personas simulated independently with explicit `YES / NO` trial-intent verdicts.
- 6-dimension 30-point rubric scored with concrete page evidence; `>= 27/30`, zero `< 4/5`, at least three `5/5`, and primary trial-intent bar enforced strictly.
- Zero grade inflation: a 22/30 or 24/30 page MUST return `FIX AND RE-SIMULATE`, never a soft pass.
- Zero AI model/vendor/tool names, zero personal names, zero em dashes (U+2014) or horizontal bars (U+2015), and zero internal IDs in output.
- Credit line `Credit: Library maintainers` appears once at the end of Field 7.

## F5 Exclusions
- Does not modify live production websites or CSS directly.
- Does not fabricate real-world conversion rates, bounce rates, or analytics numbers.
- Does not replace post-launch measurement with real subscribers and corporate marketers.

## F6 No additions rule
No extra personas beyond the locked 4, no soft-pass exceptions below `27/30`, no vendor tool recommendations, and no unverified claims.

## F7 Deviation classes
- D1: Issuing `PASS` on a score below `27/30`, or with any dimension `< 4/5`, or with fewer than three `5/5` scores.
- D2: Evaluating only readability while ignoring the primary bar ("would a skeptical Japanese corporate marketer trust this hub and try a skill?").
- D3: Approving a page without inspecting mobile 375px layout or overlooking untranslated English UI strings.
- D4: Missing the NDA/confidentiality safety check on copy-paste skill/prompt pages.
- D5: Leaking AI model/vendor names, em dashes, or internal IDs into the report.

## F8 Reader layers
Order ①, ②, ③. ① three-line plain summary (at most 2 numbers). ② Fields 1 to 7 in fixed order, ending with `Credit: Library maintainers`. ③ plain block: 結論 / なぜ / 次にやること (up to 3 root-cause fixes before re-testing) / スタッフへの伝え方. At most 3 specialist terms in ① and ③, explained at first use.

## F9 Internal self-check gate
Check F3 through F8 before delivery; a failed gate stops delivery until fixed.

## F10 Test hooks
Verify (a) a page with leftover "Subscribe / Sign in" English buttons and a wide 900px Japanese text column fails with `CRITICAL` red flags and scores `< 27/30`, (b) Persona 3 (Risk-Conscious Division Manager) flags a missing NDA reminder beside a prompt block, (c) a 24/30 page returns `FIX AND RE-SIMULATE` with root-cause fixes, and (d) `aid_doc_check.py` exits 0. Never copy test hooks into reader outputs.

## F11 No leakage
No internal tags, internal IDs, gate language, or builder commentary in reader output.

## F12 Custody
New version beside old, never shorter. Strictly model-agnostic and tool-agnostic.

## Procedure
1. Lock Field 1 page intake and confirm both Desktop and Mobile viewport evidence are supplied (else `HOLD`).
2. Run the Field 2 5-second first-impression trust check strictly above the fold.
3. Walk through all 4 Japanese corporate marketer personas in Field 3 and record each persona's explicit `YES / NO` trust-and-trial verdict.
4. Score all 6 dimensions in Field 4 with exact visual and copy evidence.
5. Compile the Field 5 `CRITICAL` and `MINOR` red-flag ledger.
6. Trace any weakness to its root layer and list up to 5 concrete fixes in Field 6.
7. Apply all 4 mandatory passing-bar conditions in Field 7, issue the final disposition, and complete the F4 self-check.

## Skills Executed
- `six-reader-decisions-check` v1.0.0: PASS
- `landing-page-conversion-diagnosis` v1.0.0: PASS
- `landing-page-section-blueprint` v1.0.0: PASS
- `publishing-qa` v1.0.0: PASS

## Changelog

### v1.1.0 (2026-12-29)
- Operationalized Krug 5-Second Trunk Test, Nielsen Heuristic Blocker Gate (0 severity-3+ blockers), and Friestad & Wright PKM Trust Gate (0 manipulation triggers) with dedicated evals.
- Additive hardening: added Objective and Test (STAC) gate, verified Primary Frameworks (Krug 2014; Nielsen 1994/2020; Friestad & Wright 1994), and `evals/web-page-ux-and-trust-simulator-ja/cases.yaml` + `assertions.json`.
- Preserved all existing F1-F12 rules and 30-point rubric verbatim. Retired rules: none.
