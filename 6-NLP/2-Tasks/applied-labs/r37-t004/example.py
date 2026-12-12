"""Cosine-similarity lookup with mathematical invariants and lookup state trace.

Simulation / fixture notice: Uses small deterministic in-memory vectors and Python 3
standard library math only. Does not load pretrained word embeddings, transformers,
external vector databases, or GPU dependencies.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

FIXTURE_VECTORS: dict[str, tuple[float, ...]] = {
    "doc_nlp": (1.0, 0.0, 0.0),
    "doc_related": (0.8, 0.6, 0.0),
    "doc_ortho": (0.0, 1.0, 0.0),
    "doc_opposite": (-1.0, 0.0, 0.0),
}


@dataclass(frozen=True)
class TraceStep:
    """Single candidate evaluation state recorded during similarity lookup."""

    step: int
    candidate_id: str
    dot_product: float
    query_norm: float
    candidate_norm: float
    similarity: float
    best_id_so_far: str
    best_score_so_far: float


@dataclass(frozen=True)
class LookupResult:
    """Ranked lookup output paired with the full candidate-evaluation state trace."""

    ranked: tuple[tuple[str, float], ...]
    trace: tuple[TraceStep, ...]


def l2_norm(vec: tuple[float, ...] | list[float]) -> float:
    """Compute Euclidean (L2) norm of a non-empty numeric vector."""
    if not vec:
        raise ValueError("Vector must be non-empty")
    return math.sqrt(sum(float(x) * float(x) for x in vec))


def cosine_similarity(
    u: tuple[float, ...] | list[float],
    v: tuple[float, ...] | list[float],
) -> float:
    """Compute cosine similarity between two non-zero vectors of equal dimension.

    Invariants enforced:
    - Dimension equality: len(u) == len(v)
    - Non-zero norm policy: ||u|| > 0 and ||v|| > 0 (raises ValueError otherwise)
    - Clamped to [-1.0, 1.0] against floating-point rounding drift
    """
    if len(u) != len(v):
        raise ValueError(f"Dimension mismatch: {len(u)} != {len(v)}")
    norm_u = l2_norm(u)
    norm_v = l2_norm(v)
    if norm_u == 0.0 or norm_v == 0.0:
        raise ValueError("Zero-norm vector is undefined for cosine similarity")

    dot = sum(float(a) * float(b) for a, b in zip(u, v))
    raw_sim = dot / (norm_u * norm_v)
    return max(-1.0, min(1.0, raw_sim))


def cosine_lookup_with_trace(
    query: tuple[float, ...] | list[float],
    candidates: dict[str, tuple[float, ...] | list[float]] | None = None,
) -> LookupResult:
    """Rank candidates by descending cosine similarity while recording a state trace."""
    corpus = FIXTURE_VECTORS if candidates is None else candidates
    if not corpus:
        raise ValueError("Candidates mapping must not be empty")

    q_norm = l2_norm(query)
    if q_norm == 0.0:
        raise ValueError("Query vector must have non-zero norm")

    scored: list[tuple[str, float]] = []
    trace: list[TraceStep] = []
    best_id = ""
    best_score = -2.0

    for idx, (cand_id, cand_vec) in enumerate(corpus.items(), start=1):
        c_norm = l2_norm(cand_vec)
        sim = cosine_similarity(query, cand_vec)
        dot = sum(float(a) * float(b) for a, b in zip(query, cand_vec))
        scored.append((cand_id, sim))

        if sim > best_score or (math.isclose(sim, best_score, rel_tol=1e-12, abs_tol=1e-12) and cand_id < best_id):
            best_score = sim
            best_id = cand_id

        trace.append(
            TraceStep(
                step=idx,
                candidate_id=cand_id,
                dot_product=round(dot, 6),
                query_norm=round(q_norm, 6),
                candidate_norm=round(c_norm, 6),
                similarity=round(sim, 6),
                best_id_so_far=best_id,
                best_score_so_far=round(best_score, 6),
            )
        )

    scored.sort(key=lambda item: (-round(item[1], 12), item[0]))
    return LookupResult(ranked=tuple(scored), trace=tuple(trace))


if __name__ == "__main__":
    result = cosine_lookup_with_trace((1.0, 0.0, 0.0))
    print("RANKED:", result.ranked)
    for step in result.trace:
        print("TRACE:", step)
