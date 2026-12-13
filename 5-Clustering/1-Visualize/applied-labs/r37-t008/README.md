# R37-T008: Nearest-Centroid Assignment — Failure and Recovery Example

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`dataclasses`, `math`) and small 2D point fixtures only. Does **not** require scikit-learn, pandas, external datasets, or network access.

## Connection to `5-Clustering/1-Visualize` ("Introduction to Clustering")
In `5-Clustering/1-Visualize/README.md`, data points are grouped around cluster centers before running K-Means. Poorly initialized centroids can fall far outside the data distribution and receive zero assigned points ("empty-cluster starvation"). This lab demonstrates both the failure (`RuntimeError` when `recover_empty=False`) and deterministic recovery (re-seeding the empty centroid onto the farthest assigned point and reassigning).

## Scenarios Covered
- **Normal:** Well-separated clusters `[(0.5, 0.5), (10.5, 10.5)]` assign 4 points cleanly (`(0, 0, 1, 1)`).
- **Failure & Recovery:** Outlier centroid `(999.0, 999.0)` triggers `RuntimeError` when `recover_empty=False`, and recovers onto `(10.0, 12.0)` to produce balanced `(2, 2)` clusters when `recover_empty=True`.
- **Boundary & Validation:** Equidistant points deterministically pick the lowest centroid index; empty inputs, `k > n`, and `NaN`/`inf` raise `ValueError`.

## Where Simplifications Stop
- Multi-iteration Lloyd convergence loops, K-Means++ initialization, Nigerian songs dataset loading, and seaborn scatter plots are intentionally omitted.

## Run & Verify
- Run example: `python3 5-Clustering/1-Visualize/applied-labs/r37-t008/example.py`
- Run unit tests: `python3 -m unittest discover -s 5-Clustering/1-Visualize/applied-labs/r37-t008 -p "test_*.py" -v`
