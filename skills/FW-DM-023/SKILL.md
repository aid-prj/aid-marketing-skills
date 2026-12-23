# FW-DM-023 Skill v0.1.0: Rational Manager, the Kepner-Tregoe Rational Processes

## F1. Header block

- FW ID: FW-DM-023
- Framework: Rational Manager, the Kepner-Tregoe Rational Processes (Situation Appraisal, Problem Analysis, Decision Analysis, Potential Problem Analysis), Charles H. Kepner and Benjamin B. Tregoe, The Rational Manager (1965) and The New Rational Manager (1981), with Kepner-Tregoe, Inc.'s published process descriptions.
- Skill version: v0.1.3 (2026-12-20)
- Master: FW-DM-023 Master v1.0 (settled 2026-12-20), local master.md in this line's work folder; Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact sources: The New Rational Manager (Princeton Research Press, 1981; updated edition, ISBN 978-0-9715627-1-4), Foreword and Chapters One and Two verified first-hand from the excerpt hosted by Kepner-Tregoe, Inc.; Kepner-Tregoe, Inc.'s published PSDM process cards and method guide page for the step lists of all processes. Evidence labels: [A] the pinned sources; [C] an author's documented case; [I] interpretation; [P] named practitioner material; [AID] a local design choice of this skill line.
- Locators: printed book pages for Chapters One and Two; process card document marks (E/PDA40-HD101c to HD106d) for the cards.
- Chapters Three to Nine fine detail is HOLD as recorded in Master section 13.2. No numeric weighting scale for WANTs is used.
- Absent evidence is written "not supplied" in working notes and 「未確認」 inside reader outputs, never filled in.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。あてはまらない過程は飛ばさず、「該当なし」と理由を書く。

