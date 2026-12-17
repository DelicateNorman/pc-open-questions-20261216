# Finite law used for the certificate

Use [the tile rule](tiles.md) at $L=2^k$ and $H=2^m$, independently,
for even $64\le m<k\le384$. Start with independent spins with
minus probability $1/8$, independent of all tiles. Set minus on
$G_L^{+\sqrt L}\cap G_H$. There are no later changes. This is a single
finite-radius construction on the infinite lattice, not an assertion
about long-time oscillation of this particular law.

**Certificate claim.** Every prediction by a function of iid labels
of radius $L/8$ incurs error strictly larger than $2^{\rm power}/L$
for the indicated [parameters](claim.json), even under an arbitrary
stationary coupling. The physical dynamics is not run by the checker.

## Exact probability of a tile

For a candidate square of side $n$ in the dyadic list, the priorities
in the **union** of the search windows have their largest value in
the **intersection** exactly when all $n^2$ sites have the same winner.
The union is a square of side $8L+n$; the intersection has side
$8L+2-n$. The independent offset at this common winner aligns the
square with probability $1/n^2$. Exactly $n^2$ candidate placements
contain the origin, and the alignment events with common winner
are disjoint: the winner at the origin is unique and its aligned grid
has just one such square. Hence
$$
 q(n)=\Pr(D\ge n)=\left(\frac{8L+2-n}{8L+n}\right)^2
$$
for dyadic $1\le n\le L$, with $q(2L)=0$. Nested alignment makes
existence at side $n$ equivalent to a selected side at least $n$.

Conditional on a selected side the relative location is uniform.
Thus for $0\le b\le\sqrt L$,
$$
 \Pr(0\in G_L^{+b})
 =1-\sum_{n\ge\sqrt L}
 (q(n)-q(2n))
 \left(\frac{(n-8w_n-1-2b)_+}{n}\right)^2 ,
$$
summing the dyadic sides up to $L$. The reduction of the retained
side by $2b$ is exact: all sites just outside that square belong to
the collar. Use this formula with $b=\sqrt L$ for $p$, and with $L,k$
replaced by $H,m$ and $b=0$ for $v$.

## Applying the two-row test

Use the segments of length $N=L/4$ in [the obstruction](obstruction.md).
Require one selected top tile containing both segments, with the row
in its first $w_L$ rows. This joint event has probability
$$
 u=q(L)\frac{L-3N+1}{L}\frac{w_L}{L}.
$$
It is independent of the small mask and initial independent spins.
The proof there gives
$$
 \delta\ge\frac v{16}
 \left[u\left(1-\frac{8(20H+1)}{Nv^2}\right)
 -\left(\frac4v(N^{-1/2}+pv)\right)^2\right].
$$
The old variance is at most $1/N$; the hypothetical row only depends
on labels within $5H$, so each site has at most $20H+1$ possibly
dependent partners in the row. There is no future perturbation.
The exact checker uses this expression and integer square roots.

For an independent, looser calculation at the supplied sizes,
$q(L),q(H)>3/5$. Use $u\ge3k/(20\sqrt L)$, and
$v\ge4m/\sqrt H$ from the first and last $4w_H$ rows of an inner
top tile. Use these lower bounds for the test slope and the shared
event, but **upper** bounds $300k/\sqrt L$ and $300m/\sqrt H$ for
the two site probabilities in the change of mean. The resulting
Chebyshev loss is less than $1/100$ and the squared mean bound less
than $1/100$ of the lower shared probability. [coarse.py](coarse.py)
checks these statements directly without computing the distribution
of sizes.
