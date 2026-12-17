# Finite Lorentz resources

[Open question and references](statement.md) · [Selected UTC tool excerpts](trace.jsonl)

This proposal uses the complex error of [1], normalized by two.
The restriction to positive Lorentz sums is motivated by [1, §6]
and [2]. We ask for the leading cost of a finite mode count at fixed
total strength. Here are partial results for independent review:

1. [Stability identity](gap.md): a weighted off-band absorption term
   plus a squared distance to the ideal spectrum.
2. [Lower estimate](lower.md): a sign discrepancy in the lower frequency
   half-plane forces a minimum pole count. Arbitrary positive widths,
   including coincident and critically damped poles, are allowed.
3. [Upper estimate](upper.md): widths taper with a polynomial frequency
   map. Positive quadrature suffices with logarithmic order per panel.

Together the estimates give order log(N)/N for the gap but no limiting
constant or proof of convergence for the rescaled gap.

## Exact finite certificates

Run `python verify.py` in this directory to check [four designs](examples.json)
or `python verify.py FILE` for another JSON list. This requires only the Python
standard library. The checker expects one to sixteen records, for instance:

```json
[{"scale":10000000,"bound":4595000,"modes":[[16811391,10,10],[3188609,20676544,5404012]]}]
```

Each row [a,r,g] means strength A=a/S, squared center t=r/S and
damping gamma=g/S, where S is scale. The claimed **strict** upper bound
on the normalized modulus is bound/S. Use positive integer fields with
S at most 10^12, 1/3 < bound/S ≤ 2, at most 32 rows, entries at most
10^15, and sum(a)=2S. These are verifier limits, not restrictions on
the theoretical problem. Extra fields and duplicated keys are rejected.

For squared frequency x, one summand is
`a (r-S x + i g sqrt(x)) / ((r-S x)^2 + g^2 x)`.
All denominators are positive. The code stores their product D
and the real polynomials U,V in the combined normalized response
`(U + i sqrt(x) V)/D`. Thus the integer polynomial

```
bound^2 D^2 - S^2 (U^2 + x V^2)
```

must be strictly positive on [1,4]. Substitute x=1+3z. In degree n,
a power z^j has Bernstein coefficients binom(i,j)/binom(n,j) for
i≥j, zero otherwise. The checker uses n! times these coefficients.
Their positivity suffices because the Bernstein basis is nonnegative
and sums to one. Bisect at z=1/2 using de Casteljau averages, multiplying
each child list throughout by 2^n to keep integers. Nonpositive endpoints
reject the design. Depth and step caps may also reject unresolved cases.

The four accepted tables prove upper bounds 0.4595, 0.4100, 0.3797,
0.3611 at N=2,4,8,16. The first check in the trace failed correctly:
[an earlier 16-mode fit](missed.json) passed a grid of 12,001 squared
frequencies including endpoints, but exceeds 19 in modulus at squared
frequency 10740422/10000000. It is supplied as a negative test only.

## Independent checks

Used Python 3.12.3 with assertions on, NumPy 2.5.5, SciPy 1.18.1,
python-flint 0.9.0 and mpmath 1.3.0. From here run:

```
python independent.py
python controls.py
python identity.py
python graded.py
```

* [Independent calculation](independent.py): combine the unsquared complex
  denominators as polynomials of ordinary frequency. The norm difference
  is even. Rewritten in squared frequency, its product with D must equal
  the original margin. Use FLINT complex root enclosures to exclude all
  roots of this smaller polynomial on [1,4] and check its sign at 1.
  This excludes 4, 8, 16 and 32 roots respectively. Two direct rational
  evaluations disprove the old fit.
* [Controls](controls.py): 38 rejected inputs including all four
  overstated bounds, the old fit and malformed or nonpositive parameters.
* [Gap check](identity.py): independent quadratures at 32 and 58 decimal
  digits with critical, overdamped and near-zero examples. Separately
  resolving the off-band peak near u=sqrt(0.96) corrected a precision
  discrepancy. These are diagnostics, not rigorous integrals.
* [Graded design](graded.py): an illustrative numerical variant using
  ordinary Gauss-Legendre panels and renormalized sampled weights.
  Checks both edges and the interior on a grid for five scales.
  The proof instead uses weights integrating moments exactly.
* Optional: [search](search.py) uses SciPy SLSQP to generate candidates
  only. It places one oscillator near zero and constrains the remaining
  widths away from zero for this finite experiment. These are not
  assumptions in the proofs. Output can depend on library versions.
  Always use the exact check for any resulting tables.
