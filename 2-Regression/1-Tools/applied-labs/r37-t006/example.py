"""Typed tool dispatch refactoring the 2-Regression/1-Tools teaching example.

Simulation / fixture notice: Uses Python 3 standard library only and deterministic
local numeric fixtures. Does not require scikit-learn, Jupyter, datasets, or network access.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Mapping, Sequence


class ToolName(str, Enum):
    """Supported regression tool identifiers for typed dispatch."""

    MEAN = "mean"
    MIN_MAX_RANGE = "min_max_range"
    MSE = "mse"


@dataclass(frozen=True)
class ToolRequest:
    """Typed request payload for regression helper tool dispatch."""

    tool: ToolName
    values: tuple[float, ...]
    reference: tuple[float, ...] | None = None


@dataclass(frozen=True)
class ToolResponse:
    """Typed deterministic response emitted by a dispatched tool."""

    tool: ToolName
    result: float
    sample_count: int


def _validate_numeric_tuple(seq: Sequence[float], field_name: str) -> tuple[float, ...]:
    if isinstance(seq, (str, bytes)) or not isinstance(seq, Sequence):
        raise TypeError(f"{field_name} must be a numeric sequence")
    if len(seq) == 0:
        raise ValueError(f"{field_name} must not be empty")
    cleaned: list[float] = []
    for idx, val in enumerate(seq):
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(float(val)):
            raise ValueError(f"Non-finite or invalid numeric value in {field_name}[{idx}]: {val!r}")
        cleaned.append(float(val))
    return tuple(cleaned)


def _handle_mean(req: ToolRequest) -> ToolResponse:
    vals = _validate_numeric_tuple(req.values, "values")
    return ToolResponse(tool=ToolName.MEAN, result=sum(vals) / len(vals), sample_count=len(vals))


def _handle_min_max_range(req: ToolRequest) -> ToolResponse:
    vals = _validate_numeric_tuple(req.values, "values")
    return ToolResponse(tool=ToolName.MIN_MAX_RANGE, result=max(vals) - min(vals), sample_count=len(vals))


def _handle_mse(req: ToolRequest) -> ToolResponse:
    vals = _validate_numeric_tuple(req.values, "values")
    if req.reference is None:
        raise ValueError("reference is required for 'mse' tool dispatch")
    refs = _validate_numeric_tuple(req.reference, "reference")
    if len(vals) != len(refs):
        raise ValueError(f"Length mismatch: len(values)={len(vals)} != len(reference)={len(refs)}")
    mse = sum((a - b) ** 2 for a, b in zip(vals, refs)) / len(vals)
    return ToolResponse(tool=ToolName.MSE, result=mse, sample_count=len(vals))


TOOL_REGISTRY: Mapping[ToolName, Callable[[ToolRequest], ToolResponse]] = {
    ToolName.MEAN: _handle_mean,
    ToolName.MIN_MAX_RANGE: _handle_min_max_range,
    ToolName.MSE: _handle_mse,
}


def dispatch_tool(
    tool_name: ToolName | str,
    values: Sequence[float],
    reference: Sequence[float] | None = None,
) -> ToolResponse:
    """Parse tool identifier into ToolName and dispatch to its typed handler."""
    if isinstance(tool_name, ToolName):
        resolved = tool_name
    elif isinstance(tool_name, str):
        try:
            resolved = ToolName(tool_name.strip().lower())
        except ValueError as exc:
            raise ValueError(f"Unknown tool name: {tool_name!r}") from exc
    else:
        raise TypeError(f"tool_name must be ToolName or str, got {type(tool_name).__name__}")

    vals = _validate_numeric_tuple(values, "values")
    refs = None if reference is None else _validate_numeric_tuple(reference, "reference")
    return TOOL_REGISTRY[resolved](ToolRequest(tool=resolved, values=vals, reference=refs))


if __name__ == "__main__":
    print("MEAN:", dispatch_tool("mean", [10.0, 20.0, 30.0]))
    print("RANGE:", dispatch_tool("min_max_range", [10.0, 20.0, 30.0]))
    print("MSE:", dispatch_tool("mse", [2.0, 4.0, 6.0], [2.0, 5.0, 5.0]))
