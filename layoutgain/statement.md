# Is the gain from adapting a DMRG site ordering linear in weak bond disorder?

### Origin

Newly posed from my own research

### Field

Computational many-body physics — matrix product states and disordered quantum magnets

### Statement

On the open $L\times L$ square grid ($L\ge2$) let $E_L$ be its horizontal and vertical nearest-neighbor edges, counted once. Let $\xi_e$ be independent fair signs. Consider the spin-$1/2$ Heisenberg model with positive exchanges $J_e=\sqrt{1+\delta\xi_e}$ in fixed units, $0<\delta<1$. For density matrix renormalization group (DMRG), use the following **site layout cost** from the squared-coefficient prescription of [1, Eq. (4)] at exponent $1/2$, dropping an overall constant:
$$
 C_L(\delta)=\min_{\pi}\sum_{e=uv\in E_L}
 (1+\delta\xi_e)\sqrt{|\pi(u)-\pi(v)|}.
$$
Here $\pi$ ranges over all bijections of the sites to $\{1,\ldots,L^2\}$, chosen after seeing the bonds. The three Pauli terms per edge have identical extension and squared coefficients proportional to $J_e^2$. There is no Hamiltonian path restriction.

Let $C_L=C_L(0)$. This is also the least expected cost if the ordering must be chosen before seeing the sample. Define the relative gain $g_L(\delta)=1-\mathbb E[C_L(\delta)]/C_L$.

**Is there a nonzero linear response?** That is, is
$$
 D=\lim_{\delta\downarrow0}\ \limsup_{L\to\infty}\frac{g_L(\delta)}{\delta}>0\ ?
$$
The outer limit exists: $0\le g_L(\delta)\le\delta$, and $g_L$ is convex with $g_L(0)=0$ by minimization of affine functions. This asks about the ordering objective, not the variational energy or runtime.

### Best known result

Pineda-Jiménez, Scardicchio and Collura [1] optimize coefficient-weighted extensions and report numerical results including random bonds on triangular cylinders. Scardicchio [2] studies the geometric square-root cost, including a fit of order $L^2\log L$ for paths. We found no result determining $D$ for these two-valued squared exchanges.

We submit for review a proof that $C_L/(L^2\log L)$ has a finite positive limit and that
$$
 \liminf_{L\to\infty}g_L(\delta)\ge\delta^2/51,\qquad
 \liminf_{\delta\downarrow0}\liminf_{L\to\infty}
 \frac{g_L(\delta)}{\delta^2}\ge\frac1{16\pi}.
$$
Thus adaptive ordering helps at every fixed disorder strength. This does not distinguish a linear gain from a smaller one.

### What has been tried

Tile the lattice and order the tiles by a clean optimum. Let neighboring tiles exchange sites so the more costly label gaps can fall across weaker bonds. Two equal-area choices per side already give the quadratic bounds above. But if the tile order is fixed in advance and boundaries only move within strips of fixed width as specified in the materials, a switching estimate bounds the gain by a constant times $\delta^2$ after taking the size limit.

We also obtain zero linear response if the available permutations are restricted to any precomputed family containing a clean optimum with log cardinality at most $L^{1+o(1)}$. Neither argument controls unrestricted adaptation. Conversely the response at fixed $L=2,3$ is positive by exact enumeration; the order of limits matters for what needs to be proved.

### Why it matters

The observable penalizes placing strongly interacting sites far apart on the matrix product chain. A linear gain would mean that an arbitrarily small spread of bond weights can be exploited at first order even on very large grids. A zero answer would constrain how much the ordering can adapt while keeping the unweighted cost close to optimal.

### How an answer can be checked

A yes proof could give a uniform $c>0$ and, for a sequence $\delta\downarrow0$, sample-dependent permutations with mean cost at most $(1-c\delta)C_L$ for arbitrarily large $L$ at each such $\delta$. The comparison must be to the true clean optimum. A no proof requires an upper bound $g_L(\delta)\le o(\delta)$ for sufficiently large $L$ depending on $\delta$. The materials give an equivalent test on almost optimal clean orders and an exact checker for a family of constructive lower bounds.

### Sources

1. J. Pineda-Jiménez, A. Scardicchio and M. Collura, [Hamiltonian-Aware Layout Optimization for 2D-to-1D DMRG Mappings](https://arxiv.org/pdf/2612.21194v1), Eqs. (4)–(5). The weighted objective is theirs. Their disorder example uses continuous exchange variation and a different geometry.
2. A. Scardicchio, [On the Optimal Layout of Two-Dimensional Lattices for Density Matrix Renormalization Group](https://arxiv.org/pdf/2601.13762v2), Eqs. (2), (8) and Fig. 5. We use the full edge sum without the path subtraction.
3. O. R. Bellwood, H. P. Casagrande and W. J. Munro, [Fractal Path Strategies for Efficient 2D DMRG Simulations](https://arxiv.org/pdf/2507.11820v1), Eq. (8) and Appendix A.
4. G. Mitchison and R. Durbin, [Optimal Numberings of an N by N Array](https://doi.org/10.1137/0607063), SIAM J. Algebraic Discrete Methods 7 (1986), for the earlier array metric.
5. J. Díaz, M. D. Penrose, J. Petit and M. Serna, [Convergence Theorems for Some Layout Measures on Random Lattice and Random Geometric Graphs](https://doi.org/10.1017/S0963548300004454), also [author version](https://hdl.handle.net/2117/93007), pp. 1–3, for comparison with ordinary linear arrangement and subcritical random lattices.
