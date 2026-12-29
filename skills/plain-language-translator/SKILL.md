---
name: plain-language-translator
legacy_id: FW-DM-025
version: "0.2.0"
description: "Translate a finished technical or marketing framework result into plain everyday business language (conclusion, why, next action, and team brief) without adding new claims or dumbing down the insight. Grounded in U.S. Plain Language Guidelines, Nielsen Norman Group scannability, and George Orwell's rules of clear prose. Use when an analysis is right but the reader is non-technical. Do not use for rewriting strategy or adding new arguments (use structural-editing)."
---

# Plain-Language Translator Layer

## 1. Objective and Test (STAC)

- **Specific Objective:** Convert a finished analytical or technical output into plain everyday business language that a non-technical marketer or executive understands on a single read, preserving 100% of the analytical accuracy while adding zero new claims.
- **Testable Pass/Fail Gate:**
  1. Zero untranslated code jargon, internal acronyms, or dense academic compound nouns remain without an immediate plain-language equivalent.
  2. Output contains all 4 required executive blocks: Conclusion (1 sentence), Why it matters (plain cause-and-effect), What to do next (concrete owner/action), and How to explain it to the team (2-sentence brief).
  3. **Zero-Addition Rule:** Every fact, number, and caveat maps strictly to the supplied source analysis (zero invented recommendations or omitted caveats).
  4. **Refusal condition:** Refuse to fabricate missing conclusions if the source analysis is absent; fail if jargon remains untranslated or if the translation softens/deletes a material risk caveat.

## 2. Field-Proven Frameworks (Primary Sources)

1. **Federal Plain Language Guidelines**
   - **Primary Source:** Plain Language Action and Information Network (PLAIN), *Federal Plain Language Guidelines* (U.S. Plain Writing Act of 2010 / plainlanguage.gov, 2011).
   - **Application:** Use active voice, short sentences (15 to 20 words / <= 50 JP chars), everyday words over nominalizations ("decide" not "make a determination"), and put the main point first.
2. **Scannable, Concise Business Prose**
   - **Primary Source:** Jakob Nielsen, "How Users Read on the Web" (Nielsen Norman Group, 1997) and *Designing Web Usability* (New Riders, 1999).
   - **Application:** Front-load the conclusion, use concrete verbs, and format actions so a busy reader can act in under 30 seconds.
3. **Six Rules of Clear Prose**
   - **Primary Source:** George Orwell, "Politics and the English Language," *Horizon* (April 1946).
   - **Application:** Never use a long word where a short one will do; if it is possible to cut a word out, always cut it out; never use jargon if you can think of an everyday equivalent.
4. **When Not to Use:** Do not use to invent strategy when no finished analysis exists, or to edit legal contract clauses where statutory wording is mandatory.

## 3. Input and Output Contract

### Required Inputs
- **Finished source analysis or framework output** (with its numbers, findings, and caveats).
- **Target reader role** (e.g., non-technical marketing manager, store owner, executive approver).
- **Missing-Input Rule:** If no source analysis is supplied, stop and request the finished analysis. Never invent findings.

### Required Output Contract (4 Plain Blocks + Fidelity Check)
1. **Conclusion (1 Plain Sentence):** The exact decision or takeaway up front.
2. **Why (Plain Cause and Effect):** 2 to 3 short sentences explaining the evidence and any material caveat from the source.
3. **What to Do Next:** Concrete, observable next steps stated in everyday verbs.
4. **How to Tell the Team (2-Sentence Brief):** Copy-ready internal explanation with zero jargon.
5. **Jargon & Fidelity Audit:** List of technical terms translated + confirmation that zero facts were added and zero caveats were dropped.

## 4. Execution Steps

1. **Extract Core Facts and Caveats:** List every number, decision, and risk boundary from the source.
2. **Strip Jargon (Orwell & PLAIN):** Replace technical/engineering terms ("idempotent pipeline", "orthogonal latency", "MECE taxonomy") with everyday business phrasing.
3. **Draft the 4 Plain Blocks:** Lead with the conclusion, use active verbs, and keep sentences short.
4. **Verify Fidelity & Mechanical Screen:** Confirm no caveats disappeared and run `skills/threads-organic-growth-ja/scripts/check_copy_and_threads.py --mode plain-language`.

## 5. Quality Checks and Refusal Conditions

- **Zero-Addition Gate:** Hard fail if the translation introduces advice not grounded in the source.
- **Caveat-Preservation Gate:** Hard fail if a warning or scope limit in the source is silently deleted.

## 6. Changelog and Fix Record

- **v0.2.0 (2026-12-29):** Hardened from Audit score 10/30 (missed Objective+Test gate, zero primary framework citations, and zero evals). Grounded in U.S. Plain Language Guidelines (2011), Nielsen Norman Group (1997/1999), and Orwell (1946). Added mechanical jargon checker and `evals/plain-language-translator/cases.yaml`.
