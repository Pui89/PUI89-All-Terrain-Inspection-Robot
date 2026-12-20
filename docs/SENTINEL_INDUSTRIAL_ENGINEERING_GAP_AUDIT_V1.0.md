# PUI89 Sentinel — Industrial Engineering Readiness Gap Audit v1.0

**Review date:** 2026-12-03  
**Product:** PUI89 Sentinel — four-legged industrial inspection robot  
**Review status:** Repository audit completed; remediation proposed; no simulator execution or physical validation performed  
**Maturity:** SPECIFIED / AUDIT  
**Decision:** Do not describe Sentinel as implemented, tested, factory-ready, or validated on the basis of this repository state.

## 1. Executive assessment

Sentinel has a useful written product boundary and several engineering planning documents. The current repository does **not yet provide a Sentinel-specific quadruped simulation or locomotion verification environment**.

The main blocker is not a lack of AI model names. It is the absence of a traceable robot model, frozen configuration inputs, a dedicated quadruped simulator setup, and repeatable mobility test evidence. The repository also contains legacy screening-oriented software/configuration in the same project tree. That creates a product-boundary and assurance risk: a green test in the existing screening stack must not be interpreted as proof of Sentinel mobility.

This audit deliberately recommends an evidence-first path. It does not introduce a new simulator, model download, paid service, hardware purchase, or physical actuator path.

## 2. What the repository currently proves

| Area | Observed evidence | Accurate status |
|---|---|---|
| Product definition | README and Sentinel requirements define a human-supervised four-legged inspection robot and exclude screening/X-ray missions | SPECIFIED |
| Geometry | Geometry register defines frames and required parameters, but dimensions, joint axes, ranges and foot geometry remain TBD | SPECIFIED; model inputs incomplete |
| Mass / actuation | Preliminary complete-robot target 18–22 kg; subsystem masses and actuator selection remain TBD | SPECIFIED; not sized |
| Joint loads | Load-case matrix and calculation methods exist; final dynamic loads are not calculated | SPECIFIED; not calculated |
| Mobility AI plan | v1.0 plan defines work packages, 16 scenarios, provisional metrics and safety states | SPECIFIED |
| Simulation boundary | `simulation/dry_run.py` records a dry-run intent and rejects non-authorized state; it does not simulate quadruped dynamics | SOFTWARE SCAFFOLD |
| Gazebo world | Existing SDF is named as a screening indoor corridor and contains a ground plane, walls, table and box; no Sentinel quadruped model, joints, contact sensors or locomotion controllers are present in this world | GENERIC STARTER WORLD; NOT SENTINEL SIMULATION |
| Robotics stack manifest | `config/robotics_stack.json` identifies a screening project, says Gazebo is an indoor starter world, and records ROS 2/Gazebo as not installed | CONFIGURED AS PLAN ONLY; NOT EXECUTED |
| Python project metadata | `pyproject.toml` names the package `multimodal-narcotics-screening-robot`; source tree includes `src/narcotics_platform` | PRODUCT-BOUNDARY CLEANUP REQUIRED |
| Existing simulation scenarios | `simulation/scenarios.json` is coupled to the existing screening/autonomy workflow; it is not the Sentinel S01–S16 quadruped mobility matrix | DO NOT REUSE AS SENTINEL MOBILITY EVIDENCE |
| Tests / CI | Pytest tests and GitHub Actions workflows exist, but their presence alone does not establish that Sentinel mobility tests have run or passed | SOFTWARE TEST INFRASTRUCTURE EXISTS; SENTINEL MOBILITY TESTS NOT ESTABLISHED |

## 3. Critical gaps — ordered by risk

### G0 — Product and repository boundary

**Finding:** Sentinel-facing documentation coexists with screening-named package metadata, configuration, source modules, simulation world, and workflows.

**Required action:**
1. Keep Sentinel mobility artefacts in an unmistakably isolated namespace.
2. Do not change or repurpose screening workflows, scenarios, or source packages as Sentinel.
3. Decide in a separate reviewed architecture change whether Sentinel should receive a clean dedicated repository or remain isolated in a clearly separated sub-tree.
4. Add explicit ownership and product identifiers to every future test report and simulation configuration.

**Exit evidence:** A repository map and CI path map show that Sentinel tests cannot accidentally execute against or inherit screening-only assumptions.

### G1 — Mission and operating design domain (ODD)

**Finding:** General mission intent exists, but the first testable factory/industrial mission and its quantitative operating envelope are not frozen.

