# Evidence: R37-T007 (`2-Regression/2-Data`)

- **Tool Versions:** `Python 3.14.7` (standard library only: `dataclasses`, `math`, `typing`, `unittest`)
- **Inputs & Expected vs. Actual Results:**
  1. `evaluate_worked_regression([1, 2, 3], [1, 3, 2])`:
     - Expected: residuals `[0.0, -1.0, 1.0]`, `MAE = 2/3` (`0.6666666666666666`), `RMSE = sqrt(2/3)` (`0.816496580927726`)
     - Actual: `WORKED [1,2,3] vs [1,3,2]: MAE=0.6666666666666666, MSE=0.6666666666666666, RMSE=0.816496580927726, R2=0.0`
  2. `evaluate_worked_regression([1, 2, 3], [1, 2, 3])`:
     - Expected: `MAE = 0.0`, `RMSE = 0.0`, `R2 = 1.0`
     - Actual: `IDENTICAL [1,2,3] vs [1,2,3]: MAE=0.0, MSE=0.0, RMSE=0.0, R2=1.0`

## Automated Check Output (`exit code 0`)

Command:
```bash
python3 -m unittest discover -s 2-Regression/2-Data/applied-labs/r37-t007 -p "test_*.py" -v
```

Output:
```text
test_boundary_constant_actual_returns_none_for_r_squared (test_example.TestWorkedRegressionEvaluation.test_boundary_constant_actual_returns_none_for_r_squared) ... ok
test_boundary_identical_arrays_give_zero_errors (test_example.TestWorkedRegressionEvaluation.test_boundary_identical_arrays_give_zero_errors) ... ok
test_deliberate_wrong_result_check (test_example.TestWorkedRegressionEvaluation.test_deliberate_wrong_result_check) ... ok
test_exact_worked_contract_truth_123_prediction_132 (test_example.TestWorkedRegressionEvaluation.test_exact_worked_contract_truth_123_prediction_132) ... ok
test_failure_mismatched_lengths_and_empty_inputs_raise_value_error (test_example.TestWorkedRegressionEvaluation.test_failure_mismatched_lengths_and_empty_inputs_raise_value_error) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Deliberate-Failure Check (`exit code 1`)

Command:
```bash
DELIBERATE_FAIL_R37_T007=1 python3 -m unittest discover -s 2-Regression/2-Data/applied-labs/r37-t007 -p "test_*.py" -v
```

Output (`exit code 1`):
```text
test_boundary_constant_actual_returns_none_for_r_squared (test_example.TestWorkedRegressionEvaluation.test_boundary_constant_actual_returns_none_for_r_squared) ... ok
test_boundary_identical_arrays_give_zero_errors (test_example.TestWorkedRegressionEvaluation.test_boundary_identical_arrays_give_zero_errors) ... ok
test_deliberate_wrong_result_check (test_example.TestWorkedRegressionEvaluation.test_deliberate_wrong_result_check) ... FAIL
test_exact_worked_contract_truth_123_prediction_132 (test_example.TestWorkedRegressionEvaluation.test_exact_worked_contract_truth_123_prediction_132) ... ok
test_failure_mismatched_lengths_and_empty_inputs_raise_value_error (test_example.TestWorkedRegressionEvaluation.test_failure_mismatched_lengths_and_empty_inputs_raise_value_error) ... ok

======================================================================
FAIL: test_deliberate_wrong_result_check (test_example.TestWorkedRegressionEvaluation.test_deliberate_wrong_result_check)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "2-Regression/2-Data/applied-labs/r37-t007/test_example.py", line 45, in test_deliberate_wrong_result_check
    self.assertAlmostEqual(report.mae, 99.0, places=9)
    ~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 0.6666666666666666 != 99.0 within 9 places (98.33333333333333 difference)

----------------------------------------------------------------------
Ran 5 tests in 0.001s

FAILED (failures=1)
```
