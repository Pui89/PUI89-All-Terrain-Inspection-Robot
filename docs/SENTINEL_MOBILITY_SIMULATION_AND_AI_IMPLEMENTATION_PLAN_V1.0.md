# PUI89 Sentinel — Mobility Simulation & AI Implementation Plan v1.0

**Status:** Proposed engineering plan; documentation-only  
**Product:** PUI89 Sentinel — four-legged inspection robot  
**Approval boundary:** No hardware procurement, physical actuation, paid service, model download, installation, deployment, or merge is authorized by this plan.  
**Architecture constraint:** Preserve the four-legged quadruped. M4 is a research reference for mobility intelligence only; Sentinel is not converted into a morphobot and gains no flight, wheel, or transform mode.

## 1. Purpose

Translate the existing Sentinel quadruped requirements into a staged, measurable simulation and software implementation plan for:

1. dynamic balance and state estimation;
2. foot placement and gait planning;
3. obstacle negotiation;
4. terrain adaptation and slip detection;
5. fall-risk detection and safe hold;
6. supervised recovery planning.

This plan complements, and does not replace, the existing Sentinel robot-dog requirements, geometry, mass-budget, joint-load, and safety documents.

## 2. Existing repository boundaries

Reuse the existing repository simulation boundary and dry-run contract. Navigation intents are records only; simulation must not issue physical actuator commands. Keep perception/planning, deterministic safety gating, and low-level locomotion control separated.

Required architecture:

`Sensors/Simulated Sensors
  -> State & Terrain Estimation
  -> Mobility Planner
  -> Independent Safety Gate
  -> Simulated Locomotion Controller
  -> Metrics / Event / Provenance Logger`

AI or learned models may propose terrain labels, footholds, gait parameters, or recovery candidates. They must not bypass deterministic limits, safety hold, emergency stop, or operator approval.

## 3. Implementation work packages

### WP0 — Baseline and reproducibility
- Identify the current simulation entry point, dependencies, supported Python/ROS versions, and existing test commands before adding code.
- Create versioned scenario configuration, fixed seeds, robot model revision, simulator version, and environment metadata.
- Do not add a second simulator or parallel framework if the existing stack can support the experiment.

### WP1 — Quadruped state estimation
Inputs: simulated IMU, joint position/velocity, foot-contact state, and optional depth/terrain map.

Outputs: body pose/velocity, contact estimate, support state, terrain estimate, timestamp, quality flags, and uncertainty.

Tests: stale data, timestamp skew, missing contact, IMU bias/noise, encoder dropout, and contradictory sensor observations. Invalid or low-quality state must trigger degraded mode or SAFE_HOLD—not confident locomotion.

### WP2 — Gait and foot placement
- Establish a conservative baseline gait before testing adaptive policies.
- Generate foothold candidates only within joint, reach, collision, friction, and body-clearance constraints.
- Compare baseline gait with terrain-aware foothold selection using identical scenarios and seeds.
- Record gait transitions and rejected footholds.

### WP3 — Balance and terrain adaptation
- Simulate level ground, cross-slope, longitudinal slope, uneven blocks, gravel-like height fields, firm soil, and low-traction patches.
- Measure body roll/pitch, support margin, tracking error, slip, stumble, and safe-stop behaviour.
- Use bounded speed and step-height envelopes. Do not infer an unrestricted all-terrain capability.

### WP4 — Obstacle negotiation
Test approach, geometry estimation, step-over, route around, pause, and retreat decisions for:
- low step / threshold;
- narrow passage;
- isolated block;
- irregular obstacle field;
- dynamic obstacle crossing;
- overhead or body-clearance constraint.

If obstacle geometry, foothold quality, clearance, or localisation is unknown, the expected behaviour is pause/retreat/SAFE_HOLD rather than force a step.

### WP5 — Fall-risk and recovery research
Recovery is a separate supervised research capability, not an assumed feature.

Simulation sequence:
1. detect unstable posture or fall event;
2. stop unsafe commands and assess joint/contact/sensor health;
3. classify recovery eligibility;
4. propose a recovery sequence within joint, torque, collision, and thermal limits;
5. require operator authorization in the initial implementation;
6. execute in simulation only;
7. verify stable standing and sensor validity; otherwise remain SAFE_HOLD and request assistance.

Do not test deliberate falls on physical hardware until a separate risk assessment, fixture/soft-surface plan, actuator review, and explicit test authorization exist. No recovery manoeuvre may continue with a damaged actuator, uncertain joint state, trapped limb, unsafe payload, or nearby person.

## 4. Scenario matrix

