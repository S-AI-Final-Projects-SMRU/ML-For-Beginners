import unittest
from example import HISTORICAL_ML_SCENARIOS, SecurityScenario, evaluate_scenario, run_controlled_experiment

class TestRubric(unittest.TestCase):
    def test_pass_complete(self):
        for s in HISTORICAL_ML_SCENARIOS:
            self.assertEqual(evaluate_scenario(s).status, "PASS")

    def test_fail_missing_asset(self):
        bad = SecurityScenario("no-asset", "1950s", " ", "Weight tampering", "Deck checksum", "Drift")
        self.assertEqual(evaluate_scenario(bad).status, "FAIL")

    def test_review_unrelated_control(self):
        rev = SecurityScenario("unrel", "1980s", "Tape corpus", "Poisoned samples", "Coffee timer", "Drift")
        self.assertEqual(evaluate_scenario(rev).status, "REVIEW")

    def test_three_configs(self):
        res = run_controlled_experiment()
        self.assertEqual(len(res), 3)
        self.assertEqual(res[0]["agreement_rate"], 1.0)
        self.assertLess(res[2]["agreement_rate"], res[1]["agreement_rate"])

    def test_wrong_expectation_rejected(self):
        self.assertNotEqual(evaluate_scenario(HISTORICAL_ML_SCENARIOS[0]).status, "FAIL")

if __name__ == "__main__":
    unittest.main()
