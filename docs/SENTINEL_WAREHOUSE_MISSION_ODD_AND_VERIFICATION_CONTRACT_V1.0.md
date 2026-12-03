# PUI89 Sentinel — Warehouse Mission ODD & Verification Contract v1.0

**Status:** Proposed engineering contract; values inherited from the representative mission profile are planning assumptions  
**Product:** Sentinel four-legged, human-supervised inspection robot  
**Purpose:** Convert mission profile v0.1 into traceable test inputs and pass/fail definitions  
**Evidence maturity:** SPECIFIED — no simulator or physical test results are reported

## 1. Mission contract

The reference mission is an indoor warehouse/factory inspection route with five stop-and-observe checkpoints and a return to the designated start/safe point.

| Item | Reference value | Engineering treatment |
|---|---|---|
| Total route | 300 m including return | Planning assumption; replace with surveyed route |
| Mission elapsed time | 30 min including preflight/checkpoint dwell | Planning assumption; verify feasibility |
| Moving speed | 0.3–0.5 m/s | Target band; not a demonstrated speed |
| Checkpoints | 5 | Planning value |
| Checkpoint dwell | 90 s each | Planning value |
| Surface | Dry concrete, level or near-level | ODD condition |
| Nominal slope | Up to 5° | Preliminary boundary; requires risk review and model verification |
| Robot mass | 18–22 kg preliminary target | Not measured; includes complete system only when mass budget defines it |
| Payload | TBD | Must be declared before model freeze |
| Operator | One trained supervisor | Proposed operational staffing |
| Architecture | Four-legged quadruped | Fixed product constraint |

**No performance claim:** these values define the initial engineering case only. They do not prove that Sentinel can walk this route, meet this speed, tolerate 5°, or complete a 30-minute mission.

## 2. Operating design domain (ODD)

### 2.1 Included in the first simulation/design case
- Indoor, surveyed, authorised warehouse or factory route.
- Dry concrete floor with recorded surface condition.
- Static route geometry and known inspection checkpoints.
- Low-speed supervised transit and stop-at-checkpoint observation.
- Defined route, return path, turning areas and safe stopping locations.
- Synthetic or de-identified simulation obstacles for software tests.

### 2.2 Excluded until separately assessed
- Stairs, unmeasured steps, gaps, pits, edges or unsupported surfaces.
- Wet, oily, loose, dusty/slippery or unknown-friction floors.
- Outdoor terrain, rain, floodwater or all-terrain operation.
- Hazardous, explosive, toxic, oxygen-deficient or otherwise unsafe atmospheres.
- Operation in active traffic lanes or close to people without a site-specific risk assessment and separation controls.
- Manipulation, towing, carrying or payloads beyond the approved mass/CoG envelope.
- Autonomous mission continuation after a critical fault, fall, uncertain state or communication loss.
- Any physical fall/recovery experiment without a separate approved safety plan.

Unknown conditions must be treated as **unknown**, not inferred to be safe.

## 3. Required site survey record

Before the mission is treated as a real factory test case, record:

- Site owner and written access/operation authorisation.
- Floor plan revision, route start/end, checkpoint coordinates and return route.
- Total path distance, turns, turning radius/clearance and narrowest passage.
- Floor material, surface condition, joints, thresholds, slopes and edge profiles.
- Static obstacle dimensions and dynamic human/vehicle traffic assumptions.
- Required inspection targets, sensor viewpoints and permitted data capture.
- Ambient temperature, dust/moisture conditions and any relevant environmental limits.
- Wireless coverage, communication dead zones and local operator location.
- Safe stop points, exclusion zones, emergency procedures and evacuation routes.
- Measurement method, instrument, date, uncertainty and responsible reviewer for each numeric value.

No site-specific value may be silently substituted for the proposed mission assumptions.

## 4. Mission-level requirements and verification

| ID | Requirement | Verification method | Pass/fail evidence |
|---|---|---|---|
| M-01 | Mission configuration is versioned and complete | Configuration review | All mandatory fields populated; unknowns explicitly marked |
| M-02 | Robot remains within approved ODD | Scenario and boundary tests | ODD boundary crossing causes stop/retreat/SAFE_HOLD as specified |
| M-03 | Robot follows route and returns to safe point | Simulation route test, later controlled bench/field test | Route completion, deviation and return criteria recorded; numeric limits approved before test |
| M-04 | Robot stops at each checkpoint | Checkpoint scenario test | Correct checkpoint ID, stop event and timestamp for all five points |
| M-05 | Inspection evidence is traceable | Data-contract test | Every observation includes time, source/sensor ID, checkpoint, quality/confidence and integrity metadata |
| M-06 | Uncertain perception does not create a false-safe decision | Fault/OOD tests | Unknown, stale or conflicting inputs cause abstention or safe-state transition |
| M-07 | Obstacle response is bounded | Obstacle tests | Stop, route-around or retreat within approved clearance; no forced step |
| M-08 | Critical sensor/actuator faults are handled | Fault injection | Unsafe command inhibited; transition and reason logged |
| M-09 | Communication loss does not trigger unsafe continuation | Link-loss test | Local safe-state behaviour follows approved mission policy; no cloud dependency |
| M-10 | Energy reserve supports safe completion/return | Energy model then measured test | Minimum reserve threshold approved before test; reserve and estimate error reported |
| M-11 | Operator retains authority | Human-interface/contract test | No autonomous mission start, unsafe resume or recovery without required operator action |
| M-12 | Mission results are reproducible | Repeated fixed-seed simulation | Same configuration/seed and pinned software produce traceable repeat runs; variability reported |

