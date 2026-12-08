# Wave 37 — Sentinel first-party capture shot list (P05/P06)

**Planned only; no robot prototype or field test is claimed.**

## P05 terrain perception
- If the actual platform and sensors are available, capture forward and side views across safe, representative surfaces: firm ground, grass, gravel, uneven but stable ground, and gentle slopes.
- Synchronize camera, depth/LiDAR, IMU, joint/proprioception and odometry where available. Record sensor topic names, clock source and offsets.
- Label terrain, obstacle, traversability, foot contact and slip. Separate human judgement from measured sensor values.

## P06 interaction/recovery
- Record only controlled, safe, low-energy sequences approved for the actual robot. Capture joint state, torque/current, IMU, contact, odometry and operator stop state.
- Do not induce falls, overloads or hazardous recovery attempts merely to create data.
- Group by robot/mission/site/sequence. A dataset from another quadruped is transfer data, not PUI89 validation.
