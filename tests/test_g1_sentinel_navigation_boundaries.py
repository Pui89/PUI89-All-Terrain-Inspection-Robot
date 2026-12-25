"""G1 regression checks for Sentinel's software navigation gate only."""
import math
import unittest

from narcotics_platform.safety import NavigationState, SafetyGate


class SentinelG1NavigationBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.gate = SafetyGate(
            min_localization_confidence=0.70,
            min_obstacle_distance_m=0.50,
        )

    def test_exact_configured_boundary_is_accepted_by_reference_gate(self):
        self.assertTrue(self.gate.allow_motion(
            NavigationState(localization_confidence=0.70, obstacle_distance_m=0.50, safety_sensors_healthy=True, operator_link_healthy=True)
        ))

    def test_values_below_each_boundary_are_rejected(self):
        self.assertFalse(self.gate.allow_motion(
            NavigationState(localization_confidence=0.699, obstacle_distance_m=1.0)
        ))
        self.assertFalse(self.gate.allow_motion(
            NavigationState(localization_confidence=0.90, obstacle_distance_m=0.499)
        ))

    def test_emergency_stop_and_exclusion_zone_always_block(self):
        self.assertFalse(self.gate.allow_motion(
            NavigationState(0.99, 10.0, emergency_stop=True)
        ))
        self.assertFalse(self.gate.allow_motion(
            NavigationState(0.99, 10.0, human_in_exclusion_zone=True)
        ))

    def test_non_finite_and_boolean_measurements_are_rejected(self):
        cases = (
            NavigationState(math.nan, 2.0),
            NavigationState(0.9, math.inf),
            NavigationState(True, 2.0),
            NavigationState(0.9, False),
        )
        for state in cases:
            with self.subTest(state=state):
                self.assertFalse(self.gate.allow_motion(state))

    def test_invalid_state_type_is_rejected(self):
        self.assertFalse(self.gate.allow_motion(None))


if __name__ == "__main__":
    unittest.main()
