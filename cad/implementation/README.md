# Sentinel All-Terrain Inspection Robot Dog — CAD Implementation Track

**Status:** ARCHITECTURE BASELINE DOCUMENTED; component geometry and manufacturing release NOT YET VERIFIED.

## CAD toolchain
- FreeCAD: master parametric mechanical assembly and drawings.
- KiCad: electrical/PCB design when circuits are defined.
- CadQuery: scripted geometry checks and STEP exchange validation.
- ROS 2 + URDF/Xacro + Gazebo: kinematics and simulation after joint, mass and inertia data are approved.
- Blender: visualization only; never the dimensional authority.

## Product-specific CAD breakdown
Model as independently revisioned subassemblies, only after requirements and source dimensions are approved:
1. Central chassis, sealed electronics bay and structural interfaces.
2. Leg modules: links, joints, bearings, actuators and mechanical stops.
3. Foot/contact modules and terrain interface.
4. Actuator transmission, thermal paths and service access.
5. Battery enclosure, BMS, power distribution and protection.
6. Compute, communications and sensor mounting architecture.
7. Harnesses, connectors, strain relief and ingress protection.
8. Guards, bump/contact protection, emergency stop and maintenance fixtures.

## Mandatory CAD/BOM linkage
Every physical instance must map to one unique Part ID, one BOM line and one assembly-register row. Record material/grade, process, tolerances, finish, mass source, exact manufacturer/MPN for bought-out parts, origin, manufacturing site, and evidence. Repeated instances must be counted separately from unique part definitions.

## Release gates
- No invented dimensions, degrees of freedom, actuator torque/speed, payload, terrain capability, IP rating or runtime.
- Unknown component, quantity, material, tolerance, origin or supplier = HOLD.
- China-origin hardware, sensors, compute, components and manufacturing inputs are prohibited under PUI89 policy; unknown origin = HOLD.
- Exclude legacy narcotics/X-ray functions. Keep the product framed as an all-terrain inspection robot.
- Require joint-limit, collision, stability, thermal, ingress, pinch/crush, emergency-stop and fault-response reviews before prototype release.
- ROS models must not be called validated until mass, inertia, joint limits and contact parameters are measured or sourced.
- Export native FreeCAD, STEP AP242 where supported, 2D PDF/DXF, URDF/Xacro, BOM, assembly register and SHA-256 manifest from one controlled revision.

## Current implementation boundary
This track establishes the product-specific model breakdown and acceptance gates. It does not claim complete leg geometry, selected actuators, validated gait, verified mass, physical prototype or manufacturing-ready drawings. Geometry starts only from approved dimensions and evidence.
