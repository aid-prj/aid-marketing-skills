# Run manifest format (dispatch-quality-gate v2.5.9)

One file named `aid-run-manifest.yaml` per delegation brief and per deliverable, saved beside the brief or output.

The parser reads a subset of YAML: mappings, lists, lists of mappings, inline lists `[a, b]`, inline mappings `{a: 1, b: 2}`, quoted and plain scalars, and `#` comments.

## Fields
`deliverable.type` also accepts `visual_identity` and `carousel`, in addition to the values in the table.

| Field | Content | dispatch | show |
|---|---|---|---|
| `deliverable.type` | One of `profile_visual`, `visual`, `profile_text`, `social_post`, `article`, `brief`, `internal_research`, `skill_change` | required | required |
| `deliverable.platform`, `deliverable.language` | Platform and language of the deliverable. A Japanese Note article has `platform: note` and `language: ja`. See below. | platform required for content | platform required for content |
| `deliverable.public_facing` | `true` or `false` | required | required |
| `deliverable.foundation_sheet` | Objective: the foundation sheet can be completed before its downstream brief. Set to `perception-flow` or `brand-holotype` only when the internal deliverable is that foundation sheet itself. With a non-creative type and `public_facing: false`, no marketing brief is required. Reader-facing pieces still require a marketing brief. | optional | optional |
| `deliverable.shown_to_owner` | `true` or `false` | optional | optional |
| `deliverable.maker` | Who makes the output | optional | required |
| `foundation.result` | `GO`, `GO_INFERRED`, or `HOLD` | required | required |
| `foundation.layers.<layer>.path` | Lock file for `strategy`, `canonical_quadrant`, `brand_holotype`, `perception_flow` | required | required |
| `foundation.layers.<layer>.lock_status` | Claimed status; the file's own Status line is also read | required | required |
| `stac_objective.path` | STAC objective record | required | required |
| `stac_objective.locked_at` | Lock time, earlier than every draft | required | required |
| `scoring_criteria.path` | Criteria file (may be the STAC record) | required | required |
| `scoring_criteria.locked_at` | Lock time; defaults to the STAC lock time | optional | optional |
| Evidence order | A completed record cites consulted sources. A plan alone cannot establish that a finding informed the draft. Record timestamps with time zones when dates coincide. | Check completed research | Check before earliest draft |
| Release review | Match final status labels to the recorded decision, with notes stored separately. Check the attached review for contrary verdicts and reviewer identity. | Check applicable status fields | Recheck the actual deliverable |
| Visual evidence | Include the visual design record for visual work and run the separate visual manifest check. Measured dimensions are positive. The screenshot header check cannot verify page origin, clipping or readability. Inspect the actual captures. Archived test images and their fixture versions inventory exercise wiring only. | Prepare evidence | Confirm on the intended surface |
| `research.status` | `planned` or `done` | planned or done | done |
| `research.date` | Date of the research | when done | required |
| `research.sources` | Sources consulted (or `planned_sources` at dispatch) | required | required |
| `skills_loaded[]` | `name`, `repository`, `version` for every skill loaded; must include `foundation-order-gate` and `stac-objective-setting` unless those fields are N/A | required | required |
| `reuse_freshness.result` | `Fresh` (or `revalidated`, `current`) | required | required |
| `drafts[]` | `path`, `created_at` of each draft or output | optional | required, except for `brief` |
| `reviewer.name`, `reviewer.verdict` | Reviewer other than the maker, and verdict | not checked | required |
| `live_surface.items[]` | Per platform: `evidence_source: live_platform_page`, `desktop_screenshot`, `mobile_screenshot`, `measured_visible_area.desktop`, `measured_visible_area.mobile`, `content_inside_visible_area: true` | not checked | required for `profile_visual`, `visual`, `profile_text` |
| `score_ledger.path`, `score_ledger.row_ref` | Ledger file and text identifying the row | not checked | required |

## Skills used, SEO lock and title gate (v2.5.8)

Objective: a content brief records which skills shaped it, and Japanese Note articles do not skip the SEO and title gates. These checks run at both `--stage dispatch` and `--stage show`.

