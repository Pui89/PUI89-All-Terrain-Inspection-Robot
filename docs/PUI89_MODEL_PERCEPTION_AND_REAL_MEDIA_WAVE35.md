# Sentinel — Multi-Model Perception & Real-Media Integration (Wave 35)

## P05 — Open-set terrain and obstacle perception
Candidate stack: DINOv2 / DINOv3 (custom licence HOLD) representation; Grounding DINO / RT-DETR / D-FINE detection; SAM 2.1 / SegFormer terrain masks; FoundationStereo / Open3D / MMDetection3D geometry; Anomalib for unusual terrain/visual anomalies; uncertainty and OOD rejection.

## P06 — Adaptive terrain interaction and recovery-state perception
Candidate stack: RAFT / MMFlow optical flow; CoTracker / TAPIR point tracking; MMAction2 event recognition; TCN / GRU / XGBoost for synchronized visual + IMU/odometry/contact telemetry; deep ensembles and conformal risk gates.

## Real media required
Capture real RGB/stereo/depth/LiDAR video where available, with synchronized IMU, odometry, joint/contact/torque state, route/terrain labels and supervised slip/recovery events. Cover mud, grass, gravel, slopes, debris, wet ground, night and sensor dropout. Split by route/terrain/trial.

## Use boundary
Quadruped all-terrain inspection robot. No unsupervised physical trials. OOD or low confidence must not be interpreted as safe traversability. All model candidates remain HOLD/DISCOVERY_ONLY; no robot tests or model runs performed.