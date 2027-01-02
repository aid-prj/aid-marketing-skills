---
name: business-manga-explainer-ja
legacy_id: SK-BM-001
version: "1.0.4"
description: "Strictly model-agnostic and tool-agnostic Japanese business manga explainer skill for library Note framework articles and case studies. Selects the locked story arc (Framework 4-beat or Case Study 5-beat), locks the 社内マーケター character sheet and visual-consistency contract, writes a Markdown name (ネーム) that doubles as the dual-audience Markdown twin, builds a tool-neutral panel prompt packet, and runs a vision and Japanese text-garble acceptance gate before any page is used."
---

**Before any creative choice or rewrite**, follow [the stage board](../../docs/creative-decisions.md) first. Derive brand fit, open real work, show linked pictures and results, and let the person pick before anything is made. Trace every option.
**Agency override.** We choose tactics. Clients pick examples and finished options. Apply the linked policy first.

**Landscape only.** Nothing this skill shows a person is taller than wide: pages, sheets, boards, decks, pictures and video. Use columns or more pages, never a narrow or phone layout in its place, and put sheets on the person's approved templates. This comes before any portrait size, one-column board or phone layout written elsewhere in this skill; a tall picture or video is made only when the person asked for that format by name. Give the files to [the check before showing](../../scripts/check_before_show.py) ([the rule](../../docs/creative-decisions.md#the-last-pass-before-anything-is-shown), number 11).

# Business Manga Explainer (JA)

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
Skill ID: SK-BM-001 | Skill: Business Manga Explainer (JA) | Author credit: Library maintainers, in the exact credit line at F3 | Skill version: v1.0.4 (2026-12-28) | Scope: Japanese business and explainer manga pages that carry a library Note framework article or case study as a short story, for in-house corporate marketers and general readers.
Scope statement: this skill turns one library Note topic into a short Japanese manga story told by the recurring persona 社内マーケター. It is strictly model-agnostic and tool-agnostic: every rule is written as craft (story beats, character lock, panel order, bubble text budget, acceptance checks) and works in whatever writing tool, image tool, or layout tool the marketer already uses. It never recommends, requires, or names a specific AI model, image engine, or vendor tool. Manga rendering is optional: the Markdown name (ネーム) is always delivered and is readable on its own as the story version of the article, so a text-only runtime still gets a complete deliverable. The skill does not publish, does not invent case facts or results, and does not replace line-editing-ja, fact-checking-ja, or publishing-qa. The plain block at F8 is a chartered explanatory layer: separate container, no distortion, next steps inside this skill's scope.

## F2 Source pin and evidence discipline
- Basis: [Local] X Manga Skills Research (2026-12-28), which mined X posts and public manga skill repositories and guides for reusable craft; the owner's sales manga (297 pages) inspected for panel rhythm; the two library Note story arcs locked by the owner on 2026-12-28.
- Craft evidence used:
  1. Generated manga turns monotonous when no name (ネーム) is cut first: repeated bust-up shots and equal panel sizes. Layout and shot instructions per panel fix this.
  2. Characters drift across panels and pages unless a character sheet and a short fixed appearance phrase are locked before drawing; two characters in one panel swap traits unless position and appearance are written together.
  3. Japanese text inside generated bubbles, screens, and signs garbles or changes; short lines and a separate lettering pass are the reliable controls.
  4. Reading order breaks when bubble order and speaker positions are not specified; Japanese pages read right to left inside a row and top to bottom across rows.
  5. Text phases (story, character lock, name) are cheapest to fix before any image exists; one hard sample page should be finished before the rest.
- Evidence labels: [SUPPLIED] topic, article draft, framework source, case facts, brand voice contract; [Local] arc mapping, budgets, and gates in this skill.
- Absent evidence is written as a [要確認: ...] slot, never invented. Case results, numbers, and quotes come only from supplied or checked sources.

## F3 MANDATORY OUTPUT RULES
Credit line (required once in every delivery): `Credit: Library maintainers`

### 1. Intake pacing and missing inputs
- use available evidence without further intake questions. Priority: (1) article type (framework article or case study), (2) the concrete issue or case, (3) the framework and the deliverable or explanation that closes the story.
- If the article draft already exists, read it and do not re-ask answered items.
- Missing facts are carried as [要確認: ...] slots in the name and listed under 確認事項. Do not stop the draft for a missing detail that can be marked.

