# Physics, mechanism, and dynamic control

Use this family when the central claim depends on conservation laws, forces, heat or mass transfer, oscillation, or a differential-equation state trajectory.

## Required workflow

1. Define states, inputs, parameters, units, sign conventions, initial conditions, and boundary conditions.
2. Draw the force, energy, or flow balance before writing the governing equations.
3. Derive the simplest credible mechanism model. Add empirical terms only when their meaning and identification data are explicit.
4. Implement a reference solver and a coarser independent check, such as an analytic limiting case, equilibrium solution, or alternate discretization.
5. Calibrate only identifiable parameters. Separate calibration data from validation data when observations exist.
6. Optimize controls only after the forward model passes numerical and physical checks.
7. Stress the result over uncertain parameters, initial conditions, and control bounds.

## Mandatory gates

- **Dimensional gate:** every equation is unit-consistent.
- **Sign gate:** forces, fluxes, and work use one declared convention.
- **Limit gate:** the model reduces correctly when damping, forcing, or another key term tends to zero.
- **Convergence gate:** halve the time or mesh step until the reported decision is stable.
- **Balance gate:** report mass, energy, momentum, or equation residuals where applicable.
- **Optimization gate:** compare multiple starts and a simple feasible control; report feasibility separately from objective value.

## Preferred evidence

Save state trajectories, residual curves, convergence tables, calibrated-parameter intervals, sensitivity plots, and a feasible-control table. Call a solution "best found" unless the solver and formulation establish optimality.

## Corpus anchors

- P01 models a reflow furnace with a heat equation, finite differences, calibration, and constrained process optimization.
- P05 models a wave-energy device with coupled ODEs, Runge-Kutta integration, and power optimization.

When the forward evaluation is stochastic or very expensive, also load [simulation-design.md](simulation-design.md).
