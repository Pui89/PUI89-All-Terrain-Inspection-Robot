# PUI89 Sentinel — Shared AI Core Capability/Test Integration v1.0

**Status:** Mapped to the central PUI89 register; capability specifications only. No model is claimed trained or product-validated.

## Canonical source

- Central register: [PUI89 60 Capability / 6 Product / 12 Q1 Topic Test Register](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/research/360-capability-test-register-20261209/config/pui89_60_capability_test_register.v1.json)
- Human-readable register: [Capability-to-Test Register](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/research/360-capability-test-register-20261209/docs/training/PUI89_60_CAPABILITY_TEST_REGISTER_V1.0.md)
- Shared model registry: [12-topic model registry](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/config/pui89_shared_ai_model_registry.v1.json)
- Product identity source: [Master Product Registry](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/config/pui89_master_product_registry.v1.json)

## Product-specific research topics

- **S01 / P05:** Multimodal Terrain-State Estimation and Slip-Aware Locomotion for a Quadruped Inspection Robot
  - Shared model: `pui89-s01-multimodal_terrain_state_estimation-v1`
  - Training status: NOT_TRAINED; evaluation: NOT_RUN; validation: NOT_VALIDATED.
- **S02 / P06:** Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection
  - Shared model: `pui89-s02-temporal_balance_event_prediction-v1`
  - Training status: NOT_TRAINED; evaluation: NOT_RUN; validation: NOT_VALIDATED.

## 60 capability slots

The central taxonomy is reused across the portfolio. This product's 60 rows below explicitly distinguish applicable work from out-of-scope capabilities; `NOT_APPLICABLE_SCOPE_BOUNDARY` is not a missing implementation and must not be represented as a product feature.

| Capability ID | Applicability | Topic route | Shared model route | Synthetic test cases |
|---|---|---|---|---:|
| VIS-01 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-02 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-03 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-04 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-05 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-06 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-08 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-09 | NOT_APPLICABLE_SCOPE_BOUNDARY | — | — | 0 |
| VIS-10 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-11 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-12 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-13 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-14 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-15 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-16 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| VIS-17 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-01 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-02 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-03 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-04 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-05 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-06 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-07 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-08 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-09 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-10 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-11 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-12 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-13 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| GEO-14 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| TMP-01 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-02 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-03 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-04 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-05 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-06 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-07 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| TMP-08 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| MUL-01 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| MUL-02 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| MUL-03 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| MUL-04 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| MUL-05 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| MUL-06 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-01 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-02 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-03 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-04 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-05 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| ROB-06 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| SYS-01 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SYS-02 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SYS-03 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SYS-04 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SYS-05 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SYS-06 | APPLICABLE_SPECIFIED | S01 | pui89-s01-multimodal_terrain_state_estimation-v1 | 4 |
| SAFE-01 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| SAFE-02 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| SAFE-03 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |
| SAFE-04 | APPLICABLE_SPECIFIED | S02 | pui89-s02-temporal_balance_event_prediction-v1 | 4 |

## Model and safety boundary

- Applicable capability rows route to one of this product's two existing topic model designs in Shared AI Core; candidate specialist families and their licence states are recorded in the central register.
- External model/code/checkpoint candidates remain licence-review-required. Pretrained weights are prohibited by current PUI89 policy; use random initialization only after rights, data and topic approvals.
- No China-origin or China-controlled model, code, dataset, cloud, hardware or upstream dependency.
- Unknown evidence, stale sensor input or conflicting observations must result in explicit abstention/UNKNOWN, not an invented safe state.
- Product-specific human authority remains in force: human operator supervises the quadruped; no autonomous hazardous entry or enforcement.

## Data rights and training

No file-level approved real dataset is evidenced by the central register. This product has no training authorization from this document. Keep incoming files in quarantine; verify exact-file commercial and ML-training rights, creator, source, origin/control, privacy/consent, SHA-256, annotation QA and group-disjoint splits before approval. Synthetic tests are never training data.

**Current maturity:** DOCUMENTED / SPECIFIED only. No new trained weights, physical integration, field validation or certification is claimed.
