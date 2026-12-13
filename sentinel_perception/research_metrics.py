"""Research utilities for calibrated uncertainty and cross-environment evaluation.

Pure Python reference implementation. No model training, downloads, or hardware control.
Calibration must use a dedicated validation/calibration split, never the held-out test set.
"""
from __future__ import annotations

import math
from collections import defaultdict
from typing import Iterable, Mapping, Sequence


def _validate_logits_labels(logits: Sequence[Sequence[float]], labels: Sequence[int]) -> int:
    if not logits or len(logits) != len(labels):
        raise ValueError("logits and labels must be non-empty and have equal length")
    n_classes = len(logits[0])
    if n_classes < 2:
        raise ValueError("at least two classes are required")
    for row, label in zip(logits, labels):
        if len(row) != n_classes or not all(math.isfinite(float(x)) for x in row):
            raise ValueError("logits must be finite rectangular rows")
        if not isinstance(label, int) or not 0 <= label < n_classes:
            raise ValueError("labels must be valid zero-based class indices")
    return n_classes


def softmax(logits: Sequence[float], temperature: float = 1.0) -> list[float]:
    """Convert one logit vector to probabilities with positive temperature."""
    if not math.isfinite(temperature) or temperature <= 0:
        raise ValueError("temperature must be finite and > 0")
    if len(logits) < 2 or not all(math.isfinite(float(x)) for x in logits):
        raise ValueError("logits must contain at least two finite values")
    scaled = [float(x) / temperature for x in logits]
    peak = max(scaled)
    exps = [math.exp(x - peak) for x in scaled]
    total = sum(exps)
    return [x / total for x in exps]


def fit_temperature(
    logits: Sequence[Sequence[float]],
    labels: Sequence[int],
    *,
    min_temperature: float = 0.05,
    max_temperature: float = 10.0,
    steps: int = 80,
) -> float:
    """Fit one scalar temperature by minimizing validation negative log-likelihood.

    Uses deterministic golden-section search in log-temperature space.
    The caller is responsible for supplying calibration/validation data only.
    """
    _validate_logits_labels(logits, labels)
    if not (0 < min_temperature < max_temperature) or steps < 1:
        raise ValueError("invalid temperature search bounds or steps")

    def nll(log_t: float) -> float:
        t = math.exp(log_t)
        total = 0.0
        for row, label in zip(logits, labels):
            p = softmax(row, t)[label]
            total -= math.log(max(p, 1e-15))
        return total / len(labels)

    lo, hi = math.log(min_temperature), math.log(max_temperature)
    ratio = (math.sqrt(5.0) - 1.0) / 2.0
    x1, x2 = hi - ratio * (hi - lo), lo + ratio * (hi - lo)
    f1, f2 = nll(x1), nll(x2)
    for _ in range(steps):
        if f1 <= f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - ratio * (hi - lo)
            f1 = nll(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + ratio * (hi - lo)
            f2 = nll(x2)
    return math.exp((lo + hi) / 2.0)


def expected_calibration_error(
    probabilities: Sequence[Sequence[float]],
    labels: Sequence[int],
    *,
    n_bins: int = 15,
) -> float:
    """Top-label ECE with equal-width confidence bins; empty bins are ignored."""
    _validate_probabilities_labels(probabilities, labels)
    if n_bins < 1:
        raise ValueError("n_bins must be >= 1")
    bins: list[list[tuple[float, float]]] = [[] for _ in range(n_bins)]
    for probs, label in zip(probabilities, labels):
        pred = max(range(len(probs)), key=probs.__getitem__)
        confidence = probs[pred]
        correct = 1.0 if pred == label else 0.0
        index = min(int(confidence * n_bins), n_bins - 1)
        bins[index].append((confidence, correct))
    total = len(labels)
    return sum(
        len(bucket) / total
        * abs(sum(x for x, _ in bucket) / len(bucket)
              - sum(y for _, y in bucket) / len(bucket))
        for bucket in bins if bucket
    )


def _validate_probabilities_labels(
    probabilities: Sequence[Sequence[float]], labels: Sequence[int]
) -> int:
    if not probabilities or len(probabilities) != len(labels):
        raise ValueError("probabilities and labels must be non-empty and equal length")
    n_classes = len(probabilities[0])
    if n_classes < 2:
        raise ValueError("at least two classes are required")
    for row, label in zip(probabilities, labels):
        if len(row) != n_classes or any(
            not math.isfinite(float(p)) or p < 0 for p in row
        ):
            raise ValueError("probabilities must be finite, non-negative rectangular rows")
        if not math.isclose(sum(row), 1.0, rel_tol=1e-5, abs_tol=1e-5):
            raise ValueError("each probability row must sum to 1")
        if not isinstance(label, int) or not 0 <= label < n_classes:
            raise ValueError("labels must be valid zero-based class indices")
    return n_classes


def multiclass_brier_score(
    probabilities: Sequence[Sequence[float]], labels: Sequence[int]
) -> float:
    """Mean multiclass Brier score (sum of squared class-probability errors)."""
    n_classes = _validate_probabilities_labels(probabilities, labels)
    return sum(
        sum((p - (1.0 if j == label else 0.0)) ** 2
            for j, p in enumerate(row))
        for row, label in zip(probabilities, labels)
    ) / len(labels)


def risk_coverage_curve(
    probabilities: Sequence[Sequence[float]],
    labels: Sequence[int],
) -> list[dict[str, float]]:
    """Return cumulative selective risk after accepting highest-confidence cases first."""
    _validate_probabilities_labels(probabilities, labels)
    ranked = sorted(
        ((max(row), int(max(range(len(row)), key=row.__getitem__) != label))
         for row, label in zip(probabilities, labels)),
        key=lambda item: item[0], reverse=True,
    )
    errors = 0
    curve = []
    for i, (confidence, error) in enumerate(ranked, start=1):
        errors += error
        curve.append({
            "coverage": i / len(ranked),
            "risk": errors / i,
            "minimum_accepted_confidence": confidence,
        })
    return curve


def leave_one_environment_out(
    records: Sequence[Mapping[str, str]],
    *,
    environment_key: str = "environment_id",
    group_key: str = "source_group_id",
) -> list[dict[str, object]]:
    """Create leakage-checked leave-one-environment-out folds.

    Each record is a metadata row. All records from one environment are held out
    together; a source group may not appear in more than one environment.
    """
    if not records:
        raise ValueError("records must not be empty")
    env_groups: dict[str, set[str]] = defaultdict(set)
    environments = set()
    for index, row in enumerate(records):
        env = str(row.get(environment_key, "")).strip()
        group = str(row.get(group_key, "")).strip()
        if not env or not group:
            raise ValueError(f"record {index} missing {environment_key} or {group_key}")
        environments.add(env)
        env_groups[group].add(env)
    leaked = sorted(group for group, envs in env_groups.items() if len(envs) > 1)
    if leaked:
        raise ValueError("source groups span multiple environments: " + ", ".join(leaked))
    if len(environments) < 2:
        raise ValueError("at least two distinct environments are required")

    folds = []
    for held_out in sorted(environments):
        test_indices = [i for i, row in enumerate(records)
                        if str(row[environment_key]).strip() == held_out]
        train_indices = [i for i, row in enumerate(records)
                         if str(row[environment_key]).strip() != held_out]
        if not train_indices or not test_indices:
            raise ValueError("each fold must have non-empty train and test partitions")
        folds.append({
            "held_out_environment": held_out,
            "train_indices": train_indices,
            "test_indices": test_indices,
        })
    return folds