1. 状況の仕分け：抱えている心配ごとを1つずつに分け、それぞれについて、いまの影響と先への影響と期限から優先順位をつける。心配ごとごとに、次に使う過程（原因を探す、選び方を決める、計画を守る、のどれか、または様子を見る）と、担当する人を書く。解き方そのものはここでは書かない。
2. 原因を探す（起きているずれの原因がまだ分からない心配ごとだけ）：まず「何が（対象）、どうずれているか（ずれ）」を一文で書く。次に、対象・場所・時期・広がりの4つについて、「起きていること」と「起きていてもおかしくないのに起きていないこと」を並べて書く。そのうえで、起きていることだけにある違いと、その違いのまわりで起きた変化を書く。考えられる原因を挙げ、それぞれを並べた事実の全部と照らし合わせ、事実を説明できない原因は外す。残った原因のうち、いちばん少ない仮定で事実を説明できるものを「いちばん可能性の高い原因」とし、それが本当の原因かどうかを確かめる方法（仮定を確かめる、観察する、試す、直して様子を見る、のどれか）を書く。確かめるまでは「本当の原因」と書かない。原因がすでに分かっている心配ごとは、その旨を書いてこの項目は使わない。
3. 選び方を決める（選ぶ必要のある心配ごとだけ）：決めることの目的を一文で書く。条件を「絶対に必要なもの（満たさない案は外す）」と「あればよいもの（大事さに差をつけて比べる）」に分ける。案を挙げ、まず絶対に必要なものでふるいにかけ、残った案を「あればよいもの」で比べる。いちばんよい案については、うまくいかない危険を書く。最後に、選んだ案と、危険が受け入れられる理由、または危険のために別の案を選んだ場合はその理由を書く。
4. 計画を守る（決めた行動や計画がある心配ごとだけ）：守る計画を一文で書く。起きるかもしれない困りごとを挙げ、起きやすさと起きたときの大きさで優先順位をつける。優先の高いものから、起きる理由を考え、理由を抑える予防の手と、起きてしまったときの手と、その手を始める合図を書く。よい方向にずれる見込みがある場合は、困りごととは分けて書き、起きやすくする手と活かす手と合図を同じ形で書く。
5. 決めたことと次の一手：心配ごとごとに、決まったこと、まだ決まっていないこと（決める人と期限つき）、次にやることを書く。
6. 出典行：最後に次の行をそのまま置く。
出典：Charles H. Kepner、Benjamin B. Tregoe『The New Rational Manager』（Princeton Research Press、1981年。初版『The Rational Manager』1965年）と、Kepner-Tregoe, Inc.が公開するRational Processの説明による。四つのプロセスはSituation Appraisal、Problem Analysis、Decision Analysis、Potential Problem Analysisである。
<!-- END OUTPUT SPEC -->

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order ① まず3行 box, ② the framework output exactly as specified above, ③ plain-explanation block. The plain layers are a chartered explanatory layer of the AID template, not the Master's framework content, and they claim no more than ②. Limits: at most 2 numbers in ①, at most 3 in ③; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, process names, or other frameworks in ① and ③; the plain block's next steps are only observations, counts, checks, and confirmations the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 9 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- PrOACT (FW-DM-017): its fundamental versus means objectives split, consequences table, and no-scoring tradeoff rule are never imported. This skill's choice work keeps the MUST and WANT structure.
- Decision Quality (FW-DM-021): its quality elements and grading are never imported.
- 5 Whys, fishbone diagrams, 8D, and generic root cause checklists: never imported as method.
- Weighted scoring software, decision trees, expected value calculation, and any numeric weighting scale for WANTs: never used.
- Brainstorming rules, facilitation technique, and Kepner-Tregoe training or certification content beyond what Kepner-Tregoe, Inc. publishes: outside this skill.
- The IS / IS NOT table used alone as the whole method: explicitly not this skill.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Read the case facts. List the concerns, separate them, set priority by current impact, future impact, and time frame. Route each concern: unknown-cause deviation to cause finding, choice to the choice process, plan to the protection process, known-cause deviation straight to its corrective choice. Name an owner per concern. Solve nothing yet.
2. For each unknown-cause deviation: state the problem as object plus deviation against its should. Specify WHAT, WHERE, WHEN, EXTENT on both sides from facts or 未確認. Draw distinctions and changes. Generate possible causes from knowledge and experience or from the distinctions and changes. Test every cause against the whole specification and eliminate failures with the fact named. Take the fewest-assumptions survivor as most probable cause and name its confirmation method. Never call it the true cause before confirmation.
3. For each choice: state the purpose in one sentence. Divide objectives into MUSTs and WANTs, recording any classification the decider has not set as the decider's open point. Screen alternatives on MUSTs. Compare survivors on WANTs. Assess the best performer's risks. State the choice and how the risk was accepted or avoided.
4. For each plan: state it in one sentence. List potential problems with probability and seriousness marks. For the highest priorities, name likely causes, preventive actions, contingent actions, and triggers. Keep any potential opportunity in its own separate list with promoting and capitalizing actions and triggers.
5. Close with decisions, open points with owner and deadline, and next steps per concern. Build ① and ③ from ② only, under the limits in F3. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Situation Appraisal: separate the concerns, prioritise, route, assign; it produces priorities, not solutions. Problem Analysis: problem statement, IS / IS NOT specification in four dimensions, distinctions and changes, causes tested against the whole specification, most probable cause by fewest assumptions, confirmation before "true cause". Decision Analysis: purpose, MUSTs as pass or fail limits screened first, WANTs compared by relative importance, risks of the best alternative assessed before deciding. Potential Problem Analysis: plan stated, potential problems by probability and seriousness, likely causes, preventive actions, contingent actions and triggers. Potential Opportunity Analysis: the positive counterpart, kept in its own list.

## Conflicts register

- C-1: Chapters Three to Nine fine detail HOLD; Decision Analysis and Potential Problem Analysis are used at Chapter One definition level plus Kepner-Tregoe, Inc.'s published step lists, as the Master records.
- C-2: the small-business working limit of three concerns worked in depth per run is [AID], recorded in Master section 8.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.
- C-4: the book's four processes against the current published five: the Master keeps the book's four as the spine and records Potential Opportunity Analysis as the published counterpart inside the fourth pattern, never merged into Potential Problem Analysis.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-DM-023-muse-verdict-fix2.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.2) differs from the settled version it amends (v0.1.1, file skill-v0.1.1.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 3 (AID 2, of which 2 are [AID] labels; Japanese name 1). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-DM-023-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.3) differs from the version it reverts (v0.1.2, file skill-v0.1.2.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 3 (MRKTR 3, of which 2 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
