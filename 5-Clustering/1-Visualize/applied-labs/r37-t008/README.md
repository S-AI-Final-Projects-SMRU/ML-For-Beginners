# R37-T008: Nearest-Centroid Assignment — Failure and Recovery Example

> **Simulation / Fixture Notice:** Uses Python 3 standard library (`dataclasses`, `math`) and small 2D local point fixtures only. Does **not** require scikit-learn, pandas, external datasets, or network access.

## Connection to `5-Clustering/1-Visualize` ("Introduction to clustering")
In `5-Clustering/1-Visualize/README.md`, centroid clustering groups points around centers by minimizing squared Euclidean distance. Before running full clustering over real data, pipelines must validate point dimensionality, enforce an explicit tie-breaking rule, reject malformed rows clearly, and recover cleanly on subsequent valid batches.

## Contract, Failure & Recovery Focus
- **Fixed centroids & tie rule:** Centroids `((0.0, 0.0), (4.0, 0.0))` with squared Euclidean distance and a **first-centroid tie rule** (`index 0` wins ties).
- **Exact contract:** Points `[(1, 0), (3, 0), (2, 0)]` map to `(0, 1, 0)` (`(2, 0)` has squared distance `4.0` to both centroids and breaks to `0`).
- **Failure & explanation:** Invalid-dimensional points (e.g., `(2,)` with length 1, or `(1, 0, 0)` with length 3) and missing/non-finite values (`(None, 0)`, `NaN`) raise `ValueError` with an index-specific explanation.
- **Recovery:** `run_batches_with_recovery` isolates rejected batches (`status="rejected"`, recording the error explanation) and cleanly assigns the next valid batch `[(1, 0), (3, 0), (2, 0)] -> (0, 1, 0)`.

## Where Simplifications Stop
- Multi-iteration Lloyd updates, K-Means++ initialization, Nigerian songs dataset loading, and seaborn scatter plots are intentionally omitted.

## Run & Verify
- Run example: `python3 5-Clustering/1-Visualize/applied-labs/r37-t008/example.py`
- Run unit tests: `python3 -m unittest discover -s 5-Clustering/1-Visualize/applied-labs/r37-t008 -p "test_*.py" -v`
