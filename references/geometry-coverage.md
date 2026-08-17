# Geometry, kinematics, collision, and coverage

Use this family when coordinates, rigid links, trajectories, visibility, interception, collision, spatial coverage, or event time determine the answer.

## Required workflow

1. Fix coordinate frames, handedness, angle definitions, units, and transformation order.
2. Express geometry with explicit primitives: points, segments, polygons, rays, surfaces, and time-parameterized poses.
3. Derive positions first, then velocities or event functions. Prefer analytic derivatives when feasible.
4. Separate a deterministic geometry kernel from search, plotting, and heuristics.
5. Detect events by bracketing and refinement; do not rely on visual inspection or a single coarse time grid.
6. Optimize only with a complete feasibility predicate for collision, occlusion, and boundary conditions.
7. Verify candidate solutions with a denser independent pass.

## Mandatory gates

- **Frame gate:** forward and inverse transforms round-trip within tolerance.
- **Primitive gate:** each distance, intersection, and inclusion routine passes synthetic edge cases.
- **Boundary gate:** touching, tangent, collinear, endpoint, and zero-length cases have declared semantics.
- **Event gate:** event times are stable under smaller spatial/time steps.
- **Completeness gate:** pruning cannot discard a true collision or visible/covered event, or is labeled heuristic.
- **Kinematics gate:** analytic velocities agree with finite differences away from singularities.

## Preferred evidence

Save coordinate definitions, geometry unit tests, event brackets and residuals, collision witnesses, coverage timelines, and error-versus-resolution plots. Distinguish exact geometry from sampled approximations.

## Corpus anchors

- P03 uses coordinate transformations, weighted search, and overlap control for a radio-telescope geometry problem.
- P09 uses articulated-chain kinematics, event search, and collision detection.
- P11 combines multi-agent trajectories, occlusion geometry, event-set duration, and heuristic search.

When each design is scored by Monte Carlo or another expensive evaluator, also load [simulation-design.md](simulation-design.md).
