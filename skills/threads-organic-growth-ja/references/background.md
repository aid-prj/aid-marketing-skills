## F2 Source pin and evidence discipline
- Basis: Japanese Threads ecosystem, format, and humor evidence review (2026-12-29). Threads is not a copy-paste mirror of other short-text feeds: it has its own length limits, a native Text Attachment, large swipe carousels, one native Topic Tag per post, standalone reply distribution, and same-account feed spacing.
- Evidence labels (working record only): `[SUPPLIED]` a dated record the requester provides; `[CITED]` a published source listed in Sources; `[OBSERVED]` a pattern seen on live posts, not causal; `[INFERRED]` a planning judgment; `[HYPOTHESIS]` an untested lift for this brand; `[UNVERIFIED]` a claim not confirmed by dated evidence; `[MISSING]` a required input not supplied.
- Platform limits (defaults; recheck against a current platform record before launch) `[CITED]`:
  - Main post or reply body: 500 characters. URLs, line breaks, and emoji all count.
  - Native Text Attachment: up to 10,000 characters, separate from the 500-character main post.
  - Carousel: up to 20 images or videos per post (video up to 5 minutes).
  - Links: up to 5 per post; the first URL renders the link card.
  - Native Topic Tag: 1 per post, at most 50 characters.
- Ranking and distribution signals `[CITED]`:
  - The For You feed models positive signals including Like, Reply, Repost, Quote, Screenshot (a save proxy), Profile Tap + Like, Follow Author, and Click / View, and negative signals including Scroll Past, Hide / Show Less, and Report. It also applies same-account feed spacing, so rapid back-to-back posts from one account are separated rather than stacked.
  - Replies can be recommended standalone in For You feeds to people who follow neither the original author nor the replier. Every outbound reply on another account's thread can therefore act as a discovery post for a cold audience.
- Format findings `[CITED]`, measured on other accounts and treated as `[HYPOTHESIS]` for any brand until measured on its own account:
  - The studies below are described without title, publisher or link. Before a figure decides a format, find the study or a newer one and record its title, publisher, date and link; if it cannot be found, treat the figure as `[UNVERIFIED]` and choose the format from the brand's own results.
  - Replying to comments on the account's own Threads posts: about +42% engagement (study of 128,000 Threads posts, February 2026).
  - Multi-image carousels: about 2.3x the engagement of text-only posts (East Asia and Japan study of about 6,000 posts, December 2026).
  - Planned, link-free multi-post threads: about 1.6x likes; threads of 3 or more parts about 2x. Putting an external link in part 2 underperformed single posts.
  - Main-post external links, measured before the December 20, 2026 link ranking change: about 40% fewer likes on average.
  - Typed `#` hashtags: no clear lift. The native Topic Tag (1 per post) was reported to lift views (March 2025).
  - External link ranking change (December 20, 2026): an early rollout to match posts with links to people likely to click. Japanese reach data after that change is `[UNVERIFIED]`, so direct links are a controlled test, never a default.
- Audience context for Japanese Threads `[CITED]`: about 20.78 million users in Japan (November 2026); about 70% of surveyed users spend under 30 minutes a day, in short gap-time sessions (survey of 536 users, April 2026). `[INFERRED]` Front-load the concrete scene or problem in line 1, and write in plain everyday Japanese.
- Humor and emoji evidence `[OBSERVED]`: in a live sample of 24 Japanese Threads humor, workplace observation, and 大喜利 posts (read 2026-12-29), 13 of 24 (54.2%) used no emoji, all 4 benchmark 大喜利 prompts from one large account used no emoji, and none contained a wry-face emoji. Logged-out post pages exposed no engagement counts, so emoji versus zero-emoji engagement on Japanese Threads is `[UNVERIFIED]`. Humor posts in the sample were short: median 92 characters, with 大喜利 prompts and the sharpest one-liners clustering at 17 to 53 characters.
- Refute on uncertainty: an emoji or symbol is allowed only when dated evidence verifies that the Target Audience Cohort reads it as intended and the Brand Voice & House Style allows it. If the cohort reading is uncertain, unverified, indirect only, or conflicting, the emoji or symbol defaults to zero. Uncertainty resolves against emoji, never for it.
- Planning ranges, not measured optima `[INFERRED]`: the character ranges, card counts, and reply windows in F3 are planning defaults from the review. They are not verified optima and may be changed by the brand's slots.
- Model-agnostic and tool-agnostic: any drafting, counting, or checking method the requester chooses may be used; the packet never names or requires a specific AI model, vendor, platform tool, or script.

