# Run manifest format (dispatch-quality-gate v1.0.0)

One file named `aid-run-manifest.yaml` per delegation brief and per deliverable, saved beside the brief or output.

The parser reads a subset of YAML: mappings, lists, lists of mappings, inline lists `[a, b]`, inline mappings `{a: 1, b: 2}`, quoted and plain scalars, and `#` comments.

## Fields

| Field | Content | dispatch | show |
|---|---|---|---|
| `deliverable.type` | One of `profile_visual`, `visual`, `profile_text`, `social_post`, `article`, `brief`, `internal_research`, `skill_change` | required | required |
| `deliverable.public_facing` | `true` or `false` | required | required |
| `deliverable.shown_to_owner` | `true` or `false` | optional | optional |
| `deliverable.maker` | Who makes the output | optional | required |
| `foundation.result` | `GO`, `GO_INFERRED`, or `HOLD` | required | required |
| `foundation.layers.<layer>.path` | Lock file for `strategy`, `canonical_quadrant`, `brand_holotype`, `perception_flow` | required | required |
| `foundation.layers.<layer>.lock_status` | Claimed status; the file's own Status line is also read | required | required |
| `stac_objective.path` | STAC objective record | required | required |
| `stac_objective.locked_at` | Lock time, earlier than every draft | required | required |
| `scoring_criteria.path` | Criteria file (may be the STAC record) | required | required |
| `scoring_criteria.locked_at` | Lock time; defaults to the STAC lock time | optional | optional |
| `research.status` | `planned` or `done` | planned or done | done |
| `research.date` | Date of the research | when done | required |
| `research.sources` | Sources consulted (or `planned_sources` at dispatch) | required | required |
| `skills_loaded[]` | `name`, `repository`, `version` for every skill loaded; must include `foundation-order-gate` and `stac-objective-setting` unless those fields are N/A | required | required |
| `reuse_freshness.result` | `Fresh` (or `revalidated`, `current`) | required | required |
| `drafts[]` | `path`, `created_at` of each draft or output | optional | required, except for `brief` |
| `reviewer.name`, `reviewer.verdict` | Reviewer other than the maker, and verdict | not checked | required |
| `live_surface.items[]` | Per platform: `evidence_source: live_platform_page`, `desktop_screenshot`, `mobile_screenshot`, `measured_visible_area.desktop`, `measured_visible_area.mobile`, `content_inside_visible_area: true` | not checked | required for `profile_visual`, `visual`, `profile_text` |
| `score_ledger.path`, `score_ledger.row_ref` | Ledger file and text identifying the row | not checked | required |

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
- Private skill repository: pass `--private-clone <folder>` with a local clone. Without it, the check is skipped with a warning.
- `--versions-file <json>` supplies versions directly, for tests and offline runs.
- The version is read from frontmatter `version:`, or from a body line such as `Skill version: v1.0.1` or `**Version:** v0.8.1`.

## Lock status

The script reads the `Status:` line in the first 40 lines of each lock file. `PARTIAL`, `NOT FILLED`, `NOT LOCKED`, `UNLOCKED`, `HOLD` or `DRAFT` means not locked.

## Owner Questions and Output Types

Record planned questions to the owner under `owner_questions`. Each item is a question string or a mapping with `question`, optional `options`, and optional `category`. The gate classifies the question itself. Allowed categories are `strategy`, `money`, `legal`, and `irreversible`; `creative` fails. Unrecognized questions also fail closed. Attach approval packets with `approval_packet` or pass `--packet`.

Creative deliverables must name an `output_type` registry entry with a registered template and an approved exemplar. `--output-registry` or `DISPATCH_GATE_OUTPUT_REGISTRY` supplies a project registry. See `skills/output-type-onboarding/SKILL.md`. Internal briefs, internal research, and skill changes are exempt unless they declare an `output_type`.