For every requirement, record requirement owner, test ID, preconditions, test procedure, expected result, actual result, evidence path, reviewer, defects and disposition. A requirement without an executed test remains **NOT TESTED**.

## 5. Mission state sequence

1. **PRE-MISSION:** operator verifies site authorisation, route revision, E-stop, battery, sensor health and communication.
2. **READY:** all preconditions pass; operator explicitly starts mission.
3. **TRANSIT:** supervised low-speed route following inside ODD.
4. **CHECKPOINT_STOP:** controlled stop; verify standstill and collect approved observations.
5. **OPERATOR_REVIEW:** show evidence and uncertainty; operator may continue, pause or abort.
6. **RETURN:** route to designated safe point when mission policy permits.
7. **COMPLETE:** report route/checkpoint coverage, faults, intervention, energy and evidence status.
8. **SAFE_HOLD / OPERATOR_ASSIST / E_STOP:** override mission progression; no automatic restart after critical fault.

State transition implementation must be deterministic and separately tested. AI perception or language output cannot override safety-state logic.

## 6. Initial test campaign

### Phase A — Configuration and static model checks
- A01: configuration completeness and checksum.
- A02: kinematic reach and joint-limit review.
- A03: self-collision and body/foot clearance.
- A04: mass, CoG and inertia consistency review.
- A05: contact geometry and units sanity checks.

### Phase B — Simulation functional tests
- B01: flat-floor stance and standstill.
- B02: straight route with five checkpoint stops.
- B03: turns and narrow-passage boundary.
- B04: surveyed threshold within the approved envelope; otherwise abstain.
- B05: obstacle appears on route; stop or route around.
- B06: surface friction changes; detect slip and reduce/stop.
- B07: IMU/joint/contact data stale or missing.
- B08: localisation uncertainty exceeds approved limit.
- B09: communication link lost.
- B10: low-energy condition before return.
- B11: OOD terrain and unknown obstacle geometry.
- B12: E-stop from every mission state.

### Phase C — Robustness and regression
- C01: repeat each deterministic scenario with pinned seed and configuration.
- C02: sweep approved parameter ranges; report worst-case results, not only averages.
- C03: retain every failure as a regression case.
- C04: compare deterministic baseline against any proposed AI/adaptive planner under identical conditions.
- C05: measure CPU, memory, latency and thermal load on approved local hardware.

### Phase D — Controlled physical readiness (future separate approval)
No physical test is authorised by this document. A future test requires reviewed hardware, risk assessment, mechanical inspection, hard E-stop, test area/exclusion zone, operator, instrumentation, staged procedure, abort criteria and explicit approval. Begin with restrained/static checks; do not start with autonomous walking or deliberate falls.

## 7. Freeze gates before simulation

Do not build a performance-bearing quadruped model until the following are reviewed:
- Mission profile and ODD revision.
- Robot dimensions, link frames, joint axes/ranges and foot geometry.
- Complete mass and segment mass distribution.
- Centre of gravity and inertial properties.
- Actuator continuous/peak torque, speed, thermal and driver limits.
- Payload mass, mounting location and sensor transforms.
- Collision geometry, contact/friction assumptions and simulator version.
- Safety state machine, fault response and command inhibit.
- Resource license/origin/control/cost approval.

Any TBD affecting kinematics, stability, contact or actuator limits blocks quantitative mobility claims.

## 8. Evidence package structure

Recommended run folder layout:

```text
evidence/
  sentinel/
    mission_warehouse_v1/
      config/
      model/
      scenarios/
      raw_logs/
      metrics/
      plots/
      failures/
      review/
      manifest.json
```

The manifest should include product and requirement IDs, branch/commit, model/config hash, simulator and dependency versions, scenario and seed, date, test operator, metric definitions, results, known limitations and evidence maturity. Do not include sensitive facility data unless authorised and necessary.

## 9. Gate decision

**Current:** Mission profile exists as a proposed calculation case. This contract adds test structure and traceability but does not freeze the ODD or robot model.

**Next required review:** confirm mission assumptions and complete site/robot inputs; then approve a Sentinel-only simulation model and deterministic safety tests.

**Not established:** physical prototype, walking performance, industrial deployment, manufacturing readiness, certification or customer validation.
