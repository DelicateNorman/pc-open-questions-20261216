# Two-plane (2,2) point lenses

The global question is [Jung, §5 item 1](https://doi.org/10.5281/zenodo.25340120). The first collinear witness is his. We give an alternative count and submit a partial **all-source** exclusion and a rational-candidate test. We do not settle the global 31 versus 33 question.

* [Complex equations and intersection cap](projection.md) → [projection criterion](criterion.md) → [all-source result and coefficient certificate](all-sources.md).
* Python 3.12.3, python-flint 0.9.0. Run with assertions enabled, single FLINT thread at default settings. No network. Optional discovery uses NumPy 2.5.5.
* [Redacted UTC tool excerpts](trace.jsonl).

```
python3 count.py
python3 verify.py
python3 independent.py
python3 controls.py
```

1. [count.py](count.py) uses Sturm remainders over the rationals and clears positive contents. With no arguments it checks the fixed lens at sources 0, i/10000, i/1000, 1/1000. Expected counts: 31, 31, 29, 27. With a JSON file it instead tests for **33** distinct physical images. Use the schema of [example31.json](example31.json): two positions per plane A,B (real and imaginary parts), matching mass lists M,N, source w and distance ratio beta, all coordinates and scalars as integer or fraction strings with positive denominators. The file is deliberately a near miss: moving B₂ up by 1/1000 from the reference gives 31 at w=0. A failed test is inconclusive, e.g. the projection may fail to separate roots. The parser limits each string to 1,000 characters; the mathematical reduction does not bound denominators.
2. [project.py](project.py) forms the exact determinant by specializing both source coordinates on 0,…,18, always retaining the projection variable. Newton interpolation in each coordinate using falling factorials gives the full source polynomial up to one constant multiplier. Degrees are at most 18 by the determinant size, actually at most 17 in total. The leading entries in the eliminated variable never drop. [verify.py](verify.py) recomputes this polynomial, checks the [cover](cover.json) or a supplied replacement, and tests all 379,750 integer signs. The derivative and value both use the same denominator power. The bivariate multiplication is packed into one variable with stride 35; since neither product has degree above 34 in either variable, no coefficients collide. This test is specific to the first reference lens.
3. [independent.py](independent.py) scales positions by 1,000 and masses by 1,000,000, expands the real formulas separately, and computes a symbolic four-variable resultant instead of interpolating. All 171 coefficient polynomials agree up to a common sign after removal of content. It checks the tiling again by rasterizing dyadic cells. It forms the sign polynomial by bivariate multiplication **before** transforming the rectangle, using Gaussian integer Horner evaluation and reversing each coordinate relative to the primary check. Allow about a minute for this slower calculation. Both implementations use FLINT; this is not independent verification of the library.
4. [controls.py](controls.py) checks 31 disjoint sign changes by exact evaluation in each of three examples, and excludes two further real roots by the logarithmic derivative. It uses approximate roots only to select test points. It exercises negative candidate, multiplicity, degree, coverage and probe cases plus a 33-real-root polynomial control. This last control is not a lens.

Optional: `python3 search.py fresh.json` then `python3 verify.py fresh.json`. [Discovery](search.py) translates the projection variable by 5 before estimating roots, ranks probe candidates near nonreal roots using the logarithmic derivative, tests the coefficients exactly, and subdivides as needed. Numerical choices may vary or fail. Only the saved rational certificate and exact test are used in the argument.
