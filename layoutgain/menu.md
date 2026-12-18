# An equivalent test using only nearly optimal clean layouts

Write $C=C_L$, $d_e(\pi)$ for edge label distances, and define
$$
 a_\pi=\sum_e\sqrt{d_e(\pi)}/C-1,\qquad
 X_\pi=-\sum_e\xi_e\sqrt{d_e(\pi)}/C.
$$
For a deterministic family $\mathcal A_L$ containing a clean optimum, set
$$
 W_L(\eta)=\mathbb E\max_{\pi\in\mathcal A_L:\ a_\pi\le\eta} X_\pi .
$$
The family is allowed to contain all layouts. Let $g_L^{\mathcal A}$ be the relative gain from picking the best member after observing the signs. Then
$$
 \lim_{\delta\downarrow0}\limsup_{L\to\infty}\frac{g_L^{\mathcal A}(\delta)}{\delta}
 =
 \lim_{\eta\downarrow0}\limsup_{L\to\infty} W_L(\eta).
$$

Indeed the random objective being maximized on the left after division by $\delta$ is $X_\pi-a_\pi/\delta$. It is at most $1+a_\pi-a_\pi/\delta$, while some clean choice scores at least $-1$. For $0<\delta\le1/3$ an optimizer can be taken with $a_\pi\le3\delta$. Conversely every layout of excess at most $\eta$ pays at most $\eta/\delta$. Thus
$$
 W_L(\delta^2)-\delta\le g_L^{\mathcal A}(\delta)/\delta\le W_L(3\delta).
$$
Use monotonicity in $\eta$ and [the order of limits](limits.md).

## Size of a menu capable of linear response

Suppose $\log|\mathcal A_L|\le L^{\rho+o(1)}$ with $1\le\rho\le2$. Then the above limit is **at most $\rho-1$**. In particular, even choosing adaptively among $\exp(L^{1+o(1)})$ precomputed permutations gives zero response on this scale.

For $\rho<2$, fix $\rho-1<s<t<1$. Separate the edges of each eligible layout according to whether $d_e\le L^{2(1-s)}$ (short) or not (long). For the short part of $X_\pi$, the sum of squared coefficients is at most $L^{1-s}(1+\eta)/C$. The expected maximum of these centered sign sums is at most
$$
 \sqrt{2L^{1-s}(1+\eta)\log|\mathcal A_L|/C}=o(1).
$$
This follows by bounding the exponential moment of each sign by $\cosh u\le e^{u^2/2}$, summing over the menu and optimizing the exponent. No independence across layouts is required.

For the long part, tile as much as possible with disjoint squares of side $r=\lfloor L^{1-t}\rfloor$. Restrict the order separately to each square and close label gaps. The sum of the new costs is at least
$$
 \lfloor L/r\rfloor^2 C_r=(1-t+o(1))C
$$
by [the clean limit](limits.md). The contribution of each short edge cannot increase. Each long edge that survives now contributes at most $r$, at most $L^{s-t}$ times its original cost. Dropped edges contribute zero. Thus the original total long cost times $1-L^{s-t}$ is at most $(\eta+t+o(1))C$. This deterministically bounds the contribution of the long edges to $X_\pi$ by $\eta+t+o(1)$ uniformly. Take the stated limits, then send $s,t$ down to $\rho-1$. For $\rho=2$ the general bound of one suffices.

This fails to settle the [question](statement.md): the menu of all $(L^2)!$ permutations has $\rho=2$. A zero answer would follow from a sufficiently small effective cover of the near-optimal cost vectors, but no such cover is assumed here.
