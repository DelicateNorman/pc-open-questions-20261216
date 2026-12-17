# First bounds on the prefactor

Write $b_n=2^{-n}\binom{n}{n/2}$ and $h=(\sqrt{19}/10)^n$. We prove for the [question](statement.md), along even sizes,
$$
 \frac{18}{19}\left(2^{-1/2}-\sqrt{(1-b_n)/2}\right)^2 h
 \le \beta_n\le O(h/n).
$$
In particular $\liminf n\beta_n/h\ge 9/(38\pi)$. The upper bound requires a collective measurement; see [the construction](predictor.md). The proof extends to every fixed Bloch length $0<r\le1$ along $X$ in place of $9/10$, with constants allowed to depend on $r$.

## Lower bound by rotating the alternative

Let $m$ count zeros minus $n/2$, and $\Pi_m$ project onto that subspace. Write $R=\rho^{\otimes n}$. Set
$$
 A=\operatorname{diag}(\sqrt{19/10},\sqrt{1/10}),\qquad
 \sigma_\phi=U_\phi A\rho A U_\phi^*,\quad U_\phi=\operatorname{diag}(e^{\mathrm i\phi},1).
$$
Each is a state exactly at the boundary of the cap. The uniform average $\Omega$ of $\sigma_\phi^{\otimes n}$ is
$$
 \Omega=h\sum_m 19^m \Pi_m R\Pi_m.
$$
The phase is shared across all copies. Independent phases would erase coherence even inside a count space.

For any permitted effect $M$ use the Hilbert–Schmidt triangle inequality on $\sqrt M\sqrt R$, treating $m<0$ as a single block and $m\ge0$ separately:
$$
 2^{-1/2}\le\sqrt{(1-b_n)/2}
 +\sum_{m\ge0}\sqrt{\operatorname{Tr}(M\Pi_m R\Pi_m)}
 \le\sqrt{(1-b_n)/2}+\sqrt{\frac{19}{18h}\operatorname{Tr}(M\Omega)}.
$$
The last step uses Cauchy–Schwarz with weights $19^m$. The worst alternative acceptance is at least this average, giving the lower bound. Since $n b_n^2\to2/\pi$, the stated liminf follows.

## Exact benchmark for measuring only the reward

If all copies are measured in the computational basis, the optimal test accepts for $m<0$ and with probability one half at $m=0$. This is Neyman–Pearson against the boundary binomial law, and higher alternative populations can only lower its acceptance by stochastic ordering. Its worst false acceptance divided by $h b_n$ is
$$
 \frac12+\sum_{j=1}^{n/2}19^{-j}
 \frac{\binom n{n/2-j}}{\binom n{n/2}}\ \longrightarrow\ \frac12+\frac1{18}.
$$
The ratios are at most one and tend to one at fixed $j$. This benchmark holds also for arbitrary joint effects when the null is the maximally mixed state: the diagonal alternative at the boundary gives the same lower bound for any effect by taking its diagonal. The improvement by a factor of order $\sqrt n$ in the question is relative to the reward-basis benchmark.
