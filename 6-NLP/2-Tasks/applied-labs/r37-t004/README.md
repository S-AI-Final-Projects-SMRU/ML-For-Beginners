# R37-T004: Cosine-Similarity Lookup — Invariant and State Trace

> **Simulation / Fixture Notice:** Uses a small deterministic 4-vector local fixture (`doc_nlp`, `doc_related`, `doc_ortho`, `doc_opposite`) and Python 3 `math` only. It does **not** load pretrained embeddings, NLTK/TextBlob corpora, external vector databases, or GPUs.

## Connection to `6-NLP/2-Tasks` ("Common natural language processing tasks and techniques")
After tokenizing, lemmatizing, and extracting features from text in `6-NLP/2-Tasks/README.md`, NLP systems compare vector representations by angle using dot products and L2 normalization. This lab isolates cosine-similarity lookup with explicit invariants, an explicit zero-vector sentinel, and a candidate-by-candidate state trace.

## Invariants, Sentinel Policy & State Trace
- **Contract checks:** `cosine_similarity([1, 0], [1, 0]) == 1.0`, `cosine_similarity([1, 0], [0, 1]) == 0.0`.
- **Zero-vector sentinel policy:** When either vector has zero L2 norm (`||v|| == 0.0`), `cosine_similarity` returns `UNDEFINED_SIMILARITY` (`None`) instead of dividing by zero or raising an exception.
- **Self-similarity & symmetry:** `cosine_similarity(v, v) == 1.0` for non-zero vectors, `cosine_similarity(u, v) == cosine_similarity(v, u)`, and `-1.0 <= sim <= 1.0`.
- **Dimension policy:** Dimension mismatches or empty vectors raise `ValueError`.
- **State trace (`TraceStep`) & invariant:** Records `step`, `candidate_id`, `dot_product`, `query_norm`, `candidate_norm`, `similarity`, `best_id_so_far`, and `best_score_so_far`. Each `TraceStep.similarity` equals the corresponding ranked score, and the final `(best_id_so_far, best_score_so_far)` equals `ranked[0]` when at least one non-zero candidate matches.

## Where Simplifications Stop
- Dense pretrained word/sentence embeddings, TF-IDF weighting, approximate nearest-neighbor indexing (HNSW/IVF), and stopword filtering are omitted.

## Run & Verify
- Run example: `python3 6-NLP/2-Tasks/applied-labs/r37-t004/example.py`
- Run unit tests: `python3 -m unittest discover -s 6-NLP/2-Tasks/applied-labs/r37-t004 -p "test_*.py" -v`
