# Sentinel Legacy Screening Archive — Not Active Product Scope

**Status:** Historical material retained for traceability only.  
**Current product:** PUI89 Sentinel — All-Terrain Inspection Robot Dog.

The active Sentinel product is a human-supervised quadruped for authorised environmental, industrial, infrastructure, logistics and selected outdoor inspection. Narcotics detection/screening, X-ray screening or payloads, related datasets/forensic spectra, chemical identification and enforcement are explicitly excluded from the current product.

## Legacy material

The following repository paths are historical screening-era artefacts. They must not be used as current Sentinel requirements, product claims, model approvals, datasets, manufacturing specifications or research scope without a separately approved new project and lawful review.

Historical documents: docs/CONCEALED_OBJECT_SCREENING_ROADMAP.md, docs/MULTIMODAL_SCREENING_ROBOT_CONCEPT.md, docs/PUI89_SCREENING_MODEL_ADAPTER.md, docs/REAL_SCREENING_DATASET_PLAN.md, docs/SCREENING_PRODUCT_READINESS.md, docs/SENTINEL_MOBILE_XRAY_ENGINEERING_SPEC_V0.1.md.

Retired workflows (removed from active automation in this change): .github/workflows/narcotics-simulation-evaluation.yml, .github/workflows/pui89-screening-adapter.yml, .github/workflows/screening-regression.yml, and .github/workflows/pui89-simulation-benchmark.yml. The latter ran the preserved screening-era simulation/scenarios.json and was not a Sentinel quadruped benchmark.

Historical code/schema/assets include src/narcotics_platform/, robot/ros2/narcotics_robot/, robot/urdf/screening_robot.urdf, schemas/screening_event.schema.json, tools/pui89_screening_model_adapter.py, tests/test_screening.py, tests/test_pui89_screening_model_adapter.py and screening-era examples/media.

## Preservation and controls

- Files are retained to preserve repository history and avoid destructive deletion.
- Their presence does not mean the functionality is active, approved, safe, validated or supported.
- Do not import, run, train, publish, deploy or connect these artefacts to the current inspection robot.
- Existing workflow definitions are not disabled or deleted by this documentation change. Their triggers and permissions, and any required archival or deactivation, must be reviewed separately before use.
- Any future decision to remove or reactivate historical artefacts requires an explicit owner-reviewed change, impact assessment and rights/security review.

The current product README, product engineering standard, quality roadmap and safety gates define the active inspection scope.
