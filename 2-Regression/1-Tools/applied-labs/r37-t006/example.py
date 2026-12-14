"""Local JSON tool-call dispatcher with explicit allowlist and numeric validation.

Simulation / fixture notice: This is a bounded local contract fixture using the
Python 3 standard library only (`json`, `math`, `typing`). It is NOT a full MCP
transport, network server, or scikit-learn runtime.

Contract:
    - Allowlisted tools: ``add(a, b)`` and ``multiply(a, b)``.
    - Arguments ``a`` and ``b`` must be finite numbers (``int`` or ``float``,
      excluding ``bool`` and strings).
    - Unknown tools, malformed JSON, or invalid arguments return structured
      error dicts (``{"ok": False, "tool": ..., "error": {"code": ..., "message": ...}}``)
      instead of raising exceptions.
    - A failed call never executes any tool handler.
"""

from __future__ import annotations

import json
import math
from typing import Any, Callable

ALLOWLIST: tuple[str, ...] = ("add", "multiply")


def _tool_add(a: int | float, b: int | float) -> int | float:
    return a + b


def _tool_multiply(a: int | float, b: int | float) -> int | float:
    return a * b


TOOL_HANDLERS: dict[str, Callable[[int | float, int | float], int | float]] = {
    "add": _tool_add,
    "multiply": _tool_multiply,
}


def _is_valid_number(value: Any) -> bool:
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(float(value))


def _error_response(tool: str | None, code: str, message: str) -> dict[str, Any]:
    return {
        "ok": False,
        "tool": tool,
        "error": {"code": code, "message": message},
    }


def dispatch_json_call_baseline(
    raw_call: str,
    execution_log: list[str] | None = None,
) -> dict[str, Any]:
    """Correct monolithic baseline JSON tool-call dispatcher before refactoring."""
    if not isinstance(raw_call, str):
        return _error_response(None, "invalid_payload", "Tool call payload must be a JSON string")

    try:
        parsed = json.loads(raw_call)
    except json.JSONDecodeError as exc:
        return _error_response(None, "invalid_json", f"Malformed JSON payload: {exc.msg}")

    if not isinstance(parsed, dict):
        return _error_response(None, "invalid_payload", "JSON payload must decode to an object")

    tool = parsed.get("tool")
    if not isinstance(tool, str) or not tool:
        return _error_response(None, "invalid_tool", "Field 'tool' must be a non-empty string")
    if tool not in ALLOWLIST:
        return _error_response(tool, "unknown_tool", f"Tool {tool!r} is not in allowlist {ALLOWLIST}")

    args = parsed.get("arguments")
    if not isinstance(args, dict):
        return _error_response(tool, "invalid_arguments", "Field 'arguments' must be a JSON object")
    if set(args.keys()) != {"a", "b"}:
        return _error_response(
            tool,
            "invalid_arguments",
            "Field 'arguments' must contain exact keys 'a' and 'b'",
        )

    a, b = args["a"], args["b"]
    if not _is_valid_number(a) or not _is_valid_number(b):
        return _error_response(
            tool,
            "invalid_arguments",
            f"Arguments 'a' and 'b' must be finite numbers, got a={a!r}, b={b!r}",
        )

    if execution_log is not None:
        execution_log.append(tool)
    result = a + b if tool == "add" else a * b
    return {"ok": True, "tool": tool, "result": result}


def validate_numeric_arguments(
    tool: str,
    args: Any,
) -> tuple[tuple[int | float, int | float] | None, dict[str, Any] | None]:
    """Extracted responsibility: validate numeric 'a' and 'b' arguments for a tool call."""
    if not isinstance(args, dict):
        return None, _error_response(tool, "invalid_arguments", "Field 'arguments' must be a JSON object")
    if set(args.keys()) != {"a", "b"}:
        return None, _error_response(
            tool,
            "invalid_arguments",
            "Field 'arguments' must contain exact keys 'a' and 'b'",
        )
    a, b = args["a"], args["b"]
    if not _is_valid_number(a) or not _is_valid_number(b):
        return None, _error_response(
            tool,
            "invalid_arguments",
            f"Arguments 'a' and 'b' must be finite numbers, got a={a!r}, b={b!r}",
        )
    return (a, b), None


def dispatch_json_call(
    raw_call: str,
    execution_log: list[str] | None = None,
) -> dict[str, Any]:
    """Refactored local JSON tool-call dispatcher using extracted argument validation."""
    if not isinstance(raw_call, str):
        return _error_response(None, "invalid_payload", "Tool call payload must be a JSON string")

    try:
        parsed = json.loads(raw_call)
    except json.JSONDecodeError as exc:
        return _error_response(None, "invalid_json", f"Malformed JSON payload: {exc.msg}")

    if not isinstance(parsed, dict):
        return _error_response(None, "invalid_payload", "JSON payload must decode to an object")

    tool = parsed.get("tool")
    if not isinstance(tool, str) or not tool:
        return _error_response(None, "invalid_tool", "Field 'tool' must be a non-empty string")
    if tool not in TOOL_HANDLERS:
        return _error_response(tool, "unknown_tool", f"Tool {tool!r} is not in allowlist {ALLOWLIST}")

    validated, error = validate_numeric_arguments(tool, parsed.get("arguments"))
    if error is not None or validated is None:
        return error  # type: ignore[return-value]

    a, b = validated
    if execution_log is not None:
        execution_log.append(tool)
    return {"ok": True, "tool": tool, "result": TOOL_HANDLERS[tool](a, b)}


if __name__ == "__main__":
    fixtures = [
        json.dumps({"tool": "add", "arguments": {"a": 2, "b": 3}}),
        json.dumps({"tool": "multiply", "arguments": {"a": 2, "b": 3}}),
        json.dumps({"tool": "divide", "arguments": {"a": 2, "b": 3}}),
        json.dumps({"tool": "add", "arguments": {"a": "2", "b": 3}}),
    ]
    for payload in fixtures:
        print("INPUT:", payload)
        print("OUTPUT:", dispatch_json_call(payload))
