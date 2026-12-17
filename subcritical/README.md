# A test for subquadratic gaps in elasticity

[Open question and primary sources](statement.md) · [Selected research tool outputs](trace.jsonl)

The critical quadratic theory has examples where two portions of material come into contact across a surface and the inverse deformation jumps. An approximating sequence can pay a nonzero energy cost even though the limiting map itself has finite energy. Can weak limits give a **strictly smaller infimum** if the gradient exponent is below two?

## Results for review

1. [Concentration and a gap bound](concentration.md). For the specified critical approximation class, isolate the cost of singular inverse variation on sets shrinking in reference volume. If a sequence is optimal for this lower bound at exponent two, it recovers the energy at every fixed exponent between one and two. There is also an upper bound on a putative subcritical gap in terms of critical excess beyond that cost.
2. [Tensor formula](tensor.md). In the sharp case one can identify where and in which directions the gradient energy concentrates in the deformed body. This controls changes of target coordinates.
3. [Nonspherical dipoles](bubble.md). Given the stated spherical input, smooth target distortions still have no subcritical recovery loss under the compact scaling condition on the volume law. At the quadratic exponent the sharp recovery excess for the transformed map is twice the new interface area. Simply distorting the old sequence may overpay. The proof changes parameters in a shrinking collar and checks its cost after pulling back to the original body.
4. [Inputs and examples](inputs.md). This separates the assumptions on the spherical construction from what is proved here. It also compares a stretch and a twist.

The comparison for a fixed deformation is not the comparison between two global minima. A putative minimizer in the larger class need not have an H¹ bound or any bi-Lipschitz recovery of the specified kind. The critical surface calculation concerns approximation by bi-Lipschitz maps, not a claim of a full relaxation formula on arbitrary weak limits.

## Finite checks

With Python 3.12.3 run:

```text
python3 verify.py
python3 independent.py
```

* [verify.py](verify.py) uses standard-library fractions. For a twofold axial stretch it encloses the optimized critical excess divided by π using both the surface integral and the closed form. The binomial tail after the constant has one sign and ratio below 3/4, and the arctangent expansion alternates. The checks also include 2,197 squared-stretch triples and five negative controls.
* [independent.py](independent.py) uses SymPy 1.14.0 and mpmath 1.3.0. It checks the matrix variation in nine independent directions, the two pole formulas and the scalar concavity estimate symbolically. Numerical differentiation and 60-digit quadrature on parametrized surfaces test five combinations of stretching and twisting. In our run the absolute discrepancies in units of π were below 1e-47. This second integration is a diagnostic, not an interval proof.

Neither program tests membership in an infinite-dimensional weak closure or verifies an existence theorem. The analytic arguments and cited inputs require expert review.
