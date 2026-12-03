# Sentinel System Requirements Specification & Traceability v1.0

**Status:** PROPOSED — not approved, implemented, tested or validated  
**Product:** Human-supervised, four-legged industrial inspection robot dog  
**Purpose:** Create a traceable requirements baseline from the existing mission/ODD contract without inventing performance thresholds.

## 1. Authority and maturity

This document does not freeze the mission, ODD, geometry, payload, hardware, software, safety architecture or acceptance limits.

- PROPOSED: candidate requirement awaiting review.
- SPECIFIED: wording, rationale, owner and verification method approved.
- IMPLEMENTED: represented in a controlled design or build.
- TESTED: evaluated against an approved procedure and configuration.
- VALIDATED: evidence demonstrates fitness for intended use within the approved ODD.

A status change requires a dated review and linked evidence. Blank thresholds remain TBD. Unknown is not pass.

## 2. Product boundary

Sentinel remains a four-legged quadruped for human-supervised industrial inspection. It may support bounded route inspection and collection of traceable evidence.

Out of scope unless separately approved:
- Wheeled, tracked, flying or morphing architecture.
- Weapon, enforcement, policing, narcotics detection or personnel-scoring functions.
- Replacing legally required human inspections or safety officers.
- Unsupervised operation in hazardous atmospheres or around unprotected hazards.
- Manipulation, towing or payloads without a separately approved specification.
- Safety-critical decisions delegated to an AI model.

## 3. Proposed system requirements

All requirements below are PROPOSED, not evidence of existing capability.

### Mission and operation

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-001 | System shall support a defined inspection mission with approved start, route, checkpoints and termination condition. | Mission review and route test | Customer/site-approved mission; TBD | PROPOSED |
| SYS-002 | Inspection evidence shall be associated with the correct mission, checkpoint and timestamp. | Scenario test and evidence audit | Accuracy/timing limits TBD | PROPOSED |
| SYS-003 | System shall provide a controlled return, safe-stop or operator-directed abort path. | State-machine and fault tests | Response limits TBD | PROPOSED |
| SYS-004 | Initial operation shall require an identified trained human supervisor. | Operating procedure review | Training/role requirements TBD | PROPOSED |
| SYS-005 | Mission start shall be inhibited when mandatory preflight checks or permissions are incomplete. | Negative preflight tests | Checklist and inhibit logic TBD | PROPOSED |

### Mobility and physical interaction

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-010 | Platform shall retain a four-legged quadruped architecture. | CAD/configuration review | Four legs; fixed product boundary | PROPOSED |
| SYS-011 | Mobility shall be limited to surfaces and obstacles explicitly included in the approved ODD. | ODD boundary and controlled robot tests | Site-derived limits TBD | PROPOSED |
| SYS-012 | System shall identify mobility conditions outside its verified envelope and enter the approved safe response. | Scenario tests and fault injection | Detection/response limits TBD | PROPOSED |
| SYS-013 | System shall monitor available joint-state and body-motion signals for abnormal locomotion conditions. | Signal integrity and fault tests | Sensor set and thresholds TBD | PROPOSED |
| SYS-014 | System shall indicate suspected slip, loss of support, fall or instability to the supervisor. | Recorded scenarios and event audit | Detection performance TBD | PROPOSED |
| SYS-015 | Fall recovery shall not be enabled for field operation until hazard analysis and staged verification are approved. | Safety and configuration review | Formal approval required | PROPOSED |

### Perception and inspection evidence

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-020 | System shall capture only sensor data authorized for the site and inspection purpose. | Permission/configuration audit | Written site authorization | PROPOSED |
| SYS-021 | Inspection records shall include timestamp, mission/checkpoint ID and available sensor/configuration provenance. | Evidence packet audit | Metadata schema TBD | PROPOSED |
| SYS-022 | Operator-facing outputs shall distinguish observed evidence from unverified inference. | Labeled scenario tests and human review | Error limits TBD | PROPOSED |
| SYS-023 | System shall communicate uncertainty or insufficient evidence instead of presenting unsupported conclusions. | Calibration, OOD and abstention tests | Criteria TBD | PROPOSED |
| SYS-024 | Findings shall be traceable to source evidence, model/software revision and processing history. | Evidence lineage audit | Retention and fields TBD | PROPOSED |

