# Risk, small-sample, and biomedical decisions

Use this family for probability, classification, subtype, threshold, risk ranking, or longitudinal biomedical decisions with limited, noisy, imbalanced, grouped, or censored observations.

## Required workflow

1. Define the unit of prediction and the cost of false positives, false negatives, and deferral.
2. Split by person, enterprise, batch, or time before feature construction. Keep related records in one split.
3. Audit missingness, censoring, imbalance, repeated measurements, and post-outcome leakage.
4. Fit an interpretable baseline such as logistic regression, a scorecard, or a simple survival/mixed model.
5. Compare at most two justified alternatives under nested or group-aware validation.
6. Calibrate probabilities and choose thresholds on validation data using the stated cost or service objective.
7. Quantify uncertainty and subgroup performance; keep prediction separate from causal or clinical claims.

## Mandatory gates

- **Leakage gate:** no future, post-outcome, entity-duplicate, or full-dataset preprocessing leakage.
- **Split gate:** use group, time, or nested cross-validation as the data-generating process requires.
- **Calibration gate:** report reliability or Brier score when probabilities drive decisions.
- **Imbalance gate:** include precision-recall, class-specific recall, and cost-sensitive metrics; accuracy alone is insufficient.
- **Stability gate:** show feature/cluster/threshold stability across resamples.
- **High-stakes gate:** state non-clinical/non-causal limits and include an abstain or human-review region when appropriate.

## Preferred evidence

Save split manifests, preprocessing fitted only on training folds, calibration curves, confusion matrices at chosen thresholds, bootstrap intervals, subgroup metrics, and decision-cost curves.

## Corpus anchors

- P02 combines enterprise risk scoring with credit allocation; a composite score must not be presented as a calibrated default probability.
- P06 applies classification and clustering to small compositional archaeological data; log-ratio features and nested validation are important upgrades.
- P12 uses longitudinal biomedical modeling, clustering, and classification; patient-level splits, censoring, imbalance, and threshold calibration are central.

When predicted risk feeds a constrained allocation, also load [robust-allocation.md](robust-allocation.md).
