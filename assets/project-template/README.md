# {{PROJECT_TITLE}}

> Status: scaffolded. Replace every `TODO` with evidence from an executed run.

## Decision and result

**Problem.** TODO: state the real decision or prediction in two sentences.

**Result.** TODO: state one numerical result, its evaluation setting, and its uncertainty or limitation.

**Why trust it.** TODO: name the baseline, split/validation design, and robustness check.

## System flow

```mermaid
flowchart LR
    A[Problem and raw data] --> B[Structured specification]
    B --> C[Data audit]
    C --> D[Baseline and candidate models]
    D --> E[Validation and robustness]
    E --> F[Figures, evidence ledger, report]
```

## Reproduce

```powershell
python -m pip install -e ".[dev]"
math-model --input data/raw/<file.csv> --output results/run_metadata.json
python -m pytest
```

## Repository map

- `problem.md`: objectives, variables, assumptions, constraints, and acceptance tests.
- `configs/`: run configuration outside notebook state.
- `src/modeling_solution/`: reusable pipeline and model code.
- `tests/`: formula, edge-case, and smoke tests.
- `results/`: generated metrics, tables, and figures.
- `report/`: final write-up and claim-to-evidence ledger.

## Human and AI responsibilities

TODO: state what AI proposed or generated, what the author verified, and which modeling judgments remained human decisions.

## Limitations

TODO: list the most consequential data, assumption, generalization, and deployment limits.
