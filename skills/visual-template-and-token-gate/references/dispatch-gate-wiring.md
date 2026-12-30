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

## Verify the evidence before showing the output

Use the manifest's maker identity and a separate reviewer. Record the final verdict in its own field. Use the approved references registered for this template, with a different file for each ID. The example list illustrates the format. List exactly the references actually compared. A single approved image with the separate comparison sheet is sufficient when it is the only available example. An empty list cannot support a comparison. Keep registry paths relative to the registry and report source paths relative to the run root or absolute. Run token lint on the final rendered source with the selected surface's tokens. Keep the resulting report including the input digest. The visual gate checks the files again, so regenerate the report after changes.

Compare the displayed output with the source named in the report. Independently inspect the actual page captures, reference sheet and device crops. A matching file header or unchanged source alone cannot prove they show the correct work. Run the visual gate with its positional manifest and registry and token arguments, then the dispatch gate with its design record. The optional generic plug-in interface has a different argument contract.

## CLI Parity
`scripts/visual_gate.py` uses the same arguments and exit codes as the dispatch quality gate:
- `--stage dispatch|show`
- `--root DIR`
- `--json`
- Exit codes: `0` PASS, `1` FAIL, `2` usage/unreadable file.
