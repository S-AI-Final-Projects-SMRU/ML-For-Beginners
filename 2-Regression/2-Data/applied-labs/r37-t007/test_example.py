"""Unit tests for R37-T007 worked regression evaluation example."""

import unittest
from example import evaluate_worked_regression


class TestWorkedRegressionEvaluation(unittest.TestCase):
    """Covers normal, boundary, and failure scenarios for worked regression checks."""

    def test_normal_worked_example_residuals_and_metrics(self) -> None:
        actual = [10.0, 12.0, 15.0, 19.0]
        predicted = [11.0, 12.0, 14.0, 17.0]
        report = evaluate_worked_regression(actual, predicted)

        self.assertEqual([r.residual for r in report.rows], [-1.0, 0.0, 1.0, 2.0])
        self.assertAlmostEqual(report.mae, 1.0, places=9)
        self.assertAlmostEqual(report.mse, 1.5, places=9)
        self.assertAlmostEqual(report.rmse, 1.5 ** 0.5, places=9)
        self.assertIsNotNone(report.r_squared)
        self.assertAlmostEqual(report.r_squared, 40.0 / 46.0, places=9)

    def test_boundary_perfect_predictions_give_zero_error_and_r2_one(self) -> None:
        report = evaluate_worked_regression([5.0, 10.0, 15.0], [5.0, 10.0, 15.0])
        self.assertEqual(report.mae, 0.0)
        self.assertEqual(report.mse, 0.0)
        self.assertEqual(report.rmse, 0.0)
        self.assertEqual(report.r_squared, 1.0)

    def test_boundary_constant_actual_returns_none_for_r_squared(self) -> None:
        report = evaluate_worked_regression([8.0, 8.0, 8.0], [7.0, 8.0, 9.0])
        self.assertAlmostEqual(report.mae, 2.0 / 3.0, places=9)
        self.assertIsNone(report.r_squared)

    def test_failure_mismatched_lengths_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_worked_regression([10.0, 12.0], [10.0])

    def test_failure_empty_or_non_finite_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_worked_regression([], [])
        with self.assertRaises(ValueError):
            evaluate_worked_regression([10.0, float("nan")], [10.0, 12.0])


if __name__ == "__main__":
    unittest.main()
