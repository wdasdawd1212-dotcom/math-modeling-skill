# CUMCM A workflow

Treat A as the top-level branch. Use mechanism, geometry, numerical simulation, and design optimization as the default lens, then select the subtype that actually controls the claim.

## A1. Translate the system

1. Draw the physical or geometric scene and define coordinate frames, states, controls, parameters, units, initial conditions, and hard limits.
2. Separate supplied laws and measurements from introduced assumptions.
3. Build the smallest forward model that can reproduce the requested quantity.
4. Identify the decision layer only after the forward model is testable.

## A2. Select the subtype

| Dominant structure | Load | Corpus anchors |
|---|---|---|
| Heat, force, oscillation, energy, continuous state | [physical-dynamics.md](physical-dynamics.md) | P01, P05 |
| Coordinates, rigid links, collision, visibility, event time | [geometry-coverage.md](geometry-coverage.md) | P03, P09, P11 |
| Monte Carlo or expensive evaluator inside design search | [simulation-design.md](simulation-design.md) | P07, P11 |

Allow one secondary subtype. For example, use geometry as primary and simulation design as secondary when a trajectory determines stochastic coverage.

## A3. Build in layers

1. Validate transformations, governing equations, or geometric predicates on analytic and synthetic cases.
2. Establish mesh, step-size, sample-count, or event-time convergence.
3. Calibrate parameters with identifiable data and preserve a validation slice when observations exist.
4. Optimize only over a forward model that has passed the numerical gates.
5. Re-evaluate finalists at higher fidelity and recompute every hard constraint.
6. Report best-found rather than optimal unless a certificate exists.

## A4. Required figure package

- System or model schematic: use `$excalidraw-skill`; show only entities, variables, and causal/kinematic relations used by the model.
- Geometry/trajectory/state figure: plot the actual computed path or state, with units and boundary conditions.
- Numerical credibility figure: convergence, residual, conservation balance, or Monte Carlo interval.
- Design evidence figure: sensitivity, feasible region, Pareto front, or optimization trace with a baseline.

Use [publication-figures.md](publication-figures.md) for styling and export. Do not draw synthetic curves that are not produced by a recorded run.

## A5. Paper narrative

Write in the order `scene -> assumptions -> forward model -> numerical validation -> design decision -> robustness -> limitation`. Explain each figure at the point where it answers a modeling question; do not create a detached gallery.
