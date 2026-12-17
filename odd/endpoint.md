# Is the sharp edge itself sufficient?

The [question](statement.md) uses an infimum of sufficient thresholds and separately asks about equality. Here is a reduction for **arbitrary initial radius** $\mu$ when $0\le\phi<2.035$, including the unforced case. It uses the common square in [regions.md](regions.md). We do not assert that breakdown actually occurs.

For these radii let $D$ consist of signed coefficients $r$ for which some allowed pair admits no global strong solution in the stated regularity class. Then:

* $D$ is compact, possibly empty. If nonempty, each $r\in D$ has a witness with maximal existence time at most
$$
 T=\frac{\mu^2+1}{(2.035)^2-\phi^2}.
$$
* If $D$ is empty, zero is sufficient. Otherwise the exact edge is $\max_{r\in D}|r|$ and is **not** sufficient with the non-strict cutoff. This includes the possibility $D=\{0\}$.

## Entering the bounded region

In normalized variables, $s=2.035$. A solution existing through time $T$ satisfies
$$
 \frac{d}{dt}\|v\|_0^2+\|v\|_1^2\le\phi^2
$$
by the kinetic identity and Poincaré. Thus $\int_0^T\|v\|_1^2\le\mu^2+T\phi^2<Ts^2$. At some time in that interval $\|v\|_1<s$. This suffices to start the square's barrier: $X,Y\le1$ for $w=v/s$ since $h(j)\le j$. The initial $H^2$ norm at restart only needs to be finite. The Galerkin projections satisfy the same entry tests. Thus continuation is global, with the estimates from the entry time on depending only on the $H^2$ norm there and the fixed radii.

## Uniformity near a good coefficient

Fix $r\notin D$. We show there is a neighborhood of $r$ on which every allowed solution exists through $T$ with a common $H^2$ bound on that interval. Otherwise choose $r_n\to r$ and allowed data and forces for which either existence through $T$ fails or the $H^2$ supremum there exceeds $n$. By weak compactness of the closed $H^2$ balls and compact embedding, pass to a subsequence with allowed limits $v_0,g$ and convergence in $H^1$. Let $v$ be the global solution of the limiting problem.

Use the original equation's local theory [1, Lemma 15.5]: a bounded $H^2$ norm prevents finite-time breakdown. For $z=v_n-v$, take the $H^1$ energy test up to $T$ or maximal existence, while $\|z\|_1$ is small. Sobolev embedding on the torus gives
$$
 \|B(v,z)\|_0+\|B(z,v)\|_0\lesssim\|v\|_2\|z\|_1,\qquad
 \|B(z,z)\|_0\lesssim\|z\|_1\|z\|_2
$$
using $L^\infty,L^2$ and $L^6,L^3$. The odd term at $r_n$ on $z$ cancels, leaving a source bounded by $|r_n-r|\|v\|_2$. Pair with $Az$, absorb the quadratic perturbation by smallness, and use Young's inequality on the other terms. With $C$ depending on the reference solution on $[0,T]$,
$$
 (\|z\|_1^2)' +\|z\|_2^2
 \le C\left(\|z\|_1^2+\|g_n-g\|_0^2+|r_n-r|^2\right).
$$
Gronwall and continuity keep $\|z\|_1$ below the smallness cutoff for all sufficiently large $n$ throughout the available interval. Integration bounds $\int\|v_n\|_2^2$ uniformly. The $H^2$ inequality in [regions.md](regions.md), applied from the original bounded initial norms, gives a common supremum there, excluding both alternatives.

The entry argument now gives the whole uniform conclusion in this neighborhood. Sliding intervals crossing an entry time are handled by adding the pre-entry bound (integrate the $H^2$ energy inequality on $[0,T]$) and the post-entry bound. Thus $D$ is closed. It is bounded by [1, Theorem 1.1]. Any closed cutoff set $\{|r|\ge a\}$ disjoint from $D$ has a uniform bound by the same theorem at infinity and a finite subcover on the remaining compact set. If it meets $D$ it fails. This proves the claims.

The strict inequality $\phi<s$ matters: the displayed time argument has no finite denominator at equality. Nor does compactness of the coefficient interval by itself imply uniform control over an unbounded time axis.