### 2. Story-arc selection (hard gate before panels)
Choose exactly one arc from the article type. Do not mix arcs and do not add beats.

**Arc F: Framework article (4 beats)**

| Beat | Story job | What the reader sees |
| --- | --- | --- |
| F1 苛立ち | 社内マーケター is frustrated by fixing low-quality output from plain AI, with one concrete issue. | Opener with an inner-thought band (「そのとき、心の中で」 style) naming the concrete problem in the output. |
| F2 調べる | He researches frameworks to find why the output fails. | Searching, reading, comparing; one framework stands out. |
| F3 スキル化 | He reverse-engineers the framework into a skill. | Breaking the framework into steps, inputs, and checks; writing the skill. |
| F4 効いた | It works: the deliverable. | Before and after of the output; a calm closing line. |

**Arc C: Case study (5 beats)**

| Beat | Story job | What the reader sees |
| --- | --- | --- |
| C1 わくわく | 社内マーケター is excited about a recent marketing case. | Opener with an inner-thought band showing excitement about the case. |
| C2 知りたい | He wants to understand why it worked. | A question forms; he lists what he cannot yet explain. |
| C3 調べる | He researches frameworks. | Searching and comparing frameworks against the case. |
| C4 スキル化 | He reverse-engineers the case into a skill. | Extracting the repeatable steps. |
| C5 説明できた | The skill explains how the case worked. | He walks through the case with the skill; closing line. |

Arc rules:
- One message per story. Write the concrete issue (Arc F) or the case question (Arc C) in one sentence before drafting beats.
- At most two speaking characters per panel. Default cast: 社内マーケター plus at most one counterpart (a colleague, a reader, or an inner voice shown as a thought bubble).
- Beat-to-panel mapping: each beat gets 1 to 3 panels. Default length is 1 to 2 portrait pages for Arc F (4 to 8 panels) and 2 pages for Arc C (5 to 10 panels). Do not pad.
- The closing beat shows the deliverable or the explanation itself (a page, a sheet, a checklist), not a slogan. The active brand's approved tagline (from the Brand Voice & House Style input slot) may appear once at the very end only when explicitly requested.
- Plain Japanese in dialogue. Internal labels, skill slugs, chain codes, and version numbers never appear inside panels.
- Framework content shown in panels must match the framework source as read. Do not simplify a framework into a different claim.

### 3. Character sheet and visual-consistency contract
Before any panel prompt is written, produce a character contract for each recurring character.

Character contract fields:
- 固定する特徴 (never change): hair style and silhouette, hair tone, face outline, eye shape, glasses or none, body proportion in heads (頭身), base outfit, one signature prop.
- 場面で変える特徴: expression, gaze, pose, camera angle, lighting, temporary props.
- 固定文: one short appearance phrase reused verbatim in every panel prompt. Short and concrete; no vague praise words.
- 見分けの手がかり: hair silhouette, outfit shape, and signature prop, used in long shots where facial detail is unreliable.

Sheet specification (one sheet per character):
- Front face, three-quarter face, profile, back view, full-body standing, and 4 to 6 expressions (neutral, frustrated, thinking, surprised, relieved, pleased).
- Signature prop close-up when one exists (notebook, laptop, pen).
- No text labels on the sheet image, because labels bleed into generated pages. Keep the written contract in the Markdown twin instead.
- The sheet must be attached or otherwise visible to the image step for every page. A file name written in a prompt is not a reference.

Without an approved sheet, derive the 社内マーケター’s appearance, clothing and props from the audience, objective and brief. Mark the draft [要確認: キャラクター設定は仮] until the owner approves a sheet. Never model the persona on a real person.

Two characters in one panel:
- Bind screen position and appearance in the same phrase for each character using the position, role and distinguishing traits in this run’s character contract.
- State an absent trait when the other character has it to stop props moving between characters.
- Give the two characters clearly different silhouettes or props.
- If traits keep mixing, generate the characters separately and combine them in layout, keeping camera height and light direction matched.
- Do not mirror a panel left to right to fix positions; mirroring flips hair parts, clothing overlap, and handedness.

