# PUI89 Sentinel — Safety and Validation Gates

**Canonical product:** PUI89 Sentinel — All-Terrain Inspection Robot Dog  
**Status:** Proposed inspection-safety requirements only. Not a completed hazard analysis, safety case, certification or permission to operate a physical robot.

## 1. Intended use and prohibited use

Sentinel is a human-supervised quadruped concept for authorised environmental, industrial, infrastructure, logistics and selected outdoor inspection. It may support observation and evidence capture for an accountable operator.

It is not authorised by this document to enter hazardous atmospheres, confined spaces, fire zones, floodwater/current, unstable structures, active roadways or other dangerous areas. It is not an emergency responder, enforcement system or autonomous security platform.

Narcotics detection/screening, X-ray screening/payloads/datasets, forensic spectra, chemical identification and enforcement are outside the current Sentinel scope. Historical material is indexed separately and must not be treated as active product requirements.

## 2. Initial hazard register

| Hazard | Foreseeable harm | Required controls and evidence |
|---|---|---|
| Fall / rollover | Damage, injury, uncontrolled recovery | Centre-of-gravity and stability analysis; bounded slope/step/surface envelope; fall detection; controlled recovery test |
| Leg/joint motion | Pinch, crush, shear, entanglement | Guarding, joint limits, torque/current limits, accessible pinch-point review and surrogate testing |
| Traction loss | Slip, fall, uncontrolled movement | Surface-specific tests, state estimation, slip detection, speed limits and safe response |
| Edges/stairs | Fall from height | Define forbidden boundaries; independent edge sensing where required; controlled test fixtures; no stair claim without evidence |
| Human/animal proximity | Collision, fright, injury | Supervised exclusion zone, conservative speed/force limits, operator stop and human-factors review |
| Sensor occlusion/degradation | False safe interpretation | Coverage map, calibration, health/freshness checks, unknown-state handling and fault injection |
| Localisation/communications loss | Unsafe movement or loss of control | Local safety behaviour independent of cloud/network; watchdog; inhibit new movement proposals; verified safe state |
| Battery/electrical/thermal fault | Fire, shock, thermal event | Qualified battery/BMS, fuse, isolation, thermal monitoring, safe charging and component/system tests |
| Weather/environment | Ingress, corrosion, traction loss, overheating | Defined exposure envelope and component/assembled-system testing; no IP or waterproof claim without evidence |
| Site hazard / misuse | Entry into unsafe location | Site authorisation, pre-mission risk review, trained operator, exclusion zones and abort criteria |

## 3. Mandatory safety invariants

1. Human operator retains mission authority.
2. AI perception cannot alone authorise entry into an area or guarantee it is safe.
3. Missing, stale, conflicting, uncalibrated or out-of-envelope data must be shown as UNKNOWN/DEGRADED.
4. Protective stop and actuator limits must not depend solely on AI inference or network availability.
5. No automatic restart after a safety-related fault.
6. Recovery after fall, impact, ingress or battery fault requires human inspection and deliberate reset.
7. All physical tests require an approved test plan, competent operator, safe test area, stop criteria and emergency response.
8. No public performance claim without exact configuration, operating envelope, method, results and limitations.

## 4. Validation gates

- G0 — Scope: authorised inspection mission and prohibited environments approved.
- G1 — Requirements: geometry, gait, payload, sensors, power, communications and operating limits specified.
- G2 — Hazard analysis: hazards, controls, residual risks and reviewer recorded.
- G3 — Simulation: stated terrain/sensor scenarios and limitations recorded.
- G4 — Component/bench: identified actuators, sensors, battery and stop system tested under controlled conditions.
- G5 — Integrated system: interfaces, faults, emergency stop and restart inhibition tested.
- G6 — Supervised field trial: only after G0–G5 review, permissions and risk approval.
- G7 — Release/compliance: destination-market obligations and independent assessments completed as applicable.

A software test cannot pass a physical-safety gate. Simulated, bench, field and certified evidence remain separate.

## 5. Current conclusion

No physical quadruped, integrated sensor suite, calibrated coverage, validated gait, all-terrain capability, endurance or field safety is established by this document. All gates remain open until evidence is recorded and reviewed.
