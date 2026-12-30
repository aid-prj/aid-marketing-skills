# How to use the dispatch quality gate (2.0.3)

Run these commands from the `skills/delegation-and-release-quality-check` folder, or from the folder where the gate is installed.

1. Check the starting point. Read the strategy, target priorities, brand definition, and reader journey in order, then the brief. Do the research and lock the objective and scoring criteria before drafting.
2. Copy `assets/aid-run-manifest.template.yaml` to the task folder as `aid-run-manifest.yaml`. For a content brief, record `SKILLS_USED`; for a Japanese Note article, also record the platform, language, `seo_lock` and `title_gate`. Record each skill's library, version, and SHA-256, and name a reviewer who did not make the work.
3. If the work is locked to a saved commit, record that commit in `frozen_main_sha`. The gate checks each skill against that commit first.
   - A hash that differs from the saved commit fails.
   - A changed file on current main with the same version produces a warning listing the change.
   - A newer version on current main fails. Re-run the work under the new version.
   - With no saved commit, the gate compares directly with current main.

## Check before delegating

```bash
python3 scripts/aid_brief_build.py <folder>/aid-run-manifest.yaml -o <folder>/DELEGATION_BRIEF.md --public-clone <public library copy> --private-clone <private library copy>
```

The brief includes the saved versions of the skills when a saved commit is recorded.

## Check before showing or publishing

```bash
python3 scripts/aid_dispatch_gate.py <folder>/aid-run-manifest.yaml --stage show --public-clone <public library copy> --private-clone <private library copy>
```

Make sure both library copies are up to date with main, because the gate compares with current main as well. If private saved commits are unavailable in the copy, add `--frozen-versions-file <saved-records.json>`. See `references/manifest-format.md` for the file format.

Read every warning before passing the work on. Never change a manifest just to make a check pass.

## First piece of a new output type

A new output type has no approved example yet. Its first piece can still be shown after it passes both checks:

```yaml
output_type:
  name: <registered output type>
  registry: <path to project output-type registry JSON>
  template_id: <registered template id>
  first_piece: true
  reader_test:
    verdict: PASS
    path: records/reader_test.md
    criteria_id: <locked STAC criteria ID from the template registry>
```

Also record a passing `reviewer` block from someone who did not make the work, including the review file. At `--stage show`, the gate then reports: **exemplar pending: this piece will be registered on approval**. The gate does not register the piece. After approval, register it as `approved_exemplar` through `creative-template-and-example-development`, then omit `first_piece` or set it to `false` for later pieces.

Every other piece still needs an approved exemplar. The gate refuses `first_piece: true` at both dispatch and show if the template, or another template of the same output type, already has an approved exemplar. Historical reference files that were never registered as approved exemplars do not prevent the first reviewed piece.

## Finding the private skill library

The gate looks for the private library in this order:

1. `--private-clone <folder>` on the command.
2. The `DISPATCH_GATE_PRIVATE_CLONE` environment variable.
3. `private_clone` in `local-config.json` in the gate's folder, beside its `SKILL.md`. Example: `{"private_clone": "/path/to/aid-skills"}`. Keep this file local; do not commit it. A relative path starts from the gate folder.
4. The first existing folder containing a `skills` folder among:
   - `private-skills` inside the gate folder;
   - `aid-skills` or `project-overlay-skills` beside the public library repository;
   - `~/aid-skills`;
   - `~/repos/aid-skills`.

If an explicitly configured location does not exist, the gate does not switch to another location.

For frozen work that uses private skills, record both commits as quoted Git commit IDs:

```yaml
frozen_main_sha:
  aid-marketing-skills: "<full public 40-character commit SHA>"
  aid-prj/aid-skills: "<full private 40-character commit SHA>"
```

Get each ID with `git -C <library copy> rev-parse origin/main`. Do not write a snapshot label or a file name. `aid-prj/aid-skills`, `aid-skills`, and `project-overlay-skills` name the same private library.

Before showing or publishing, the gate fails if it cannot verify a private skill. Keep the private copy up to date with its main branch. An exported copy without Git history can save earlier commits as `frozen-snapshots/<full commit SHA>/skills/<skill>/SKILL.md`. Its current files verify a frozen commit only when its `.aid_main_sha` file names that commit. If a private library is found, the gate reads current private skills from that library even when `--versions-file` is supplied. A private-library table in `--versions-file` is used only when no private library is found, so it must be taken from current main.

## Refresh the session summary

```bash
python3 scripts/aid_reanchor.py <work folder> --stage show --public-clone <public library copy> -o REANCHOR.md
```
