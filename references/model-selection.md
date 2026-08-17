# Model selection map

Use the problem structure—not keyword matching—to choose a family. Establish a simple baseline first.

| Problem structure | Credible baseline | Stronger candidates | Mandatory checks |
|---|---|---|---|
| Tabular prediction | regularized linear/logistic model | tree ensembles, calibrated boosting | leakage, grouped or stratified split, calibration |
| Time-series forecast | seasonal naive, drift | ETS/ARIMA, state space, feature-based boosting | rolling-origin evaluation, horizon-wise error |
| Ranking or composite score | transparent normalized weighted sum | entropy/CRITIC weights, TOPSIS, outranking | weight and normalization sensitivity, rank stability |
| Constrained allocation/routing | greedy or relaxed bound | LP/MILP, network flow, dynamic programming, heuristics | feasibility, gap/bound, runtime, scenario stress |
| Graph propagation/importance | degree or shortest-path baseline | centrality, diffusion, community or flow models | direction/weight semantics, disconnected nodes |
| Dynamical mechanism | equilibrium or simple difference equation | ODE/SDE, system dynamics, agent-based model | parameter identifiability, stability, uncertainty |
| Clustering/segmentation | rule-based grouping or k-means | GMM, hierarchical, density methods | scale, stability, interpretability, external validity |
| Anomaly detection | domain thresholds | robust statistics, isolation methods, change points | false-positive cost, temporal contamination |
| Spatial problem | distance/rate baseline | spatial regression, interpolation, location-allocation | coordinate system, spatial autocorrelation, edge effects |

## Selection rules

1. Match the evaluation metric to the real decision cost. Report at least one interpretable secondary metric.
2. Prefer a mechanism model when intervention or extrapolation is central; prefer an empirical model when predictive performance inside the observed regime is central.
3. Add complexity only when validation shows a material gain or the richer model answers a necessary question.
4. Do not use AHP, entropy weights, TOPSIS, neural networks, or genetic algorithms by default. Explain why their assumptions and tradeoffs fit.
5. For small data, invest in uncertainty, domain constraints, and validation design before model capacity.

## Candidate memo

Before coding, record one short row per candidate:

`model | role | assumptions | data need | metric | failure test | complexity cost`

Choose one baseline, one primary model, and optionally one contrasting model.
