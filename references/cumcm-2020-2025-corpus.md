# CUMCM 2020-2025 A/C exemplar corpus

Use these papers as worked evidence, not as recipes or proof that a method is correct. The corpus has one A and one C paper for every year from 2020 through 2025.

## Source-quality legend

- **Repo-level award corpus**: the aggregate repository describes its collection as reference award papers, but does not independently prove the award level of every file.
- **Author award claim**: the paper repository explicitly states an award; treat this as a repository claim unless official evidence is also supplied.
- Do not copy paper text, figures, or formulas into a new submission. Cite sources and rebuild the reasoning for the current problem.

## Paper-level adaptations

### P01 - 2020A furnace temperature curve

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2020A炉温曲线/2020A炉温曲线论文.pdf) - repo-level award corpus.
- Observed chain: heat-transfer PDE, convective boundary, implicit finite difference, least-squares calibration, constrained single/multi-objective optimization.
- Reuse for: physical process and control problems with known governing laws.
- Strengthen with: mesh/time-step convergence, parameter identifiability, residual analysis, feasibility margins, and a deterministic optimization baseline.

### P02 - 2020C SME credit decisions

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2020C中小微企业的信贷决策/2020C中小微企业论文.pdf) - repo-level award corpus.
- Observed chain: invoice cleaning, entropy-TOPSIS score, response fitting, neural prediction, nonlinear credit allocation, shock scenarios.
- Reuse for: risk prediction linked to constrained resource allocation.
- Strengthen with: time/group splits, probability calibration, asymmetric-cost metrics, uncertainty in shocks, and robust/stochastic allocation. Do not substitute a composite score for default probability.

### P03 - 2021A FAST radio telescope

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2021A射电望远镜/2021A射电望远镜论文.pdf) - repo-level award corpus.
- Observed chain: parametric paraboloid, coordinate transform, constraint filtering, weighted search, reflected-area overlap.
- Reuse for: geometric calibration and actuator-constrained surface design.
- Strengthen with: transform round-trip tests, numerical constraint residuals, Pareto/weight sensitivity, analytic overlap cases, and explicit approximation error.

### P04 - 2021C raw-material ordering and transport

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2021C原材料的订购与运输/2021C.pdf) - repo-level award corpus.
- Observed chain: supplier indicators/ranking, Monte Carlo supply scenarios, dynamic allocation, carrier preference, 0-1 transport planning.
- Reuse for: uncertain supply-chain planning.
- Strengthen with: held-out weeks, stock-flow conservation, chance/scenario constraints, infeasibility diagnostics, and cost-versus-service baselines.

### P05 - 2022A wave-energy maximum power

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2022A波浪能最大输出功率OK/2022A波浪能.pdf) - repo-level award corpus.
- Observed chain: coupled Newtonian ODEs, RK4 simulation, steady-state average power, variable-step search and simulated annealing.
- Reuse for: coupled dynamic systems and parameter design.
- Strengthen with: unit/sign checks, equilibrium verification, step-size convergence, transient removal, energy balance, multiple starts, and multiple forcing scenarios.

### P06 - 2022C ancient-glass composition

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2022C古代玻璃制品成分分析/2022C古代玻璃论文.pdf) - repo-level award corpus.
- Independent triangulation: [national-second-prize repository claim](https://github.com/Rachel1771/2022CUMCM).
- Observed chain: association tests, weathering reconstruction, feature screening, tree/SVM classification, k-means subtyping, PCA/correlation comparison.
- Reuse for: small compositional datasets combining scientific interpretation, prediction, and clustering.
- Strengthen with: log-ratio methods, nested validation, leakage-safe screening, bootstrap cluster stability, permutation tests, and calibrated uncertainty.

### P07 - 2023A heliostat field

- [Paper on GitHub](https://github.com/linggm3/2023_CUMCM_National-First-Prize/blob/main/定日镜场优化设计模型.pdf) - author repository claims national first prize.
- Observed chain: Monte Carlo ray tracing, structured concentric layout, bilevel/coordinate search.
- Reuse for: expensive simulation plus spatial design.
- Strengthen with: Monte Carlo confidence intervals and sample convergence, analytic ray tests, layout baselines, multiple starts, and honest local-optimum language.

### P08 - 2023C vegetable pricing and replenishment

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2023C蔬菜类商品的自动定价与补货决策/2023C蔬菜类商品的自动定价与补货决策论文.pdf) - repo-level award corpus.
- Contrast repository: [Shanghai provincial-second claim with code](https://github.com/kalipolis/CUMCM2023_C).
- Observed chain: temporal patterns, several forecast candidates, price-demand relation, price/replenishment optimization.
- Reuse for: forecast-then-optimize retail decisions.
- Strengthen with: rolling-origin evaluation, seasonal-naive baseline, stockout/censoring treatment, causal caveat for price elasticity, predictive intervals, and verified display/item constraints.

### P09 - 2024A bench-dragon kinematics

- [Paper on GitHub](https://github.com/cny123222/CUMCM-2024A-Bench-Dragon/blob/main/OurPaper.pdf) - author repository claims national first prize and modeling-star recognition.
- Observed chain: spiral kinematics, recursive rigid-chain state, collision predicate, event bracketing/bisection, pitch/speed design.
- Reuse for: articulated geometry, collision, and event-time problems.
- Strengthen with: analytic versus finite-difference velocity tests, complete collision predicates, proof that broad-phase pruning is safe, and numerical error bounds.

### P10 - 2024C crop planting strategy

- [Paper on GitHub](https://github.com/yan-fanyu/CUMCM-Paper-And-SourceCode/blob/main/2024C种植策略/2024C-种植策略.pdf) - repo-level award corpus.
- Observed chain: multi-period MILP, rotation/land/season constraints, uncertain demand/yield/cost/price, substitution/complementarity adjustments.
- Reuse for: multi-period robust resource allocation.
- Strengthen with: a precise uncertainty set/budget, constraint recomputation, nominal-versus-robust tradeoffs, held-out scenarios, solver gap, and evidence for any asserted correlations.

### P11 - 2025A smoke-screen deployment

- [Paper on GitHub](https://github.com/Yipintianxia-MiddleRingRoad/2025CUMCM_Provincial_first_prize_YYL_ZCY_LJT/blob/main/2025国赛_四川省一_论文PDF_YYL_ZCY_LJT.pdf) - author repository claims Sichuan provincial first prize.
- Observed chain: piecewise trajectories, line-of-sight occlusion, continuous/disconnected time-set measure, event search, mixed assignment/control heuristics.
- Reuse for: multi-agent trajectory, geometric coverage, and scheduling.
- Strengthen with: boundary-case geometry tests, time/space sampling convergence, all kinematic/resource constraints, repeated seeds and baselines, best-found language, and wind/trajectory stress cases.

### P12 - 2025C NIPT timing and anomaly detection

- [Paper on GitHub](https://github.com/amdilo2025/-/blob/main/我的论文.pdf) - repository description claims a provincial award without naming the level.
- Observed chain: GAM trend modeling, BMI grouping/timing, measurement perturbation, SVM/random-forest anomaly classification.
- Reuse for: repeated-measure threshold timing and rare-event classification only as a competition workflow.
- Strengthen with: patient-level splits, mixed-effects/survival alternatives, censoring, imbalance-aware metrics, calibration, validation-only threshold tuning, confidence intervals, and an explicit no-clinical-use disclaimer.

## Corpus-level lesson

The A/C letter does not define a stable model family. Route by governing structure, data-generating process, decision variables, constraints, uncertainty, and validation needs. Borrow decomposition patterns; independently justify every assumption and model.
