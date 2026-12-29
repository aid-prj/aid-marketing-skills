# Dispatch Quality Gate Wiring Contract

When a deliverable is a visual or profile asset, add the `visual_gate` block (or these five top-level fields) to the run manifest (`run-manifest.yaml`):

```yaml
visual_gate:
  template_id: "<registered-template-id>"
  exemplars_compared:
    exemplar_ids: ["ex-01", "ex-02"]
    comparison_sheet_path: "out/candidate_exemplar_comparison.png"
  token_lint_pass: true
  token_lint_report_path: "out/candidate_token_lint.json"
  safe_zone_evidence:
    desktop:
      measurement_status: "measured"
      visible_area_px: "1425x240"
      crop_preview_path: "out/candidate_safezone_desktop.png"
    mobile:
      measurement_status: "measured"
      visible_area_px: "390x66"
      crop_preview_path: "out/candidate_safezone_mobile.png"
    all_important_content_inside_safe_zone: true
    mobile_min_text_px_pass: true
  non_maker_review:
    reviewer: "<independent-reviewer-name>"
    is_maker: false
    verdict: "PASS"
```

## CLI Parity
`scripts/visual_gate.py` uses the same arguments and exit codes as the dispatch quality gate:
- `--stage dispatch|show`
- `--root DIR`
- `--json`
- Exit codes: `0` PASS, `1` FAIL, `2` usage/unreadable file.
