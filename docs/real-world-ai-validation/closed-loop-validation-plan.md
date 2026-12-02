# Sentinel — All-Terrain Inspection Robot

# Real-World AI: Closed-Loop Measurement & Validation

Status: **Plan / acceptance contract**. This document is not evidence that a model, dataset, physical prototype, or validation test has passed.

## System chain

Real image/video + sensor metadata → rights/provenance gate → annotation and ground truth → perception → product task → bounded decision/action proposal → verification / safe hold → logs → metrics → validation report.

Every record should carry: product, dataset/version, source and licence evidence, capture/session ID, scene ID, timestamp, sensor/calibration version, environment labels, annotation version, model/config/version, inference output, uncertainty, task result, action proposal/result (if physically available), failure code, and metric report.

## Data coverage matrix (every applicable perception task)

Build a stratified real-world dataset across:
- 360° azimuth / front, rear, left, right, diagonal and top/low viewpoints as relevant; record actual sensor FOV, overlap, blind zones and occlusions.
- Near / medium / far operating ranges; define product-specific bins from intended operating distance.
- Day/night or low-light, backlight, shadows, glare, weather and seasonal changes where applicable.
- Static and moving scenes; camera/platform motion; approach, pass-by and retreat.
- Clean, cluttered, partially occluded, rare and difficult cases.
- Different sites, objects, surfaces, backgrounds, operators and sensor units.
- Real videos with temporal labels: object tracks, event start/end, state changes, and frame timestamps. Do not split adjacent frames from the same recording across train and test.

For each task, maintain an **evidence card**: real image/video examples, ground-truth method, rights status, coverage gaps, model output, metric, failure examples and validation status.

## Common metrics

- Detection / classification: precision, recall, F1, AP/mAP; false positives and false negatives by class, range and condition.
- Segmentation: mIoU / class IoU and boundary errors where relevant.
- Depth / geometry: MAE, RMSE, bias and valid-pixel/valid-range rate against calibrated ground truth.
- Video tracking: IDF1 / HOTA or task-appropriate tracking score, identity switches, track fragmentation.
- Temporal prediction: error by prediction horizon; event lead time and missed/false alerts.
- Uncertainty: calibration (e.g. ECE), risk-coverage, abstention quality; report when the system says “uncertain”.
- System: end-to-end p50/p95 latency, throughput/FPS, memory, CPU/GPU/NPU utilization and power when measurable.
- Product task: completion/success rate, time, recovery rate, false-warning rate, unsafe/missed-event rate and safe-stop/abstention rate.

## Validation gates

G0 Rights: every asset has source, exact licence/version, commercial-use permission, attribution obligations, provenance and privacy review. Unclear or incompatible assets are excluded.

G1 Data: expert/qualified annotation protocol, agreement/quality checks, leakage-resistant split by scene/site/session; frozen test set.

G2 Offline: reproducible baseline and candidate benchmark on the same frozen test set; report per-class and per-condition results, not only a single average.

G3 Video/replay: temporal consistency, event-level performance, latency and failure analysis on complete sequences.

G4 Integration: connected perception → task → decision → verification/logging; deterministic interface tests and safe fallback. Simulation/replay are supplements, not real-world proof.

G5 Physical validation: only when hardware exists and is approved; staged controlled trials, safety observer, stop criteria, repeated runs, calibration and environmental logs.

G6 Release evidence: measured acceptance criteria, test protocol, results, known limitations, failures, model/data/software hashes and reproducible report. Thresholds must be set after a pilot baseline and risk review; do not invent pass marks.

## Rules

- Do not label a capability implemented, tested or validated without linked evidence.
- No autonomous hazardous actuation. Keep advisory or safe-hold behavior until product-specific safety validation and approval.
- No paid services, downloads, installs, hardware purchases or Actions runs without approval.
- Keep main untouched; work only on the named branch and Draft PR.


## Product task and perception matrix

| Perception / task | Real image/video evidence | Primary measurements |
|---|---|---|
| 360° surrounding obstacle detection and tracking | Real robot-dog video / multi-camera sequences; all azimuths, near-field and occlusion | AP/recall by angle and range, HOTA/IDF1, blind-zone map |
| Terrain / traversability | Real grass, gravel, soil, rocks, slopes, steps and uneven ground; paired with terrain labels | Terrain F1, traversability precision/recall, false-safe rate |
| Spatial geometry and localization | Calibrated RGB-D/LiDAR/IMU sequences and ground-truth pose where available | Depth RMSE, ATE/RPE, drift, localization loss/recovery |
| Inspection anomaly detection | Real inspection video and expert-labelled defects/anomalies | Per-class recall, false alarms per inspection distance/time |
| Task and route execution | Recorded mission/task outcomes; physical trials only after robot exists | Mission success, route completion, collision/near-miss, recovery, safe-hold rate |

A 360° claim requires measured sensor coverage, calibration, overlap and blind-zone reporting. No physical locomotion or autonomous inspection claim until hardware tests are completed.

## Product acceptance status

Current state: **not yet validated by this plan**. Fill in dataset counts, rights-verified asset counts, labelled image/video counts, baseline and candidate metrics, hardware/software versions, trial counts, failure analysis and signed acceptance evidence before changing status.
