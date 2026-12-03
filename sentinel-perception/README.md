# Sentinel perception: real-image → train → test

A small, local-first workflow for **terrain appearance classification**. This is the first perception slice, not a complete robot autonomy stack.

## Data source candidate

- [Image dataset of various soil types in an urban city](https://doi.org/10.5683/SP3/R8FDJB), version 1.1: 493 real photographs, eight surface classes, CC BY 4.0 according to its repository record. Classes: asphalt, concrete, epoxy-coated interior, grass, gravel, scattered snow, snow, wood.
- Decision: **candidate for controlled intake**, not yet downloaded or accepted by PUI89. Review exact file-level terms, attribution, source metadata and third-party rights before setting `license_status=approved`.
- Limitation: general surface photographs are not quadruped-mounted camera footage and do not prove traversability, friction, foothold safety or Sentinel capability.

## Local workflow

1. Place only rights-reviewed candidate images under `data/inbox/` (kept out of Git).
2. Create intake rows: `python sentinel_perception/pipeline.py intake --images data/inbox --manifest sentinel-perception/manifest.csv`
3. Human-review each row: exact source, file-level licence, attribution, privacy/third-party rights, label and source-group ID. The intake tool never approves rights or labels.
4. Audit: `python sentinel_perception/pipeline.py audit --manifest sentinel-perception/manifest.csv`
5. Assign leakage-aware splits by source group: `python sentinel_perception/pipeline.py split --manifest sentinel-perception/manifest.csv`
6. Train and evaluate a small CNN from random initialization using local PyTorch + Pillow only: `python sentinel_perception/pipeline.py train-eval --manifest sentinel-perception/manifest_split.csv --epochs 20`

No pretrained weights, external model downloads, hosted APIs, paid services or package installation are performed. If PyTorch/Pillow are not already installed, the training command stops and reports the missing local dependency.

## Evidence rules

- Only CC0, CC BY 4.0 or explicitly proven public-domain assets pass the conservative allowlist.
- All image rights and labels require human review; a public dataset page alone does not clear every asset.
- Split by capture sequence/source group, never by adjacent frames or near-duplicate views.
- The held-out test set is not used for training or model selection.
- Model output is a **surface-appearance baseline only**. It must not be called a traversability, traction, terrain-safety or mobility model.
- Keep raw images, split manifests, checkpoints and run outputs local; do not commit datasets or model weights.

## Current status

No dataset has been acquired or accepted by this change. No training or evaluation has been run. This PR adds the operational intake/training code only.