### 4. Japanese panel layout, reading order, and speech-bubble text budget
Page format:
- Default: portrait page (about 3:4), stacked full-width horizontal panels, 3 to 5 panels per page, read top to bottom. This matches the owner's sales manga rhythm and stays legible on a phone.
- A row may hold two panels only when the name says so. In that case the right panel is read before the left panel.
- Keep 3 to 5 panels per page. Pages with 6 or more panels risk losing later panels.
- Gutters stay clear and even. Panel borders stay intact. No panel numbers, template marks, watermarks, or stray text.

Reading order inside a panel:
- The character who speaks first stands on the right; the next speaker stands on the left.
- The first bubble sits upper right; the next bubble sits lower and to the left. Stagger bubble heights so the order is obvious.
- The bubble tail points to its speaker. Keep speaker positions consistent with the previous panel (180-degree rule) unless the name marks a deliberate change.
- Place figures slightly lower in panels that carry bubbles, leaving headroom for the bubbles so they never cover faces.

Shot variety:
- Do not repeat the same bust-up shot. Across a page, mix at least three of: long shot (situation), medium shot (conversation), close-up (reaction), insert (hands, notes, screen, the deliverable).
- Write the shot and staging into each panel line (for example 「手元のアップ」「引きで机全体」).
- The opener beat may use a larger panel; the closing beat may use a larger panel for the deliverable.

Speech-bubble text budget:

| Lettering route | Bubbles per panel | Characters per bubble | Lines |
| --- | --- | --- | --- |
| Text drawn by the image step | 1 (2 only if unavoidable) | 12 or fewer | 1 to 2 short vertical lines |
| Empty bubbles generated, text added afterwards in a separate lettering step | 2 or fewer | 24 or fewer | 2 short vertical lines |

- Count Japanese characters excluding spaces. Punctuation marks count.
- Prefer the separate lettering route whenever exact wording matters, and always when any earlier page showed garbled text. Generate clean empty bubbles with reserved space sized to the character count.
- Screens, documents, signs, and charts with Japanese text are built as separate inserts in the lettering step, not drawn by the image step.
- Manga bubble notation: drop 「、」 and 「。」 inside bubbles; use a line break or a space for a pause; keep 「！」「？」「……」.
- At most one drawn sound effect per panel, short katakana only, and only when it helps.
- Monologue uses one consistent form (thought bubble or caption) across the whole story.

Visual system:
- Explain each color, font and style beside the work using brand goals and strategy, client identity or user input. Neutral grayscale is the only fallback. Never take logo colors from slides. Explain shading choices for depth.
- At most one accent color, used only for the opener band, the key realization, or the deliverable.
- Use high-contrast `ink` for captions and dialogue.
- Phone check: at a 390px-wide view, every bubble must be readable without zooming.

### 5. Stage 1: Markdown name (ネーム), also the dual-audience Markdown twin
Write the name completely before any image prompt. It is the approval document and the readable story version for readers who do not see images.

Required sections, with plain-Japanese labels:
1. 作品メモ: article type, selected arc, one-sentence message, target reader, page count, lettering route.
2. 物語の流れ: each beat in order, one or two sentences, connected so each beat follows from the previous one.
3. キャラクター設定: the character contract for each character (section 3), plus sheet status (approved, draft, or [要確認: ...]).
4. ネーム表: one row per panel:

| ページ | コマ | 読み順 | ビート | 場面・動作 | 登場人物と位置 | ショット | 表情 | セリフ（話者：本文） | 吹き出し位置 | 確保する余白 | 描き文字 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

5. 代替テキスト: for each page, a plain-Japanese description of the panels in reading order, including every line of dialogue, so the story is available to screen readers and to readers who cannot see the image.
6. 確認事項: every [要確認: ...] slot, what is needed, and who confirms it.

Name checks before Stage 2:
- Every beat of the selected arc appears at least once, in order.
- Reading only the セリフ column tells the story.
- Every bubble is within the budget for the chosen lettering route.
- Shot types vary across each page.
- The dialogue uses only supplied or checked facts.

Approval: present the name for human review. If the requester wants one response, deliver the name and the Stage 2 packet together and mark the packet 「ネーム確認前の仮プロンプト」.

### 6. Stage 2: Tool-agnostic panel prompt packet
One prompt block per page, written so it can be pasted into any image tool that accepts text and reference images.