| Field | Content | Refusal |
|---|---|---|
| `SKILLS_USED` | A non-empty list for every `article`, `social_post` and `carousel`, for a creative deliverable whose `output_type.name` names an article, Note, slide, post or carousel in English or Japanese (日本語: スライド, プレゼン, 資料, 記事, コラム, 投稿, ポスト, スレッド, カルーセル, 連続画像, ノート記事, ノート投稿), and for every `brief`. Each entry is `{slug, version, step}`: the skill that shaped the brief, its version, and the step where it was used. All three fields are required. This record is separate from `skills_loaded`, which verifies the files loaded for the run. | `SKILLS_USED_MISSING` |
| `seo_lock` | Japanese Note articles only: `{slug: seo-writing-ja, version: "<x.y.z>", lock_id: <lock id>}`, or `path` in place of `lock_id`. Alternatively, the string `"not supplied: <reason>"` with a non-empty reason. | `SEO_LOCK_MISSING` |
| `title_gate` | Japanese Note articles only: `{version: "<x.y.z>", result: PASS}`, with the `japanese-note-channel` version used to check the title against its Field 2 gate (title length and front-loading). | `TITLE_GATE_MISSING` |

An article or brief is a Japanese Note article when `deliverable.platform` is `note` (or an existing `live_surface.items[]` entry has `platform: note`), or when `output_type.name` names a Japanese Note output such as `note-long-form-article-ja`, `note記事` or `ノート記事`. Declare `deliverable.language: ja`. Objective (v2.5.8): Note checks fail closed. After normalizing case, `ja`, `ja-JP`, `ja_JP`, `jpn` and `日本語` are Japanese, as are other `ja` and `jpn` tags. A Note article with no language is checked as Japanese. Only a recognized non-Japanese ISO 639-1 code, or a BCP 47 tag based on one (for example `en`, `en-US`, `zh-Hans`), skips the two Japanese Note checks. For every content deliverable, any other declared language is refused with `CONTENT_LANGUAGE_UNKNOWN`, and the Japanese Note checks still apply to a Note article. Every content deliverable must declare `deliverable.platform` or have a `live_surface.items[].platform`; otherwise the gate refuses with `CONTENT_PLATFORM_MISSING`. Internal foundation sheets that need no marketing brief are exempt.

## N/A

Write `{na: true, na_reason: <code>}`. The reason must be allowed for the field and the deliverable type.

| Field | Allowed reason | Allowed for types |
|---|---|---|
| foundation | `not_reader_facing` | internal_research, skill_change |
| stac_objective | `not_a_creative_output` | internal_research, skill_change |
| scoring_criteria | `not_a_creative_output` | internal_research, skill_change |
| scoring_criteria | `criteria_inside_stac_record` | all |
| research | `research_is_the_deliverable` | internal_research |
| reuse_freshness | `nothing_from_the_past_reused` | all |
| reviewer | `not_shown_to_owner_or_public` | all, only when not public-facing and not shown to the owner |
| live_surface | `not_a_visual_or_profile_item` | social_post, article, brief, internal_research, skill_change |
| live_surface | `internal_only_not_for_a_platform` | visual |
| score_ledger | `brief_not_scored` | brief |
| score_ledger | `internal_research_not_scored` | internal_research |
| score_ledger | `skill_change_not_scored` | skill_change |

## Version checks

- Public skill repository: the script reads `skills/<name>/SKILL.md` from main over the network.
- Private skill repository: the gate uses `--private-clone` or locates the library as described in `HOWTO.md`. If it cannot verify a private skill at `show`, the check fails.
- `--versions-file <json>` supplies versions directly, for tests and offline runs.
- The version is read from frontmatter `version:`, or from a body line such as `Skill version: v1.0.1` or `**Version:** v0.8.1`.

## Saved commits

Use `frozen_main_sha` to record the main commit used when the work was locked. A single quoted commit ID applies to the public skill library:

```yaml
frozen_main_sha: "26825a8524b666d22c582dcb70d1f0d5815f6513"
```

When work uses both libraries, give each library its own commit:

```yaml
frozen_main_sha:
  aid-marketing-skills: "<public commit ID>"
  project-overlay-skills: "<private commit ID>"
  locked_at: "2026-12-29 10:30 JST"
```

Use real Git commit IDs, quoted, preferably the full 40 characters. The older plural field `frozen_main_shas`, with underscores in repository names, is also accepted. A frozen manifest must include a commit for the private library if it lists private skills. Without any frozen field, skills are checked against live main.

1. Each recorded skill hash must match the full SHA-256 of that skill at the saved commit. The recorded version must also match. Otherwise the check fails.
2. If current main has different file content under the same version, the gate lists each difference as a warning. The check can still pass.
3. If current main has a newer version, the check fails: **skill upgraded since freeze, re-run under the new version**.
4. If the manifest has no saved commit, the gate keeps its previous behavior and compares directly with current main.

