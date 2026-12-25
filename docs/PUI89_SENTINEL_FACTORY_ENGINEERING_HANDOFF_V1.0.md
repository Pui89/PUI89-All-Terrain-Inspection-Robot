# PUI89 Sentinel — Factory Engineering Feasibility & Handoff

**ID:** PUI89-SEN-FACTORY-001 | **Version:** 1.0 | **Status:** PRELIMINARY — FEASIBILITY / ENGINEERING RFQ ONLY

## 1. Factory request
Assess a human-supervised, four-legged inspection robot for authorised industrial, infrastructure, logistics and selected outdoor environments. Return architecture options, engineering questions, non-binding design/prototype/tooling/test quotation and schedule. Not a production specification.

## 2. Product boundary
Preserve a four-legged quadruped. The robot supports exploration, situational awareness and inspection evidence capture; a human operator retains mission authority. Narcotics detection, X-ray screening, chemical identification, enforcement and weapon functions are excluded. Cameras/depth/LiDAR do not certify breathable air or detect every hazardous gas.

## 3. System architecture to engineer
- Four-legged body and articulated leg modules; exact DOF, linkage, joint axes and actuator arrangement are not frozen.
- Each joint module: motor, transmission, encoder, bearings, seals, thermal path, hard stops and service interface.
- Structural body frame, protected electronics bay, battery enclosure, sensor mounts and flex-rated cable routing.
- Real-time motor-control layer separated from high-level AI; safety stop/disable must not depend only on AI or cloud.
- Modular inspection payload and mechanical/electrical/data interface; sensor suite selected only after mission definition.
- Operator control, telemetry, command acknowledgement, link-loss safe state and manual recovery.
- Replaceable legs/joints, accessible fasteners, diagnostics, calibration and maintenance traceability.

## 4. Inputs to freeze before detailed design
Define one representative mission and ODD: indoor/outdoor, floor/terrain, thresholds, slope, steps/gaps, wet/dust exposure, temperature, lighting, route length, duty cycle, payload, operator distance and communications. Survey actual sites.

Create geometry/mass baseline: coordinate frames, hip locations, link lengths, joint range, foot geometry, body envelope, payload/battery positions, complete mass ledger, centre of gravity, inertia, ground clearance, support polygon and self-collision limits.

Calculate static/dynamic joint torque, peak/continuous torque, speed, power, thermal duty, impact loads, foot friction, stance stability, fall/recovery, structural fatigue and holding behaviour. Do not select actuators from guessed torque values.

## 5. Factory deliverables
1. Mission/ODD and requirements traceability matrix.
2. Kinematic layout, coordinate frames, joint limits and collision envelope.
3. Native CAD, STEP, dimensioned PDF/DXF drawings and GD&T where needed.
4. Mass/CoG report and actuator-sizing workbook with assumptions and load cases.
5. Structural, fatigue, thermal, sealing and cable-flex analyses.
6. Exact actuator/motor/gearbox/encoder MPNs and manufacturer datasheets.
7. Battery/BMS, power distribution, fusing, isolation, wiring, connectors and emergency-stop schematics.
8. Control architecture, firmware interfaces, communication-loss and safe-state behaviour.
9. Payload interface-control document: mounting loads, field of view, calibration and environment limits.
10. Draft BOM with manufacturer, MPN, grade/material, actual origin, manufacturing site, lifecycle and sub-tier traceability.
11. Assembly, fixtures, calibration, inspection and end-of-line test instructions.
12. Prototype quotation and requirements-linked verification plan.

## 6. Safety and verification
Assess unexpected motion, fall/tip, pinch/crush, hot surfaces, battery fire/shock, actuator runaway, communication loss, sensor blindness, unstable terrain and human interaction. Define emergency stop, safe torque disable, speed/force limits, operator controls and recovery. Test joint benches, thermal endurance, gait repeatability, payload, slope/threshold, slip, fall/recovery, ingress, vibration, EMC and supervised mission performance as applicable. Acceptance thresholds must be approved before testing.

## 7. China-free procurement
No China-origin materials, actuators, battery cells, PCBs, sensors, cables, fasteners, tooling, machinery or production inputs. Provide actual manufacturer, MPN, manufacturing site, origin evidence and sub-tier traceability for every BOM line. Unknown origin = HOLD / NOT VERIFIED. No unapproved substitutes.

## 8. RFQ reply and release
Return architecture options, assumptions/questions, calculations, deliverables, schedule, NRE, prototype price/quantity, tooling, testing, lead time, warranty/service and origin-evidence plan. **Allowed now:** feasibility and engineering-services RFQ. **Not allowed:** production release, unreviewed actuator purchase, field deployment or all-terrain performance claims. Prototype gate requires approved ODD, geometry/mass inputs, actuator calculations, safety concept, draft BOM and test plan.

**Thai:** ต้องออกแบบเป็นหุ่นยนต์สี่ขาเท่านั้น กำหนดภารกิจและพื้นที่จริงก่อนคำนวณมิติ น้ำหนัก จุดศูนย์ถ่วง แรงบิดข้อต่อ มอเตอร์ แบตเตอรี่และโครงสร้าง ห้ามเดาค่าแรงบิดหรือใช้สเปกหุ่นยนต์อื่นแทน

**STOP — DO NOT GUESS:** raise a Technical Query for every missing or conflicting value.