### Human supervision, safety and faults

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-030 | System shall provide a defined operator stop/abort command. | Interface and fault tests | Stop latency TBD | PROPOSED |
| SYS-031 | Loss of required communications shall trigger a documented safe response; the robot shall not continue an unbounded mission. | Communications-loss fault injection | Timeout and safe-state criteria TBD | PROPOSED |
| SYS-032 | Critical faults, uncertain localization, fall detection or safety-monitor faults shall inhibit normal mission continuation. | Fault injection and state tests | Fault list/transition criteria TBD | PROPOSED |
| SYS-033 | AI proposals shall not bypass independent safety gates or emergency-stop mechanisms. | Architecture review and negative tests | Independent safety review | PROPOSED |
| SYS-034 | Restart after a critical fault shall require defined operator acknowledgement and preconditions. | Restart/interlock tests | Preconditions TBD | PROPOSED |
| SYS-035 | Site-specific exclusion zones and human/vehicle controls shall be documented before operation. | Site risk assessment and authorization | Site-approved controls | PROPOSED |

### Power, environment and service

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-040 | Power and thermal operation shall remain within approved limits of installed components. | Power budget, thermal analysis and instrumented tests | Exact component limits TBD | PROPOSED |
| SYS-041 | Battery state and low-energy warnings shall be available to the supervisor. | Bench/system tests | Warning/reserve thresholds TBD | PROPOSED |
| SYS-042 | Battery, power or thermal limit violations shall trigger a defined safe response. | Fault injection and bench tests | Limits/response TBD | PROPOSED |
| SYS-043 | Environmental operation shall be limited to verified temperature, dust, moisture and surface conditions in the ODD. | Datasheet review and environmental tests | No environmental rating claimed | PROPOSED |
| SYS-060 | Design shall provide documented access to replaceable service items. | CAD/service review and later service trial | Service targets TBD | PROPOSED |
| SYS-061 | Diagnostic records shall support investigation of mission aborts and component faults. | Fault reproduction and log audit | Diagnostic schema TBD | PROPOSED |
| SYS-062 | Each released unit shall be traceable to hardware, firmware, model and configuration revisions. | Serial/configuration audit | Traceability scheme TBD | PROPOSED |
| SYS-063 | Commercial release shall require manufacturing, quality, service, training, safety and regulatory evidence. | Release-gate audit | Applicable market requirements | PROPOSED |

### Data, cybersecurity and privacy

| ID | Requirement | Verification evidence | Threshold / source | Status |
|---|---|---|---|---|
| SYS-050 | System shall support offline operation where required by the approved site security policy. | Network-isolation test | Offline functions TBD | PROPOSED |
| SYS-051 | Site data shall be stored, transferred, retained and deleted only under an approved data policy. | Data-flow/deletion audit | Customer/site policy | PROPOSED |
| SYS-052 | Sensor capture shall respect privacy zones and no-capture restrictions. | Configuration review and scenario tests | Site-defined zones | PROPOSED |
| SYS-053 | Software, models, datasets and hardware dependencies shall have recorded provenance, origin/control review and commercial-use rights. | BOM and licence audit | PUI89 policy; exact evidence required | PROPOSED |
| SYS-054 | Updates shall be versioned, reviewable and recoverable to an approved known-good release. | Update/rollback tests | Recovery criteria TBD | PROPOSED |

## 4. ODD parameter register — not frozen

| Dimension | Parameter to define | Current status | Evidence required |
|---|---|---|---|
| Site type | Warehouse, factory or other | Candidate only | Customer discovery |
| Floor | Material, joints, friction, contamination | Dry concrete is preliminary design case only | Authorized survey and measurements |
| Slope | Ascent, descent and cross-slope limits | 5° is preliminary assumption, not validated | Site need, stability analysis and tests |
| Obstacles | Thresholds, gaps, debris, cables | TBD | Survey and hazard review |
| Passage | Minimum width, headroom, turning clearance | TBD | Survey and CAD envelope |
| People/vehicles | Separation and traffic conditions | TBD | Site risk assessment |
| Lighting | Minimum/maximum, glare and transitions | TBD | Survey and sensor tests |
| Environment | Temperature, dust, moisture | TBD | Site evidence and component qualification |
| Communications | Coverage, dead zones and offline needs | TBD | Site IT/OT assessment |
| Mission | Distance, duration, dwell, checkpoints | 300 m / 30 min / five checkpoints are planning assumptions only | Customer workflow and verification |
| Robot configuration | Mass, payload, geometry, sensor set | 18–22 kg preliminary study target; payload/geometry TBD | Approved design and measured configuration |

