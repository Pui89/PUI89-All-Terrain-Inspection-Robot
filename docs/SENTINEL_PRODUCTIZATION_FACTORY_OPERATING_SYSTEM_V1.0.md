# PUI89 Sentinel — Productization Factory Operating System v1.0

**Status:** IMPLEMENTED AS DOCUMENTED OPERATING CONTROL; no physical, AI-model, manufacturing or commercial validation is claimed  
**Product:** PUI89 Sentinel — four-legged industrial inspection robot dog  
**Purpose:** Convert an engineering concept into a traceable, manufacturable, supportable and commercially testable product  
**Control principle:** No evidence, no gate pass. No gate pass, no downstream release.

## 1. Factory mission

The Sentinel workcell follows one controlled product lifecycle:

**Customer problem → Product requirements → System architecture → Data & AI → Mechanical/electrical engineering → Simulation → Verification & safety → Manufacturing transfer → Pilot deployment → Commercial release & service.**

The factory produces controlled engineering outputs and evidence packages. It does not mean that a physical factory, production line, prototype or customer deployment currently exists.

## 2. Product definition and commercial focus

### Initial product wedge

Start with one bounded, supervised industrial inspection use case: a quadruped that helps an authorised operator observe designated areas, identify inspection-relevant anomalies and capture traceable evidence.

Do not sell a generic promise of "all-terrain autonomy". Sell a defined inspection workflow with stated site conditions, human supervision, measurable performance and explicit exclusions.

### Buyer and user hypotheses — NOT VALIDATED

| Role | Hypothesis to test |
|---|---|
| Economic buyer | Factory, warehouse, infrastructure or industrial-site operator |
| Technical evaluator | Reliability, maintenance, EHS, automation or engineering team |
| Daily user | Trained inspection/maintenance operator |
| Procurement gatekeeper | Procurement, IT/OT security, legal, safety and site management |
| Pain hypothesis | Repetitive or difficult-to-access inspection routes create operator exposure, access cost, incomplete records or inconsistent evidence |

These are discovery hypotheses, not customer research findings. No customer validation, willingness-to-pay, purchase order or sales pipeline is claimed.

## 3. Product factory stages and release gates

The machine-readable stage definitions are in `config/sentinel_productization_pipeline_v1.json`. This section explains the operating rules.

| Stage | Workcell | Required output | Exit gate |
|---|---|---|---|
| F0 | Product boundary | Product charter, exclusions, intended use, owner and configuration ID | Scope reviewed |
| F1 | Customer discovery | Interview protocol, site workflow, pain evidence, buyer/user map, willingness-to-pay evidence | Evidence from target users; no invented demand |
| F2 | Product requirements | PRS, ODD, measurable requirements, hazards, acceptance criteria | Requirements and ODD approved |
| F3 | System engineering | CAD, geometry, mass/CoG, interfaces, electrical/power architecture, safety concept | Configuration baseline reviewed |
| F4 | Data factory | Data inventory, rights/provenance, collection protocol, annotation guide, quality report, split manifest | Data rights and quality approved |
| F5 | AI factory | Baselines, model cards, reproducible training/evaluation, calibration, OOD and failure reports | Product-specific benchmark gate passed |
| F6 | Physical engineering | Component evidence, actuator/power/thermal sizing, prototype build records and service design | Design and build review passed |
| F7 | Verification & safety | Simulation, bench and controlled site-test reports; risk controls; residual-risk review | Evidence-based verification and safety approval |
| F8 | Manufacturing transfer | Released drawings, BOM, approved-source list, assembly/test instructions, inspection and traceability | Manufacturing handoff review |
| F9 | Pilot & commercial release | Pilot acceptance, support/spares, warranty assumptions, training, cybersecurity, regulatory review, pricing and customer approval | Formal product release decision |

A stage may be marked **BLOCKED** without penalty when prerequisites or evidence are missing. Never mark a stage complete because a document template exists.

## 4. AI and data production line

### 4.1 Data intake

