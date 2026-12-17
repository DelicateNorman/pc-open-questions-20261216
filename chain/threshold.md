# What spatial decay forces an entire time evolution?

This optional extension of the [tree estimate](trees.md) gives some context for the iterated logarithm. It is not needed to state the [moment problem](statement.md). We propose it for review. Theorem 1 of [1] treats exponential interactions; their Theorem 3 uses stretched exponentials and dyadic jumps. Here we consider a class of envelopes which includes rates between those two.

Suppose $\phi:[1,\infty)\to(0,\infty)$ is nondecreasing, $w(r)=\phi(r)/r$ is nonincreasing, and $\phi(r)\ge c\sqrt r$ for some $c>0$. Consider quantum spin systems on the integer line with fixed finite on-site dimension, uniformly bounded on-site terms and two-site Hermitian terms of norm at most $C e^{-\phi(|x-y|)}$. Use free finite intervals increasing to the line.

**Claim.** The following condition guarantees locally uniform operator-norm convergence of the finite-volume time evolutions to entire functions of complex time on each fixed local observable. If the series converges, the class contains a translation-invariant qubit counterexample to entireness.
$$
 \sum_{j\ge0} w(T_j)=\infty,\qquad T_0=2,\quad T_{j+1}=2^{T_j}.
$$
This is a statement about a guarantee for the entire class, not a necessary condition on the envelope of an individual Hamiltonian (consider commuting interactions).

## Divergent series

For rooted embedded trees on $k+1$ sites put $D_\phi=\sum_{v\ne o}\phi(\ell_v)$ and let $J$ be the log hook cost as before. We have
$$
 \min (D_\phi+J)/k\longrightarrow\infty .
$$
Otherwise take arbitrarily large trees with $D_\phi+J\le C_0 k$. Then $\sum\sqrt{\ell_v}\le C_1 k$, where $C_1=C_0/c$. Keep vertices with subtree size at least $r$, for $r$ large and fixed. Summing the path costs in **square roots of lengths** to the nearest retained ancestor gives at most $r C_1 k$. All but at most $k/4$ sites therefore lie within ordinary distance $R=\lceil(4C_1 r)^2\rceil$ of retained vertices, since the sum of lengths is at most the square of the sum of square roots. The same interval union bound as in [trees.md](trees.md) gives
$$
 3k/4\le 2R+1+\sum_{\rm retained}\min(\ell_v,2R+1).
$$
Edges shorter than $\sqrt{\log r}$ contribute at most $C_0 k/\sqrt{\log r}$. Edges longer than $r^6$ contribute at most $(2R+1) C_1 k/r^3$. Thus the intervening window costs at least $(k/2)w(r^6)$ for all sufficiently large fixed $r$ and then all sufficiently large $k$. Use $r=T_{3j}$ for large $j$. The windows are disjoint and $w(r^6)\ge w(T_{3j+1})$. This last subsequence still has divergent sum by monotonicity. Taking a sufficiently large **finite** collection of windows before sending $k$ to infinity contradicts the budget.

For a single-site observable, (1) in [moments.md](moments.md) holds up to the initial norm with $a$ a uniform bound on twice the incident interaction strength (including the on-site term), and $S_k=(2C)^k\sum\exp[-D_\phi-J]$. Use half the edge cost to sum displacements, which is possible since $\sum_{d\ge1} e^{-\phi(d)/2}<\infty$. The remaining cost is at least $(D_\phi+J)/2$, so $S_k^{1/k}\to0$. The full Taylor series of the evolution is normally dominated on any disk of radius $t$ by the initial norm times
$$
 \sum_k S_k t^k e^{a(k+1)t}.
$$
Its coefficients converge by absolute summability as in the moment proof. For larger fixed supports, expand in tensor products and use multiplicativity of conjugation by an invertible matrix, also at complex times.

## Convergent series

Use [1, Eq. (79)] on **all** pairs with strength $e^{-\phi(d)}$, no on-site term. The tree on $0,\ldots,k$ constructed in [trees.md](trees.md) has
$$
 D_\phi/k\le\phi(1)+\sum_{j\ge0}w(b_j)<\infty
$$
uniformly since $b_j\ge T_{j+2}$. Also $J=O(k)$. Starting at $X_0\Omega$ as in the [vacuum bound](moments.md), the histories growing that tree give
$$
 \|\operatorname{ad}_H^k(X_0)\Omega\|\ge k! e^{-C_2 k}
$$
with $C_2$ independent of $k$. This lower bound on the **limiting** coefficients follows using the all-ones vector on $[0,k]$ with vacuum outside: additional paths in larger intervals contribute nonnegatively. At each fixed order the coefficient exists by the summable displacement estimate. The usual incident-strength bound by a constant times the current support size gives a positive Taylor radius ($k$ factors at most $a,2a,\ldots,ka$). Its radius is finite by the lower bound. In fact for real $t>e^{C_2}$, the finite-volume vacuum action of $e^{tH}X_0e^{-tH}$ dominates the single growing contribution $(t e^{-C_2})^k$ in that matrix element, proving norm divergence.

For instance $\phi(r)=r/(1+\log r)$ meets the hypotheses and gives a convergent series. The dyadic sum of $w(2^j)$ diverges in this example, so the changing jump scales in the construction matter.
