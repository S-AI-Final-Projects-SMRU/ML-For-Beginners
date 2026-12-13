"""Unit tests for R37-T008 nearest-centroid failure and recovery example."""

import unittest
from example import assign_nearest_centroids


class TestNearestCentroidAssignment(unittest.TestCase):
    """Covers normal, boundary, failure, and recovery scenarios."""

    def test_normal_well_separated_centroids_no_recovery_needed(self) -> None:
        pts = [(0.0, 0.0), (1.0, 1.0), (10.0, 10.0), (11.0, 11.0)]
        ctrs = [(0.5, 0.5), (10.5, 10.5)]
        res = assign_nearest_centroids(pts, ctrs, recover_empty=True)
        self.assertEqual(res.assignments, (0, 0, 1, 1))
        self.assertEqual(res.cluster_sizes, (2, 2))
        self.assertEqual(res.empty_cluster_indices, ())
        self.assertFalse(res.recovery_applied)

    def test_failure_mode_starved_centroid_raises_when_recovery_disabled(self) -> None:
        pts = [(0.0, 0.0), (0.0, 2.0), (10.0, 10.0), (10.0, 12.0)]
        bad_ctrs = [(0.0, 1.0), (999.0, 999.0)]
        with self.assertRaises(RuntimeError):
            assign_nearest_centroids(pts, bad_ctrs, recover_empty=False)

    def test_recovery_mode_restarts_empty_centroid_onto_farthest_point(self) -> None:
        pts = [(0.0, 0.0), (0.0, 2.0), (10.0, 10.0), (10.0, 12.0)]
        bad_ctrs = [(0.0, 1.0), (999.0, 999.0)]
        res = assign_nearest_centroids(pts, bad_ctrs, recover_empty=True)
        self.assertTrue(res.recovery_applied)
        self.assertEqual(res.empty_cluster_indices, (1,))
        self.assertEqual(res.recovered_centroids[1], (10.0, 12.0))
        self.assertEqual(res.assignments, (0, 0, 1, 1))
        self.assertEqual(res.cluster_sizes, (2, 2))

    def test_boundary_equidistant_tie_breaks_to_lowest_centroid_index(self) -> None:
        pts = [(5.0, 0.0), (10.0, 0.0)]
        ctrs = [(0.0, 0.0), (10.0, 0.0)]
        res = assign_nearest_centroids(pts, ctrs, recover_empty=False)
        self.assertEqual(res.assignments, (0, 1))

    def test_failure_invalid_inputs_raise_value_error(self) -> None:
        with self.assertRaises(ValueError):
            assign_nearest_centroids([], [(0.0, 0.0)])
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(0.0, 0.0)], [(0.0, 0.0), (1.0, 1.0)])
        with self.assertRaises(ValueError):
            assign_nearest_centroids([(0.0, float("nan"))], [(0.0, 0.0)])


if __name__ == "__main__":
    unittest.main()
