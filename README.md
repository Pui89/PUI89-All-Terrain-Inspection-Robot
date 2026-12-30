# PUI89 Sentinel — All-Terrain Inspection Robot Dog

## 360° Engineering — Seven Mandatory Gates

Product-specific engineering workflow covering component/datasheet verification, origin and usage rights, circuit/PCB, CAD, firmware, simulation/testing and physical validation: [Open implementation record](docs/engineering/PUI89_SENTINEL_360_ENGINEERING_IMPLEMENTATION_20261226.md). **DOCUMENTED; gate evidence and physical implementation remain NOT YET VERIFIED.**



**Engineering standard:** [PUI89 AI-First Engineering Adoption Profile](docs/PUI89_AI_FIRST_ENGINEERING_ADOPTION_V1_2026-12-20.md)
[English](README.md) · [ภาษาไทย](README.th.md)

## Preliminary dimensions & mass targets — 2026-12-26

**Status: PROPOSED / NOT ENGINEERING-VALIDATED.**
- **External envelope:** 950 × 500 × 625 mm (L × W × H)
- **Empty / ready mass:** 25–35 kg empty robot target
- **Payload:** 5–8 kg carried payload target
- **Gross / maximum:** ≤43 kg maximum operating-mass design envelope

Payload means carried inspection equipment/load, not a claim about terrain capability. The 43 kg ceiling is the upper combined design envelope, not a validated rating. These are planning values only, not final CAD, verified BOM mass, certified ratings or test results. See the [controlled six-product baseline](https://github.com/Pui89/Pui89.github.io/blob/feat/shared-six-product-dimension-mass-baseline-20261226/docs/PUI89_SIX_PRODUCT_PRELIMINARY_DIMENSION_MASS_BASELINE_2026-12-26.md) for shared definitions and verification gates.



**A supervised four-legged quadruped for exploration, situational awareness and inspection evidence capture.**

[English project page](https://pui89.github.io/sentinel.html) · [ภาษาไทย](https://pui89.github.io/sentinel-th.html) · [PUI89 portfolio](https://pui89.github.io/)

![PUI89 Sentinel quadruped inspection robot concept](docs/images/pui89-sentinel-quadruped-inspection-v3.svg)

*Concept illustration only. It is not evidence of a built, integrated, tested or validated robot.*

## Image Evidence & Licensing Standard

**Real-world reference:** cite photographs of commercial quadruped robots, industrial inspection sensors, rugged terrain and authorised inspection settings. These references demonstrate existing technologies or environments only; they do not establish PUI89 hardware capability.

**PUI89 concept image:** the project illustration in this repository is a proposed four-legged inspection robot design. It is not a built or validated robot.

**Evidence caption:** label every image as *Real-world reference*, *PUI89 concept*, *simulation* or *verified test evidence*. State exactly what the image proves. Do not present third-party equipment as PUI89 equipment, or a concept render as a test result.

**Image source & licence:** Image platforms are discovery sources only; neither is blanket-approved. Use an asset only after verifying its exact commercial-use, derivative-work and redistribution rights. Record the original page, creator, asset URL, licence, attribution text, access date and any modifications. Check each file's individual licence and commercial-use/derivative conditions before reuse; a platform link alone is not proof of permission.

## 3D Product Render — Required View

**Status: PENDING — no approved 3D render asset is committed yet.**

Render PUI89 Sentinel as a **four-legged all-terrain inspection robot dog**. Preserve the quadruped architecture; do not turn it into a morphobot or another legged form. Show plausible proportions, sensor placement and serviceable mechanical packaging without implying validated mobility.

**Required views:** (1) three-quarter front hero view, (2) side view showing all four legs, and (3) sensor/protective-enclosure detail. Label *PUI89 concept / proposed design*. Do not add an image link until the render file is committed and provenance is recorded.

## What this product is

PUI89 Sentinel is a **four-legged ground robot** intended for human-supervised inspection in authorised industrial, infrastructure, logistics and selected outdoor environments. Its mission is to help operators observe difficult-to-access areas and collect traceable evidence while the human operator retains authority.

**ผู้ใช้งาน:** เจ้าหน้าที่ตรวจสอบโรงงาน โครงสร้างพื้นฐาน คลังสินค้า และพื้นที่ที่ได้รับอนุญาต  
**ประโยชน์หลัก:** ช่วยสำรวจ สังเกตสภาพแวดล้อม และรวบรวมหลักฐานเพื่อให้เจ้าหน้าที่ตรวจสอบ โดยมีมนุษย์กำกับภารกิจ

## Product-specific functions

- Quadruped mobility and terrain perception are engineering priorities, not validated capabilities.
- Intended inspection evidence may combine authorised camera, audio, map, spatial and other sensor observations.
- Support operator-reviewed inspection notes, anomaly cues and evidence records.
- Treat uncertain, missing, stale or conflicting observations as unknown and request human review.
- Select payloads and sensors only after the first mission, site hazards and operating envelope are defined.

## What is not established or in scope

- No physical prototype, integrated sensor suite, validated gait, terrain traversal, field deployment or all-terrain performance is established.
- “All-terrain” is the product direction, not a guarantee of access to every surface or hazardous area.
- **Narcotics detection, X-ray screening, chemical identification and enforcement are outside current Sentinel scope.** Historical screening material is legacy work, not current product capability.
- RGB, depth or LiDAR observations alone cannot authorise entry into a hazardous atmosphere.

## Current development status

**Specified — quadruped product requirements are documented.** No physical robot or field validation is claimed.

**Next evidence gate:** select one supervised inspection mission; define its site, users, operating envelope, hazards, sensor requirements and measurable acceptance criteria before selecting hardware.

## Product documentation

- [Complete system blueprint](docs/COMPLETE_SYSTEM_BLUEPRINT.md)
- [Validation matrix](docs/VALIDATION_MATRIX.md)
- [Sentinel quadruped concept and scope](docs/PUI89_SENTINEL_ROBOT_CONCEPT.md)
- [All-terrain quadruped requirements](docs/SENTINEL_ALL_TERRAIN_INSPECTION_ROBOT_DOG_REQUIREMENTS_V0.2.md)
- [Lightweight-to-balanced engineering baseline v0.1](docs/SENTINEL_LIGHTWEIGHT_BALANCED_ENGINEERING_BASELINE_V0.1.md)
- [Mass budget & actuator sizing framework v0.1](docs/SENTINEL_MASS_BUDGET_ACTUATOR_SIZING_FRAMEWORK_V0.1.md)
- [Representative warehouse inspection mission v0.1](docs/SENTINEL_REPRESENTATIVE_MISSION_PROFILE_V0.1.md)
- [Joint load case matrix v0.1](docs/SENTINEL_JOINT_LOAD_CASE_MATRIX_V0.1.md)
- [Robot geometry specification v0.1](docs/SENTINEL_ROBOT_GEOMETRY_SPECIFICATION_V0.1.md)
- [Historical scope migration register](docs/SENTINEL_SCOPE_MIGRATION.md)

## Shared PUI89 engineering

Cross-product architecture, evidence contracts, safety, privacy, security, recovery, device interaction and localization requirements are maintained in the [PUI89 Shared AI Core](https://github.com/Pui89/PUI89-Shared-AI-Core). Sentinel-specific mobility, inspection payloads and mission risks remain defined and validated separately.

Current maturity labels follow the [PUI89 Portfolio Alignment Register](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_PORTFOLIO_ALIGNMENT_REGISTER_2026-11-18.md) and [Evidence-Based Development Maturity Standard](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_DEVELOPMENT_STAGE_STANDARD.md).

## AI Model & Intelligence profile

**Candidate capability profile:** Object Detection, Image Segmentation, Object Tracking, SLAM, Sensor Fusion and Anomaly Detection for supervised quadruped inspection; Predictive Models for condition/risk trends; VLM/LLM for evidence-linked, human-reviewed inspection summaries. No autonomous gait or actuator authority is implied.

All nine shared capability families and their definitions, evaluation requirements, provenance/uncertainty rules and safety boundaries are maintained in the [PUI89 Shared AI Core Model Intelligence Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_MODEL_INTELLIGENCE_FRAMEWORK_V1.0.md). This product profile is a **candidate engineering allocation**, not evidence of model installation, runtime integration, benchmark results, field validation or certified performance. Select and enable each capability only after product-specific requirements, approved data, compute/energy budgets and verification gates are satisfied.

## Robot Capabilities & Functional Capacity

**Scope boundary:** PUI89 Sentinel is currently defined as a human-supervised, four-legged quadruped for exploration, situational awareness and inspection evidence capture in authorised environments. It is not the historical narcotics/X-ray screening concept; narcotics detection, X-ray screening, chemical identification and enforcement are explicitly outside the current product scope.

### 1. Physical capacity
- Four-legged quadruped ground robot; physical prototype and integrated hardware are not established.
- Define dimensions, complete mass, payload, leg reach, foot geometry, centre of gravity, structural limits and recovery/handling points after the first inspection mission is selected.
- Payload and sensor mounting capacity: **TBD**; no carrying rating is claimed.

### 2. Mobility capacity
- Quadruped locomotion and traversal of selected terrain are engineering objectives, not validated capabilities.
- Define gait modes, speed, slope, step/obstacle height, ground clearance, surface friction, stability margins, endurance and recovery behaviour for the chosen mission.
- Do not interpret “all-terrain” as access to every surface or hazardous area.
- **Validated terrain envelope and mobility performance:** not established.

### 3. Perception capacity
- Candidate perception includes authorised camera, audio, spatial/depth, mapping and selected environmental observations appropriate to the inspection mission.
- Support scene understanding, obstacle/terrain cues, anomaly observations, spatial context and traceable inspection evidence.
- Fuse observations with timestamps, source provenance, sensor-health status, confidence and uncertainty.
- Treat missing, stale, conflicting or out-of-distribution observations as unknown and request operator review.
- RGB, depth or LiDAR observations alone cannot establish that a hazardous atmosphere is safe to enter.
- Detection ranges, coverage, localisation accuracy and environmental limits remain TBD.

### 4. Computing capacity
- Define onboard compute, memory, storage, latency and thermal budgets after mission and sensor selection.
- Prefer local processing for inspection data; document model provenance, version, resource use and failure behaviour.
- **Processor, RAM, storage and measured inference performance:** TBD.

### 5. Power capacity
- Define battery chemistry, usable energy, peak leg-actuator power, mission runtime, charging, thermal limits and safe low-battery recovery.
- **Battery capacity, runtime and charging time:** TBD.

### 6. Communication capacity
- Define operator control/telemetry link, range, latency, local data storage, approved remote access and loss-of-link behaviour for the selected site.
- The robot must enter a mission-appropriate safe state on communication loss; no unapproved cloud or remote access is assumed.
- **Protocols, range and link reliability:** TBD.

### 7. Safety capacity
- Require supervised missions, pre-mission site/hazard review, emergency stop, safe gait/actuator state, fall detection/recovery strategy and manual recovery procedures before field trials.
- Do not enter a hazardous atmosphere based solely on robot perception; require appropriate certified instruments and site procedures.
- No autonomous enforcement, pursuit, confrontation or unsupervised entry into dangerous areas is claimed.

### 8. Maintenance capacity
- Plan inspection and replacement for legs, joints, actuators, feet, fasteners, batteries, connectors and sensor mounts.
- Include actuator diagnostics, joint/IMU calibration, sensor cleaning, mechanical wear checks and traceable maintenance history.
- **Service intervals and validated repair procedures:** TBD.

### 9. Operating limits
- Current status is requirements/specification; no physical prototype, integrated sensor suite, validated gait, terrain traversal or field deployment is established.
- Actual payload, terrain, slope, speed, endurance, weather resistance and sensor performance remain TBD.
- Narcotics detection, X-ray screening, chemical identification and enforcement are outside the current Sentinel scope.

**Capacity evidence status:** Quadruped design direction documented; all physical and operational capacities remain TBD / not validated until supported by test evidence.


## Physical & Multimodal Sensor Privacy

PUI89 adopts the [Physical & Multimodal Sensor Privacy Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/privacy/PUI89_PHYSICAL_MULTIMODAL_SENSOR_PRIVACY_STANDARD_V1.0.md) as a shared engineering requirement. Every installed inspection camera requires a manual physical cover; every microphone requires a hardware disconnect. Spatial scans, maps and inspection evidence are local by default. Disabling required perception restricts or stops the supervised mission.

**Evidence status:** requirements/specification only. No product-level hardware implementation or verification is claimed by this README section.


## Long-Life Battery & Energy Intelligence

PUI89 adopts the [Long-Life Battery & Energy Intelligence Standard v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/energy/PUI89_LONG_LIFE_BATTERY_ENERGY_INTELLIGENCE_STANDARD_V1.0.md) as a shared engineering requirement. Prioritise locomotion, perception, mapping, communication and inspection-payload efficiency. Validate mission runtime across terrain and payload, including a safe stop/return reserve.

Battery runtime, chemistry, capacity, cycle life, charging performance and safety compliance remain **TBD until designed and evidenced**. No unverified runtime or battery-life claim is made. The design must include an energy budget, independent BMS protections, thermal/electrical safety, service strategy and representative runtime validation.


## Offline Independence & Connectivity Resilience

**The product must work without the app. Safety must work without connectivity.** Basic supported local operation, local status and safety controls must not require a smartphone, app, Wi-Fi, internet or cloud. The complete printed User Manual and printed Quick Start & Safety Guide are supplied inside the product box in the destination-market language. Both are readable without a smartphone, QR scan, account, app, Wi-Fi or internet. QR and short URL are optional supplements. QR and short URL are optional supplements. On link loss, remote commands are disabled and the product follows its own hazard-based safe state. See the [PUI89 Offline Independence & Connectivity Resilience Standard v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_OFFLINE_INDEPENDENCE_CONNECTIVITY_RESILIENCE_STANDARD_V1.0.md) and the [product manual/Remote Companion specification](docs/PRODUCT_MANUAL_AND_REMOTE_COMPANION_STANDARD_V1.md).

**Product-specific offline baseline:** Physical local operator controls, local stop/emergency stop, local status/fault indication and safe shutdown. A supervised inspection task may continue only if the approved mission risk assessment, onboard sensing and local operator control permit it. On remote-link loss, use the validated mission-specific response (controlled stop, hold, or a verified safe-point procedure); do not assume return-to-home is always safe. No unattended hazardous movement or remote safety override.

These are development requirements, not claims of implemented, tested or validated capability.


## Latest engineering progress — 22 November 2026

**Maturity:** Specified — product and engineering requirements are documented. **Evidence status:** PARTIAL. No physical robot or field capability is established.

**Recent verified repository progress:**
- Merged the representative warehouse inspection mission profile (PR #224), defining a concrete first inspection use case.
- Added and linked the Sentinel geometry specification and joint-load-case matrix as engineering inputs.
- A warehouse site-survey and measurement worksheet is proposed in PR #225; it is not treated as completed site evidence while that PR remains unmerged.

**Not established:** a built quadruped, integrated sensor suite, validated gait or terrain traversal, measured durability, actuator performance, or field safety.

**Next evidence gate:** complete a permitted site survey; baseline the inspection route, operating envelope, hazards, sensor needs and measurable acceptance criteria; then close the mass/actuator budget and prepare separately labelled simulation, bench and controlled-prototype protocols.

**Last reviewed:** 22 November 2026. See [representative mission PR #224](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/pull/224) and [site-survey worksheet PR #225](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/pull/225).

## Global manufacturing engineering

The product-specific [PUI89 Global Manufacturing Design Brief v1.0](docs/PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md) defines the preliminary product envelope, candidate material families, component architecture, global human-factors requirements, extreme-environment design strategy, manufacturing transfer package, quality gates and unresolved specifications. It distinguishes proposed targets from tested or verified performance. Candidate materials and component types are not an approved BOM; exact grades, models, dimensions and tolerances remain open until engineering analysis and validation.

## Global engineering and manufacturing control

For international engineering, factory and worker handoff, use the controlled PUI89 documents:
- [PUI89 Global Engineering & Manufacturing Portal](https://pui89.github.io/global-engineering.html)
- [PUI89 Global Manufacturing Handoff System v1.0](https://github.com/Pui89/Pui89.github.io/blob/main/docs/PUI89_GLOBAL_MANUFACTURING_HANDOFF_SYSTEM_V1.0.md)

**Production rule:** Build, buy, substitute, inspect or release only against the exact approved product configuration, revision, drawing, BOM and work instruction. Missing or conflicting values are **STOP — DO NOT GUESS**; raise a Technical Query (TQ). The shared blank manufacturing templates are being reviewed in [PUI89 website PR #639](https://github.com/Pui89/Pui89.github.io/pull/639) and are not yet production authority.

## Future-Ready Technology Policy

This product follows the portfolio-wide [PUI89 Future-Ready Technology Policy v1.0](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_FUTURE_READY_TECHNOLOGY_POLICY_V1.0.md). The policy requires upgradeable interfaces, evidence-based technology selection, provenance/licence review, local-first resource discipline, compatibility testing, safe fallback and controlled release scope. Technology candidates are reviewed monthly and architecture decisions quarterly. This link records policy adoption intent; it does **not** claim that model switching, hardware abstraction, sensor adapters, automated monitoring or product-level validation are already implemented.

## Product-Specific Technology Upgrade Plan

**Gartner 2026 alignment:** Physical AI, hybrid/AI supercomputing, Digital Provenance and AI Security. See the [canonical portfolio policy](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/architecture/PUI89_FUTURE_READY_TECHNOLOGY_POLICY_V1.0.md).

| Upgrade area | Planned sequence (not yet a capability claim) |
|---|---|
| Multimodal perception | Specify sensor contracts, timestamps, calibration and coordinate frames; validate each sensor stream independently before fusion. |
| Sensor fusion | Evaluate RGB/depth/thermal/LiDAR only where justified by mission needs; measure failure/degraded modes and sensor disagreement. |
| Navigation & quadruped robotics | Define autonomy boundaries, localisation/navigation interfaces and safe-stop behaviour; simulate first, then controlled hardware verification. |
| Edge reliability & mission orchestration | Measure compute/power/thermal budgets; define fallback and fault reporting; permit bounded missions only with explicit human authorization and audit. |

**First gate:** verified platform interfaces, sensor provenance/calibration and simulation-to-hardware test plan. **Status:** Planned roadmap only.


## Long-Term Technology Evolution & Anti-Obsolescence Strategy (2027–2030+)

This forward-looking roadmap extends the current P1–P4 development sequence beyond the 2026 trend baseline. It identifies evaluation horizons, not guaranteed future capabilities or fixed adoption dates. Each technology remains conditional on verified user value, provenance and licensing, target-hardware fit, safety, maintainability and reproducible evidence.

| Horizon | Product evolution focus |
|---|---|
| 2027 | Specify sensor/time/coordinate contracts, calibration records, modular perception interfaces, mission boundaries and safe-stop requirements. |
| 2028 | Evaluate sensor fusion and semantic mapping in simulation and controlled trials; add depth, thermal or ranging sensors only when mission evidence supports them. |
| 2029 | Explore adaptive inspection, robust localisation, degraded-mode autonomy and coordinated multi-robot/fleet concepts under explicit human authorization. |
| 2030+ | Support replaceable compute, sensor and navigation modules with regression-tested upgrades, auditable mission records and product-specific safety envelopes. |

**Continuous anti-obsolescence rule:** review technology signals monthly, architecture quarterly and the full roadmap annually; trigger an out-of-cycle review when a critical dependency is unsupported, a security issue emerges, or measured performance/resource limits are breached. Keep a verified baseline, migration and rollback path, compatibility/regression tests and a documented decision for every upgrade. Do not adopt a trend solely because it is new. **Status:** Planned roadmap; no future capability is claimed as implemented or validated.


---

## Academic Research Direction — Q1-Targeted Study (Proposed)

**Research topic:** Uncertainty-Aware Multimodal AI for Quadruped Environmental Inspection  
**Working manuscript title:** *Reliability-Aware Multimodal Perception and Terrain-Condition Assessment for Human-Supervised Quadruped Inspection*

**Status:** Proposed research direction for academic review. Novelty and feasibility require a systematic literature review and a defined inspection mission. No physical robot, sensor integration or field performance is claimed.

### 1. Problem and motivation

A quadruped inspection platform may encounter changing terrain, poor illumination, occlusion, dust, reflective surfaces and unreliable or unavailable sensors. A perception system that produces a confident output despite degraded evidence can mislead an operator. The research will study how sensor reliability, terrain understanding and uncertainty-aware human review can improve inspection evidence quality.

### 2. Research gap to verify

- Whether sensor-quality-aware fusion outperforms fixed fusion when modalities are missing, stale or degraded.
- How uncertainty should affect terrain and inspection-event interpretation.
- How to preserve traceable links between observations, sensor health, location and operator-reviewed findings.
- Whether results generalise across sites and terrain conditions rather than one controlled route.

### 3. Research questions and hypotheses

- **RQ1:** Does reliability-aware multimodal fusion improve terrain-condition and inspection-cue assessment over single-sensor and fixed-fusion baselines?
- **RQ2:** Can modality-quality estimation detect when a sensor should be down-weighted or excluded?
- **RQ3:** Does uncertainty-aware abstention reduce unsupported inspection conclusions?
- **H1:** Quality-aware fusion will improve robustness under controlled sensor degradation compared with fixed fusion.
- **H2:** Explicit unknown/abstention states will reduce overconfident errors under missing or conflicting sensor evidence.

### 4. Proposed hybrid-AI method and workflow

1. Define one authorised, human-supervised inspection mission and its hazard envelope.
2. Collect time-synchronised RGB, depth and/or LiDAR observations; include thermal or other modalities only if available and justified.
3. Run specialist models for terrain segmentation, obstacle detection and selected anomaly cues.
4. Estimate per-modality freshness, calibration, noise and quality.
5. Compare early, late and quality-aware fusion; use a VLM only for evidence-grounded semantic summaries, never as an unverified sensor substitute.
6. Attach location, timestamp, sensor status, model version and uncertainty to each inspection record.
7. Present recommendations to an operator; retain human authority over movement and mission continuation.

### 5. Candidate datasets and data collection

- **Original data is essential:** authorised, synchronised quadruped inspection sequences with terrain labels, sensor-health metadata, robot pose and operator-reviewed inspection events.
- Candidate transferable benchmarks include **RELLIS-3D** for off-road scene understanding, **SemanticKITTI** for LiDAR semantics, **OpenLORIS-Scene** for long-term RGB-D perception and **TartanAir** for simulation-based visual robustness.
- These datasets are not equivalent to a validated quadruped inspection benchmark. Their modality coverage, origin, licence and suitability must be checked before use.
- Use synthetic modality dropout/noise only as a controlled robustness experiment, clearly separated from real field evidence.

### 6. Experimental design

- **Baselines:** RGB-only specialist model; geometry-only baseline where applicable; conventional early/late fusion; proposed quality-aware fusion.
- **E1:** modality ablation and complementary-sensor contribution.
- **E2:** missing, stale, noisy, misaligned and degraded sensor conditions.
- **E3:** terrain classes, slopes, uneven surfaces, shadows, glare and occlusion.
- **E4:** uncertainty calibration, abstention and operator-review workload.
- **E5:** held-out site/route and repeated-session generalisation.
- **E6:** inference latency, memory and power/energy only where measured on declared hardware.

**Primary outcomes:** pre-register terrain/inspection event macro-F1 or event-level recall at a defined false-alarm rate.  
**Secondary outcomes:** localisation error, false-safe/false-hazard rates, calibration, abstention coverage, evidence completeness, latency and resource use.

### 7. Expected scientific contribution

A reproducible inspection-perception benchmark/protocol and a reliability-aware multimodal fusion method that explicitly models sensor quality, uncertainty and human review for quadruped environmental inspection.

### 8. Safety, ethics and publication gates

Sentinel remains a **human-supervised four-legged inspection robot**. Narcotics screening, X-ray screening, chemical identification and enforcement are outside scope. Do not infer that an environment is safe to enter from RGB, depth or LiDAR alone. Require site-specific hazard assessment and appropriate certified instruments where needed. No gait, terrain traversal, physical integration or field performance is claimed until separately tested. Protect site-sensitive data and obtain permissions. Q1 publication is a target, not a guarantee.

## 360° Intelligence

The [360° Intelligence Profile v1.0](docs/PUI89_360_DEGREE_INTELLIGENCE_PROFILE_V1.0.md) defines supervised quadruped surround perception for authorised industrial, infrastructure, logistics and selected outdoor inspection missions. It covers body-frame sectors, leg/foot and payload occlusion, terrain cues, sensor synchronisation, localisation evidence, and human-reviewed inspection records.

**Scope clarification:** Sentinel is the All-Terrain Exploration & Inspection Robot Dog. Narcotics detection, X-ray screening, X-ray/narcotics datasets, related forensic spectra, chemical identification and enforcement are excluded. **Status: Proposed**; no integrated 360° sensor suite or physical field validation is established.



## Environmental, Material & Safety Qualification

This product follows the [PUI89 Six-Product Environmental, Material & Safety Qualification Framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md). Sentinel-specific candidate requirements cover protected electronics, separately assessed joints/actuators/connectors, mud and dust ingress, impact/vibration, replaceable abrasion-resistant foot pads, cable strain relief, corrosion and battery thermal safety. All ratings and material choices are proposed only; no product-level IP rating or terrain/weather validation is claimed.


## Vibration Detection & Console Classification

**Status: Proposed / Not implemented / Not tested.** Vibration monitoring requires physical sensing hardware plus embedded acquisition and software/AI analysis; it is not AI-only. Candidate hardware: a body-mounted IMU, with optional accelerometers on selected leg/actuator modules after design review. Analyse gait/footfall patterns, abnormal joint/actuator vibration and impact/fall evidence while accounting for terrain.

The product console must separately show: **Hardware** (sensor present/type/location/connection/calibration); **Embedded & Signal Processing** (acquisition, RMS/peak/FFT and data quality); **AI/Analytics** (anomaly/trend model and confidence); **Integration** (module mapping and maintenance workflow); and **Overall capability** (Hardware required / AI-Software only / Hardware + AI / Not available). Use explicit Not installed, No live data, Not tested and TBD states. Never fabricate live vibration values or show healthy status without sensor data. Sensor model, range, bandwidth, sampling, mounting, calibration, baseline, thresholds, false alarms and detection latency require evidence. AI diagnosis is advisory; independent safety controls retain stop authority. See the shared [six-product vibration and console framework](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/feature/vibration-detection-console-v1/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.md).


## Local Product Console — Proposed

**Status: Proposed / Not implemented / Not tested.** No physical Sentinel console, selected display hardware or live robot-console integration is established.

The product-specific console is intended to support local mission setup, robot readiness, locomotion state, perception and sensor health, battery/power status, terrain and obstacle warnings, fault review, operator-approved mission actions and safe-stop confirmation.

- Operate locally without requiring a phone application, remote-control service, cloud account or internet for essential functions.
- Show actual sensor measurements, AI interpretations, uncertainty, stale/missing inputs and faults as distinct states.
- Provide a physical, independently wired emergency-stop path and a safety controller appropriate to the mobile robot's hazard analysis. A touchscreen stop or shutdown control is not an emergency stop.
- The robot must reach a defined safe state if the console freezes, AI fails, communications are lost or required sensor data becomes invalid.
- Use POWER OFF → POWER ON/SELF-CHECK → NOT READY/READY → OPERATING → STOPPING → SHUTDOWN, with FAULT/RECOVERY handling.

See the [PUI89 Universal Local Console Architecture v1.0 — Draft PR](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/210). This profile is a proposed requirement, not evidence of a functioning robot or console.


## Simple Local Intelligence for Offline and Uncertain Conditions

**Design requirement — not implemented or field-validated.** Keep essential functions on-device; no mandatory cloud, internet, phone app or remote control. Use energy conservatively: warn at a validated low-power threshold, shed nonessential workloads first, and preserve energy for a safe stop. Do not assume self-charging or unlimited runtime.

Sentinel field behavior: use onboard maps/models and sensors only where implemented and validated. If localization, terrain perception or energy reserve becomes unreliable, stop in a safe state and request recovery; do not continue blindly or promise a return route.

When inputs are missing, stale, conflicting or unreliable, show the reason and abstain from the affected action. Use only verified local data and capabilities. If safety, route confidence or energy reserve is insufficient, enter SAFE STOP / NEED HELP rather than guessing. “Offline capable” does not mean guaranteed operation in every remote, wild, underground or deep-field environment.


## Portfolio alignment update — 28 November 2026

The canonical product identity is **PUI89 Sentinel — All-Terrain Inspection Robot Dog**: a supervised quadruped for environmental inspection, situational awareness and evidence capture. RGB, depth, thermal and 360° LiDAR are research sensor modalities/candidates, not confirmation that these sensors are purchased, installed or calibrated. All-terrain mobility, endurance and field performance remain unvalidated. Narcotics detection/screening, X-ray screening and related forensic spectra/datasets are outside current scope.

The first hardware-cost estimate remains **TBD** until the supervised mission, operating envelope, quadruped base, payload, sensor configuration, exact parts, origin evidence and dated quotations are defined. See the [six-product BOM and cost framework](https://github.com/Pui89/PUI89-Research/blob/main/docs/PROTOTYPE_BOM_AND_COST_FRAMEWORK.md).


## Current inspection scope and historical screening archive

The active Sentinel product is the **PUI89 Sentinel — All-Terrain Inspection Robot Dog**, a human-supervised quadruped for authorised environmental and industrial inspection. Narcotics screening, X-ray, forensic spectra/datasets, chemical identification and enforcement are excluded. Historical screening-era documents, code and workflow definitions are retained only for traceability and are indexed in [Legacy Screening Archive Notice](docs/legacy-screening/README.md). Their presence does not indicate active functionality or approval.

## PUI89 Product Excellence Standard

**Easy to Engineer. Easy to Use. Loved by Customers.**

Sentinel must be understandable to engineers and operators, straightforward to maintain, premium in construction and effective at its defined inspection mission.
- **Engineerability:** documented modular mechanical/electrical/software interfaces, controlled drawings and BOM, accessible service points and clear diagnostics.
- **Ease of use:** straightforward supervised mission setup, clear controls/status and operator-reviewed evidence reports.
- **Premium quality:** refined, durable, cleanable construction and professional industrial finish.
- **Performance:** define and test mission-specific mobility, stability, obstacle negotiation, inspection coverage, sensing quality, runtime, noise and recovery. “All-terrain” is a direction, not a guarantee for every surface.
- **Safety:** supervised operation, defined operating envelope, emergency stop, safe-stop, loss-of-link response, hazard review and recoverability. RGB/depth/LiDAR alone cannot establish hazardous-atmosphere safety.
- **Commercial objective:** validate industrial buyer needs, procurement, service model, lifecycle cost and positive unit economics. Profitability and best-seller potential are goals, not established results.

**Customer experience goal:** operators can prepare a mission, understand observations, review uncertain findings and export traceable evidence without needing robotics expertise.

**Evidence boundary:** no physical prototype, validated gait, all-terrain capability, field deployment or certification is claimed.

**Mass-production gate:** document prototype verification, safety/reliability testing, manufacturing quality readiness, applicable regulatory approvals and accepted pilot production before authorization.

## Reinforcement Learning & Research Links

**Status: proposed simulation research direction only.** RL may be studied for quadruped balance, foothold selection, rough-terrain adaptation, obstacle negotiation and recovery after loss of balance. A third-party quadruped policy is a research comparator—not a PUI89 Sentinel controller or proof of hardware compatibility. Physical actuation remains out of scope until separately engineered and safety-validated.

- [Hugging Face — ANYmal-D PPO rough-terrain policy](https://huggingface.co/cagataydev/strands-isaaclab-anymald-rough-policy) — comparator only; exact licence, checkpoint provenance, dependencies and commercial-use rights remain **HOLD**.
- [PUI89-Research — six-project Q1 publication programme](https://github.com/Pui89/PUI89-Research/tree/main/docs/q1-publication)
- [Six-project study blueprints](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md)
- [End-to-end research plans](https://github.com/Pui89/PUI89-Research/tree/main/docs/q1-publication/end-to-end)
- [Existing Hugging Face model integration notes](docs/HUGGING_FACE_MODEL_INTEGRATION.md)

**Resource rule:** free access is not commercial permission. Verify exact files, upstream source authority, licence, commercial ML rights, non-China origin/control and dependencies before use. Free local compute only; no paid API, subscription or hosted GPU.

## Canonical Q1 Research Topics & Academic Collaboration

The two candidate studies for Sentinel are maintained in the central PUI89-Research register. Sentinel remains a four-legged inspection robot; narcotics/X-ray screening is excluded. These are proposed topics, not confirmed novelty or completed experiments.

1. **S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots**
2. **S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection**

- [Canonical 12-topic Q1 portfolio and lecturer collaboration framework](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md)
- [Sentinel end-to-end research plan](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/end-to-end/02-pui89-sentinel.md)
- [Six-project study blueprints](https://github.com/Pui89/PUI89-Research/blob/main/docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md)

Topic IDs and titles above follow the central register. Lecturer participation and authorship remain unconfirmed until explicitly agreed.


## Dataset Annotation & Evidence

- [Product-specific Annotation Handbook v1.0](docs/evidence/PUI89_ANNOTATION_HANDBOOK_v1.md)
- [Thai Annotation Handbook v1.0](docs/evidence/PUI89_ANNOTATION_HANDBOOK_v1.th.md)

Handbook status is SPECIFIED. It defines labels and review rules; it does not mean data has been acquired, annotated, tested or validated.

## 2027–2028 engineering upgrade direction

Sentinel remains a **four-legged quadruped inspection robot**. The next research and engineering priorities are balance under disturbances, recovery after loss of balance, obstacle negotiation, terrain adaptation, foothold selection, locomotion energy budgeting, supervised mission planning, 3D mapping and inspection anomaly evidence. The quadruped form factor is retained; this programme does not turn Sentinel into a morphobot or a different robot architecture.

Begin with simulation and measurable load/terrain test cases, then controlled physical tests only when a prototype and safe test environment exist. Define payload, mass, speed, slope, step, endurance and environmental limits from engineering analysis rather than assumptions. Human supervision remains mandatory for hazardous inspection. Narcotics detection, X-ray screening and enforcement remain out of scope. No all-terrain capability or field reliability is claimed without evidence.

## 2027–2028 engineering upgrade direction

Sentinel remains a **four-legged quadruped inspection robot**. Priorities are balance under disturbances, recovery after loss of balance, obstacle negotiation, terrain adaptation, foothold selection, locomotion energy budgeting, supervised mission planning, 3D mapping and inspection anomaly evidence. The quadruped form factor is retained; Sentinel is not being changed into a morphobot or another robot architecture.

Begin with simulation and measurable load/terrain test cases, then controlled physical tests only when a prototype and safe test environment exist. Define payload, mass, speed, slope, step, endurance and environmental limits from engineering analysis. Human supervision remains mandatory for hazardous inspection. Narcotics detection, X-ray screening and enforcement remain out of scope. No all-terrain capability or field reliability is claimed without evidence.


## 4D Product Visualization — Concept Sequence

![PUI89 Sentinel 4D time-sequenced concept visualization](docs/images/pui89-sentinel-4d-concept-sequence.svg)

This 4D visual is a **concept storyboard**: a product/system concept shown across four ordered states (3D concept + time dimension). It is not a literal fourth spatial dimension, animated simulation, measured trajectory, physical prototype or verified performance result. The sequence communicates the intended workflow only; hardware geometry, timing, sensor behaviour and performance remain subject to engineering design and validation. **CONCEPT VISUALIZATION — NOT VALIDATED TEST EVIDENCE.**


## Recommended next milestone — one supervised inspection mission

Before selecting hardware or expanding autonomy, choose one authorised inspection scenario (for example, visual inspection of a defined industrial asset in a controlled site).

- Define operator, site permission, route, environmental limits, hazards, emergency stop/recovery and prohibited areas.
- Specify only the sensors needed for that mission; record source/licence and commercial-use rights for all software, models and datasets.
- Establish measurable acceptance criteria for observation coverage, timestamped evidence, localisation/telemetry availability, safe stop and operator takeover.
- Evaluate perception in simulation and with recorded/labelled data first; separate simulation results from physical robot results.
- Keep hazardous-atmosphere entry, rescue, security enforcement and unsupported chemical/narcotics detection outside the capability claims.

**Next deliverable:** mission brief, hazard analysis, sensor requirements, evaluation protocol and failure-mode register. Physical mobility, payload, endurance and all-terrain capability remain NOT YET VERIFIED.


## Wave 35 — Multi-model perception & real-media integration

- [Sentinel model/perception and real-media plan](docs/PUI89_MODEL_PERCEPTION_AND_REAL_MEDIA_WAVE35.md) — task-mapped candidate stack, real still/video capture requirements, evidence splits and rights/safety gates. Candidate models remain HOLD/DISCOVERY_ONLY; no media or training is claimed.

- [Project real-media intake template](data/REAL_MEDIA_INTAKE_REGISTER_WAVE35_TEMPLATE.csv) — P05/P06 placeholders; no media acquired; rights and provenance gates required.

## Wave 37 — First-party real-media capture

- [P05/P06 first-party capture plan](docs/PUI89_WAVE37_FIRST_PARTY_CAPTURE_P05_06.md)


## Preliminary global product dimensions — design targets only

- **Standing envelope:** 850–1,000 L × 450–550 W × 550–700 H mm (sensor mast and gait extremes to be specified separately).
- **Complete mass target:** 18–22 kg, including battery, sensors, compute and protective covers.
- **Ground-clearance study:** 120–180 mm; **payload study:** 2–4 kg, subject to joint, thermal, stability and endurance analysis.

The sizing balances industrial access, outdoor mobility, serviceability and a stable inspection payload. These are not measured prototype dimensions or guaranteed all-terrain limits. Mission-specific slopes, steps, foot geometry, water exposure and endurance require separate validation.

## Preliminary global product dimensions — design targets only

- **Standing envelope:** 850–1,000 L × 450–550 W × 550–700 H mm (sensor mast and gait extremes to be specified separately).
- **Complete mass target:** 18–22 kg, including battery, sensors, compute and protective covers.
- **Ground-clearance study:** 120–180 mm; **payload study:** 2–4 kg, subject to joint, thermal, stability and endurance analysis.

The sizing balances industrial access, outdoor mobility, serviceability and a stable inspection payload. These are not measured prototype dimensions or guaranteed all-terrain limits. Mission-specific slopes, steps, foot geometry, water exposure and endurance require separate validation.

## Natural Rubber × AI & Robotics Integration

- [Natural Rubber Integration — PUI89 Sentinel](docs/materials/PUI89_NATURAL_RUBBER_INTEGRATION_SENTINEL_20261219.md) — proposed material applications, existing research-topic mapping, physical/AI interfaces, test metrics, evidence gates and validation boundaries. **DOCUMENTED / PROPOSED; no material tests or product validation are claimed.**


## Cybersecurity and Secure-by-Design

- [Repository security policy](SECURITY.md) — product-specific cybersecurity requirements, evidence gates, zero-cost constraints and incident-response baseline.

## Post-Patch Compromise Recovery

[Post-Patch Compromise Assessment & Persistence Recovery](POST_PATCH_COMPROMISE_ASSESSMENT.md) — privileged-identity review, persistence hunting, secret rotation, downstream investigation, integrity restoration and evidence-based recovery. Documentation baseline; operational verification is separate.

## Manufacturing partner and supply-chain eligibility

All manufacturing partners, suppliers, components, materials, equipment, and production inputs for this product must comply with the [PUI89 Non-Chinese Ownership & China-Free Supply Chain Policy](https://github.com/Pui89/PUI89-MOS/blob/main/docs/PUI89_NON_CHINESE_OWNERSHIP_AND_CHINA_FREE_SUPPLY_CHAIN_POLICY_V1_2026-12-25.md). Thai and non-Chinese foreign ownership are permitted subject to due diligence. Chinese direct/indirect ownership or control, Chinese-company joint ventures or strategic/manufacturing partnerships, and China-origin inputs are prohibited. Every supplier and BOM line requires origin and ownership evidence; missing evidence is **HOLD / NOT VERIFIED**, not approval. This policy does not imply that any supplier has already passed screening.


## Engineering CAD Standard

The product adopts the [PUI89 Free CAD Master Standard](docs/PUI89_FREE_CAD_MASTER_STANDARD_V1.0.md) for mechanical CAD, electronics CAD, robotics description, simulation, file authority, BOM completeness and engineering evidence gates. This is a tooling/design policy, not a claim of a released or validated product model.
