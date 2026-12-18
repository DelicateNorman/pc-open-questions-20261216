# Tail comparisons from single configurations

Consider a particular MIS $I$ of size $m=\rho N$ and let $p_I$ be its sequential probability. For each $v\notin I$ let $k_v$ be the number of its neighbors in $I$. On the four-regular torus
$$
 1\le k_v\le4,\qquad \sum_{v\notin I} k_v=4m,\qquad 1/5\le\rho\le1/2.
$$
The last upper bound follows by counting edges across the cut. We compare $p_I$ with $1/Z_L$ using the [strip bounds](strips.md).

## Sparse sets

Give all sites independent uniform arrival times and write $Y_i$ for one minus the time at $i\in I$. The output is $I$ iff each outside vertex comes after at least one neighbor in $I$. Necessity follows from its rejection. Sufficiency follows by induction along the permutation, since there are no edges within $I$. Thus
$$
 p_I=E\prod_{v\notin I}\max_{i\in N(v)\cap I}Y_i
 \le \prod_{v\notin I}\left(\frac{k_v}{k_v+4}\right)^{1/4}.
$$
Indeed integrate each independent variable in turn, applying Hölder with exponent four to the at most four factors involving it (pad with ones); the fourth powers accumulate within individual integrals. A maximum of $k$ independent uniforms has fourth moment $k/(k+4)$.

On integers $k=1,2,3,4$, $\log(1+4/k)$ lies on or above the line through its first two values by convexity. Therefore
$$
 -\frac{\log p_I}{N} \ge
 \frac{(2-6\rho)\log 5+(5\rho-1)\log3}{4}.
$$
This decreases in $\rho$. At $\rho=141/500$ it is strictly greater than $\log(2733/100)/14$ by exact powering. Thus $p_I Z_L\le e^{-cN}$ for some $c>0$ uniformly at all smaller densities as well, for large enough $L$.

## Dense sets

At each step choose uniformly among available sites, equivalent to the random permutation rule since the remaining relative order is uniform. Sum the probabilities of all successful orders of $I$ using a *reference* uniform permutation of $I$. After a prefix with $t$ members of $I$ still to be chosen, let $A_t$ be the number of available sites (including those $t$). Then
$$
 p_I= E\prod_{t=1}^m\frac{t}{A_t},\qquad
 E A_t=t+\sum_{v\notin I}\binom{t}{k_v}/\binom{m}{k_v}.
$$
The factorial in the numerator of the first formula counts orders. The outside sites counted in the second formula are exactly those with all their $I$-neighbors still unchosen. This is not an assertion that the sequential order given success is uniform.

By Jensen twice, with $x=t/m$,
$$
 -\log p_I\le\sum_{t=1}^m E\log(A_t/t)
 \le\sum_{t=1}^m\log(1+m^{-1}\sum_{v\notin I} x^{k_v-1}).
$$
Here the without-replacement ratio is at most $x^{k_v}$. By convexity in $k$, $x^{k-1}$ lies **below** the chord on $[1,4]$. Using the totals above gives
$$
 -\frac{\log p_I}N\le\int_0^1 g_\rho(x)\,dx + \frac{\log 5}{N},\qquad
 g_\rho(x)=\rho\log\left(1+\frac{4-8\rho+(5\rho-1)x^3}{3\rho}\right).
$$
Indeed the right-endpoint Riemann average exceeds the integral by at most the range divided by $m$, and the log argument lies between $1$ and $1/\rho$.

For $\rho\ge b=54/125$ this integrand is decreasing in $\rho$: the log argument has form $B/\rho+C$ with $B>0,C\le0$, so the derivative of $g_\rho$ is at most $\log(1/\rho)-1<0$. Split $[0,1]$ into $M=10$ equal bins. By log concavity an upper bound for the integral at $b$ is
$$
 \frac bM\log\prod_{j=0}^{M-1}
 \left(1+\frac{4-8b+(5b-1)c_j}{3b}\right),
 \quad c_j=\frac{(j+1)^4-j^4}{4M^3}.
$$
Here $c_j$ is the **bin average** of $x^3$. The result is strictly below $\log(1537/100)/13$ by rational arithmetic (raise the product to $13\cdot54$ and compare to $(1537/100)^{125M}$). The Riemann error and the subleading strip cost vanish. Thus $p_I Z_L\ge e^{cN}$ uniformly for $\rho\ge b$ and sufficiently large $L$, possibly reducing $c>0$.

## Consequences and limitations

Summing over sets gives exponentially separated lower tails for cutoffs $j/N\le0.282$, and exponentially separated upper tails for $j/N\ge0.432$ (inclusive tails in both cases). No independence across configurations is needed. The [middle interval](middle.md) uses a different argument. The pointwise estimates alone are not claims of monotone likelihood ratio, nor does a favorable comparison at a single cutoff imply it at neighboring cutoffs.
