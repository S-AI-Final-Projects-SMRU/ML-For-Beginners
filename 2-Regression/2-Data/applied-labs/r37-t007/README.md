# R37-T007: Regression Evaluation — Worked Example with Checks

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`dataclasses`, `math`) and a small in-memory numeric fixture only. Does **not** load external CSV datasets (`US-pumpkins.csv`), pandas, scikit-learn, or network services.

## Connection to `2-Regression/2-Data` ("Build a regression model using Scikit-learn: prepare and visualize data")
In `2-Regression/2-Data/README.md`, paired observations and cleaned numeric targets are prepared so regression predictions can be evaluated in target units. This lab publishes a step-by-step worked input-to-output calculation (`evaluate_worked_regression`) and runs that exact worked example as an automated regression test.

## Worked Input-to-Output Explanation
Given paired inputs `truth = [1, 2, 3]` and `prediction = [1, 3, 2]`:
1. **Row 0:** `actual = 1.0`, `predicted = 1.0` -> `residual = 1 - 1 = 0.0`, `|err| = 0.0`, `err^2 = 0.0`
2. **Row 1:** `actual = 2.0`, `predicted = 3.0` -> `residual = 2 - 3 = -1.0`, `|err| = 1.0`, `err^2 = 1.0`
3. **Row 2:** `actual = 3.0`, `predicted = 2.0` -> `residual = 3 - 2 = 1.0`, `|err| = 1.0`, `err^2 = 1.0`
4. **Aggregate metrics (`n = 3`):**
   - `MAE = (0.0 + 1.0 + 1.0) / 3 = 2/3 = 0.6666666666666666`
   - `MSE = (0.0 + 1.0 + 1.0) / 3 = 2/3 = 0.6666666666666666`
   - `RMSE = sqrt(2/3) = 0.816496580927726`
5. **Identical arrays (`[1, 2, 3]` vs `[1, 2, 3]`):** all residuals are `0.0`, giving `MAE = 0.0`, `RMSE = 0.0`, `R^2 = 1.0`.

## Scenarios Covered
- **Worked contract:** `truth=[1, 2, 3]`, `prediction=[1, 3, 2]` -> `MAE = 2/3`, `RMSE = sqrt(2/3)`.
- **Boundary:** Identical arrays -> `MAE = RMSE = 0.0`; constant targets (`SS_tot == 0`) -> `R^2 = None`.
- **Failure:** Length mismatch, empty sequences, and `NaN`/`inf` inputs raise `ValueError`.

## Where Simplifications Stop
- CSV parsing, missing-value imputation, date-to-month feature engineering, and matplotlib/seaborn visualizations are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/2-Data/applied-labs/r37-t007/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/2-Data/applied-labs/r37-t007 -p "test_*.py" -v`
