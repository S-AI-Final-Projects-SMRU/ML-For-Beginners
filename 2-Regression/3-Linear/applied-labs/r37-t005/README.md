# R37-T005: Regression Evaluation — Offline Service Adapter

> **Offline Adapter / Simulation Notice:** Uses a deterministic local fixture (`y_hat = 2.0 * x + 1.0`) and Python 3 standard library only. It does **not** make network requests, invoke live inference endpoints, or require scikit-learn/external dependencies.

## Connection to `2-Regression/3-Linear` ("Linear and Polynomial Regression")
In `2-Regression/3-Linear/README.md`, regression models map input features to continuous target values and are judged by residual error metrics (MAE, MSE, RMSE). This lab isolates that evaluation pipeline behind an offline service adapter (`OfflineRegressionServiceAdapter`) so batch predictions and error metrics can be tested deterministically without external service credentials or network calls.

## Scenarios Covered
- **Normal:** `features = [1.0, 2.0, 3.0, 4.0]`, `y_true = [3.0, 5.0, 8.0, 10.0]` -> `preds = [3.0, 5.0, 7.0, 9.0]`, `MAE = 0.5`, `MSE = 0.5`, `RMSE = sqrt(0.5)`, `max_abs_error = 1.0`.
- **Boundary:** Exact fit (`MAE = MSE = RMSE = 0.0`) and single-element batch (`count = 1`).
- **Failure:** Length mismatch, empty sequence, or non-finite (`NaN`/`inf`) values raise `ValueError`.

## Where Simplifications Stop
- Ordinary least squares fitting, polynomial feature expansion, train/test splitting, and live HTTP/gRPC model serving are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/3-Linear/applied-labs/r37-t005/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/3-Linear/applied-labs/r37-t005 -p "test_*.py" -v`