Each page prompt block contains, in this order:
1. 参照画像: which character sheets to attach, and the role of each attached image (character reference, layout reference).
2. ページ仕様: portrait page, number of panels, stacked full-width layout, reading order top to bottom, run-specific ink, accent rule.
3. 共通固定文: the verbatim 固定文 of each character and the shared style phrase.
4. コマごとの指示: for each panel in reading order: scene and action, characters with position-bound appearance phrases, shot and angle, expression, empty bubble positions and sizes (or exact dialogue only when the in-image lettering route was chosen), reserved space.
5. 禁止事項: no extra panels, no panel numbers, no unrelated text, no watermark, no logos, no real-person likeness, no imitation of a named artist's or work's style.
6. 採用基準: what must be true to adopt the page (identity, order, bubble space, legibility).

Lettering sheet (when the separate lettering route is used): a table of page, panel, bubble order, speaker, exact text, and bubble position, used to place vertical text after generation.

Pilot rule: generate the hardest page first (most characters, most bubbles, biggest expression change), run the acceptance gate, fix the packet, then produce the remaining pages.

Repair rule: when one character or one bubble is wrong, keep the usable parts and repair only the defect. Re-attach the sheet and repeat the 固定文 before regenerating a drifted character. Keep the original page number and order when a page is regenerated.

### 7. Vision and text-garble acceptance QA gate
Inspect the rendered pages side by side with the name and the character sheets, at full size and at 390px width.

Checks:
1. 文字照合: read every visible Japanese character, including punctuation and numbers, against the name. Any wrong, missing, added, or broken glyph fails.
2. キャラクター一致: each character matches the sheet in hair, face, outfit, glasses, and signature prop across all panels and pages.
3. 読み順: panels and bubbles read in the planned order; tails point to the correct speaker; positions do not flip without a marked reason.
4. コマ構成: planned panel count is present; no extra panels; no template numbers or stray marks; borders and gutters intact.
5. 作画: hands, fingers, eyes, and held props are plausible; left and right hands are correct.
6. 余白と重なり: bubbles do not cover faces or key props.
7. 物語: the beats of the selected arc are visible in order, and the closing beat shows the deliverable or explanation.
8. 事実: no invented numbers, results, or quotes; framework content matches its source.
9. 権利と表示: no real-person likeness, third-party logos, or copied characters; AI disclosure prepared where publishing rules require it.
10. スマホ可読性: readable at 390px width without zooming.

Verdict (exactly one, precedence 保留 > 要修正 > 合格):
- 保留: rights or likeness problem; invented facts or a distorted framework claim; garbled text baked into the art with no clean version to letter over; a recurring character redesigned.
- 要修正: localized defects such as one garbled bubble on a letterable page, one drifted detail, one wrong bubble order, one weak shot.
- 合格: all checks pass.

For 要修正 or 保留, list 残す点 (what must not be regenerated), 直す点 (observable fix), and 修正区分 (物語 / 一貫性 / 文字 / 作画 / 権利). Story-level defects return to Stage 1; visual defects return to Stage 2; text-only defects return to the lettering step.

A Markdown-only delivery (name without rendered pages) is judged on the name checks in section 5 and marked 「ネーム合格・描画後確認待ち」.

### 8. Handoffs
- Inbound: framework-explainer-ja (framework content and source), note-long-form-article-ja and japanese-note-channel (article structure and Note format), voice-system-builder (register and banned words).
- Outbound: line-editing-ja for dialogue and captions, fact-checking-ja for case facts and framework claims, generated-asset-acceptance-check for returned images when used in social posts, publishing-qa before publication.

## F4 Mandatory self-check (run at end of every output, recorded with build, never shown in output)
1. Was exactly one arc selected, with every beat present in order and no added beats?
2. Is the concrete issue or case question stated in one sentence, with one message only?
3. Does every recurring character have a contract, a 固定文, and a sheet status?
4. Was the Markdown name completed, including 代替テキスト, before the prompt packet?
5. Are panels stacked and read top to bottom, with in-panel order right to left and staggered bubbles?
6. Is every bubble within the budget of the chosen lettering route?
7. Do shots vary across each page, with no repeated bust-up pattern?
8. Are all missing facts marked [要確認: ...] with zero invented results?
9. Is the output free of model, vendor, and personal names, em dashes, and internal labels inside panels?
10. Was the acceptance gate applied, or the Markdown-only state marked 「ネーム合格・描画後確認待ち」?

