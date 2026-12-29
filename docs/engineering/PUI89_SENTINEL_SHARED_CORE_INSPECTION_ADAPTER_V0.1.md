# Sentinel Shared AI Core Adapter — Active Inspection Scope v0.1

**Status:** IMPLEMENTED ON FEATURE BRANCH; 6 isolated regression tests passed; not merged and not physically validated.

## Active product boundary

The active product is **PUI89 Sentinel — All-Terrain Inspection Robot Dog**, a human-supervised quadruped for authorised industrial, infrastructure, logistics and selected outdoor inspection. Narcotics detection, X-ray screening, chemical identification, forensic spectra and enforcement are legacy scope and are excluded from the current product.

## Adapter files

- `tools/pui89_sentinel_inspection_adapter.py` — synthetic inspection fixture intake and Shared AI Core v0.1 mapping.
- `tests/test_pui89_sentinel_inspection_adapter.py` — regression tests for domain identity, modality allowlist, legacy-scope rejection, physical-command rejection, evidence provenance and schema invariants.
- Reuses `tools/pui89_project_adapter_common.py` for synthetic evidence lineage and no-physical-actuation controls.
- Uses repository-local `schemas/v0.1/observation.schema.json` and `action-proposal.schema.json`.

## Contract

The adapter emits a Shared AI Core Observation and advisory-only ActionProposal. Quality remains `unknown`; source type is `simulation`; execution authority is always false; human review remains required. It rejects non-synthetic evidence, invalid timestamps, X-ray/chemical modalities, legacy narcotics/forensic/enforcement fields and physical command fields.

## Test result and limits

The six-test isolated harness passed against the fetched adapter/common-helper logic and the repository's schema invariants. The full Sentinel repository suite, ROS 2/Gazebo, HIL, hardware and field tests were not run. This adapter is not a sensor driver, detector, safety controller, autonomous gait controller or evidence of all-terrain performance.

## Release

This branch is not merged. No physical prototype, sensor integration, mission safety validation or product release is claimed.
