# Binary gauge theories: how close to the parity bound?

[Statement and references](statement.md). Submitted for review:

* [Binary parity obstruction](parity.md), [quantitative consequences](defect.md)
* [Parameter-space and finite-field calculations](families.md), [random-form variance](random.md)

The proofs above are independent of the nine-dimensional catalog. They do not decide whether an asymptotically vanishing relative excess is possible.

## Finite examples

Python 3.12, standard library; run here with assertions enabled.
```sh
python3 verify.py forms.json
python3 moore.py
python3 controls.py
```

[verify.py](verify.py) takes a nonempty JSON list as in [forms.json](forms.json). Each record supplies `n` (even 4 to 18 for this implementation), distinct increasing zero-based triples where the basis coefficient is 1, the full `nullities` histogram indexed from 0 to $n$ for **nonzero** inputs, and the claimed anyon count `rank` including zero flux. Omitted basis triples are zero. Gray-code traversal and binary elimination test the histogram and the rank.

[moore.py](moore.py) constructs binary fields in polynomial bases, checks that powers of the generator visit every nonzero element, and regenerates the supplied instances. It independently counts solutions by power-map multiplicity over the trace-zero hyperplane. For $3\mid n$ it checks all seven classes, the two moment identities and the upper bound. Steps 1 and 5 in dimension 12 both give best rank 24088 **within the tested family**. [controls.py](controls.py) checks direct hyperplane restrictions, including degenerate examples, and rejection of false or malformed certificates.

## Optional catalog checks

Obtain the [pinned test file of Khoruzhii et al.](https://raw.githubusercontent.com/khoruzhii/bcf10/27825355eb9b8e6f1a5553b98fc063f29a8f47e1/tests/test_invariant.cpp) as `test_invariant.cpp`. The scripts read only integer data, checking SHA-256 before parsing. No external code is run.
```sh
python3 burnside.py
python3 catalog.py test_invariant.cpp
python3 polarize.py test_invariant.cpp
```

[burnside.py](burnside.py) enumerates rational canonical types of invertible binary matrices and sums the number of fixed vectors in the third exterior power divided by the centralizer order. A primary component for an irreducible of degree $d$ with block sizes $\lambda_i$ has endomorphism algebra dimension $d\sum_{i,j}\min(\lambda_i,\lambda_j)$ by the possible homomorphisms of cyclic modules. Modulo the irreducible, the induced matrix on module generators is block triangular by size; on each equal-size group of multiplicity $h$ its diagonal block is arbitrary over the residue field. Invertibility is equivalent to invertibility there (lift surjectivity through successive powers), giving the fraction $\prod_{j=1}^h(1-2^{-dj})$ per group. The class fractions sum to one. The dual exterior power has the same fixed dimension. This gives 349 orbits including zero in dimension nine, agreeing with [5, Table 1].

[catalog.py](catalog.py) reads the ten-coordinate embedding of the 348 nonzero representatives and removes one radical direction. A linear change of basis permutes the multiset of Fourier coefficients of a function of the contraction rank. This separates 336 groups. The rest separate by iterating vertex colors on the relations $y\in R_x$ with $x+y$ recorded. This proves completeness by the orbit count. The script also reports two indices with 231 rank-six and 280 rank-eight directions, an exploratory filter only.

[polarize.py](polarize.py) computes the full binary polynomial of degree at most two from the definition of $Y$ in [parity.md](parity.md), for every one of those representatives. It uses diagonal reduction $z_i^2=z_i$ and records both symmetric off-diagonal positions. The sum is identically zero in all 348 cases.

[Redacted execution excerpts](trace.jsonl).
