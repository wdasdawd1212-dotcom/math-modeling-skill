# Simulation plus constrained design

Use this family when a design, layout, or policy is evaluated by an expensive numerical or stochastic simulator and then searched under constraints.

## Required workflow

1. Define the simulator contract: inputs, outputs, random variables, failure states, units, and constraints.
2. Build a cheap deterministic baseline and small analytic test cases before full simulation.
3. Estimate evaluator noise and cost with repeated runs at fixed designs.
4. Choose a search method that matches continuity, dimensionality, noise, and budget. Do not default to a fashionable metaheuristic.
5. Use common random numbers when comparing stochastic designs and preserve seeds.
6. Separate search evaluations from final high-fidelity verification.
7. Re-evaluate finalists with more samples, tighter resolution, and independent seeds.

## Mandatory gates

- **Truth gate:** the simulator matches analytic or hand-checkable cases.
- **Sampling gate:** report confidence intervals and convergence versus sample count or resolution.
- **Budget gate:** declare evaluation budget, stopping rule, and parallelism.
- **Baseline gate:** compare random search or a simple constructive design with the advanced optimizer.
- **Repeatability gate:** run stochastic optimizers across multiple seeds.
- **Feasibility gate:** verify constraints with the highest-fidelity evaluator, not only a surrogate.

## Preferred evidence

Save seed lists, runtime/evaluation counts, optimizer traces, confidence intervals, repeated-run distributions, feasibility audits, and low- versus high-fidelity comparisons. Report best-found performance and uncertainty together.

## Corpus anchors

- P07 uses Monte Carlo ray tracing and spatial design optimization for a heliostat field.
- P11 uses geometry-derived coverage duration inside a heuristic trajectory search.

If governing equations dominate the scientific claim, use [physical-dynamics.md](physical-dynamics.md) as primary. If geometry defines feasibility, use [geometry-coverage.md](geometry-coverage.md) as primary.
