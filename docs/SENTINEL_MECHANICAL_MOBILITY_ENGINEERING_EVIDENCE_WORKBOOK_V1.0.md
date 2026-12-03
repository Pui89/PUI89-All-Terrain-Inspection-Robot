# Sentinel Mechanical & Mobility Engineering Evidence Workbook v1.0

**Status:** PROPOSED engineering-control workbook — no design values are frozen  
**Product boundary:** Human-supervised, four-legged industrial inspection robot dog  
**Purpose:** Consolidate evidence needed to close mechanical-definition inputs and prepare credible mobility modelling without duplicating or overriding the existing engineering specifications.

## 1. Authority, scope and use

This workbook is a controlled index and closure mechanism. It does not replace these source documents:

- `SENTINEL_ROBOT_GEOMETRY_SPECIFICATION_V0.1.md` — coordinate frames, geometry parameters and model-quality requirements.
- `SENTINEL_MASS_BUDGET_ACTUATOR_SIZING_FRAMEWORK_V0.1.md` — complete-robot mass accounting and actuator-sizing method.
- `SENTINEL_JOINT_LOAD_CASE_MATRIX_V0.1.md` — mechanical load cases and joint-load calculation method.
- `SENTINEL_MOBILITY_SIMULATION_AND_AI_IMPLEMENTATION_PLAN_V1.0.md` — staged simulation, safety-state and AI implementation plan.
- `SENTINEL_SYSTEM_REQUIREMENTS_SPECIFICATION_AND_TRACEABILITY_V1.0.md` — proposed system requirements, ODD and verification traceability.

If this workbook conflicts with a source specification or approved requirement, stop and raise a controlled change; do not silently overwrite the source. All entries begin as **OPEN / NOT EVIDENCED** unless an exact, reviewable source is linked.

### Maturity vocabulary

- **PROPOSED:** candidate input or method awaiting review.
- **SPECIFIED:** value/method approved with source, units, owner and revision.
- **IMPLEMENTED:** represented in a controlled CAD/model/configuration.
- **ANALYZED:** calculation completed with assumptions and uncertainty recorded.
- **TESTED:** evaluated under an approved procedure with retained results.
- **VALIDATED:** evidence demonstrates fitness for intended use in the approved ODD.

A document entry is not proof that a physical component exists. A CAD estimate is not a measured mass. Simulation is not physical validation.

## 2. Configuration identity and evidence rules

Create one record per candidate robot configuration. Never combine values from different revisions without a documented compatibility review.

| Field | Required entry |
|---|---|
| Configuration ID / revision | TBD |
| Configuration owner / reviewer | TBD |
| CAD assembly revision and source link | TBD |
| Geometry export revision / checksum | TBD |
| Mass-properties calculation revision | TBD |
| Joint convention and frame-definition revision | TBD |
| Gait / motion-profile revision | TBD |
| Payload configuration ID | TBD |
| Software / simulator version, when applicable | TBD |
| Review date and decision | TBD |

For every engineering input, record:

1. Unique parameter ID and plain-language definition.
2. Numeric value, unit, tolerance or range; otherwise write **TBD**.
3. Evidence class: measured, CAD-derived, calculated, exact supplier datasheet, standard, site-measured, stakeholder-reported, or assumption.
4. Source title, exact revision, page/section or URL, and retrieval date where relevant.
5. Uncertainty, operating conditions and limitations.
6. Status, responsible owner, independent reviewer and approval date.
7. Affected requirements, hazards, load cases, simulations and verification records.

Do not promote an assumption to a specified value because it appears repeatedly in concept documents. Keep source evidence separate from engineering judgement.

## 3. Mechanical geometry closure register

Use the geometry specification as the master parameter dictionary. This table tracks evidence and closure; it does not select dimensions or joint topology.

| ID | Parameter group | Minimum closure evidence | Current state |
|---|---|---|---|
| GEO-01 | Body envelope and structural datums | Dimensioned drawing/CAD, datum definition, tolerance scheme | OPEN |
| GEO-02 | Four hip-mount locations | Coordinates in body frame, mount interfaces, load path | OPEN |
| GEO-03 | Leg segment geometry | Joint-centre dimensions, sections, material and revision | OPEN |
| GEO-04 | Joint axes and zero references | Axis vectors, sign convention, zero pose, range and hard-stop evidence | OPEN |
| GEO-05 | Foot/contact geometry | Sole profile, contact patch, compliance and replaceable interface | OPEN |
| GEO-06 | Ground/body clearance | Defined posture and lowest-point measurement from controlled geometry | OPEN |
| GEO-07 | Stance and support footprint | Foot-contact coordinates and stated support condition | OPEN |
| GEO-08 | Payload and sensor interfaces | Mount coordinates, orientation, fasteners and allowable loads | OPEN |
| GEO-09 | Battery/compute packaging | Envelope, mounting, cooling, cable access and service clearance | OPEN |
| GEO-10 | Collision and reachability | Joint-limit-aware workspace and self-collision review | OPEN |
| GEO-11 | Service and handling interfaces | CAD evidence for lifting, restraint, manual handling and access | OPEN |
| GEO-12 | Manufacturing tolerances | Datum strategy, critical tolerances and inspection method | OPEN |

