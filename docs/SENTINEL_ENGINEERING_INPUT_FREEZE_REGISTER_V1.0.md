# PUI89 Sentinel — Engineering Input Freeze Register v1.0

**Status:** DOCUMENTED — controlled input register; no engineering inputs are frozen by this document  
**Applies to:** Four-legged all-terrain inspection robot dog  
**Baseline direction:** 18–22 kg complete-robot study target; not achieved or measured  
**Authority:** Engineering review required for every freeze decision  
**Procurement / fabrication / installation / deployment:** Not authorised

## 1. Purpose

This register converts the existing Sentinel mission, geometry, mass-budget, actuator-sizing and joint-load documents into a single controlled list of inputs required before numerical design, simulation configuration or component selection can be treated as decision-grade.

It is a gate and traceability tool, not a completed design. A value is not frozen merely because it appears in an earlier proposal or planning document.

## 2. Status vocabulary

| Status | Meaning |
|---|---|
| TBD | No approved value or source evidence recorded |
| PROPOSED | Candidate value exists; review and evidence are outstanding |
| SPECIFIED | Definition and acceptance basis have been reviewed and approved |
| IMPLEMENTED | Approved value/configuration is represented in a controlled model or software |
| TESTED | A recorded test was executed against a stated procedure and configuration |
| VALIDATED | Results demonstrate the intended use within the approved ODD and acceptance criteria |

Do not promote a status without a dated review record and linked evidence. A document, simulation screenshot or successful software launch alone does not establish physical validation.

## 3. Engineering input freeze register

| ID | Input domain | Required controlled inputs | Current baseline / known information | Freeze evidence required | Gate |
|---|---|---|---|---|---|
| IN-01 | Mission definition | Task, operator role, route, checkpoints, duration, return/abort logic | Supervised warehouse/factory inspection mission is the reference concept | Approved mission brief and stakeholder/site review | G0 |
| IN-02 | Operating design domain | Surface, slope, steps, gaps, obstacles, lighting, temperature, dust, moisture, access restrictions | Preliminary ODD is documented; quantitative boundaries remain assumptions | Site survey, hazard review, measurable inclusion/exclusion limits | G0 |
| IN-03 | Mission performance | Speed, route distance, dwell, mission time, turning, stopping and return criteria | 300 m route, five checkpoints, 30 min planning window, 0.3–0.5 m/s and 5° are planning assumptions only | Approved requirement values and rationale; later measured verification | G0 |
| IN-04 | Overall geometry | Body envelope, body datum, ground clearance, stance footprint | All dimensions TBD | Dimensioned CAD, revision, datum and independent review | G1 |
| IN-05 | Leg kinematics | Joint count/type per leg, axes, ranges, zero positions, link lengths, joint limits | Four-legged architecture only; joint arrangement and DoF not frozen | Kinematic drawing, joint table, coordinate-frame review | G1 |
| IN-06 | Foot/contact design | Foot shape, contact patch, compliance, material, friction and replaceable interface | TBD | Drawing, material/source evidence and contact test plan | G1 |
| IN-07 | Mass budget | Part-level masses, inclusions, uncertainty, contingency, payload treatment | Complete robot target 18–22 kg is preliminary; no measured roll-up | Part/assembly mass register, source and uncertainty, reviewed total | G1 |
| IN-08 | Centre of gravity/inertia | CoG and inertia by configuration; payload offsets | TBD | CAD-derived values cross-checked independently; physical measurement later | G1 |
| IN-09 | Payload | Payload function, mass, location, power, mounting and cable requirements | Mission payload TBD | Approved payload definition and interface/load evidence | G1 |
| IN-10 | Joint load cases | Static, gait phases, acceleration, turning, slopes, steps, impact, slip and safe-stop cases | Load-case framework exists; numerical results not established here | Versioned assumptions, reproducible model and reviewed outputs | G2 |
| IN-11 | Actuators/transmissions | Per-joint torque-speed envelope, peak duration, continuous/RMS duty, thermal and mechanical limits | No actuator selected | Exact manufacturer datasheet, provenance, calculations and interface review | G2 |
| IN-12 | Power architecture | Bus voltage, current, drivers, protection, wiring, connectors and DC/DC | TBD | Schematics, ratings, fault analysis and component evidence | G2 |
| IN-13 | Battery/BMS | Chemistry, cell origin, capacity, peak current, thermal limits, BMS, reserve and enclosure | TBD | Exact datasheets, provenance, mission energy model and safety review | G2 |
| IN-14 | Compute/software | Compute platform, OS, middleware, runtime, update path and offline behaviour | ROS 2/Gazebo are candidate ecosystem items, not proof of installation or selection | Version-pinned bill of materials, licence/provenance and compatibility review | G2 |
| IN-15 | Sensors/calibration | Sensor type, manufacturer/origin, frame transforms, FOV, range, accuracy, calibration and occlusion | Sensor layout and transforms TBD | Datasheets, calibration method, extrinsic/intrinsic records and coverage analysis | G2 |
| IN-16 | Safety architecture | E-stop, power isolation, safe hold, fault response, operator control, recovery and restart interlocks | Mission safety requirements are documented at concept level | Hazard analysis, independent safety review and fault-injection plan | G2 |
| IN-17 | Thermal/environmental | Operating temperature, cooling, ingress protection, dust/moisture, thermal derating | Not specified | Component limits, enclosure design and environmental test plan | G2 |
| IN-18 | Serviceability | Access, replaceable modules, connectors, diagnostics, repair procedure and spare strategy | Design principle only | Service access review, interface drawings and repairability assessment | G2 |
| IN-19 | Provenance/commercial rights | Country of origin, ownership/control, software/firmware licence, dataset/model rights and update dependencies | Must comply with PUI89 restrictions; candidates not approved by mention alone | Primary-source evidence for every exact item; unresolved origin/licence is a blocker | G0–G2 |
| IN-20 | Simulation model | CAD source, simplifications, inertias, contacts, friction, actuator limits, sensor model and simulator versions | No validated Sentinel quadruped locomotion model established by this register | Reproducible model package, assumptions, version lock and model review | G3 |
| IN-21 | Verification configuration | Test ID, procedure, robot/model revision, environment, metrics, acceptance thresholds and raw logs | Mission-level verification contract exists; execution evidence is separate | Traceable test record and retained raw evidence | G3 |
| IN-22 | Physical readiness | Bench rig, instrumentation, restraints, risk assessment, emergency stop and staged test area | No physical test authorisation or evidence recorded | Approved test plan, risk controls, calibrated instruments and sign-off | G4 |

