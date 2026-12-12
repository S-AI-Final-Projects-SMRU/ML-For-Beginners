# R37-T004: Cosine-Similarity Lookup — Invariant and State Trace

> **Simulation / Fixture Notice:** Uses a small deterministic 4-vector local fixture (`doc_nlp`, `doc_related`, `doc_ortho`, `doc_opposite`) and Python 3 `math` only. It does **not** load pretrained embeddings, NLTK/TextBlob corpora, external vector databases, or GPUs.

## Connection to `6-NLP/2-Tasks` ("Common NLP Tasks")
After tokenizing, lemmatizing, and extracting features from text in `6-NLP/2-Tasks/README.md`, NLP systems compare vector representations by angle rather than raw magnitude. This lab isolates cosine-similarity lookup with explicit mathematical invariants and an auditable candidate-by-candidate state trace.

## Invariants & State Trace
- **Self-similarity invariant:** `cosine_similarity(v, v) == 1.0` (within `1e-9`) for all non-zero vectors.
- **Symmetry & boundedness:** `cosine_similarity(u, v) == cosine_similarity(v, u)` and `-1.0 <= sim <= 1.0`.
- **Zero-norm & dimension policy:** Zero-norm vectors (`||v|| == 0`) or mismatched lengths raise `ValueError` instead of dividing by zero.
- **State trace (`TraceStep`):** Records `step`, `candidate_id`, `dot_product`, `query_norm`, `candidate_norm`, `similarity`, `best_id_so_far`, and `best_score_so_far` across every candidate evaluation.

## Where Simplifications Stop
- Dense pretrained word/sentence embeddings, TF-IDF weighting, approximate nearest-neighbor indexing (HNSW/IVF), and stopword filtering are omitted.

## Run & Verify
- Run example: `python3 6-NLP/2-Tasks/applied-labs/r37-t004/example.py`
- Run unit tests: `python3 -m unittest discover -s 6-NLP/2-Tasks/applied-labs/r37-t004 -p "test_*.py" -v`
