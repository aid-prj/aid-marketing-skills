# Dynamic positioning protocol: move the axes, not the brand

**Objective:** when a brand faces a mature category leader, break the tie between "move the brand toward the leader" and "change how the market judges a good product" in favour of the move that builds resource advantage without losing the brand's DNA and loyal users. Source: 音部大輔『ブランディングの文法 意味と市場の創造』（宣伝会議, 2026）, pp. 92-93, 147-148, 157-162.

**When it applies:** a genuine collision between moving the brand and moving the axes, and a mature category leader holds the current frame. In every other case the existing tie-break stands unchanged.

**Protocol:**
1. **Treat the map as a resource-advantage map.** Use it to decide where and how to build resource advantage, not only to describe the current positions (pp. 147-148, 158-159). It is most useful when brands offer different benefits to the same target. If target and benefit are nearly the same, the problem is a missing distinctive benefit, not position (pp. 147-148).
2. **Place the brands first, then discover the axes.** Put the own brand in one quadrant, similar rivals in the adjacent quadrants, and the most different rival opposite, keeping major rivals out of the own quadrant where possible. Then find the four axis ends that explain that layout, checked against consumer perception (pp. 159-160).
3. **Make all four quadrants attractive.** Each axis end names something some consumers want, so brands do not all crowd into one quadrant (pp. 158-159).
4. **Prefer moving the axes to moving the brand.** Moving the brand across quadrants costs resources and can lose accumulated meaning and loyal users; moving toward the leader tends to produce at best a well-made second place. Moving the axes means raising the importance of an attribute the brand already stands on, or reinterpreting that attribute so it becomes more attractive, which is market creation (pp. 160-161).
5. **Exception:** moving the brand is allowed only in an existential turnaround, and the record then states the risk to the DNA and loyal users.
6. **Use competitor activity as a resource.** Record which rival's activity can raise an axis the brand shares, so the brand can concentrate its own resources on the other axis (p. 162).
7. **Decide by resource advantage.** Record why the chosen move builds resource advantage (p. 148).

**Record fields:** `mature_category_leader`, `collision` (`move_brand_vs_move_axes`), `brands_placed_first`, `axes_discovered_after_placement`, `quadrants_attractive` (four axis ends), `chosen_move` (`move_axes` or `move_brand`), `axis_to_raise`, `existential_turnaround`, `dna_and_loyalist_risk`, `resource_advantage_reason`.

**Mechanical backstop:** `python3 skills/positioning-conflict-resolution/scripts/check_dynamic_positioning.py <record.json>`. Exit 0 means pass or not applicable; exit 1 prints fault codes (`DYNAMIC_POSITIONING_ORDER`, `QUADRANT_NOT_ATTRACTIVE`, `BRAND_MOVED_WITHOUT_TURNAROUND`, `AXIS_TO_RAISE_MISSING`, `RESOURCE_ADVANTAGE_REASON_MISSING`).
