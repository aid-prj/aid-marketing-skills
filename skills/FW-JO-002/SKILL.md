# FW-JO-002 Skill v0.1.4: The Consumer Decision Journey

## F1. Header block

- FW ID: FW-JO-002
- Framework: The Consumer Decision Journey, Court, Elzinga, Mulder and Vetvik, McKinsey Quarterly 2009. Basis: PRIMARY (the publisher's own PDF of the 2009 article, fetched in full and verified 2026-12-21; see Master v1.1 and primary-fetch-record-2026-12-21.md).
- Skill version: v0.1.4 (2026-12-21)
- Master: FW-JO-002 Master v1.1 (v1.0 settled 2026-12-20; basis amendment 2026-12-21), local master-v1.1.md in this line's work folder; Master Doc ID recorded at upload in the build record.

## F2. Source pin

- Exact source: Court, Elzinga, Mulder and Vetvik, The consumer decision journey, McKinsey Quarterly 2009 No. 3, held as the publisher's own PDF (printed pages 2 to 11), fetched in full 2026-12-21 and verified against the line's secondary record on every element (primary-fetch-record-2026-12-21.md; Master v1.1 comparison register). Evidence labels: [A] the pinned source record; [C] an author's documented case; [I] interpretation; [P] named practitioner material; [AID] a local design choice of this skill line. Framework elements are primary-verified paraphrase; the skill does not present paraphrase as the article's verbatim text.
- Locators: the held article as printed in the publisher PDF, McKinsey Quarterly 2009 Number 3, printed pages 2 to 11; governing Master v1.1 sections 2 to 4 and the v1.1 comparison register.
- Absent evidence is written "not supplied" in working notes and 「未確認」 inside reader outputs, never filled in.
- Author-side flag: the 2010 Edelman restatement in the record is author-side, not independent; it is never the sole support for an element, and its wording is never merged into the 2009 phase list.

## F3. MANDATORY OUTPUT RULES (verbatim from the Master, section 2)

<!-- BEGIN OUTPUT SPEC -->
出力は次の順序と項目で構成する。

1. 対象行：店・会社、商品・サービス、お客さんが買う場面を書く。
2. 決めること：今回の買い物で、いちばんの勝負どころはどの段階か（最初の候補、比べている途中、買う瞬間、買った後のどれか）を一文で書く。やらないことも同じ行に書く。
3. きっかけ：買い物が始まるきっかけを、材料にあるものだけ書く。材料にないものは「未確認」と書く。
4. 最初の候補（initial consideration）：お客さんが最初に思い出す顔ぶれを書く。自社がその中に入っているか、入っていないかを、材料の事実で書く。入っていない場合は、その根拠を書く。最初の候補に入ったブランドは、入らなかったブランドより最終的に買われやすい（最大で約3倍）ことを、この場面に当てはめて書く。数字は材料にある場合だけ使う。
5. 比べている途中（active evaluation）：お客さんが候補を増やしたり減らしたりする様子を書く。誰の声や情報で比べているか（口コミ、ネットの評判、店での体験など、材料にあるもの）を書く。この段階では候補が増えることもあること、後から入ったブランドが先の候補を押し出すこともあることを、この場面に当てはめて書く。
6. 買う瞬間（closure）：お客さんが最終的に1つを選ぶ場面を書く。材料にない購入条件や価格は作らない。
7. 買った後（postpurchase）：買った後の体験と、次の買い物へのつながりを書く。体験が材料にない場合は「未確認」と書き、確かめる手順を置く。
8. リピートの輪（loyalty loop）の判定：買った後の体験が強い結びつきになっている場合は、次の買い物で最初の候補と比較を飛ばして買う輪に入る、と書く。判定は「輪に入っている」「惰性で続いているだけの可能性がある」「まだ分からない」の3つから選び、根拠を材料の事実で書く。
9. 固定客の2つの型の判定：進んで選び、人にも勧める固定客（active loyalists）か、なんとなく続いているだけで、他社に理由を示されれば移る固定客（passive loyalists）か、材料の事実で判定する。両方が混ざる場合は分けて書く。材料がなければ「未確認」と書く。
10. やらないこと：この枠組みで見て、今回やらないことを名前で挙げ、理由を一言添える。特に、勝負どころでない段階への投資と、惰性の固定客を強い結びつきとみなす読み違いを、該当する場合はここで止める。
11. 出典行：最後に次の行をそのまま置く。
出典：Court、Elzinga、Mulder、Vetvik「The consumer decision journey」McKinsey Quarterly、2009年。
<!-- END OUTPUT SPEC -->

Reader layers (Master sections 15 and 16, additions only, never replacing the rules above): every output is presented in the order ① まず3行 box, ② the framework output exactly as specified above, ③ plain-explanation block. The plain layers are a chartered explanatory layer of the AID template, not the Master's framework content, and they claim no more than ②. Limits: at most 2 numbers in ①, at most 3 in ③; at most 3 jargon terms, each explained in the same sentence at first use; no evidence tags, rule numbers, or other frameworks in ① and ③; the plain block's next steps are only observations, counts, and checks the framework output itself calls for, or a decision named as the owner's own open decision with later steps gated on it.

## F4. Runtime self-check

The Master's runtime self-check list (Master section 13.1, 9 items) is run at the end of every output run, item for item, in the Master's order. Its result is recorded with the build records. The self-check, its items, and its answers are never reproduced in any reader-facing output (prevention pack section G, S5, and the F4 amendment of 2026-12-20).

## F5. Exclusions (named, from Master section 13.3)

- The traditional funnel as the output's shape or method: the superseded model; never used as the framework.
- Edelman and Singer 2015 update material: journey design capabilities (automation, proactive personalisation, contextual interaction, journey innovation) and the compress-or-eliminate-by-design programme: never presented as 2009 content.
- The 2010 enjoy, advocate, bond sequence as 2009 phase names: never merged into the phase list.
- Media planning, channel tactics, and budget allocation frameworks of any kind: outside the model's job, never produced.
- Customer journey mapping as a touchpoint inventory exercise, personas, and empathy maps: never imported or named as method.
- SlideShare, Scribd, and Studypool copies as sources: excluded on lawfulness grounds, never used.

## F6. No additions rule

The skill produces only the output in F3, in the reader-layer order F3 states. No extra sections, no hand-offs, no tactic or execution brief in front of or behind the framework output. The plain-explanation block is the one chartered addition, bounded as F3 states.

## Procedure (how a run is worked)

1. Read the case facts. List, phase by phase, only what the facts support; mark every unsupported phase as a gap to be written unconfirmed.
2. Identify the trigger from the facts; if none is supported, the output writes it unconfirmed and places an observation step.
3. Map the initial consideration set on case facts: who is first recalled, and whether this business is in it. Never assume entry or exclusion.
4. Map active evaluation: additions, subtractions, and the consumer-driven touch points the facts support (reviews, word of mouth, store experience). Apply the expansion and interruption rule to this case.
5. State closure on the facts only. State postpurchase on the facts only, or unconfirmed with a checking step.
6. Judge the loyalty loop from the 3 named options, then judge active against passive loyalty separately. Repeat purchase alone never settles either judgment.
7. Decide the one battleground phase from the phase map (earlier phase first where two compete), write the exclusions by name, add the credit line exactly as F3 prescribes.
8. Build ① and ③ from ② only, under the limits in F3. Run the F4 self-check and record it with the build. Run the shape check S1 to S5 and record it per case.

## Elements (working summary; the Master governs)

Trigger: the starting event, outside the four phases. Initial consideration: the small first-recalled set, formed from accumulated impressions and recent touch points, carrying an up to three times purchase likelihood advantage. Active evaluation: adding and subtracting brands while researching, dominated by consumer-driven touch points. Closure: the moment one brand is selected. Postpurchase: experiencing the brand, with ongoing exposure, building expectations for the next decision. Loyalty loop: the shortcut that skips initial consideration and active evaluation on the next purchase when the bond is strong. Active loyalists: stick and recommend. Passive loyalists: stay from laziness or confusion and can be won by a competitor who gives them a reason to switch.

## Conflicts register

- C-1: RESOLVED 2026-12-21. The primary is held (publisher PDF, fetched in full and verified; primary-fetch-record-2026-12-21.md). The skill rests on the primary from v0.1.2; paraphrase is still never presented as verbatim 2009 wording.
- C-2: RESOLVED 2026-12-21 against the primary: the 60 percent postpurchase research figure (facial skin care) stands in the 2009 article itself (printed page 7). It is still not used by this skill's output specification.
- C-3: independent extraction of the Master's edges is NOT RUN; the Master is a single-extraction record.
- C-4: CLOSED 2026-12-21, superseded by the direct comparison against the held primary (Master v1.1 comparison register), a stronger check than the owed republication fetch. No record change beyond the basis upgrade and the D5 correction resulted.

## Changelog

- v0.1.0 (2026-12-20): first build against Master v1.0. F3 spliced from the Master's section 2 block and character-compared at Gate 1 (record in gate-record.md).

- v0.1.2 (2026-12-21, value fix lane 2): built against Master v1.1. Basis upgraded from SECONDARY to PRIMARY (publisher PDF held and verified); F3 item 11 credit line follows Master v1.1 section 2 and no longer carries the SECONDARY sentence; F1, F2 and the conflicts register updated to the held primary. No output item, self-check, or exclusion is changed. Fidelity verdict: work/judging/FW-JO-002-muse-verdict-fix-value.md.

Fix note (2026-12-21, pair-agreement audit): the reader order statement in this skill is restated to the governing order, ① box, ② full framework output, ③ plain block, following the Master's governing reader order (Master master.md). The previous version (skill.md) is unchanged; this file is the corrected version. No other content is changed. Re-check verdict: work/judging/FW-JO-002-muse-verdict-fix1.md.

## Amendment 2026-12-21 (name amendment: AID to MRKTR)

This version (v0.1.3) differs from the settled version it amends (v0.1.2, file skill-v0.1.2.md) only by the queue-wide name amendment of 2026-12-21 and the version bump that records it. The full amendment record is mrktr-name-amendment-2026-12-21.md in the fidelity queue. The project this skill belongs to was named AID when the line was built and judged; the owner renamed the project to MRKTR on 2026-12-21, and the Japanese name みんなのマーケター was dropped the same day. Under the amendment, AID becomes MRKTR wherever it names the project in this text (the [AID] evidence label, which names this line's own design layer, included), the dropped Japanese name is removed wherever it stood as the project name, and the plain layer label that carried the dropped name now reads MRKTR. Framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; one protected exception is the source title "AID Skills Map", which keeps naming the held document it cites. Name tokens replaced in this file: 2 (AID 1, of which 1 are [AID] labels; Japanese name 1). The judged and fixed versions in this folder are preserved untouched and their fidelity verdicts stand; this version carries a name-only re-check addendum verdict at work/judging/FW-JO-002-amendment-verdict.md.

---

## Amendment 2026-12-21 (credit revert: MRKTR to AID)

This version (v0.1.4) differs from the version it reverts (v0.1.3, file skill-v0.1.3.md) only by the credit revert of 2026-12-21 and the version bump that records it. The full record is aid-credit-revert-2026-12-21.md in the fidelity queue. The owner settled the structure on 2026-12-21: the project is AID, and MRKTR is the name of the flagship front door skill inside the project; he ruled the same day that credit lines say AID. Under the revert, MRKTR becomes AID wherever it names the project in this text (the [MRKTR] evidence label, which names this line's own design layer, included). The flagship skill's own name, framework content, framework names, authors' names, book titles, quoted source text, source citations and file paths are unchanged; the protected source title "AID Skills Map" is likewise unchanged. The dropped Japanese name is not restored; where the pre-amendment text carried it as the project name, the text now reads AID. Name tokens replaced in this file: 2 (MRKTR 2, of which 1 are [MRKTR] labels). The amendment note above and all judged and fixed versions in this folder are preserved untouched, and their fidelity verdicts stand.
