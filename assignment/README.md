# From quadratic assignment to random conductance trees

[Problem and references](statement.md) · [Finite tree law](law.md) · [Mesh and harmonic convergence](interior.md) · [Selected research excerpts](trace.jsonl)

We isolate the **free** version of the conjecture of Caracciolo, Sicuro and Sportiello. Our formulation asks for joint convergence with step-count parametrization. We supply partial results for review: an exact conditional spanning-tree law using uniform simplex masses, a uniform displacement estimate and an application of a discrete Dirichlet convergence theorem in the interior. They do not establish convergence of the random tree branches.

## Reproduction

Tested with Python 3.12.3, NumPy 2.5.5, SciPy 1.18.1 and SymPy 1.14.0. Run here:

~~~sh
python -B verify.py
python -B controls.py
python -B triangle.py
python -B pilot.py
~~~

* [verify.py](verify.py) uses integer coordinates in a common scale. It checks directly that each adjusted column has two minima and that the corresponding edges form a tree, which certifies every deletion by [the rooting argument](law.md). The floating-point assignment routine only proposes a permutation. Failure rejects the candidate; the test is not an algorithm for all tie patterns.
* [controls.py](controls.py) independently minimizes the original squared-distance objectives by exhaustive enumeration on 42 samples. In 30 of these, [geometry.py](geometry.py) clips exact rational polygons on a square, compares the interface coefficients with central differences of the cell areas, checks the mass Jacobian by explicit tree summation, and computes the height/line-coordinate determinant. The finite differences are checks of particular samples, not derivative proofs. Ten invalid cases must be rejected.
* [triangle.py](triangle.py) checks an analytically soluble square example with three sites and 35 simplex moments. The square controls concern the finite distribution, not the disk limit.
* [pilot.py](pilot.py) gives small-scale diagnostics only. The representative endpoints are nearest to $(-1/2,0),(1/2,0)$; sampling is uniform on a fine integer grid inside the disk. To make the two graph sizes comparable in this diagnostic we use the even inverse mesh nearest to $\sqrt{n/\pi}$, so the endpoints lie on the grid; the limiting comparison in the problem uses $\lceil\sqrt n\rceil$. Both inverse meshes diverge. Wilson's algorithm gives the reference branch by loop-erasing a random walk stopped on hitting its target.

## One assignment plus shortest paths

Write $w_{ij}=-x_i\cdot y_j$. After deleting row zero and finding an optimal matching let column $j(k)$ be matched to row $k>0$. Give the directed arc $i\to k$ weight $w_{i,j(k)}-w_{k,j(k)}$. A path from zero to $r$ transfers each indicated column to the preceding row and leaves $r$ unmatched. Its weight is exactly the change in the deletion cost. Conversely, the difference with an optimum omitting row $r$ splits into such a path and cycles whose weights cannot be negative by optimality at zero. Thus the shortest distances give the normalized heights. The script uses vectorized Bellman–Ford relaxation, then checks all ties and connectivity independently. At $n\le10^4$ and coordinate magnitude at most $10^6$, even the cost of a walk of $n+1$ steps is bounded by $4(n+1)10^{12}$ in absolute value, within signed 64-bit arithmetic.

## Numerical scale check

For the seed in the pilot, sample means of step count times the indicated scale, with one estimated standard error. The unknown assignment time multiplier is not fitted.

| $n$ | $m$ | Samples per model | Assignment, $n^{-5/8}$ | Grid UST, $m^{-5/4}$ |
|---:|---:|---:|---:|---:|
|32|4|512|0.869 ± 0.016|1.726 ± 0.028|
|64|4|384|0.868 ± 0.018|1.755 ± 0.035|
|128|6|256|0.878 ± 0.022|1.835 ± 0.045|
|256|10|128|0.942 ± 0.032|2.038 ± 0.064|
|512|12|80|0.890 ± 0.038|1.931 ± 0.069|
|1024|18|40|0.826 ± 0.048|1.916 ± 0.109|

These graph sizes are small, distributions are noisy, and even matching means would not imply convergence in law.

## Status check

As of 17 December 2026 UTC, we found no resolution in arXiv, OpenAlex (source record and citations), Crossref, DataCite, Hexagon, GitHub or Physics Commons. We checked the authors' scaling discussion separately from the finite combinatorial theorems. For example, [this formalization](https://github.com/lefttosolve2/open-math-agents/pull/67139) concerns Theorem 5.1, not scaling. The statement does not address the symmetric wired model. The search is not a claim of priority or a guarantee against unindexed work.
