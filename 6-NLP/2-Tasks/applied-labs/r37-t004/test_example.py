"""Unit tests for R37-T004 cosine-similarity lookup invariants and state trace."""

import math
import unittest

from example import (
    FIXTURE_VECTORS,
    cosine_lookup_with_trace,
    cosine_similarity,
)


class TestCosineLookupInvariantAndTrace(unittest.TestCase):
    """Tests invariants, ranking, state trace transitions, and invalid inputs."""

    def test_invariant_self_similarity_is_one_for_all_fixture_vectors(self) -> None:
        for vec_id, vec in FIXTURE_VECTORS.items():
            with self.subTest(vec_id=vec_id):
                self.assertAlmostEqual(cosine_similarity(vec, vec), 1.0, places=9)

    def test_invariant_symmetry_and_range_bounds(self) -> None:
        u = (0.8, 0.6, 0.0)
        v = (0.0, 1.0, 0.0)
        sim_uv = cosine_similarity(u, v)
        sim_vu = cosine_similarity(v, u)
        self.assertAlmostEqual(sim_uv, sim_vu, places=12)
        self.assertGreaterEqual(sim_uv, -1.0)
        self.assertLessEqual(sim_uv, 1.0)

    def test_normal_ranking_and_state_trace_progression(self) -> None:
        res = cosine_lookup_with_trace((1.0, 0.0, 0.0), FIXTURE_VECTORS)
        ids = [cid for cid, _ in res.ranked]
        scores = dict(res.ranked)
        self.assertEqual(ids, ["doc_nlp", "doc_related", "doc_ortho", "doc_opposite"])
        self.assertAlmostEqual(scores["doc_nlp"], 1.0, places=9)
        self.assertAlmostEqual(scores["doc_related"], 0.8, places=9)
        self.assertAlmostEqual(scores["doc_ortho"], 0.0, places=9)
        self.assertAlmostEqual(scores["doc_opposite"], -1.0, places=9)
        self.assertEqual(len(res.trace), 4)
        self.assertEqual(res.trace[0].best_id_so_far, "doc_nlp")
        self.assertEqual(res.trace[-1].best_id_so_far, "doc_nlp")

    def test_boundary_tie_breaking_uses_ascending_candidate_id(self) -> None:
        tied = {"vec_b": (0.0, 1.0), "vec_a": (1.0, 0.0)}
        res = cosine_lookup_with_trace((1.0, 1.0), tied)
        self.assertEqual([cid for cid, _ in res.ranked], ["vec_a", "vec_b"])
        self.assertTrue(math.isclose(res.ranked[0][1], res.ranked[1][1], rel_tol=1e-9))

    def test_failure_zero_norm_vector_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            cosine_similarity((0.0, 0.0, 0.0), (1.0, 0.0, 0.0))
        with self.assertRaises(ValueError):
            cosine_lookup_with_trace((0.0, 0.0, 0.0), FIXTURE_VECTORS)

    def test_failure_dimension_mismatch_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            cosine_similarity((1.0, 0.0), (1.0, 0.0, 0.0))


if __name__ == "__main__":
    unittest.main()
