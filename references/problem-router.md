# Problem-family router

Classify the mathematical structure before selecting algorithms. Assign one primary family and at most one secondary family. Do not route from the A/C letter or topic words alone.

## Structural checklist

Answer these from the prompt and data:

1. Are there governing physical laws, continuous states, forces, flows, or differential equations?
2. Are coordinates, shapes, visibility, collision, rigid links, trajectories, or event times central?
3. Is a single objective evaluation expensive, stochastic, or simulation-based?
4. Is the main output a probability, class, subtype, risk, threshold, or diagnosis from limited/noisy observations?
5. Must future demand, price, load, or supply be forecast before making a decision?
6. Are decisions indexed by entity, resource, location, and/or multiple periods with hard constraints?
7. Are repeated measurements, censoring, severe class imbalance, or high-stakes errors present?
8. Are uncertainty and worst-case/service-level guarantees part of the actual decision?

## Routing table

| Dominant structure | Primary family | Read |
|---|---|---|
| Governing equations and control parameters | Physics/mechanism and dynamic control | [physical-dynamics.md](physical-dynamics.md) |
| Shape, motion, visibility, collision, coverage, event time | Geometry, kinematics, collision, and coverage | [geometry-coverage.md](geometry-coverage.md) |
| Expensive stochastic evaluator inside a design search | Simulation plus constrained design | [simulation-design.md](simulation-design.md) |
| Small/noisy classification, risk, subtype, threshold, repeated measures | Risk, small-sample, and biomedical decisions | [risk-small-sample.md](risk-small-sample.md) |
| Forecast must feed pricing, inventory, scheduling, or replenishment | Forecast-then-optimize operations | [forecast-operations.md](forecast-operations.md) |
| Multi-period allocation with integrality, coupling, or uncertainty | Multi-period robust allocation | [robust-allocation.md](robust-allocation.md) |

## Common combinations

- Physical simulator + parameter search: physical-dynamics primary, simulation-design secondary.
- Trajectory + stochastic coverage optimization: geometry-coverage primary, simulation-design secondary.
- Risk prediction + credit allocation: risk-small-sample primary, robust-allocation secondary.
- Demand forecasting + inventory/pricing: forecast-operations primary, robust-allocation secondary.
- Longitudinal threshold timing + diagnostic classification: risk-small-sample only; use the repeated-measure/high-stakes branch.

## Route record

Write this before coding:

```text
Primary family:
Secondary family (optional):
Structural evidence from prompt/data:
State variables:
Decision variables:
Hard constraints:
Uncertainty source:
Evaluation split or numerical validation:
Required family gates:
Rejected families and why:
```

If two families score equally, choose the one that owns the final claim. Use the other only for a contained subproblem.
