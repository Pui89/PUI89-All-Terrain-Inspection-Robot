# Sentinel — Simulation Tool and Quadruped Reference Asset Screening v1.0

**Review date:** 2026-12-03  
**Status:** Desk research only; no resource approved, installed, downloaded or integrated  
**Decision boundary:** PUI89 commercial-use-only, zero China-origin/China-controlled, no paid service, no cloud GPU, no unapproved download.

## 1. Executive recommendation

Use a **MuJoCo-first evaluation path** for a future Sentinel-specific contact-dynamics prototype, subject to a separate origin/control and dependency review. Keep Gazebo as a later integration candidate if the approved architecture requires ROS 2, sensor plugins and a full robotics middleware environment. Do not install both simulators at the start.

This is a shortlist, not an approval to install. The robot's geometry, mass properties and mission envelope must be defined first. A simulator cannot compensate for invented robot dimensions or unverified contact parameters.

## 2. Tool screening

| Candidate | Verified public facts | Advantages for Sentinel | Constraints / unresolved checks | Current decision |
|---|---|---|---|---|
| MuJoCo | Official repository describes articulated rigid-body/contact simulation, Python bindings and Apache-2.0 source license. Maintained by Google DeepMind. | Focused physics engine for four-legged articulated bodies, joint/contact dynamics and reproducible CPU experiments; Python interface supports a small test harness. | Verify legal entity jurisdiction/control, exact pinned version, transitive dependency licenses, supported host OS, CPU performance and any visualisation/runtime dependencies. | **Preferred candidate for evaluation; NOT APPROVED yet** |
| Gazebo Harmonic | Official Gazebo docs describe 3D robotics simulation; official `gz-sim` source is Apache-2.0. Official docs identify ROS 2 Jazzy + Gazebo Harmonic as a supported pairing. | Stronger later-stage option for ROS 2 integration, sensor simulation, plugins and robotics system integration. | Larger stack and dependency surface; repository's current SDF is not a Sentinel robot; verify each plugin/package license, provenance, origin/control and CPU feasibility. | **Secondary candidate; NOT APPROVED yet** |
| Webots | Official source code is Apache-2.0 and the project supports robot/mechanical-system simulation. Its own license guidance says sample assets can have separate terms, including a separate Webots Assets license or contributor licenses. | Accessible GUI and broad robot modelling; possible alternative if local usability is better. | Asset-by-asset licensing; verify legal entity/control and every required dependency; do not assume all sample robot assets inherit the source-code license. | **Reserve candidate; NOT APPROVED yet** |

Official references:
- MuJoCo source and license: https://github.com/google-deepmind/mujoco and https://github.com/google-deepmind/mujoco/blob/main/LICENSE
- MuJoCo overview: https://mujoco.readthedocs.io/en/stable/
- Gazebo Harmonic documentation: https://gazebosim.org/docs/harmonic/
- Gazebo `gz-sim` source and license: https://github.com/gazebosim/gz-sim and https://github.com/gazebosim/gz-sim/blob/main/LICENSE
- Gazebo ROS integration: https://gazebosim.org/docs/harmonic/ros2_overview/
- Webots source and license guidance: https://github.com/cyberbotics/webots and https://github.com/cyberbotics/webots/blob/master/docs/guide/webots-license-agreement.md

## 3. Quadruped reference model screening

The Google DeepMind MuJoCo Menagerie lists Google Barkour v0 as a 12-DoF quadruped model with an Apache-2.0 model license. Its model-specific README describes it as a simplified quadruped MJCF and notes that the MJX variant changes contact/friction and collision settings.

Reference:
- Menagerie model catalogue: https://github.com/google-deepmind/mujoco_menagerie
- Barkour v0 model README: https://github.com/google-deepmind/mujoco_menagerie/blob/main/google_barkour_v0/README.md

**Permitted potential use after approval:** software-interface smoke testing, learning MJCF structure, and comparing generic solver/contact behaviour in a clearly labelled reference-only experiment.

**Not permitted as evidence:** treating Barkour dimensions, mass, actuators, gait or performance as Sentinel specifications; claiming Sentinel can perform Barkour tasks; copying third-party model assets into Sentinel without exact provenance and licence review.

**PUI89-specific preference:** build a Sentinel model from Sentinel's own reviewed geometry and mass-property register. A third-party quadruped is not a substitute for missing Sentinel engineering inputs.

## 4. Resource gate checklist

A candidate remains NOT APPROVED until all boxes are evidenced:
- [ ] Official source repository and exact immutable version/commit recorded.
- [ ] Full license text and commercial-use permission verified for source, binaries, plugins, examples and model assets.
- [ ] Licensor, maintainer, legal entity, country/jurisdiction and ownership/control reviewed against the no-China-origin/control rule.
- [ ] Dependency tree and transitive licenses captured; no unknown or disallowed dependency.
- [ ] Offline/local operation demonstrated; no required telemetry, cloud account, paid API, subscription or cloud GPU.
- [ ] CPU-only minimum workflow documented and measured on available hardware.
- [ ] Installation footprint, storage, RAM, runtime and maintenance burden assessed.
- [ ] Security/update process and version pinning defined.
- [ ] Model/dataset assets separately reviewed; no license inheritance assumptions.
- [ ] User approval recorded before installation or download.

Unknown = NOT APPROVED. Apache-2.0 or MIT licensing alone does not prove acceptable origin, ownership/control, dependency provenance or model-asset rights.

## 5. Minimal evaluation sequence after approval

1. Create a clean local environment and record OS, CPU, RAM and package versions.
2. Load one minimal articulated-body example; record build/import success and resource use.
3. Create a synthetic contact test (single body/foot against a plane) and verify units, gravity, contact normal and friction response.
4. Create a four-leg kinematic skeleton using only reviewed Sentinel parameter values; do not invent missing dimensions.
5. Add reviewed mass/inertia and collision geometry only when available.
6. Validate static stance, contact distribution and solver sensitivity before any gait controller.
7. Export deterministic run configuration, seeds, logs and a reproducibility manifest.
8. Keep all outputs labelled SIMULATION; no physical validation claim.

No reinforcement-learning training, large model download, cloud compute or GPU requirement is justified for this first gate.

## 6. Status

- MuJoCo: **CANDIDATE — provenance and host-resource checks pending**.
- Gazebo Harmonic: **CANDIDATE — provenance, dependency and host-resource checks pending**.
- Webots: **CANDIDATE — sample asset terms and provenance checks pending**.
- Google Barkour v0: **REFERENCE MODEL CANDIDATE — model-specific Apache-2.0 identified; origin/control review and use approval pending**.
- Sentinel simulator/model: **NOT IMPLEMENTED**.
- Any installation/download: **NOT PERFORMED**.
