"""ALARI fail-closed assessment logic for supervised quadruped research.

This module emits recommendations only. It has no actuator or transport interface.
Thresholds are provisional software fixtures, not validated robot limits.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Tuple


class LocomotionMode(str, Enum):
    STOPPED = "STOPPED"
    SAFE_HOLD = "SAFE_HOLD"
    STABLE_GAIT_CANDIDATE = "STABLE_GAIT_CANDIDATE"
    ADAPTIVE_GAIT_CANDIDATE = "ADAPTIVE_GAIT_CANDIDATE"


class RecoveryMode(str, Enum):
    STOPPED = "STOPPED"
    SAFE_HOLD = "SAFE_HOLD"
    NOT_REQUIRED = "NOT_REQUIRED"
    OPERATOR_REQUIRED = "OPERATOR_REQUIRED"
    RECOVERY_CANDIDATE = "RECOVERY_CANDIDATE"


@dataclass(frozen=True)
class ALARIObservation:
    now_s: float
    observed_at_s: float
    imu_valid: bool
    imu_age_s: float
    foot_contacts_valid: bool
    foot_contacts: Tuple[bool, bool, bool, bool]
    body_tilt_deg: float
    angular_rate_dps: float
    terrain_confidence: float
    support_confidence: float
    terrain_variability: float
    obstacle_clear: bool
    communications_ok: bool
    safety_monitor_ok: bool
    operator_authorized: bool
    emergency_stop: bool


@dataclass(frozen=True)
class LocomotionDecision:
    mode: LocomotionMode
    reasons: Tuple[str, ...]
    permitted_next_steps: Tuple[str, ...]
    motion_authorized: bool = False


@dataclass(frozen=True)
class RecoveryDecision:
    mode: RecoveryMode
    reasons: Tuple[str, ...]
    permitted_next_steps: Tuple[str, ...]
    requires_operator_confirmation: bool
    motion_authorized: bool = False


@dataclass(frozen=True)
class ALARIThresholds:
    max_observation_age_s: float = 0.20
    max_imu_age_s: float = 0.10
    min_confidence: float = 0.80
    adaptive_terrain_variability: float = 0.60
    unsafe_tilt_deg: float = 25.0
    unsafe_angular_rate_dps: float = 90.0
    fall_tilt_deg: float = 55.0


def _finite_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _validate_thresholds(t: ALARIThresholds) -> None:
    numeric = (
        t.max_observation_age_s, t.max_imu_age_s, t.min_confidence,
        t.adaptive_terrain_variability, t.unsafe_tilt_deg,
        t.unsafe_angular_rate_dps, t.fall_tilt_deg,
    )
    if not all(_finite_number(v) for v in numeric):
        raise ValueError("thresholds must be finite numeric values")
    if t.max_observation_age_s <= 0 or t.max_imu_age_s <= 0:
        raise ValueError("age thresholds must be positive")
    if not 0.0 <= t.min_confidence <= 1.0:
        raise ValueError("min_confidence must be within [0, 1]")
    if not 0.0 <= t.adaptive_terrain_variability <= 1.0:
        raise ValueError("adaptive_terrain_variability must be within [0, 1]")
    if not 0.0 < t.unsafe_tilt_deg < t.fall_tilt_deg <= 180.0:
        raise ValueError("tilt thresholds must satisfy 0 < unsafe < fall <= 180")
    if t.unsafe_angular_rate_dps <= 0:
        raise ValueError("unsafe_angular_rate_dps must be positive")


def _common_faults(o: ALARIObservation, t: ALARIThresholds) -> Tuple[str, ...]:
    faults = []
    boolean_fields = (
        o.imu_valid, o.foot_contacts_valid, o.obstacle_clear,
        o.communications_ok, o.safety_monitor_ok,
        o.operator_authorized, o.emergency_stop,
    )
    if not all(type(v) is bool for v in boolean_fields):
        return ("malformed safety boolean",)
    if o.emergency_stop:
        return ("emergency stop is active",)
    if not o.safety_monitor_ok:
        return ("independent safety monitor is not healthy",)
    if not o.communications_ok:
        faults.append("communications unavailable")
    if not o.imu_valid:
        faults.append("IMU invalid")
    if not o.foot_contacts_valid:
        faults.append("foot-contact sensing invalid")
    if not o.obstacle_clear:
        faults.append("obstacle clearance is unknown or blocked")
    numeric = (
        o.now_s, o.observed_at_s, o.imu_age_s, o.body_tilt_deg,
        o.angular_rate_dps, o.terrain_confidence,
        o.support_confidence, o.terrain_variability,
    )
    if not all(_finite_number(v) for v in numeric):
        faults.append("non-finite or non-numeric observation")
        return tuple(faults)
    if o.now_s < o.observed_at_s:
        faults.append("observation timestamp is in the future")
    if o.now_s - o.observed_at_s > t.max_observation_age_s:
        faults.append("observation is stale")
    if o.imu_age_s < 0 or o.imu_age_s > t.max_imu_age_s:
        faults.append("IMU data is stale or has invalid age")
    if not isinstance(o.foot_contacts, tuple) or len(o.foot_contacts) != 4 or any(type(v) is not bool for v in o.foot_contacts):
        faults.append("foot-contact vector must contain exactly four booleans")
    for name, value in (
        ("terrain_confidence", o.terrain_confidence),
        ("support_confidence", o.support_confidence),
        ("terrain_variability", o.terrain_variability),
    ):
        if not 0.0 <= value <= 1.0:
            faults.append(f"{name} is outside [0, 1]")
    if o.terrain_confidence < t.min_confidence:
        faults.append("terrain confidence below threshold")
    if o.support_confidence < t.min_confidence:
        faults.append("support confidence below threshold")
    return tuple(faults)


def evaluate_locomotion(
    observation: ALARIObservation,
    thresholds: ALARIThresholds = ALARIThresholds(),
) -> LocomotionDecision:
    """Assess conditions; never issues or authorizes a locomotion command."""
    _validate_thresholds(thresholds)
    if not isinstance(observation, ALARIObservation):
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, ("malformed observation object",), ("Hold position; request operator review.",))
    if type(observation.emergency_stop) is bool and observation.emergency_stop:
        return LocomotionDecision(LocomotionMode.STOPPED, ("emergency stop is active",), ("Maintain stopped state; require authorized inspection.",))
    if type(observation.safety_monitor_ok) is bool and not observation.safety_monitor_ok:
        return LocomotionDecision(LocomotionMode.STOPPED, ("independent safety monitor is not healthy",), ("Maintain stopped state; require safety review.",))
    if not isinstance(observation, ALARIObservation):
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, ("malformed observation object",), ("Hold position; request operator review.",))
    faults = _common_faults(observation, thresholds)
    if faults:
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, faults, ("Hold position; request operator review.",))
    if not observation.operator_authorized:
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, ("operator authorization is absent",), ("Remain in safe hold; request operator authorization.",))
    if abs(observation.body_tilt_deg) > thresholds.unsafe_tilt_deg:
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, ("body tilt exceeds provisional software gate",), ("Hold position; assess support and stability.",))
    if abs(observation.angular_rate_dps) > thresholds.unsafe_angular_rate_dps:
        return LocomotionDecision(LocomotionMode.SAFE_HOLD, ("angular rate exceeds provisional software gate",), ("Hold position; assess motion state.",))
    if observation.terrain_variability >= thresholds.adaptive_terrain_variability:
        return LocomotionDecision(
            LocomotionMode.ADAPTIVE_GAIT_CANDIDATE,
            ("terrain variability suggests adaptive-policy evaluation",),
            ("Evaluate a bounded adaptive policy in simulation; do not actuate.",),
        )
    return LocomotionDecision(
        LocomotionMode.STABLE_GAIT_CANDIDATE,
        ("observation passed provisional software gates",),
        ("Continue to a separately verified planning and safety layer; do not actuate.",),
    )


def evaluate_recovery(
    observation: ALARIObservation,
    thresholds: ALARIThresholds = ALARIThresholds(),
) -> RecoveryDecision:
    """Assess a fall-like condition; recovery is recommendation-only."""
    _validate_thresholds(thresholds)
    if not isinstance(observation, ALARIObservation):
        return RecoveryDecision(RecoveryMode.SAFE_HOLD, ("malformed observation object",), ("Do not attempt recovery; request operator assessment.",), True)
    if type(observation.emergency_stop) is bool and observation.emergency_stop:
        return RecoveryDecision(RecoveryMode.STOPPED, ("emergency stop is active",), ("Maintain stopped state; require authorized inspection.",), True)
    if type(observation.safety_monitor_ok) is bool and not observation.safety_monitor_ok:
        return RecoveryDecision(RecoveryMode.STOPPED, ("independent safety monitor is not healthy",), ("Maintain stopped state; require safety review.",), True)
    if not isinstance(observation, ALARIObservation):
        return RecoveryDecision(RecoveryMode.SAFE_HOLD, ("malformed observation object",), ("Do not attempt recovery; request operator assessment.",), True)
    faults = _common_faults(observation, thresholds)
    if faults:
        return RecoveryDecision(RecoveryMode.SAFE_HOLD, faults, ("Do not attempt recovery; request operator assessment.",), True)
    fall_like = (
        abs(observation.body_tilt_deg) >= thresholds.fall_tilt_deg
        or sum(observation.foot_contacts) <= 1
    )
    if not fall_like:
        return RecoveryDecision(RecoveryMode.NOT_REQUIRED, ("no fall-like condition detected",), ("Continue supervised monitoring.",), False)
    if not observation.operator_authorized:
        return RecoveryDecision(RecoveryMode.OPERATOR_REQUIRED, ("fall-like condition detected; operator authorization absent",), ("Request operator inspection and explicit authorization.",), True)
    return RecoveryDecision(
        RecoveryMode.RECOVERY_CANDIDATE,
        ("fall-like condition detected and software gates passed", "human confirmation and separate validated controller remain mandatory"),
        ("Present a recovery proposal to the operator; do not execute movement.",),
        True,
    )
