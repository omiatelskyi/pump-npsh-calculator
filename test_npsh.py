import unittest, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from npsh import npsha, SystemInput, water_vapour_pressure_kpa, margin_check, operating_margin_table, max_allowable_temperature, required_suction_head_for_margin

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

class TestNPSHAdvanced(unittest.TestCase):
    def test_margin_table_falls_with_temperature(self):
        base=SystemInput(101.3,25.0,2.0,0.8); rows=operating_margin_table(3.0,[20,60,90],base)
        self.assertGreater(rows[0]["margin_m"], rows[2]["margin_m"])
    def test_max_temperature(self):
        base=SystemInput(101.3,25.0,2.0,0.8); t=max_allowable_temperature(3.0,base)
        self.assertIsNotNone(t); self.assertGreater(t,60)
    def test_required_head(self):
        base=SystemInput(101.3,25.0,2.0,0.8); h=required_suction_head_for_margin(12.0,base)
        self.assertGreater(h, 2.0)
