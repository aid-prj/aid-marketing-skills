---
name: story-spine
legacy_id: story-spine
version: "0.1.6"
description: "Build a short story from true facts in Kenn Adams's eight lines, each caused by the one before. Use for founder stories, customer stories and short videos."
---

# Story Spine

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
Skill slug: story-spine | Framework: Story Spine, the eight-sentence story exercise invented by Kenn Adams | Author credit: Kenn Adams, in the exact form of the credit line prescribed in the Master section 2 | Skill version: v0.1.6 | Master: story-spine Master v1.0 (settled 2026-12-20) | Master template of record: Framework Study Master v1.4
Basis, on the skill's face: SECONDARY, cross-checked. The basis is four published sources read first hand on 2026-12-20: the Houghton Mifflin Harcourt lesson "Create a Story Spine"; a WCMU Public Media interview in which Kenn Adams himself states the eight starters and the exercise's purpose; The Improv Archive's Story Spine record; and Improwiki's Story Spine record. Adams' book, How to Improvise a Full-Length Play: The Art of Spontaneous Theater (Allworth Press), is held only for its Preface and Introduction; its Story Spine chapter is a HOLD and no element of this skill rests on it. No element is presented as Adams' verbatim book words. Variant starters in circulation (Until one day for line 3, And ever since that day for line 8, and a Pixar course moral line) are recorded in the Master and are not substituted for Adams' own form.
Scope statement, on the skill's face: this skill produces only the Master's own output, a checked eight-line spine for one named story, specified at F3. It sorts the supplied facts, writes the eight lines, checks each middle line for causation, checks the resolution against the disruption and the closing state against the opening routine, and checks every line against the supplied facts. It does not write the finished article, post, or page built from the spine; it does not promise the story any effect; it never uses a customer's story without the agreement recorded in the case facts; it never imports another narrative framework. The plain explanation block at F8 is a chartered explanatory layer: it is not the Master's framework content, it presents nothing as the Master's content, and its next steps stay inside the Master's scope as fact recording, owner choices named as the owner's, and re-checks of the lines. There is no other addition layer in this skill.

