import math
import unittest

from pui89_engineering_calcs import (
    grade_traction_force_n,
    ground_pressure_pa,
    output_torque_nm,
    static_tip_factor,
)


class TestSentinelCalculators(unittest.TestCase):
    def test_grade_force_uphill(self):
        self.assertGreater(grade_traction_force_n(40, 20), 0)

    def test_grade_force_downhill_signed(self):
        self.assertLess(grade_traction_force_n(40, -20, 0.02), 0)

    def test_torque(self):
        self.assertGreater(output_torque_nm(40, 0.1, 2, 20), 0)

    def test_ground_pressure(self):
        self.assertGreater(ground_pressure_pa(40, 0.02, 4), 0)

    def test_tip_factor(self):
        self.assertGreater(static_tip_factor(0.25, 0.6, 1.0), 0)

    def test_zero_acceleration(self):
        self.assertTrue(math.isinf(static_tip_factor(0.25, 0.6, 0)))

    def test_numeric_inputs_reject_bool_nan_inf_and_strings(self):
        for value in (True, float("nan"), float("inf"), "40"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_traction_force_n(value, 20)

    def test_slope_bounds_and_finiteness(self):
        for value in (True, float("nan"), float("inf"), 90, -90, "20"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                grade_traction_force_n(40, value)

    def test_drive_units_must_be_positive_integer(self):
        for value in (0, -1, 2.5, True, "2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                output_torque_nm(40, 0.1, value, 20)

    def test_supporting_legs_must_be_positive_integer(self):
        for value in (0, -1, 3.5, True, "4"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                ground_pressure_pa(40, 0.02, value)

    def test_efficiency_bounds(self):
        for value in (0, -0.1, 1.01, float("nan"), True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                output_torque_nm(40, 0.1, 2, 20, efficiency=value)

    def test_zero_rolling_resistance_allowed(self):
        self.assertGreater(grade_traction_force_n(40, 10, 0), 0)

    def test_invalid_contact_area_rejected(self):
        with self.assertRaises(ValueError):
            ground_pressure_pa(40, 0, 4)


if __name__ == "__main__":
    unittest.main()