The gate reads saved commits from `--public-clone` or `--private-clone` when those folders are Git copies. Public skills can otherwise be read from GitHub. For offline or private checks, `--frozen-versions-file <json>` supplies saved records, grouped by commit ID, then library, then skill, with `version` and `sha256` for each skill. `DISPATCH_GATE_FROZEN_VERSIONS_FILE` sets the same file for all gate commands.

Private skills are never skipped at `show`. If no current private source can verify them, the check fails. At dispatch, missing current private data remains a warning unless another check fails.

## Lock status

The script reads the `Status:` line in the first 40 lines of each lock file. `PARTIAL`, `NOT FILLED`, `NOT LOCKED`, `UNLOCKED`, `HOLD` or `DRAFT` means not locked.

## Owner Questions and Output Types

Record the planned client questions under `owner_questions`. Attach additional packets with `approval_packet` or `--packet`. Use structured YAML or JSON for finished choices and final approvals. The older text classifier recognizes strategy, money, legal and irreversible decisions. It continues to reject open-ended production questions and unknown labels. A text classification alone is never authority to act.

1. Group important strategic tradeoffs. Include `category: strategy`, `stage`, `question`, `recommendation` and `reason`. The team resolves references, layout, type, color, timing, length and similar execution details from evidence and the brief. Review rights, consent and other restrictions before any action.
2. Apply the [shared rules](../../../docs/creative-decisions.md) first. For a complete creative comparison, set `category: finished_creative`, use the exact `creative.stage` for `stage`, and include one `question`. Set `options` to the distinct IDs of **all** final alternatives from `creative.options` or the last scored round. Keep the full alternatives, their sources and results together in the comparison. Set `recommendation` to the preferred option ID. Provide its `reason` and the comparison's checked `status` (`supported` or `unproven`). Show the evidence gap if unproven. Include one such question per stage, across all packets. Never present an internal ID as the client-facing choice.
   For a bound comparison, copy `options_key` from the finish check's `evidence`. A changed alternative requires a fresh, checked comparison even when its ID stays the same.
3. For a private comparison, run `python3 scripts/aid_dispatch_gate.py --owner-packet PACKET --creative-record RECORD --creative-images FOLDER` from this skill directory. The command verifies the current comparison and pending choice without issuing a dispatch, show or release receipt. Omitting the last two arguments checks packet structure only. At the show gate a finished choice needs the matching checked record. A legacy record can inform a draft, but needs evidence verification before a client choice. Do not infer client acceptance. Once the choice is answered, save its actual scope in `creative.selection` and remove the pending question from the next packet. When nobody can respond, preserve the recommended draft as unapproved and keep working within scope.
4. A later, separate `final_approval` request needs `question`, `action` (`pay`, `send` or `publish`), exact `scope` and `destination`. Before paying, group the projected costs in one request with `currency`, numeric `estimate` and numeric `cap`. A request, a gate pass or a preferred option grants no authority. Require explicit approval for the exact operation, and renew it if the scope or cost exceeds authorization.

Creative deliverables must name an `output_type` registry entry with a registered template and an approved exemplar. The exception for the first reviewed piece of a new type is described in `HOWTO.md`. `--output-registry` or `DISPATCH_GATE_OUTPUT_REGISTRY` supplies a project registry. See `skills/output-type-onboarding/SKILL.md`. Internal briefs, internal research, and skill changes are exempt unless they declare an `output_type`.


## Objective Cascade and Fix Records (v2.1.0)

Manifests at `manifest_version: "2.1"` (or any manifest carrying `objective_cascade` or `fix_record`) are checked against the objective cascade rules defined in [objective-cascade.md](objective-cascade.md):

- `objective_cascade.chain`: ordered stage blocks (`strategy`, `canonical_quadrant`, `brand_holotype`, `perception_flow`, `brief`, `output`), each with `objective_id`, `stac_objective`, `observable_test`, `locked_at`, and (after `strategy`) `parent_objective_ref` (`objective_id` plus `version` or `sha256`) and `serves_parent`.
- `fix_record`: required for fix work (`work_kind: fix` or when present), naming `serves_objective_ref` / `parent_objective_ref`, `observable_test`, `missed_objective_id`, and `missed_stage`.
- `backstop_rules`: optional list of mechanical backstop entries (`label: backstop`, `rule`). Rules or bans without a declared objective are refused.

