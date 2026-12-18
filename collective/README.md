# Collective Clifford work extraction

Use the traceless field Hamiltonian −Σ Z. Let Mₖ denote the largest minus-energy attainable on k independent copies of the same n-qubit state by a joint Clifford, and M = M₁. We ask about the supremum of Mₖ/(kM) at fixed n, excluding the maximally mixed state. Starting with a Clifford-passive representative of the input, the extra work per copy is Mₖ/k − M. The ratio is not a quotient by the extractable work of a passive state.

Results submitted for review:

* [Orbit, assignment and Ramsey bound](orbit.md). The orbit statement uses [Kerzner et al.](https://arxiv.org/abs/2611.35309v1). The upper bound is uniform in the copy count.
* [Exact family](family.md). The lower bound √(n/2) for n ≥ 2 needs just two copies. The odd-copy proof also treats words with larger supports.
* [Pair incidence lemma](pair.md) and [sharp restricted asymptotic](restricted.md). The latter assumes the largest 2n nonidentity Pauli biases have squared sum at most one. We do not have a matching upper bound without this restriction.

Run from this folder with Python 3.12.3 and assertions enabled. Only the last check needs NumPy (tested 2.5.5).

```
python3 verify.py
python3 controls.py
python3 incidences.py
python3 circuit.py
```

* [verify.py](verify.py) checks [cases.json](cases.json), or an alternative table of the same fixed cases. Rows are n, k, p, q, and the predicted integer Mₖ qᵏ for t = p/q. [enumerate_words.py](enumerate_words.py) maximizes over nonzero-score words without using the predicted answer to prune. In the local anticommuting basis, commutation is parity of positions with unequal nonzero letters. The used labels must be binary independent, checked by elimination. The sum of the current value and the largest available weight times the remaining rank or candidate count, whichever is smaller for the count, is an upper bound. Zero terms are unnecessary by completion. [Controls](controls.py) test invalid tables and bias values.
* [incidences.py](incidences.py) enumerates general two-site frame subsets in small systems after fixing the first word by copy permutation and local Clifford symmetry. It checks centrality and opposite-label independence, including dependent central examples. The structural tests are invariant under the symmetry reduction; illustrative unequal weights are tested only on the chosen representatives.
* [circuit.py](circuit.py) separately realizes the n=3, t=2/5 example in dense matrices. For anticommuting Hermitian Paulis A and B, (I+BA)/√2 is a Clifford taking A to B by conjugation: BA is i times a signed Pauli, and conjugation fixes commuting Paulis and maps anticommuting ones to Paulis. A commuting pair can be joined through a third Pauli. The check maps each doubled generator to the correct signed field term. It is a floating-point diagnostic; the optimum follows by the exact argument. [UTC tool excerpts](trace.jsonl).
