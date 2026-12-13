"""Nearest-centroid 2D assignment with squared Euclidean distance and failure recovery.

Simulation / fixture notice: Uses Python 3 standard library only and small 2D
local point fixtures inspired by 5-Clustering/1-Visualize. Does not require
scikit-learn, pandas, external datasets, or network access.

Tie-breaking rule:
    When a 2D point is equidistant (equal squared Euclidean distance) to both
    fixed centroids, the point is assigned to the first centroid (index ``0``).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

Point2D = tuple[float, float]
DEFAULT_CENTROIDS: tuple[Point2D, Point2D] = ((0.0, 0.0), (4.0, 0.0))


@dataclass(frozen=True)
class PointAssignment:
    """Per-point squared Euclidean distances and chosen centroid index."""

    point: Point2D
    squared_distances: tuple[float, float]
    centroid_index: int
    tie_broken_to_first: bool


@dataclass(frozen=True)
class AssignmentResult:
    """Result of assigning 2D points to two fixed centroids."""

    centroids: tuple[Point2D, Point2D]
    assignments: tuple[int, ...]
    details: tuple[PointAssignment, ...]


@dataclass(frozen=True)
class BatchRecoveryRecord:
    """Outcome of processing one input batch, capturing errors and recovery."""

    batch_name: str
    status: str
    assignments: tuple[int, ...] | None
    error_message: str | None


def _validate_2d_points(points: Sequence[Sequence[float]], name: str) -> tuple[Point2D, ...]:
    if isinstance(points, (str, bytes)) or not isinstance(points, Sequence):
        raise TypeError(f"{name} must be a sequence of 2D coordinates")
    if len(points) == 0:
        raise ValueError(f"{name} must not be empty")
    cleaned: list[Point2D] = []
    for idx, pt in enumerate(points):
        if isinstance(pt, (str, bytes)) or not isinstance(pt, Sequence) or len(pt) != 2:
            raise ValueError(
                f"Invalid point at {name}[{idx}]: expected 2D coordinates (length 2), got {pt!r}"
            )
        x, y = pt[0], pt[1]
        if (
            isinstance(x, bool)
            or isinstance(y, bool)
            or not isinstance(x, (int, float))
            or not isinstance(y, (int, float))
            or not math.isfinite(float(x))
            or not math.isfinite(float(y))
        ):
            raise ValueError(
                f"Invalid or missing coordinate at {name}[{idx}]: expected finite numbers, got {pt!r}"
            )
        cleaned.append((float(x), float(y)))
    return tuple(cleaned)


def squared_euclidean_distance(a: Point2D, b: Point2D) -> float:
    """Return squared Euclidean distance between two 2D points."""
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def assign_nearest_centroids(
    points: Sequence[Sequence[float]],
    centroids: Sequence[Sequence[float]] = DEFAULT_CENTROIDS,
) -> AssignmentResult:
    """Assign 2D points to two fixed centroids using squared Euclidean distance.

    Uses the declared first-centroid tie rule: ties assign to centroid index ``0``.
    Rejects empty sequences, wrong centroid count (!= 2), non-2D points, and
    non-finite/missing coordinates with ``ValueError``.
    """
    pts = _validate_2d_points(points, "points")
    ctrs = _validate_2d_points(centroids, "centroids")
    if len(ctrs) != 2:
        raise ValueError(f"Expected exactly 2 fixed centroids, got {len(ctrs)}")

    c0, c1 = ctrs[0], ctrs[1]
    labels: list[int] = []
    details: list[PointAssignment] = []
    for pt in pts:
        d0 = squared_euclidean_distance(pt, c0)
        d1 = squared_euclidean_distance(pt, c1)
        tie = math.isclose(d0, d1, rel_tol=1e-12, abs_tol=1e-12)
        # First-centroid tie rule: assign index 0 unless centroid 1 is strictly closer.
        chosen = 0 if (tie or d0 < d1) else 1
        labels.append(chosen)
        details.append(
            PointAssignment(
                point=pt,
                squared_distances=(d0, d1),
                centroid_index=chosen,
                tie_broken_to_first=tie,
            )
        )

    return AssignmentResult(
        centroids=(c0, c1),
        assignments=tuple(labels),
        details=tuple(details),
    )


def run_batches_with_recovery(
    batches: Sequence[tuple[str, Sequence[Sequence[float]]]],
    centroids: Sequence[Sequence[float]] = DEFAULT_CENTROIDS,
) -> list[BatchRecoveryRecord]:
    """Process batches sequentially: record validation errors and recover on the next valid batch."""
    records: list[BatchRecoveryRecord] = []
    for batch_name, batch_points in batches:
        try:
            res = assign_nearest_centroids(batch_points, centroids=centroids)
            records.append(
                BatchRecoveryRecord(
                    batch_name=batch_name,
                    status="assigned",
                    assignments=res.assignments,
                    error_message=None,
                )
            )
        except (ValueError, TypeError) as exc:
            records.append(
                BatchRecoveryRecord(
                    batch_name=batch_name,
                    status="rejected",
                    assignments=None,
                    error_message=str(exc),
                )
            )
    return records


if __name__ == "__main__":
    contract_res = assign_nearest_centroids([(1, 0), (3, 0), (2, 0)], DEFAULT_CENTROIDS)
    print("CONTRACT [(1,0),(3,0),(2,0)] ->", contract_res.assignments)

    batch_log = run_batches_with_recovery(
        [
            ("invalid-1d-point", [(1, 0), (2,)]),
            ("missing-coordinate", [(1, 0), (None, 0)]),  # type: ignore[list-item]
            ("recovered-valid-batch", [(1, 0), (3, 0), (2, 0)]),
        ],
        centroids=DEFAULT_CENTROIDS,
    )
    for rec in batch_log:
        print("BATCH:", rec)
