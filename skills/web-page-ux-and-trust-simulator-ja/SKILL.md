---
name: web-page-ux-and-trust-simulator-ja
version: "1.1.0"
description: "Pre-launch 4-persona Japanese corporate marketer web-page UX, trust, and trial-intent simulator grounded in Jakob Nielsen's 10 Usability Heuristics, BJ Fogg's Stanford Web Credibility Guidelines, Steve Krug's usability tests, and Shankar & Husain evidence-anchored evals. Scores a 6-dimension 30-point rubric (>= 27/30, none < 4/5, >= three 5/5). Use before launching B2B owned hubs or landing pages. Do not use without inspectable page copy or screenshots."
---

# Web Page UX and Trust Simulator (Japanese B2B Marketers)

## 1. Objective and Test (STAC)

- **Specific Objective:** Stress-test any Japanese B2B landing page, owned hub, or resource library on desktop and mobile through 4 realistic corporate marketer personas so only pages scoring >= 27/30 (target 30/30, zero dim < 4/5, >= three 5/5) with >= 3/4 personas choosing `試す (Try)` and 0 choosing `試さない (No)` launch.
- **Testable Pass/Fail Gate:**
  1. **Score Floor:** Total >= 27/30 across 6 anchored dimensions (First-Screen Clarity, Trust & Credibility, Navigation/Usability, Value Resolution, Mobile/Friction, Trial Intent `試す`), zero dimension < 4/5, at least three 5/5.
  2. **Persona Floor:** >= 3 of 4 personas verdict `試す`, and 0 verdict `試さない`.
  3. **Evidence Rule (Shankar & Husain):** Every score cites exact visible page copy, link, or UI element.
  4. **Refusal condition:** Return `HOLD` if no inspectable page URL, HTML, copy, or screenshots are provided; fail immediately if broken trust signals (missing operator identity, unverified claims, or confusing primary CTA) appear.

## 2. Field-Proven Frameworks (Primary Sources)

1. **10 Usability Heuristics for User Interface Design**
   - **Primary Source:** Jakob Nielsen, "10 Usability Heuristics for User Interface Design" (Nielsen Norman Group, 1994; updated 2020).
   - **Application:** Audit match between system language and real marketer language, recognition rather than recall, minimalist visual hierarchy, and clear error/exit paths.
2. **Stanford Web Credibility Guidelines**
   - **Primary Source:** B.J. Fogg et al., *Stanford Guidelines for Web Credibility* (Stanford Persuasive Technology Lab, 2002).
   - **Application:** Corporate Japanese buyers check credibility before trying any free tool or library: clear real-world organization/author identity, verifiable citations, zero typos/broken links, and transparent scope/limitations.
3. **Trunk Test and Frictionless Scanning**
   - **Primary Source:** Steve Krug, *Don't Make Me Think, Revisited* (3rd ed., New Riders, 2014).
   - **Application:** On a 5-second first-screen glance (desktop + 390px mobile), the visitor must immediately know what the site is, what they can do here, and why it matters without deciphering clever slogans.
4. **Anchored-Evidence Evals**
   - **Primary Source:** Shreya Shankar and Hamel Husain, *Evals for AI Engineers* (O'Reilly Media, 2025).
   - **Application:** Lock scoring anchors before inspecting the page and require quoted UI/copy evidence for every dimension.
5. **When Not to Use:** Do not use for social posts (`social-feed-skepticism-simulator-ja`) or Note articles (`output-quality-reader-simulator-ja`).

## 3. Input and Output Contract

### Required Inputs
- **Inspectable page content** (screenshots/HTML/Markdown copy for desktop and mobile) + locked page objective and Target CTA.
- **Missing-Input Rule:** If page content cannot be inspected, emit `HOLD: Uninspectable Page`. Never score from a vague verbal summary.

### Required Output Contract
1. **Executive Scorecard:** 6-dimension 30-point table with quoted UI/copy evidence per dimension + PASS/FAIL verdict.
2. **4-Persona Trial Table:** 4 distinct Japanese corporate marketer personas (Solo SMB Marketer, Mid-Market Manager, Skeptical Enterprise Brand Lead, Time-Starved Growth Operator) with `試す / 保留 / 試さない` verdict and quoted reasoning.
3. **Framework Defect Log:** Every flaw mapped to Nielsen, Fogg Credibility, or Krug with concrete Before -> After fixes.
4. **Mechanical Check:** Validate JSON scorecard via `skills/output-quality-reader-simulator-ja/scripts/check_reader_scorecard.py --mode 30pt`.

## 4. Execution Steps

1. **Verify Inspectability & Objective:** Confirm page copy/renders and Target CTA exist; else HOLD.
2. **Run 5-Second Trunk Test (Krug) & Credibility Scan (Fogg):** Check first-screen clarity and operator trust signals.
3. **Score 6 Dimensions & 4 Personas with Quotes:** Apply hard pass bars (>= 27/30, none < 4, >= three 5/5, >= 3/4 `試す`, 0 `試さない`).
4. **Validate Mechanically:** Run `check_reader_scorecard.py --mode 30pt` to prevent score inflation or arithmetic errors.

## 5. Quality Checks and Refusal Conditions

- **Zero-Inflation Gate:** Any score without quoted page evidence is invalid.
- **Hard Floor Gate:** Any single `試さない` persona verdict forces FAIL even if total >= 27/30.

## 6. Changelog and Fix Record

- **v1.1.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in Nielsen (1994/2020), Fogg (2002), Krug (2014), and Shankar & Husain (2025). Added mechanical scorecard checker integration and `evals/web-page-ux-and-trust-simulator-ja/cases.yaml`.
