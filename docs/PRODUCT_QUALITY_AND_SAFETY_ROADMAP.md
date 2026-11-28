# PUI89 Sentinel — Product Quality and Safety Roadmap

**Status:** Proposed roadmap for the All-Terrain Inspection Robot Dog. No physical performance or safety validation is claimed.

## 1. Quality objective

Develop a human-supervised quadruped inspection system whose requirements, operating limits, failures and evidence can be reviewed by an independent engineering team and a prospective manufacturer.

## 2. Priority work packages

### Q0 — Portfolio and scope integrity
- Use the canonical identity: PUI89 Sentinel — All-Terrain Inspection Robot Dog.
- Keep environmental/industrial inspection as the active scope.
- Exclude retired narcotics, X-ray, forensic, chemical-identification and enforcement work.
- Keep old screening documents and code clearly marked as legacy; do not silently delete historical records.

### Q1 — Requirements and operating envelope
- Define authorised users, inspection tasks, environments and prohibited conditions.
- Establish geometry, mass, payload, centre of gravity, gait and actuator requirements.
- Define slope, step, surface, speed, weather, water, temperature and endurance limits only when supported by engineering evidence.
- Map sensor fields of view, body/leg/payload occlusion, calibration and maintenance access.

### Q2 — Safety engineering
- Perform product-specific hazard analysis using suitable methods such as ISO 12100-style risk assessment, STPA, FMEA and fault-tree analysis.
- Define independent emergency stop, actuator limits, watchdog, safe-state behaviour and restart inhibition.
- Assess falls, rollover, leg/pinch hazards, traction loss, edges/stairs, moving machinery, people, water, dust, heat, battery and communication faults.
- Define operator training, site permission, exclusion zones and emergency recovery.

### Q3 — Software and simulation
- Keep AI proposals separate from actuator permission.
- Test observation provenance, timestamps, uncertainty, sensor-health and failure reports.
- Simulate terrain and sensor faults with explicit assumptions.
- Record all tests, including failures and blocked cases.

### Q4 — Controlled verification
- Verify sensors and actuators individually before integration.
- Use controlled bench tests and safe surrogate fixtures.
- Conduct supervised low-speed terrain trials only after documented risk review and approval.
- Compare simulation with measured physical evidence; never combine them as if equivalent.

### Q5 — Manufacturing readiness
- Complete CAD, drawings, tolerances, materials, wiring, schematics, BOM, supplier provenance, assembly, inspection, service and lifecycle documentation.
- Require dated quotations and exact manufacturer part numbers before cost or sourcing claims.
- Review applicable market regulations and independent test requirements.

## 3. Release gates

A capability cannot advance on document completion alone. Require a reviewed requirement; hazard controls; verified design; test plan; recorded result; residual-risk review; human approval; and clear operating limitations. Certification and market release require applicable independent assessment.

## 4. Explicit non-claims

This roadmap does not claim an integrated quadruped, validated gait, all-terrain performance, hazardous-area suitability, autonomous inspection, installed/calibrated 360-degree sensing, endurance, waterproofing, safety certification or manufacturer acceptance.