Every dataset, image, video, sensor recording, simulation scene or annotation package must carry:
- Unique resource ID, source URL/provider and exact version.
- Creator/owner and primary-source licence evidence.
- Explicit commercial-use permission and any attribution/share-alike/derivative obligations.
- Country of origin, ownership/control and relevant hosting/processing location.
- Collection date, consent/site authorisation and privacy restrictions where applicable.
- SHA-256 checksum, file inventory and immutable version identifier.
- Sensor calibration, timestamps, coordinate frames, robot configuration and collection conditions.
- Label schema, annotator/reviewer, QA results and known limitations.

**Reject or hold** unknown, non-commercial, research-only, incompatible, unauthorised or China-origin/China-controlled resources under PUI89 policy. Do not download or train on a candidate until it passes review.

### 4.2 Sentinel-specific data contract

Where applicable, synchronise RGB, depth, LiDAR, IMU, joint state, foot-contact and operator annotations. Each sequence must include robot/configuration ID, timestamp basis, frame transforms, terrain and obstacle description, payload assumption, sensor health, uncertainty and event labels.

Keep data classes separate:
- REAL_ROBOT — collected from a real Sentinel hardware configuration.
- THIRD_PARTY_REFERENCE — another manufacturer's robot or environment; never PUI89 performance evidence.
- SIMULATION — generated by a simulator; never counted as physical robot evidence.
- SYNTHETIC — generated or transformed data; never silently mixed with real-world test data.

Split train/validation/test by site, robot, session or sequence to prevent leakage. Preserve an untouched evaluation set.

### 4.3 Model release packet

Every model candidate requires model ID, task, architecture, exact weights/source, code commit, dataset versions, training configuration, random seeds, hardware, dependency/licence manifest, checksums, metrics by condition, calibration, OOD/abstention results, robustness/fault results, latency/memory/power/thermal measurements, limitations and rollback plan.

A model is not approved because it is popular, available on Hugging Face or has a permissive-looking repository licence. Verify the exact weights, code, dependencies and dataset rights independently.

## 5. Physical product engineering line

Sentinel remains a four-legged quadruped. Before hardware selection:
1. Approve the first inspection mission and site ODD.
2. Freeze body/leg geometry, joint axes and ranges, foot contact design and payload interface.
3. Complete part-level mass, CoG and inertia estimates with uncertainty.
4. Derive per-joint load, speed, peak/continuous duty and thermal requirements.
5. Verify exact actuator, driver, battery, BMS, sensor and compute datasheets.
6. Complete provenance, commercial rights, origin/control and replaceability checks.
7. Review independent safety functions, emergency stop, safe hold, communication-loss behaviour and manual recovery.
8. Create a revision-controlled prototype build record before any authorised fabrication.

No motor, battery, sensor, supplier or material is approved by this operating system. No procurement or physical test is authorised by its existence.

## 6. Verification ladder

Evidence must be labelled by its actual source and maturity:

1. ANALYSIS — calculations, CAD checks, hazard analysis.
2. SOFTWARE_TEST — unit/integration tests of software only.
3. SIMULATION — results in a named, versioned simulation configuration.
4. BENCH_TEST — instrumented component or subsystem test.
5. CONTROLLED_ROBOT_TEST — approved test on identified physical robot configuration.
6. SITE_PILOT — supervised test at an authorised site.
7. INDEPENDENT_ASSESSMENT — external test, audit or certification where applicable.

Never upgrade simulation to physical validation, or a software pass to a safety pass. Retain failed runs and corrective actions.

## 7. Manufacturing readiness packet

Before a manufacturing partner can quote or build, the controlled packet must include:
- Product requirements and released configuration baseline.
- CAD/native files, neutral exports, dimensioned drawings, tolerances and GD&T where needed.
- Material/finish/process specifications and inspection methods.
- Released BOM with exact manufacturer part numbers, approved suppliers, country-of-origin evidence and alternates.
- Electrical schematics, harness drawings, connector pinouts, power and protection details.
- Firmware/software/model version and dependency/licence bill of materials.
- Assembly sequence, torque/adhesive/process instructions, calibration and end-of-line tests.
- Quality plan, acceptance criteria, nonconformance/deviation process and serial/lot traceability.
- Service manual, maintenance schedule, diagnostics, spares and repairability plan.
- Packaging, transport, storage, charging and operator training instructions.

