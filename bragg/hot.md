# Absence of a peak at high temperature

For [the proposed model](statement.md) there is no peak at $\rho$ for $0<b\le1/8$. Here is a direct single-site contraction argument of Dobrushin type.

At a free site $i$ the conditional occupation probability is $(1+\exp(b\Delta_i))^{-1}$, where $\Delta_i$ is the energy with a particle minus that without one. A change at $j\ne i$ affects $\Delta_i$ by at most $r^{-3/2}+(5-r)_+$ with $r=|i-j|$: there are at most $(5-r)_+$ five-site windows containing both. Thus a bound on the influence is
$$
 C_{ij}=\frac b4(r^{-3/2}+(5-r)_+),\qquad C_{ii}=0.
$$
Changing multiple bits costs at most the sum by telescoping and summability. Every row sum is bounded by $a=(6+20)b/4<1$ by integral comparison.

To compare finite free regions with two different fixed exteriors, couple random single-site heat bath updates using the same uniform random number. Take a stationary coupling by finite-state time averaging; its marginals have the prescribed Gibbs distributions by irreducibility. At each free site the disagreement probability $p_i$ satisfies
$$
 p_i\le\sum_j C_{ij}p_j
$$
by stationarity upon updating that site, with exterior disagreements fixed. Iterate to first exit from the free region: the remainder after $k$ steps is at most $a^k$. The exit contribution is bounded by $\sum_{j\text{ outside}}\sum_{\ell\ge1}(C^\ell)_{ij}$, since all terms are nonnegative. This bound tends to zero in growing boxes for fixed $i$ by summability of the row of the series. In particular exterior conditions have vanishing effect on any fixed block, by the union bound.

For any invariant Gibbs law this bounds the oscillation of the conditional mean at site zero given the outside of a large interval. Consequently $\operatorname{Cov}(X_0,X_r)\to0$ as $|r|\to\infty$. The constant part of the two-point function yields the squared normalized geometric sum at noninteger frequency, tending to zero. The centered contribution is bounded by
$$
 \frac{1}{N}+\frac{2}{N}\sum_{r=1}^{N-1}|\operatorname{Cov}(X_0,X_r)|\longrightarrow0 .
$$
This proves the assertion in the stated range only.
