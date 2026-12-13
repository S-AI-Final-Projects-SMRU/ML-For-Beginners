# Evidence: R37-T008 (`5-Clustering/1-Visualize`)

- **Tool Versions:** `Python 3.14.7` (standard library only: `dataclasses`, `math`, `typing`, `unittest`)
- **Inputs & Expected vs. Actual Results:**
  1. `assign_nearest_centroids([(1, 0), (3, 0), (2, 0)], [(0, 0), (4, 0)])`:
     - Expected: `(0, 1, 0)` (with `(2, 0)` equidistant at squared distance `4.0` broken to first centroid `0`)
     - Actual: `CONTRACT [(1,0),(3,0),(2,0)] -> (0, 1, 0)`
  2. Invalid/missing-data batch recovery (`run_batches_with_recovery`):
     - `invalid-1d-point` (`[(1, 0), (2,)]`) -> `status='rejected'`, `error_message='Invalid point at points[1]: expected 2D coordinates (length 2), got (2,)'`
     - `missing-coordinate` (`[(1, 0), (None, 0)]`) -> `status='rejected'`, `error_message='Invalid or missing coordinate at points[1]: expected finite numbers, got (None, 0)'`
     - `recovered-valid-batch` (`[(1, 0), (3, 0), (2, 0)]`) -> `status='assigned'`, `assignments=(0, 1, 0)`

## Automated Check Output (`exit code 0`)

Command:
```bash
python3 -m unittest discover -s 5-Clustering/1-Visualize/applied-labs/r37-t008 -p "test_*.py" -v
```

Output:
```text
test_boundary_wrong_centroid_count_or_empty_raises_value_error (test_example.TestNearestCentroidAssignment.test_boundary_wrong_centroid_count_or_empty_raises_value_error) ... ok
test_deliberate_wrong_result_check (test_example.TestNearestCentroidAssignment.test_deliberate_wrong_result_check) ... ok
test_exact_contract_centroids_and_first_centroid_tie_rule (test_example.TestNearestCentroidAssignment.test_exact_contract_centroids_and_first_centroid_tie_rule) ... ok
test_failure_and_recovery_on_next_valid_input (test_example.TestNearestCentroidAssignment.test_failure_and_recovery_on_next_valid_input) ... ok
test_failure_invalid_dimensional_and_missing_data_rejected (test_example.TestNearestCentroidAssignment.test_failure_invalid_dimensional_and_missing_data_rejected) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Deliberate-Failure Check (`exit code 1`)

Command:
```bash
DELIBERATE_FAIL_R37_T008=1 python3 -m unittest discover -s 5-Clustering/1-Visualize/applied-labs/r37-t008 -p "test_*.py" -v
```

Output (`exit code 1`):
```text
test_boundary_wrong_centroid_count_or_empty_raises_value_error (test_example.TestNearestCentroidAssignment.test_boundary_wrong_centroid_count_or_empty_raises_value_error) ... ok
test_deliberate_wrong_result_check (test_example.TestNearestCentroidAssignment.test_deliberate_wrong_result_check) ... FAIL
test_exact_contract_centroids_and_first_centroid_tie_rule (test_example.TestNearestCentroidAssignment.test_exact_contract_centroids_and_first_centroid_tie_rule) ... ok
test_failure_and_recovery_on_next_valid_input (test_example.TestNearestCentroidAssignment.test_failure_and_recovery_on_next_valid_input) ... ok
test_failure_invalid_dimensional_and_missing_data_rejected (test_example.TestNearestCentroidAssignment.test_failure_invalid_dimensional_and_missing_data_rejected) ... ok

======================================================================
FAIL: test_deliberate_wrong_result_check (test_example.TestNearestCentroidAssignment.test_deliberate_wrong_result_check)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "5-Clustering/1-Visualize/applied-labs/r37-t008/test_example.py", line 59, in test_deliberate_wrong_result_check
    self.assertEqual(res.assignments, (1, 0, 1))
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: Tuples differ: (0, 1, 0) != (1, 0, 1)

First differing element 0:
0
1

- (0, 1, 0)
+ (1, 0, 1)

----------------------------------------------------------------------
Ran 5 tests in 0.001s

FAILED (failures=1)
```
