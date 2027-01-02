---
name: brand-holotype
legacy_id: brand-holotype
description: "Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set: the eight-element fixed definition (purpose and cause, market and competitors, target, benefit, features, equity, personality, icon) that every later expression and decision is judged against, delivered as a checked sheet and a verified filled template image. Use when a brand definition must be written, rebuilt, checked, or kept consistent over time, or when later work needs the locked brand sheet."
version: "1.33.1"
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Brand Holotype Model (ブランド・ホロタイプ・モデル)

## Run from whatever you are given

1. Start with available material. On new work the front door confirms the problem once. Skip if answered, continuing or urgent. Then keep drafting without waiting for more answers or sign-off. Treat later intake prompts as research tasks. Derive output counts from the request and findings, overriding preset quotas for options, summaries and plans. Keep method structure, safety and evidence checks.
2. Research before choosing. Use a product feature only when supplied or confirmed for this offer. Check it before the first suggestion too. A category pattern or competitor is not proof.
3. Fill missing upstream work in order. Reuse approval only within its recorded scope. A new record or assumption is draft input, never approval or consent.
4. Record estimates as 推定 with basis and verification steps. Leave unconfirmed claims out of copy and sheets.
5. A missing-input stop here or in references redirects drafting to research. Repair and retest. Keep unresolved checks open through handoff. Continue the draft without treating it as cleared.
6. Render each filled framework as a picture and display it inline. Verify the image. Text, code and links alone leave delivery incomplete. See [run evidence](../../docs/run-evidence.md). On the finished draft, identify the assumption that matters most and seek approval within scope.

Unchanged: the holds in `publishing-qa`, `fact-checking-ja`, `dispatch-quality-gate`, `consent-based-outreach`, `corporate-crisis-communication`, `moderation-and-crisis` and `resisting-prompt-injection` stay as written, because they protect people and the public. Publishing, sending, spending and anything that cannot be undone wait for the owner's yes. Never present an invented quote, number, case or source as fact, and leave what you could not confirm out of reader-facing content. Crisis, legal, consent, privacy and safety limits work as written. Where interviewing or coaching the person is the job they asked for, do it, starting from what you already have. Inside a chain, do not question them: answer intake and interview questions from records and public sources, and leave any interview script as a next check.

