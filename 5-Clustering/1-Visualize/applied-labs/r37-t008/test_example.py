"""Unit tests for R37-T008 nearest-centroid 2D assignment and recovery example."""

import os
import unittest

from example import (
    DEFAULT_CENTROIDS,
    assign_nearest_centroids,
    run_batches_with_recovery,
)


class TestNearestCentroidAssignment(unittest.TestCase):
    """Covers exact contract, tie-breaking, invalid dimension rejection, and recovery."""

    def test_exact_contract_centroids_and_first_centroid_tie_rule(self) -> None:
        res = assign_nearest_centroids([(1, 0), (3, 0), (2, 0)], [(0, 0), (4, 0)])
        self.assertEqual(res.assignments, (0, 1, 0))
        self.assertEqual(res.details[0].squared_distances, (1.0, 9.0))
        self.assertEqual(res.details[1].squared_distances, (9.0, 1.0))
        self.assertEqual(res.details[2].squared_distances, (4.0, 4.0))
        self.assertTrue(res.details[2].tie_broken_to_first)

    def test_failure_invalid_dimensional_and_missing_data_rejected(self) -> None:
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(1, 0), (2,)], DEFAULT_CENTROIDS)
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(1, 0, 0)], DEFAULT_CENTROIDS)
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(None, 0.0)], DEFAULT_CENTROIDS)  # type: ignore[list-item]
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(0.0, float("nan"))], DEFAULT_CENTROIDS)

    def test_failure_and_recovery_on_next_valid_input(self) -> None:
        records = run_batches_with_recovery(
            [
                ("bad-1d", [(1, 0), (2,)]),
                ("bad-none", [(1, 0), (None, 0)]),  # type: ignore[list-item]
                ("valid-next", [(1, 0), (3, 0), (2, 0)]),
            ],
            centroids=[(0, 0), (4, 0)],
        )
        self.assertEqual(records[0].status, "rejected")
        self.assertIn("expected 2D coordinates (length 2)", records[0].error_message or "")
        self.assertEqual(records[1].status, "rejected")
        self.assertIn("Invalid or missing coordinate", records[1].error_message or "")
        self.assertEqual(records[2].status, "assigned")
        self.assertEqual(records[2].assignments, (0, 1, 0))

    def test_boundary_wrong_centroid_count_or_empty_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            assign_nearest_centroids([], DEFAULT_CENTROIDS)
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(1, 0)], [(0, 0)])

    def test_deliberate_wrong_result_check(self) -> None:
        res = assign_nearest_centroids([(1, 0), (3, 0), (2, 0)], [(0, 0), (4, 0)])
        if os.environ.get("DELIBERATE_FAIL_R37_T008") == "1":
            self.assertEqual(res.assignments, (1, 0, 1))
        self.assertNotEqual(res.assignments, (1, 0, 1))


if __name__ == "__main__":
    unittest.main()
