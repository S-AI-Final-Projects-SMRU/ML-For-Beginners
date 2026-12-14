"""Unit tests for R37-T004 cosine-similarity lookup invariants and state trace."""

import math
import unittest

from example import (
    FIXTURE_VECTORS,
    UNDEFINED_SIMILARITY,
    cosine_lookup_with_trace,
    cosine_similarity,
)


class TestCosineLookupInvariantAndTrace(unittest.TestCase):
    """Tests contract vectors, zero-vector sentinel, trace invariants, and invalid inputs."""

    def test_contract_unit_vectors_and_zero_vector_sentinel(self) -> None:
        self.assertEqual(cosine_similarity([1, 0], [1, 0]), 1.0)
        self.assertEqual(cosine_similarity([1, 0], [0, 1]), 0.0)
        self.assertIs(cosine_similarity([0, 0], [1, 0]), UNDEFINED_SIMILARITY)
        self.assertIs(cosine_similarity([1, 0], [0, 0]), None)

    def test_invariant_self_similarity_and_symmetry(self) -> None:
        for vec_id, vec in FIXTURE_VECTORS.items():
            with self.subTest(vec_id=vec_id):
                self.assertAlmostEqual(cosine_similarity(vec, vec), 1.0, places=9)

        u = (0.8, 0.6, 0.0)
        v = (0.0, 1.0, 0.0)
        sim_uv = cosine_similarity(u, v)
        sim_vu = cosine_similarity(v, u)
        self.assertIsNotNone(sim_uv)
        self.assertAlmostEqual(sim_uv, sim_vu, places=12)
        self.assertGreaterEqual(sim_uv, -1.0)
        self.assertLessEqual(sim_uv, 1.0)

    def test_invariant_linking_trace_to_ranked_output(self) -> None:
        res = cosine_lookup_with_trace((1.0, 0.0, 0.0), FIXTURE_VECTORS)
        self.assertEqual(len(res.trace), len(res.ranked))

        ranked_scores = dict(res.ranked)
        running_best_id = None
        running_best_score = None
        for step in res.trace:
            self.assertEqual(step.similarity, ranked_scores[step.candidate_id])
            if step.similarity is not None and (
                running_best_score is None or step.similarity > running_best_score
            ):
                running_best_score = step.similarity
                running_best_id = step.candidate_id
            self.assertEqual(step.best_id_so_far, running_best_id)
            self.assertEqual(step.best_score_so_far, running_best_score)

        final_step = res.trace[-1]
        self.assertEqual((final_step.best_id_so_far, final_step.best_score_so_far), res.ranked[0])

    def test_boundary_zero_vector_lookup_and_tie_breaking(self) -> None:
        zero_query_res = cosine_lookup_with_trace((0.0, 0.0, 0.0), FIXTURE_VECTORS)
        self.assertTrue(all(score is None for _, score in zero_query_res.ranked))
        self.assertIsNone(zero_query_res.trace[-1].best_id_so_far)
        self.assertIsNone(zero_query_res.trace[-1].best_score_so_far)

        tied = {"vec_b": (0.0, 1.0), "vec_a": (1.0, 0.0)}
        tie_res = cosine_lookup_with_trace((1.0, 1.0), tied)
        self.assertEqual([cid for cid, _ in tie_res.ranked], ["vec_a", "vec_b"])
        self.assertTrue(math.isclose(tie_res.ranked[0][1], tie_res.ranked[1][1], rel_tol=1e-9))

    def test_failure_dimension_mismatch_or_empty_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            cosine_similarity((1.0, 0.0), (1.0, 0.0, 0.0))
        with self.assertRaises(ValueError):
            cosine_similarity((), (1.0,))


if __name__ == "__main__":
    unittest.main()
