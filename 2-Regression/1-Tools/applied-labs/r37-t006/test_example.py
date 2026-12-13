"""Unit tests for R37-T006 local JSON tool-call dispatcher and refactor equivalence."""

import json
import os
import unittest

from example import (
    dispatch_json_call,
    dispatch_json_call_baseline,
    validate_numeric_arguments,
)


class TestTypedToolDispatch(unittest.TestCase):
    """Covers allowlist dispatch, structured errors, no-exec on failure, and baseline equivalence."""

    def test_normal_add_and_multiply_dispatch(self) -> None:
        add_log: list[str] = []
        add_resp = dispatch_json_call(
            json.dumps({"tool": "add", "arguments": {"a": 2, "b": 3}}),
            execution_log=add_log,
        )
        self.assertEqual(add_resp, {"ok": True, "tool": "add", "result": 5})
        self.assertEqual(add_log, ["add"])

        mul_log: list[str] = []
        mul_resp = dispatch_json_call(
            json.dumps({"tool": "multiply", "arguments": {"a": 2, "b": 3}}),
            execution_log=mul_log,
        )
        self.assertEqual(mul_resp, {"ok": True, "tool": "multiply", "result": 6})
        self.assertEqual(mul_log, ["multiply"])

    def test_failure_unknown_tool_and_string_argument_return_structured_errors_without_exec(self) -> None:
        exec_log: list[str] = []
        unknown_resp = dispatch_json_call(
            json.dumps({"tool": "divide", "arguments": {"a": 2, "b": 3}}),
            execution_log=exec_log,
        )
        self.assertFalse(unknown_resp["ok"])
        self.assertEqual(unknown_resp["tool"], "divide")
        self.assertEqual(unknown_resp["error"]["code"], "unknown_tool")
        self.assertEqual(exec_log, [])

        bad_arg_resp = dispatch_json_call(
            json.dumps({"tool": "add", "arguments": {"a": "2", "b": 3}}),
            execution_log=exec_log,
        )
        self.assertFalse(bad_arg_resp["ok"])
        self.assertEqual(bad_arg_resp["tool"], "add")
        self.assertEqual(bad_arg_resp["error"]["code"], "invalid_arguments")
        self.assertEqual(exec_log, [])

    def test_boundary_invalid_json_bool_and_missing_keys_return_structured_errors(self) -> None:
        exec_log: list[str] = []
        bad_json = dispatch_json_call("{not-json", execution_log=exec_log)
        self.assertEqual(bad_json["error"]["code"], "invalid_json")

        bool_arg = dispatch_json_call(
            json.dumps({"tool": "add", "arguments": {"a": True, "b": 3}}),
            execution_log=exec_log,
        )
        self.assertEqual(bool_arg["error"]["code"], "invalid_arguments")

        missing_key = dispatch_json_call(
            json.dumps({"tool": "multiply", "arguments": {"a": 2}}),
            execution_log=exec_log,
        )
        self.assertEqual(missing_key["error"]["code"], "invalid_arguments")
        self.assertEqual(exec_log, [])

    def test_extracted_validation_and_baseline_equivalence_on_fixture(self) -> None:
        pair, err = validate_numeric_arguments("add", {"a": 2, "b": 3})
        self.assertEqual(pair, (2, 3))
        self.assertIsNone(err)

        fixture = [
            json.dumps({"tool": "add", "arguments": {"a": 2, "b": 3}}),
            json.dumps({"tool": "multiply", "arguments": {"a": 2, "b": 3}}),
            json.dumps({"tool": "add", "arguments": {"a": -1.5, "b": 4.0}}),
            json.dumps({"tool": "unknown", "arguments": {"a": 1, "b": 2}}),
            json.dumps({"tool": "add", "arguments": {"a": "2", "b": 3}}),
            json.dumps({"tool": "multiply", "arguments": {"a": True, "b": 2}}),
            "{bad json",
        ]
        for payload in fixture:
            with self.subTest(payload=payload):
                base_log: list[str] = []
                ref_log: list[str] = []
                self.assertEqual(
                    dispatch_json_call_baseline(payload, execution_log=base_log),
                    dispatch_json_call(payload, execution_log=ref_log),
                )
                self.assertEqual(base_log, ref_log)

    def test_deliberate_wrong_result_check(self) -> None:
        resp = dispatch_json_call(json.dumps({"tool": "add", "arguments": {"a": 2, "b": 3}}))
        if os.environ.get("DELIBERATE_FAIL_R37_T006") == "1":
            self.assertEqual(resp["result"], 99)
        self.assertNotEqual(resp["result"], 99)
        with self.assertRaises(AssertionError):
            self.assertEqual(resp["result"], 99)


if __name__ == "__main__":
    unittest.main()
