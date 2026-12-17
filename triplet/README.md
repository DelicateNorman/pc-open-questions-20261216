# Third-order Gaussian triangle test

[Question and references](statement.md) · [selected redacted tool excerpts](trace.jsonl)

These are proposed partial results for review. The universal criterion remains to be proved or refuted.

* [Replica reduction](replica.md) turns the problem into exact determinants of real positive definite matrices, including for wavefunctions with position-momentum correlations.
* [Splitting lemma](split.md) identifies actual Gaussian mode decompositions by a block test, without adding auxiliary modes.
* [Special cases](cases.md) handle three single modes and arbitrary sizes with a missing cross block.
* [Three-matrix formulation](triple.md) proves the commuting case and two noncommuting subcases and gives a reverse construction. [Small coupling](rays.md) explains why the sharp sign and zero statements stand or fall together.

## Exact checker

Use Python 3.12 and SymPy 1.14.0, from this directory with assertions enabled:

```
python -m pip install sympy==1.14.0
python verify.py triangle.json
```

[verify.py](verify.py) reads a JSON object with exactly two fields. `sizes` lists three strictly positive integers. `W` is a real symmetric positive definite wavefunction precision, in contiguous A, B, C blocks. Use integers or quoted rational numbers, e.g. `"-2/3"`. Size is the sum of the three counts. Invalid input and non-witnesses exit nonzero. **The provided [triangle.json](triangle.json) must be rejected**: it is a locally transformed product of pairs, with ratio one. A successful candidate must have ratio above one, or ratio one with failed splitting. Such a candidate would still deserve independent review.

The code checks rational witnesses only. A strict violation, if one exists, admits rational approximations by continuity. An extra zero alone might need algebraic data: for each fixed size, positive definiteness, exact equality and the failure of the splitting test are semialgebraic over the rationals. By real closed field transfer one could use real algebraic numbers. Do not round equality witnesses. The input matrix is a position precision, not a purported arbitrary physical covariance.

## Reproduction

```
python replicas.py
python controls.py
python transfer.py
python identities.py
```

[replicas.py](replicas.py) checks the square of each contraction by assembling its unreduced position kernel with actual copy permutations. It recovers the example in [2, (20)] and checks eight more exact real or complex states. [controls.py](controls.py) tests a genuine zero with all three edges, a local phase shear, cross-edge perturbations down to one part in a trillion, party permutations and malformed data. It rejects 33 inputs including non-counterexamples. There is no known valid counterexample in this package. [transfer.py](transfer.py) exercises the reverse Fourier construction over exact algebraic fields. [identities.py](identities.py) tests polynomial identities including the fourth-order gap by an independent block determinant.

Equal proposer credit: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each, supervision and computational resources. Text and data CC BY 4.0, code Apache-2.0.
