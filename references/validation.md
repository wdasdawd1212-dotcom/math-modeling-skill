# Validation playbook

## Match checks to the claim

- **Prediction**: out-of-sample metrics, calibration where probabilities matter, subgroup error, residual diagnostics, and comparison with a naive baseline.
- **Forecasting**: rolling-origin evaluation, no future-derived features, per-horizon errors, stability across seasonal regimes.
- **Optimization**: constraint residuals, objective recomputation, comparison with a bound or baseline, solver status, runtime, and scenario stress.
- **Ranking**: perturb weights and normalization, report rank correlation/top-k overlap, test missing indicators and outliers.
- **Simulation**: repeated seeds, confidence or credible intervals, convergence/warm-up diagnostics, parameter sensitivity.
- **Clustering**: resampling stability, multiple seeds, compactness/separation, domain interpretability; never treat a pretty 2-D projection as proof.
- **Mechanism/causal claims**: identification assumptions, placebo or falsification checks, alternative specifications, uncertainty; label purely observational results as associations.

## Minimum robustness bundle

Run all that apply:

1. Baseline comparison.
2. Sensitivity to at least one consequential assumption or parameter.
3. Error or residual analysis.
4. Ablation of a major component.
5. Stress scenario beyond the typical case.
6. Repeated seeds or resamples for stochastic procedures.

## Split discipline

- Split by time for future prediction.
- Split by entity/group when the same entity appears multiple times.
- Fit preprocessing only on training folds.
- Keep a final untouched test set when sample size permits.
- If data are too scarce for a stable holdout, use repeated or nested cross-validation and state the uncertainty.

## Reporting uncertainty

Report the source of uncertainty: sampling, measurement, parameter, model, or scenario. Use intervals or distributions when possible. Do not attach unjustified precision to outputs; round according to input quality and decision relevance.