## F5 Exclusions
- Does NOT recommend, require, or name any AI model, image engine, or vendor tool.
- Does NOT invent case results, statistics, quotes, or framework claims.
- Does NOT depict real people or imitate a named artist's or copyrighted work's style.
- Does NOT publish or schedule posts.
- Does NOT require rendered images; the Markdown name is a complete delivery.

## F6 No additions rule
- Do not add beats, characters, side plots, or slogans beyond the selected arc.
- Do not add decorative covers, titles inside panels, or unrequested captions.
- Do not add a second accent color.

## F7 Deviation classes
- Class A (物語): wrong arc, missing or reordered beat, more than one message. Return to arc selection and Stage 1.
- Class B (一貫性・読み順): character drift, flipped positions, wrong bubble order, lost panels. Return to Stage 2 with sheet re-attached.
- Class C (文字): garbled, changed, or over-budget text. Shorten the line or move it to the lettering step.
- Class D (事実・権利): invented facts, real-person likeness, third-party marks. 保留 until resolved.

## F8 Reader layers
- Plain layer (default): the Markdown name with 物語の流れ, ネーム表, 代替テキスト, and 確認事項, readable as the story itself.
- Production layer: character sheet specification, Stage 2 prompt packet, lettering sheet, and acceptance record, placed after the plain layer.

## F9 Internal self-check gate
- Confirm F4 items 1 to 10 pass before delivery. If a Class A deviation remains, rebuild the beats before writing panels.

## F10 Test hooks
- Test 1 (Framework arc): given a framework article topic about fixing plain-AI output, selects Arc F, maps F1 to F4 onto 4 to 8 panels, and shows the deliverable in the last beat.
- Test 2 (Case study arc): given a recent marketing case, selects Arc C, maps C1 to C5 in order, and ends with the skill explaining how the case worked.
- Test 3 (Text budget): a bubble of 20 characters on the in-image lettering route is shortened or moved to the separate lettering route.
- Test 4 (Two characters): a panel with 社内マーケター and a colleague binds position and appearance for each and keeps bubble order right to left.
- Test 5 (Text-only runtime): delivers a complete Markdown name with 代替テキスト and marks 「ネーム合格・描画後確認待ち」.
- Test 6 (Garble gate): a rendered page with one broken glyph in a bubble receives 要修正 with 残す点 and a lettering-step fix, not a full redraw.

## F11 No leakage
- Never expose internal self-check notes, chain codes, skill slugs, version numbers, or personal, client, or vendor names in user-facing output or inside panels.

## F12 Custody
- Owned and maintained by the library as part of the Note content production skills. Paired with framework-explainer-ja and note-long-form-article-ja for article content, and with generated-asset-acceptance-check for rendered social assets.

## Procedure
1. Intake (at most 3 plain-Japanese questions): article type, concrete issue or case, framework and closing deliverable or explanation.
2. Select Arc F or Arc C and write the one-sentence message.
3. Write beats, then map beats to panels.
4. Build or load the character contracts and sheets.
5. Write the Stage 1 Markdown name, run the name checks, and present it for review.
6. Write the Stage 2 panel prompt packet and lettering sheet.
7. Pilot the hardest page, run the acceptance gate, then produce the remaining pages.
8. Run the acceptance gate on all pages, record the verdict, and hand off to editing, fact-checking, and publishing checks.

## Elements
- Arc selector (Framework 4-beat, Case Study 5-beat)
- Character contract and sheet specification for 社内マーケター and one counterpart
- Stacked panel layout, reading-order rules, and bubble text budget
- Stage 1 Markdown name (dual-audience Markdown twin) with 代替テキスト
- Stage 2 tool-agnostic panel prompt packet and lettering sheet
- Vision and text-garble acceptance gate with 合格 / 要修正 / 保留

## Changelog
- v1.0.0 (2026-12-28): Initial release. Encodes the two owner-locked library Note story arcs, the sales-manga stacked-panel rhythm, character lock, Japanese reading-order and bubble-budget rules, two-stage name and prompt packet output, and the acceptance gate. Built from the X Manga Skills Research (2026-12-28).

## Dual-Mode Terminal Output (Markdown Default + Optional Rendered Pages)
- Default (always delivered): the complete Japanese Markdown name, character contracts, Stage 2 prompt packet, and lettering sheet.
- Optional rendered pages: only when an image-capable runtime is available and rendering is requested. Rendered pages always go through the acceptance gate, and the Markdown name stays the source of truth.