## F2 Source pin and evidence discipline
Pin: SECONDARY basis as stated at F1, sources S1 to S4 as pinned in the Master section 0 and source-gate-v2.md. Evidence labels: [A] a pinned primary (none is claimed for the spine's text in this line), [C] a documented case in a source, [I] interpretation, [P] named practitioner or creator material (the Adams interview), [Local] local design choice. Every framework element in the Master is marked SECONDARY, [P], or [Local] on its face. Absent evidence is written "not supplied", in Japanese reader text as 書かれていない or わからない, never filled in. No effect size, success rate, or quality threshold for the spine is supplied by any pinned source, and no run states one; numbers in a run come only from the case facts.

## F3 MANDATORY OUTPUT RULES (verbatim from the Master, section 2)
BEGIN OUTPUT SPEC
出力は次の順序と項目で構成する。

1. 対象行：物語の名前、誰の物語か（自社・ブランドか、顧客・担当者か）、使う場所、決める人の名前、適用を始める日。
2. 決めること：この物語で伝える変化を一文で書く。やらないことも同じ行に書く。
3. 素材の確認：材料として渡された事実を、主人公と舞台、毎日の状態、変化のきっかけ、起きたことの順、終わり方、今の状態に分けて書く。材料にないものは、材料にないと書き、作らない。
4. 背骨の8行：次の決まった書き出しで、1行につき1文で書く。1行目「あるところに」、2行目「毎日」、3行目「ところが、ある日」、4行目から6行目「そのため」、7行目「ついに」、8行目「それ以来」。書き出しの英語原形は、Kenn Adamsの型のとおり Once upon a time / Every day / But one day / Because of that（3回）/ Until finally / And ever since then とし、日本語の書き出しはその訳として使う。3つの「そのため」は、それぞれ直前の行の結果として起きたことだけを書く。
5. 因果のつながりの確認：4行目から6行目のそれぞれについて、直前の行が原因になっているかを「つながっている」か「つながっていない」で書き、つながっていない行は、材料の範囲で直すか、直せない理由を書く。偶然に起きた出来事を「そのため」の行に置かない。
6. 始まりと終わりの対応：3行目のきっかけが7行目で解けているか、8行目の今の状態が2行目の毎日の状態とどう違うかを書く。違いが書けない場合は、その旨を書き、物語として未完成とする。
7. 事実の確認：8行のそれぞれが、材料の事実に基づくかを確認し、材料にない内容が混じった行があれば、その行と内容を挙げる。材料にない内容は、背骨の8行とは分けて内部の作業記録に残す場合だけ認める。
8. やらないこと：この型で扱わないものを名前で挙げる（例：長い文章や投稿そのものの執筆、物語の効果の約束、許可のないお客さんの物語の使用、別の物語の型の持ち込み）。
9. 出典行：最後に次の行をそのまま置く。
出典：Kenn Adams「Story Spine（ストーリー・スパイン）」（『How to Improvise a Full-Length Play: The Art of Spontaneous Theater』Allworth Press 所収）。8文の型はKenn Adamsが作ったものである。
END OUTPUT SPEC
The nine items are produced in that order inside the framework output, and the credit line is the framework output's last element, character exact.

## F4 Mandatory self check list (verbatim from the Master, section 13.1; run at the end of every output, recorded with the build, never shown in an output)
1. 書き出しが決まった8つの順序どおりで、1行につき1文になっているか。
2. 1行目に主人公と舞台が、2行目に毎日の状態が、材料の事実から書けているか。材料にないものは、材料にないと書けているか。
3. 3行目のきっかけが、1つだけの具体的な出来事になっているか。2つの出来事を混ぜていないか。
4. 4行目から6行目のそれぞれが、直前の行の結果として起きたことになっているか。偶然や、ただ次に起きたことを「そのため」の行に置いていないか。
5. 7行目が、3行目のきっかけで起きた問題を解いているか。別の問題の解決でごまかしていないか。
6. 8行目の今の状態が、2行目とどう違うかが書けているか。違いが書けない場合は、未完成と書けているか。
7. 8行のすべてが材料の事実に基づいているか。作った事実（日付、人数、結果、気持ち）が混じっていないか。
8. やらないことが名前で挙がっているか。ピクサーを型の作者として書いていないか。
9. 出典行が指定どおりに最後に置けているか。
Each item is answered yes or no against the finished output. Any no holds the output: fix the run in the same pass or state the hold plainly in the build record. The list, its items, and its answers never appear in a reader facing output.

## F5 Exclusions (named, from the Master section 13.3)
StoryBrand (Donald Miller) and its BrandScript; the Hero's Journey (Joseph Campbell, Christopher Vogler) and any mapping of its stages onto the eight lines; three-act structure as an output form; the Pixar course moral line as a required ninth line; Emma Coats' other storytelling rules; finished copywriting of any kind (articles, posts, scripts, sales pages); effect claims of any kind; a customer's story without the agreement recorded in the case facts; Pixar credited as the framework's author.

## F6 No additions rule
The skill produces only the output specified at F3, in the reader layers of F8. No extra sections, no hand offs, no tactic or execution brief in front of or instead of the framework's own output. In particular, no output writes the finished longer piece, grades the story's quality beyond the spine's own checks, or promises that the story will win customers or inquiries.

## F7 Deviation classes (checked on every build and every output)
D1 to D21 as listed in the prevention pack, carried in full in the build record for this lane. Line specific weight: D9 binds on the F5 exclusions (importing StoryBrand or Hero's Journey elements, or the Pixar moral line as a requirement); D11 binds on the nine F3 items in order, in particular the causal check and the opening and closing correspondence; D17 binds on any spine declared finished with a broken Because line, an unmatched resolution, or an unchanged closing state; D19 binds on invented facts (dates, counts, customers, feelings, results) presented as supplied; D10 binds on the F3 fields exactly as specified, with no custom grid replacing them.

## F8 Reader layers (fixed shape, Master sections 15 and 16)
Order: ① the 3-line box (まず3行) first; ② the full framework output, unchanged in substance, ending with the prescribed credit line; ③ the plain-explanation block last.
① The 3-line box: three lines only; the decision first; what not to do stated early (do not dress a chronology up as a story; do not invent facts to smooth the arc); at most 2 numbers.
② The framework output: the nine F3 items in order, then the credit line character exact as the last element.
③ The plain-explanation block: fixed form, 結論, なぜ, 次にやること (up to 3, this week), スタッフへの伝え方, plus the reader's likely worry answered. It is explanatory and is not the Master's framework content. It adds no claim the framework output does not make, upgrades no uncertainty, adds no fact, number, cause, or promised outcome, and contains no masked name or placeholder. Hard terms are explained in the sentence where they first appear: 背骨 (ストーリー・スパイン) is 物語の骨組みを8文で書く型 at first use; 因果 is 前の出来事が原因で次の出来事が起きるつながり; きっかけ is いつもの状態が変わった出来事. Where the framework output leaves a slot 【要確認】 or a spine unfinished, the plain layer carries the same openness in plain words.

## F9 Internal self check gate
Before any output goes to judging, it is checked against F3, F4, F5, F6, and F8, and against the shape gate S1 to S5, and the result is recorded with the build. A failed or unrun gate never reaches a judge. The gate record is kept with the build, never printed inside an output.
- Terminal PNG image gate: the filled framework template has been rendered as a PNG image file, the file exists, and it has been visually verified against the filled framework content (readable text, no clipping or overlap, white background, #111111 text, single #C62128 red accent). If the PNG cannot be produced and verified, stop and report BLOCKED/INCOMPLETE.

## F10 Test hooks
The Master section 14 fidelity test pack runs against this skill unchanged. The pack itself is never copied into this skill.

## F11 No leakage
Internal tags, element and edge IDs, self-check item numbers, rule numbers, gate language, and builder commentary never appear in reader facing output.

## F12 Custody
Every change is a new version saved as a new file beside the old; a new version is never shorter than the version it replaces.

## Procedure (Master section 7 order)
Sort the supplied facts into the six slots (character and setting; ordinary state; disruption; consequences in order; resolution; present state); mark every empty slot 【要確認】 and name what the owner must supply. Write lines 1 and 2 from the facts, one sentence each, with the prescribed starters in their Japanese form (the English originals are named in the output specification). Write line 3 as the one specific disruption; where the facts hold several candidate events, the owner chooses which story is being told and the skill never merges two disruptions into one line. Build the chain by asking, for each supplied consequence, what caused it; a consequence enters a Because line only when its cause is the line directly before it, and an event that merely followed is listed in the causal check as not connected, with the reason. Write line 7 as the event that settled the disruption and check it against line 3 before writing line 8. Write line 8 as the present ordinary state and state how it differs from line 2; no statable difference means the spine is recorded as unfinished. Run the fact check line by line; unsupported content leaves the lines and enters the 【要確認】 list. Branches: the owner prefers an ending the facts do not support, the output writes the factual ending and records the preferred one as 【要確認】; the material has no disruption, the output says it is not yet a story and returns the slot list instead of forcing one.
---

## Version note (2026-12-27)
- v0.1.3 (2026-12-27): wired to the 249-framework slide template (3 slides) and enforced the hard PNG image terminal gate (text-only and table-only endings forbidden; BLOCKED/INCOMPLETE if PNG cannot be rendered and visually verified); added terminal PNG gate check to self-check.

## Terminal output: Filled framework slide image (PNG hard gate) / 最終出力：フレームワーク画像（PNG必須ゲート）

**HARD TERMINAL GATE (REQUIRED / 完了条件・必須ゲート):**
A run of `story-spine` is **NOT complete** until the filled framework template below has been rendered as a `PNG` image file, the file exists, and it has been visually inspected and verified against the filled framework content. Text-only or table-only endings are **explicitly forbidden** (テキストや表だけの出力で完了とすることは禁止する). If the environment cannot generate and visually verify the `PNG` image file, stop immediately and report **`BLOCKED/INCOMPLETE`** with the exact technical blocker.

- **Run-on:** a missing picture does not stop the run. Deliver the full text and say the picture is missing.

**Designed template specification (249-framework slide library):**
- **Framework:** Story Spine / ストーリー・スパイン
- **Subject:** What to say
- **Core question:** How do we tell our story, line by line?
- **Template slide count:** 3
- **Visual layout and drawing structure:** eight lines down a spine, heavy arrows for cause, two brackets that tie 3 to 7 and 2 to 8

**Visual rendering and verification rules:**
1. Render the filled template matching the layout structure above as a clean, high-resolution `PNG` image file (if the template spans multiple slides, render the primary summary slide or a clean multi-panel/multi-slide PNG set covering every filled element).
2. Follow visual hierarchy: clean white background (`#FFFFFF`), near-black primary text (`#111111`), and a single red accent (`#C62128`) reserved strictly for the core answer or key finding.
3. Ensure Japanese-capable font rendering when outputting in Japanese, with zero clipped text, zero overlapping boxes, and full fidelity to the filled framework content (mark unconfirmed points clearly rather than inventing facts).
4. Visually inspect the generated `PNG` before finalizing. Do not report the run complete until the `PNG` file exists and passes inspection.

## Delivered-Sheet Gate (2026-12-27 Standing Override)

This dated gate overrides any conflicting legacy lines above for delivered framework sheets while leaving internal working-record and Master-evidence rules intact.

1. **Condition 1 (No Internal Jargon / F11 No-Leakage / Outsider Cold-Read):** Never leak internal project terms, skill IDs, Master record codes, prompt mechanics, evidence tags (`[A]`, `[P]`, `[Local]`, `HOLD`), or internal workflow jargon onto a delivered framework sheet. Every heading, label, and entry on the delivered sheet must pass an outsider cold-read in plain client language.
2. **Condition 4 (No Disclaimers or Knowledge-State Marks on Delivered Sheets):** Never place `（案）`, `（仮説）`, `未確認`, `未判定`, `Not assessed`, `not checked`, knowledge-state labels, confidence badges, or caveat footnotes anywhere on a delivered framework sheet. All knowledge-state and evidence marks stay in internal working records only. Never stamp `未確認` on a delivered sheet. Where a delivered sheet uses a plan's working value, the internal working record still records that the value is not established.
3. **Condition 5 (No Clutter) and Bare-Label / No-Added-Gloss Gate:** Keep the delivered framework sheet strictly to the framework's own published elements and credits. QA compares every delivered sheet against the published original framework, never against the brief. Never add parenthetical glosses or non-original paraphrase labels to headings or fields on a delivered sheet; carry only the published original's bare labels, and hold unverified original labels open for referral rather than inventing glosses.
4. **Palette Lock (2026-12-27 Standing Ruling):** Every delivered framework sheet uses `#111111` (foreground), `#C62128` (accent, reserved strictly for the core answer or key finding), and `#FFFFFF` (ground), with no split by surface.

## Intended or in-progress arcs and paired spines (v0.1.5)

These rules extend the procedure for arcs that are not yet completed past events, and for one brand that needs two spines. They add no new output item to F3 and never relax the rule that no fact is invented.

1. Intended or in-progress transformation arc: when the story describes a change that is planned, under way, or hoped for (a customer's future transformation, a build-in-public journey still in progress, a launch not yet finished), the run first separates the supplied material into two kinds: verified past results (events and states that the case facts record as having happened) and intended outcomes (changes the plan, the owner, or the brief says should happen). Lines 1 to 3 and every Because line may use verified past results. A line that rests on an intended outcome is written in the language of intention or plan (for example 「〜を目指す」「〜する計画である」), never as a completed result, and the fact check (F3 item 7) states for that line that it is the intended change, not a recorded result. Line 8 of an in-progress arc states the present state as it is recorded now, and names the intended future state separately as intended. An intended outcome is never upgraded into a verified result, and a verified result is never downgraded into a mere intention.
2. Where the facts hold no disruption yet because the change has not happened, the run does not force a past-tense story. It writes the spine from the recorded starting state and the planned steps, marks the arc as intended or in progress in the internal working record, and returns the slot list of what would have to happen for the arc to become a recorded story.
3. Paired spines: when one brand needs both a customer arc (the customer's change) and a brand or movement arc (the brand's or project's own change), the run builds two separate eight-line spines, each with its own subject line, its own causal check, its own opening and closing correspondence, and its own fact check. The two spines are never merged into one set of eight lines, and a line from one spine never serves as the cause of a line in the other.
4. Joining paired spines: after both spines pass their own checks, the run may add one short joining note that states where the two arcs meet (for example the brand's disruption that makes the customer's change possible), using only content already present in the two spines. The joining note is placed after both spines and before the credit line, and it adds no new fact.
5. Subject wording: the subject of each spine is named in corporate and brand terms, as 自社・ブランド or 顧客・担当者, or by the specific organisation, brand, project, movement, customer, or person the case facts name.

## Evidence-state boundary (v0.1.5)

This section fixes which rule wins when the evidence-state and marker requirements above meet the Delivered-Sheet Gate.

1. Internal working record: every evidence label from F2, every empty slot, every unsupported line, every preferred but unsupported ending, every unfinished-spine judgement, and every intended-versus-verified distinction is recorded in full in the internal working record and the build record, together with the F4 self-check answers and the F9 gate result. Markers such as 【要確認】 belong only to this internal record.
2. Delivered sheet: the delivered spine, the 3-line box, the plain-explanation block and the rendered slide image carry no evidence labels, bracketed markers, 【要確認】, 「材料なし」, knowledge-state labels, confidence badges or caveat footnotes. Where the material does not supply a slot, the delivered sheet does not invent content and does not stamp a mark; it states in ordinary prose what the story still needs, or, when the material has no disruption, says in plain words that the material is not yet a story and shows the slot list.
3. Plain layer: where F8 says the plain layer carries the same openness as a marked slot, the plain layer does so in plain words that describe what is still missing, without copying any marker onto the delivered sheet.
4. Precedence: for any delivered sheet, the Delivered-Sheet Gate and this boundary govern the visible text; the evidence-state and marker rules above govern the internal working record. Neither rule is deleted, and the two never apply to the same surface.

## Version note (2026-12-28)
- v0.1.5 (2026-12-28): synced the F1 header version with the frontmatter; repaired the broken Japanese sentences in F3 item 3, F3 item 7 and F4 item 2 where the missing-material marker had been lost; replaced the shop wording in F3 item 1 with 自社・ブランドか、顧客・担当者か; added handling for intended or in-progress transformation arcs that separates verified past results from intended outcomes; added rules for paired spines (customer arc and brand or movement arc) and their joining note; added the evidence-state boundary that keeps evidence labels and markers in the internal working record and delivered sheets free of knowledge-state marks; replaced the legacy framework ID on the skill's face with the canonical slug story-spine.
