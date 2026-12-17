# Do planar quadratic assignment trees have the free uniform spanning tree limit, including branch lengths?

### Field

Statistical mechanics — random Euclidean optimization, disordered systems and critical curves

### Statement

Caracciolo, Sicuro and Sportiello [1, §§1.1–1.2] conjecture a free uniform spanning tree (UST) limit for the projected tree of their first assignment model. Test the following precise metric version in the open unit disk $D$. It asks for convergence of marked branches with their step counts, making the length convention explicit.

Draw $x_0,\ldots,x_n,y_1,\ldots,y_n$ independently from uniform area measure on $D$. For each $r=0,\ldots,n$, omit $x_r$ and match the remaining sites bijectively to the $y$ points to minimize the sum of squared Euclidean distances. Optima are unique almost surely. For each $y_j$, join by a straight edge the two sites that are matched to it in the union over all deletions. This produces a tree on the $x$ sites [1].

Fix any $k\ge2$ distinct deterministic interior marks $z_1,\ldots,z_k$. Represent each by the nearest site. For every $i<j$ take the tree branch from the representative of $z_i$ to that of $z_j$. Traverse successive edges linearly, spending time $a n^{-5/8}$ on **each** edge for a constant $a>0$. Record the duration and the curve, extending it constantly after arrival. Coincident representatives give a zero-duration constant curve.

For comparison take the uniform spanning tree on the nearest-neighbor graph induced by $m^{-1}\mathbb Z^2\cap D$, **without wiring the boundary**, where $m=\lceil\sqrt n\rceil$. Use the same prescription with nearest grid vertices and time $m^{-5/4}$ per edge. Break any ties lexicographically in either construction.

Does there exist one deterministic $a\in(0,\infty)$, independent of $k$ and the marks, such that these two joint laws converge weakly to the same limit as $n\to\infty$? Use the product over pairs of the metric
$$
|T-S|+\sup_{t\ge0}\|\gamma(t)-\eta(t)\|
$$
for durations and extended curves. Average over both point samples in the assignment law. This is a finite-mark version of the scaling question, not a claim about equality of microscopic trees.

### Best known result

The August 2026 preprint [1, Theorems 3.5 and 8.3] proves the tree and noncrossing properties. It proposes the limiting law and discusses the gap to metric convergence. The choice of a common time per edge above is our specification of the metric question. The comparison limit is provided by Benoist, Dumaz and Werner [2, Appendix A, Proposition 14] for lattice USTs with free boundary: the exponent is $5/4$ in inverse mesh, hence $5/8$ in sample size.

Our accompanying results for review give an exact finite representation: given the sites, draw uniform simplex masses for their Laguerre cells, then a weighted spanning tree with edge conductance equal to shared interface length divided by site distance. We bound the fourth moment of the maximum edge length by $O((1+\log n)/n)$ and obtain interior Dirichlet convergence using [3]. These do not control the length of loop-erased branches. We found no resolution of the joint limit as of 17 December 2026 UTC.

### Why it matters

This would relate a ground-state optimization problem in a disordered medium to a critical equilibrium tree ensemble [1]. The time component tests the number of changes of assignment along a branch, beyond the shape of its trace.

### How an answer can be checked

A proof must control tightness and the joint limit, including times and free boundary effects. A disproof could show a different scaling exponent or incompatible limiting joint statistics for every constant $a$. The attached exact checks reconstruct the tree and test its conditional weights. A finite-size fit alone cannot decide the limit.

### Sources

1. S. Caracciolo, G. Sicuro and A. Sportiello, [Spanning trees in the Assignment Problem: two theorems and two conjectures](https://arxiv.org/pdf/2608.22308v1), August 2026, pp. 2–5, 8–9, §§3 and 8.
2. S. Benoist, L. Dumaz and W. Werner, [Near-critical spanning forests and renormalization](https://arxiv.org/pdf/1503.08093v4), Appendix A, especially Proposition 14 and Lemma 15.
3. M. Basok, D. Chelkak, B. Laslier and M. Russkikh, [Harmonic functions on Tutte embeddings and linearized Monge–Ampère equation](https://arxiv.org/pdf/2511.06587v3), §§1.2–1.5 and Theorem 1.
4. J. Kitagawa, Q. Mérigot and B. Thibert, [Convergence of a Newton algorithm for semi-discrete optimal transport](https://arxiv.org/pdf/1603.05579v2), Theorem 1.3, Eq. (1.8).
