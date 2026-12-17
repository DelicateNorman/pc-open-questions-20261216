# Escape rate versus the spectrum

[Question and references](statement.md) · [Selected tool excerpts](trace.jsonl)

The fixed-dimension optimization is from §6 of Chruściński et al. The following partial results are submitted for review. The disk radius uses the entire spectrum, while the pure-state escape rate is maximized over input states. Both refer to the same generator.

1. [Centering and averaging](pair.md) yields an upper bound $U$ from a selected orthogonal pair.
2. [Sharp cases](sharp.md) proves the diagonal optimum, matches $U$ for all generators in dimensions at least nine at the level of the supremum, and separates the plane estimate from the spectral problem in lower dimensions.
3. [Mixing estimate](refined.md) gives the stronger upper bounds below. For a mode to exceed the diagonal optimum, some jump must map part of the selected plane into its complement.

| Dimension | Diagonal supremum = lower bound | General upper bound | Plane bound $U$ |
|---:|---:|---:|---:|
|3|9/8|271441/177120|169/108|
|4|4/3|48841/29520|121/72|
|5|25/16|588747/328000|363/200|
|6|9/5|53824/27675|529/270|
|7|100/49|1215245/578592|3721/1764|
|8|9/4|207507/91840|507/224|

## Reproduction

Run here without optimization. Tested with Python 3.12.3, NumPy 2.5.5 and SymPy 1.14.0.

~~~sh
python -B verify.py
OPENBLAS_NUM_THREADS=1 python -B controls.py
OPENBLAS_NUM_THREADS=1 python -B mixing.py
~~~

* [verify.py](verify.py) uses rational arithmetic for both explicit families. It enumerates the possible matrix-unit radii in the diagonal example and checks the boundary $s=0$ separately. The Pauli example attains the plane bound, but reporting that intensity as its least tangent disk radius is rejected.
* [controls.py](controls.py) constructs the full generator independently and checks the characteristic polynomial of the Pauli family and the modes of the diagonal family for dimensions 3–10. It also tests the expected escape formula by direct weighted sums. In each dimension $d$, mix the uniform basis distribution with weight $1/(d+1)$ and equal-amplitude vectors with independent cube-root phases up to global phase with weight $d/(d+1)$. Phase averaging matches all balanced moments through bidegree $(2,2)$: each exponent lies between $-2$ and $2$, and the mixed second moments of squared amplitudes are $(1+\delta_{ij})/[d(d+1)]$. Three relative phases suffice as well. The 248,700 input evaluations use floating point; the largest observed absolute difference was below $7\cdot10^{-12}$, not an interval bound.
* [mixing.py](mixing.py) checks the refined constants exactly and tests the two-direction inequality numerically on 600 nonnormal triples, including weak leakage. The contraction has the required singular pair but need not be an eigenmatrix. We test the scalar inequality with the selected matrix element, not a claim that it is an eigenvalue. For the complement basis average used here, the mean scalar square subtracts at most the complement block energy by Cauchy–Schwarz, leaving a nonnegative centered complement contribution.

No script certifies a bound for arbitrary generators. The proofs, the search for remaining counterexamples and any proposed resolution of the six gaps require mathematical review.

## Status checks

On 17 December 2026 UTC we checked the current arXiv PDF against v1, searched arXiv, OpenAlex, DataCite, Zenodo, Hexagon and GitHub, and compared the Commons datasets and public proposals. The [Lean4Human question](https://github.com/lean4human/L4H-20261210-015224-9A90-DissipatorSpectralDiskConjecture3) concerns the earlier unit coefficient. He [2] treats equality in two other bounds. Indexing is incomplete; an absence of search hits cannot establish openness.
