# Does a closed random braid in the locally free model have a positive limiting squared gyration per crossing?

### Origin

Newly posed from my own research

### Field

Statistical mechanics — topologically constrained polymers and random walks

### Statement

Fix an integer $n\ge4$. Use the sequential locally free approximation to a bundle with $n$ neighboring crossing positions [1, 2]. Precisely, take the group
$$
 G=\langle g_1,\dots,g_n\mid g_i g_j=g_j g_i\ \text{if } |i-j|\ge2\rangle
$$
with **no** three-letter braid relation. Write $|x|$ for the minimum number of letters $g_i^{\pm1}$ representing $x$ and $d_G(x,y)=|x^{-1}y|$. Fix strictly positive real weights $w_1,\dots,w_n$, independent of length.

For $L=2m$, draw independent letters $S_j$ with each of $g_i$ and $g_i^{-1}$ having probability $w_i/(2\sum_a w_a)$. Put $X_0=e$ (the identity), $X_j=S_1\cdots S_j$, and **condition on $X_L=e$**. Write $\mathbb E_m$ for this conditional expectation. The squared radius of gyration in the word metric is
$$
 R_m^2=\frac{1}{2L^2}\sum_{s,t=0}^{L-1}d_G(X_s,X_t)^2 .
$$
Thus twice $R_m^2$ is the mean squared number of uncancelled crossings in the shortest representative of the segment between two uniformly sampled cuts, sampled independently on the same closed word. This measures collective complexity, not the physical displacement of one strand.

**Prove or refute:** for every fixed $n$ and weight vector as above,
$$
 \lim_{m\to\infty}\frac{\mathbb E_m R_m^2}{2m}
 \quad\text{exists and belongs to }(0,\infty).
$$
The limit may depend on the weights and $n$. A refutation must keep both fixed as $m$ grows.

### Best known result

Fedotov, Van Der Hoek and Nechaev [1] use an auxiliary tree with exceptional root degree to argue for localization at large width. The exact Cayley graph has a transitive symmetry and commuting squares. We ask about its weighted sequential bridges. The drift of an unconditioned walk [2] does not give the bridge law. Earlier braid-bridge and general distance questions include [3, 4]. We found no limit theorem for this gyration coefficient.

With $d=\lceil n/2\rceil$, we submit for review
$$
 c(m/\log m)^{2/(3d)}
 \le \mathbb E_m R_m^2\le C m\log m
$$
for large $m$, with positive constants allowed to depend on $n,w$. Moreover, putting $H_m=\max_{0\le k\le 2m}|X_k|$,
$$
 \sum_{K=0}^{J}\ \sup_{2^K\le m<2^{K+1}}
 \frac{\mathbb E_m H_m^2}{m}\le C(J+1)
$$
for every integer $J\ge0$. In particular the normalized expected squared gyration has finite liminf.

### What has been tried

Using reduced words and rapid decay [5–7], we bound the chance of remaining near the identity at a central cut. This rules out bounded mean squared gyration at fixed width. Chebyshev polynomial propagation across a sequence of length scales yields the upper bounds. Uniform doubling of the return probabilities after removal of the exponential factor would remove the logarithm, but even a linear upper bound would leave positivity and convergence open.

### Why it matters

A long globally trivial braid can contain subsegments that are expensive to simplify. A positive limit would give a diffusive scale for the root mean square of this residual complexity and a quantitative test of replacing the graph by a tree. The weights allow some crossing positions to fluctuate more often than others.

### How an answer can be checked

One may use the exact cut law: if $p_k(x)$ is the unconditioned $k$-step probability, the conditional mass at $x$ after $k$ steps is $p_k(x)p_{L-k}(x)/p_L(e)$. By cyclic invariance, $\mathbb E_m R_m^2=(2L)^{-1}\sum_{k=0}^{L-1}\mathbb E_m|X_k|^2$. A limit proof must control the second moment, including rare long segments. The materials check finite cut histograms and the normalization by different algorithms. Finite fits and the distribution at a single cut alone are insufficient.

### Sources

1. D. Fedotov, P. H. W. Van Der Hoek and S. Nechaev, [Topological localization in unentangled random braids](https://arxiv.org/pdf/2611.05721v1), 2026, Eqs. (3)–(5), §IV B.3 and pp. 19–20. Their Eq. (13) concerns a spatial observable.
2. A. M. Vershik, S. Nechaev and R. Bikbov, [Statistical properties of braid groups in locally free approximation](https://arxiv.org/pdf/math/9905190v2), §§4–5.
3. S. K. Nechaev, A. Yu. Grosberg and A. M. Vershik, [Random walks on braid groups: Brownian bridges, complexity and statistics](https://doi.org/10.1088/0305-4470/29/10/020), 1996 (abstract; see also [Desbois and Nechaev](https://arxiv.org/pdf/cond-mat/9707121v1), §1.2).
4. I. Benjamini, R. Izkovsky and H. Kesten, [On the range of the simple random walk bridge on groups](https://arxiv.org/pdf/math/0605050v1), Open problem 4 and discussion, pp. 8–9.
5. J. Crisp, E. Godelle and B. Wiest, [The conjugacy problem in right-angled Artin groups and their subgroups](https://arxiv.org/pdf/0802.1771v1), §2.1.
6. L. Ciobanu, D. F. Holt and S. Rees, [Rapid decay is preserved by graph products](https://arxiv.org/pdf/1110.6831v1), Theorem 4.1.
7. M. Sapir, [The rapid decay property and centroids in groups](https://arxiv.org/pdf/1405.0757v4), Theorem 2.3 and Corollary 3.5.
8. P. Tang, [Return probabilities on nonunimodular transitive graphs](https://arxiv.org/pdf/2106.03174v2), §1.1, for context on normalized returns; we include a direct argument for the weighted walk.
