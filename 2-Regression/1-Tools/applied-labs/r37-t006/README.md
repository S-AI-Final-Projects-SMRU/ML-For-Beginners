# R37-T006: Typed Tool Dispatch — Refactor the Teaching Example

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`json`, `math`, `typing`) and local JSON string fixtures only. This is a **local contract fixture**, **not** a full MCP transport implementation, network server, or scikit-learn runtime.

## Connection to `2-Regression/1-Tools` ("Get started with Python and Scikit-learn for regression models")
In `2-Regression/1-Tools/README.md`, learners configure Python tooling and structured function calls. This lab demonstrates safe local JSON tool dispatch with an explicit allowlist (`add`, `multiply`), numeric argument validation, and structured error envelopes, refactored cleanly from a working baseline (`dispatch_json_call_baseline`) by extracting `validate_numeric_arguments` while preserving identical outputs.

## Contract & Refactoring Focus
- **Allowlisted tools:** `add(a, b)` -> `{"ok": True, "tool": "add", "result": 5}` for `(2, 3)`; `multiply(a, b)` -> `{"ok": True, "tool": "multiply", "result": 6}` for `(2, 3)`.
- **Structured errors (no exceptions raised):** Unknown tools (`"divide"`) and non-numeric arguments (e.g., `"a": "2"`, booleans, missing keys, malformed JSON) return `{"ok": False, "tool": ..., "error": {"code": ..., "message": ...}}`.
- **No side effects on failure:** Failed calls never execute any tool handler (`execution_log` stays empty).
- **Extracted responsibility & equivalence:** `validate_numeric_arguments` is extracted from `dispatch_json_call_baseline` into `dispatch_json_call`, and tests verify exact before/after equivalence across the full fixture.

## Where Simplifications Stop
- Full MCP JSON-RPC transport, stdio/HTTP framing, scikit-learn `LinearRegression`, and diabetes dataset plotting are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/1-Tools/applied-labs/r37-t006/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/1-Tools/applied-labs/r37-t006 -p "test_*.py" -v`
- Trigger deliberate wrong-result failure (`exit code 1`): `DELIBERATE_FAIL_R37_T006=1 python3 -m unittest discover -s 2-Regression/1-Tools/applied-labs/r37-t006 -p "test_*.py" -v`
