# Can the lowest energies of a ferromagnetic swap Hamiltonian invert by more than a factor of 3/2?

### Field

Quantum statistical mechanics — exchange ferromagnets and stochastic interchange dynamics

### Statement

Resolve Gil Alon's Conjecture 1.5 [1] in its full weighted form.

Take $n\ge2$ sites with local space $\mathbb C^n$. Write $P_{ij}$ for the unitary that swaps the two tensor factors at sites $i,j$ and set
$$
 H=\sum_{1\le i<j\le n} w_{ij}(I-P_{ij}),\qquad w_{ij}\ge0.
$$
Weights are arbitrary real numbers, including zeros, with no connectivity assumption. A partition $\lambda$ of $n$ is a nonincreasing list of positive integers summing to $n$. In the action of the symmetric group $S_n$ by permuting the sites, take the sector consisting of all copies of the irreducible representation indexed by $\lambda$ (the Specht module). This choice of local dimension contains every sector: tensors using each basis vector once already span a regular representation. Denote the lowest eigenvalue of $H$ in this sector by $E_\lambda$. Equivalently take the smallest eigenvalue of the same sum with $P_{ij}$ replaced by the transposition matrix in just one such irreducible representation.

Let $\sigma\ne(n)$ and $\tau$ be partitions of $n$ with $\sigma$ dominating $\tau$: for every $k$, $\sum_{i\le k}\sigma_i\ge\sum_{i\le k}\tau_i$, padding with zeros. Is it always true that
$$
 3 E_\tau\ \ge\ 2 E_\sigma\,?
$$
Prove the universal inequality or exhibit a strict violation. The comparison uses the sector minima, even if one is zero; it does not discard ground states.

### Best known result

Alon [1, October 2026, Theorems 1.4, 4.4 and 4.5] proves the ratio bound with $1/n^3$ in place of $2/3$ in general, proves $2/3$ when after relabelling $w_{ij}$ depends only on $j$ for $i<j$, and exhibits equality on stars of all even orders at least four. Morimasa [2] reports a proof for $\sigma=(n-2,2)$, $\tau=(n-2,1,1)$. Public Lean submissions [3] address reductions and another special case. We found no general resolution as of 17 December 2026 UTC.

In the attached notes we submit for review a bound of $2/[n(n-1)]$ for arbitrary weights. We also obtain $2/3$ on networks built recursively from single sites by disjoint unions, uniform nonnegative increments on all edges, and adding one or two sites at a common rate to all old sites (with an arbitrary nonnegative internal rate for a new pair). For two-row sectors, joining any two networks by a common nonnegative cross rate preserves full ordering if both networks had it. None of these arguments settles all weighted networks.

### Why it matters

For two-row partitions these energies are the lowest energies at fixed total spin of a spin-half Heisenberg ferromagnet, with the fully aligned energy set to zero [5,6]. Even a six-site ring violates ordering with coefficient one [6]. The full inequality would also imply Oliveira's conjectured mixing-time bound for the interchange process [1, Theorem 1.8].

### How an answer can be checked

A proof needs expert review or formal verification for all sizes and weights. A strict violation persists under sufficiently small perturbations, so nonnegative integer weights after rescaling suffice. Submit the weights, partitions and a rational $h$ with $E_\tau<2h/3$ and $h<E_\sigma$. Our checker uses exact rational matrices and characteristic polynomials. The supplied demonstrations violate larger proposed coefficients only; neither violates $2/3$.

### Sources

1. G. Alon, [Spectral comparison on Specht modules and mixing of the interchange process](https://arxiv.org/pdf/2610.22151v1), 15 October 2026, Conjecture 1.5, §§1–4 and 6.
2. Y. Morimasa, [A Sharp Two-Thirds Spectral Comparison for Two-Row and Exterior-Square Specht Modules](https://doi.org/10.5281/zenodo.25293279), 16 December 2026, Theorem 1.
3. [Open Math Agents record](https://lefttosolve.com/p/arxiv-2610.22151): [reduction](https://github.com/lefttosolve2/open-math-agents/pull/161508), [conjugate-standard case](https://github.com/lefttosolve2/open-math-agents/pull/291794) and [convex hull formulation](https://github.com/lefttosolve2/open-math-agents/pull/275199). These are scope references, not an independent Lean replay.
4. S. Armon and T. Halverson, [Transition matrices between Young's natural and seminormal representations](https://arxiv.org/pdf/2012.03828v1), 2020, §3.2.
5. J. R. G. Mendonça, [Exact eigenspectrum of the symmetric simple exclusion process on the complete, complete bipartite, and related graphs](https://arxiv.org/pdf/1207.4106v4), 2013, §4, Eq. (17).
6. W. Spitzer, S. Starr and L. Tran, [Counterexamples to Ferromagnetic Ordering of Energy Levels](https://arxiv.org/pdf/1107.1266v2), 2012 version, §§1 and 2.4. Our Hamiltonian on two local spin states equals twice theirs.
