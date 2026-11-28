# PUI89 Sentinel — Product Engineering Standard

**Canonical identity:** PUI89 Sentinel — All-Terrain Inspection Robot Dog  
**Status:** Proposed inspection-product engineering baseline; not a completed design, physical prototype, safety approval or certification.

## 1. Mission and scope

Sentinel is a human-supervised quadruped concept for authorised environmental, industrial, infrastructure, logistics and selected outdoor inspection. Its purpose is to help an authorised operator observe conditions and capture traceable inspection evidence.

Active scope: terrain and obstacle awareness, localisation/mapping research, environmental observation, inspection workflow, sensor-health monitoring, uncertainty reporting and human-reviewed evidence capture.

Explicit exclusions: narcotics detection/screening, X-ray screening or payloads, related datasets/forensic spectra, chemical identification and enforcement. These are retired historical work and are not Sentinel product requirements.

Sentinel must not infer that a site is safe to enter from RGB, depth, thermal, LiDAR or AI outputs alone. It is not a hazardous-area entry authority, emergency responder, autonomous security/enforcement system or replacement for certified instruments and competent site procedures.

## 2. Engineering requirements

Before hardware selection, define authorised mission types, users, sites and operating design domain; body dimensions, mass, centre of gravity, payload and service access; leg geometry, joint limits, gait modes, speed, slope, step and terrain boundaries; stability margin, fall detection, recovery and safe handling; sensor modalities, placement, blind spots, calibration and occlusion; compute, power, battery, thermal and communication budgets; operator controls, emergency stop, local status and supervision boundary; environmental and transport limits; maintenance and lifecycle.

All numerical values must be justified by calculations, component data or test evidence. Unknown limits remain TBD; do not invent operating capability.

## 3. Safety architecture

Use layered protection: accountable human operator and clear operating-zone permissions; independent emergency stop and safety supervision; deterministic actuator limits, watchdogs and fault-state management; perception/localisation as fallible information sources; mechanical/electrical protection, guarded pinch points, battery protection and safe charging.

AI perception must not be the sole protection against falls, collisions or unsafe entry. Loss of localisation, sensor health, communication or actuator feedback must trigger a documented restricted or safe state. No unexpected restart after a safety fault.

## 4. Verification and validation

Plan and record static geometry, mass, centre-of-gravity and stability calculations; leg/joint pinch, crush and entanglement review; simulation of terrain, slope, step, slip, fall and recovery; sensor field-of-view, calibration, occlusion and environmental degradation tests; actuator, encoder, IMU, battery, thermal and communication fault injection; independent E-stop and restart-inhibit verification; controlled low-speed bench and terrain tests only after competent safety review; operator usability and emergency-response review.

Separate synthetic, simulated, bench, field and independently certified evidence. A passing software test does not establish quadruped stability or field safety.

## 5. Manufacturing and service package

Prepare controlled CAD/drawings, material and tolerance specifications, leg/actuator interfaces, electrical schematics, wiring/protection, verified BOM, supplier-origin evidence, DFM/DFA review, assembly instructions, inspection criteria, service procedures, spare-parts strategy and traceability. No supplier, part, price, origin or production commitment is approved by this document.

## 6. Current status

Historical screening-era artefacts remain in the repository and are indexed in the Legacy Screening Archive Notice. They are not the active product scope. Physical quadruped integration, gait, terrain capability, endurance, sensor calibration, emergency stopping and field performance remain NOT VERIFIED / NOT VALIDATED.
