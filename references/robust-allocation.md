# Multi-period robust allocation

Use this family when resources, suppliers, land, credit, transport, capacity, or schedules must be allocated across entities and periods under hard constraints and uncertainty.

## Required workflow

1. Write sets, indices, parameters, decision variables, objective terms, and every constraint in a data dictionary.
2. Build and solve a deterministic small instance that can be checked by hand.
3. Encode balance, capacity, logical, rotation, minimum/maximum, and integrality constraints explicitly.
4. Define uncertainty with scenarios, distributions, intervals, or an uncertainty set backed by data or stated policy.
5. Select stochastic, chance-constrained, or robust optimization according to the decision guarantee; declare the uncertainty budget.
6. Compare with simple feasible heuristics and the deterministic nominal plan.
7. Recompute every constraint from the exported solution and evaluate held-out stress scenarios.

## Mandatory gates

- **Index gate:** dimensions and index domains match source data.
- **Feasibility gate:** report maximum residual by constraint family and integrality violations.
- **Accounting gate:** objective components independently recompute from the exported decision table.
- **Uncertainty gate:** scenario generation or uncertainty bounds are documented and reproducible.
- **Robustness gate:** show cost versus protection/service tradeoffs across uncertainty budgets.
- **Solver gate:** record solver, status, runtime, bound, and optimality gap; use "best found" if no certificate exists.

## Preferred evidence

Save a machine-readable decision table, constraint-audit table, objective decomposition, scenario outcomes, price of robustness, solver logs, and comparison with baseline policies.

## Corpus anchors

- P02 turns enterprise risk information into constrained credit allocation.
- P04 combines supplier selection, ordering, and transport decisions.
- P10 formulates multi-period crop planning with mixed-integer and robust elements.

When a forecast supplies the uncertain parameters, also load [forecast-operations.md](forecast-operations.md). Keep forecast validation and decision-policy validation separate.
