# Publication figures

Create restrained, reproducible figures inspired by Nature-family research articles. Treat this as a visual standard, not a claim of journal compliance.

## Choose the figure by claim

| Claim | Preferred figure |
|---|---|
| Trend or dynamic response | line with observed points and interval |
| Method comparison | dot/range plot or bars with uncertainty |
| Distribution | ECDF, violin plus raw points, box plot, or histogram |
| Classification | calibration and precision-recall; add confusion matrix at the chosen threshold |
| Forecast | observed/forecast line with rolling origins and prediction interval |
| Optimization | feasible-region/Pareto plot, objective trace, and constraint residuals |
| Spatial or geometric result | equal-aspect trajectory/map with boundaries and event annotations |
| Sensitivity or robustness | parameter-response line, tornado plot, or scenario distribution |
| Process, hierarchy, or dependency | editable Excalidraw flowchart/tree, not a statistical plotting library |

## Apply the visual system

- Start from `assets/nature-cumcm.mplstyle`; copy it into the project or load it by absolute path.
- Use a white background, sans-serif type, thin axes, outward ticks, no default grid, no shadows, and no decorative frame.
- For a Chinese paper, resolve `Microsoft YaHei`, `Noto Sans CJK SC`, `Source Han Sans SC`, or `SimHei` before Arial so CJK glyphs render. For an English-only figure, prefer Arial or Helvetica. Render once and treat every missing-glyph warning as a failed figure.
- Use the accessible cycle blue `#0072B2`, orange `#E69F00`, green `#009E73`, purple `#CC79A7`, sky `#56B4E9`, vermillion `#D55E00`, yellow `#F0E442`, then black/grey.
- Use colour to encode one semantic dimension. Reinforce important comparisons with marker shape or line style; never rely on red versus green alone.
- Use 90 mm single-column or 180 mm double-column width. At final size, target 7-9 pt Chinese text for contest readability; keep panel labels lowercase, bold, and slightly larger.
- Label every quantitative axis with units in parentheses. Use meaningful precision and shared limits for comparable panels.
- Prefer direct labels for two or three series. Place legends in unused space and keep legend text black.
- Omit an internal chart title in the final paper unless it is essential; let the numbered caption carry the title and keep plotting space for evidence.

### Default A+C figure language

Use the following house style unless the user selects another approved direction.

**A — restrained primary panel**

- Keep a white background, thin black axes, outward ticks, and no full rectangular frame.
- Use blue `#0072B2` and orange `#E69F00` for paired quantities; use near-black `#222222` for a total, benchmark, or primary result. Reserve grey for limits and references.
- Draw ordinary series at 1.4-1.8 pt and the primary result at 2.0-2.3 pt. Use small, distinct markers; avoid oversized points and heavy outlines.
- Show at most three evidence series in one panel. Mark only one decision-relevant peak, crossing, or optimum unless multiple events are the claim.
- Keep legends compact and frameless in unused space. Prefer a short factual annotation when the figure has one obvious takeaway.

**C — shared-axis analytical structure**

- When totals and components, estimates and residuals, objectives and constraints, or results and sensitivity compete for attention, split them into two vertically aligned panels with a shared x-axis.
- Give the primary panel about 55-60% of the height and the diagnostic or component panel 40-45%. Use bold lowercase panel labels `a`, `b` at consistent top-left positions.
- Keep colour semantics identical between panels. Use shared limits only when values are directly comparable; otherwise label each y-axis and unit explicitly.
- Put the decision quantity, optimum, or constraint in the upper panel; put decomposition, residuals, uncertainty, or sensitivity in the lower panel.
- Do not duplicate the same line in both panels and do not add a panel merely to fill space. A single restrained panel remains correct for a simple claim.

For both forms, use colour to establish hierarchy rather than decoration. Avoid gradients, card backgrounds, large filled areas, multiple annotation arrows, and internal titles that repeat the caption.

## Make content natural

- Name nodes and axes with the problem's own nouns and verbs: `发射 -> 飞行 -> 起爆 -> 遮蔽判定`, not `步骤1 -> 模块A -> 结果输出`.
- Keep diagram nodes to one action or concept, usually 2-8 Chinese characters. Put derivations in the text, not inside shapes.
- Write annotations as factual takeaways tied to a value or event. Remove filler such as “效果良好” or “模型较优”.
- Use asymmetry only when it communicates hierarchy. Avoid template-like equal boxes when stages have different importance.
- Build captions as `what is shown; how uncertainty/baseline is encoded; the supported conclusion`.

## Delegate diagrams safely

Invoke `$excalidraw-skill` for flowcharts, model trees, dependency trees, decision trees, and conceptual mechanisms. Request an editable `.excalidraw` file and SVG. Follow its screenshot loop until text is uncut, spacing is adequate, arrows avoid unrelated nodes, and the visual order matches the paper narrative. Use the same palette with pale fills and dark text; reserve strong colour for the current path or key result.

Use this handoff shape:

```text
Use $excalidraw-skill to draw a [flowchart/tree/schematic] for [specific claim].
Nodes and relations: [model-derived list]. Reading order: [top-down/left-right].
Use problem-specific Chinese labels, pale accessible fills, dark text, and one accent colour.
Export editable .excalidraw plus SVG; screenshot-check clipping, overlap, spacing, and arrow routing.
```

If Excalidraw is unavailable, use Mermaid only for a simple directed topology. Do not replace quantitative plots with Mermaid or generative imagery.

## Export and verify

- Export charts as PDF or SVG with editable text and embedded TrueType fonts; set `pdf.fonttype = 42` and `svg.fonttype = none`.
- Export raster-only content at 450 dpi or higher in RGB. Never enlarge a low-resolution image and call it improved.
- Open the final artifact at its intended insertion size. Check units, legend mapping, clipping, contrast, grayscale distinction, panel order, and consistency with saved results.
- Save the plotting script and source table beside the figure. Reject any figure that cannot be regenerated.

## Mature optional dependency

When SciencePlots is already installed, use `import scienceplots` and a context such as `['science', 'nature', 'no-latex']`, then override the accessible colour cycle and Chinese font fallback. Otherwise use the bundled style. Do not make a network install part of a competition run.

Reference the [official Nature research figure guide](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/), the mature [SciencePlots project](https://github.com/garrettj403/SciencePlots), and the transferable plotting patterns in [Hermes Agent's research-paper-writing reference](https://github.com/NousResearch/hermes-agent/blob/main/skills/research/research-paper-writing/references/experiment-patterns.md). Prefer the official guide when recommendations conflict.
