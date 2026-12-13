"""Unit tests for R37-T007 worked regression evaluation example."""

import math
import os
import unittest

from example import evaluate_worked_regression


class TestWorkedRegressionEvaluation(unittest.TestCase):
    """Covers worked regression example, identical arrays, boundary, and failure cases."""

    def test_exact_worked_contract_truth_123_prediction_132(self) -> None:
        report = evaluate_worked_regression([1, 2, 3], [1, 3, 2])
        self.assertEqual([r.residual for r in report.rows], [0.0, -1.0, 1.0])
        self.assertEqual([r.abs_error for r in report.rows], [0.0, 1.0, 1.0])
        self.assertEqual([r.squared_error for r in report.rows], [0.0, 1.0, 1.0])
        self.assertAlmostEqual(report.mae, 2.0 / 3.0, places=12)
        self.assertAlmostEqual(report.mse, 2.0 / 3.0, places=12)
        self.assertAlmostEqual(report.rmse, math.sqrt(2.0 / 3.0), places=12)

    def test_boundary_identical_arrays_give_zero_errors(self) -> None:
        report = evaluate_worked_regression([1, 2, 3], [1, 2, 3])
        self.assertEqual(report.mae, 0.0)
        self.assertEqual(report.mse, 0.0)
        self.assertEqual(report.rmse, 0.0)
        self.assertEqual(report.r_squared, 1.0)

    def test_boundary_constant_actual_returns_none_for_r_squared(self) -> None:
        report = evaluate_worked_regression([8.0, 8.0, 8.0], [7.0, 8.0, 9.0])
        self.assertAlmostEqual(report.mae, 2.0 / 3.0, places=9)
        self.assertIsNone(report.r_squared)

    def test_failure_mismatched_lengths_and_empty_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_worked_regression([1.0, 2.0], [1.0])
        with self.assertRaises(ValueError):
            evaluate_worked_regression([], [])
        with self.assertRaises(ValueError):
            evaluate_worked_regression([1.0, float("nan")], [1.0, 2.0])

    def test_deliberate_wrong_result_check(self) -> None:
        report = evaluate_worked_regression([1, 2, 3], [1, 3, 2])
        if os.environ.get("DELIBERATE_FAIL_R37_T007") == "1":
            self.assertAlmostEqual(report.mae, 99.0, places=9)
        self.assertNotAlmostEqual(report.mae, 99.0, places=9)


if __name__ == "__main__":
    unittest.main()
