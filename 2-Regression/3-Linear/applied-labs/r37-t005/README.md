# R37-T005: Regression Evaluation — Offline Service Adapter

> **Offline Adapter / Simulation Notice:** Uses a deterministic local fixture (`y_hat = 2.0 * x + 1.0`) behind a callable interface (`OfflineRegressionServiceAdapter`) and Python 3 standard library only. It does **not** make network requests, invoke live inference endpoints, or require scikit-learn/external dependencies.

## Connection to `2-Regression/3-Linear` ("Build a regression model using Scikit-learn: regression four ways")
In `2-Regression/3-Linear/README.md`, regression models map input features to continuous target values and are judged by residual error metrics (`MAE`, `MSE`, `RMSE`). This lab isolates that evaluation pipeline behind an offline service adapter (`OfflineRegressionServiceAdapter(predictor=...)`) so batch predictions and error metrics can be verified deterministically without external service credentials or network calls.

## Scenarios Covered
- **Exact contract:** `evaluate_predictions([1, 2, 3], [1, 3, 2])` -> `MAE = 2/3` (`0.6666666666666666`), `RMSE = sqrt(2/3)` (`0.816496580927726`); `evaluate_predictions([1, 2, 3], [1, 2, 3])` -> `MAE = 0.0`, `RMSE = 0.0`.
- **Offline adapter batch:** `features = [1.0, 2.0, 3.0, 4.0]`, `y_true = [3.0, 5.0, 8.0, 10.0]` -> `preds = [3.0, 5.0, 7.0, 9.0]`, `MAE = 0.5`, `MSE = 0.5`, `RMSE = sqrt(0.5)`, `max_abs_error = 1.0`.
- **Boundary:** Exact fit (`0.0` errors), custom callable predictor injection, and single-element batch (`count = 1`).
- **Failure:** Length mismatch, empty sequence, or non-finite (`NaN`/`inf`) values raise `ValueError`.

## What This Mock Does NOT Establish
Passing tests against `OfflineRegressionServiceAdapter` proves only local metric math and input validation under an in-memory deterministic callable. It does **not** establish:
- **Real network latency or timeouts** (in-memory function call has zero network I/O).
- **Authentication or authorization** (no API keys, tokens, or TLS handshakes).
- **Rate limits, retries, or service outages** (no 429/5xx failures or partial batch drops).
- **Real wire serialization** (no JSON/protobuf encoding, schema drift, or payload size limits).
- **Real trained-model accuracy** (uses a hardcoded fixture `y_hat = 2.0 * x + 1.0`, not a model fitted on real data).

## Where Simplifications Stop
- Ordinary least squares fitting, polynomial feature expansion, train/test splitting, and live HTTP/gRPC model serving are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/3-Linear/applied-labs/r37-t005/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/3-Linear/applied-labs/r37-t005 -p "test_*.py" -v`
