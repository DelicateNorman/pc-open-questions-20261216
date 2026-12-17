# Does averaging random covers of a positive definite tensor network select the largest Bethe value?

### Field

Quantum information and statistical physics — tensor networks, belief propagation and random graph covers

### Statement

Prove or disprove the **positive definite case** of Huang and Vontobel's graph-cover conjecture for double-edge normal factor graphs [1, Conjecture 28, Eq. (15)].

Fix a finite undirected loopless graph (parallel edges have distinct labels). Each edge $e=uv$ has a complex leg of dimension $D_e\ge1$ at each end, with paired bases. Each vertex $v$ carries a Hermitian **positive definite** matrix $G_v$ on its incident legs. Matrix entries may be complex. Put
$$
 \Omega_e=\sum_{a=1}^{D_e}|a,a\rangle,\qquad B_e=|\Omega_e\rangle\langle\Omega_e|.
$$
Make $n$ copies of each vertex. Independently for each edge choose a uniform permutation $\pi_e$ of $1,\ldots,n$. Match leg $e$ of $(u,j)$ with leg $e$ of $(v,\pi_e(j))$, using one arbitrary orientation per edge. Write $B_\pi$ for the tensor product of $B_e$ over all these pairs. Use the **same** matching on ket and bra, and average before taking the root:
$$
 Z_n=\mathbb E_\pi\operatorname{Tr}\left[B_\pi\bigotimes_v G_v^{\otimes n}\right].
$$

An incoming message $m_{v,e}$ is a positive semidefinite matrix of trace one on leg $e$ at $v$. Define the matrix $C_{u,e}$ by
$$
 \operatorname{Tr}(C_{u,e}X)=\operatorname{Tr}\left[G_u\left(X_e\otimes\bigotimes_{f\ni u,\ f\ne e}m_{u,f}\right)\right]
$$
for every matrix $X$ on that leg. At a belief propagation (BP) fixed point, in both directions on every edge,
$$
 m_{v,e}=C_{u,e}^{\mathsf T}/\operatorname{Tr} C_{u,e}.
$$
Transpose is in the paired bases. These fixed points exist by continuity and Brouwer's theorem. Positive definiteness of $G_u$ makes every output positive definite. Define
$$
 Z_v(m)=\operatorname{Tr}\left(G_v\bigotimes_{e\ni v}m_{v,e}\right),\quad
 Z_e(m)=\operatorname{Tr}\left(B_e(m_{u,e}\otimes m_{v,e})\right),\quad
 b(m)=\frac{\prod_v Z_v(m)}{\prod_e Z_e(m)} .
$$
The fixed point set is compact and its edge factors are positive. Is it always true that
$$
 \limsup_{n\to\infty} Z_n^{1/n}=\max_{m\ \mathrm{BP\ fixed}} b(m)\,?
$$
Do not assume uniqueness, convergence of BP iteration or a small loop correction. The maximum is over all fixed points, including unstable ones.

### Best known result

Huang and Vontobel [1, Theorem 46, v3 of 14 November 2026] prove an ordinary limit equal to the maximum under a dominance condition: in their loop transform the product of $1+L_v$ over vertices must be below $3/2$, with $L_v$ the relative absolute weight off the all-zero local configuration [1, (40)–(41)]. Section VIII explicitly leaves the general conjecture open. The classical nonnegative graph-cover theorem [2] uses a primal Bethe variational principle; its identification with a fixed-point maximum for strictly positive classical weights [1, Remark 10] does not handle complex entries. See also [3] for the earlier formulation and [4] for a special double-cover calculation. We found no general resolution of the positive definite case as of 17 December 2026 UTC.

Our attached partial results for review use Bell contractions and exchangeability to obtain convergence of both $Z_n/Z_{n-1}$ and $Z_n^{1/n}$ to **some** fixed-point value. This gives the upper bound and settles the common-value case. An invariant-projection lower bound also gives equality if a maximizing fixed point has maximally mixed single-leg marginals after the filtering specified in the notes. The missing step is to force selection of the largest value when different values coexist without such a condition.

### Why it matters

For a quantum tensor network these contractions can represent squared norms. The conjecture asks whether a local approximation to their free energy has an exact interpretation through large random covers even when complex terms interfere [1,3]. With several stationary values, local consistency alone gives no rule for which value the cover average realizes.

### How an answer can be checked

A positive answer needs a uniform-in-degree asymptotic argument for each fixed input. With the attached upper bound verified, it would suffice to show $Z_n\ge b(m)^n\exp(-o(n))$ along an unbounded sequence for a maximizing fixed point. A negative answer could exhibit explicit positive definite matrices, a certified fixed point and an upper bound on the limiting growth strictly below its value. Existence of a lower-valued fixed point, a singular example or a discrepancy at one finite degree is insufficient. Algebraic matrix tests, permutation sums and polynomial fixed-point certificates can be checked exactly; expert review is needed for the limiting estimates and cancellation.

### Sources

1. Y. Huang and P. O. Vontobel, [Graph-Cover-based Characterization of the Bethe Partition Function of Double-Edge Factor Graphs](https://arxiv.org/pdf/2506.16250v3), 14 November 2026, [IEEE Transactions on Information Theory](https://doi.org/10.1109/TIT.2026.3754877). Definitions 8, 15, 18, 24, 26; Proposition 22; Conjecture 28; Theorem 46; §VIII.
2. P. O. Vontobel, [Counting in Graph Covers: A Combinatorial Characterization of the Bethe Entropy Function](https://doi.org/10.1109/TIT.2013.2264715), 2013. See [1, Theorem 27].
3. Y. Huang, [Finite-Graph-Cover-Based Analysis of Factor Graphs in Classical and Quantum Information Processing Systems](https://arxiv.org/pdf/2412.05942v1), 2024, Assumption 42, Conjecture 51 and Chapter 5.
4. J. Zhou and P. O. Vontobel, [Complex-Valued-Matrix Permanents: SPA-based Approximations and Double-Cover Analysis](https://arxiv.org/pdf/2601.18232v1), 2026.
