"""ALARI fail-closed decision-layer tests; no hardware or simulation involved."""
import math
import unittest

from pui89_e2e.alari import (
    ALARIObservation,
    ALARIThresholds,
    LocomotionMode,
    RecoveryMode,
    evaluate_locomotion,
    evaluate_recovery,
)


def observation(**overrides):
    values = dict(
        now_s=10.0,
        observed_at_s=9.95,
        imu_valid=True,
        imu_age_s=0.02,
        foot_contacts_valid=True,
        foot_contacts=(True, True, True, True),
        body_tilt_deg=5.0,
        angular_rate_dps=2.0,
        terrain_confidence=0.95,
        support_confidence=0.95,
        terrain_variability=0.2,
        obstacle_clear=True,
        communications_ok=True,
        safety_monitor_ok=True,
        operator_authorized=True,
        emergency_stop=False,
    )
    values.update(overrides)
    return ALARIObservation(**values)


class ALARITests(unittest.TestCase):
    def test_healthy_state_is_candidate_not_actuation(self):
        result = evaluate_locomotion(observation())
        self.assertEqual(result.mode, LocomotionMode.STABLE_GAIT_CANDIDATE)
        self.assertFalse(result.motion_authorized)

    def test_variable_terrain_only_suggests_adaptive_candidate(self):
        result = evaluate_locomotion(observation(terrain_variability=0.8))
        self.assertEqual(result.mode, LocomotionMode.ADAPTIVE_GAIT_CANDIDATE)
        self.assertFalse(result.motion_authorized)

    def test_emergency_stop_has_priority(self):
        result = evaluate_locomotion(observation(emergency_stop=True, communications_ok=False))
        self.assertEqual(result.mode, LocomotionMode.STOPPED)

    def test_failed_safety_monitor_stops(self):
        result = evaluate_recovery(observation(safety_monitor_ok=False))
        self.assertEqual(result.mode, RecoveryMode.STOPPED)

    def test_stale_observation_fails_safe(self):
        result = evaluate_locomotion(observation(observed_at_s=9.0))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_invalid_foot_contacts_fail_safe(self):
        result = evaluate_locomotion(observation(foot_contacts=(True, True, True)))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_low_support_confidence_fails_safe(self):
        result = evaluate_recovery(observation(support_confidence=0.2, body_tilt_deg=70.0))
        self.assertEqual(result.mode, RecoveryMode.SAFE_HOLD)

    def test_unknown_obstacle_clearance_fails_safe(self):
        result = evaluate_locomotion(observation(obstacle_clear=False))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_fall_without_operator_authorization_requires_operator(self):
        result = evaluate_recovery(observation(body_tilt_deg=70.0, operator_authorized=False))
        self.assertEqual(result.mode, RecoveryMode.OPERATOR_REQUIRED)
        self.assertTrue(result.requires_operator_confirmation)
        self.assertFalse(result.motion_authorized)

    def test_fall_with_authorization_is_only_a_candidate(self):
        result = evaluate_recovery(observation(body_tilt_deg=70.0))
        self.assertEqual(result.mode, RecoveryMode.RECOVERY_CANDIDATE)
        self.assertTrue(result.requires_operator_confirmation)
        self.assertFalse(result.motion_authorized)
        self.assertTrue(any("do not execute" in step for step in result.permitted_next_steps))

    def test_no_fall_is_not_required(self):
        result = evaluate_recovery(observation())
        self.assertEqual(result.mode, RecoveryMode.NOT_REQUIRED)

    def test_non_finite_input_fails_safe(self):
        for value in (math.nan, math.inf, -math.inf):
            with self.subTest(value=value):
                result = evaluate_locomotion(observation(body_tilt_deg=value))
                self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_malformed_boolean_fails_safe(self):
        result = evaluate_locomotion(observation(communications_ok="false"))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_invalid_thresholds_are_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_locomotion(observation(), ALARIThresholds(min_confidence=1.5))

    def test_missing_foot_contact_vector_fails_safe(self):
        result = evaluate_locomotion(observation(foot_contacts=None))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_locomotion_requires_operator_authorization(self):
        result = evaluate_locomotion(observation(operator_authorized=False))
        self.assertEqual(result.mode, LocomotionMode.SAFE_HOLD)

    def test_wrong_observation_object_fails_safe(self):
        self.assertEqual(evaluate_locomotion(None).mode, LocomotionMode.SAFE_HOLD)
        self.assertEqual(evaluate_recovery(None).mode, RecoveryMode.SAFE_HOLD)


if __name__ == "__main__":
    unittest.main()
