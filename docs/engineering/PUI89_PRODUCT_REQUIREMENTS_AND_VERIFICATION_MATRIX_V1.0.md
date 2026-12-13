# PUI89 Sentinel — Product Requirements & Engineering Verification Matrix v1.0

**Product ID:** SEN  
**Baseline date:** 10 December 2026  
**Maturity:** Preliminary requirements for a concept and software/architecture engineering track.  
**Product direction:** Supervised four-legged all-terrain industrial/infrastructure inspection with traceable evidence capture.  
**Preliminary envelope:** 850–1,000 × 450–550 × 550–700 mm (L × W × H, neutral standing); RGB, depth, thermal and 360° LiDAR are candidate sensors.

## 1. Purpose and status

This matrix converts the current product concept baseline into traceable requirements and verification plans. It does not claim that a physical product has been built, integrated, tested, field-validated or certified. Dimensions are preliminary targets. Any acceptance values not explicitly quantified here must be baselined through a controlled engineering decision before verification begins.

## 2. Requirements and verification

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SEN-SYS-001 | Preliminary quadruped envelope | Neutral-standing envelope shall be documented as L 850–1,000 mm, W 450–550 mm, H 550–700 mm with posture and appendage datums specified. | CAD dimensional inspection against controlled drawing. | CAD, dimensioned drawing, measurement record. | Specified; physical dimensions not verified. |
| SEN-SEN-001 | Candidate sensor interface | Architecture shall describe RGB, depth, thermal and 360° LiDAR as candidate modalities with timestamp, calibration, frame, health and provenance metadata; unselected sensors must not be represented as installed. | Interface/schema review and simulated sensor-stream tests; bench calibration when hardware exists. | Sensor interface specification, calibration records, simulated-stream logs. | Specified candidate architecture; integration unverified. |
| SEN-AI-001 | Multimodal inspection perception | Perception shall report detected conditions with sensor/evidence references, confidence/uncertainty, timestamp and known blind spots; conflicting modalities must remain visible. | Annotated holdout evaluation by modality and fused mode; missing/conflicting-sensor negative tests. | Dataset provenance, evaluation report, disagreement/abstention cases. | Specified; model and dataset results not established. |
| SEN-OPS-001 | Supervised inspection mission | Mission planning and inspection outputs shall require an identified human supervisor; route/proposal shall be bounded and revocable; no autonomous hazardous-entry permission. | Workflow and permission tests; simulated route abort and operator disconnect scenarios. | Mission state logs, authorization tests, simulated scenario report. | Specified; field operation unvalidated. |
| SEN-SAFE-001 | Independent locomotion safety | AI perception shall not directly command joint torque, gait actuators or locomotion motors; deterministic lower-level safety and human stop authority must remain independent. | Architecture/interface audit and hardware-in-loop fault tests when a platform exists. | Control boundary diagram, API audit, HIL report. | Specified principle; no physical safety validation. |
| SEN-ROB-001 | Terrain and mobility envelope | Terrain slope, step, traction, payload, speed, endurance and ingress limits shall remain TBD until measured; test plans must define surface, load and environmental conditions. | Simulation first; then controlled test-course trials with recovery/stop cases. | Test protocol, calibrated instruments, trial logs, failure/recovery report. | Not yet verified; no mobility claim. |
| SEN-EVD-001 | Traceable inspection evidence | Each finding shall retain source sensor, capture time, robot pose estimate if available, quality, uncertainty, operator disposition and immutable evidence reference. | End-to-end evidence lineage test including missing metadata and clock drift. | Evidence bundle, metadata audit, integrity/hash report. | Specified; end-to-end implementation unverified. |

## 3. Common software and AI requirements

| Requirement ID | Requirement | Acceptance criteria | Verification method | Required evidence | Current evidence status |
|---|---|---|---|---|---|
| SEN-CORE-001 | Shared contract compatibility | Product adapter uses versioned Observation, WorldState, ActionProposal and FailureReport contracts; preserves timestamps, provenance, quality, uncertainty and missing/conflicting data. | Schema validation, contract tests and compatibility tests. | Adapter implementation, schema-validation output, compatibility report. | Specified by Shared AI Core; product adapter not yet verified. |
| SEN-CORE-002 | Advisory-only AI boundary | AI may observe, interpret and propose; no direct actuator command or bypass of independent product safety/human authority. | Static/interface audit, negative tests and safety review. | Interface map, negative-test output, hazard review. | Specified principle; product integration not established. |
| SEN-CORE-003 | Offline-first operation | Core status, safety-relevant state and local evidence handling operate without cloud; reconnection never automatically resumes hazardous activity. | Network isolation, reconnect and fault-injection tests. | Test logs, state-transition trace, recovery review. | Specified; product execution not yet verified. |
| SEN-CORE-004 | Abstention and degraded state | Insufficient, stale, invalid or conflicting evidence produces explicit unknown/abstain/degraded state rather than an unsupported confident output. | Negative, stale-data, sensor-loss and conflict tests. | Test fixtures, outputs, error analysis. | Specified; product execution not yet verified. |
| SEN-CORE-005 | Traceable evidence | Every material AI output links to source evidence, model/version, timestamp, quality, uncertainty and operator disposition where applicable. | End-to-end lineage and integrity tests. | Evidence bundle, hash/metadata audit, test report. | Specified; end-to-end product evidence not yet verified. |

## 4. Verification gates

- **V0 — Requirements review:** IDs, assumptions, interfaces, operating domain and measurable acceptance criteria reviewed and approved.
- **V1 — Software verification:** schema, unit, integration, negative, security/privacy and fault-injection tests executed; results retained.
- **V2 — Simulation:** scenario coverage, assumptions, model/version and repeatable results retained. Simulation is not physical validation.
- **V3 — Bench/prototype verification:** calibrated instruments, controlled setup, safety controls and repeatable test records.
- **V4 — Controlled field/closed-course validation:** approved protocol, representative conditions, risk controls, incidents/deviations and independent review.
- **V5 — Compliance/certification:** applicable standards and independent conformity evidence completed where required.

A gate is **not passed** until the required evidence is attached, reviewed and dispositioned. Do not mark a requirement PASS from a proposed design, a document, a generated image or an unexecuted test.

## 5. Change control and ownership

- Requirement IDs are stable; changes require revision history and rationale.
- Product-specific numerical acceptance limits must be approved before a test is considered pass/fail.
- A test record must identify requirement ID, build/commit, hardware and software versions, model/data provenance, setup, operator, date, raw result, deviations and reviewer.
- Safety-critical requirements require independent review; AI model metrics alone cannot establish system safety.
- This matrix is documentation and planning. It does not authorize procurement, hazardous actuation, public-road testing, physical deployment or certification.

## 6. Related baseline

Refer to the product's `PUI89_PRODUCT_CONCEPT_BASELINE_V1.1.md` and the Shared AI Core common contracts and portfolio registry. Keep concept targets, implemented artifacts, test results and validated performance separate.
