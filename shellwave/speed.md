# A strict improvement to the cumulative cut bound

Index a finite path by $0,\dots,n$; its length is $n$ edges. Denote the infimum of the control length from $e_0$ to $e_n$ in the [question](statement.md) by $d_n$. The length can be measured as time with Euclidean control speed at most one by the usual arc-length reparametrization (idle times can be deleted). Equivalently the minimum action infimum in unit time is $d_n^2$, by Cauchy-Schwarz and constant-speed reparametrization.

Sequential quarter-turns give $d_n\le n\pi/2$. Concatenating on overlapping subchains gives $d_{n+m}\le d_n+d_m$, hence $\ell=\lim d_n/n=\inf d_n/n$ by subadditivity. For width one choose the positive sign without loss by flipping the entire trajectory. If a one-step packet of width $m$ sites costs $b$, prepare it by adjacent rotations, repeat its translated controls $k$ times, and rotate its final shape to the last occupied end of the allowed window. Preparation and readout each cost at most $m\pi$ by successive zeroing, independent of $k$. Thus $d_{m+k-1}\le kb+2m\pi$, and $\ell\le W$ for the infimum $W$ of one-step costs.

## Cut estimate

Following Román-Cortés et al. [3, Supplement, II.B, (S11)–(S13)], set
$$
 p_i=x_i^2,\quad P_i=\sum_{j\le i}p_j,\quad
 \phi_i=\arcsin\sqrt{1-P_i},\qquad F=\sum_{i=0}^{n-1}\phi_i .
$$
Under speed at most one each angle is Lipschitz: it is the spherical distance to the unit sphere of the left subspace, and the state speed is bounded by the Frobenius norm $\sqrt2$ of the skew generator at unit control. Almost everywhere,
$$
 |\dot\phi_i|\le |u_i|\sqrt{\frac{p_i p_{i+1}}{P_i(1-P_i)}}\le |u_i|.
$$
Use zero for a zero denominator: the extreme level sets have derivative zero almost everywhere. Cauchy-Schwarz gives $|\dot F|\le\sqrt S$ for the sum $S$ of these fractions. Splitting the reciprocal into $1/P_i+1/(1-P_i)$ and bounding by $p_{i+1}+p_i$ gives $S\le2$, hence the published lower bound $\ell\ge\pi/(2\sqrt2)$.

## Quantitative loss on short time intervals

We claim the following deliberately conservative sharpening:
$$
 \ell\ \ge\ \frac{\pi}{2(\sqrt2-10^{-18})}.
$$
Write $D=\sum_{j+2\le k}p_jp_k$. In the first part of the split, the slack is at least $p_{i+1}\sum_{j<i}p_j$; in the other it is at least $p_i\sum_{k>i+1}p_k$. This also holds for empty sides, and hence $S\le2-2D$ and $\dot F\le\sqrt2-D/\sqrt2$. Moreover $D$ is 3-Lipschitz, since every partial derivative on the simplex is at most one and $\sum|\dot p_i|\le2\sqrt2$.

Suppose $F$ gains more than $(\sqrt2-10^{-18})/4$ in a quarter unit of time. Then $\int D<10^{-18}$. If $D$ reached $10^{-8}$, an adjacent one-sided interval of length $10^{-8}/6$ would have $D\ge10^{-8}/2$, a contradiction.

At the start choose a most occupied site $j$. Then $p_j\ge(1-2D)/3>1/4$ since the probability of two independent draws being at distance at most one is at most three times the largest mass. Throughout the quarter interval
$$
 |x_j|\ge 1/2-\sqrt2/4>1/8,\qquad
 \sum_{|i-j|\ge2}p_i\le64D<10^{-6}.
$$
Adjoin empty sites with zero controls as needed. Bound the gain of $F$ in three groups:

1. For the two cuts inside the triple $j-1,j,j+1$ clip both angles to $[a,\pi/2-a]$, $a=0.012$. At any time the smaller neighbor has mass at most $\sqrt D<10^{-4}$. Thus one outer side has total mass at most $0.000101<\sin^2 a$, so at most one clipped angle has nonzero derivative almost everywhere. The sum of their unclipped gains is at most $1/4+4a$.
2. The two cuts immediately outside that triple each stay within $\arcsin(0.001)<0.002$ of a fixed extreme.
3. On all farther cuts the sum of the fractions in $S$ is at most $2\cdot10^{-6}$: on the right use $P_i\ge1/2$ and bound each fraction by $2p_i$, and on the left use $2p_{i+1}$. Their total gain is at most $\sqrt{2\cdot10^{-6}}/4$.

The resulting sum is below $0.31$, a contradiction. Summing over full quarters and using $\sqrt2$ on a last remainder gives $n\pi/2\le(\sqrt2-10^{-18})d_n+O(1)$ and proves the claim. The small explicit improvement establishes strictness; it does not nearly close the known gap.
