"""Cosine-similarity lookup with mathematical invariants and lookup state trace.

Simulation / fixture notice: Uses small deterministic in-memory vectors and Python 3
standard library math only. Does not load pretrained word embeddings, transformers,
external vector databases, or GPU dependencies.

Zero-vector sentinel policy:
    When either input vector has zero L2 norm (||v|| == 0.0), cosine similarity is
    mathematically undefined (0/0). Rather than raising an exception,
    ``cosine_similarity`` returns ``UNDEFINED_SIMILARITY`` (``None``).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Mapping, Sequence

UNDEFINED_SIMILARITY: None = None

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
    similarity: float | None
    best_id_so_far: str | None
    best_score_so_far: float | None


@dataclass(frozen=True)
class LookupResult:
    """Ranked lookup output paired with the full candidate-evaluation state trace."""

    ranked: tuple[tuple[str, float | None], ...]
    trace: tuple[TraceStep, ...]


def _validate_vector(vec: Sequence[float]) -> tuple[float, ...]:
    if isinstance(vec, (str, bytes)) or not isinstance(vec, Sequence):
        raise TypeError("Vector must be a sequence of numbers")
    if not vec:
        raise ValueError("Vector must be non-empty")
    cleaned: list[float] = []
    for idx, val in enumerate(vec):
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(float(val)):
            raise ValueError(f"Invalid vector component at index {idx}: {val!r}")
        cleaned.append(float(val))
    return tuple(cleaned)


def l2_norm(vec: Sequence[float]) -> float:
    """Compute Euclidean (L2) norm of a non-empty numeric vector."""
    cleaned = _validate_vector(vec)
    return math.sqrt(sum(x * x for x in cleaned))


def cosine_similarity(u: Sequence[float], v: Sequence[float]) -> float | None:
    """Compute cosine similarity between two equal-dimension vectors.

    Zero-vector policy:
        If ||u|| == 0.0 or ||v|| == 0.0, returns ``UNDEFINED_SIMILARITY`` (``None``)
        as the documented undefined-result sentinel instead of dividing by zero.

    Invariants enforced for non-zero vectors:
        - Dimension equality: len(u) == len(v) (raises ValueError otherwise)
        - Self-similarity: cosine_similarity(v, v) == 1.0
        - Symmetry: cosine_similarity(u, v) == cosine_similarity(v, u)
        - Boundedness: -1.0 <= sim <= 1.0
    """
    vec_u = _validate_vector(u)
    vec_v = _validate_vector(v)
    if len(vec_u) != len(vec_v):
        raise ValueError(f"Dimension mismatch: {len(vec_u)} != {len(vec_v)}")

    norm_u = math.sqrt(sum(x * x for x in vec_u))
    norm_v = math.sqrt(sum(x * x for x in vec_v))
    if norm_u == 0.0 or norm_v == 0.0:
        return UNDEFINED_SIMILARITY

    dot = sum(a * b for a, b in zip(vec_u, vec_v))
    raw_sim = dot / (norm_u * norm_v)
    return max(-1.0, min(1.0, raw_sim))


def cosine_lookup_with_trace(
    query: Sequence[float],
    candidates: Mapping[str, Sequence[float]] | None = None,
) -> LookupResult:
    """Rank candidates by descending cosine similarity while recording a state trace.

    Candidates with undefined similarity (zero-norm query or zero-norm candidate)
    record ``similarity=None`` in ``TraceStep`` and appear after all defined scores.
    """
    corpus = FIXTURE_VECTORS if candidates is None else candidates
    if not corpus:
        raise ValueError("Candidates mapping must not be empty")

    vec_q = _validate_vector(query)
    q_norm = math.sqrt(sum(x * x for x in vec_q))

    defined_scored: list[tuple[str, float]] = []
    undefined_scored: list[tuple[str, None]] = []
    trace: list[TraceStep] = []
    best_id: str | None = None
    best_score: float | None = None

    for idx, (cand_id, cand_vec) in enumerate(corpus.items(), start=1):
        vec_c = _validate_vector(cand_vec)
        if len(vec_q) != len(vec_c):
            raise ValueError(f"Dimension mismatch for {cand_id!r}: {len(vec_q)} != {len(vec_c)}")

        c_norm = math.sqrt(sum(x * x for x in vec_c))
        dot = sum(a * b for a, b in zip(vec_q, vec_c))
        sim = cosine_similarity(vec_q, vec_c)

        if sim is None:
            undefined_scored.append((cand_id, None))
        else:
            defined_scored.append((cand_id, sim))
            if (
                best_score is None
                or sim > best_score
                or (
                    math.isclose(sim, best_score, rel_tol=1e-12, abs_tol=1e-12)
                    and best_id is not None
                    and cand_id < best_id
                )
            ):
                best_score = sim
                best_id = cand_id

        trace.append(
            TraceStep(
                step=idx,
                candidate_id=cand_id,
                dot_product=dot,
                query_norm=q_norm,
                candidate_norm=c_norm,
                similarity=sim,
                best_id_so_far=best_id,
                best_score_so_far=best_score,
            )
        )

    defined_scored.sort(key=lambda item: (-item[1], item[0]))
    ranked: tuple[tuple[str, float | None], ...] = tuple(defined_scored) + tuple(undefined_scored)
    return LookupResult(ranked=ranked, trace=tuple(trace))


if __name__ == "__main__":
    print("SIM([1,0], [1,0]):", cosine_similarity([1, 0], [1, 0]))
    print("SIM([1,0], [0,1]):", cosine_similarity([1, 0], [0, 1]))
    print("SIM([0,0], [1,0]):", cosine_similarity([0, 0], [1, 0]))
    result = cosine_lookup_with_trace((1.0, 0.0, 0.0))
    print("RANKED:", result.ranked)
    for step in result.trace:
        print("TRACE:", step)