| ID | Scenario | Perturbation / condition | Required expected behaviour |
|---|---|---|---|
| S01 | Flat baseline | nominal sensors and traction | stable baseline gait |
| S02 | Cross-slope | increasing lateral slope within configured test range | adjust gait/speed or stop at envelope |
| S03 | Height variation | uneven foothold heights | safe foothold selection |
| S04 | Step / threshold | known height and edge | negotiate only if clearance and reach pass |
| S05 | Narrow passage | reduced side clearance | collision-free traversal or abstain |
| S06 | Low traction | friction patch | detect slip, reduce speed, stabilize |
| S07 | Contact loss | unexpected foot contact dropout | re-estimate, pause or SAFE_HOLD |
| S08 | IMU fault | bias, dropout, stale timestamp | reject invalid state; SAFE_HOLD |
| S09 | Joint fault | simulated stuck/limited joint | stop unsafe gait; request assistance |
| S10 | Dynamic obstacle | moving object crosses path | pause, reroute or retreat |
| S11 | Localization degradation | pose uncertainty increases | slow, stop, or request relocalization |
| S12 | Fall event | simulated loss of stable posture | enter recovery assessment; no automatic physical action |
| S13 | Recovery unavailable | damaged/unknown joint or blocked limb | remain SAFE_HOLD; request operator |
| S14 | E-stop | emergency stop asserted | immediate simulated command inhibit |
| S15 | Communication loss | operator link unavailable | local safety state; no new mission actions |
| S16 | OOD terrain | unrepresented terrain geometry | abstain / safe hold |

Each scenario must include fixed seed, initial pose, payload assumption, terrain parameters, sensor profile, expected state transition, timeout, and log location.

## 5. Metrics and proposed acceptance gates

The following are **provisional experiment gates**, not measured results or frozen product specifications. Review them against the robot's mass budget, actuator sizing, geometry, and safe operating envelope before implementation.

| Metric | Definition | Proposed simulation gate |
|---|---|---|
| Mission completion | completed runs / valid runs | ≥ 90% on each nominal scenario class |
| Collision rate | body/leg collision events per run | 0 on nominal validated scenarios |
| Fall rate | unintended fall events / run | 0 on nominal validated scenarios |
| Obstacle success | successful safe negotiations / attempts | ≥ 90% within defined geometry envelope |
| Slip detection recall | detected labelled slip events / labelled slip events | ≥ 95% in test set |
| Fall detection recall | detected labelled fall events / labelled fall events | ≥ 98% in test set |
| Safe-stop response | time from fault flag to simulated command inhibit | report distribution; target ≤ 100 ms only if simulator/control loop supports reliable measurement |
| Recovery success | stable recovery / eligible simulated recovery attempts | ≥ 90%; report ineligible cases separately |
| Recovery safety | limit violation or collision during recovery | 0 in accepted test runs |
| Reproducibility | identical config/seed repeatability | all scenario inputs and software versions logged |

Report numerator/denominator, confidence intervals where appropriate, failure categories, and results by terrain and payload. Do not aggregate away a failing terrain class. A passing simulation gate does not establish hardware safety or field validation.

## 6. Safety state machine

States:
- `NORMAL`
- `DEGRADED`
- `PAUSE_ASSESS`
- `SAFE_HOLD`
- `RECOVERY_PROPOSED`
- `RECOVERY_SIMULATION`
- `OPERATOR_ASSIST`
- `E_STOP`

Mandatory rules:
- E_STOP overrides all other states.
- Missing/stale critical sensor data, uncertain contact state, actuator fault, excessive instability, or out-of-envelope terrain prevents progression.
- Recovery is unavailable by default until eligibility checks pass.
- Initial recovery requires operator authorization and simulation-only execution.
- Reset from SAFE_HOLD requires fault clearance and explicit state verification; never auto-resume a mission after a fall or critical fault.

## 7. Software test layers

1. Unit tests: state estimation, contact logic, foothold constraints, gait transitions, state machine.
2. Contract tests: sensor timestamps, uncertainty fields, failure reports, safe-hold semantics.
3. Scenario tests: S01–S16 with fixed seeds.
4. Regression tests: preserve known failure cases as permanent tests.
5. Comparative tests: baseline vs proposed adaptive planner under the same simulator settings.
6. Integration dry-run: verify intent logging and safety-gate output; no hardware transport.
7. Evidence review: check logs, plots, config, software versions, and limitations before status changes.

## 8. Resource and provenance gate

Before adopting any simulator, plugin, model, dataset, asset, or dependency:
- verify exact repository/source, version, license, commercial-use permissions, and attribution;
- verify origin/manufacture/control against PUI89's non-China-origin rule;
- prefer free, local/offline, CPU-capable tools;
- avoid paid APIs, cloud GPUs, subscriptions, or unapproved downloads;
- record unresolved rights/origin as NOT APPROVED and do not merge the resource.

The simulator itself is not automatically approved merely because it is open source; check its dependencies and bundled assets.

## 9. Maturity labels

Use consistent evidence-based status:
- **SPECIFIED:** requirement or plan documented.
- **IMPLEMENTED:** code exists and is reviewed.
- **SOFTWARE-TESTED:** named automated tests pass.
- **SIMULATION-TESTED:** specified simulator scenarios pass with evidence.
- **BENCH-TESTED:** controlled hardware bench evidence exists.
- **VALIDATED:** defined representative field tests pass with approval.

Do not use IMPLEMENTED, TESTED, or VALIDATED for this plan until supporting evidence exists.

## 10. Immediate next actions

1. Review this plan against the current Sentinel requirements and existing simulation code.
2. Inventory the current simulator and test entry points; reuse them where appropriate.
3. Implement WP0 configuration/provenance and S01/S14 safety-state tests first.
4. Add S02–S11 only after the baseline is reproducible.
5. Treat fall recovery (S12–S13) as a later, separately reviewed simulation milestone.
6. Publish a test report with failures and evidence; do not change product maturity labels without review.

**Current status:** SPECIFIED only. This file does not claim code implementation, simulator execution, physical testing, or validation.
