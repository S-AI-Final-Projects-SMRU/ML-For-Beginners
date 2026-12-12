"""Unit tests for R37-T005 offline regression service adapter and metrics."""

import unittest

from example import (
    OfflineRegressionServiceAdapter,
    evaluate_predictions,
    run_offline_evaluation,
)


class TestOfflineRegressionAdapter(unittest.TestCase):
    """Covers normal, boundary, and failure cases for offline regression evaluation."""

    def test_normal_offline_adapter_predictions_and_metrics(self) -> None:
        features = [1.0, 2.0, 3.0, 4.0]
        y_true = [3.0, 5.0, 8.0, 10.0]
        preds, metrics = run_offline_evaluation(features, y_true)
        self.assertEqual(preds, [3.0, 5.0, 7.0, 9.0])
        self.assertEqual(metrics.count, 4)
        self.assertAlmostEqual(metrics.mae, 0.5, places=9)
        self.assertAlmostEqual(metrics.mse, 0.5, places=9)
        self.assertAlmostEqual(metrics.rmse, 0.5 ** 0.5, places=9)
        self.assertAlmostEqual(metrics.max_abs_error, 1.0, places=9)

    def test_boundary_exact_fit_returns_zero_errors(self) -> None:
        features = [0.0, 1.5, -2.0]
        y_true = [1.0, 4.0, -3.0]
        preds, metrics = run_offline_evaluation(features, y_true)
        self.assertEqual(preds, y_true)
        self.assertEqual(metrics.mae, 0.0)
        self.assertEqual(metrics.mse, 0.0)
        self.assertEqual(metrics.rmse, 0.0)
        self.assertEqual(metrics.max_abs_error, 0.0)

    def test_boundary_single_element_batch_evaluates_cleanly(self) -> None:
        preds, metrics = run_offline_evaluation([2.0], [7.0])
        self.assertEqual(preds, [5.0])
        self.assertEqual(metrics.count, 1)
        self.assertEqual(metrics.mae, 2.0)
        self.assertEqual(metrics.rmse, 2.0)

    def test_failure_length_mismatch_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_predictions([1.0, 2.0], [1.0])

    def test_failure_empty_input_raises_value_error(self) -> None:
        adapter = OfflineRegressionServiceAdapter()
        with self.assertRaises(ValueError):
            adapter.predict_batch([])
        with self.assertRaises(ValueError):
            evaluate_predictions([], [])

    def test_failure_nan_or_infinite_feature_raises_value_error(self) -> None:
        adapter = OfflineRegressionServiceAdapter()
        with self.assertRaises(ValueError):
            adapter.predict_batch([1.0, float("nan")])
        with self.assertRaises(ValueError):
            evaluate_predictions([1.0, float("inf")], [1.0, 2.0])


if __name__ == "__main__":
    unittest.main()