**Required geometry review:** four-leg architecture preserved; all coordinate frames right-handed and consistently named; joint axes and zero positions unambiguous; collision geometry distinguished from visual geometry; all omitted items documented. Joint count, degrees of freedom, dimensions, materials and foot design remain TBD until reviewed evidence supports a decision.

## 4. Mass, centre-of-gravity and inertia closure

### 4.1 Part-level mass register

| Part / assembly ID | Subsystem | Quantity | Mass (kg) | Evidence class / source | Included in baseline? | Uncertainty | Status |
|---|---|---:|---:|---|---|---|---|
| TBD | Chassis / body | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Four leg structures | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Actuation / transmission | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Feet / contact elements | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Battery / BMS | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Power electronics / harness | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Compute / cooling / storage | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Baseline sensors | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Covers / seals / fasteners | TBD | TBD | TBD | TBD | TBD | OPEN |
| TBD | Mission payload | TBD | TBD | Separate until configuration approval | TBD | TBD | OPEN |

The previously documented **18–22 kg complete-robot direction is a preliminary study target only**, not a measured result or approved mass limit. Count all installed baseline items and explicitly state payload treatment. Avoid double counting supplier assemblies. Record estimated, datasheet, CAD-derived and measured masses separately; show contingency as a distinct line only after uncertainty is characterized.

### 4.2 CoG and inertia register

| Configuration | Mass (kg) | CoG x/y/z and frame | Inertia tensor and frame | Payload position | Evidence / revision | Status |
|---|---:|---|---|---|---|---|
| Baseline empty | TBD | TBD | TBD | N/A / TBD | TBD | OPEN |
| Nominal mission | TBD | TBD | TBD | TBD | TBD | OPEN |
| Maximum approved payload | TBD | TBD | TBD | TBD | TBD | OPEN |
| Worst credible offset | TBD | TBD | TBD | TBD | TBD | OPEN |
| Service / handling state | TBD | TBD | TBD | TBD | TBD | OPEN |

For every result, state included components, coordinate origin, units, calculation method and uncertainty. CoG from CAD must be checked against an independent calculation; physical CoG and total mass require a defined measurement method and instrument calibration when a physical article exists. Do not infer inertia from mass alone.

## 5. Joint and actuator engineering closure

No motor, gearbox, brake, driver or supplier is selected by this workbook. Complete the existing joint-load matrix first; actuator evaluation follows only when geometry, mass properties, motion profile and load cases are sufficiently evidenced.

| Joint ID | Axis / range | Peak torque + duration | Continuous / RMS torque | Speed / acceleration | Thermal duty | Transmission / efficiency | Exact datasheet + provenance | Status |
|---|---|---|---|---|---|---|---|---|
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | NOT SELECTED | OPEN |

For each joint and load case, preserve:
- Positive and negative peak torque, duration and recurrence.
- Continuous and RMS torque over the representative mission.
- Simultaneous torque-speed operating points and mechanical power.
- Holding and unpowered behaviour; brake/passive support rationale if required.
- Gear ratio, efficiency over the relevant operating range, backlash and compliance.
- Current, bus voltage, driver limits, thermal resistance and temperature derating.
- Bearing, shaft, mount and structural load limits.
- Fault response, serviceability, repair route and exact component provenance.

A catalogue headline torque is not a valid selection basis. Do not compare motor-side torque directly with joint-output requirements without transmission ratio and efficiency. A supplier page is not sufficient provenance: retain the exact manufacturer, model/revision, datasheet, operating conditions, licence/usage restrictions where applicable, origin/control evidence and review decision. No quotation, purchase or supplier engagement is authorized.

## 6. Kinematics, dynamics and contact-model inputs

| Model input | Required definition / evidence | Current state |
|---|---|---|
| Joint convention | Names, order, axes, units, zero pose and limits | OPEN |
| Link inertias | Mass, CoG and inertia tensor for every link | OPEN |
| Body inertias | Complete body assembly and payload configurations | OPEN |
| Foot model | Contact geometry, compliance and contact frame | OPEN |
| Collision model | Body/leg geometry, clearances and self-collision pairs | OPEN |
| Motion profile | Candidate gait, phase, duty factor, speed and acceleration | OPEN |
| Contact assumptions | Friction model, compliance and solver parameters with rationale | OPEN |
| Terrain definition | Measured or explicitly parameterized geometry and material assumptions | OPEN |
| Sensor model | Noise, bias, update rate, latency, frame and failure cases | OPEN |
| Model validation reference | Independent analytical checks and later instrumented reference data | OPEN |

Keep visual meshes, collision meshes and inertial properties distinct. Record simplifications and their expected effect. A convenient friction coefficient or terrain profile is an assumption until supported by measurement or a cited, applicable source.

## 7. Mobility scenario-to-evidence matrix

These are engineering scenarios to plan and review, not claims of current capability or permission for physical exposure.

