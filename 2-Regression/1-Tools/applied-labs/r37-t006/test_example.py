"""Unit tests for R37-T006 typed tool dispatch."""

import unittest
from example import ToolName, ToolResponse, dispatch_tool


class TestTypedToolDispatch(unittest.TestCase):
    """Covers normal, boundary, and failure scenarios for typed tool dispatch."""

    def test_normal_dispatch_mean_range_and_mse(self) -> None:
        self.assertEqual(
            dispatch_tool("mean", [10.0, 20.0, 30.0]),
            ToolResponse(tool=ToolName.MEAN, result=20.0, sample_count=3),
        )
        self.assertEqual(
            dispatch_tool(ToolName.MIN_MAX_RANGE, [10.0, 20.0, 30.0]),
            ToolResponse(tool=ToolName.MIN_MAX_RANGE, result=20.0, sample_count=3),
        )
        mse_resp = dispatch_tool("mse", [2.0, 4.0, 6.0], [2.0, 5.0, 5.0])
        self.assertEqual(mse_resp.tool, ToolName.MSE)
        self.assertAlmostEqual(mse_resp.result, 2.0 / 3.0, places=9)
        self.assertEqual(mse_resp.sample_count, 3)

    def test_boundary_case_insensitive_string_and_single_element(self) -> None:
        resp = dispatch_tool("  MEAN ", [7.5])
        self.assertEqual(resp, ToolResponse(tool=ToolName.MEAN, result=7.5, sample_count=1))
        self.assertEqual(dispatch_tool("min_max_range", [4.0]).result, 0.0)

    def test_failure_unknown_tool_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            dispatch_tool("unknown_metric", [1.0, 2.0])

    def test_failure_missing_or_mismatched_reference_for_mse_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            dispatch_tool("mse", [1.0, 2.0])
        with self.assertRaises(ValueError):
            dispatch_tool("mse", [1.0, 2.0], [1.0])

    def test_failure_empty_or_non_finite_values_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            dispatch_tool("mean", [])
        with self.assertRaises(ValueError):
            dispatch_tool("mean", [1.0, float("nan")])


if __name__ == "__main__":
    unittest.main()