## 4. Freeze gates and exit criteria

### G0 — Mission and ODD freeze
Required before numerical performance claims or detailed mobility simulation:
- Approved supervised inspection mission and operator responsibilities.
- Site-derived ODD with explicit included and excluded conditions.
- Measurable mission acceptance criteria and safe-abort/return behaviour.
- Hazard review for people, equipment, access routes and environmental conditions.

### G1 — Mechanical definition freeze
Required before credible kinematic and mass-property calculations:
- Dimensioned four-legged geometry and joint coordinate definitions.
- Foot/contact design and payload interface.
- Part-level mass, CoG and inertia register with uncertainty.
- Collision envelopes and service/recovery interfaces.

### G2 — Mechatronics and safety freeze
Required before actuator, battery or component selection:
- Per-joint load and duty-cycle requirements.
- Exact datasheets and verified torque-speed/thermal limits.
- Power, battery, BMS, sensor and compute architecture.
- Safety, serviceability and provenance reviews.

### G3 — Simulation configuration freeze
Required before a simulation result can be treated as reproducible evidence:
- Controlled geometry and parameter set linked to G1/G2.
- Documented contact, friction, actuator and sensor assumptions.
- Version-pinned simulator and dependency manifest with acceptable commercial rights and provenance.
- Test cases, metrics, acceptance thresholds, deterministic configuration where practical, and retained logs.

### G4 — Physical test readiness
Required before any powered physical test:
- Approved risk assessment and staged test procedure.
- Independent emergency-stop/power-isolation verification.
- Restraint, exclusion zone, instrumentation and operator roles.
- Reviewed configuration and explicit authorisation for the specific test.

Passing a gate requires a review record. A checklist with blank evidence links is not a pass.

## 5. Requirements-to-evidence traceability template

Use one row per requirement/test relationship. Do not mark PASS until the linked evidence is reviewed.

| Requirement ID | Hazard ID | Subsystem | Test ID | Metric + unit | Acceptance threshold/source | Configuration revision | Evidence path | Result | Status/reviewer/date |
|---|---|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | Not run | TBD |

Recommended evidence record fields:
- Unique evidence ID and timestamp (UTC).
- Test operator and reviewer.
- Hardware/software/model revision and dependency manifest.
- Site/environment and instrumentation calibration.
- Procedure revision and deviations.
- Raw data, processed results and analysis script.
- Metric definition, units, uncertainty and acceptance decision.
- Failure report and corrective-action link, where applicable.

## 6. Immediate blockers — do not bypass

1. No dimensioned robot geometry or approved joint arrangement is frozen.
2. No complete mass roll-up demonstrates the 18–22 kg study target.
3. No approved payload definition exists.
4. No numerical joint torque/speed/duty results are established.
5. No actuator, transmission, battery or sensor candidate is approved.
6. No verified supplier/component provenance package is complete.
7. No validated Sentinel quadruped locomotion simulation or physical mobility test is evidenced by this register.

These are engineering inputs to resolve, not evidence of project failure. Keep them visible rather than substituting guessed values.

## 7. PUI89 integrity and change control

- Preserve the four-legged quadruped architecture; do not substitute a wheeled or morphing platform.
- No China-origin or China-controlled hardware, software, model, dataset, cloud, supplier or ownership dependency.
- Commercial-use rights must be verified for the exact version and intended use from primary sources; unclear or non-commercial terms block adoption.
- No paid API, subscription, cloud GPU, purchase, download, fabrication, installation, CI run or deployment is authorised by this register.
- Record every proposed change with source, rationale, impact on mass/power/safety, reviewer and revision.
- Changes to mission, geometry, payload, gait, actuator or sensor configuration invalidate affected downstream calculations until reviewed.

## 8. Source documents

- `docs/SENTINEL_WAREHOUSE_MISSION_ODD_AND_VERIFICATION_CONTRACT_V1.0.md`
- `docs/SENTINEL_ROBOT_GEOMETRY_SPECIFICATION_V0.1.md`
- `docs/SENTINEL_MASS_BUDGET_ACTUATOR_SIZING_FRAMEWORK_V0.1.md`
- `docs/SENTINEL_JOINT_LOAD_CASE_MATRIX_V0.1.md`
- `docs/SENTINEL_REPRESENTATIVE_MISSION_PROFILE_V0.1.md`

## 9. Current decision

**No engineering gate is declared passed by this document.** This register is a documented control structure only. The next decision-grade activity is to obtain and approve the site/mission inputs (G0), then complete the dimensioned geometry and mass-property package (G1). Simulation, component selection and physical testing must wait for their prerequisite gates.
