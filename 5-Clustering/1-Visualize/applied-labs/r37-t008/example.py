"""Nearest-centroid assignment failure and recovery example.

Simulation / fixture notice: Uses Python 3 standard library only and small 2D
local point fixtures inspired by 5-Clustering/1-Visualize. Does not require
scikit-learn, pandas, external datasets, or network access.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

Point2D = tuple[float, float]


@dataclass(frozen=True)
class AssignmentResult:
    """Result of assigning 2D points to nearest centroids with recovery diagnostics."""

    assignments: tuple[int, ...]
    cluster_sizes: tuple[int, ...]
    recovered_centroids: tuple[Point2D, ...]
    empty_cluster_indices: tuple[int, ...]
    recovery_applied: bool


def _validate_points(points: Sequence[Sequence[float]], name: str) -> tuple[Point2D, ...]:
    if isinstance(points, (str, bytes)) or not isinstance(points, Sequence):
        raise TypeError(f"{name} must be a sequence of 2D coordinates")
    if len(points) == 0:
        raise ValueError(f"{name} must not be empty")
    cleaned: list[Point2D] = []
    for idx, pt in enumerate(points):
        if isinstance(pt, (str, bytes)) or not isinstance(pt, Sequence) or len(pt) != 2:
            raise ValueError(f"Point at {name}[{idx}] must have length 2: {pt!r}")
        x, y = pt[0], pt[1]
        if (
            isinstance(x, bool) or isinstance(y, bool)
            or not isinstance(x, (int, float)) or not isinstance(y, (int, float))
            or not math.isfinite(float(x)) or not math.isfinite(float(y))
        ):
            raise ValueError(f"Non-finite coordinate at {name}[{idx}]: {pt!r}")
        cleaned.append((float(x), float(y)))
    return tuple(cleaned)


def _sq_dist(a: Point2D, b: Point2D) -> float:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


def _assign_raw(points: tuple[Point2D, ...], centroids: tuple[Point2D, ...]) -> list[int]:
    labels: list[int] = []
    for pt in points:
        best_idx = 0
        best_dist = _sq_dist(pt, centroids[0])
        for c_idx in range(1, len(centroids)):
            dist = _sq_dist(pt, centroids[c_idx])
            if dist < best_dist:
                best_dist = dist
                best_idx = c_idx
        labels.append(best_idx)
    return labels


def assign_nearest_centroids(
    points: Sequence[Sequence[float]],
    centroids: Sequence[Sequence[float]],
    recover_empty: bool = True,
) -> AssignmentResult:
    """Assign points to nearest centroids and optionally recover empty/starved clusters."""
    pts = _validate_points(points, "points")
    ctrs = list(_validate_points(centroids, "centroids"))
    if len(ctrs) > len(pts):
        raise ValueError(f"Cannot assign {len(pts)} points across {len(ctrs)} centroids")

    labels = _assign_raw(pts, tuple(ctrs))
    counts = [labels.count(i) for i in range(len(ctrs))]
    empty_indices = tuple(i for i, c in enumerate(counts) if c == 0)

    if empty_indices and not recover_empty:
        raise RuntimeError(f"Empty cluster failure at centroid indices: {empty_indices}")

    recovery_applied = False
    if empty_indices and recover_empty:
        recovery_applied = True
        used_point_indices: set[int] = set()
        for empty_idx in empty_indices:
            farthest_pt_idx = max(
                (i for i in range(len(pts)) if i not in used_point_indices),
                key=lambda i: (_sq_dist(pts[i], ctrs[labels[i]]), -i),
            )
            used_point_indices.add(farthest_pt_idx)
            ctrs[empty_idx] = pts[farthest_pt_idx]
        labels = _assign_raw(pts, tuple(ctrs))
        counts = [labels.count(i) for i in range(len(ctrs))]

    return AssignmentResult(
        assignments=tuple(labels),
        cluster_sizes=tuple(counts),
        recovered_centroids=tuple(ctrs),
        empty_cluster_indices=empty_indices,
        recovery_applied=recovery_applied,
    )


if __name__ == "__main__":
    sample_points = [(0.0, 0.0), (0.0, 2.0), (10.0, 10.0), (10.0, 12.0)]
    bad_centroids = [(0.0, 1.0), (999.0, 999.0)]
    recovered = assign_nearest_centroids(sample_points, bad_centroids, recover_empty=True)
    print("RECOVERED:", recovered)
