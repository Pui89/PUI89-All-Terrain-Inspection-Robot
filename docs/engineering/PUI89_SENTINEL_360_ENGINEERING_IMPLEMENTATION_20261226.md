# PUI89 Sentinel — 360° Engineering Implementation

**Date:** 26 December 2026 | **Status:** DOCUMENTED; physical implementation NOT YET VERIFIED  
**Architecture:** supervised four-legged all-terrain inspection robot. Preserve quadruped form. Exclude legacy narcotics/X-ray concepts.  
**Research lock:** S01 robot-conditioned terrain traversability with uncertainty; S02 physics-guided separation of terrain-induced vibration and robot anomalies.

## Sensor baseline (candidates)
RGB camera; stereo/depth camera; 3D LiDAR; mmWave radar as complementary range/motion cue (not replacement for geometric mapping); thermal camera; IMU; joint encoders; foot force/contact sensors; motor current/temperature; GNSS where sky view permits; optional near-field ToF/ultrasonic; hardware E-stop and independent actuator power-disable.

## Seven mandatory gates
1. **Component/datasheet:** exact part numbers and official datasheets for cameras/lenses, depth, LiDAR, radar, thermal imager, IMU, encoders, foot force, motors/drivers, GNSS, compute, battery/BMS, connectors and E-stop. Verify FOV/range/point rate/frame rate, thermal accuracy/emissivity assumptions, IMU noise/bias, encoder resolution, force range, torque/speed/thermal limits, ingress, shock/vibration, temperature, power and interface/time-sync.
2. **Origin/rights:** non-China sourcing applies to robotics, sensors, LiDAR/radar/cameras, compute, batteries/electronics, components, models/weights, cloud, dependencies and platforms. Verify factory/country and supplier evidence; unknown = HOLD. Verify licences for ROS 2 packages, drivers, firmware, CAD, maps, data and models. Per-file lawful-use/commercial/AI-training/privacy/provenance review for real data from any country. SHA-256 manifest.
3. **Circuit/PCB:** separate compute/sensor rails from motor power; calculate actuator peak current, BMS/fusing, transient suppression, brownout, thermal, grounding/shielding, bus loading, time sync, connectors, service disconnect and independent E-stop/motor-disable. Produce schematic, PCB, BOM, ERC/DRC and power budget.
4. **CAD:** check sensor FOV/occlusion through body pitch/roll and leg motion; LiDAR/camera/radar interference; protective windows; thermal view; cable flex at joints; sealing, cleaning/service access, centre of gravity, foot clearance, structural impact, vibration, gait and pinch points. Mass/payload remain TBD pending component weights and stability calculations.
5. **Firmware:** sensor drivers, ROS 2 interfaces if justified, timestamp sync, calibration, joint/foot state, actuator limits, thermal/current protection, watchdog, stale-data rejection, comms timeout, logs and fault-state transitions. AI does not own operator authority; critical fault or safety-interlock loss triggers defined safe stop/disable. Recovery remains operator-supervised.
6. **Simulation/testing:** physics-based robot/terrain simulation with declared mass, geometry, gait, contact and friction. S01 labels are conditional on robot configuration, not universal safe/unsafe. S02 uses simulator dynamics, contact forces and injected fault truth. Test slopes, steps, loose/wet terrain, dropout, timestamp skew, IMU bias, encoder/foot faults, overheating and comms loss. SIL/HIL only when interfaces/hardware exist.
7. **Physical validation:** sensor calibration and controlled terrain geometry first; tethered/guarded low-speed gait, stability and bounded obstacle tests after hazard review. Measure slip, attitude, foot contact, joint load/temp, power, stop/fall response and repeatability. Validate sensor performance only in declared weather/visibility envelope. No hazardous-site deployment without independent safety review.

## Acceptance evidence
Terrain geometry/uncertainty; synchronized IMU/encoder/contact state; fault-injection results; controlled mobility/stability/stop tests; operator-reviewed inspection evidence; E-stop/watchdog/comms-loss results.

## Initial status
G1–G7: **NOT YET VERIFIED**. No selected hardware, ROS integration, executed simulation, physical mobility or inspection performance is claimed. Simulator terrain mesh, contact state and injected faults may provide automatic GT; simulation is not physical validation.
