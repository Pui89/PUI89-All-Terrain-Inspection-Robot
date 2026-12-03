# PUI89 AI Factory Integration — Sentinel

**Integration state:** Proposed integration contract; no dataset/model is approved by this file.

## Product workcell
Retain the four-legged all-terrain inspection robot architecture. Study terrain adaptation, balance, obstacle negotiation, foot contact/slip and recovery after loss of balance. Do not change the robot into a morphobot.

## Required data contract
- Synchronized RGB, depth, LiDAR, IMU, joint state and foot-contact streams where available.
- Record timestamps, sensor extrinsics/intrinsics, robot/platform origin, terrain, slope, obstacle geometry, speed, contact/slip events, body attitude, stumble and recovery outcomes.
- Terrain coverage: grass, soil, mud, sand, gravel, rock, steps, slopes and wet surfaces.
- Simulation records must be marked SIMULATION and never counted as physical robot evidence.

## AI Factory intake
Use PUI89-MOS factory/schemas/resource_manifest.schema.json and the central resource register at research/resource-acquisition/pui89-huggingface-resource-acquisition-register-2026-12-03.md.

Pipeline: origin/platform audit → commercial rights and asset audit → pinned local acquisition → hashes → synchronization/geometry QA → terrain/contact labels → robot/site/sequence grouped split → baseline → simulation tests → controlled physical tests.

## Candidate model roles
Segmentation/detection for terrain and obstacles; LiDAR/SLAM for geometry and localization; temporal sensor fusion for contact, slip and balance state. VLA candidates, if ever evaluated, remain offline/simulation-only until separately safety-reviewed; no direct hardware actuation.

## Acceptance evidence
Per-terrain segmentation/obstacle metrics; localization error; contact/slip precision/recall; recovery success and failure taxonomy; calibration/uncertainty; sensor-dropout robustness; p50/p95/p99 latency, memory, power and thermal measurements.

## PUI89 gates
Reject China-origin/control platforms and suppliers. Verify commercial rights for data, robot platform, simulation scenes and third-party assets. HOLD/REJECT cannot train. No paid services, Actions, deployment or claims of physical validation without test records.
