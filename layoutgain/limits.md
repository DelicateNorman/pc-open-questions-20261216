# Normalization and existence of the response

Use the [open square and all site permutations](statement.md), no constraint of successive nearest neighbors. Write $C_L$ for the minimum unweighted sum of square roots of edge lengths in label space and $N=L^2$. Natural logarithms throughout. Here is a self-contained argument for the normalization used in our construction; we do not need a conjectured or fitted leading constant.

## An all-sizes clean limit

For any ordering write $d_e$ for the two labels' absolute difference. Slide a real interval $(s,s+t]$ past the labels, $s\in\mathbb R$, $t>0$. The Lebesgue measure of positions that separate the ends of $e$ is $2\min(t,d_e)$. A set of $h$ sites has at least $4\sqrt h$ outgoing lattice edges in the full plane: twice the number of occupied rows plus twice the number of occupied columns suffices. The box removes $4L$ exterior edges, each counted for time $t$. The sliding set has $h\le t+1$ and $\int h\,ds=Nt$. Consequently
$$
 \sum_e\min(t,d_e)\ \ge\ 2Nt/\sqrt{t+1}-2Lt.
$$
Integrate this against $dt/(4t^{3/2})$ over $1\le t\le N$. The full integral on the left over $0<t<\infty$ equals $\sum_e\sqrt{d_e}$. On the right the main term integrates to $N\log L+O(N)$ and the second term is $O(N)$. Hence $C_L\ge N\log L-O(N)$.

Let $F(L)=C_L/L^2$. An $a\times a$ optimal tile order, with each tile itself ordered optimally on a $b\times b$ grid, gives
$$
 F(ab)\le F(a)+F(b)+2.
$$
Indeed each of the $b$ edges joining a pair of tiles at label distance $d$ costs at most $b\sqrt{d+1}\le b(\sqrt d+1)$. Also $C_L$ is nondecreasing by restricting an order to a subsquare and closing label gaps. Powers of 2 and this monotonicity first give $F(L)=O(\log(2L))$.

Fix $a\ge2$. Using $b=\lceil L/a\rceil$ and $C_L\le C_{ab}$ yields
$$
 F(L)\le F(a)+2+F(b)+O_a(\log(2L)/L).
$$
Iterate with ceiling division until reaching 1. There are $\lceil\log_a L\rceil$ steps since nested divisions round to $\lceil L/a^j\rceil$. The sum of errors is bounded independently of $L$ at fixed $a$ (group by the intervals $(a^{j-1},a^j]$, with at most one visited integer per interval). Thus
$$
 \limsup_{L\to\infty} F(L)/\log L\le (F(a)+2)/\log a.
$$
Taking $a$ along a subsequence achieving the liminf proves $C_L/(L^2\log L)\to c$ with $1\le c<\infty$. In particular for each fixed integer $k$, $k^2 C_m/C_{km}\to1$.

## Gain and order of limits

For $L\ge2$ define $g_L(\delta)=1-\mathbb E C_L(\delta)/C_L$, with the random minimum as in the statement. The mean cost of any fixed ordering does not change, and no single edge weight falls below $1-\delta$. Hence $0\le g_L(\delta)\le\delta$ for $0\le\delta\le1$. Each $g_L$ is convex, since it is a constant minus the mean of a minimum of affine functions. It follows that $g_L(\delta)/\delta$ is nondecreasing for $\delta>0$. So are the limsup and liminf over $L$. In particular the quantity in the question exists in $[0,1]$, even without asserting that $g_L$ converges at fixed disorder.

The mean also describes typical boxes at fixed disorder. Resampling one sign changes the optimal cost by at most $2\delta L$. The bounded differences inequality with fewer than $2L^2$ signs gives, for $\epsilon,\delta>0$,
$$
 \Pr\{|C_L(\delta)-\mathbb E C_L(\delta)|\ge\epsilon C_L\}
 \le 2\exp\!\left(-\frac{\epsilon^2 C_L^2}{4\delta^2 L^4}\right).
$$
This is summable in $L$ for fixed $\delta$ by the clean lower bound. Thus replacing the mean by a sample gives the same limsup almost surely at each fixed $\delta$ (and simultaneously along a fixed countable sequence decreasing to zero). No exchange of the size and disorder limits is required.
