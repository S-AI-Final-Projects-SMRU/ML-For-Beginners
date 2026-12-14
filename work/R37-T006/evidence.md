# Evidence: R37-T006 (`2-Regression/1-Tools`)

- **Tool Versions:** `Python 3.14.7` (standard library only: `json`, `math`, `typing`, `unittest`)
- **Inputs & Expected vs. Actual Results:**
  1. `{"tool": "add", "arguments": {"a": 2, "b": 3}}`:
     - Expected: `{'ok': True, 'tool': 'add', 'result': 5}`
     - Actual: `{'ok': True, 'tool': 'add', 'result': 5}`
  2. `{"tool": "multiply", "arguments": {"a": 2, "b": 3}}`:
     - Expected: `{'ok': True, 'tool': 'multiply', 'result': 6}`
     - Actual: `{'ok': True, 'tool': 'multiply', 'result': 6}`
  3. `{"tool": "divide", "arguments": {"a": 2, "b": 3}}` (unknown tool):
     - Expected: structured error dict (`error.code == 'unknown_tool'`), no tool executed
     - Actual: `{'ok': False, 'tool': 'divide', 'error': {'code': 'unknown_tool', 'message': "Tool 'divide' is not in allowlist ('add', 'multiply')"}}` (`execution_log == []`)
  4. `{"tool": "add", "arguments": {"a": "2", "b": 3}}` (string `a`):
     - Expected: structured error dict (`error.code == 'invalid_arguments'`), no tool executed
     - Actual: `{'ok': False, 'tool': 'add', 'error': {'code': 'invalid_arguments', 'message': "Arguments 'a' and 'b' must be finite numbers, got a='2', b=3"}}` (`execution_log == []`)
  5. Baseline (`dispatch_json_call_baseline`) vs. refactored (`dispatch_json_call` with extracted `validate_numeric_arguments`): identical outputs and execution logs across all 7 fixture inputs.

## Automated Check Output (`exit code 0`)

Command:
```bash
python3 -m unittest discover -s 2-Regression/1-Tools/applied-labs/r37-t006 -p "test_*.py" -v
```

Output:
```text
test_boundary_invalid_json_bool_and_missing_keys_return_structured_errors (test_example.TestTypedToolDispatch.test_boundary_invalid_json_bool_and_missing_keys_return_structured_errors) ... ok
test_deliberate_wrong_result_check (test_example.TestTypedToolDispatch.test_deliberate_wrong_result_check) ... ok
test_extracted_validation_and_baseline_equivalence_on_fixture (test_example.TestTypedToolDispatch.test_extracted_validation_and_baseline_equivalence_on_fixture) ... ok
test_failure_unknown_tool_and_string_argument_return_structured_errors_without_exec (test_example.TestTypedToolDispatch.test_failure_unknown_tool_and_string_argument_return_structured_errors_without_exec) ... ok
test_normal_add_and_multiply_dispatch (test_example.TestTypedToolDispatch.test_normal_add_and_multiply_dispatch) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Deliberate-Failure Check (`exit code 1`)

Command:
```bash
DELIBERATE_FAIL_R37_T006=1 python3 -m unittest discover -s 2-Regression/1-Tools/applied-labs/r37-t006 -p "test_*.py" -v
```

Output (`exit code 1`):
```text
test_boundary_invalid_json_bool_and_missing_keys_return_structured_errors (test_example.TestTypedToolDispatch.test_boundary_invalid_json_bool_and_missing_keys_return_structured_errors) ... ok
test_deliberate_wrong_result_check (test_example.TestTypedToolDispatch.test_deliberate_wrong_result_check) ... FAIL
test_extracted_validation_and_baseline_equivalence_on_fixture (test_example.TestTypedToolDispatch.test_extracted_validation_and_baseline_equivalence_on_fixture) ... ok
test_failure_unknown_tool_and_string_argument_return_structured_errors_without_exec (test_example.TestTypedToolDispatch.test_failure_unknown_tool_and_string_argument_return_structured_errors_without_exec) ... ok
test_normal_add_and_multiply_dispatch (test_example.TestTypedToolDispatch.test_normal_add_and_multiply_dispatch) ... ok

======================================================================
FAIL: test_deliberate_wrong_result_check (test_example.TestTypedToolDispatch.test_deliberate_wrong_result_check)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "2-Regression/1-Tools/applied-labs/r37-t006/test_example.py", line 99, in test_deliberate_wrong_result_check
    self.assertEqual(resp["result"], 99)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^
AssertionError: 5 != 99

----------------------------------------------------------------------
Ran 5 tests in 0.001s

FAILED (failures=1)
```