## Marketing brief (v2.5.5)
Use the version of `marketing-brief` that is in this library now; the number in the table shows when the row was written.

| Field | Content | dispatch | show |
|---|---|---|---|
| `marketing_brief.path` | The marketing brief written with `marketing-brief` (v1.1.2), checked by `check_marketing_brief.py` against the manifest's locked `strategy` and `perception_flow` files | required for creative types and `brief` | required for creative types and `brief` |
| `marketing_brief.require_cascade` | Defaults to `true` for reader-facing deliverables and `brief`; set `false` only when an overlay explicitly waives the brief's Objective cascade section, and then name that waiver in `marketing_brief.cascade_waiver`; the waiver file must name the overlay, carry a date (YYYY-MM-DD), state the waiver, and cite its objective on an `Objective:` line, otherwise the gate refuses `CASCADE_WAIVER_UNDOCUMENTED`. A waiver dated after the run date (the manifest's `foundation.checked_at` date, or today when none is recorded) is refused with `CASCADE_WAIVER_FUTURE_DATED` | optional (default `true` for reader-facing) | optional (default `true` for reader-facing) |

N/A: `marketing_brief: {na: true, na_reason: not_reader_facing}` is allowed only for `internal_research` and `skill_change`.

Refusal codes: `MARKETING_BRIEF_MISSING` (no brief named or file missing), `MARKETING_BRIEF_INCOMPLETE` (a required decision, status header, cascade order, or upstream lock match is missing, a cited lock header has no comparable version or date (`UPSTREAM_LOCK_UNVERSIONED`), or a cascade opt-out has no documented overlay waiver (`CASCADE_WAIVER_UNDOCUMENTED`); each problem is listed), `MARKETING_BRIEF_HOLD_RESEARCH_REQUIRED` (`HOLD: Research Required`, checker exit 3: audience evidence with source and date is missing or assumption-only), `MARKETING_BRIEF_CHECKER_MISSING` (the checker is not installed), `MARKETING_BRIEF_UNREADABLE`.

## Visual-Identity Option-Generation Show Packet (v2.3.0)

Deliverables of type `visual_identity` (or any visual manifest declaring a `visual_identity` section) are checked at `--stage show` for five mandatory records:

- `visual_identity.research_record`: `path` (non-empty file on disk) and `sources_count >= 1` (refusal code `VI_MISSING_RESEARCH`).
- `visual_identity.full_brief_record`: `path` (non-empty file on disk), `fragment_only: false`, `includes_full_wordmark: true`, `includes_logo_asset: true`, and `includes_tagline: true` (or `no_tagline_confirmed: true`) (refusal code `VI_FRAGMENT_ONLY`).
- `visual_identity.range_check`: `path` (non-empty file on disk), `checked_before_scoring: true`, `status: PASS`, a positive integer `distinct_directions_count` reflecting actual survivors, `distinct_axes` as a nonempty list of unique, nonblank axes justified by the brief and research, and no unrejected near-duplicates (refusal code `VI_MISSING_RANGE_CHECK`). About three directions is a guide for open work. Document why the chosen axes matter to the comparison, what differs and why alternatives were excluded even if only one direction survives. Set `min_directions` only for an explicit minimum in the brief. An unmet request stays open, without padding.
- `visual_identity.complete_lockup_evidence`: `path` (non-empty file on disk), `all_options_complete: true`, and empty `missing_assets` (refusal code `VI_INCOMPLETE_LOCKUP`).
- `visual_identity.routing`: required `routing_config_path`, `image_class`, and `tool_used`; optional `routed_tool` (refusal code `VI_UNROUTED_TOOL`).

### Single-design mode (v2.5.3)

Objective: when the owner has decided on one design, the show packet proves that decision with a dated owner record, shows exactly one design, and renders exact type by code, while the full-brief and complete-lockup checks still hold.

Set `visual_identity.mode: single_design` (the default is `range`). The mode requires:

- `visual_identity.owner_record`: `path` to a non-empty owner decision record on disk that carries a date (`YYYY-MM-DD`), or `date` declared in the manifest and written in that record. The date must not be after the run date (`foundation.checked_at` date when recorded, else today).
- Exactly one design: `visual_identity.design_count: 1`, or `visual_identity.designs` with one entry.
- `visual_identity.routing.image_class: exact_type`, and the project routing config route `routes.exact_type.tool` must be code rendering.

