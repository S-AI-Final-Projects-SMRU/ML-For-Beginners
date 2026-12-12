# R37-T006: Typed Tool Dispatch — Refactor the Teaching Example

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`enum`, `dataclasses`, `math`) and small in-memory numeric fixtures only. Does **not** require scikit-learn, Jupyter notebooks, external datasets, or network access.

## Connection to `2-Regression/1-Tools` ("Introduction to Regression")
In `2-Regression/1-Tools/README.md`, beginners are introduced to the Python regression toolchain and exploratory helpers. This lab refactors ad-hoc untyped tool branching into an explicit `ToolName` enum, frozen `ToolRequest` / `ToolResponse` dataclasses, and a validated `TOOL_REGISTRY` dispatch table.

## Scenarios Covered
- **Normal:** Dispatches `"mean"` (`20.0`), `ToolName.MIN_MAX_RANGE` (`20.0`), and `"mse"` (`0.666667`) into typed `ToolResponse` objects.
- **Boundary:** Case/whitespace normalization (`"  MEAN "`) and single-element inputs (`[7.5]`, `[4.0]`).
- **Failure:** Unknown tool names, missing/mismatched `reference` for `"mse"`, empty sequences, and `NaN`/`inf` inputs raise `ValueError`.

## Where Simplifications Stop
- Full scikit-learn `LinearRegression` training, diabetes dataset loading, matplotlib plotting, and CLI argument parsing are intentionally omitted.

## Run & Verify
- Run example: `python3 2-Regression/1-Tools/applied-labs/r37-t006/example.py`
- Run unit tests: `python3 -m unittest discover -s 2-Regression/1-Tools/applied-labs/r37-t006 -p "test_*.py" -v`
