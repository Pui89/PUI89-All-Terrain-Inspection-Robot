# PUI89 Sentinel — Natural Rubber Integration
**Status:** DOCUMENTED / PROPOSED. No foot compound, prototype, field test or traversal performance is validated.

## Existing research-topic alignment
- **S01 — Terrain traversability with uncertainty:** foot-pad stiffness, hardness, tread, contact area and ageing are terrain-interaction covariates.
- **S02 — Terrain-induced vibration vs robot anomaly:** pad damping and degradation alter vibration signatures and must be accounted for.

## Candidate applications
- Replaceable natural-rubber foot pads or tread inserts.
- Compliant contact elements and vibration-isolating sensor/electronics mounts.
- Distinct pad variants for controlled comparison; no formulation is selected.

## Required experiments
- Procedural terrain and robot-foot contact simulation with known friction, compliance, slope, roughness and geometry.
- Instrumented foot/leg rig tests before any robot field test.
- Measure contact force, slip under a declared equation, foot vibration, body acceleration, transmissibility, temperature and wear.
- Vary pad geometry, stiffness, preload, moisture, temperature, payload and ageing.
- Split evaluation by terrain layout, material batch and session.

## AI boundaries
S01 traversability is specific to the robot geometry and gait envelope. S02 must distinguish terrain-induced vibration from mechanical anomaly while conditioning on pad state. UNKNOWN is mandatory for missing calibration or conflicting signals. No AI output authorizes entry into a hazardous area or autonomous gait changes.

## Metrics
Terrain macro-F1, traversability AUROC/AUPRC, false-safe rate, slip MAE/F1, vibration event F1, warning lead time, calibration, risk-coverage, latency and memory.

## Gates
Material provenance and composition → physics model → deterministic GT validator → classical baseline → pad/terrain bench tests → controlled robot tests → independent validation. No all-terrain capability or Q1 novelty is claimed.
