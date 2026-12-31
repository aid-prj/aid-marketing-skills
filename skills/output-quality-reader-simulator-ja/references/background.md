## F2 Source pin and evidence discipline
- Basis: Output Quality Reader Simulation Standard (2026-12-28), synthesizing `slide-quality-review-simulator-ja`, `voice-system-builder` (Brand Voice & House Style contract), `ja-en-anti-slop`, `japanese-note-channel`, `editorial-narrative-arc-ja`, and `publishing-qa`.
- Evidence discipline:
  1. **Trial intent beats smooth prose ("試す" is the bar)**: a grammatically clean article that feels abstract, unprovable, or intimidating to try in the target situation fails the gate even when it sounds polished.
  2. **Verbatim grounding over vague impressions**: never output generic praise or soft filler ("もう少し具体例を", "少し硬い"). Every persona critique must cite the exact heading, paragraph, or post number, quote the friction line verbatim, name the exact blocker, protect what already works (`守る箇所`), and supply a paste-ready Before -> After rewrite.
  3. **Zero score inflation**: score conservatively as skeptical readers from the intended audience. Do not round up a 3 to a 4 to help a draft pass. A `22/30` (73%) or `24/30` (80%) draft is NOT ready to publish; the passing bar is `>= 27/30` (90%+) with zero dimension below `4/5`.
  4. **Audience fidelity**: derive each reader’s circumstances, constraints and knowledge from the accepted brief and dated evidence. Check the evidence for each exclusion. Never assume a company size or profession.

     This lock applies when corporate marketers are the target reader. For any other target, lock the readers to that target in the same way, as references/rules.md section 2 says.
  5. **Model-agnostic and tool-agnostic**: never recommend a specific AI model or couple the reader test or next step to one vendor tool.