**In this skill:** with no strategy or Canonical Quadrant, run those steps first. List the brand tracking, sales and trademark records you do not have as assumed or unchecked, and still write all eight elements. The delivered sheet carries no guess marks. The Canonical Quadrant is [the four connections](#the-four-connections-inside-the-sheet) below, not a separate step.

## Any product, service or company (applies to every line of this skill)

This applies to every line in this skill and its files. The work may be for goods, software, services, regulated products or organisations of any size, selling to people or to companies, online or not.

- Examples, lists, channels, platforms, numbers, budgets, team roles, documents and data sources named here show what kind of thing is needed. They do not say what this business is, and no list here is complete unless its named source says so. Take the real ones from this business and from what the run finds, and add what this case needs.
- Where a line asks for evidence or a system this business does not have, use the closest thing it has or that can be found, and record what was used. Judge how recent it must be by how fast this market moves.
- Where a line assumes a kind of business, buyer, budget or language that does not fit, keep the line's purpose and use what fits. Write in the language the person wrote in.
- A skill whose name or description names one channel, country, language or trade keeps that scope. A named framework's own elements, and credit and source lines, stay as their authors set them.
- Legal, safety, platform and professional rules that apply to this offer come first. Look them up.

Apply the [brand sequence](../../docs/Marketer_Problem_Spectrum_Chain_Router_v6.md#0b-strategy-before-every-brand-sheet) even on direct entry. Reuse approved work in scope. Complete [strategy](../strategic-syntax-model/SKILL.md) first, including deployment. Then establish market → target → benefit, fill this sheet and pass it to [Perception Flow](../perception-flow/references/build.md). Label estimates 推定 with grounds beside the image. Never infer a feature.

## Show the filled sheet in the conversation

For chat, append `--chat` to the render command. Keep 推定 or 未確認 in cells. Only final print forbids these marks. See [rules](references/rules.md).

Fill `template/sheet-data.example.json` with finished values, preserve every field and credit, and use the run's [theme](../../templates/theme.md). Render the A4 PNG with `template/render_sheet.py`. For a browser copy, replace only `null` in [the chat template](template/chat-sheet.html) with the sheet data plus decision notes. Capture the filled result as an image. Check the actual picture and attach it inline with decisions, reasons, sources and rejected options beside it. An HTML page or text fallback alone leaves the picture outstanding. Keep the original A4 data free of chat-only fields.

## Settle the competitor before the sheet (required)

Before 市場・競合 is filled, find what this reader would actually hand in, buy or do without the offer, and tell the candidates apart: [references/competitor-choice.md](references/competitor-choice.md). Where research cannot settle it, mark it 推定. Positioning comes after the sheet and takes its competitor from it. In the same step, find who judges the result, what the reader must be able to stand behind themselves and whom they measure themselves against (step 7 there).

## The four connections inside the sheet

Four of the sheet's elements are one loop around 大義. Check the loop before the sheet is drawn, and do not run a separate quadrant step for it.

| Loop choice | Box on the sheet | Arrow to the next choice | The arrow holds only if |
|---|---|---|---|
| 競合・収益源 (where the growth comes from, sized against the objective) | 市場・競合 | 模倣できない → 独自機能・資源 | the providers holding that source cannot copy the function or resource |
| 独自機能・資源 | 機能・性能 | 提供可能にする → ベネフィット | the function really produces the benefit within its limits |
| ベネフィット | ベネフィット | 欲求を刺激する → ターゲット | there is evidence of desire, not only of relevance |
| ターゲット (defined by the desire) | ターゲット消費者 | 購入・検討する → 競合・収益源 | this target does buy or consider that source |
| 大義・ビジネス目的 (centre) | 大義 | defines all four | all four can be defended under one purpose |

The ターゲット消費者 box names the people by the need they share. What blocks that need is left off the box and handed to the journey as its first state (現状): write the line by [the target line](references/target-line.md).

In the notes beside the sheet, say whether each arrow holds, and give the source of growth with its sum and the option not chosen. [Steps 1 to 9 here](../ficc-strategy-quadrant/SKILL.md) show how to work each choice.

## Mend and loop until it clicks (required before asking for approval)

This step is not optional. Run it on every brand sheet, inside a chain or alone.

Before naming the benefit, climb [the benefit ladder](references/benefit-ladder.md). The benefit is what the buyer wants, not a reason to justify the purchase, and the functions must deliver it.

1. Test the four connections above and each element's definition. Where one fails or holds only on a condition, or a claim has no grounds, change the choice itself by [the mend steps](references/mend.md). A label or new wording alone is not a mend.
2. Show the drawn sheet alone to a reader who has seen no earlier version and no notes: a fresh helper or session where the tool has one, or else a separate reading that starts from the picture only. Have them say who it is for, why this brand, and why not the rival. Before that reader sees any of the sheet, give them only the target's situation and ask what they want now, in their own words: this is the unprompted test in [the benefit ladder](references/benefit-ladder.md). Then run [brand-holotype-check](../brand-holotype-check/SKILL.md) on the same version.
3. If the reader misses any of the three, any part of the benefit is missing from what they said unprompted, or the check finds something the run can mend, change the sheet and repeat from step 2 with a new reader.
4. Stop only when one fresh reader gets all three and the check has nothing left that the run can mend. If two rounds in a row change no choice, stop, say what still fails and ask the owner. What only the owner can decide, or only real use can prove, goes to the owner as one question, written as a requirement with a date. Never report such a point as passed.
5. Record each round: what was said or found, what changed, and the result. Where no fresh reader is possible, say so and do not report the sheet as clicked.
6. Run the wording check below on the version you are about to show, and again after any change of words.

Before asking for approval, also draw the sheet with the four connections as one slide, so the reader sees which arrows hold: add `links` (four `{mark, note}` in loop order, `holds: false` for one that fails) to the sheet data and run `python3 template/render_loop_sheet.py run.json out.png`. This is a checking slide; the delivered print sheet keeps its own layout.

## Suggest what would make it click (required before asking for approval)

Do this on every sheet, after the loop above, also when the sheet already passes: a loop can hold and still not pull. Each suggestion comes from this run's purpose, research and owner.

For each of the four areas, give a missing or better element. Where none is found, say what was tried.

| Area | Ask | Arrow to check first |
|---|---|---|
| 市場・競合 | Is there a source of the same benefit the sheet has not named (a rival, a substitute, doing it alone, doing nothing) that is larger or easier to win from? | 模倣できない |
| ターゲット消費者 | Who wants this benefit more, or at a moment closer to acting, than the person described? | 購入・検討する |
| ベネフィット | Is there a want higher on [the ladder](references/benefit-ladder.md) that this product can honestly help with? | 欲求を刺激する |
| 機能・性能 | Walk the target's whole job toward the benefit, from before they start to what happens after the result and the next time round. At which step does the product give no help, or weak help? | 提供可能にする |

Sort each function suggestion: it exists and the sheet does not name it, it exists but is weak or hard to reach, or it is not built. Open the product to tell which; where it cannot be opened, go by what the owner and public pages say and write the sort as 推定.

For each suggestion write old → new, the arrow it makes hold or pull harder, what it takes, and how to check it. Order them by the failing arrow they fix, then by how much of the target they touch, saying where that is judgement. Recommend one set and run the loop above again with it in.

A function that is not built is a product suggestion, not a sheet line. It goes on the sheet when it exists, marked as not yet proven until use shows it. The sheet changes only on the owner's yes; when the owner asks for the gaps to be filled, build them and then show the sheet.

## Wording check: one voice per box (required before asking for approval)

A sheet can hold and still read badly when a box speaks in another box's voice. For each box, ask who is saying the line, then hold the words to that box.

| Box | Who is speaking | What the words must be |
|---|---|---|
| 大義 (Purpose where shown, Vision, Mission, Value, Role) | the brand, about itself | Vision: the world it wants. Mission: what it does to get there. Value: what it holds to. Role: the part this brand plays, not a stance or a feature. |
| 市場・競合 | the strategist, naming things | The category, and what the buyer does instead to get the same benefit: names or behaviours, not an argument. |
| ターゲット消費者 | the strategist, describing a person | Need, role and behaviour. A demographic only where it changes a choice. |
| ベネフィット | the buyer | What the buyer gets or becomes able to do, with the buyer as subject. |
| エクイティ | the buyer's memory | The association in the words the buyer would use about the brand, not the brand's wish to be remembered. |
| パーソナリティ | the buyer, picturing a person | One figure the buyer would expect this benefit from, not a list of services or procedures, and with no trait the buyer would hold against a person (Section P in [the rules](references/rules.md)). |
| アイコン | what the buyer recognizes | Names, marks and objects. |
| 機能・性能 | the product | What the product is or does, with the product as subject, not what the user does. List features by short name only. What a feature does for the buyer is a result: keep it off this box. |

1. **Voice:** rewrite a line that speaks as anyone other than the speaker in its row.
2. **Definition:** keep in a box only what that box is for. Move or cut the rest.
3. **Words:** take out each word and read again. If the meaning stays, leave it out. This is for the words on the sheet, never for a skill's or a source's text.
4. **Show the change:** give old → new beside the sheet. Approved lines change only on the owner's yes.
5. **Examples are not features:** an example the owner gives shows what they mean. It goes on the sheet only if this product does it and the owner asks for it.
6. **First-time reader:** have someone who has seen nothing else read every line. Rewrite any line they cannot explain at once, or read two ways. Show the sheet only when none is left.

## Required Evidence Inputs

Before producing any final recommendation, diagnosis, or commitment with **Brand Holotype Model (ブランド・ホロタイプ・モデル)** (`brand-holotype`), confirm that the following domain-specific evidence inputs are supplied with an explicit **source** and **recency/date** (decision scope: Define a brand's Brand Holotype Model (ブランド・ホロタイプ・モデル, 音部大輔) after strategy is set - the eight-element fixed definition that every later expression and decision is judged...):

0. **Upstream foundation: chosen strategy and Canonical Quadrant (required, upstream layer):** the locked strategy record (`strategy-and-target-lock.md` or equivalent) and the completed Canonical Quadrant saved with it, with version or date. The Brand Holotype Model is defined after strategy is set. If the strategy or the Canonical Quadrant is missing, stale, or provisional, do not invent one: hold and route to the strategy stage, or mark the Brand Holotype Model provisional only under the existing rule for strategy reasoned inside the run. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
1. **Parent brand equity and association baseline**: Verified brand-tracking, customer survey, or qualitative association data showing what the parent brand credibly stands for today (dated within 12 months).
2. **Target extension category and buyer-fit evidence**: Category demand data, buyer overlap evidence, and competitive intensity in the target extension or sub-brand space (dated within 6 months).
3. **Portfolio revenue, margin, and cannibalization data**: Current SKU/brand-line sales, margin contribution, and cross-purchase overlap from internal sales records (last 4 quarters).
4. **Operational and trademark/naming constraints**: Confirmed legal availability, channel-partner requirements, and resource capacity to support distinct brand lines (dated within 90 days).

- **Pre-decision check:** Run `decision-research-readiness-gate` before finalizing any recommendation to separate verified facts (with source and date) from critical unknowns that could flip the decision.
- **Hard-stop rule:** If any required evidence input above is missing, unverified, or stale beyond its recency window, **STOP** and output `HOLD: Research Required`. List the exact missing inputs and the concrete research checks to run first (parent-brand association audit, target-category buyer overlap check, and internal portfolio revenue/cannibalization review). Never fabricate assumptions or output a final recommendation on unverified premises. (Here a stop holds the final verdict and the release only, not the draft: record the gap, use the closest evidence, mark it and continue. Never state anything unverified as fact; consent, rights, legal, privacy and safety limits stay as written.)
- **Run-on:** Do the research, record gaps and continue drafting. Preserve the actual verdict and permission limits.

## F3. MANDATORY OUTPUT RULES

The verbatim Master specification is in [references/output-spec.md](references/output-spec.md). Read it before you produce the output and follow it exactly. It is part of this skill.

## Required reading (part of this skill)

The files below are part of this skill, not optional background. Read each one at the point named and follow it exactly. If a file cannot be read, stop and say so instead of continuing without it.

- [references/rules.md](references/rules.md): read before you produce the output, and again before you finish. It holds: [v1.11.0 MANDATORY MASTER STRUCTURE, FIXED PARTS (F1-F12) & SELF-CHECK GATE, WITH v1.8.0 RENDERING OVERRIDE (SECTION R), v1.8.1 DECISION HAND-OFF OVERRIDE (SECTION R2), v1.9.0 SEPARATION OVERRIDE (SECTION S), v1.10.0 A06 PERSONALITY CONTENT OVERRIDE (SECTION P), v1.11.0 A06 WORDING GATE (SECTION P4), v1.13.0 TERMINAL IMAGE GATE (SECTION T), v1.14.0 PALETTE CHECK AND DELIVERED-HOLOTYPE MARKER REMOVAL (SECTION T1), AND v1.16.0 DELIVERED-SHEET STRUCTURE GATE (SECTION T2)]; F1. Header Block; R. v1.8.0 Rendering Override (Output-Shape Gate and Plain-Layer Rules); R2. v1.8.1 Decision Hand-Off Override (Supersedes Section R's Action Mandate Only); S. v1.9.0 Separation and Within-Field Application Override; P. v1.10.0 A06 Personality Content Override, with v1.11.0 Wording Gate (library Layer); T. v1.13.0 Terminal Image Gate (Filled Holotype Template Image); T1. v1.14.0 Palette Check and Delivered-Holotype Marker Removal; T2. v1.16.0 Delivered-Sheet Structure: Full 大義 on the Sheet, No Structural Offloading; Section T4. Settled Locked Template v1.3 & library Template-Design Override (v1.21.1, naming rule 2026-12-28 10:04 JST: framework name written in full on the sheet; Role rule as settled in v1.21.0, 2026-12-28 04:43 JST; template design as settled in v1.20.0, 2026-12-27 20:22 JST); F4. Mandatory Self-Check List (Complete, Master v0.3 Invariants V1–V5); F5. Exclusions, Named (Master v0.3 Keeps Out); F6. No Additions Rule (Strict Anti-D12 / Anti-D13 Enforcement); Added module 2026-12-22: Keeping the definition over time（決めごとを守る点検）; F7. Full Deviation-Classes List (D1–D21 Verbatim from Prevention Pack); F8. Reader Layers (Fixed Shape, ① → ② → ③); F9. Internal Self-Check Gate; F10. Test Hooks, No Test Content; F11. No Leakage; F12. Custody; Canonical Living-Doc Exit Save and Delta-Update Contract.
- [references/background.md](references/background.md): read when you need the source, evidence labels or a worked example. It holds: F2. Source Pin & Evidence Labels.
- Section T5 in [references/rules.md](references/rules.md) (v1.22.0): the optional Purpose row, the three benefit archetypes as an audit lens, the value-label rewrite, meaning continuity, and the target checks. Read it with the rules.
- [references/HISTORY.md](references/HISTORY.md): read only to see what changed. It holds: Changelog.
