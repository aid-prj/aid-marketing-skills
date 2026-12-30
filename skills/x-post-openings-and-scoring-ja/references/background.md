## F2 Source pin and evidence discipline
- Upstream references and anchors:
  1. `charlie947/social-media-skills` (`hook-generator` and `post-scorer`, MIT License): comparison of distinct hooks, structured multi-dimension post scoring, and explicit separation of historical performance data vs. editorial-only fallback.
  2. `note-article-to-x-posts-ja` (shared skill library): Japanese X format rules, self-reply structure, and checking link placement against current policy.
  3. `social-hook-test` and `social-post-and-caption-writing-ja` (shared skill library): first-line stop-scroll clarity and native feed rhythm.
  4. `line-editing-ja` and `pre-publication-check` (shared skill library): Japanese sentence tightening and pre-publish gate.
- Evidence labels: `[SUPPLIED]` the draft post/thread, topic facts, verified numbers, and any user-provided past top posts; `[ORIGINAL]` Japanese X hook and scoring rules in this skill.
- When no historical post data is supplied, label the evaluation explicitly as `Editorial-only fallback (過去データなし)` and never invent engagement numbers or fake past winners.
