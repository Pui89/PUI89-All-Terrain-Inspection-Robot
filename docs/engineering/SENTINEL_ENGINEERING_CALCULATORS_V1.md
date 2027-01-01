# Sentinel — Engineering calculator module v1.1

## Included screening calculations

- Signed slope and rolling-resistance traction force
- Equal-share output torque per drive unit
- Nominal equal-share ground pressure across the stated supporting legs
- Rigid-body static lateral tip factor

## Input validation

Numeric inputs reject booleans, strings, NaN and infinities. Slope is signed and must lie strictly between -90° and +90°. Drive-unit count and supporting-leg count must be positive integers. Efficiency is bounded to (0, 1].

## Required measured inputs

Replace nominal values with traceable measured robot mass, sprocket radius, drive-unit count, slope envelope, rolling resistance for each terrain, gearbox efficiency, foot contact patch, actual gait support phase, centre-of-gravity location and lateral acceleration. Every result must record units, assumptions, source evidence and safety factor.

## Limitations

Ground pressure assumes equal load sharing across supporting legs. A quadruped's load distribution changes throughout gait and with terrain, acceleration, payload and foot placement. Static tip factor is a rigid-body screening ratio and is not a dynamic stability or fall-risk certification. Output torque omits motor/gearbox maps, acceleration, impact loads, losses, thermal derating and traction limits.

No gait, obstacle traversal, slope limit, ingress protection, hazardous-atmosphere suitability, field reliability or autonomous-operation safety is validated. Do not use calculations alone to authorize deployment.
