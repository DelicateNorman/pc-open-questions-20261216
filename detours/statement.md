# Is the gain from backward steps in high-density oriented percolation at most quadratic in the defect probability?

### Field

Statistical mechanics — oriented bond percolation, random flow and last-passage growth

### Statement

Resolve the upper-bound question in Zhang [1, §6.3, item 1]. Here is its equivalent square formulation.

On the nearest-neighbor grid $\{0,\ldots,m\}^2$, mark each undirected edge independently with probability $q\in(0,1)$. Consider finite walks from $(0,0)$ to $(m,m)$ staying in the grid. Moving east or north scores one on a marked edge and zero otherwise. Moving west or south always scores **minus one**, even on a marked edge. Sum over traversals.

For the same marks let $U_m$ be the maximum score over all walks and $M_m$ the maximum over walks using only east and north. Loops have nonpositive score, so the maxima are finite. Define
$$
 D(q)=\lim_{m\to\infty}\frac{\mathbb E_q[U_m-M_m]}{2m}.
$$
Both expected maxima are superadditive in side length by concatenation at diagonal corners and are bounded by $2m$, so the limit exists.

**Prove or disprove that there are finite $C>0$ and $q_0>0$ such that $D(q)\le C q^2$ whenever $0<q<q_0$.** The volume limit is taken first at fixed $q$. No uniformity in finite $m$ is required.

### Best known result

In [1, Proposition 2.3] the marks are closed bonds crossed by the dual walk. Reflecting the vertical coordinate and dropping two compulsory corner edges gives the grid above with $m=n-2$; the omitted scores cancel in the difference. Zhang [1, December 2026, Theorem 1.1 and Corollary 1.3] obtains $\sqrt{2q}$ as the leading term of **each** limiting normalized mean and hence $D(q)=o(\sqrt q)$. The leading flow asymptotic was posed by Aldous and Lenderman [2] and is also derived in Kriebel [3]. Zhang's simulations [1, §6.2] suggest a quadratic excess.

For review we attach a proof of the **lower** bound $D(q)\ge c q^2$ for small positive $q$, with explicit $c>0$. It uses independent switches for local detours and a count of usable empty regions along optimal paths. We also derive the fixed-size expansion
$$
 \mathbb E_q(U_m-M_m)=
 2m\left[\binom{m+2}{4}+2\binom{m+1}{4}+\binom m4\right]q^4+O_m(q^5).
$$
Neither gives the requested upper bound. We found no resolution of that bound as of 17 December 2026 UTC.

### Why it matters

In the oriented random network, open edges have unit capacity. The loss of throughput is governed by general cuts, while a monotone last-passage model sees only cuts without backward crossings [1–3]. The question measures how accurately the simpler growth model predicts that loss when defects are rare.

### How an answer can be checked

A proof could bound the mean excess by $2m C q^2+o_q(m)$ with the remainder sublinear for each fixed sufficiently small $q$ and $C$ independent of $q$. A disproof must force an unbounded ratio $D(q)/q^2$ along a sequence tending to zero. The attached programs compute both finite optima and compare them to independent cut enumeration and primal flows. They also test the switch construction. Expert review is needed to control arbitrarily long excursions and the two limits. A positive gain in an individual configuration, or a fit over finite sizes, does not decide the bound.

### Sources

1. Jianrui Zhang, [High-Density Oriented Percolation Flows and the Discrete Hammersley Process](https://arxiv.org/pdf/2612.20385v1), December 2026. Proposition 2.3, Remark 2.1, Corollary 1.3 and §6.3, question 1, p. 21 ([fixed text](https://github.com/JianruiZhang/oriented-percolation-flows/blob/28929d60087af721f6e215251f01502fb8be9d06/paper.md#L1003)).
2. David Aldous, [A discrete Hammersley process as an extreme case of oriented percolation flows](https://www.stat.berkeley.edu/~aldous/Research/OP/hammersley_flow.html), original leading-order question with Jason Lenderman (2004), December 2026 update.
3. Alec Kriebel, [Near-one oriented-percolation flow from Bernoulli first-passage estimates](https://doi.org/10.5281/zenodo.23409451), 16 October 2026, Theorem 1 and directed cut reduction.
