# PUI89 Sentinel — Hardware Safety Gate Addendum V1.0

**Status:** SPECIFIED — NOT IMPLEMENTED IN HARDWARE; NOT TESTED; NOT VALIDATED  
**Parent standard:** PUI89 Robotics & Mobile Systems Hardware Safety Gate V1.0

## Product-specific scope
Four-legged supervised all-terrain inspection robot for industrial/infrastructure observation and traceable evidence capture. Not a law-enforcement, person-identification, biometric profiling, search, apprehension, narcotics-screening, X-ray, chemical-identification, or hazardous-atmosphere certification system.

## Required locomotion and structure checks
- Joint torque/current/temperature limits, actuator duty cycle, thermal shutdown, geartrain retention, foot contact loads, and mechanical hard stops.
- Centre of gravity and stability margins during stand, walk, turn, reverse, stop, recovery, payload changes, and uneven-ground transitions.
- Detect slip, stumble, foot placement failure, unexpected body attitude, and loss of support; define a controlled stop/stance and human recovery procedure.
- Validate step/obstacle height, slope, cross-slope, surface friction, gap, edge, and load limits individually. Prohibit cliffs/unguarded edges, deep water, unstable structures, confined spaces, and hazardous atmospheres unless separately assessed and explicitly authorized.
- Verify fall protection, pinch-point guarding, battery retention, thermal management, and safe manual handling/recovery mass.

## Sensor and mission boundaries
- RGB, depth, LiDAR, thermal, and IMU are candidate modalities; confirm installed hardware, calibration, blind spots, environmental limits, and failure modes before claiming capability.
- Sensor outputs support inspection observations only. Thermal imagery does not certify material integrity or diagnose people; LiDAR/cameras do not detect toxic gas or certify breathable atmosphere.
- Record uncertainty and sensor disagreement; no identity recognition, biometric templates, person profiling, allegations, or enforcement actions.
- Remote operation must not bypass line-of-sight/site authorization, exclusion zones, E-stop, or operator authority.

## Controlled-test prerequisites
Start with tethered/guarded low-speed tests on a level, surveyed surface and a dummy payload. Increase terrain complexity only after each prior envelope is reviewed. No tests near unprotected edges, deep water, occupied hazardous zones, or unstable structures.

## Product acceptance evidence
Joint/thermal limits; static/dynamic stability; slip/stumble detection; stop and recovery; slope/edge/obstacle envelope; sensor calibration and fault injection; physical E-stop/energy isolation; operator procedure; signed site risk assessment. All are currently NOT YET VERIFIED.
