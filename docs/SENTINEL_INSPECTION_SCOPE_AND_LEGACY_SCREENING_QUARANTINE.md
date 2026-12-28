# Sentinel Inspection Scope and Legacy Screening Quarantine

**Status: proposed remediation on a review branch; not merged.**

## Product mission authority

Sentinel is a human-supervised quadruped for industrial, infrastructure, logistics and selected outdoor inspection. Supported software scope is inspection evidence, terrain/obstacle context, anomaly cues and sensor health. The following are explicitly outside scope: narcotics detection/screening, X-ray screening, chemical identification, forensic spectra, autonomous enforcement and unattended hazardous entry.

## Legacy package quarantine

The historical `narcotics_platform` namespace and its screening/open-set classes are legacy research material. They are not a Sentinel product capability and must not be integrated into the Sentinel product runtime, adapter registry, public feature claims, field mission or product acceptance evidence. The presence of old source files is not evidence of current product scope. Before a release can be accepted, maintainers must either move this code to a clearly isolated archival namespace or remove it through a separately reviewed migration, update all imports and tests, and demonstrate that the inspection runtime has no dependency on it.

This branch begins a limited cleanup by changing generic fusion fixtures to inspection-domain labels and changing the empty-fusion abstention label to `unknown_inspection_state`. It does not yet complete the legacy package migration. Therefore Sentinel remains BLOCKED for product-level AI acceptance.

## Sensor quality contract

Each mission must provide an approved sensor profile that distinguishes required from optional modalities. Missing required modalities block use. Missing optional modalities are reported but do not independently block use. If a mission requires calibration metadata, the caller must enable calibration-ID presence checks. An ID alone does not prove calibration validity, expiry, traceability or metrological suitability.

## Fusion limitations

The current implementation remains a deterministic weighted-vote baseline. It does not implement calibrated probabilistic fusion, cross-modal timestamp alignment, spatial registration, correlated-error modelling or learned fusion. It must not be described as a validated multimodal model.

## Acceptance conditions

1. Complete legacy screening quarantine/migration and remove Sentinel product tests that assert narcotics-specific classes.
2. Approve required/optional sensor profiles for each Sentinel mission.
3. Add calibration validity/expiry and sensor-configuration traceability.
4. Add temporal alignment and duplicate/correlated evidence controls.
5. Execute native tests from a pinned checkout and retain raw logs.
6. Validate against rights-cleared inspection datasets and supervised field tests before any operational claim.