A supplier quotation is not design approval. A prototype build is not production release. A production release requires signed engineering, quality, safety and commercial approvals.

## 8. Commercial release and sales evidence

A saleable product requires more than a functioning demo. The release review must examine:

- A clearly defined customer, task, site envelope and measurable outcome.
- Verified performance against a published acceptance protocol.
- Safety case, residual risks, operator training and site permissions.
- Applicable machinery, radio, battery, EMC, cybersecurity, privacy and market-specific regulatory requirements reviewed by qualified parties.
- Manufacturing yield/quality evidence, approved supply chain and service/spares capability.
- Total cost model: BOM, assembly, test, warranty reserve, logistics, support, maintenance and channel margin.
- Commercial terms, warranty limits, installation, training, updates, incident response and end-of-life.
- Customer acceptance evidence and permission to use any testimonial or site image.

Do not publish price, delivery time, runtime, payload, terrain rating, ingress rating, safety certification or customer results without approved evidence and an accountable owner.

## 9. Factory performance dashboard

Track these measures; leave values blank until measured:
- Requirements coverage: requirements with approved verification method / total requirements.
- Evidence completeness: required evidence records accepted / required evidence records.
- Data rights pass rate and dataset QA rejection rate.
- Model quality by terrain/site and failure class, not only aggregate accuracy.
- Calibration, OOD detection, abstention and unsafe-action proposal rate.
- Simulation-to-bench and bench-to-robot correlation.
- Test repeatability and regression rate.
- Mass, power, thermal and runtime against approved requirements.
- Manufacturing first-pass yield, rework, defect escape and supplier traceability.
- Service response, repair time, spare availability and customer acceptance.
- Unit economics and validated willingness-to-pay.

No KPI target is invented in this document. Each target must be set from the product requirement, risk, customer evidence or approved business case.

## 10. Governance and stop rules

- Branch + Draft PR for changes; no main edits, merge, deployment, paid service, CI execution, cloud GPU, purchase, model/data download, fabrication or physical actuation without the required explicit approval.
- No China-origin/China-controlled hardware, software, models, datasets, cloud, suppliers or ownership dependencies.
- Commercial-use-only rights must be verified from primary sources for the exact resource/version.
- No autonomous actuator authority from an AI model. Safety gate and emergency stop remain independent.
- Unknown, stale, conflicting or out-of-distribution observations must be treated as unknown and escalated to the operator.
- No factory, manufacturing, certification, deployment or sales claims without corresponding evidence.

## 11. Current factory status

| Workcell | Status | Evidence boundary |
|---|---|---|
| Product boundary | SPECIFIED | Product identity and exclusions documented |
| Customer discovery | NOT STARTED / NOT VERIFIED | No customer interviews or willingness-to-pay evidence recorded here |
| Requirements & ODD | DOCUMENTED; INPUTS OPEN | Mission assumptions remain provisional |
| Mechanical design | INPUTS OPEN | Geometry and mass properties not frozen |
| Data factory | PIPELINE SPECIFIED | No dataset is approved by this document |
| AI model factory | PIPELINE SPECIFIED | No Sentinel model benchmark is claimed |
| Simulation | PLAN DOCUMENTED | No quadruped locomotion validation claimed |
| Physical prototype | NOT ESTABLISHED | No build evidence claimed |
| Manufacturing transfer | FRAMEWORK SPECIFIED | No released BOM or manufacturing partner approval |
| Commercial release | NOT READY / NOT VERIFIED | No customer acceptance, certification or sales claim |

**Immediate critical path:** F1 customer/site discovery → F2 mission/ODD freeze → F3 dimensioned quadruped configuration → F4 rights-cleared data → F5 reproducible AI baselines. Do not skip ahead to a sales demonstration that implies capabilities not yet proven.
