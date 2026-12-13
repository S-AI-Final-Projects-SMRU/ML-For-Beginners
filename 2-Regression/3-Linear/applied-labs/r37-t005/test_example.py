"""Unit tests for R37-T005 offline regression service adapter and metrics."""

import math
import unittest

from example import (
    OfflineRegressionServiceAdapter,
    evaluate_predictions,
    run_offline_evaluation,
)


class TestOfflineRegressionAdapter(unittest.TestCase):
    """Covers exact contract, adapter callable boundary, boundary, and failure cases."""

    def test_exact_contract_mae_rmse_and_identical_arrays(self) -> None:
        m = evaluate_predictions([1, 2, 3], [1, 3, 2])
        self.assertAlmostEqual(m.mae, 2.0 / 3.0, places=12)
        self.assertAlmostEqual(m.rmse, math.sqrt(2.0 / 3.0), places=12)

        m_zero = evaluate_predictions([1, 2, 3], [1, 2, 3])
        self.assertEqual(m_zero.mae, 0.0)
        self.assertEqual(m_zero.rmse, 0.0)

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

    def test_custom_callable_predictor_behind_adapter_interface(self) -> None:
        custom_adapter = OfflineRegressionServiceAdapter(
            predictor=lambda x: x + 1.0,
            service_name="custom-local-double",
        )
        preds, metrics = run_offline_evaluation([1.0, 2.0], [2.0, 3.0], adapter=custom_adapter)
        self.assertEqual(preds, [2.0, 3.0])
        self.assertEqual(metrics.mae, 0.0)
        self.assertEqual(metrics.rmse, 0.0)

    def test_boundary_exact_fit_and_single_element_batch(self) -> None:
        features = [0.0, 1.5, -2.0]
        y_true = [1.0, 4.0, -3.0]
        preds, metrics = run_offline_evaluation(features, y_true)
        self.assertEqual(preds, y_true)
        self.assertEqual(metrics.mae, 0.0)
        self.assertEqual(metrics.mse, 0.0)
        self.assertEqual(metrics.rmse, 0.0)
        self.assertEqual(metrics.max_abs_error, 0.0)

        single_preds, single_metrics = run_offline_evaluation([2.0], [7.0])
        self.assertEqual(single_preds, [5.0])
        self.assertEqual(single_metrics.count, 1)
        self.assertEqual(single_metrics.mae, 2.0)
        self.assertEqual(single_metrics.rmse, 2.0)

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
