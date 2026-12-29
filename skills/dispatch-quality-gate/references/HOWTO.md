# How to use the dispatch quality gate (2.0.2)

Run these commands from the `skills/dispatch-quality-gate` folder, or from the folder where the gate is installed.

1. Check the starting point. Read the strategy, target priorities, brand definition, and reader journey in order, then the brief. Do the research and lock the objective and scoring criteria before drafting.
2. Copy `assets/aid-run-manifest.template.yaml` to the task folder as `aid-run-manifest.yaml`. Record each skill's library, version, and SHA-256, and name a reviewer who did not make the work.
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

## Refresh the session summary

```bash
python3 scripts/aid_reanchor.py <work folder> --stage show --public-clone <public library copy> -o REANCHOR.md
```