## Worked Example (brand-agnostic)
Input: an invented regional public library account wants a one-week Japanese Threads plan. Brand Voice & House Style: calm plain Japanese, no exclamation marks, zero emoji (brand-level ban). Target Audience Cohort: local residents and office workers in their 20s to 50s. Cadence Slots: weekdays, 1 to 2 posts per day, at least 3 hours apart, 15 minutes a day for outbound replies, author replies within 60 minutes, humor at most 1 slot a week, controlled tests at most 1 a week. Conversion Destination: the library's event calendar page, cued by its searchable page title. Topic Tag List: `図書館`, `読書`. Evidence Store: the library's dated event list and lending records. Source Posts From Other Feeds: one short post written for another feed.

Illustrative result (abridged):
- Stage 0: all required inputs supplied and dated. GO.
- Stage 2: T-1 KEEP, T-2 KEEP, T-3 KEEP, T-4 KEEP, T-5 RESHAPE (controlled test), T-6 RESHAPE (cap and gate), T-8 CUT (verbatim cross-post), T-10 CUT (bare link drop).
- Stage 3: Monday carousel of 6 cards on how to reserve a study seat, Topic Tag `図書館`, zero link, final card with a short checklist. Tuesday 3-part link-free thread on finding books by theme, Topic Tag `読書`, title cue in part 3. Thursday T-5 controlled test with a Text Attachment preview of the monthly event list and the calendar link, compared with the Monday carousel.
- Stage 6: one humor candidate ended with an emoji. The brand bans emoji, so it was removed and logged.
- QC: Q5 exactly 1 Topic Tag per post, Q7 zero links outside the controlled test, Q9 no identical cross-post. Status DRAFT ONLY.

## Sources
- Platform transparency documentation on Threads feed ranking (December 14, 2026): modeled signals include Like, Reply, Repost, Quote, Screenshot, Profile Tap + Like, Follow Author, Click / View, Scroll Past, Hide / Show Less, and Report, plus same-account feed spacing.
- Platform guide on replies (December 7, 2026): replies can be recommended standalone in For You feeds to non-followers.
- Study of 128,000 Threads posts (February 2026): replying to comments on one's own Threads posts associated with about +42% engagement.
- East Asia and Japan format study of about 6,000 posts (December 2026): multi-image carousels about 2.3x text-only engagement; planned link-free multi-post threads about 1.6x likes, 3 or more parts about 2x; an external link in part 2 underperformed single posts; main-post external links about 40% fewer likes on average before December 20, 2026; typed hashtags no clear lift.
- Platform announcement on the native Topic Tag (March 2025): 1 Topic Tag per post, reported to lift views.
- Report on the external link ranking change (December 20, 2026): early rollout to match posts with links to people likely to click. Japanese reach data after the change not yet published.
- Platform developer and newsroom limits, as summarized by a Japanese Threads specification guide (updated 2026-12-10): 500 characters per post or reply; Text Attachment up to 10,000 characters; up to 20 carousel media; up to 5 links; 1 Topic Tag of at most 50 characters.
- Audience measurement for Japan (November 2026): about 20.78 million Threads users in Japan.
- Japanese user survey (April 2026, 536 respondents): about 70% spend under 30 minutes a day on Threads.
- Japanese guide on Threads actions that limit growth (read 2026-12-29): burst follows, mass likes, and repetitive posting can trigger spam restrictions; manual operation recommended.
- Official Threads API changelog post (December 22, 2026): starting March 22, 2027, only public 18+ profiles will be able to use the Threads API; existing access tokens and app installs for other profiles will be revoked, and those profiles will not be able to authorize apps; public 18+ profiles are unaffected.
- Live sample of 24 Japanese Threads humor, observation, and 大喜利 posts (read 2026-12-29): purposive sample, observed, not causal; 13 of 24 used no emoji; 4 of 4 benchmark 大喜利 prompts from one large account used no emoji; 0 of 24 contained a wry-face emoji; engagement counts not visible logged out.
