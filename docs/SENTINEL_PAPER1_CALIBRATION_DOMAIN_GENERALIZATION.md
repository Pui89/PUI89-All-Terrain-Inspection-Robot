# Sentinel Paper 1 — Calibrated Uncertainty & Cross-Environment Implementation

**Status:** IMPLEMENTED AS RESEARCH UTILITIES; NOT YET TESTED IN THIS REPOSITORY; NO MODEL TRAINING OR DATASET APPROVAL CLAIMED.

## Research objective

Evaluate whether a reliability-aware terrain perception system can identify when its predictions are unreliable and retain performance on environments withheld entirely from training.

Proposed working title:

> Reliability-Guided Automatic Label Generation and Calibrated Uncertainty for Cross-Environment Quadruped Terrain Traversability Assessment

## 1. Calibrated uncertainty

Implementation in `sentinel_perception/research_metrics.py`:

- `fit_temperature`: deterministic scalar temperature fitting by validation-set negative log-likelihood.
- `softmax`: stable temperature-scaled probabilities.
- `expected_calibration_error`: top-label equal-width-bin ECE.
- `multiclass_brier_score`: multiclass Brier score.
- `risk_coverage_curve`: selective risk as low-confidence observations are abstained from.

**Protocol:** train the base model on training environments; fit temperature only on a separate calibration/validation partition drawn from training environments; freeze the temperature and abstention policy before evaluating held-out environments. Never tune thresholds on the test environment.

**Abstention:** choose a confidence/uncertainty threshold on the calibration partition to meet a predeclared risk or coverage target. At inference, return `ABSTAIN_REVIEW` for observations below the threshold or with invalid/missing required modalities. This research utility reports the curve; it does not authorize robot motion.

## 2. Cross-environment generalization

- `leave_one_environment_out` creates deterministic leave-one-environment-out folds.
- Every record from the held-out environment stays in test.
- Source-group IDs are checked so one route/session/site group cannot leak across environments.
- Report each held-out environment separately and the macro-average across environments.

Minimum metadata per record:

| Field | Meaning |
|---|---|
| `environment_id` | Site/terrain/environment domain |
| `source_group_id` | Route, recording session, sequence or physical scene identity |
| `asset_id` | Unique media item identifier |
| `rights_status` | Must pass PUI89 commercial AI-training rights gate before training |
| `label_origin` | `auto_pseudo_label`, `sensor_derived`, `synthetic` or `independent_reference` |

Automatic/pseudo-labels are not independent ground truth. Keep their provenance explicit. Evaluate label quality against independent reference data; do not relabel predictions as ground truth.

## 3. Required experiment matrix

1. In-domain baseline: random image split only as a diagnostic, never as the primary generalization claim.
2. Leave-one-environment-out evaluation: one entire environment held out per fold.
3. Calibration comparison: uncalibrated vs temperature-scaled.
4. Selective prediction: risk-coverage curves and risk at predeclared coverage levels.
5. Ablations: remove calibration; remove abstention; compare single-modality vs multimodal where matched modalities exist.
6. Stress tests: low light, blur, occlusion, slope/roughness changes and missing/corrupted sensors, only when those conditions are represented and documented.

Report macro-F1, balanced accuracy, per-class precision/recall, ECE, Brier score, risk-coverage, and per-environment results. Include confidence intervals across independent environments/seeds where sample size permits.

## 4. Data and governance gates

- No manual image/video annotation. Automatic labels remain provisional.
- Training data must pass asset-level provenance, privacy and commercial AI-training rights checks.
- Independent reference labels or measurements are required for defensible evaluation; they must not be generated from the evaluated model.
- Keep real, simulated and synthetic data separate in all reports.
- No downloads, installations, paid services, cloud GPU, robot actuation or field validation are performed by these utilities.
- No claim of Q1 acceptance or novelty is made; novelty requires a current literature review and comparative experiments.

## 5. Reproducibility

Record dataset/version/hash, environment split manifest, model/checkpoint hash, calibration split, temperature, abstention threshold, random seed, code revision, metrics, hardware and limitations for every run.

## 6. Verification status

- Code and unit tests added: implementation is committed on a research branch.
- Tests: NOT YET RUN.
- Model training: NOT RUN.
- Approved Sentinel training assets: NOT ESTABLISHED by this change.
- Physical robot testing: NOT RUN.
