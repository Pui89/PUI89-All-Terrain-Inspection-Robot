# Sentinel image AI

**One local command:** `python sentinel_perception/pipeline.py run --images data/inbox`

1. Inventories real images and hashes them.
2. Stops until commercial rights, attribution, privacy review and human labels are approved in `sentinel-perception/manifest.csv`.
3. Creates source-group-separated train/validation/test sets.
4. Trains a small local CNN and evaluates the held-out test set.

Requires already-installed Python, PyTorch, Pillow and NumPy. No downloads, installs, paid services or GitHub Actions. Results are saved under `runs/sentinel-perception/`; keep images, manifests, checkpoints and metrics local.

**Scope:** surface appearance classification only—not traction, traversability, safe footholds or robot mobility validation. No dataset has yet been downloaded and no training/test result exists.
