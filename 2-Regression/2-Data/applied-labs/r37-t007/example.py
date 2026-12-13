"""Worked regression evaluation example with step-by-step residual checks.

Simulation / fixture notice: Uses Python 3 standard library only and deterministic
local numeric fixtures inspired by 2-Regression/2-Data (pumpkin pricing rows).
Does not load external CSV files, pandas, scikit-learn, or network services.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class SampleResidual:
    """Per-sample residual breakdown for worked regression evaluation."""

    index: int
    actual: float
    predicted: float
    residual: float
    abs_error: float
    squared_error: float


@dataclass(frozen=True)
class WorkedRegressionReport:
    """Complete worked evaluation report including per-sample residuals and summary metrics."""

    rows: tuple[SampleResidual, ...]
    mae: float
    mse: float
    rmse: float
    r_squared: float | None


def evaluate_worked_regression(
    y_true: Sequence[float],
    y_pred: Sequence[float],
) -> WorkedRegressionReport:
    """Compute per-sample residuals and MAE, MSE, RMSE, and R^2 with explicit validation.

    Zero-variance policy: When all y_true values are identical (SS_tot == 0.0),
    r_squared is undefined and returned as None rather than dividing by zero.
    """
    if isinstance(y_true, (str, bytes)) or isinstance(y_pred, (str, bytes)):
        raise TypeError("y_true and y_pred must be numeric sequences, not strings")
    if len(y_true) == 0 or len(y_pred) == 0:
        raise ValueError("y_true and y_pred must be non-empty")
    if len(y_true) != len(y_pred):
        raise ValueError(f"Length mismatch: len(y_true)={len(y_true)} != len(y_pred)={len(y_pred)}")

    rows: list[SampleResidual] = []
    clean_true: list[float] = []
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
        actual = float(yt)
        predicted = float(yp)
        residual = actual - predicted
        clean_true.append(actual)
        rows.append(
            SampleResidual(
                index=idx,
                actual=actual,
                predicted=predicted,
                residual=residual,
                abs_error=abs(residual),
                squared_error=residual * residual,
            )
        )

    n = len(rows)
    mae = sum(r.abs_error for r in rows) / n
    ss_res = sum(r.squared_error for r in rows)
    mse = ss_res / n
    rmse = math.sqrt(mse)

    mean_y = sum(clean_true) / n
    ss_tot = sum((y - mean_y) ** 2 for y in clean_true)
    r_squared = None if ss_tot == 0.0 else 1.0 - (ss_res / ss_tot)

    return WorkedRegressionReport(
        rows=tuple(rows),
        mae=mae,
        mse=mse,
        rmse=rmse,
        r_squared=r_squared,
    )


if __name__ == "__main__":
    # Worked contract fixture: truth=[1, 2, 3], prediction=[1, 3, 2]
    truth = [1, 2, 3]
    prediction = [1, 3, 2]
    report = evaluate_worked_regression(truth, prediction)
    for row in report.rows:
        print(row)
    print(f"WORKED [1,2,3] vs [1,3,2]: MAE={report.mae}, MSE={report.mse}, RMSE={report.rmse}, R2={report.r_squared}")

    identical = evaluate_worked_regression(truth, truth)
    print(f"IDENTICAL [1,2,3] vs [1,2,3]: MAE={identical.mae}, MSE={identical.mse}, RMSE={identical.rmse}, R2={identical.r_squared}")
