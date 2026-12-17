# Is the square-lattice maximal hard-core Gibbs measure unique at unit activity?

### Field

Statistical mechanics — lattice gases, jammed configurations and phase coexistence

### Statement

Resolve the unit-activity uniqueness question of Wang, Barg and Kashyap [1, §7].

On $\mathbb Z^2$ join sites at Manhattan distance one. Write $X$ for the binary configurations $\sigma$ satisfying, at every site $v$,
$$
 \sigma_v=1\quad\Longleftrightarrow\quad
 \sigma_u=0\ \text{for every neighbor }u\text{ of }v.
$$
Thus occupied sites form an independent set and every empty site has an occupied neighbor. This means **maximal under inclusion**, not maximum density.

At activity one a Gibbs measure is a probability law on $X$ with the following property. For each finite $\Lambda\subset\mathbb Z^2$, condition on the entire configuration outside $\Lambda$. For almost every exterior, the law inside is uniform over the fillings whose union with that exterior belongs to $X$. In particular we must still dominate empty sites just outside the region. No random order of particle arrivals is used.

**Prove or disprove that exactly one such probability law exists.** No translation invariance, rotational symmetry or prescribed boundary phase is assumed. The question concerns all Gibbs laws; uniqueness in a symmetry class alone is not the assertion.

### Best known result

Wang, Barg and Kashyap [1, published 22 October 2026] prove nonuniqueness at high activity ($\lambda>6.3506$) and coexistence of ten periodic phases for sufficiently small positive activity. At general activity each allowed filling has relative weight $\lambda^k$ for $k$ occupied sites inside. Their §7 specifically singles out $\lambda=1$ and expresses the expectation of uniqueness. Barg, He and Wang [2, October 2026] develop a broader crystallization theory for extreme activities. We found no resolution at one as of 17 December 2026 UTC.

For review we attach a result on the **separate density question** of [1, §7]. For every translation-invariant unit-activity Gibbs measure, the occupation probability satisfies
$$
 0.3179<\Pr(\sigma_0=1)<0.3311<1/3 .
$$
More generally the liminf and limsup of occupied fractions in growing squares anchored at the origin lie strictly in the same interval almost surely for every Gibbs law. The certificate checks conditional means on $7\times7$ windows after adding terms that cancel in spatial averages. It does not force agreement of the central marginals for different boundary conditions.

### Why it matters

The high- and low-activity phases favor different spatial patterns. Uniqueness at equal weights would show that both types of order give way to a single Gibbs state at this intermediate point. In the language of recoverable systems [1], every bit here is determined by its four neighbors. The ordinary hard-core model in [PC-90027](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90027) does not require empty sites to be blocked.

### How an answer can be checked

For a positive result it suffices to prove that the maximum total variation distance between central marginals under different admissible boundaries tends to zero for every fixed central box. We give the compactness argument and a finite sufficient block-coupling test in the spirit of [3]. A negative solution could exhibit two Gibbs measures separated by a local observable, or two sequences of boundaries retaining a fixed separation on a central box as the outside recedes. The attached integer program tests a density certificate, not uniqueness. Observing small boundary influence at one size does not answer the question.

### Sources

1. G. Wang, A. Barg and N. Kashyap, [The Maximal Hard-Core Model as a Recoverable System: Gibbs Measures and Phase Coexistence](https://doi.org/10.1007/s10955-026-03716-w), J. Stat. Phys. **193**, 161 (2026). See [arXiv:2510.19746v2](https://arxiv.org/pdf/2510.19746v2), Definition 5.2, Theorems 5.1 and 6.5, §7 (uniqueness and density questions) and Appendix A.
2. A. Barg, Q. He and G. Wang, [A general framework for crystallization in maximal hard-core models](https://arxiv.org/pdf/2610.11042v1), 8 October 2026, §§4–5, especially Example 5.1.
3. R. L. Dobrushin and S. B. Shlosman, [Constructive Criterion for the Uniqueness of Gibbs Field](https://doi.org/10.1007/978-1-4899-6653-7_20), Statistical Physics and Dynamical Systems: Rigorous Results (1985), pp. 347–370.