Each ODD boundary needs a measurable definition, inclusion rationale, verification method and exclusion/safe-response rule. Unknown conditions remain excluded until assessed.

## 5. Verification method rules

- INSPECTION: document, drawing, configuration or physical-feature review.
- ANALYSIS: calculation, model or hazard analysis with assumptions and uncertainty.
- SOFTWARE TEST: unit, integration, interface and fault-injection tests.
- SIMULATION: versioned scenario, model assumptions, repeatable configuration and retained logs.
- BENCH TEST: instrumented subsystem test.
- CONTROLLED ROBOT TEST: approved test on an identified physical configuration.
- SITE PILOT: supervised test at an authorized site with acceptance sign-off.

A lower-level method cannot be represented as a higher-level result. Simulation does not prove physical mobility; software tests do not establish safety; a demonstration does not establish production readiness.

## 6. Requirements traceability matrix template

| Requirement ID | Source / stakeholder evidence | Hazard ID | Design element | Verification ID / method | Metric + unit | Acceptance threshold and rationale | Configuration revision | Evidence link | Result / reviewer / date |
|---|---|---|---|---|---|---|---|---|---|
| SYS-___ | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | NOT RUN |

Keep one row per requirement-to-verification relationship. Preserve failed tests, deviations, waivers and corrective actions.

## 7. Change control

Every change to mission, ODD, geometry, payload, gait, actuator, battery, sensor, compute, model or site assumptions must record its source, rationale, affected requirements/hazards/tests, impacts on mass/power/thermal/safety/data rights/serviceability, required re-analysis/re-test, reviewer, revision and rollback path.

No numeric requirement is frozen merely because it appears in an earlier concept document.

## 8. Gate readiness

| Gate | Required evidence | Current decision |
|---|---|---|
| G0 Mission / ODD | Authorized customer/site inputs, approved mission, measurable ODD and hazard review | OPEN — discovery evidence not yet recorded |
| G1 Mechanical definition | Dimensioned quadruped geometry, kinematics, mass, CoG/inertia and payload | OPEN — inputs not frozen |
| G2 Mechatronics / safety | Load cases, exact datasheets, power, sensing, safety and provenance | OPEN |
| G3 Simulation | Controlled model, parameters, versions, tests and repeatable logs | OPEN — no validated quadruped model claimed |
| G4 Physical test readiness | Approved risk assessment, E-stop, test procedure, instrumentation and authorization | OPEN — no physical test authorized |

## 9. PUI89 constraints and no-claims

- No paid APIs, subscriptions, cloud GPUs, purchases or paid datasets.
- No China-origin or China-controlled models, datasets, tools, cloud, hardware, suppliers or ownership dependencies.
- Verify commercial-use rights and provenance for each exact resource/version from primary sources before adoption.
- No customer/site data collection without written authorization and a documented handling plan.
- No CI execution, downloads, fabrication, physical actuation, deployment or merge is authorized by this document.
- No all-terrain capability, safety certification, customer validation, manufacturing readiness or sale-availability claim is made.
- Sentinel remains a four-legged, human-supervised inspection robot dog.

## 10. Immediate next actions

1. Gather authorized customer/site evidence using the merged discovery and survey templates.
2. Review the warehouse mission contract against actual stakeholder/site evidence.
3. Approve or revise each proposed requirement with a named reviewer and source.
4. Set measurable thresholds only when evidence and engineering rationale exist.
5. Close G0 through a recorded review before detailed mobility simulation or numerical design claims.
6. Proceed to G1 geometry and mass-property definition only after G0 inputs are approved.

**Current maturity:** requirements structure PROPOSED; customer discovery NOT YET VERIFIED; G0–G4 OPEN.
