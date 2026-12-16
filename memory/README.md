# Spatial conditional information in stationary jump processes

[Problem and references](statement.md) · [Finite-rank theorem](rank.md) · [Independent block clocks](overwrite.md) · [Why the exponent can degenerate](limits.md) · [Selected research excerpts](trace.jsonl)

The problem is a one-dimensional formulation of the discrete jump-process conjecture in [1]. We supply two partial results for review. Neither assumes detailed balance. The first concerns spatial laws independently of their dynamics. The second uses special dynamics and covers examples genuinely outside the first class. They do not settle general rapid mixing with state-dependent updates.

## Reproduce the checks

From this directory, using Python 3.12.3 with SymPy 1.14.0 and python-flint 0.9.0:

~~~sh
python -B verify.py
python -B endpoints.py
python -B parity.py
python -B clocks.py
python -B overlap.py
~~~

* [verify.py](verify.py) checks Cauchy–Binet, the observable linear representation and upper bounds for finite contraction coefficients by exact rational rounding of square roots. The three-state example contracts by length three but not at one or two in the given basis. A redundant presentation of independent fair bits fails this test at every length, illustrating why a minimal representation matters.
* [endpoints.py](endpoints.py) independently propagates word probabilities as integers. It tests the variation identities and computes finite CMI both directly and from entropy differences and sums of single-endpoint CMI, including unequal flanks. It handles 540 positive cases and skips 222 null conditioning cases. Entropy comparisons use 160-bit Arb balls.
* [parity.py](parity.py) compares two posterior-entropy calculations. This is a warning about nonuniform limits, not an example of counterexample dynamics.
* [clocks.py](clocks.py) compares the latest-write construction to the exact master equation on rings of 3 to 9 bits. It checks the factorial moments, Hankel determinants up to size 14, entropy bounds and seven erroneous rate substitutions.
* [overlap.py](overlap.py) checks three-site marks on rings of 4–6 sites. Treating the correlated entries as independent fails all three exact stationarity tests.

The finite scripts do not prove the infinite statements. See the mathematical arguments for contraction, infinite-volume limits, and the bounds uniform in flank length.

## Literature scope, 16 December 2026

We checked arXiv, OpenAlex, Crossref, DataCite, Hexagon, GitHub and Physics Commons for the source and work on Markov length, classical jump processes, and finite hidden memory. We found no general answer under the stated assumptions. Related [rapid quantum dynamics](https://arxiv.org/abs/2610.18983) and a [KMS-reversible chain](https://doi.org/10.5281/zenodo.24803544) involve quantum jumps. A [finite-time example](https://doi.org/10.5281/zenodo.25146038) concerns erasure of an initially shared sign. None gives a rapidly mixing steady-state example of the required classical type. The search is not a proof of absence or a priority claim for the partial results.
