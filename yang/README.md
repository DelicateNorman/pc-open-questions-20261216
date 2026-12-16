# Yang pairing and even fermionic reductions

[Question and references](statement.md) · [Local result](local.md) · [Equal degrees](balanced.md) · [Research excerpts](trace.jsonl)

The exact finite-dimensional upper bound is the question. We give partial results for review. In the unrestricted complex problem we obtain a quantitative local maximum modulo the paired orbit. In equal degrees we also bound the overlap of a hypothetical superior diagonal maximizer with every paired input. None of the tests or proofs here excludes a better global value away from that orbit.

## Matching conventions

Write $a=k,\ b=n-k,\ c=m-n$, all positive. There are $2m$ orbitals, $2(a+b)$ particles, $2a$ retained particles. Use orthonormal Slater determinants. For disjoint increasing index lists $I,J$ the product sign is $(-1)^{\#\{(i,j):i\in I,j\in J,i>j\}}$. Each coefficient of a unit state occurs $\binom{2n}{2k}$ times in the flattening, explaining the trace. Divide by this number to compare to the trace-one convention of [reference 3](statement.md).

The operator-norm question is equivalent to maximizing the modulus of $[X\wedge Y\wedge Z]$ on three unit inputs of degrees $2a,2b,2c$. In fact the signed complement identifies each output of the first two slots with a functional on the third of the same norm. Taking even-degree normalized powers of the same pairing form gives a top coefficient $M$ with
$$
 M^2=\frac{\binom{a+b}a\binom{a+c}a}{\binom ma}
 =\frac{\big(m!/(a!b!c!)\big)^2}{\binom ma\binom mb\binom mc}.
$$
The second expression makes the symmetry among the three slots explicit; the two-particle theorem handles every boundary with a half-degree equal to one. The case $c=0$ (excluded) is just complementary pairing with norm one. The question does not impose particle pairing on $X,Y$ and is different from the Hilbert–Schmidt norm or entropy problems.

## Testing a counterexample

Python 3.12.3, standard library. Run in this directory:

~~~sh
python3 -B verify.py paired.json
python3 -B controls.py
~~~

[verify.py](verify.py) takes one JSON array $[m,X,Y]$. Each form is a nonempty list of rows of the shape shown below, with orbital indices numbered **from zero**. For example this pair has a zero wedge by cancellation:

~~~json
[3, [[[0,1],1,0], [[2,3],1,0]], [[[0,1],0,1], [[2,3],0,-1]]]
~~~

Each row gives strictly increasing orbital indices followed by the real and imaginary integer parts of a nonzero coefficient. Omit zero coefficients and use one row per determinant. Each form must have constant positive even degree; the two degrees must sum to less than $2m$. Multiply the whole of each form by a common denominator to handle Gaussian rationals. Such coefficients suffice in principle: in any fixed dimension a strict violation persists on a relatively open set by continuity, and rational real and imaginary parts are dense before normalization.

The verifier forms the signed convolution exactly, dividing by the product of the squared input norms. **Exit 0** means a strict violation, **exit 1** a valid input with no violation, **exit 2** a rejected format. Resource failures are not verdicts. The [sample](paired.json) is an equality control, so the first command should print $12/5$ on both sides and exit **1**. It does not certify global optimality.

[controls.py](controls.py) independently applies creation operators to bit masks, compares every coefficient and uses the symmetric factorial expression for the target. All 84 ordered half-degree triples with $3\le m\le9$ give equality on paired powers. A second set of 84 sparse complex pairs, cancellation, and a deficit below $10^{-69}$ that rounds away in binary64 were checked. Seventeen malformed inputs are rejected. Two other four-form supports on 12 orbitals give squared ratios $16/9$ and $4/3$, below $12/5$.

## Cross-checks of the derivation

Use Python as above with assertions enabled, NumPy 2.5.5 and python-flint 0.9.0.

~~~sh
python3 -B blocks.py
python3 -B tangent.py
python3 -B hessian.py
python3 -B search.py
~~~

- [blocks.py](blocks.py). Fix the third argument to the **unnormalized** equal sum of paired determinants of degree $2c$. In the other two slots, each singly occupied pair must be complemented by the opposite singleton in the other slot. Given the $2h$ such pairs and their orientations, the remaining occupied pairs form two disjoint subsets of sizes $a-h,b-h$ on $m-2h$ sites. Whole pairs pass other sites without sign changes. Thus the contraction splits into signed copies of zero-one disjointness matrices. We factor the Gram characteristic polynomials over the integers and compare all positive squared singular values and multiplicities to [§2](local.md), multiplying the predicted normalized values by $M^2\binom mc$. All 84 spectra through $m=9$ agreed, using 133 distinct matrices.
- [tangent.py](tangent.py). At $a=b=c=2$, direct flattening and multiplication by a complementary 4-form give the same symmetric integer matrix $A$. For the unnormalized paired coordinate vector $u$ one gets $Au=6u$ and $(A^2-I)(A^2-9I)=63uu^\top$. The trace of $A^2$ is 1050, and the 36, 9, 1 eigenspaces have dimensions 1, 65, 429 respectively. The absolute row sum of $A$ is at most six, so the integer products here fit easily into signed 64-bit arithmetic. The infinitesimal special-unitary motions lie in the signed eigenvalue-three spaces, and exact ranks modulo 101 give at least $30+35=65$ real directions. This saturates the bound from $A^2$.
- [hessian.py](hessian.py). A floating-point test on eight triples assembles the horizontal Hessian by singleton and disjointness blocks. On the whole-pair sector the constant vectors are projected out, leaving extra eigenvalues $-1$ on those coordinates that cannot change the reported nullity or gap. Other sectors exchange complementary orientations; the resulting signs occur equally in the combined real and imaginary parts. This checks the simultaneous slot coupling.
- [search.py](search.py). A numerical search over the full determinant bases uses real and complex starts and successively optimizes each slot while holding the other two fixed. In 28 runs over triples $(1,2,2),(2,2,2),(2,2,3)$, small floating-point overshoots disappeared on checking the best rounded inputs of each size by exact arithmetic. Neither this nor convergence of a search algorithm proves a global maximum.

## Sources and attribution

On 16 December 2026 we checked the Commons collections and proposal threads, arXiv, OpenAlex (including citations to Yang's 1963 article and the subsequent works), DataCite, Crossref and public GitHub. The attribution to C. N. Yang and the precise finite conjecture here use the accessible statements and formulas in [references 1–4](statement.md). The 1963 article was checked bibliographically, not from its full text. Reference 2 explicitly distinguishes the sharp conjecture from the older growth-order bound. Indexing can be incomplete.

Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature search, arguments, computation, code and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
