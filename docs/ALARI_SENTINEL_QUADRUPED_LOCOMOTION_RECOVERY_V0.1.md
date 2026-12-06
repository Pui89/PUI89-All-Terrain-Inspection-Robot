# ALARI — Sentinel Quadruped Locomotion & Recovery Specification

**Status: PROPOSED / SPECIFIED.** This document and the reference software do not establish a physical prototype, working gait, autonomous recovery, simulation performance, field deployment, or certification.

## Product boundary

Sentinel remains a **four-legged quadruped inspection robot**. This work does not change its morphology, mission, or supervised operating model. Microduck is a biped research reference only.

## Implemented software slice

The branch adds a pure-Python, dependency-free decision layer:

- `src/pui89_e2e/alari.py`: typed observation and decision contracts; locomotion-state assessment; recovery-state assessment; fail-closed validation.
- `tests/test_alari.py`: deterministic unit tests for priority, malformed data, stale data, confidence gates, and operator authorization.

The module is a **decision-assessment reference**, not a gait controller. It has no motor, ROS, CAN, serial, network, or actuator interface. All outputs set `motion_authorized=False`.

## Decision modes

### Locomotion
- `STOPPED`: emergency stop or safety monitor failure.
- `SAFE_HOLD`: invalid/stale sensor data, communication loss, unknown obstacle clearance, low confidence, or unsafe body attitude/rate.
- `STABLE_GAIT_CANDIDATE`: observations pass configured software gates; this does not command walking.
- `ADAPTIVE_GAIT_CANDIDATE`: observations pass gates and terrain variability suggests a future adaptive policy; this does not select or execute a gait.

### Recovery
- `STOPPED`: emergency stop or safety monitor failure.
- `SAFE_HOLD`: stale/invalid IMU or foot contacts, poor support confidence, unknown obstacle clearance, communication loss, or low confidence.
- `NOT_REQUIRED`: no fall condition is detected.
- `OPERATOR_REQUIRED`: a fall-like condition is detected but operator authorization is absent.
- `RECOVERY_CANDIDATE`: fall-like condition and all software gates pass, with operator authorization. This is still a recommendation only; a human must explicitly confirm through a future, separately verified system.

## Inputs and assumptions

`ALARIObservation` carries observation time, IMU validity/age, four foot-contact states, body tilt, angular rate, terrain and support confidence, obstacle-clear status, communications, safety monitor, operator authorization, and emergency-stop state.

The current default thresholds are provisional software fixtures:
- IMU age maximum: 0.10 s
- Confidence minimum: 0.80
- High terrain variability threshold: 0.60
- Fall-like body tilt threshold: 55 degrees
- Unsafe locomotion tilt threshold: 25 degrees
- Unsafe angular rate threshold: 90 degrees/second

These values are **not validated Sentinel limits**. They must not be used to command hardware. Re-derive them from actual sensor rates, latency, robot geometry, mass distribution, actuator limits, foot contact mechanics, and a documented hazard analysis.

## Safety and verification

- The evaluator never emits joint targets, motor values, torques, velocities, or trajectories.
- Emergency stop and safety-monitor failure take precedence.
- Missing, malformed, stale, non-finite, or low-confidence observations fail closed.
- Recovery is never autonomously executed by this module.
- Unit tests validate software behaviour only; they do not validate physical balance, gait, recovery, or safety.
- Do not add a CI workflow or run GitHub Actions as part of this change. Execute tests locally or in an already-approved environment.

## Next engineering gates

1. Review schema and tests.
2. Define a Sentinel-specific sensor/actuator envelope from actual design evidence.
3. Select only commercial-use-cleared quadruped simulation assets and dependencies; exclude Microduck CC BY-NC-SA STL files.
4. Build a physics simulation and establish baseline tests before any RL policy work.
5. Conduct supervised physical testing only after a documented hazard analysis, independent emergency stop, and explicit approval.

## Reference

Pollen Robotics Microduck: https://pollen-robotics.com/microduck/
Microduck RL repository: https://github.com/pollen-robotics/microduck_rl
License split: repository code Apache-2.0; listed STL meshes CC BY-NC-SA 4.0. PUI89 excludes the non-commercial meshes.
