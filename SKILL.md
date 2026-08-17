---
name: math-modeling
description: Turn mathematical-modeling questions and competition prompts into reproducible, evidence-backed solutions and publication-quality figures. Use for CUMCM A/C, MCM/ICM and similar contests; operations research, prediction, simulation, geometry, time-series, mechanism models, validation, visualization, mathematical-modeling papers, or portfolio-ready AI-coding case studies. For CUMCM, route by A or C first, then choose the matching subtype workflow.
---

# Mathematical Modeling

Produce a defensible solution, not a decorative stack of algorithms. Keep assumptions, code, evidence, and claims traceable from the prompt to the final report.

## Choose the operating mode

- **Explore**: clarify the problem, inspect data, and compare candidate approaches.
- **Solve**: build, test, and explain an end-to-end solution.
- **Competition**: optimize for a rigorous paper, reproducibility, and time-boxed delivery.
- **Portfolio**: add software quality, a one-command demo, tests, architecture notes, and an honest result summary for recruiters.

If the user does not select a mode, infer it from the request. Combine Competition and Portfolio when the work is meant both for a contest and job search.

## Route CUMCM by A or C first

Use the problem code supplied by the prompt. Do not reclassify an A problem as C or a C problem as A because its methods resemble the other branch.

- For an A problem, read [references/cumcm-a-workflow.md](references/cumcm-a-workflow.md).
- For a C problem, read [references/cumcm-c-workflow.md](references/cumcm-c-workflow.md).
- If the code is absent and the user expects a competition-specific workflow, ask whether to use A or C before committing to the branch.

Within the selected branch, choose a subtype using [references/problem-router.md](references/problem-router.md). Load only the needed specialist guide: [physical dynamics](references/physical-dynamics.md), [geometry and coverage](references/geometry-coverage.md), [simulation design](references/simulation-design.md), [risk and small samples](references/risk-small-sample.md), [forecast operations](references/forecast-operations.md), or [robust allocation](references/robust-allocation.md).

Use [references/cumcm-2020-2025-corpus.md](references/cumcm-2020-2025-corpus.md) to compare with 12 A/C paper examples from 2020-2025. Treat them as design evidence, not authoritative recipes: preserve useful model chains, repair weak validation, and never copy text or overstate repository award claims.

## Plan figures with the model

Read [references/publication-figures.md](references/publication-figures.md) before generating paper figures. Decide the claim, source table, uncertainty, final insertion size, and export format before plotting.

- Generate evidence-bearing charts, maps, trajectories, surfaces, and residual plots from saved data with code. Never use generative images for quantitative evidence.
- Use the bundled [Nature-inspired Matplotlib style](assets/nature-cumcm.mplstyle), or use SciencePlots `['science', 'nature', 'no-latex']` when it is already installed. Do not install dependencies without user approval.
- Default to the **A+C quantitative figure language** defined in [references/publication-figures.md](references/publication-figures.md): restrained Nature-like styling for the primary claim, plus shared-axis small multiples when totals, components, constraints, or diagnostics compete for attention. Do not force a second panel when one panel communicates the claim cleanly.
- Invoke `$excalidraw-skill` for editable flowcharts, model trees, dependency trees, decision trees, and conceptual schematics. Export SVG plus `.excalidraw`, inspect a screenshot, and fix overlaps or crossing arrows before handoff. If that skill or its canvas is unavailable, use Mermaid for simple topology and state the fallback.
- Keep labels natural and problem-specific. Avoid generic AI phrases, decorative gradients, excessive rounded cards, stock icons, and prose inside nodes.

## Create or inspect the workspace

Resolve `SKILL_ROOT` to the directory containing this `SKILL.md`. For a new project, run:

```powershell
python <SKILL_ROOT>/scripts/scaffold_project.py <output-directory> --title "<project title>"
```

The script refuses to overwrite a non-empty directory unless `--force` is supplied. Never use `--force` without explicit user approval.

For tabular data, run the profiler before choosing a model:

```powershell
python <SKILL_ROOT>/scripts/profile_dataset.py <data-file> --output <project>/results/data_profile.json
```

Supported formats are CSV, TSV, Excel, JSON, JSONL, and Parquet. If the required Python package is missing, report the exact install command instead of silently changing formats.

## Follow the modeling loop

### 1. Formalize the decision problem

Create `problem.md` containing:

- the decision, prediction, explanation, or design objective;
- controllable variables, observed variables, targets, constraints, and units;
- every requested deliverable and its acceptance test;
- explicit assumptions, their rationale, and how each can fail;
- a dependency map between subproblems.

Separate facts supplied by the prompt from assumptions introduced by the solution. Do not invent missing data. State what is unknowable and use scenarios or sensitivity ranges where appropriate.

### 2. Audit the data and evidence

Preserve raw inputs as read-only. Record provenance, file hashes when practical, row/column counts, types, missingness, duplicates, impossible values, temporal ordering, leakage risks, sampling bias, and units. Inspect plots and distributions rather than relying only on summary statistics.

When a target or time axis exists, pass it to the profiler. Treat suspiciously high correlations, post-outcome fields, IDs, and duplicated entities as leakage candidates—not as automatic predictors.

### 3. Select models deliberately

Apply the gates in the selected family playbook, then read [references/model-selection.md](references/model-selection.md) when choosing the concrete model. Start with the simplest credible baseline, then add at most two serious alternatives unless the user asks for a broad benchmark.

For each candidate, document:

- why its assumptions fit the mechanism and data;
- what it optimizes or estimates;
- identifiability and computational constraints;
- failure modes and a falsification test;
- what added complexity buys over the baseline.

Do not combine unrelated methods just to appear sophisticated.

### 4. Implement reproducibly

Keep ingestion, feature construction, model logic, evaluation, and plotting separable. Use deterministic seeds where randomness is not the research object. Store configuration outside notebook cells, log package versions and run parameters, and write derived data/results to generated directories.

Use notebooks for exploration and modules/scripts for the final pipeline. Add a smoke test plus focused tests for important formulas, constraints, or transformations. Never claim a run succeeded without executing the relevant command.

### 5. Validate the claim

Read [references/validation.md](references/validation.md) and choose checks that match the claim. At minimum compare with a baseline and test sensitivity to a meaningful assumption. Use time-aware or group-aware splitting when random splitting would leak information.

For optimization, verify feasibility and constraint residuals; for simulation, report stochastic uncertainty; for rankings, test weight and normalization stability; for causal or mechanism claims, distinguish association from identification.

### 6. Communicate the result

Read [references/report-and-portfolio.md](references/report-and-portfolio.md) for the final paper and recruiter-facing package. Generate figures from saved results, include units and uncertainty, and make captions state the takeaway. Tie each conclusion to a table, figure, metric, or derivation.

Run the project audit before handoff:

```powershell
python <SKILL_ROOT>/scripts/audit_project.py <project-directory>
```

Resolve errors. Explain remaining warnings instead of hiding them.

## Maintain an evidence ledger

Keep a compact table in `report/evidence-ledger.md` with columns:

`claim | supporting artifact | validation | limitation`

Reject or qualify any important claim that has no supporting artifact. Report negative results and failed approaches when they change the interpretation.

## Stop conditions

Pause and ask for direction only when a missing choice materially changes the objective, constraints, or acceptable risk. Otherwise proceed with stated assumptions and make them easy to revise.

Never fabricate metrics, citations, solver output, competition rankings, or experimental runs. Never describe a model as optimal unless optimality was established under stated assumptions and constraints.
