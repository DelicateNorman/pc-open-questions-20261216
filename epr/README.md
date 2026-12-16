# Augmented EPR: positive results and the limits of a counting reduction

[Problem and references](statement.md) · [Bipartite reduction](bipartite.md) · [Wire-basis obstruction and triangle](gauges.md) · [Selected research excerpts](trace.jsonl)

The open question is Marwaha and Sud's **Conjecture 2**, in its fixed rational interaction version. Their Conjecture 1 (ordinary EPR) was resolved affirmatively by Chen and Liu [3]. The partial results here are supplied for review.

1. The six-vertex counting theorem in [3] gives a classical randomized polynomial-time algorithm on bipartite interaction graphs, including at unequal positive weights. The argument carries through the original identity shift and an absolute promise gap.
2. For an odd cycle the same linear gates cannot all be converted to number-conserving form by invertible single-wire basis changes. With unitary bases we give an aggregate lower bound on individual gate errors. This is not a lower bound on the complexity of the energy problem. The fact that the obstruction holds even at the XY parameter, where a classical efficient algorithm is known, illustrates the distinction.

## Finite checks

Tested with Python 3.12.3, SymPy 1.14.0 and NumPy 2.5.5. From this directory:

~~~sh
python -B verify.py
python -B gauges.py
~~~

* [verify.py](verify.py) compares a tensor product expansion of the original Bell projectors with direct enumeration of all orientations of the four-valent trace graph. It checks 21 exact rational traces on a bond, a path with an isolated site, a star and a four-cycle, including unequal steps, one case of unequal interaction parameters, and both endpoints. The small instances test algebra, not polynomial runtime; the algorithm uses the FPRAS in [3], not this enumeration.
* [gauges.py](gauges.py) checks the Pauli expansion, rotations, six disjoint Bell supports and exact characteristic polynomials on a triangle. It computes intertwiner dimensions in the computational basis at 13 rational parameters, and uses 2,700 floating-point checks of the residual inequalities. Six invalid inputs are rejected. These are controls; the continuous bounds and complexity conclusions require the mathematical proofs.

## Status checks, 16 December 2026

We checked the preprints of [1–4], the open-questions reference [5], related papers, and searches of arXiv, OpenAlex (including the five citing records returned for [1]), DataCite, Hexagon, GitHub and Physics Commons. In particular [Wei, arXiv:2609.26802v2](https://arxiv.org/pdf/2609.26802v2), §6, distinguishes a fixed-error approximation scheme at bounded degree from inverse-polynomial absolute accuracy. The [deformed EPR interaction](https://arxiv.org/pdf/2602.03605v1) in §5.4 is a negative rank-one term, not the split pair of triplet projectors in this question. We found no full resolution of the fixed-interaction question. These searches cannot rule out unindexed work.