`single_design` waives `visual_identity.range_check` only. `research_record`, `full_brief_record`, `complete_lockup_evidence`, and the routed-tool check still apply. Any failed single-design requirement, or an unknown `mode`, is refused with `VI_SINGLE_DESIGN_INVALID`.

### Project image routing config

Objective: tool choice comes from one project configuration, so a manifest cannot approve its own tool choice. `routing_config_path` is absolute or relative to the run root and names a JSON file:

```json
{
  "routes": {
    "non_photographic": {
      "tool": "<routed tool>",
      "research_mode": "<how this image class researches references>"
    },
    "photographic": {
      "tool": "<routed tool>",
      "research_mode": "<how this image class researches references>"
    },
    "framework_sheet": {
      "tool": "<routed tool>",
      "research_mode": "<how this image class researches references>"
    }
  }
}
```

The gate reads `routes[<visual_identity.routing.image_class>].tool` and compares it with `visual_identity.routing.tool_used`, ignoring surrounding whitespace and letter case. If the manifest also records `routed_tool`, it must match the config too. Other entry fields, such as `research_mode`, guide the maker. A missing config, invalid JSON, duplicate JSON keys, an unknown image class, or an empty tool is refused with `VI_UNROUTED_TOOL`.

### Perception Flow Model show packet (v2.4.0)

Objective: internal foundation work can proceed with proportionate checks. For internal work, the record may declare `real_reader_reaction.reader_kind: ai_proxy_fresh_context`, and a one-point main-panel miss may carry `panel_overrides`, as defined in perception-flow `references/writing-stimuli.md`. The dispatch gate treats the work as public unless `deliverable.public_facing` is false. Accepted overrides are printed as separate warning lines.

Objective: no Perception Flow Model lock reaches the owner without a recorded real-reader reaction read by a non-maker.

Detection: add the top-level manifest field `perception_flow_packet` whenever the packet shows a Perception Flow Model lock, its sheet, or its stimulus record. Paths are absolute or relative to the run root.

```yaml
perception_flow_packet:
  record_path: records/read-aloud.json   # read-aloud record, including blind_reaction_pretest and real_reader_reaction
  sheet_path: records/sheet-data.json    # sheet data for the same seven boxes
  panel_path: records/reader-panel.json  # locked schema v2 reader panel
```

All three paths are required at `--stage show`. The block cannot be N/A.

Backstop detection: at `--stage show`, the gate also treats the packet as a Perception Flow Model packet when a file in `drafts` or `approval_packet` is the Perception Flow Model lock itself (`pfm-lock.md`, `perception-flow-lock.md`, or the file named by `foundation.layers.perception_flow.path`) or a stimulus record or sheet (a JSON file with the perception-flow record fields or `stimuli`). Without `perception_flow_packet`, such a packet is refused. Only citing `foundation.layers.perception_flow` as an upstream input, which every manifest does, does not make a downstream packet a Perception Flow Model packet.

At `--stage dispatch`, this check does not run. At `--stage show`, the gate imports the sibling `perception-flow` checker (`scripts/check_stimulus_read_aloud.py`, or a copy beside the gate script for installed copies) and calls `check_show`, `check_blind_reaction` and the full `check`.

| Refusal code | Meaning |
|---|---|
| `AI_PROXY_TIER_A_REFUSED` | A declared fresh-context AI reader proxy was used for Tier A public work, which requires a human reader. |
| `AI_PROXY_NOT_INTERNAL` | A fresh-context AI reader proxy was used without declaring internal work. |
| `PANEL_OVERRIDE_REFUSED` | A recorded panel override does not meet the conditions in perception-flow `references/writing-stimuli.md`. |
| `PF_MISSING_REAL_READER_READ` | The record is missing, or has no reaction from a real reader, read by a non-maker, with quotes. |
| `PF_MISSING_BLIND_PRETEST` | The record or its blind reaction pretest is missing. |
| `PF_FAILED_BLIND_PRETEST` | The blind reaction pretest fails the perception-flow checker. |
| `PF_CHECK_FAILED` | The sheet or panel is missing, or the perception-flow checker reports another failure. |
| `PF_CONTROL_SELECTED` | A winner, selection, lock or final box is a control item, including a renamed copy whose normalised text matches a control. |
| `PF_CHECKER_UNAVAILABLE` | The current perception-flow checker is not installed. |
