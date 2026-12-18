# A strictly positive gain for every fixed disorder

For the [question](statement.md), we obtain
$$
 \liminf_{L\to\infty}g_L(\delta)\ \ge\ \delta^2/51
 \qquad (0<\delta\le1).
$$
This uses all permutations, not necessarily paths. The size of the local changes depends on $\delta$ but is held fixed when taking the large-box limit.

## Two equal-area choices along a side

Let $H=\lfloor100/\delta^2\rfloor$, $h=H-2$, $k=2h+5$. Start with a grid of $m\times m$ square tiles of side $k$. On each internal side independently of geometry elsewhere, choose one of two profiles. In local coordinates along the side the shift in tile boundary, in lattice cells, is
$$
 (0,0,\underbrace{1,\ldots,1}_{h},0,
 \underbrace{-1,\ldots,-1}_{h},0,0)
$$
or its negative. That is, along a row normal to the side the old labels of the two tiles met between columns 0 and 1; now they meet between columns $s$ and $s+1$ for shift $s$. At an exterior side use no shift.

Each pair exchanges the same number of sites both ways. The modified sites are in the outermost layer of a tile and at least two positions from either end of that side. Consequently modified sites belonging to different sides neither coincide nor are neighbors. No new tile adjacencies arise. Each tile still has $k^2$ sites. Along each internal side there is one normal crossing edge at every position and four extra tangential crossing edges at the four unit jumps. These are exactly the edges between the two tiles.

For one side let $W_+$ and $W_-$ be the two total crossing weights. Each has mean $k+4$. At the $2h$ shifted positions the normal edges in the two choices are distinct, so their contribution to $W_+-W_-$ has law $\delta S_{4h}$, where $S_j$ is a sum of $j$ independent fair signs. The other normal edges cancel. The tangential terms must also be counted.

## Exact count and asymptotic coefficient

The two choices have *no* tangential crossing edges in common: at each of the four jump positions they use different columns, thanks to the central unshifted position. Thus $W_+-W_-$ has law $\delta S_{4h+8}$. For $n=2H$ put $p_n=\binom{2n}{n}/4^n$. Summing the positive half of the binomial law gives $\mathbb E|S_{2n}|=2n p_n$ (telescope using $j\binom{2n}{n+j}=n[\binom{2n-1}{n+j-1}-\binom{2n-1}{n+j}]$). Hence
$$
 \mathbb E\min(W_+,W_-)=k+4-\delta n p_n .
$$
Now $\sqrt n\,p_n$ is increasing since $p_{n+1}/p_n=(2n+1)/(2n+2)\ge\sqrt{n/(n+1)}$. For $n\ge200$ it exceeds $281/500$, already true at $64$ by $500^2\cdot64\binom{128}{64}^2>281^2\cdot16^{64}$.

Put $x=\delta^2 H\in[99,100]$. For $k=2H+1$ this gives
$$
 \frac{\delta n p_n-4}{k\delta^2}
 \ge \frac{(281/500)\sqrt{2x}-4}{2x+1}\ge\frac1{51}.
$$
For the last inequality the numerator minus $(2x+1)/51$ is concave and positive at both endpoints by squaring positive quantities. Thus the mean selected weight is at most $k(1-\delta^2/51)$.

More generally, for any fixed $a>0$, put $H=\lfloor a/\delta^2\rfloor$ at sufficiently small $\delta$. By Stirling's formula $\sqrt n\,p_n\to1/\sqrt\pi$. The normalized saving $(\delta n p_n-4)/(k\delta^2)$ tends to $(\sqrt{2a/\pi}-4)/(2a)$, maximized at $a=32\pi$ with value $1/(16\pi)$. By the embedding below this also lower bounds $\liminf_{\delta\downarrow0}\liminf_{L\to\infty} g_L(\delta)/\delta^2$.

## Embedding in a site permutation

Choose the cheaper profile for every side. Order the deformed tiles by a fixed unweighted optimum on the $m\times m$ grid. Give each tile a consecutive interval of $k^2$ labels, in any internal order. For a tile-label distance $d$ each edge between these tiles costs at most its weight times $k(\sqrt d+1)$. Internal edges have length factor at most $k$, with weight at most two and fewer than $2(km)^2$ edges in all. Therefore
$$
 \mathbb E C_{km}(\delta)
 \le k^2(1-\delta^2/51)(C_m+2m^2)+4k(km)^2.
$$
The tile order is deterministic; this estimate does not need independence between different sides' choices.

Divide by $C_{km}$ and let $m\to\infty$ at fixed $\delta$. By [the clean limit](limits.md), the upper limit of this ratio is at most $1-\delta^2/51$. For general $L$ extend the random box to side $k\lceil L/k\rceil$ with fresh independent weights, restrict the resulting permutation and close gaps. Costs cannot increase, and the clean costs of the two sizes have ratio tending to one. This proves the claim for the stated $H$. For the small-disorder refinement, replace $\delta^2/51$ throughout the embedding by the exact fractional saving $(\delta n p_n-4)/k$ before taking limits.

This proof uses the two **bent** choices, not an assumption that each beats the straight edge in every sample. In small boxes the volume cost we discarded can matter. The result concerns only the leading large-size term.
