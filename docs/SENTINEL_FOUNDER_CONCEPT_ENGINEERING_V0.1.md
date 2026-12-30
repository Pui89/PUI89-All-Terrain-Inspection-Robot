# PUI89 Sentinel — Founder Concept, Architecture and Engineering Workstream v0.1

**Current product:** supervised four-legged quadruped inspection robot.  
**Status:** envelope/kinematic concept only; no physical prototype or validated terrain capability.

## Product concept
Sentinel is a human-supervised quadruped for authorised industrial, infrastructure, logistics and selected outdoor inspection, situational awareness and evidence capture. It is not an enforcement platform. Narcotics screening, X-ray screening, chemical identification and related legacy scope are excluded.

## Preliminary design envelope
- Length: 850–1,000 mm; width: 450–550 mm; height: 550–700 mm.
- Complete mass target: 18–22 kg.
- Ground-clearance study: 120–180 mm.
- Payload study: 2–4 kg.
- CAD study uses midpoint envelope 925 × 500 × 625 mm. This is a packaging assumption, not a frozen specification.
- Quadruped legs, body, sensor mast and foot envelopes are placeholders; joint axes/ranges, links, actuators and gait are not engineered.

## Architecture
1. Quadruped body/chassis and four articulated leg chains.
2. Actuators, transmissions, encoders and joint controllers (exact topology TBD).
3. Foot contact/force sensing and body IMU for state estimation.
4. Perception package selected for one defined inspection mission; RGB/depth/LiDAR/thermal are candidates, not confirmed hardware.
5. Edge compute and separate low-level safety/motion controller.
6. Battery/BMS, power distribution, thermal and service access.
7. Local communications and antenna placement; no essential cloud dependency.
8. Physical E-stop, supervised mission interface, safe hold and recovery path.
9. Traceable evidence capture, uncertainty and operator-reviewed reports.

## Operating boundary
No hazardous-atmosphere entry, deep water, unstable structures, confined-space entry or unrestricted all-terrain claim. Sensor data cannot certify breathable air. Stop and request recovery when localization, terrain, energy reserve, joint health or operator link is unreliable. AI outputs are advisory; independent safety controls retain stop authority.

## CAD concept
- 3D source: `cad/implementation/SENTINEL_QUADRUPED_ENVELOPE_CONCEPT_V0_1.scad`
- 2D views: `cad/implementation/SENTINEL_QUADRUPED_ENVELOPE_CONCEPT_V0_1.svg`
- The 925 × 500 × 625 mm outer box is the midpoint of current preliminary ranges.
- Body, four leg chains, feet and sensor mast are illustrative envelopes. No kinematic, collision, torque, load, stability or manufacturability claims.
- Native FreeCAD assembly, STEP AP242 and toleranced drawings remain open.

## Engineering closure
Define one authorised mission and ODD; body/leg coordinate frames; joint count/axes/ranges; link lengths; actuator torque-speed/thermal limits; transmission/backlash; foot geometry/contact; mass/CoG/inertia; static/dynamic stability; step/slope/roughness limits; ground pressure; battery/runtime; sensor calibration/occlusion; E-stop and fall recovery; environmental sealing; service and transport.

## BOM / sourcing
Every actuator, gearbox, encoder, bearing, structural member, foot pad, compute board, sensor, battery cell, BMS, connector, harness, E-stop and fastener requires exact MPN, datasheet, quantity, mass, price/date, material, lifecycle, country of origin, manufacturing site, beneficial ownership/control, rights and evidence. ZCOR-6 applies. All candidate lines remain HOLD; no supplier or purchase approved.

## Founder workstream status
- Concept/architecture: DOCUMENTED.
- 3D/2D concept CAD: CREATED; CAD-kernel validation pending.
- Engineering specifications: PARTIAL; kinematics/loads/actuators open.
- BOM/component selection: register created; all HOLD.

**Release:** concept only, not a prototype, validated quadruped, certified machine or manufacturing release.
