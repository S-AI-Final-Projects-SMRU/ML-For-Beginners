# R37-T007: Regression Evaluation — Worked Example with Checks

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`dataclasses`, `math`) and a small in-memory numeric fixture only. Does **not** load external CSV datasets, pandas, scikit-learn, or network services.

## Connection to `2-Regression/2-Data` ("Build a Regression Model: Visualize and Clean Data")
In `2-Regression/2-Data/README.md`, clean numeric columns are prepared so regression models can predict target values (such as pumpkin prices) and be checked quantitatively. This lab provides an inspectable worked calculation (`evaluate_worked_regression`) showing each row's residual (`actual - predicted`), absolute error, squared error, and aggregate `MAE`, `MSE`, `RMSE`, and `R^2` with explicit checks.

## Scenarios Covered
- **Normal:** `actual = [10.0, 12.0, 15.0, 19.0]`, `predicted = [11.0, 12.0, 14.0, 17.0]` -> residuals `[-1.0, 0.0, 1.0, 2.0]`, `MAE = 1.0`, `MSE = 1.5`, `RMSE = sqrt(1.5)`, `R^2 = 40/46`.
- **Boundary:** Perfect predictions (`MAE = MSE = RMSE = 0.0`, `R^2 = 1.0`) and constant targets (`SS_tot = 0` -> `R^2 = None`).
- **Failure:** Length mismatch, empty sequences, and `NaN`/`inf` inputs raise `ValueError`.

## Where Simplifications Stop
- CSV parsing, missing-value imputation, date-to-month feature engineering, and matplotlib visualizations are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/2-Data/applied-labs/r37-t007/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/2-Data/applied-labs/r37-t007 -p "test_*.py" -v`
