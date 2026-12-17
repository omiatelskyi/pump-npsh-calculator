import unittest, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from npsh import npsha, SystemInput, water_vapour_pressure_kpa, margin_check

class TestNPSH(unittest.TestCase):
    def test_vapour_pressure_25c(self):
        self.assertAlmostEqual(water_vapour_pressure_kpa(25), 3.17, delta=0.15)
    def test_vapour_pressure_100c(self):
        self.assertAlmostEqual(water_vapour_pressure_kpa(100), 101.3, delta=2.0)
    def test_npsha_positive(self):
        r = npsha(SystemInput(101.3, 25.0, 2.0, 0.8))
        self.assertGreater(r.npsha_m, 10.0)
        self.assertLess(r.npsha_m, 12.5)
    def test_margin(self):
        self.assertTrue(margin_check(6.0, 3.0)["ok"])
        self.assertFalse(margin_check(3.2, 3.0)["ok"])
if __name__ == "__main__":
    unittest.main()
