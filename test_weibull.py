import unittest, sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from weibull import fit_weibull, reliability, b_life, mttf, hazard_rate, conditional_reliability, failure_mode, fleet_expected_failures

class TestWeibull(unittest.TestCase):
    def test_fit_recovers_shape(self):
        fit = fit_weibull([412,685,930,1250,1680,2210,2950,3800])
        self.assertGreater(fit.beta, 1.0); self.assertLess(fit.beta, 3.5)
        self.assertGreater(fit.r_squared, 0.9)
    def test_reliability_at_eta(self):
        self.assertAlmostEqual(reliability(1000, 2.0, 1000), math.exp(-1), places=6)
    def test_b10_below_b50(self):
        self.assertLess(b_life(0.10, 2.0, 1000), b_life(0.50, 2.0, 1000))
    def test_mttf(self):
        self.assertGreater(mttf(2.0, 1000), 800); self.assertLess(mttf(2.0, 1000), 950)
if __name__ == "__main__":
    unittest.main()

class TestWeibullAdvanced(unittest.TestCase):
    def test_hazard_wearout_rises(self):
        self.assertGreater(hazard_rate(2000,2.0,2000), hazard_rate(500,2.0,2000))
    def test_conditional(self):
        self.assertLess(conditional_reliability(500,1000,2.0,2000), reliability(500,2.0,2000)+0.2)
        self.assertGreater(conditional_reliability(500,1000,2.0,2000), 0.0)
    def test_failure_mode(self): self.assertIn("wear-out", failure_mode(2.5))
    def test_fleet(self): self.assertGreater(fleet_expected_failures(100,2000,2.0,2000), 50)
