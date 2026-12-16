# Why constants can depend on the observable process

Let $Y_i$ be independent signs with $\Pr(Y_i=+1)=p>1/2$, $p<1$, and set $X_i=Y_{i-1}Y_i$. This is a one-dependent edge readout of a positive two-state Markov chain with identical rows. The two-sided CMI across $B=X_1,\ldots,X_\ell$ is exactly $H(Y_0\mid B)$.

Indeed given $Y_0$ and $B$, the whole hidden segment through $Y_\ell$ is known and the flanks are independent. Conversely the left half-line reconstructs $Y_0$ almost surely: cumulative products ending at 0 equal $Y_{-k}Y_0$, whose Cesàro mean tends to $(2p-1)Y_0$. The right half-line similarly recovers $Y_\ell$, and $B$ then gives $Y_0$. For finite flanks use the signs of these averages as estimators; their errors and hence the binary conditional entropy costs vanish. This gives the same equality for the supremum over finite flanks.

Take even $n=\ell+1$. A balanced hidden segment has $n/2$ pluses. Its visible image also admits the opposite segment with the same probability, so the posterior entropy on this event is $\log2$. Thus
$$
I(\mathrm{left}:\mathrm{right}\mid B)
\ge (\log2)\binom n{n/2}[p(1-p)]^{n/2}
\ge\frac{\log2}{n+1}(2\sqrt{p(1-p)})^n.
$$
For every $p>1/2$ the [rank theorem](rank.md) gives exponential decay. Its exponent cannot exceed $-\log(2\sqrt{p(1-p)})$, tending to zero as $p\downarrow1/2$. At exact equality the visible process is independent. The two-dimensional hidden representation then has $F_k=1$ at every length although the minimal observable rank is one.

This is **not** a counterexample from the jump class. Its persistent parity string has mean $(2p-1)^2$, and the active odd-flip obstruction of [1, Appendix C](https://arxiv.org/pdf/2610.38925v1) is relevant. The point is that control of dimension and hidden transition positivity alone cannot justify uniformity when taking limits. [parity.py](parity.py) checks the posterior using both explicit words and latent sign counts.
