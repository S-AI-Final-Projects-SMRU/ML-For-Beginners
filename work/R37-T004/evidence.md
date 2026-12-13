# Evidence: R37-T004 (`6-NLP/2-Tasks`)

- **Tool Versions:** `Python 3.14.7` (standard library only: `math`, `dataclasses`, `typing`, `unittest`)
- **Inputs & Expected vs. Actual Results:**
  1. `cosine_similarity([1, 0], [1, 0])`: expected `1.0`, actual `1.0`
  2. `cosine_similarity([1, 0], [0, 1])`: expected `0.0`, actual `0.0`
  3. `cosine_similarity([0, 0], [1, 0])`: expected `None` (documented undefined-result sentinel), actual `None`
  4. `cosine_lookup_with_trace((1.0, 0.0, 0.0))` over `FIXTURE_VECTORS`:
     - Expected ranked: `(('doc_nlp', 1.0), ('doc_related', 0.8), ('doc_ortho', 0.0), ('doc_opposite', -1.0))`
     - Actual ranked: `(('doc_nlp', 1.0), ('doc_related', 0.8), ('doc_ortho', 0.0), ('doc_opposite', -1.0))`
     - Trace invariant: each `TraceStep.similarity` equals `dict(result.ranked)[step.candidate_id]`, and final `(best_id_so_far, best_score_so_far)` equals `result.ranked[0]` (`('doc_nlp', 1.0)`).

## Automated Check Output (`exit code 0`)

Command:
```bash
python3 -m unittest discover -s 6-NLP/2-Tasks/applied-labs/r37-t004 -p "test_*.py" -v
```

Output:
```text
test_boundary_zero_vector_lookup_and_tie_breaking (test_example.TestCosineLookupInvariantAndTrace.test_boundary_zero_vector_lookup_and_tie_breaking) ... ok
test_contract_unit_vectors_and_zero_vector_sentinel (test_example.TestCosineLookupInvariantAndTrace.test_contract_unit_vectors_and_zero_vector_sentinel) ... ok
test_failure_dimension_mismatch_or_empty_raises_value_error (test_example.TestCosineLookupInvariantAndTrace.test_failure_dimension_mismatch_or_empty_raises_value_error) ... ok
test_invariant_linking_trace_to_ranked_output (test_example.TestCosineLookupInvariantAndTrace.test_invariant_linking_trace_to_ranked_output) ... ok
test_invariant_self_similarity_and_symmetry (test_example.TestCosineLookupInvariantAndTrace.test_invariant_self_similarity_and_symmetry) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.000s

OK
```

## Deliberate-Failure Check (`exit code 1`)

Command:
```bash
python3 -c 'import sys; sys.path.insert(0, "6-NLP/2-Tasks/applied-labs/r37-t004"); from example import cosine_similarity; assert cosine_similarity([1, 0], [1, 0]) == 0.5'
```

Output (`exit code 1`):
```text
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys; sys.path.insert(0, "6-NLP/2-Tasks/applied-labs/r37-t004"); from example import cosine_similarity; assert cosine_similarity([1, 0], [1, 0]) == 0.5
                                                                                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```
