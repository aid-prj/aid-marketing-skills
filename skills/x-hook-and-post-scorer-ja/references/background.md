## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `charlie947/social-media-skills` (`hook-generator` and `post-scorer`, MIT License): 6 distinct hook variations per topic, structured multi-dimension post scoring, and explicit separation of historical performance data vs. editorial-only fallback.
  2. `japanese-x-channel` (shared skill library): Japanese B2B X format rules, self-reply structure, and no-bare-link placement discipline.
  3. `social-hook-test` and `social-native-post-and-caption-writing` (shared skill library): first-line stop-scroll clarity and native feed rhythm.
  4. `line-editing-ja` and `publishing-qa` (shared skill library): Japanese sentence tightening and pre-publish gate.
- Evidence labels: `[SUPPLIED]` the draft post/thread, topic facts, verified numbers, and any user-provided past top posts; `[ORIGINAL]` Japanese B2B X hook and scoring rules in this skill.
- When no historical post data is supplied, label the evaluation explicitly as `Editorial-only fallback (過去データなし)` and never invent engagement numbers or fake past winners.
