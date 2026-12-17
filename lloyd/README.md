# Cauchy disorder and a pinned hyperbolic field

[Question and sources](statement.md) · [Selected redacted tool records, UTC](trace.jsonl)

The question, comparison models, sharp scalar calibration and one-site
theorem are due to Christophe Sabot [1]. The notation in these notes uses
actual matrix diagonals in the density of Sabot–Zeng [2].
The public formalization [3] is a status reference, not a dependency;
we did not recompile its Lean files.

We offer two partial results for proof review:

1. [Strong pinning](comparison.md) on each fixed graph, with
   [a Cauchy expansion](anderson.md), [pin and Schur identities](pinned.md)
   and [scalar formulas from Sabot](scalar.md).
2. [A continuous band of two-site examples](dimer.md) at fixed pinning.
   Here the diagonal of H is zero, so the offset to the Laplacian is
   minus the coupling. The two rigorous numerical procedures check the
   final inequalities of that note. They do not verify the analytic
   reductions or imply a bound for all graphs.

Use Python 3.12 with assertions on. From this directory:

```
python integer.py
python -m pip install python-flint==0.9.0
python verify.py band.json
python controls.py
python -m pip install sympy==1.14.0 scipy==1.18.1 numpy==2.5.5
python algebra.py
python diagnostics.py
```

[integer.py](integer.py) is a standalone check of the fixed band.
[verify.py](verify.py) accepts [band.json](band.json) or another
positive interval with rational endpoints a_min, a_max and proposed
positive strict gap. Use pairs of integers with positive denominator.
The interval must be contained in (0,100]. The integer fields pieces
and angles are subdivision counts, at most 256 and 4096 respectively
(product at most 200000). A point interval is allowed. Rejection
can reflect looseness of the bounds, not a reversed inequality.
[controls.py](controls.py) includes point claims and negative tests.

[algebra.py](algebra.py) checks identities symbolically, including all
pair factors in a four-site pin tilt. [diagnostics.py](diagnostics.py)
uses direct quadrature of the original two-site expectations and tests
first variations via principal value and beta integration, including an
asymmetric exponent. These floating-point tests are diagnostic only.
