# Sentinel — CAD Geometry Check

**Date:** 2026-12-28. **Status:** LIMITED GEOMETRY CHECK PASS / NOT FOR MANUFACTURE.

OpenSCAD CLI 2021.01 exported an STL from a local geometry-equivalent working copy of the checked-in SCAD concept. Trimesh loaded the mesh and confirmed watertightness. Measured exported geometry bounds were **820 × 480 × 590 mm**, within the midpoint reference envelope **925 × 500 × 625 mm**. One connected mesh island was detected because the illustrative leg/body envelopes overlap; this is not a physical part count.

The checked-in source was not byte-for-byte checked out in the test container because outbound network access was unavailable. Exact-commit rerun remains open.

Not verified: kinematics, joint limits, actuator torque/speed, structural loads, foot pressure, stability, step/slope capability, payload, CoG, runtime, sensor performance, thermal, ingress, recovery, manufacturing tolerances or safety. The model is a static envelope/kinematic sketch only.

Disposition: concept only; no prototype, all-terrain capability, manufacturing release or supplier selection.