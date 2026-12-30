# Design for the current brief

Use the brand’s objective and strategy, the client’s actual identity materials or the user’s instructions. For each color, font, visual style and emphasis, show which source supports it and how the choice helps the audience. Give the explanation beside the work. Keep it outside the customer copy and the framework fields.

Start fresh on every run. Use the current case for the content, quantities, comparisons, images and conclusions. Retain required framework structure, field order, meaning, credits, accessibility and verification. Treat worked examples, drawings and test cases as demonstrations of the method only. Never copy their answers or appearance.

Without a basis for a visual choice, use neutral grayscale, inherited device type and no added styling. State what was missing and why the fallback was used. Preserve existing assets. Verify the rendered colors, glyph coverage, contrast, size, wrapping, clipping and overlap at the intended display size. If the brief conflicts with legibility, explain the conflict and retest a supported alternative.

## Sheet inputs

Fill a fresh `theme` object at the top level of each sheet. Keep `reason` a plain-language string explaining each choice. The color keys take six-digit hex strings. Set `font` to a CSS family or family list available to the renderer. The roles are `bg` for ground, `ink` for text, `accent` for the single semantic emphasis where applicable, `rule` for frames, `soft_fill` for secondary areas, `secondary_label` for labels and `accent_tint` for a non-text fill. Leave unsupported roles unset. A theme without a reason receives only the neutral fallback. Escape `<` as `\u003c` in JSON embedded in HTML.

- In the chat templates, include `theme` with the content in the JSON data slot. For multiple slides supply a theme on each object. For print, include it in the data passed to `render_sheet.py` and show the returned reason with the image.
- For `slide.html`, append `#theme=` followed by `encodeURIComponent(JSON.stringify(theme))` to the completed slide fragment or set `THEME` when rendering locally. Keep all original content fields in order. Use only public-safe text in links. Keep private material local.
- For editable slide decks, replace the document theme colors and fonts from the brief before filling the worksheet. Use the rationale field to explain the choices.
- For registered templates, use the [token schema](../skills/visual-template-and-brand-style-check/references/registry-schema.json). Supply the same roles in the corresponding core and structural color groups, the font in typography, and the reason with those tokens.

## Logos

Start with an independent logo brief and original assets. Never derive a logo’s colors, type or styling from a slide, diagram, presentation theme or example. A matching color requires its own basis in the identity, strategy or user instruction. Use `surface_mode: logo` and separate `logo_design` inputs for registered logo work. Do not recolor supplied logo art when placing it on a slide.
