# R37-T009: Security-Scenario Rubric Evaluation Experiment

## Scope & Simulation Boundaries
Local simulation extending `1-Introduction/2-history-of-ML/README.md` using pure Python standard-library rules across three fictional historical ML security scenarios (`asset`, `threat`, `control`, `residual_risk`). No model downloads, GPUs, or external services are used, and no real-world model accuracy claims are made. Human review remains required beyond structural rubric checks.

## Invocation
```bash
python3 1-Introduction/2-history-of-ML/applied-labs/r37-t009/example.py
python3 -m unittest discover -s 1-Introduction/2-history-of-ML/applied-labs/r37-t009 -p "test_*.py"
```

## Expected Output
- Complete scenarios evaluate to `PASS`.
- Missing `asset` evaluates to `FAIL`.
- Control unrelated to `threat` evaluates to `REVIEW`.
- Three controlled batch configurations (`n=2`, `n=4`, `n=6`) report decision-agreement rates.
