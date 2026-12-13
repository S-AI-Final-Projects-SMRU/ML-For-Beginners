"""Regression evaluation via a deterministic offline service adapter.

Simulation / offline adapter notice: Uses Python 3 standard library only and an
in-memory deterministic fixture table. Does not connect to live APIs, external
prediction endpoints, scikit-learn models, or cloud services.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Sequence


@dataclass(frozen=True)
class RegressionMetrics:
    """Standard regression evaluation summary metrics."""

    count: int
    mae: float
    mse: float
    rmse: float
    max_abs_error: float


class OfflineRegressionServiceAdapter:
    """Offline adapter wrapping a local predictor callable with strict input validation."""

    def __init__(
        self,
        predictor: Callable[[float], float] | None = None,
        service_name: str = "offline-linear-fixture-v1",
    ) -> None:
        self.service_name = service_name
        # Default offline linear model: y_hat = 2.0 * x + 1.0
        self._predictor = predictor or (lambda x: 2.0 * x + 1.0)

    def predict_batch(self, features: Sequence[float]) -> list[float]:
        """Predict target values deterministically for a non-empty sequence of finite floats."""
        if isinstance(features, (str, bytes)) or not isinstance(features, Sequence):
            raise TypeError("features must be a sequence of numeric values")
        if len(features) == 0:
            raise ValueError("features must not be empty")

        preds: list[float] = []
        for idx, x in enumerate(features):
            if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)):
                raise ValueError(f"Invalid feature at index {idx}: {x!r}")
            y_hat = float(self._predictor(float(x)))
            if not math.isfinite(y_hat):
                raise ValueError(f"Non-finite prediction produced at index {idx}: {y_hat!r}")
            preds.append(y_hat)
        return preds


def evaluate_predictions(
    y_true: Sequence[float],
    y_pred: Sequence[float],
) -> RegressionMetrics:
    """Compute MAE, MSE, RMSE, and max absolute error for equal-length finite sequences."""
    if isinstance(y_true, (str, bytes)) or isinstance(y_pred, (str, bytes)):
        raise TypeError("y_true and y_pred must be numeric sequences, not strings")
    if len(y_true) == 0 or len(y_pred) == 0:
        raise ValueError("y_true and y_pred must be non-empty")
    if len(y_true) != len(y_pred):
        raise ValueError(f"Length mismatch: len(y_true)={len(y_true)} != len(y_pred)={len(y_pred)}")

    abs_errors: list[float] = []
    sq_errors: list[float] = []
    for idx, (yt, yp) in enumerate(zip(y_true, y_pred)):
        if (
            isinstance(yt, bool)
            or isinstance(yp, bool)
            or not isinstance(yt, (int, float))
            or not isinstance(yp, (int, float))
            or not math.isfinite(float(yt))
            or not math.isfinite(float(yp))
        ):
            raise ValueError(f"Non-finite or invalid numeric value at index {idx}")
        err = float(yt) - float(yp)
        abs_errors.append(abs(err))
        sq_errors.append(err * err)

    n = len(abs_errors)
    mae = sum(abs_errors) / n
    mse = sum(sq_errors) / n
    rmse = math.sqrt(mse)
    return RegressionMetrics(
        count=n,
        mae=mae,
        mse=mse,
        rmse=rmse,
        max_abs_error=max(abs_errors),
    )


def run_offline_evaluation(
    features: Sequence[float],
    y_true: Sequence[float],
    adapter: OfflineRegressionServiceAdapter | None = None,
) -> tuple[list[float], RegressionMetrics]:
    """Run batch inference through the offline adapter and evaluate against y_true."""
    svc = adapter or OfflineRegressionServiceAdapter()
    preds = svc.predict_batch(features)
    metrics = evaluate_predictions(y_true, preds)
    return preds, metrics


if __name__ == "__main__":
    contract_metrics = evaluate_predictions([1, 2, 3], [1, 3, 2])
    print("CONTRACT [1,2,3] vs [1,3,2]:", contract_metrics)
    identical_metrics = evaluate_predictions([1, 2, 3], [1, 2, 3])
    print("IDENTICAL [1,2,3] vs [1,2,3]:", identical_metrics)
    sample_x = [1.0, 2.0, 3.0, 4.0]
    sample_y = [3.0, 5.0, 8.0, 10.0]
    preds, metrics = run_offline_evaluation(sample_x, sample_y)
    print("PREDS:", preds)
    print("METRICS:", metrics)
