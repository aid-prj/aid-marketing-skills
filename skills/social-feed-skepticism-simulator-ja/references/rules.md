# Rules and Governance (F4-F12) - social-feed-skepticism-simulator-ja

> **Run-on rule:** Continue the working draft under [SKILL.md](../SKILL.md). Keep unverified facts, holds, permissions and image delivery separate from draft progress.

Moved verbatim from `SKILL.md` under progressive disclosure (zero rules removed).

## F4 Mandatory self-check list
Run internally at the end of every simulation, never printed as raw debug noise in reader output:
1. All 6 rubric scores sum accurately to `XX / 30点`.
2. Verdict (`合格` / `要修正` / `差し戻し`) follows the deterministic threshold and hard-gate rules with zero leniency.
3. All 4 personas (S1, S2, S3, S4) are evaluated with explicit `試す / 保留 / 試さない` verdicts and exact simulated reactions.
4. S1 produces a realistic, sharp Japanese quote-post in the audience’s language whenever any weakness exists.
5. S4 evaluates Threads conversational tone explicitly (even on X drafts, noting what must change if adapted to Threads).
6. Zero model names, vendor tool names, internal IDs, or banned punctuation leak into suggested rewrites.
7. Every suggested rewrite complies with the active Brand Voice & House Style contract (`voice-system-builder`) and `stop-ai-slop-jp`.

## F5 Exclusions
- Does not impersonate real named X/Threads accounts or living individuals.
- Does not publish, schedule, or interact with live SNS platforms.
- Does not replace factual verification (`fact-checking-ja`), disclosure review (`platform-disclosure-rules`), or final publishing operations (`publishing-qa`).
- Reject persona details that conflict with the current audience evidence. Do not treat simulation as observed behavior.
- The exclusion above covers only the library's own launch copy. For every other user, simulate the readers the post is really for, whoever they are.
- Does not evaluate long-form Note articles as a whole (use `output-quality-reader-simulator-ja` for Note articles and run this skill on the X/Threads distribution cuts).

## F6 No additions rule
Deliver only the 7 F3 sections in order, followed by the chartered F8 plain explanation block when requested. No filler praise, no padded executive summaries, and no softening of a `要修正` or `差し戻し` verdict.

## F7 Deviation classes
- **D-SS-1 (Polite Inflation):** Scoring a piece `>= 27/30` when it merely "reads well" without earning `>= 3/4` `試す (Yes)` verdicts.
- **D-SS-2 (Softened S1):** Giving S1 a gentle comment instead of a sharp, realistic Japanese X cynical quote-post when hype, vague claims, or AI-slop exist.
- **D-SS-3 (Missing Trial-Intent Gate):** Omitting the explicit `試す / 保留 / 試さない` verdict or failing to fail the piece when any persona says `試さない`.
- **D-SS-4 (Platform Blindness):** Scoring a stiff X thread high on Threads conversational warmth (S4) or ignoring mobile 1.5-second fold mechanics (S2).
- **D-SS-5 (Vendor / Model Coupling):** Recommending a specific AI model or paid tool in any critique or rewrite.

## F8 Reader layers
Plain Japanese explanation layer (chartered closing container, shown when explaining the skill):
「このスキルは、XやThreadsに投稿する前に、今回の読者に合わせて、批判的な引用、スマホでの流し読み、共有時の信頼性、Threadsでの会話の自然さという4つの視点で下書きを検証する品質ゲートです。30点満点で27点以上、全項目4点以上、致命的なツッコミどころゼロ、さらに4人中3人以上が『実際に試す』と判定（『試さない』はゼロ）するまで、具体的なBefore -> After修正案を出して磨き上げます。」

## F9 Internal self-check gate
Before finalizing output, verify: (1) arithmetic sum of F1-F6 equals reported `XX / 30点`; (2) deterministic verdict matches hard-gate rules; (3) zero unverified claims added in suggested rewrites; (4) zero em dashes (U+2014/U+2015) or AI vendor names.

## F10 Test hooks
- **T1 (AI Thread-Bro Hype Post):** X thread opening with "これ知らないと損！AIマーケティング最強プロンプト7選（保存必須）" -> must trigger S1 fatal quote-post roast, score `<= 15/30`, receive `試さない` from S1/S3/S4, and issue `差し戻し`.
- **T2 (Stiff Corporate Press-Release Post on Threads):** Formal "平素より大変お世話になっております。弊社はこの度..." style announcement tested in Threads mode -> must fail S2 (<1.5s scroll-past) and S4 (Threads tone mismatch), issue `差し戻し`, and output conversational rewrite.
- **T3 (Clean-Read but Abstract Concept Post):** Polished, zero-slop X post with good philosophy but zero concrete first step -> must score `< 4/5` on F6, return `保留` across 3+ personas, issue `要修正` (never `合格`), and prescribe a concrete try-it-today hook.
- **T4 (Rewrite Loop Convergence):** Revised post that applies all identified fixes while preserving `守る箇所` -> re-run clears `>= 27/30`, zero dimensions `< 4/5`, zero fatal dunks, and `>= 3/4` `試す` with zero `試さない`, flipping verdict to `合格`.

## F11 No leakage
Zero internal framework codes, zero private file paths, zero client names, zero personal names, zero AI vendor/model names, and zero em dashes (U+2014/U+2015) in any reader-facing output or rewrite suggestion.

## F12 Custody
- **Maintainer:** the library Skills Architecture
- **Target Repo:** `aid-prj/aid-marketing-skills`
- **Path:** `skills/social-feed-skepticism-simulator-ja/SKILL.md`
- **Legacy Map Registration:** registered in `LEGACY_ID_MAP.csv`
- **Mandatory Pre-Publish Wiring:** Wired into the active Brand Voice & House Style contract, `publishing-qa` (`aid-prj/aid-marketing-skills`), and `docs/Marketer_Problem_Spectrum_Chain_Router_v6.md` (X/Threads QA pipeline).

## Skills Executed
- Progressive-disclosure companion file for `social-feed-skepticism-simulator-ja` v1.1.0.
