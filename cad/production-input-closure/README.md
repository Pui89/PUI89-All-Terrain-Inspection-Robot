# Sentinel All-Terrain Inspection Robot Dog — CAD input closure v0.1

**Architecture:** Human-supervised quadruped inspection platform; legacy narcotics/X-ray functions excluded.

## Controlled subsystem breakdown
- SENT-100 Body/frame and central payload bay
- SENT-200 Four leg modules and hip interfaces
- SENT-300 Actuators, transmissions and joint sensing
- SENT-400 Feet/contact surfaces and terrain interface
- SENT-500 Battery, BMS and power distribution
- SENT-600 Compute, thermal and sensor mast
- SENT-700 Harness, guards, emergency stop and recovery

## Input closure
See `CAD_INPUT_CLOSURE_REGISTER.csv`. Each row remains HOLD until approved requirements, source datasheets, controlled drawings, calculations or test evidence are attached and reviewed. Run `python validate_cad_inputs.py` to audit closure status.

## Mandatory CAD authority and release controls
- Native FreeCAD `.FCStd` master; STEP AP242 is a derivative from the same approved revision.
- CadQuery may support repeatable parametric parts and geometry checks; KiCad owns PCB/schematic outputs where relevant; ROS 2/URDF/Gazebo only where supported by evidenced mass, inertia, joints and limits. Blender is visualization only.
- Every unique part definition has a stable Part ID; every installed occurrence has a unique instance ID. Reconcile CAD, BOM, assembly register, drawings, wiring and work instructions.
- Record exact manufacturer/MPN, material grade, process, tolerance, finish, mass source, country of origin, manufacturing site, ownership/control screen and evidence for every purchased/manufactured item.
- Exclude China-origin hardware, sensors, compute, components, equipment and manufacturing inputs under PUI89 policy. Unknown origin or ownership = HOLD.
- No dimensions, loads, part quantities, ratings, supplier origins or compliance claims may be invented. Missing values stay TBD/HOLD.
- Gate sequence: requirements/ODD → interfaces/datums → part geometry → assembly/BOM → materials/origin → analysis/safety → drawings/work instructions → prototype → verification/validation → production release.

## Product-specific guardrail
Do not invent leg lengths, joint geometry, torque, gait limits or payload. No narcotics/X-ray scope.

## Status
This increment adds a structured input-closure register and a deterministic gate script only. It does not create or validate product geometry, component selection, a complete BOM, manufacturing drawings, physical prototype or production readiness. Current release decision: **STOP / HOLD**.