| Scenario ID | Capability question | Required inputs | Evidence required before a pass can be claimed |
|---|---|---|---|
| MOB-01 | Stable four-foot stance | Geometry, CoG, support contacts | Static equilibrium and independent calculation |
| MOB-02 | Controlled baseline gait | Approved gait, dynamics, actuator envelope | Reproducible simulation and reviewed logs |
| MOB-03 | Turning and stopping | Speed, yaw profile, traction and CoG | Dynamic analysis, slip/stability metrics |
| MOB-04 | Slope traversal | Site-derived slope, friction and posture | ODD rationale, stability analysis and staged tests |
| MOB-05 | Uneven terrain | Measured terrain geometry and foot model | Repeatable scenario results by terrain class |
| MOB-06 | Step / threshold negotiation | Step geometry, reach, clearance and impact limits | Collision/reachability checks and controlled verification |
| MOB-07 | Slip detection and response | Contact/sensor model, slip labels and latency | Defined dataset/scenario, confusion metrics and safe-state evidence |
| MOB-08 | Obstacle avoidance / retreat | Perception uncertainty, clearance and route constraints | Scenario logs including abstain/retreat cases |
| MOB-09 | Trip / loss of support | Disturbance model, joint/contact health | Hazard-reviewed simulation; no physical falls authorized |
| MOB-10 | Fall-state assessment / recovery proposal | Structural and actuator limits, eligibility checks | Simulation-only evidence and operator-gated review |
| MOB-11 | Critical sensor / joint fault | Fault model and safety-state transitions | Fault-injection evidence and verified safe-hold behaviour |
| MOB-12 | Repeated mission duty | Mission time history and thermal model | RMS/thermal analysis with assumptions and sensitivity |

Do not use the terms “all-terrain,” “fall-proof,” “autonomous recovery,” or “obstacle capable” as achieved product claims on the basis of a scenario plan.

## 8. Simulation-readiness gate

A quadruped simulation is not ready for engineering conclusions until all applicable items are reviewed:

- [ ] Controlled robot configuration and model revision identified.
- [ ] Four-legged topology and joint frames verified.
- [ ] Link/body masses, CoG and inertias populated from traceable sources.
- [ ] Joint limits and actuator envelopes justified by exact evidence.
- [ ] Collision geometry and contact parameters reviewed.
- [ ] Initial conditions, terrain, payload, sensor profile and random seed recorded.
- [ ] Solver, simulator, dependencies and execution environment versioned.
- [ ] Analytical sanity checks completed for static support and simple joint cases.
- [ ] Failure cases, OOD behaviour and safe-hold transitions included.
- [ ] Logs, metrics, uncertainty and known limitations retained.
- [ ] Independent reviewer signs the model-readiness decision.

Simulation results remain model-dependent. Without comparison against physical reference measurements, label them **SIMULATION-TESTED**, not physically validated. The current repository's screening-corridor world or dry-run intent must not be represented as a validated Sentinel quadruped dynamics model.

## 9. G1 mechanical-definition exit criteria

G1 remains **OPEN** until the review record demonstrates all applicable evidence:

1. Dimensioned four-leg configuration and controlled coordinate frames.
2. Approved joint-axis/range definition and link/foot geometry.
3. Complete baseline mass roll-up with uncertainty and payload treatment.
4. CoG and inertia for named configurations, with calculation checks.
5. Traceable joint load cases and representative motion assumptions.
6. Structural interfaces, clearances, service access and handling provisions.
7. Initial hazard review and explicit unresolved-risk register.
8. Cross-reference to affected system requirements and verification methods.
9. Independent engineering review, decision, date and configuration revision.

A missing value may remain TBD only if the reviewer explicitly accepts it as an open item that does not invalidate the gate. Do not declare G1 closed while critical geometry, mass-property or load-path inputs are unknown.

## 10. Decision and change log

| Date | Configuration / document revision | Decision or change | Evidence links | Impacted IDs | Reviewer | Status |
|---|---|---|---|---|---|---|
| TBD | TBD | Initial workbook created; no design values frozen | This document | All sections | TBD | PROPOSED |

Changes to geometry, joint topology, materials, payload, sensor placement, battery/compute position, gait or ODD must trigger impact review across mass, CoG/inertia, joint loads, thermal/power, collision, safety, simulation and serviceability.

## 11. PUI89 policy and current maturity

- Sentinel remains a four-legged, human-supervised inspection robot dog.
- No China-origin or China-controlled models, datasets, tools, cloud, hardware, suppliers or ownership dependencies.
- No paid APIs, subscriptions, cloud GPUs, procurement, downloads or unapproved dependencies.
- Commercial-use rights and provenance must be verified for each exact resource/version before adoption.
- No fabrication, physical actuation, deliberate fall test, field deployment, certification or customer validation is authorized by this workbook.
- No numeric dimensions, joint count, actuator, battery, payload, gait or mobility envelope is approved here.

**Current maturity:** engineering input framework **PROPOSED**; geometry values **NOT FROZEN**; mass/CoG/inertia **NOT EVIDENCED**; actuator selection **NOT STARTED**; validated quadruped simulation **NOT ESTABLISHED**; G1 **OPEN**.
