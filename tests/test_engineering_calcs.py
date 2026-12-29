import math, unittest
from pui89_engineering_calcs import grade_traction_force_n, output_torque_nm, ground_pressure_pa, static_tip_factor
class TestSentinelCalculators(unittest.TestCase):
    def test_grade_force(self): self.assertGreater(grade_traction_force_n(40,20),0)
    def test_torque(self): self.assertGreater(output_torque_nm(40,0.1,2,20),0)
    def test_ground_pressure(self): self.assertGreater(ground_pressure_pa(40,0.02,4),0)
    def test_tip_factor(self): self.assertGreater(static_tip_factor(0.25,0.6,1.0),0)
    def test_zero_acceleration(self): self.assertTrue(math.isinf(static_tip_factor(0.25,0.6,0)))
if __name__ == "__main__": unittest.main()