**Required action:** Select one bounded mission, for example supervised inspection of an approved warehouse/logistics route. Define floor types, lighting, slope, step/threshold envelope, passage width, dynamic human/vehicle separation, temperature, dust/moisture exposure, mission duration, payload, communications conditions, no-go zones, operator role, stop/retreat rules and return route.

**Exit evidence:** Signed mission profile, hazard analysis, ODD table, measurable acceptance criteria and traceability to requirements.

### G2 — Robot configuration and digital model

**Finding:** The geometry and mass documents correctly leave unknowns as TBD. Therefore a physically meaningful quadruped model cannot yet be claimed.

**Required action:** Establish a versioned parameter set for body envelope, four hip frames, joint count/axes/ranges, link lengths, foot/contact geometry, complete mass, segment masses, centre of gravity, inertias, payload mount and sensor transforms. Record uncertainty and source for every value. Do not invent geometry to make a simulator run.

**Exit evidence:** Reviewed configuration baseline; CAD or neutral geometry; mass/CoG/inertia roll-up; kinematic reach and self-collision checks; configuration checksum.

### G3 — Dedicated quadruped simulation

**Finding:** The current Gazebo SDF is a screening corridor starter world, not a quadruped model. The manifest says the robotics stack is not installed.

**Required action:** After G1 and G2, select one simulator only after exact version, license, commercial rights, origin/control, local CPU feasibility and maintenance status are verified. Create a Sentinel-only world and robot description with four articulated legs, realistic collision geometry, inertial properties, contact/friction parameters, IMU and joint/foot sensing. Keep simulation and real hardware interfaces separated.

**Exit evidence:** Reproducible launch instructions, simulator/version manifest, model validation report, contact sanity checks, timestep/convergence notes and no physical transport configured.

### G4 — Deterministic safety and fault behaviour

**Required action:** Implement and test a safety supervisor independent of AI inference. Define allowed state transitions and fail-closed behaviour for stale IMU, encoder dropout, missing foot contact, contradictory sensors, joint fault, low battery, loss of localisation, comms loss, E-stop, excessive tilt, collision and out-of-envelope terrain. AI may propose; deterministic limits and safety logic decide.

**Exit evidence:** Unit/contract/fault-injection tests with logs proving unsafe proposals are rejected and SAFE_HOLD/E_STOP cannot be bypassed.

### G5 — Mobility algorithm baselines

**Required sequence:**
1. State estimation and contact estimation.
2. Conservative static stance and slow baseline gait.
3. Foot trajectory and foothold reach/collision constraints.
4. Balance and disturbance rejection.
5. Terrain classification and friction/slip estimation.
6. Obstacle negotiation and retreat/abstention.
7. Fall-risk detection.
8. Recovery planning in simulation only, initially operator-authorized.

Compare each candidate against a simple deterministic baseline under identical robot configuration, scenarios and seeds. Do not start with a large VLM or end-to-end model where a bounded state estimator or planner is the correct tool.

**Exit evidence:** Baseline-vs-candidate results, per-scenario failure analysis, uncertainty/calibration report, latency/CPU/RAM profile, and regression tests.

### G6 — Industrial verification and evidence package

Every run must record:
- product ID and requirement IDs;
- robot model/configuration revision and checksum;
- simulator, physics engine, plugin and dependency versions;
- scenario ID, seed, initial conditions and perturbations;
- sensor noise/fault settings and terrain/contact parameters;
- software commit and model/dataset identifiers;
- metric definitions, units, numerator/denominator and acceptance threshold;
- raw logs, summary results, failures, plots and reviewer;
- limitations and exact evidence maturity.

Never convert proposed targets into achieved results. Report per-surface and per-payload results; do not hide weak cases inside a single average.

### G7 — Physical test readiness

Physical tests are a later independent gate. Before any hardware movement: reviewed risk assessment, mechanical integrity, actuator/driver limits, hard E-stop, tether/fixture and soft test area as appropriate, exclusion zone, trained operator, low-speed staged procedure, battery/fire controls, data capture and abort criteria. Deliberate falls and recovery must remain simulation-only until separately assessed and explicitly authorised.

**Exit evidence:** Approved bench plan, signed safety checklist, calibrated instrumentation, test procedure, stop authority and traceable results. Simulation success is not physical validation.

## 4. Industrial AI capability allocation

