# Private evidence fields

Use [the shared decision rules](creative-decisions.md) and [the registry](creative-decisions.csv). This supplements [the stage record](creative-record.md) for all new work. Older instructions about asking for a reference selection apply only to replaying old records. Keep IDs, paths, dates of inspection, sample history and receipts private.

## Before making any alternative

Fill and inspect the sheets and the original works as required by the stage record. Give each board card a stable `brand_id` and `published: true` only for a confirmed real use. The brand is the represented business, not an account alias, outlet or product variant. Keep the source identity, actual file, dated recheck, response and rights checks. Missing results are permitted. Invented or unopened originals are not.

Set `creative.mode` to `agency` (the default with evidence). Leave the reference question out. Record the agency's tactical choice in `board.recommended` and its reason in `board.reason`. Include `creative.evidence` before the board check. Its fields are the ISO research `date`, optional IANA `timezone` (default UTC), and `decisions` keyed by every exact board decision name. Each decision contains:

- `id` and `method` from the registry. For a genuinely new kind, use null for the ID and supply `classification` and `reason` for applying the same measurement rules.
- `measurements` keyed by every relevant card ID. Do not pool unrelated decisions. For an unavailable metric put only `missing` with the specific reason in that measurement. Keep the result unknown when appropriate. A gap calls for more research and an explicitly unproven draft if the shortfall persists.
- For A through E include `source` and `location` matching the rechecked result's URL and location. Verify the source's exact figures, period, object, units and applicability. Do not use a business's result for another brand or asset.

| Method | Additional measurement fields |
| --- | --- |
| A | `metric` (sales, share or signups), signed numeric `change`, observed `unit`, ISO `start` and `end` of the published period. When the publisher gives only a relative reporting window, quote that exact `period` instead of inferring dates. For an index, use the observed value as `change`, `index_base` 100 and the original `comparison` label. Only an index above 100 counts as an improvement. |
| B | `author`, `medium` (post or video), `metric`, `window`, observed `count`, `history_location`, `latest` true only after confirming recency. In `previous` list the 20 individual originals newest first, excluding the subject. Each row repeats author, medium, metric and window and records its url, ISO published date, opened true and count. A zero median does not establish a multiple. |
| C | The same observed ad identity in `ad_id` and `current_id`, ISO `first_seen` and boolean `active`. Recheck today. Duration is only a proxy. |
| D | `term` and `market` matching fields on the decision, ISO `searched` and integer `rank`. Recheck today's actual result. |
| E | `metric` (units, backers or reviews), observed integer `count` |
| N | `basis` for preferring this reference, including the basis for age and growth if available. Never attribute business growth to a design decision. |

For K use `scripts.creative_evidence.check_only(checks)` separately. Each item includes the registered id and method or the justified classification of a new check, its location, finding and boolean passed. A failed check needs correction. Check-only records do not qualify creative work.

Run the ordinary board verification once per stage. Keep the board as evidence within the reasons. Without asking for a tactical choice, set `creative.choice` to the checked receipt, selected recommendation IDs, source `agency` and shown true only after actual presentation. Check the choice immediately and continue. A changed measurement needs a fresh board check. Never infer consent.

## After making complete variations

Preserve all option IDs and source traces, including rejected rewrites. Use `scripts.creative_evidence.options_key(rows)` on the exact `creative.options` or final `preflight.rounds` batch. For N, `creative.panels` maps each such decision name to `options_key` and `readers`. Each reader has a distinct private ID in `id`, a target-fit reason in `fit`, `mode` human or simulated, and `judgments` keyed by every compared option ID with each finding. Mark any simulation. Retest changed variations.

Use the finish check with `--evidence-out evidence.json` to save the private evidence object and get `evidence.status` and `evidence.options_key`. The status supported means the evidence tests were met. It does not imply approval, causal proof or future performance. Unproven and legacy statuses permit clearly marked draft comparisons only. A missing result does not excuse missing research. A previous record without this evidence must be rechecked before use as substantiated work. An unknown result used on a scored rewrite still requires the provisional reason and corresponding hold under the stage contract. Keep writing improvements and action readiness separate.

The finished choice is `creative.selection`, separate from `creative.choice`. It begins pending (omit the object or set source to pending without an ID). Present complete options, recommend one with a reason, and group any needed choice with important strategic decisions. Record source client, the chosen `id`, actual reply in `basis` and the exact `options_key` for an explicit choice. When nobody can answer, record source recommended, the recommended `id` and the reason in `basis`. Continue with the unapproved draft. Recheck on return. No selection grants permission to spend, publish or send.
