# CUMCM C workflow

Treat C as the top-level branch. Use data audit, statistical learning, forecasting, evaluation, and constrained decision-making as the default lens, then select the subtype that owns the final claim.

## C1. Reconstruct the data-generating process

1. Define entity, timestamp, target, decision time, groups, repeated measurements, and units.
2. Audit missingness, duplicates, censoring, stockouts, imbalance, temporal order, and leakage.
3. Split before fitting preprocessing. Use group- or time-aware validation when records are related.
4. Distinguish description, prediction, clustering, causal interpretation, and decision optimization.

## C2. Select the subtype

| Dominant structure | Load | Corpus anchors |
|---|---|---|
| Risk, classification, clustering, threshold, small sample | [risk-small-sample.md](risk-small-sample.md) | P02, P06, P12 |
| Demand/supply forecast feeding price, inventory, or scheduling | [forecast-operations.md](forecast-operations.md) | P04, P08 |
| Multi-period allocation, integrality, coupling, uncertainty | [robust-allocation.md](robust-allocation.md) | P02, P04, P10 |

Allow one secondary subtype. For example, use risk as primary and robust allocation as secondary when default probability feeds credit decisions.

## C3. Build in layers

1. Establish an interpretable baseline before complex models.
2. Evaluate with the split that matches deployment: rolling origin, grouped folds, nested CV, or held-out scenarios.
3. Calibrate probabilities or intervals when predictions feed decisions.
4. Convert predictions into an explicit loss, profit, service, or allocation objective.
5. Backtest the full policy, not just prediction error, against a simple feasible policy.
6. Stress missing data, thresholds, scenarios, weights, and distribution shift.

## C4. Required figure package

- Data structure or decision tree: use `$excalidraw-skill` only when relationships are easier to understand visually.
- Data audit figure: distribution, composition, temporal coverage, missingness, or group balance.
- Model evidence figure: rolling forecast, calibration, precision-recall/confusion matrix, cluster stability, or residual diagnostics.
- Decision evidence figure: cost-service tradeoff, robust frontier, inventory trace, allocation map, or scenario distribution.

Use [publication-figures.md](publication-figures.md) for styling and export. Show raw observations or uncertainty wherever aggregation could hide instability.

## C5. Paper narrative

Write in the order `data provenance -> audit -> question-specific baseline -> validated model -> decision rule -> stress test -> limitation`. Avoid listing algorithms without explaining what decision each one supports.