| Capability | Appropriate initial method | Evidence required before claiming capability |
|---|---|---|
| Terrain geometry | Depth/LiDAR geometry + uncertainty-aware segmentation | Per-class precision/recall, range, lighting/weather limits |
| Traversability | Geometry, slope, step, clearance and contact constraints | False-safe rate, false-block rate, per-terrain confusion matrix |
| State estimation | IMU + joint state + foot contact; filter/fusion baseline | Pose/velocity error, drift, fault response |
| Foot placement | Reachability, collision and support constraints | Foothold success, rejection reasons, stability margin |
| Balance | Deterministic controller baseline; compare MPC/WBC only after model is credible | Roll/pitch, tracking error, disturbance recovery, fall count |
| Slip/stumble | Contact residuals, joint/IMU consistency and labelled events | Event recall/precision, detection latency, false alarms |
| Obstacle negotiation | Geometry-aware planner with pause/retreat | Success by obstacle class, collision and clearance margin |
| Inspection perception | Object/asset detection, anomaly cues and evidence-linked VLM summaries | Dataset rights, class-wise metrics, calibration, OOD abstention |
| Predictive maintenance | Trend/anomaly models on real labelled component telemetry | Asset-level split, lead time, false alarms, maintenance outcome |
| Human interface | Evidence-linked alerts and operator review | Comprehension, acknowledgement, auditability and safe fallback |

A foundation model must not directly command joint torques or motor drivers. It may explain evidence or propose bounded actions; the deterministic safety supervisor retains veto authority.

## 5. Resource approval gate

Before any simulator, plugin, model, dataset, image, robot asset or dependency is adopted, record exact source URL/repository, publisher, version/commit, SPDX or full license text, commercial-use permission, redistribution/derivative conditions, attribution, model-weight license, dataset consent/rights where applicable, country of origin/manufacture, controlling entity, offline/CPU requirements and known telemetry/network behaviour.

**Decision rule (updated 2026-12-20):** UNKNOWN = NOT APPROVED for restricted technology classes. China-origin or China-controlled images, videos and raw datasets are not automatically excluded; each exact file/subset must pass lawful-access, commercial-use, AI-training, privacy, provenance, quality and Founder-approval gates. China-origin or China-controlled hardware, components, sensors, robotics, compute/infrastructure, AI models/weights, cloud and platform dependencies remain excluded; unknown origin/control for these classes is HOLD. Research-only, non-commercial, personal-use, unclear or paid resources remain excluded unless the exact rights and zero-cost requirements are independently satisfied. A permissive licence does not by itself prove rights, origin or acceptable data provenance.

## 6. Recommended execution order

| Priority | Deliverable | Depends on | Gate |
|---|---|---|---|
| P0 | Repository/product boundary decision and Sentinel-only namespace | None | Architecture review |
| P1 | One industrial mission + ODD + hazard analysis | P0 | Requirements review |
| P2 | Geometry/mass/kinematic parameter baseline | P1 | Model-input review |
| P3 | Simulator/resource approval record | P1, P2 | License/origin/cost review |
| P4 | Minimal Sentinel quadruped model + contact sanity tests | P2, P3 | Simulation model review |
| P5 | Deterministic safety supervisor + fault tests | P4 | Safety software review |
| P6 | Baseline stance/gait and mobility metrics | P4, P5 | Repeatable simulation review |
| P7 | Terrain, obstacle, slip and balance experiments | P6 | Per-scenario evidence review |
| P8 | Inspection AI integration and model benchmarking | P1, P5 | Data/model governance review |
| P9 | Controlled bench and physical test plan | P5–P8 | Separate explicit approval |

## 7. Current status and non-claims

- Requirements and planning documents: **SPECIFIED**.
- Existing dry-run and general software tests: **SCAFFOLD / EXISTING SOFTWARE TESTS**; not Sentinel mobility validation.
- Sentinel quadruped simulator: **NOT YET IMPLEMENTED**.
- Sentinel locomotion algorithms: **NOT YET IMPLEMENTED / NOT TESTED**.
- Real-world Sentinel data and labelled mobility dataset: **NOT VERIFIED IN THIS AUDIT**.
- Physical prototype, bench tests, field tests and customer validation: **NOT ESTABLISHED**.
- Factory readiness, manufacturing readiness, certification and production capability: **NOT ESTABLISHED**.

## 8. Approval boundary

This audit is documentation only. It authorises no merge, default-branch edit, simulator installation, model/dataset download, CI execution, paid service, procurement, fabrication, physical actuation or deployment. The next safe engineering increment is to resolve the product/repository boundary and approve the first mission/ODD before creating a robot model or simulator workflow.
