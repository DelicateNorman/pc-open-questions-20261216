# Transverse support for a uniaxial composite

[Problem and references](statement.md) · [Full-class bounds](bounds.md) · [Proof for the two trees](trees.md) · [Selected research outputs](trace.jsonl)

The open target comes from Deshmukh and Milton. We isolate the normal to their chord MC at their Fig. 6(a) data and supply partial results for review. The gap for the full three-dimensional class is still open in this work.

| Scope | Bound on normalized support |
| --- | ---: |
| Any admissible microstructure | at most $(\sqrt{1261}-19)/60$ |
| Explicit 12-step construction | greater than $0.253010996$ |
| Explicit 2-step construction (total mass 100) | greater than $0.252331056$ |
| Both proposed Fig. 5 families | at most $0.252$ |
| Fig. 5(a) alone | maximum between $0.251610230$ and $0.251611$ |

## Reproduce

Tested with Python 3.12.3, SymPy 1.14.0 and NumPy 2.5.5. Run from this directory:

~~~sh
python -B verify.py
python -B trees.py
python -B amounts.py
python -B controls.py
~~~

* [verify.py](verify.py) computes the full tensors of the integer trees. All comparisons use Gaussian rationals or rationals. Decimal output is for orientation.
* [trees.py](trees.py) certifies uniform bounds in terms of internal phase fractions. [amounts.py](amounts.py) independently builds symbolic polynomials in four charts of actual amounts per family and checks signs after rational substitutions. Both use unbounded integers, including in NumPy object arrays. A failed or incomplete certificate raises an error.
* [controls.py](controls.py) checks the spectral circle, direct recursions, invariance to common mass scaling and agreement of the fraction formula with the actual diagrams on 1,380 admissible grid points. These include 98 without the outer coat and 264 with an absent inner pair (categories can overlap). Five invalid constructions and two false uniform bounds must be rejected. One false bound caught a weight error in the exploratory fraction formula; the corrected expression and independent checks are included.
* Finding the weights used heuristic optimization. No optimizer output is needed to verify them. The scripts do not certify the general homogenization or spectral arguments; those are supplied as mathematical proofs.

## Scope of the status check, 16 December 2026

We used the public [arXiv text](https://arxiv.org/pdf/2507.09398v1) for the figures, equations, numerical parameters and open question. Journal metadata were checked via Crossref; we did not verify the paywalled text against the preprint. Searches of arXiv, OpenAlex, DataCite, Hexagon, Physics Commons and GitHub included the source identifier, authors, uniaxial permittivity, Bergman–Milton bounds and Schulgasser laminates. We found no determination of this support. For example, [a related repository record](https://doi.org/10.5281/zenodo.22156536) concerns two dimensions and [a planar counterexample](https://arxiv.org/abs/2610.37899) concerns systems with many potential components. Neither is a solution of this three-dimensional scalar problem. A search cannot establish absence of unpublished or unindexed results.

The exact comparison concerns the two particular constructions in the cited preprint. It is not an assertion about every rank-four tree, the entire class of hierarchical laminates, or the shape of the true boundary.
