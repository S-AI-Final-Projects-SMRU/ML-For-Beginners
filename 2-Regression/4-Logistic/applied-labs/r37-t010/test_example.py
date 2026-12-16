import unittest
from example import SAMPLE_SCENARIOS, ClassificationScenario, assess_logistic_scenario, run_scenario_comparison

class TestLogisticScenario(unittest.TestCase):
    def test_valid_scenarios(self):
        res = assess_logistic_scenario(SAMPLE_SCENARIOS[0])
        self.assertEqual(res.status, "OK")
        self.assertEqual(res.accuracy, 1.0)

    def test_threshold_tradeoff_comparison(self):
        rows = run_scenario_comparison()
        self.assertEqual(len(rows), 3)
        self.assertGreater(rows[0]["recall"], rows[1]["recall"])
        self.assertLess(rows[2]["precision"], rows[0]["precision"])

    def test_invalid_threshold_raises(self):
        bad = ClassificationScenario("bad-t", "err", 1.5, (0.5,), (1,))
        with self.assertRaises(ValueError):
            assess_logistic_scenario(bad)

    def test_mismatched_lengths_raises(self):
        bad = ClassificationScenario("bad-len", "err", 0.5, (0.5, 0.2), (1,))
        with self.assertRaises(ValueError):
            assess_logistic_scenario(bad)

    def test_wrong_value_rejected(self):
        res = assess_logistic_scenario(SAMPLE_SCENARIOS[1])
        self.assertNotEqual(res.recall, 1.0)

if __name__ == "__main__":
    unittest.main()
