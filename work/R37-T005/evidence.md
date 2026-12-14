# Evidence: R37-T005 (`2-Regression/3-Linear`)

- **Tool Versions:** `Python 3.14.7` (standard library only: `dataclasses`, `math`, `typing`, `unittest`)
- **Inputs & Expected vs. Actual Results:**
  1. `evaluate_predictions([1, 2, 3], [1, 3, 2])`:
     - Expected: `mae = 2/3` (`0.6666666666666666`), `rmse = sqrt(2/3)` (`0.816496580927726`)
     - Actual: `RegressionMetrics(count=3, mae=0.6666666666666666, mse=0.6666666666666666, rmse=0.816496580927726, max_abs_error=1.0)`
  2. `evaluate_predictions([1, 2, 3], [1, 2, 3])`:
     - Expected: `mae = 0.0`, `rmse = 0.0`
     - Actual: `RegressionMetrics(count=3, mae=0.0, mse=0.0, rmse=0.0, max_abs_error=0.0)`
  3. `run_offline_evaluation([1.0, 2.0, 3.0, 4.0], [3.0, 5.0, 8.0, 10.0])`:
     - Expected: `preds = [3.0, 5.0, 7.0, 9.0]`, `mae = 0.5`, `mse = 0.5`, `rmse = 0.7071067811865476`
     - Actual: `PREDS: [3.0, 5.0, 7.0, 9.0]`, `METRICS: RegressionMetrics(count=4, mae=0.5, mse=0.5, rmse=0.7071067811865476, max_abs_error=1.0)`

## Automated Check Output (`exit code 0`)

Command:
```bash
python3 -m unittest discover -s 2-Regression/3-Linear/applied-labs/r37-t005 -p "test_*.py" -v
```

Output:
```text
test_boundary_exact_fit_and_single_element_batch (test_example.TestOfflineRegressionAdapter.test_boundary_exact_fit_and_single_element_batch) ... ok
test_custom_callable_predictor_behind_adapter_interface (test_example.TestOfflineRegressionAdapter.test_custom_callable_predictor_behind_adapter_interface) ... ok
test_exact_contract_mae_rmse_and_identical_arrays (test_example.TestOfflineRegressionAdapter.test_exact_contract_mae_rmse_and_identical_arrays) ... ok
test_failure_empty_input_raises_value_error (test_example.TestOfflineRegressionAdapter.test_failure_empty_input_raises_value_error) ... ok
test_failure_length_mismatch_raises_value_error (test_example.TestOfflineRegressionAdapter.test_failure_length_mismatch_raises_value_error) ... ok
test_failure_nan_or_infinite_feature_raises_value_error (test_example.TestOfflineRegressionAdapter.test_failure_nan_or_infinite_feature_raises_value_error) ... ok
test_normal_offline_adapter_predictions_and_metrics (test_example.TestOfflineRegressionAdapter.test_normal_offline_adapter_predictions_and_metrics) ... ok

----------------------------------------------------------------------
Ran 7 tests in 0.000s

OK
```

## Deliberate-Failure Check (`exit code 1`)

Command:
```bash
python3 -c 'import sys; sys.path.insert(0, "2-Regression/3-Linear/applied-labs/r37-t005"); from example import evaluate_predictions; m = evaluate_predictions([1, 2, 3], [1, 3, 2]); assert abs(m.mae - 99.0) < 1e-9'
```

Output (`exit code 1`):
```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, "2-Regression/3-Linear/applied-labs/r37-t005"); from example import evaluate_predictions; m = evaluate_predictions([1, 2, 3], [1, 3, 2]); assert abs(m.mae - 99.0) < 1e-9
                                                                                                                                                                              ^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```
