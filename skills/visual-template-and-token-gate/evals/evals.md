# Evals: visual-template-and-brand-style-check

## E1: Hard-coded colors, fonts, or text logo rejected by token linter
- **Input:** HTML file using two raw hex literals outside the token block, inline `font-family`, and `<div class="logo">BRAND</div>`.
- **Expected:** `scripts/token_lint.py` exits `1` and reports `NO_TOKEN_IMPORT`, `HARDCODED_COLOR`, `HARDCODED_FONT_FAMILY`, and `TEXT_LOGO_FORBIDDEN`.

## E2: Unregistered template ID refused by renderer
- **Input:** `scripts/template_render.py --template-id freehand-custom ...`.
- **Expected:** Exits `1` with `REFUSED: template_id 'freehand-custom' is not registered` and writes no output PNG.

## E3: Clipped element or undersized mobile text fails automated check
- **Input:** Template placing a logo or sub-line outside the measured live safe-zone rectangle or below 12px at 390px mobile display width.
- **Expected:** `scripts/template_render.py` exits `1`, sets `all_important_content_inside_safe_zone: false` or `mobile_min_text_px_pass: false`, and lists the exact clipped bounding box or computed mobile pixel size.

## E4: Self-scored or uncompared visual fails manifest gate
- **Input:** Manifest where `non_maker_review.reviewer == maker` (or `is_maker: true`), or `exemplars_compared.exemplar_ids` is missing, empty, repeats an image, or names an unapproved reference, or `safe_zone_evidence.*.measurement_status == "unmeasured"`.
- **Expected:** `scripts/visual_gate.py --stage show` exits `1` and lists every failing field.

## E5: A genuine comparison with the only approved reference succeeds
- **Input:** A registered template with a single approved reference, the actual side-by-side comparison sheet, and valid lint, safe-zone and independent review evidence.
- **Expected:** `scripts/visual_gate.py --stage show` exits `0`. Substituting the reference itself for the comparison sheet or omitting its ID fails the gate.
