# A single route cannot give negative skewness

Suppose the finite cell has only one simple path from $a$ to $b$. Other edges, including cycles at a single attachment, are allowed. Let the path have $m$ edges. Use the notation of [the exit calculation](exits.md).

Kill the two-cell walk at gates $-1,+1$. To compute $W$ we can condition on exit through $+1$ by independence. Write $h(x)$ for the probability of this exit before absorption on the left. On accessible transient sites with $h>0$, the conditioned rates are $k_{xy}h(y)/h(x)$, with $h(+1)=1$ and $h(-1)=0$. This follows by conditioning the next jump; harmonicity keeps total holding rates unchanged. Before conditioning, the transient generator is reversible with a weight obtained by scaling the left cell's weights by $e^{-A}$ to agree at gate 0. After conditioning, multiply these reversible weights by $h^2$.

The successive hits of the path vertices from gate 0 to gate 1 are compulsory and in order. By the strong Markov property the $m$ successive durations are independent. For each one, with current site $x$ and next vertex $y$, restrict to the reachable set before hitting $y$ and let $Q$ be the killed generator in the conditioned chain. The edge $xy$ is a bridge on this route, so hitting $y$ can only happen by jumping from $x$. This includes the last jump to gate 1. Hence the density of this duration is
$$
 k^h_{xy}(e^{tQ})_{xx},\qquad t>0 .
$$
Diagonal similarity to a real symmetric matrix leaves the diagonal entries unchanged. All eigenvalues are strictly negative by transience. Spectral expansion therefore gives a nonnegative sum of decaying exponentials. Normalization makes it a mixture of exponential densities.

For such a duration write its law as $ME$ with $E$ an independent mean-one exponential and $M$ a random component mean. Set $a_1=\mathbb EM$, $a_2=\mathbb EM^2$. Its third cumulant is
$$
 6\mathbb E M^3-6a_1 a_2+2a_1^3
 \ge 6a_2(a_2-a_1^2)/a_1+2a_1^3\ge2a_1^3.
$$
Sum over the $m$ durations and apply Jensen's inequality. This proves $u\ge 2/m^2$ in the exit formula and in particular $\kappa_3(T)>0$ for every finite $A>0$.

The proof fails when distinct routes split and recombine. Conditioning on a fast or slow route can change the mean itself; a mixture of sums need not preserve positive skewness.
